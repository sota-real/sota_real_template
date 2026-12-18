# 项目概况 — sota_real_<direction>

> 本页说明**这个项目是什么、数据从哪来、怎么评测与复现、目录怎么组织**。
> 当前结论、完整榜单与图像证据在根目录汇总报告：[../README.md](../README.md)。
>
> 占位符：`<direction>` 技术方向、`<task>` 任务一句话、`<dataset>` 数据集名、`<method>` 方案名。

## 1 定位

`sota_real` 系列中的 **`<direction>`** 方向。

> TODO：用 2–3 句话写清这个实验台要回答的工程问题，以及「按维度维护 SOTA」的原则。

## 2 任务定义

- 输入：TODO（数据形式、尺寸 / 格式、可能的变体）。
- 输出：TODO（统一格式、坐标系、单位）。
- 真值：TODO（GT 从哪来；是人工标注、规则生成还是伪参考）。
- 约束：TODO（需要哪些外部条件：位姿、相机类型、文本、图层……）。

## 3 数据

| 数据集 | 规模 | 内容 | 说明 |
|---|---|---|---|
| `<dataset>` | TODO | TODO | TODO |

- 来源：TODO（必须是公开可下载；写到 `data/raw/SOURCES.json`）。
- 许可：TODO（再分发限制写清楚）。
- 预览图：`docs/figures/data_<id>.png`。

## 4 评测口径

| 指标 | 定义 | 方向 | 备注 |
|---|---|---|---|
| `<primary_metric>` | TODO | ↑ / ↓ | 主指标 |
| `<secondary_metric>` | TODO | ↑ / ↓ | 次指标，防止只挑一个 |
| `inference_s` | TODO（纯推理 / 端到端） | ↓ | 注明是否含预处理 |
| `vram_peak_gb` | 峰值显存 | — | 服务方案必报 |

**判定规则**：新方案要「更好」，需在某一维度显著优势（精度相对提升 ≥ 20%，或速度快 ≥ 2×，或覆盖新输入类型），
且其他维度不回退 > 10%，并在全部固定数据集上成立。完整定义见 [io_contract.md](io_contract.md) 与 [../AGENTS.md](../AGENTS.md) §6。

## 5 流水线与统一对象

```
data/<dataset>/...
   │
   ├─► 预处理 ── TODO
   ├─► 方案 A（methods/<method_a>/adapter.py）── TODO
   ├─► 方案 B（methods/<method_b>/adapter.py）── TODO
   └─► 评估 ──── 统一 MethodResult · 统一指标 · 统一对比图
```

所有方案统一转换为 `MethodResult`（见 `src/sota_real_template/types.py`），再使用同一套指标与渲染。

## 6 目录结构

```
sota_real_<direction>/
├── README.md                 # 汇总报告（先看这个）
├── AGENTS.md                 # 维护手册 / 评测契约 / checklist
├── docs/
│   ├── overview.md           # 本页
│   ├── io_contract.md        # 输入 / 输出 / 坐标 / 指标契约
│   ├── figures/              # 共享图 + INDEX.md
│   ├── metrics/raw/          # summary.json
│   ├── upstream/             # 上游资料索引
│   ├── appendix/             # 附录索引（status=appendix）
│   └── papers/               # 背景论文
├── methods/                  # 每个方案一个自包含文件夹
│   ├── _template/            # 新方案模板
│   └── <name>/               # method.json + adapter.py + README.md + paper/ + results/ + data/ + outputs/ + weights/
├── data/raw/  data/processed/
├── src/sota_real_<direction>/
├── tests/
├── scripts/
└── outputs/  third_party/    # 共享缓存 / 第三方源码（不入库）
```

## 7 复现

```bash
uv sync --extra dev
python scripts/fetch_data.py --check
python scripts/build_dataset.py
PYTHONPATH=src uv run python -m sota_real_<direction>.cli.main report
PYTHONPATH=src uv run pytest tests -q
```

## 8 相关文档

| 想了解 | 读这份 |
|---|---|
| 当前哪个方案最好 | [../README.md](../README.md) |
| 输入 / 输出 / 指标字段 | [io_contract.md](io_contract.md) |
| 某个方案的做法、实测、局限 | [../methods/](../methods/) |
| 落选 / 未实测方案 | [appendix/](appendix/) |
| 上游资料 | [upstream/](upstream/) |
| 怎么继续找更好的方案 | [../AGENTS.md](../AGENTS.md) |

## 9 许可

TODO：代码许可、权重许可、数据许可分别写清。
