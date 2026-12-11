# 原始数据

只放**公开可下载**的数据，并附带 `SOURCES.json` 记录来源、大小、校验与许可。
保密 / 内部数据不得进入本目录。

## SOURCES.json 格式

```json
{
  "dataset": "<dataset>",
  "items": [
    {
      "id": "<sample-or-archive-id>",
      "url": "https://...",
      "path": "raw/<file>",
      "bytes": 123456,
      "sha256": "<hex>",
      "license": "<license>"
    }
  ]
}
```

- `path` 相对 `data/`（例如 `raw/sample_a.dwg`）；
- `sha256` 可用 `python -c "import hashlib,pathlib;print(hashlib.sha256(pathlib.Path('FILE').read_bytes()).hexdigest())"` 计算；
- 公开但不可再分发的数据，在 `license` 里写明，并把文件加入 `.gitignore`。

## 校验与下载

```bash
python scripts/fetch_data.py --list
python scripts/fetch_data.py --check
python scripts/fetch_data.py --download
```

下载后跑 `python scripts/build_dataset.py` 生成 `data/processed/`。
