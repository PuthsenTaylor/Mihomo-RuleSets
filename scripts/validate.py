#!/usr/bin/env python3
"""Mihomo-RuleSets 公开校验脚本。

在仓库检出目录运行：
    python3 scripts/validate.py              # 全量校验（见下）
    python3 scripts/validate.py --checksums  # 逐文件输出 SHA-256 校验和

校验内容：
  1. 头注条数：每份文件头注写明的「共 N 条」与 payload 实数逐一相等。
  2. 集内查重：同一文件内不得有完全重复的条目。
  3. YAML 结构：文件须能被 YAML 解析，顶层为含 payload 列表的映射，
     每条为字符串且规则类型在白名单内。无 PyYAML 时降级为严格行格式
     校验并明确提示（不静默跳过）；CI 会安装 PyYAML 做真解析。
  4. 条目合法性：IP-CIDR 须为规范网络地址（ipaddress 严格解析，
     含 IPv6），其余类型值不得为空或含空白（PROCESS-NAME 的桌面
     进程名可含空格，如 GitHub Desktop）。
  5. 跨集冲突：跨文件精确重复、IP 段跨文件包含、域名后缀/关键词
     跨目录遮蔽默认判失败，仅下述「设计内重合登记」放行。

设计内重合登记（放行依据，新增登记须有设计依据并注明）：
  A. 同一厂商目录内的精确重复：提取集模型下，厂商父集与其自家提取
     子集同目录并存、条目重合属设计内（如 Google 与 YouTube/Gemini/
     YTMusic、Meta 与 Instagram/WhatsApp/Muse、Twitter 与 Grok、
     Github 与 Copilot）。跨厂商目录的精确重复不放行。
  B. IP 包含唯一登记：Spotify_IP 的条目落在 Google_IP 段内
     （Spotify 的 4 条 /32 托管于 Google Cloud，已实证；配置中
     Spotify 块先行命中）。其余跨文件 IP 包含/相等一律不放行。
  C. 域名遮蔽登记（后缀/关键词跨目录覆盖，同目录内属提取集模型
     设计内、直接放行）：
     - DD 的 pstatp.com、volces.com 后缀覆盖 TikTok 集条目：TikTok
       块在配置中排在 DD 块之前先命中，遮蔽不生效（字节共享基础
       设施条目）。
     - DD 的 qq.com 后缀覆盖 LAN 的 localhost.*.qq.com 条目：LAN
       与 DD 在配置中同为 DIRECT 出口，遮蔽不改变分流结果。
     - Github 的 github.io 后缀覆盖 DD 的 bybit-exchange.github.io：
       DD 块排在 Github 块之前先命中，遮蔽不生效。
     - TikTok_Process 的 AND 内层 pstatp.com 条件覆盖 DD 的
       pstatp.com 后缀：该条件只对 TikTok 应用进程生效，属防漏
       口径（TikTok 流量不得直连），DD 后缀对其余流量照常生效。
     - Telegram 的 telegram 关键词覆盖 Meta 的 instanttelegram.com：
       该域名属 Meta 防御注册、留 Meta 集，关键词抢先为已登记的
       知悉格局。

任一校验不过，退出码为 1。
"""
import argparse
import hashlib
import ipaddress
import re
import sys
from collections import defaultdict
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

HEADER_COUNT = re.compile(r"共\s*(\d+)\s*条")
ENTRY_LINE = re.compile(r"^\s+-\s+(\S.*)$")

# 仓内规则文件实际出现的规则类型（2026-12-09 全仓实读归纳）。
# IP-ASN / PROCESS-PATH 不入 classical 集（IP-ASN 入集会整集加载为零），
# 故不在白名单内：文件中出现即判失败。
RULE_TYPES = {"DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "IP-CIDR",
              "PROCESS-NAME", "AND"}

# 登记 B：(被包含文件, 包含文件)
CONTAINMENT_ALLOWANCES = {
    ("Spotify/Spotify_IP.yaml", "Google/Google_IP.yaml"),
}

INNER_DOMAIN = re.compile(r"\(([A-Z-]+),([^()]+)\)")

# 登记 C：域名遮蔽放行，键为 (覆盖文件, 覆盖条目, 被覆盖顶层目录)。
# 依据见文件头注登记 C，新增登记须逐项注明依据。
SHADOW_ALLOWANCES = {
    ("Domestic-Direct/Domestic-Direct_Domain.yaml",
     "DOMAIN-SUFFIX,pstatp.com", "TikTok"),
    ("Domestic-Direct/Domestic-Direct_Domain.yaml",
     "DOMAIN-SUFFIX,volces.com", "TikTok"),
    ("Domestic-Direct/Domestic-Direct_Domain.yaml",
     "DOMAIN-SUFFIX,qq.com", "LAN"),
    ("Github/Github_Domain.yaml",
     "DOMAIN-SUFFIX,github.io", "Domestic-Direct"),
    ("TikTok/TikTok_Process.yaml",
     "DOMAIN-SUFFIX,pstatp.com", "Domestic-Direct"),
    ("Telegram/Telegram_Domain.yaml",
     "DOMAIN-KEYWORD,telegram", "Meta"),
}


def rule_files(root: Path):
    files = []
    for p in sorted(root.glob("*/*.yaml")):
        if p.name.endswith(("_Domain.yaml", "_Process.yaml", "_IP.yaml")):
            files.append(p)
    return files


def line_entries(text: str):
    return [m.group(1).strip() for line in text.splitlines()
            if (m := ENTRY_LINE.match(line))]


def check_entry(entry: str):
    """返回错误字符串或 None。"""
    if entry.startswith("AND,"):
        if not re.fullmatch(r"AND,\(\(.+\)\)", entry):
            return "AND 复合规则格式不合法"
        inner = re.findall(r"\(([A-Z-]+),", entry)
        bad = [t for t in inner if t not in RULE_TYPES and t != "AND"]
        if bad:
            return f"AND 内层规则类型不在白名单：{bad}"
        return None
    if "," not in entry:
        return "条目缺少类型分隔符"
    rtype, value = entry.split(",", 1)
    if rtype not in RULE_TYPES:
        return f"规则类型不在白名单：{rtype}"
    if not value:
        return "条目值为空"
    # PROCESS-NAME 的桌面进程名可含空格（如 GitHub Desktop），其余类型不许
    if rtype != "PROCESS-NAME" and any(c.isspace() for c in value):
        return "条目值含空白"
    if rtype == "IP-CIDR":
        try:
            ipaddress.ip_network(value)  # 严格：主机位须为零
        except ValueError as e:
            return f"IP-CIDR 非法或非规范网络地址：{e}"
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".", help="仓库检出目录（默认当前目录）")
    ap.add_argument("--checksums", action="store_true", help="只输出逐文件 SHA-256")
    args = ap.parse_args()
    root = Path(args.root)
    files = rule_files(root)
    if not files:
        print("未找到规则文件，请在仓库检出目录运行。", file=sys.stderr)
        return 1
    if args.checksums:
        for p in files:
            digest = hashlib.sha256(p.read_bytes()).hexdigest()
            print(f"{digest}  {p.relative_to(root)}")
        return 0

    if yaml is None:
        print("提示：未安装 PyYAML，YAML 结构校验降级为严格行格式校验；"
              "其余校验照常执行。", file=sys.stderr)

    failures = 0
    total = 0
    all_entries = {}   # rel -> [entry, ...]
    nets = []          # (rel, ip_network, raw)
    for p in files:
        rel = str(p.relative_to(root))
        text = p.read_text(encoding="utf-8")
        errors = []
        header_n = None
        for line in text.splitlines()[:5]:
            m = HEADER_COUNT.search(line)
            if m:
                header_n = int(m.group(1))
                break
        entries = line_entries(text)
        # 3. YAML 结构
        if yaml is not None:
            try:
                doc = yaml.safe_load(text)
            except yaml.YAMLError as e:
                errors.append(f"YAML 解析失败：{e}")
                doc = None
            if doc is not None:
                if not isinstance(doc, dict) or not isinstance(doc.get("payload"), list):
                    errors.append("顶层结构不是含 payload 列表的映射")
                elif [str(x) for x in doc["payload"]] != entries:
                    errors.append("YAML payload 与行格式条目不一致")
        else:
            if "payload:" not in text:
                errors.append("缺少 payload: 段（降级行格式校验）")
        # 1. 头注条数
        if header_n != len(entries):
            errors.append(f"头注 {header_n} != 实数 {len(entries)}")
        # 2. 集内查重
        dup = len(entries) - len(set(entries))
        if dup:
            errors.append(f"集内重复 {dup} 条")
        # 4. 条目合法性
        for e in entries:
            err = check_entry(e)
            if err:
                errors.append(f"{e}：{err}")
            if e.startswith("IP-CIDR,"):
                try:
                    nets.append((rel, ipaddress.ip_network(e.split(",", 1)[1]), e))
                except ValueError:
                    pass  # 已在上方报错
        all_entries[rel] = entries
        total += len(entries)
        if errors:
            failures += 1
            print(f"FAIL {rel}:")
            for err in errors:
                print(f"  - {err}")
        else:
            print(f"OK  {rel}: 头注 {header_n} / 实数 {len(entries)} / 重复 0")

    # 5. 跨集冲突
    cross_errors = []
    occ = defaultdict(set)
    for rel, entries in all_entries.items():
        for e in set(entries):
            occ[e].add(rel)
    for e, fs in sorted(occ.items()):
        if len(fs) > 1 and len({f.split("/")[0] for f in fs}) > 1:
            cross_errors.append(f"跨厂商目录精确重复：{e} 出现在 {sorted(fs)}")
    # IP 包含：按 (版本, 起始地址) 排序后线性扫描包含关系
    nets_sorted = sorted(nets, key=lambda x: (x[1].version,
                                               int(x[1].network_address),
                                               -x[1].prefixlen))
    for i, (f1, n1, r1) in enumerate(nets_sorted):
        for f2, n2, r2 in nets_sorted[i + 1:]:
            if n2.version != n1.version or int(n2.network_address) > int(n1.broadcast_address):
                break
            if f1 == f2:
                continue
            if n2.subnet_of(n1):
                pair = (f2, f1)  # (被包含文件, 包含文件)
                if n1 == n2:
                    # 跨文件相等：同目录按登记 A 处理，其余按包含登记
                    if f1.split("/")[0] == f2.split("/")[0]:
                        continue
                if pair not in CONTAINMENT_ALLOWANCES:
                    cross_errors.append(
                        f"未登记的跨文件 IP 包含：{r2}（{f2}）落在 {r1}（{f1}）内")
    # 域名遮蔽：抽取域名条目（含 AND 复合规则的内层域名条件）
    dom = []  # (rel, 类型, 值, 原条目)
    for rel, entries in all_entries.items():
        for e in entries:
            if e.startswith("AND,"):
                for t, v in INNER_DOMAIN.findall(e):
                    if t in ("DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD"):
                        dom.append((rel, t, v, e))
            elif "," in e:
                t, v = e.split(",", 1)
                if t in ("DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD"):
                    dom.append((rel, t, v, e))
    # 后缀遮蔽：DOMAIN-SUFFIX 覆盖其自身及全部子域名（按祖先后缀查表）
    suffix_map = defaultdict(list)
    for rel, t, v, raw in dom:
        if t == "DOMAIN-SUFFIX":
            suffix_map[v].append((rel, raw))
    shadow_seen = set()
    for rel_b, t_b, v_b, raw_b in dom:
        if t_b == "DOMAIN-KEYWORD":
            continue
        parts = v_b.split(".")
        for i in range(len(parts)):
            s = ".".join(parts[i:])
            for rel_a, raw_a in suffix_map.get(s, []):
                if rel_a == rel_b or raw_a == raw_b:
                    continue  # 同文件不查；与覆盖条目完全相同的归精确重复查
                key = (rel_a, raw_a, rel_b, raw_b)
                if key in shadow_seen:
                    continue
                shadow_seen.add(key)
                if rel_a.split("/")[0] == rel_b.split("/")[0]:
                    continue  # 同目录：提取集模型设计内
                allow = (rel_a, f"DOMAIN-SUFFIX,{s}",
                         rel_b.split("/")[0])
                if allow not in SHADOW_ALLOWANCES:
                    cross_errors.append(
                        f"未登记的跨集域名后缀遮蔽：DOMAIN-SUFFIX,{s}"
                        f"（{rel_a}）覆盖 {raw_b}（{rel_b}）")
    # 关键词遮蔽：DOMAIN-KEYWORD 是被覆盖域名值的子串，单独一类
    for rel_a, t_a, v_a, raw_a in dom:
        if t_a != "DOMAIN-KEYWORD":
            continue
        for rel_b, t_b, v_b, raw_b in dom:
            if rel_a == rel_b or t_b == "DOMAIN-KEYWORD":
                continue
            if v_a not in v_b:
                continue
            if rel_a.split("/")[0] == rel_b.split("/")[0]:
                continue  # 同目录：提取集模型设计内
            allow = (rel_a, f"DOMAIN-KEYWORD,{v_a}",
                     rel_b.split("/")[0])
            if allow not in SHADOW_ALLOWANCES:
                cross_errors.append(
                    f"未登记的跨集关键词遮蔽：DOMAIN-KEYWORD,{v_a}"
                    f"（{rel_a}）覆盖 {raw_b}（{rel_b}）")
    for err in cross_errors:
        print(f"FAIL 跨集冲突: {err}")
    if cross_errors:
        failures += 1

    print(f"共 {len(files)} 份文件、{total} 条；失败 {failures} 份。")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
