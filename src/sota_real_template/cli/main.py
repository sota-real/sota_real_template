"""命令行入口：``sota-real-template {info,report}``。

- ``info``：打印仓库路径、数据目录与发现到的方案（含 stage / status）；
- ``report``：把 ``methods/*/results/metrics.json`` 汇总到 ``docs/metrics/raw/summary.json``。

复制模板后请同步改 pyproject 的 ``[project.scripts]``。
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from sota_real_template import __version__
from sota_real_template.paths import (
    data_dir,
    docs_dir,
    metrics_dir,
    methods_dir,
    repo_root,
)
from sota_real_template.registry import collect_metrics, list_methods


def write_summary(methods_root: Path | None = None) -> Path:
    summary = {"version": __version__, "methods": collect_metrics(methods_root)}
    target = metrics_dir() / "summary.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return target


def cmd_info(_: argparse.Namespace) -> int:
    print(f"sota_real_template {__version__}")
    print(f"repo   : {repo_root()}")
    print(f"data   : {data_dir()}")
    print(f"docs   : {docs_dir()}")
    print(f"methods: {methods_dir()}")
    methods = list_methods()
    if methods:
        for info in methods:
            print(f"  - {info.name:<24} stage={info.stage:<8} status={info.status:<11} {info.display_name}")
    else:
        print("  （尚未添加方案；复制 methods/_template/ 为 methods/<name>/ 开始）")
    return 0


def cmd_report(_: argparse.Namespace) -> int:
    target = write_summary()
    print(f"wrote {target.relative_to(repo_root())}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="sota-real-template", description="sota_real 实验模板 CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    info = sub.add_parser("info", help="打印路径与已发现的方案")
    info.set_defaults(func=cmd_info)

    report = sub.add_parser("report", help="汇总 methods/*/results/metrics.json 到 docs/metrics/raw/summary.json")
    report.set_defaults(func=cmd_report)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
