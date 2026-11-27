"""Zero-dependency Chinese thesis GB/T 7714 reference formatter & formatting checker."""

from __future__ import annotations

import argparse
import json


def format_gbt7714(author: str, title: str, journal: str, year: str, vol: str = "") -> str:
    v = f", {vol}" if vol else ""
    return f"{author}. {title}[J]. {journal}, {year}{v}."


def self_test() -> int:
    out = format_gbt7714("张三", "大模型Agent研究", "计算机学报", "2026", "49(1)")
    assert out == "张三. 大模型Agent研究[J]. 计算机学报, 2026, 49(1).", out
    print("cn-thesis-checker --self-test PASSED")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="GB/T 7714 Reference Formatter")
    p.add_argument("--author", default="张三")
    p.add_argument("--title", default="论文标题")
    p.add_argument("--journal", default="期刊名称")
    p.add_argument("--year", default="2026")
    p.add_argument("--vol", default="")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test:
        return self_test()
    print(json.dumps({"formatted": format_gbt7714(args.author, args.title, args.journal, args.year, args.vol)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
