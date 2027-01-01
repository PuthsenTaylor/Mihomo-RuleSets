#!/usr/bin/env python3
"""Mihomo-RuleSets 公开校验脚本。

在仓库检出目录运行：
    python3 scripts/validate.py              # 全量校验（见下）
    python3 scripts/validate.py --checksums  # 逐规则文件输出 SHA-256 校验和

校验内容：
  0. 期望文件清单：规则文件集合须与 EXPECTED_FILES（54 份）逐一
     相等——缺文件、多出不符合命名/层级的 yaml、错层级均判失败
     （.github/ 与 tests/fixtures/ 下的 yaml 为工程/夹具文件，不在此列）。
  1. 头注条数：每份文件头注写明的「共 N 条」与 payload 实数逐一相等。
  2. 集内查重：同一文件内不得有重复条目（大小写不敏感等价亦算重复）。
  3. YAML 结构：文件须能被 YAML 解析，顶层为含 payload 列表的映射，
     每条为字符串且规则类型在白名单内。无 PyYAML 时降级为严格行格式
     校验并明确提示（不静默跳过）；CI 会安装 PyYAML 做真解析。
  4. 条目合法性：IP-CIDR 须为规范网络地址（ipaddress 严格解析，
     含 IPv6）；域名类值不得含逗号、协议头、前导/尾随点、下划线
     或空白，标签须合法（单标签后缀与 punycode 为合法形态）；
     PROCESS-NAME 不得含逗号或首尾空白（桌面进程名可含内部空格，
     如 GitHub Desktop）。
  5. 遮蔽与包含：同文件后缀/关键词遮蔽、关键词遮关键词、IP 段
     包含（同文件与跨文件）默认判失败；跨文件精确重复、域名后缀/
     关键词跨目录遮蔽同样判失败，仅下述「设计内重合登记」放行，
     且登记须仍有现行实例（登记陈旧判失败）。

设计内重合登记（放行依据，新增登记须有设计依据并注明）：
  A. 同一厂商目录内的精确重复：提取集模型下，厂商父集与其自家提取
     子集同目录并存、条目重合属设计内（如 Google 与 YouTube/Gemini/
     YTMusic、Meta 与 Instagram/WhatsApp/Muse、Twitter 与 Grok、
     Github 与 Copilot）。跨厂商目录的精确重复不放行。
  D. 字节双侧全包含登记：登记于 BYTE_SHARED_SUFFIXES 的 197 条
     全球共用根域，在 TikTok_Domain 与 Domestic-Direct_Domain
     双侧同形在册，仅同形精确重复放行；TikTok 的 capcut
     关键词遮蔽 DD 的 capcut.cn 同属此登记。双侧子域遮蔽（如
     DD 侧 foo.pstatp.com 被 TikTok 的 pstatp.com 覆盖）不放行，
     其余跨目录精确重复与遮蔽仍判失败。新增双侧条目须先登记
     于此并注明依据。原登记 E（Overseas-Brands 双侧）已随该集
     2026-12-30 删除而移除，字母 E 留空防旧登记混淆。
  B. IP 包含登记：现行无跨文件 IP 包含实例（Spotify_IP 现行
     1 条 /32 不在 Google_IP 净段内）；登记保留为空集，跨文件
     IP 包含/相等一律不放行，新增须先登记依据。
  C. 域名遮蔽登记（后缀/关键词跨目录覆盖，同目录内属提取集模型
     设计内、直接放行）：
     - DD 的 qq.com 后缀覆盖 LAN 的 localhost.*.qq.com 条目：LAN
       与 DD 在配置中同为 DIRECT 出口，遮蔽不改变分流结果。放行
       范围仅限被覆盖值呈 localhost.<段>.qq.com 形态者，其余
       qq.com 子域遮蔽不放行。
     - 字节双侧全包含（用户 2026-12-30 裁定）：共用根域在 TikTok
       与 Domestic-Direct 双侧在册，见登记 D；顺序先海外后国内，
       DD 侧副本被遮蔽属设计内。
     - github.io 整段与普通品牌关键词已删除，不再设遮蔽放行。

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
# IP-ASN / PROCESS-PATH 不入 classical 集，系设计选择：ASN 由
# 配置直达行承载，落点、顺序与 no-resolve 可控，并避开客户端
# 支持差异（见根 README）。边界：classical 含 IP-ASN 时，备有
# ASN.mmdb 可正常加载，缺 ASN 数据库则整集不生效。两类均不在
# 白名单内：出现即判失败。
RULE_TYPES = {"DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "IP-CIDR",
              "PROCESS-NAME"}  # AND 复合规则本仓不设，不在白名单

# 期望规则文件清单（54 份）：新增/删除分类或独立集时，只改此处一处，
# 并同步根 README 文件清单与各集 README。清单外 yaml（.github/ 与
# tests/fixtures/ 除外）一律判失败，防错层级/错命名文件静默漏检。
EXPECTED_FILES = {
    "AI/AI_Domain.yaml",
    "AI/AI_IP.yaml",
    "AI/AI_Process.yaml",
    "Apple/Apple_Domain.yaml",
    "Apple/Apple_IP.yaml",
    "Apple/Apple_Process.yaml",
    "Disney/Disney_Domain.yaml",
    "Disney/Disney_IP.yaml",
    "Disney/Disney_Process.yaml",
    "Domestic-Direct/Domestic-Direct_Domain.yaml",
    "Domestic-Direct/Domestic-Direct_IP.yaml",
    "Domestic-Direct/Domestic-Direct_Process.yaml",
    "Emby/Emby_Domain.yaml",
    "Emby/Emby_Process.yaml",
    "Github/Copilot_Domain.yaml",
    "Github/Github_Domain.yaml",
    "Github/Github_IP.yaml",
    "Github/Github_Process.yaml",
    "Google/Gemini_Domain.yaml",
    "Google/Gemini_Process.yaml",
    "Google/Google_Domain.yaml",
    "Google/Google_IP.yaml",
    "Google/Google_Process.yaml",
    "Google/YTMusic_Domain.yaml",
    "Google/YTMusic_Process.yaml",
    "Google/YouTube_Domain.yaml",
    "Google/YouTube_Process.yaml",
    "LAN/LAN_Domain.yaml",
    "LAN/LAN_IP.yaml",
    "Meta/Instagram_Domain.yaml",
    "Meta/Instagram_Process.yaml",
    "Meta/Meta_Domain.yaml",
    "Meta/Meta_IP.yaml",
    "Meta/Meta_Process.yaml",
    "Meta/Muse_Domain.yaml",
    "Meta/Muse_Process.yaml",
    "Meta/WhatsApp_Domain.yaml",
    "Meta/WhatsApp_Process.yaml",
    "Netflix/Netflix_Domain.yaml",
    "Netflix/Netflix_IP.yaml",
    "Netflix/Netflix_Process.yaml",
    "Spotify/Spotify_Domain.yaml",
    "Spotify/Spotify_IP.yaml",
    "Spotify/Spotify_Process.yaml",
    "Telegram/Telegram_Domain.yaml",
    "Telegram/Telegram_IP.yaml",
    "Telegram/Telegram_Process.yaml",
    "TikTok/TikTok_Domain.yaml",
    "TikTok/TikTok_Process.yaml",
    "Twitter/Grok_Domain.yaml",
    "Twitter/Grok_Process.yaml",
    "Twitter/Twitter_Domain.yaml",
    "Twitter/Twitter_IP.yaml",
    "Twitter/Twitter_Process.yaml",
}

# 登记 B：(被包含文件, 包含文件)
CONTAINMENT_ALLOWANCES = set()  # 登记 B：现行空集

# 登记 D：字节全球共用根域双侧在册清单（2026-12-30 双侧全包含
# 审计定版，197 条；含存疑 9 条与 2027-01-01 补入的 gcloud 系
# 6 条、差集雷达第一轮补入的 isealsuite.com（飞连/SealSuite 共用
# 基础设施）与 applogcdn.com（字节遥测 CDN）2 条字节全球共用
# 基础设施，见 MAINTENANCE 内容 10）。
BYTE_SHARED_SUFFIXES = {
    "gcloudcstestonly.com",
    "gclouddolphin.com",
    "gcloudcache.com",
    "gcloudsvcs.com",
    "gcloudsdk.com",
    "gcloudcs.com",
    "larksuite.com.ttdns1.com",
    "larksuite.com.ttdns2.com",
    "lark-passport-qa-sg.net",
    "volcengine-api-test.com",
    "volcengineapi-test.com",
    "larkofficeapp-boe.com",
    "larkofficeapp-pre.com",
    "larksuiteimg-boe.com",
    "larksuiteimg-pre.com",
    "statuslarkoffice.com",
    "byte-edgeworker.com",
    "byteactivity11.com",
    "byteactivity12.com",
    "byteactivity13.com",
    "byteactivity14.com",
    "byteactivity15.com",
    "byteactivity16.com",
    "bytefcdnrd-tob.com",
    "bytewebservice.com",
    "volcengine-api.com",
    "bytehiservice.com",
    "bytevcloudapi.com",
    "larkofficeapp.com",
    "larkofficeboe.com",
    "larkofficecdn.com",
    "larkofficeimg.com",
    "larkofficepkg.com",
    "larkofficepre.com",
    "larksuite-pre.com",
    "volcengineapi.com",
    "activitybyte.com",
    "byteactivity.com",
    "byted-static.com",
    "bytedanceapi.com",
    "bytegeckoext.com",
    "bytemastatic.com",
    "bytertcmedia.com",
    "bytexservice.com",
    "ivolces-test.com",
    "larkmeetings.com",
    "larksuitecdn.com",
    "larksuiteimg.com",
    "searchpstatp.com",
    "thelarkcloud.com",
    "volcfcdnbyte.com",
    "volclivebyte.com",
    "byteacctimg.com",
    "byteadverts.com",
    "bytedeliver.com",
    "bytedsocial.com",
    "byteinspire.com",
    "bytetraffic.net",
    "bytetstatic.com",
    "bytetstatic.net",
    "coze-dns-01.com",
    "vcloud-byte.com",
    "volces-test.com",
    "bdactivity.com",
    "byted-dast.com",
    "bytedgames.com",
    "bytednsdoc.com",
    "bytefcdnrd.com",
    "bytegrowth.com",
    "bytespeech.com",
    "cozedeploy.com",
    "ctobsnssdk.com",
    "edge-byted.com",
    "emr-volces.com",
    "isealsuite.com",
    "larkoffice.com",
    "applogcdn.com",
    "byte-edge.com",
    "byte-gslb.com",
    "byte-test.com",
    "byte-test.net",
    "bytecdntp.com",
    "bytecloud.com",
    "byted-edu.com",
    "bytedance.com",
    "bytedance.net",
    "bytedance.org",
    "bytegecko.com",
    "bytegoofy.com",
    "bytelb000.net",
    "bytemaimg.com",
    "bytenewst.com",
    "bytetech.info",
    "bytexopen.com",
    "cozebuild.com",
    "larkcloud.com",
    "larkcloud.net",
    "larkrooms.com",
    "ttwebview.com",
    "byte-dns.com",
    "byte-dns.net",
    "byteacct.com",
    "bytecimg.com",
    "byted-ug.com",
    "bytedcdn.com",
    "bytedns1.com",
    "bytedns2.com",
    "bytedns3.com",
    "bytedns4.com",
    "bytedns5.com",
    "bytedns6.com",
    "bytedns7.com",
    "bytefast.net",
    "bytefcdn.com",
    "bytegqpo.net",
    "bytegslb.com",
    "byteimgc.com",
    "bytemedi.com",
    "byteorge.com",
    "bytesslb.net",
    "bytevalk.com",
    "zijieapi.com",
    "zijieapi.net",
    "zijiecdn.com",
    "zijiecdn.net",
    "zijieimg.com",
    "zijieimg.net",
    "zijieurl.com",
    "zijieurl.net",
    "zijiewap.com",
    "zijiewap.net",
    "bx0byte.com",
    "byte000.com",
    "byte008.com",
    "byte7bw.net",
    "byteapi.com",
    "bytecdn.com",
    "bytecdn.net",
    "bytedns.com",
    "bytedns.net",
    "bytefae.com",
    "bytehwm.com",
    "byteics.com",
    "byteics.net",
    "byteimg.com",
    "byteorg.com",
    "byteq5k.com",
    "byteq8u.net",
    "bytescm.com",
    "bytetcc.com",
    "bytetos.com",
    "bytevdn.com",
    "bytexns.com",
    "bytexns.net",
    "cozeapp.net",
    "cozecdn.com",
    "cozesdk.com",
    "ivolces.com",
    "byte00.com",
    "byte00.net",
    "byteac.com",
    "bytelb.com",
    "bytelb.net",
    "byteoc.com",
    "coze.email",
    "larkfn.com",
    "larkvc.com",
    "pstatp.com",
    "snssdk.com",
    "ttbyte.com",
    "ttbyte.net",
    "volces.com",
    "zjbyte.com",
    "zjbyte.net",
    "amemv.com",
    "amemv.net",
    "byted.org",
    "coze.site",
    "bfcdnbf.com",
    "bfcdnrd.com",
    "bfcdnsc.com",
    "bvfcdn.com",
    "bvfcdn2.com",
    "bvfcdn3.com",
    "bhgslb.com",
    "bplslb.com",
    "bvgslb.com",
    "ibytedapm.com",
    "bytedanceoss.net",
    "bytedancevod.com",
    "bytesmanager.com",
    "byte-ticket.com",
    "bytesfield.com",
    "bytesyscdn.com",
    "tobsnssdk.com",
    "byteperf.com",
    "byteapk.com",
}
BYTE_PAIR = {"TikTok/TikTok_Domain.yaml",
             "Domestic-Direct/Domestic-Direct_Domain.yaml"}
# 登记 C：域名遮蔽放行，键为 (覆盖文件, 覆盖条目, 被覆盖顶层目录)。
# 依据见文件头注登记 C，新增登记须逐项注明依据。
SHADOW_ALLOWANCES = {
    ("Domestic-Direct/Domestic-Direct_Domain.yaml",
     "DOMAIN-SUFFIX,qq.com", "LAN"),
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


LABEL = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?$")
KEYWORD_VALUE = re.compile(r"^[A-Za-z0-9.-]+$")


def check_entry(entry: str):
    """返回错误字符串或 None。"""
    if "," not in entry:
        return "条目缺少类型分隔符"
    rtype, value = entry.split(",", 1)
    if rtype not in RULE_TYPES:
        return f"规则类型不在白名单：{rtype}"
    if not value:
        return "条目值为空"
    if "," in value:
        return "条目值含逗号"
    if rtype == "PROCESS-NAME":
        # 桌面进程名可含内部空格（如 GitHub Desktop），首尾空白与
        # 控制字符不许
        if value != value.strip() or any(ord(c) < 32 for c in value):
            return "进程名含首尾空白或控制字符"
        return None
    if any(c.isspace() for c in value):
        return "条目值含空白"
    if rtype == "IP-CIDR":
        try:
            ipaddress.ip_network(value)  # 严格：主机位须为零
        except ValueError as e:
            return f"IP-CIDR 非法或非规范网络地址：{e}"
        return None
    # 域名类（DOMAIN / DOMAIN-SUFFIX / DOMAIN-KEYWORD）
    if "://" in value:
        return "域名值含协议头"
    if "_" in value:
        return "域名值含下划线"
    if value.startswith(".") or value.endswith("."):
        return "域名值含前导/尾随点"
    if ".." in value:
        return "域名值含空标签"
    if rtype == "DOMAIN-KEYWORD":
        # 关键词为子串匹配，允许点与首尾连字符（如 dualstack.apiproxy-）
        if not KEYWORD_VALUE.match(value):
            return "关键词值含非法字符"
        return None
    # DOMAIN / DOMAIN-SUFFIX：逐标签校验；单标签（品牌 TLD、LAN
    # 保留名）与 punycode（xn--…）均为合法形态
    for label in value.split("."):
        if not LABEL.match(label) or len(label) > 63:
            return f"域名标签非法：{label}"
    if len(value) > 253:
        return "域名值过长"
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
    # 0. 期望文件清单：缺文件、多出、错层级/错命名 yaml 均失败
    actual = {str(p.relative_to(root)) for p in files}
    file_set_errors = [f"期望文件缺失：{f}"
                       for f in sorted(EXPECTED_FILES - actual)]
    stray = set()
    for pattern in ("*.yaml", "*.yml"):
        for p in root.rglob(pattern):
            rel = str(p.relative_to(root))
            parts = Path(rel).parts
            if parts[0] == ".github" or parts[:2] == ("tests", "fixtures"):
                continue  # 工程/夹具文件，不在规则清单内
            if rel not in EXPECTED_FILES:
                stray.add(rel)
    file_set_errors += [f"清单外 yaml（错层级/错命名或未登记新文件）：{f}"
                        for f in sorted(stray)]
    if args.checksums:
        if file_set_errors:
            for err in file_set_errors:
                print(f"FAIL 期望文件清单: {err}", file=sys.stderr)
            return 1
        for p in files:
            digest = hashlib.sha256(p.read_bytes()).hexdigest()
            print(f"{digest}  {p.relative_to(root)}")
        return 0

    if yaml is None:
        print("提示：未安装 PyYAML，YAML 结构校验降级为严格行格式校验；"
              "其余校验照常执行。", file=sys.stderr)

    failures = 0
    if file_set_errors:
        failures += 1
        for err in file_set_errors:
            print(f"FAIL 期望文件清单: {err}")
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
        # 2. 集内查重（大小写不敏感：域名/进程名等价即重复）
        seen = {}
        for e in entries:
            key = e.lower()
            if key in seen:
                errors.append(f"集内重复：{e}（与 {seen[key]} 等价）")
            else:
                seen[key] = e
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

    # 5. 遮蔽与包含（同文件 + 跨集）
    cross_errors = []
    # 5a. 同文件遮蔽/包含：后缀遮域名/后缀、关键词遮域名/后缀/关键词、
    # IP 段包含，均判失败（现行全仓实测为 0）
    for rel, entries in all_entries.items():
        dom_entries = [(e.split(",", 1)[0], e.split(",", 1)[1], e)
                       for e in entries if "," in e
                       and e.split(",", 1)[0].startswith("DOMAIN")]
        suffix_values = {v.lower() for t, v, _ in dom_entries
                         if t == "DOMAIN-SUFFIX"}
        for t, v, raw in dom_entries:
            if t == "DOMAIN-KEYWORD":
                continue
            parts = v.lower().split(".")
            for i in range(1, len(parts)):
                anc = ".".join(parts[i:])
                if anc in suffix_values:
                    cross_errors.append(
                        f"同文件后缀遮蔽：DOMAIN-SUFFIX,{anc} 覆盖 {raw}（{rel}）")
            if t == "DOMAIN" and v.lower() in suffix_values:
                cross_errors.append(
                    f"同文件后缀遮蔽：DOMAIN-SUFFIX,{v.lower()} 覆盖 {raw}（{rel}）")
        keywords = [(v.lower(), raw) for t, v, raw in dom_entries
                    if t == "DOMAIN-KEYWORD"]
        for kw, kw_raw in keywords:
            for t, v, raw in dom_entries:
                if raw == kw_raw:
                    continue
                if kw in v.lower():
                    cross_errors.append(
                        f"同文件关键词遮蔽：{kw_raw} 覆盖 {raw}（{rel}）")
    nets_by_file = defaultdict(list)
    for rel, net, raw in nets:
        nets_by_file[rel].append((net, raw))
    for rel, file_nets in nets_by_file.items():
        ordered = sorted(file_nets, key=lambda x: (x[0].version,
                                                   int(x[0].network_address),
                                                   -x[0].prefixlen))
        for i, (n1, r1) in enumerate(ordered):
            for n2, r2 in ordered[i + 1:]:
                if n2.version != n1.version or \
                        int(n2.network_address) > int(n1.broadcast_address):
                    break
                if n2.subnet_of(n1) and r1 != r2:
                    cross_errors.append(
                        f"同文件 IP 包含：{r2} 落在 {r1} 内（{rel}）")
    occ = defaultdict(set)
    for rel, entries in all_entries.items():
        for e in set(entries):
            occ[e.lower()].add(rel)
    for e, fs in sorted(occ.items()):
        if len(fs) > 1 and len({f.split("/")[0] for f in fs}) > 1:
            if fs == BYTE_PAIR and e.startswith("domain-suffix,") \
                    and e.split(",", 1)[1] in BYTE_SHARED_SUFFIXES:
                continue  # 登记 D：字节双侧在册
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
    # 域名遮蔽：抽取域名条目
    dom = []  # (rel, 类型, 值, 原条目)
    for rel, entries in all_entries.items():
        for e in entries:
            if "," in e:
                t, v = e.split(",", 1)
                if t in ("DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD"):
                    dom.append((rel, t, v, e))
    # 后缀遮蔽：DOMAIN-SUFFIX 覆盖其自身及全部子域名（按祖先后缀查表）
    suffix_map = defaultdict(list)
    for rel, t, v, raw in dom:
        if t == "DOMAIN-SUFFIX":
            suffix_map[v.lower()].append((rel, raw))
    shadow_seen = set()
    for rel_b, t_b, v_b, raw_b in dom:
        if t_b == "DOMAIN-KEYWORD":
            continue
        parts = v_b.lower().split(".")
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
                # 登记 C 收窄：qq.com 放行仅限 localhost.<段>.qq.com 形态
                qq_ok = s == "qq.com" and re.fullmatch(
                    r"localhost\..+\.qq\.com", v_b.lower())
                if allow not in SHADOW_ALLOWANCES or (s == "qq.com" and not qq_ok):
                    cross_errors.append(
                        f"未登记的跨集域名后缀遮蔽：DOMAIN-SUFFIX,{s}"
                        f"（{rel_a}）覆盖 {raw_b}（{rel_b}）")
    # 关键词遮蔽：DOMAIN-KEYWORD 是被覆盖值（域名/后缀/关键词）的子串
    for rel_a, t_a, v_a, raw_a in dom:
        if t_a != "DOMAIN-KEYWORD":
            continue
        for rel_b, t_b, v_b, raw_b in dom:
            if rel_a == rel_b:
                continue  # 同文件归 5a 查
            if v_a.lower() == v_b.lower():
                continue  # 完全相同归精确重复查
            if v_a.lower() not in v_b.lower():
                continue
            if rel_a.split("/")[0] == rel_b.split("/")[0]:
                continue  # 同目录：提取集模型设计内
            allow = (rel_a, f"DOMAIN-KEYWORD,{v_a}",
                     rel_b.split("/")[0])
            if {rel_a, rel_b} == BYTE_PAIR and v_a == "capcut" \
                    and v_b == "capcut.cn":
                continue  # 登记 D：capcut 关键词先命中，DD 副本在册
            if allow not in SHADOW_ALLOWANCES:
                cross_errors.append(
                    f"未登记的跨集关键词遮蔽：DOMAIN-KEYWORD,{v_a}"
                    f"（{rel_a}）覆盖 {raw_b}（{rel_b}）")
    # 5b. 登记还在校验：放行登记须仍有现行实例，登记陈旧判失败
    entry_sets = {rel: {e.lower() for e in entries}
                  for rel, entries in all_entries.items()}
    for suffix in sorted(BYTE_SHARED_SUFFIXES):
        entry = f"domain-suffix,{suffix}"
        missing = [f for f in sorted(BYTE_PAIR)
                   if entry not in entry_sets.get(f, set())]
        if missing:
            cross_errors.append(
                f"登记 D 陈旧：{suffix} 未双侧在册（缺 {missing}），"
                "请更新条目或登记")
    qq_entry = "domain-suffix,qq.com"
    lan_localhost_qq = [e for e in all_entries.get("LAN/LAN_Domain.yaml", [])
                        if "," in e and re.fullmatch(
                            r"localhost\..+\.qq\.com",
                            e.split(",", 1)[1].lower())]
    if qq_entry not in entry_sets.get(
            "Domestic-Direct/Domestic-Direct_Domain.yaml", set()) \
            or not lan_localhost_qq:
        cross_errors.append(
            "登记 C 陈旧：qq.com 放行无现行实例"
            "（DD 须有 DOMAIN-SUFFIX,qq.com 且 LAN 须有 "
            "localhost.<段>.qq.com 条目），请更新条目或登记")
    if "domain-keyword,capcut" not in entry_sets.get(
            "TikTok/TikTok_Domain.yaml", set()) \
            or "domain-suffix,capcut.cn" not in entry_sets.get(
                "Domestic-Direct/Domestic-Direct_Domain.yaml", set()):
        cross_errors.append(
            "登记 D 陈旧：capcut 放行无现行实例"
            "（TikTok 须有 DOMAIN-KEYWORD,capcut 且 DD 须有 "
            "DOMAIN-SUFFIX,capcut.cn），请更新条目或登记")
    for err in cross_errors:
        print(f"FAIL 跨集冲突: {err}")
    if cross_errors:
        failures += 1

    print(f"共 {len(files)} 份文件、{total} 条；失败 {failures} 份。")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
