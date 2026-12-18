# 数据与产物

本方案不单独复制数据集；输入数据统一来自仓库共享的 `data/`，本方案的运行产物与权重写本目录下：

| 类型 | 路径 | 说明 |
|---|---|---|
| 输入数据 | `data/raw/`、`data/processed/`（共享） | 口径见 `docs/io_contract.md` |
| 运行产物 | `methods/<method>/outputs/` | 已 gitignore；路径经 `paths.method_outputs_dir()` 获取 |
| 权重 | `methods/<method>/weights/` | 已 gitignore；路径经 `paths.method_weights_dir()` 获取 |
| 指标归档 | `methods/<method>/results/metrics.json` | 入库，由产出归档 |

## 本方案专属说明

- TODO：预处理 / 变体 / 产物文件列表；若额外下载了方案专属数据，记录来源与许可。
