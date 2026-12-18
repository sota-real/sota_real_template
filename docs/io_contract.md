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
| `method` | str | 方案名（= `methods/<name>/` 目录名 = `method.json.name`） |
| `dataset` | str | 数据集名 |
| `metrics` | dict[str, float] | 统一指标，键名见 §5 |
| `artifacts` | dict[str, str] | 产物路径（相对仓库根） |
| `notes` | str | 计时口径 / 失败模式 / 许可 |

## 4 产物路径（方案自包含）

```
methods/<name>/                 # 方案唯一事实来源
├── method.json                 # 元数据（name / display_name / stage / status / license）
├── adapter.py                  # run(...) -> MethodResult
├── README.md                   # 方法报告
├── paper/                      # 论文 / 上游链接 / UPSTREAM.md
├── results/                    # metrics.json 归档（入库）+ README
├── data/                       # 输入与产物说明
├── outputs/                    # 运行产物（gitignore）；paths.method_outputs_dir(name)
└── weights/                    # 权重（gitignore，可选）；paths.method_weights_dir(name)

docs/metrics/raw/summary.json   # 跨方案汇总（report 生成，读 methods/*/results/metrics.json）
docs/figures/                   # 共享对比图
```

- 方案运行产物禁止写到根 `outputs/`（根 `outputs/` 仅放跨方案共享缓存）。
- 删除方案 = 删除 `methods/<name>/` + 重跑 `report`；无需清理其他目录。

## 5 指标字段

| 字段 | 方向 | 说明 |
|---|---|---|
| `<primary_metric>` | ↑ | 主指标 |
| `<secondary_metric>` | ↑ / ↓ | 次指标 |
| `inference_s` | ↓ | 纯推理 3 次最小值，或端到端（必须标注） |
| `vram_peak_gb` | — | 峰值显存 |
| `failure` | — | 失败样本 id 与现象（写进 `notes`） |

## 6 新增方案的最小要求

1. 复制 `methods/_template/` 为 `methods/<name>/`（snake_case），改 `method.json` 与 `adapter.py`；
2. 输出满足 §1 的坐标系 / 单位；产物写 `paths.method_outputs_dir(name)`；
3. 写齐 `methods/<name>/README.md`（输入 / 输出 / 预处理 / 计时口径 / 失败模式 / 许可）与 `paper/`、`results/`、`data/` 说明；
4. 跑全量，`outputs/metrics.json` 归档到 `methods/<name>/results/metrics.json`；
5. 更新根 `README.md` 榜单并跑 `report` 生成 `docs/metrics/raw/summary.json`。
