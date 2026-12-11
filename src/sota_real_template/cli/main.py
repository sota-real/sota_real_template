"""命令行入口：``sota-real-template {info,report}``。

- ``info``：打印仓库路径与已产出的方法；
- ``report``：把 ``outputs/*/metrics.json`` 汇总到 ``docs/metrics/raw/summary.json``。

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
    outputs_dir,
    repo_root,
    weights_dir,
)


def collect_metrics(outputs: Path | None = None) -> dict:
    """汇总 outputs/<method>/metrics.json；缺失的文件跳过。"""
    root = outputs or outputs_dir()
    methods: dict[str, object] = {}
    if root.is_dir():
        for child in sorted(root.iterdir()):
            metrics_file = child / "metrics.json"
            if child.is_dir() and metrics_file.is_file():
                methods[child.name] = json.loads(metrics_file.read_text(encoding="utf-8"))
    return {"version": __version__, "methods": methods}


def write_summary(outputs: Path | None = None) -> Path:
    summary = collect_metrics(outputs)
    target = metrics_dir() / "summary.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return target


def cmd_info(_: argparse.Namespace) -> int:
    print(f"sota_real_template {__version__}")
    print(f"repo   : {repo_root()}")
    print(f"data   : {data_dir()}")
    print(f"outputs: {outputs_dir()}")
    print(f"docs   : {docs_dir()}")
    print(f"weights: {weights_dir()}")
    methods = collect_metrics()["methods"]
    print(f"methods: {', '.join(methods) if methods else '（尚未产出 metrics.json）'}")
    return 0


def cmd_report(_: argparse.Namespace) -> int:
    target = write_summary()
    print(f"wrote {target.relative_to(repo_root())}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="sota-real-template", description="sota_real 实验模板 CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    info = sub.add_parser("info", help="打印路径与已产出的方法")
    info.set_defaults(func=cmd_info)

    report = sub.add_parser("report", help="汇总 outputs/*/metrics.json 到 docs/metrics/raw/summary.json")
    report.set_defaults(func=cmd_report)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
