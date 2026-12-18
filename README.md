# sota_real_template — SOTA 实验项目模板 描述实际试验用途(真实更新日期)

> `sota_real` 系列的**方向无关**实验模板。复制一份、改名为 `sota_real_<direction>`、填入数据与方案，
> 让 AI 按 [AGENTS.md](AGENTS.md) 持续维护「**当前时间点各维度最优**」的结论。

本模板把真实项目里验证过的组织方式固化成骨架：

- **根 `README.md` = 汇总报告**（试验用途和日期 + 结论 + 榜单 + 带图对比），打开就能看结论；
- **`docs/overview.md` = 项目概况**（目标 / 数据 / 评测口径 / 复现 / 目录结构），README 顶部链接过去；
- **`methods/<name>/` = 每个方案一个自包含文件夹**，固定 `method.json + adapter.py + README.md + paper/ + results/ + data/`；
  代码、文档、论文、指标归档、运行产物（`outputs/`）、权重（`weights/`）都在同一个目录里；
- **共享资产集中放**：`data/` 评测集、`docs/` 项目级文档与对比图、`scripts/` 数据/报告脚本、`src/` 公共代码；
- **`AGENTS.md` = AI 接手手册**，写清铁律、目录契约、接入/删除流程、评测契约与交付 checklist。

---

## 1 快速开始（复制后 6 步）

```bash
# 1) 复制模板到一个新方向
cp -r sota_real_template ../sota_real_<direction>
cd ../sota_real_<direction>
rm -rf .git .pytest_cache .ruff_cache

# 2) 按 §3 的替换清单改名

# 3) 填数据：编辑 data/raw/SOURCES.json，然后
python scripts/fetch_data.py --check
python scripts/fetch_data.py --download

# 4) 构建统一格式（在 scripts/build_dataset.py::normalize 里实现转换）
python scripts/build_dataset.py

# 5) 接第一个方案：cp -r methods/_template methods/<method>，改 method.json 与 adapter.py
#    跑出 methods/<method>/outputs/metrics.json 并归档到 methods/<method>/results/metrics.json
PYTHONPATH=src uv run python -m sota_real_<direction>.cli.main report

# 6) 写报告：根 README.md（汇总）+ methods/<method>/README.md（单方案）+ docs/overview.md（概况）
python scripts/make_figures.py     # 图件索引 + 链接自检
```

---

## 2 目录结构

```
sota_real_<direction>/
├── README.md                 # 汇总报告（结论 / 榜单 / 带图对比）——最终交付的主文档
├── AGENTS.md                 # AI 接手手册：铁律 / 目录契约 / 接入流程 / 评测契约 / checklist
├── CITATION.cff  LICENSE  .gitignore  .python-version  pyproject.toml
├── methods/                  # 每个方案一个自包含文件夹（唯一事实来源）
│   ├── _template/            # 方案模板：method.json + adapter.py + README.md + paper/ + results/ + data/
│   └── <name>/               # snake_case 方案名
│       ├── method.json       # 元数据：name / display_name / stage / status / license / paper / adapter
│       ├── adapter.py        # 唯一入口 run(...) -> MethodResult
│       ├── README.md         # 方法 / 实测 / 优缺点 / 适用 / 复现
│       ├── paper/            # 论文 PDF 与出处（或 UPSTREAM.md）
│       ├── results/          # metrics.json 归档（入库，report 的唯一输入）
│       ├── data/             # 输入与产物路径说明
│       ├── outputs/          # 运行产物（gitignore）
│       └── weights/          # 权重（gitignore，可选）
├── docs/                     # 共享文档与跨方案证据
│   ├── overview.md           # 项目概况（README 顶部链接到它）
│   ├── io_contract.md        # 输入 / 输出 / 坐标 / 产物路径 / 指标字段契约
│   ├── README.md             # 文档索引
│   ├── figures/              # 共享汇总图（data_* / compare_* / montage_*）
│   ├── metrics/raw/          # 跨方案汇总指标（summary.json）
│   ├── upstream/README.md    # 上游资料索引（正文在各方案 paper/UPSTREAM.md）
│   ├── appendix/README.md    # 附录索引（status=appendix 的方案）
│   └── papers/               # 未归属单一方案的背景论文
├── data/
│   ├── raw/                  # 原始数据 + SOURCES.json（URL / SHA256 / 许可）
│   └── processed/            # 统一格式 + MANIFEST.json
├── outputs/                  # 跨方案共享缓存（gitignore；方案产物不写这里）
├── third_party/              # 第三方源码（gitignore，可选）
├── scripts/
│   ├── fetch_data.py         # 按 SOURCES.json 下载 / 校验
│   ├── build_dataset.py      # raw → processed（含 normalize 钩子）
│   └── make_figures.py       # 图件索引 + 链接自检
├── src/sota_real_template/
│   ├── paths.py              # 统一路径与环境变量（methods_dir / method_outputs_dir ...）
│   ├── registry.py           # 方案发现：扫描 methods/*/method.json、按路径加载 adapter.py
│   ├── types.py              # MethodResult：所有方案的统一出口
│   └── cli/main.py           # sota-real-template {info,report}
└── tests/test_smoke.py  tests/test_methods_contract.py
```

---

## 3 复制后替换清单

| 占位符 / 旧名 | 替换为 | 出现位置 |
|---|---|---|
| `sota_real_template` | `sota_real_<direction>` | 目录 `src/sota_real_template/`、所有 `import`、`pyproject.toml` |
| `sota-real-template` | `sota-real-<direction>` | `pyproject.toml [project.scripts]`、文档命令 |
| `SOTA_REAL_TEMPLATE` | `SOTA_REAL_<DIRECTION>` | `src/.../paths.py::ENV_PREFIX`、文档环境变量 |
| `<direction>` | 技术方向（如 `defect_detection`） | README / AGENTS / docs / CITATION |
| `<dataset>` | 数据集名 | overview / io_contract / data |
| `<method>` | 方案名（snake_case，如 `yolov8s_seg`） | `methods/<name>/`、`method.json`、README 榜单 |
| `<your-name>` | 作者 | `pyproject.toml`、`LICENSE`、`CITATION.cff` |

> 改完跑 `PYTHONPATH=src uv run pytest tests -q` 与 `python scripts/make_figures.py`，确认包名与链接都正确。

---

## 4 模板自检

```bash
uv sync --extra dev
PYTHONPATH=src uv run pytest tests -q          # 冒烟 + 方案契约测试
PYTHONPATH=src uv run python -m sota_real_template.cli.main info
python scripts/make_figures.py                 # 生成 docs/figures/INDEX.md 并检查链接
```

模板本身不含真实数据与结论；**不要**把示例数字写进新项目的报告。

---

## 5 AI 使用方式

1. 把 [AGENTS.md](AGENTS.md) 作为接手说明（system prompt 或首条消息）；
2. 让 AI 先读 `README.md → docs/overview.md → docs/io_contract.md → AGENTS.md`；
3. 按 AGENTS.md §3 的五步工作流执行：**数据 → 方案 → 指标 → 图 → 报告**；
4. 每接入一个方案，按 §5 的交付 checklist 自检，再更新根 README 的榜单。

---

## 6 许可

模板代码 MIT（[LICENSE](LICENSE)）。复制后请按新项目的数据 / 权重许可补充说明。


## 7 新项目AI创建模板（填写后放入AI工具自动做新试验）

请在 `<项目根目录>` 下复制模板项目 `<模板项目路径>` 到同级目录，新建实验项目 `<新项目名>`。

要求：
1. 复制时去除 `.git`、缓存、虚拟环境、临时文件和无关大文件。
2. 将项目目录重命名为 `<新项目名>`，并同步修改必要的项目内名称引用。
3. 在本项目中完成一个真实场景 OCR + 关键信息抽取 KIE 对比实验。
4. 对比模型/方案：
   - `<模型A>`
   - `<模型B>`
   - `<模型C>`
   - 如有必要可补充基线方案：`<基线方案>`
5. 硬件约束：推理显存占用必须控制在 `<显存上限，如 10GB>` 以内。
6. 任务目标：
   - 对真实场景照片中的文字进行 OCR 识别；
   - 对识别文本做关键信息抽取和分类；
   - 例如：一段编码需要拆分并区分每段含义，最终输出结构化 JSON，每段含义作为 JSON 的 key；
   - 允许加入适量 Python 规则/后处理逻辑，提高抽取准确率和通用性，但不要过度依赖硬编码。
7. 数据集：
   - 优先使用 `<已有数据集路径>`；
   - 如需下载新数据，下载到 `<数据集根目录>/<新数据文件夹名>`；
   - 最终只挑选 `<样本数，如 20>` 张具有代表性的真实场景图片放入项目内作为实验样本；
   - 因后续要上传 Git，项目体积不要过大，避免提交大数据集、模型权重和缓存。
8. 输出与交付：
   - 给出模型对比结果，包括 OCR 效果、KIE/JSON 抽取效果、显存占用、速度、稳定性、通用性分析；
   - 输出可运行的实验脚本/推理脚本/评估脚本；
   - 输出每张样本的 JSON 结果和必要可视化；
   - 总结各方案优缺点，并给出在 `<显存上限>` 内推荐方案；
   - 保持项目结构清晰（每个方案一个 `methods/<snake_case>/` 自包含目录），补充 README，说明环境、运行方式、数据放置方式、实验结论。
9. 验收标准：
   - 能在 `<显存上限>` 内稳定运行；
   - 能对 `<样本数>` 张真实场景图片完成 OCR + KIE；
   - 能输出结构化 JSON，并体现字段分类/编码分段含义；
   - 项目内不包含 `.git`、大模型权重、大数据集和无关缓存；
   - 实验代码具备一定通用性，后续可替换模型和数据集复用。
