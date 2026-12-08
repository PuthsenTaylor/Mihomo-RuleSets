#!/usr/bin/env python3
"""Mihomo-RuleSets 公开校验脚本（标准库，无第三方依赖）。

在仓库检出目录运行：
    python3 scripts/validate.py              # 头注条数 vs payload 实数 + 集内查重
    python3 scripts/validate.py --checksums  # 逐文件输出 SHA-256 校验和

校验口径：每份规则文件头注写明的「共 N 条」，必须与 payload 段的条目行数
逐一相等；同一文件内不得有完全重复的条目行。任一不过，退出码为 1。
"""
import argparse
import hashlib
import re
import sys
from pathlib import Path

HEADER_COUNT = re.compile(r"共\s*(\d+)\s*条")
ENTRY = re.compile(r"^\s+-\s+\S")


def rule_files(root: Path):
    files = []
    for p in sorted(root.glob("*/*.yaml")):
        if p.name.endswith(("_Domain.yaml", "_Process.yaml", "_IP.yaml")):
            files.append(p)
    return files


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
    failures = 0
    total = 0
    for p in files:
        text = p.read_text(encoding="utf-8")
        lines = text.splitlines()
        header_n = None
        for line in lines[:5]:
            m = HEADER_COUNT.search(line)
            if m:
                header_n = int(m.group(1))
                break
        entries = [l.strip() for l in lines if ENTRY.match(l)]
        dup = len(entries) - len(set(entries))
        total += len(entries)
        ok = header_n == len(entries) and dup == 0
        if not ok:
            failures += 1
        print(f"{'OK ' if ok else 'FAIL'} {p.relative_to(root)}: 头注 {header_n} / 实数 {len(entries)} / 重复 {dup}")
    print(f"共 {len(files)} 份文件、{total} 条；失败 {failures} 份。")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
