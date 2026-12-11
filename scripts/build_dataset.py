"""把 raw 数据整理成统一格式，并写 processed manifest。

模板只做两件事：
1. 扫描 raw/，生成 processed/MANIFEST.json（来源 / 文件 / 大小 / 步骤）；
2. 留出 normalize() 钩子，复制模板后在这里实现真正的格式转换。

用法：
    python scripts/build_dataset.py
"""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def normalize(raw: Path, out: Path) -> list[dict]:
    """TODO: 在这里把原始数据转换成统一格式。

    建议输出：
    - 图像 / 点云 / 文本等统一命名（<id>_<variant>.<ext>）；
    - 一个逐条 manifest（id / 路径 / 尺寸 / 校验），供评测脚本读取；
    - 不要改写 raw/，只写 out/。
    """
    out.mkdir(parents=True, exist_ok=True)
    return []


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="构建统一格式数据集")
    parser.add_argument("--raw", default=str(ROOT / "data" / "raw"))
    parser.add_argument("--out", default=str(ROOT / "data" / "processed"))
    args = parser.parse_args(argv)

    raw, out = Path(args.raw), Path(args.out)
    sources = ROOT / "data" / "raw" / "SOURCES.json"
    source_ids = []
    if sources.is_file():
        source_ids = [item.get("id") for item in json.loads(sources.read_text(encoding="utf-8")).get("items", [])]

    files = sorted(
        p for p in raw.rglob("*") if p.is_file() and p.name not in {"SOURCES.json", "README.md"}
    )
    steps = normalize(raw, out)
    manifest = {
        "built": date.today().isoformat(),
        "source_ids": source_ids,
        "raw_files": [{"path": str(p.relative_to(raw)), "bytes": p.stat().st_size} for p in files],
        "steps": steps,
    }
    out.mkdir(parents=True, exist_ok=True)
    target = out / "MANIFEST.json"
    target.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"raw files: {len(files)}")
    print(f"wrote {target.relative_to(ROOT)}")
    print("TODO: 在 normalize() 里实现真正的格式转换与逐条 manifest")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
