# IO 契约 — 输入 / 输出 / 坐标系 / 产物 / 指标

新增方案必须遵守本文件，否则指标不可比。复制模板后按 `<...>` 占位符填写。

## 1 坐标系与单位

- TODO：输入数据的坐标系 / 单位（像素？米？归一化？）。
- TODO：输出必须使用什么坐标系 / 单位；若内部用别的坐标，适配器里必须反变换。
- 禁止把未对齐的输出直接交给评测。

## 2 输入

| 字段 | 类型 | 说明 |
|---|---|---|
| `<input_field>` | TODO | TODO |
| `id` | str | 样本 id，与 `data/processed/MANIFEST.json` 一致 |
| `variant` | str | 数据变体（风格 / 视角 / 分辨率等） |

## 3 输出（统一出口）

`src/sota_real_template/types.py::MethodResult`：

| 字段 | 类型 | 说明 |
|---|---|---|
| `method` | str | 方案名 |
| `dataset` | str | 数据集名 |
| `metrics` | dict[str, float] | 统一指标，键名见 §5 |
| `artifacts` | dict[str, str] | 产物路径（相对仓库根） |
| `notes` | str | 计时口径 / 失败模式 / 许可 |

## 4 产物路径

```
outputs/<method>/
├── metrics.json          # 本方案在本数据集上的指标
├── <artifact>            # 点云 / SVG / 网格 / 预测图等
docs/methods/<method>/
├── README.md             # 方法报告
├── paper/                # 论文 / 上游链接
├── results/              # metrics.json 归档 + README
└── data/                 # 输入与产物说明
docs/metrics/raw/summary.json   # 跨方案汇总
docs/figures/                   # 共享图
```

## 5 指标字段

| 字段 | 方向 | 说明 |
|---|---|---|
| `<primary_metric>` | ↑ | 主指标 |
| `<secondary_metric>` | ↑ / ↓ | 次指标 |
| `inference_s` | ↓ | 纯推理 3 次最小值，或端到端（必须标注） |
| `vram_peak_gb` | — | 峰值显存 |
| `failure` | — | 失败样本 id 与现象（写进 `notes`） |

## 6 新增方案的最小要求

1. 适配器 `src/.../methods/<name>.py`，`run(...) -> MethodResult`；
2. 输出满足 §1 的坐标系 / 单位；
3. 建 `docs/methods/<name>/` 四件套，写清输入 / 输出 / 预处理 / 计时口径 / 失败模式 / 许可；
4. 跑全量，`outputs/<name>/metrics.json` 归档到 `docs/methods/<name>/results/metrics.json`；
5. 更新根 `README.md` 榜单与 `docs/metrics/raw/summary.json`。
