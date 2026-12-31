#!/usr/bin/env python3
"""validate.py 负例自测（CI 与本地同口径）。

用法：在仓库检出目录运行 `python3 tests/selftest.py`。

做法：把分类目录的规则文件（目录自动发现：含 *_Domain/_Process/_IP.yaml
的顶层目录，与 validate.py 期望清单同源校验）与 scripts/validate.py
复制到临时目录，先断言干净副本校验 PASS；再逐个注入九类坏数据
（坏 YAML、坏 CIDR、未登记的跨集后缀遮蔽、未登记字节双侧遮蔽、
缺文件、头注条数错、集内重复、条目值格式坏、同文件遮蔽），断言
validate.py 均判 FAIL（退出码非 0）。负例只注入临时副本，仓库本体
零改动；临时目录用完即删。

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
FIXTURES = ROOT / "tests" / "fixtures"
HEADER_COUNT = re.compile(r"共\s*(\d+)\s*条")
RULE_SUFFIXES = ("_Domain.yaml", "_Process.yaml", "_IP.yaml")


def discover_dirs():
    """自动发现分类目录：顶层目录中含规则命名 yaml 者。

    与 validate.py 的 EXPECTED_FILES 互为校验：目录整类消失时，
    干净副本会因期望文件缺失而判 FAIL，正例即暴露。
    """
    dirs = []
    for d in sorted(ROOT.iterdir()):
        if not d.is_dir() or d.name.startswith(".") or d.name in (
                "scripts", "tests"):
            continue
        if any(p.name.endswith(RULE_SUFFIXES) for p in d.glob("*.yaml")):
            dirs.append(d.name)
    return dirs


def run_validate(root: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(root / "scripts" / "validate.py"),
         "--root", str(root)],
        capture_output=True, text=True)


def build_clean(tmp: Path) -> None:
    for d in discover_dirs():
        src = ROOT / d
        dst = tmp / d
        dst.mkdir(parents=True)
        for p in src.glob("*.yaml"):
            if p.name.endswith(RULE_SUFFIXES):
                shutil.copy2(p, dst / p.name)
    (tmp / "scripts").mkdir()
    shutil.copy2(ROOT / "scripts" / "validate.py", tmp / "scripts" / "validate.py")


def bump_header(lines, delta=1):
    for i, line in enumerate(lines[:5]):
        m = HEADER_COUNT.search(line)
        if m:
            lines[i] = line.replace(
                m.group(0), f"共 {int(m.group(1)) + delta} 条")
            return lines
    raise AssertionError("头注未找到条数")


def append_entry(tmp: Path, rel: str, entry: str) -> None:
    target = tmp / rel
    lines = bump_header(target.read_text(encoding="utf-8").splitlines())
    lines.append(entry)
    target.write_text("\n".join(lines) + "\n", encoding="utf-8")


def restore(tmp: Path, rel: str) -> None:
    shutil.copy2(ROOT / rel, tmp / rel)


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
        entry = (FIXTURES / "shadow_entry.txt").read_text(
            encoding="utf-8").rstrip("\n")  # 保留前导缩进，与 payload 条目同格式
        append_entry(tmp, "Spotify/Spotify_Domain.yaml", entry)
        cases.append(("未登记跨集后缀遮蔽", run_validate(tmp), "遮蔽"))
        restore(tmp, "Spotify/Spotify_Domain.yaml")
        # 用例 4：未登记字节双侧遮蔽
        append_entry(tmp, "Domestic-Direct/Domestic-Direct_Domain.yaml",
                     "  - DOMAIN-SUFFIX,foo.pstatp.com")
        cases.append(("未登记字节双侧遮蔽", run_validate(tmp), "遮蔽"))
        restore(tmp, "Domestic-Direct/Domestic-Direct_Domain.yaml")
        # 用例 5：缺文件（期望清单断言）
        missing = tmp / "Spotify" / "Spotify_IP.yaml"
        missing.rename(tmp / "Spotify_IP.yaml.bak")
        cases.append(("缺文件", run_validate(tmp), "期望文件缺失"))
        (tmp / "Spotify_IP.yaml.bak").rename(missing)
        # 用例 6：头注条数错（只改头注、不加条目）
        target = tmp / "Spotify" / "Spotify_Domain.yaml"
        lines = bump_header(target.read_text(encoding="utf-8").splitlines())
        target.write_text("\n".join(lines) + "\n", encoding="utf-8")
        cases.append(("头注条数错", run_validate(tmp), "头注"))
        restore(tmp, "Spotify/Spotify_Domain.yaml")
        # 用例 7：集内重复（复制一条既有条目，头注同步 +1）
        text = (ROOT / "Spotify" / "Spotify_Domain.yaml").read_text(
            encoding="utf-8")
        first_entry = next(line for line in text.splitlines()
                           if line.strip().startswith("- DOMAIN"))
        append_entry(tmp, "Spotify/Spotify_Domain.yaml", first_entry)
        cases.append(("集内重复", run_validate(tmp), "集内重复"))
        restore(tmp, "Spotify/Spotify_Domain.yaml")
        # 用例 8：条目值格式坏（域名含下划线）
        append_entry(tmp, "Spotify/Spotify_Domain.yaml",
                     "  - DOMAIN-SUFFIX,bad_example.com")
        cases.append(("条目值格式坏", run_validate(tmp), "下划线"))
        restore(tmp, "Spotify/Spotify_Domain.yaml")
        # 用例 9：同文件遮蔽（既有后缀下再加其子域后缀）
        suffix = next(
            line.strip().removeprefix("- DOMAIN-SUFFIX,")
            for line in text.splitlines()
            if line.strip().startswith("- DOMAIN-SUFFIX,"))
        append_entry(tmp, "Spotify/Spotify_Domain.yaml",
                     f"  - DOMAIN-SUFFIX,sub.{suffix}")
        cases.append(("同文件遮蔽", run_validate(tmp), "同文件后缀遮蔽"))
        restore(tmp, "Spotify/Spotify_Domain.yaml")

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
