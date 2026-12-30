#!/usr/bin/env python3
"""validate.py 负例自测（CI 与本地同口径）。

用法：在仓库检出目录运行 `python3 tests/selftest.py`。

做法：把 15 个分类目录的规则文件与 scripts/validate.py 复制到临时目录，
先断言干净副本校验 PASS；再逐个注入五类坏数据
（坏 YAML、坏 CIDR、未登记的跨集后缀遮蔽、未登记字节双侧遮蔽、未登记海外品牌遮蔽），断言 validate.py 均判 FAIL
（退出码非 0）。负例只注入临时副本，仓库本体零改动；临时目录用完即删。

需要 PyYAML（坏 YAML 用例靠真解析判负；CI 以 --require-hashes 安装）。
无 PyYAML 时本脚本直接报错退出，不降级放行。
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIRS = ["LAN", "Google", "Apple", "Netflix", "Disney", "Emby", "TikTok",
        "Spotify", "Telegram", "Meta", "Twitter", "Github", "AI",
        "Domestic-Direct", "Overseas-Brands"]
FIXTURES = ROOT / "tests" / "fixtures"
HEADER_COUNT = re.compile(r"共\s*(\d+)\s*条")


def run_validate(root: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(root / "scripts" / "validate.py"),
         "--root", str(root)],
        capture_output=True, text=True)


def build_clean(tmp: Path) -> None:
    for d in DIRS:
        src = ROOT / d
        dst = tmp / d
        dst.mkdir(parents=True)
        for p in src.glob("*.yaml"):
            if p.name.endswith(("_Domain.yaml", "_Process.yaml", "_IP.yaml")):
                shutil.copy2(p, dst / p.name)
    (tmp / "scripts").mkdir()
    shutil.copy2(ROOT / "scripts" / "validate.py", tmp / "scripts" / "validate.py")


def main() -> int:
    try:
        import yaml  # noqa: F401
    except ImportError:
        print("FAIL 自测前置：未安装 PyYAML，坏 YAML 用例无法按真解析口径判定。",
              file=sys.stderr)
        return 1

    failures = 0
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td) / "repo"
        tmp.mkdir()
        build_clean(tmp)

        r = run_validate(tmp)
        if r.returncode == 0:
            print("PASS 正例：干净副本校验通过")
        else:
            failures += 1
            print("FAIL 正例：干净副本未通过校验")
            print(r.stdout[-2000:], r.stderr[-500:])

        cases = []
        # 用例 1：坏 YAML（Tab 缩进损坏结构）
        (tmp / "ZDemo").mkdir()
        shutil.copy2(FIXTURES / "bad_yaml" / "ZDemo_Domain.yaml",
                     tmp / "ZDemo" / "ZDemo_Domain.yaml")
        cases.append(("坏 YAML", run_validate(tmp), "YAML"))
        shutil.rmtree(tmp / "ZDemo")
        # 用例 2：坏 CIDR
        (tmp / "ZDemo").mkdir()
        shutil.copy2(FIXTURES / "bad_cidr" / "ZDemo_IP.yaml",
                     tmp / "ZDemo" / "ZDemo_IP.yaml")
        cases.append(("坏 CIDR", run_validate(tmp), "IP-CIDR"))
        shutil.rmtree(tmp / "ZDemo")
        # 用例 3：未登记跨集后缀遮蔽（往 Spotify_Domain 塞 googleapis.com 后缀）
        target = tmp / "Spotify" / "Spotify_Domain.yaml"
        text = target.read_text(encoding="utf-8")
        entry = (FIXTURES / "shadow_entry.txt").read_text(
            encoding="utf-8").rstrip("\n")  # 保留前导缩进，与 payload 条目同格式
        lines = text.splitlines()
        for i, line in enumerate(lines[:5]):
            m = HEADER_COUNT.search(line)
            if m:
                lines[i] = line.replace(
                    m.group(0), f"共 {int(m.group(1)) + 1} 条")
                break
        lines.append(entry)
        target.write_text("\n".join(lines) + "\n", encoding="utf-8")
        cases.append(("未登记跨集后缀遮蔽", run_validate(tmp), "遮蔽"))
        # 还原 Spotify 文件，再注入未登记字节双侧遮蔽负例
        shutil.copy2(ROOT / "Spotify" / "Spotify_Domain.yaml",
                     tmp / "Spotify" / "Spotify_Domain.yaml")
        target = tmp / "Domestic-Direct" / "Domestic-Direct_Domain.yaml"
        text = target.read_text(encoding="utf-8")
        lines = text.splitlines()
        for i, line in enumerate(lines[:5]):
            m = HEADER_COUNT.search(line)
            if m:
                lines[i] = line.replace(
                    m.group(0), f"共 {int(m.group(1)) + 1} 条")
                break
        lines.append("  - DOMAIN-SUFFIX,foo.pstatp.com")
        target.write_text("\n".join(lines) + "\n", encoding="utf-8")
        cases.append(("未登记字节双侧遮蔽", run_validate(tmp), "遮蔽"))
        # 还原 DD 文件，再注入未登记海外品牌遮蔽负例：
        # foo.qq.com 不在登记 E 具名主机清单内，须被判 FAIL
        shutil.copy2(ROOT / "Domestic-Direct" / "Domestic-Direct_Domain.yaml",
                     tmp / "Domestic-Direct" / "Domestic-Direct_Domain.yaml")
        target = tmp / "Overseas-Brands" / "Overseas-Brands_Domain.yaml"
        text = target.read_text(encoding="utf-8")
        lines = text.splitlines()
        for i, line in enumerate(lines[:5]):
            m = HEADER_COUNT.search(line)
            if m:
                lines[i] = line.replace(
                    m.group(0), f"共 {int(m.group(1)) + 1} 条")
                break
        lines.append("  - DOMAIN,foo.qq.com")
        target.write_text("\n".join(lines) + "\n", encoding="utf-8")
        cases.append(("未登记海外品牌遮蔽", run_validate(tmp), "遮蔽"))

        for name, r, keyword in cases:
            if r.returncode != 0 and keyword in r.stdout:
                print(f"PASS 负例：{name} 已被判 FAIL")
            else:
                failures += 1
                print(f"FAIL 负例：{name} 未被正确判 FAIL"
                      f"（退出码 {r.returncode}）")
                print(r.stdout[-2000:], r.stderr[-500:])

    print(f"自测结束：失败 {failures} 项。")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
