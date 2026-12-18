# AGENTS.md — 维护手册（给下一次接手这个项目的 AI）

> **系列**：`sota_real` 系列的 **`<direction>`** 方向。
>
> **这个项目是什么**：`sota_real_<direction>` 是「**`<task>`**」的长期实验台。它不绑定任何模型，
> 目标是持续找到并维护「**当前时间点上各维度最优**」的方案：精度、速度、资源、覆盖范围、许可。
>
> **你的任务**：找到比现有基线更好的方案 → 在同一套数据与口径下实测 → 更新根 README 的汇总榜单与单方案报告。
> 不做「论文数字搬运」，不写「未验证的更好」。

---

## 1 铁律

1. **所有数字必须来自本机同数据运行**（`data/` 下固定评测集），不引用论文 / 博客指标。
2. **跑不通就写「未实测」**，并写清卡在哪（权重 / 依赖 / 许可 / 网络 / 显存）。不允许编造，也不允许用别的数据集代替。
3. **计时口径写清楚**：只计推理，还是端到端？是否含预处理 / 加载？取几次最小值？服务方案标「端到端」，不能与纯函数横比。
4. **比较前必须先对齐**：所有方案先转成 `MethodResult`（见 `src/.../types.py`），用同一套指标函数计算。
5. **不破坏已验证结论**：改代码后跑 `pytest tests -q` 与 `report`，确认历史数字没漂；历史文档只修链接，不改结论。
6. **数据合规**：只用公开可下载数据；`data/raw/SOURCES.json` 必须记录 URL、字节数、SHA256、许可。
   本地保密数据不得进入仓库、不得上传。
7. **不擅自改动** `data/raw/`、`docs/metrics/raw/`、`methods/*/results/` 里的历史证据；需要替换时在 README §变更记录写一行。

---

## 2 项目地图

| 路径 | 职责 |
|---|---|
| `README.md` | **汇总报告（主文档）**：结论、按维度榜单、带图对比 |
| `docs/overview.md` | **项目概况**：目标 / 任务定义 / 数据 / 评测口径 / 复现 / 目录结构 |
| `docs/io_contract.md` | **契约**：输入 / 输出 / 坐标 / 产物路径 / 指标字段 |
| `methods/<name>/` | **每个方案一个自包含文件夹（唯一事实来源）**：代码 + 文档 + 论文 + 指标 + 产物 + 权重 |
| `methods/_template/` | 方案模板：新增方案时整目录复制为 `methods/<name>/` |
| `docs/appendix/README.md` | 附录索引：列出 `status=appendix` 的方案（方案本体仍在 `methods/<name>/`） |
| `docs/upstream/README.md` | 上游资料索引：逐字复制的上游 README 放各方案 `paper/UPSTREAM.md` |
| `docs/figures/` | 共享汇总图（`data_*` / `compare_*` / `montage_*`），`INDEX.md` 由脚本生成 |
| `docs/metrics/raw/summary.json` | 跨方案汇总指标（由 `report` 从 `methods/*/results/metrics.json` 生成） |
| `docs/papers/` | 未归属单一方案的背景论文 |
| `src/.../paths.py` | 统一路径与环境变量（含 `methods_dir()`、`method_outputs_dir()` 等） |
| `src/.../registry.py` | 方案发现：扫描 `methods/*/method.json`、按路径加载 `adapter.py` |
| `src/.../types.py` | `MethodResult`：所有方案的统一出口 |
| `src/.../cli/main.py` | `sota-real-<direction> {info,report}` 及各项目扩展的 `eval` / `run` |
| `scripts/fetch_data.py` | 按 `SOURCES.json` 下载 / 校验公开数据 |
| `scripts/build_dataset.py` | raw → processed（在 `normalize()` 里实现转换） |
| `scripts/make_figures.py` | 图件索引 + 链接自检 |
| `data/raw/` `data/processed/` | 共享原始 / 统一格式数据 |
| `outputs/` `third_party/` | 跨方案共享缓存 / 第三方源码（均不入库） |

---

## 3 五步工作流

### 第 1 步：数据

1. 选**公开可下载**、许可清晰的 3–5 套数据（多套才能避免结论只在一个样本上成立）；
2. 写 `data/raw/SOURCES.json`（格式见 `data/raw/README.md`），`python scripts/fetch_data.py --check`；
3. 在 `scripts/build_dataset.py::normalize()` 里实现 raw → processed 的转换，产出逐条 manifest；
4. 把数据预览图写到 `docs/figures/data_<id>.png`，在 README §数据里嵌入。

### 第 2 步：方案

1. 复制 `methods/_template/` 为 `methods/<name>/`（`<name>` 必须 snake_case，与 `method.json.name` 一致）；
2. 改 `method.json`（`display_name` / `stage` / `status` / `license`），在 `adapter.py::run(...) -> MethodResult` 实现本方案；
   方案专属代码、配置、`scripts/`、`weights/` 都放 `methods/<name>/`；跨 ≥2 方案复用的引擎放 `src/` 公共层；
3. 不需要改任何中央注册表（`registry.py` 自动发现）；产物写 `method_outputs_dir(name)`；
4. 复现命令写进该方案 `methods/<name>/README.md`。

### 第 3 步：指标

1. 所有方案用**同一套指标函数**（放在 `src/.../metrics/`）；
2. 至少报：精度主指标、次指标、速度、资源、覆盖范围、失败模式、许可；
3. 原始指标写 `methods/<name>/outputs/metrics.json`，并归档到 `methods/<name>/results/metrics.json`（入库）；
4. 跑 `sota-real-<direction> report` 生成 `docs/metrics/raw/summary.json`。

### 第 4 步：图

1. 共享图放 `docs/figures/`，命名：
   - `data_<id>.png`：数据预览；
   - `compare_<id>_<variant>.png`：同一样本上的多方案对比；
   - `montage_<variant>.png`：多样本拼图；
2. 图里的方案顺序、配色在所有图里保持一致；
3. 跑 `python scripts/make_figures.py` 生成索引并检查链接（覆盖 `README.md`、`docs/**/*.md`、`methods/**/README.md`）。

### 第 5 步：报告

1. 根 `README.md` = 汇总报告：结论、按维度榜单、数据、方法、带图对比、复现；
2. `docs/overview.md` = 项目概况，README 顶部链接过去；
3. 每个方案 `methods/<name>/README.md` 写：定位 / 输入输出 / 实测 / 优缺点 / 适用 / 复现 / 已知问题；
4. 更新 `docs/README.md` 索引与 `docs/references.md`。

---

## 4 目录与命名契约（强制）

### 4.1 方案文件夹 = 唯一事实来源

```
methods/<name>/
├── method.json      # 元数据（name / display_name / stage / status / license / paper / adapter）
├── adapter.py       # 唯一入口 run(...) -> MethodResult（可带专属 helper / 子包 / scripts/）
├── README.md        # 方法 / 实测 / 优缺点 / 适用 / 复现 / 已知问题
├── paper/           # 论文 PDF + README（出处 / 链接 / 许可）或 UPSTREAM.md
├── results/         # metrics.json 归档 + README（关键数字 / 图链接）
├── data/            # README（输入数据 + outputs 产物路径说明）
├── outputs/         # 运行产物（.gitignore，paths.method_outputs_dir 自动建）
└── weights/         # 权重（.gitignore，可选，paths.method_weights_dir）
```

- **命名**：目录名与 `method.json.name` 一致，必须匹配 `^[a-z][a-z0-9_]*$`（snake_case）。
- **`method.json` 字段**：
  - 必填：`name`（= 目录名）、`display_name`、`status`（`leaderboard` | `candidate` | `appendix`）、`license`；
  - 可选：`stage`（默认 `main`；多阶段项目如 `recon` / `surface`）、`paper`（相对路径）、`adapter`（默认 `adapter.py`）。
- **落选 / 未实测**：不再建 `docs/appendix/methods/` 目录，直接用 `status: "appendix"` 并保留完整 `methods/<name>/`。
- **多阶段项目**：用 `stage` 字段区分（如 `recon` / `surface`），方案目录仍平铺在 `methods/<name>/`。
- **共享 vs 专属**：
  - 共享：`data/`（评测集）、`docs/`（项目级文档、对比图、汇总指标）、`scripts/`（数据 / 报告脚本）、`src/`（公共代码）；
  - 专属：某方案的代码 / 配置 / 文档 / 论文 / 指标归档 / 专属脚本 / 运行产物 / 权重，全部在 `methods/<name>/`；
  - 方案专属运行产物禁止写到根 `outputs/`；根 `outputs/` 仅放跨方案共享缓存（已 gitignore）。
- **删除方案**：`rm -rf methods/<name>/` → 重跑 `report` → 删根 README 榜单行；无其他位置需要清理。

### 4.2 图表命名

| 前缀 | 含义 |
|---|---|
| `data_<id>` | 单个数据样本预览 |
| `compare_<id>_<variant>` | 同一样本、多方案对比 |
| `montage_<variant>` | 多样本拼图 |
| `cloud_*` / `pose_*` / `surface_*` | 按环节分目录（可选，如 `docs/figures/<stage>/`） |

### 4.3 指标命名

- 用 `snake_case`，带单位后缀：`f1`、`rmse_pct`、`inference_s`、`vram_peak_gb`；
- 方向（越大越好 / 越小越好）写在 `docs/io_contract.md` 的表里，不要靠猜。

---

## 5 接入一个新方案的 checklist

- [ ] 读论文 / 官方 README，确认输入、输出、许可、权重来源；
- [ ] `cp -r methods/_template methods/<name>`，改 `method.json`（snake_case + status / license）；
- [ ] 写 `methods/<name>/adapter.py`，`run(...) -> MethodResult`；专属脚本放 `methods/<name>/scripts/`；
- [ ] CLI 经 `registry` 自动发现（无需注册表）；产物写 `methods/<name>/outputs/`；
- [ ] 在固定数据上跑全量，把 `outputs/metrics.json` 归档为 `methods/<name>/results/metrics.json`；
- [ ] 写 `methods/<name>/README.md`（含 `paper/`、`results/README.md`、`data/README.md`）；
- [ ] 更新根 `README.md` 榜单（进前二才进榜）；`appendix` 方案同步 `docs/appendix/README.md` 索引；
- [ ] 更新 `docs/README.md`、`docs/references.md`；
- [ ] `pytest tests -q` 全绿、`report` 能生成 `summary.json`；
- [ ] `python scripts/make_figures.py` 无 broken link。

## 6 评测契约（判定「更好」的唯一标准）

每次实验必须报全：

| 维度 | 指标 | 备注 |
|---|---|---|
| 精度 | 主指标 + 至少一个次指标 | 禁止只挑一个指标 |
| 速度 | 纯推理（3 次最小值）/ 端到端 | 注明是否含预处理 |
| 资源 | 峰值显存 / 内存 / 磁盘 | 服务方案必须报 |
| 覆盖 | 支持哪些输入类型 / 场景 | 写清本数据的局限 |
| 失败模式 | 在哪种输入上崩溃 / 退化 | 写具体样本 id 与现象 |
| 许可 | 代码 + 权重 + 数据 | 商用限制必须写 |

**判定规则**：新方案要「更好」，必须满足

1. 至少一个维度**显著优势**（精度相对提升 ≥ 20%，或速度快 ≥ 2×，或覆盖了此前不支持的输入类型）；
2. 其他维度**不回退 > 10%**；
3. 在全部固定数据集上都成立（不能只在最小 / 最容易的一套上成立）。

不满足的方案只能写进「特定场景备选」（`status: "candidate"` / `"appendix"`），不能进 §0 榜单。

---

## 7 常见坑

| 坑 | 说明 |
|---|---|
| 只报一个指标 | 精度高但速度慢 10 倍，不能叫「更好」；按用途分档 |
| 计时口径混用 | 端到端（含加载 / 预处理）不能与纯 forward 横比 |
| 论文数字当真 | 论文数据集与本项目不同，必须本机实测 |
| 坐标系没对齐 | 输出必须在统一坐标系；否则指标无意义 |
| 方案产物写到根 outputs/ | 必须用 `paths.method_outputs_dir(name)`；根 `outputs/` 只放共享缓存 |
| 方案名带 `-` / `.` | 目录名与 `method.json.name` 必须 snake_case（`^[a-z][a-z0-9_]*$`） |
| 数据许可 | 公开可下载 ≠ 可再分发；`SOURCES.json` 写清 |
| 图断链 | 移动文档后跑 `scripts/make_figures.py` 自检 |
| 擅自改历史 | 旧结论只修链接，不改数字；新结论另起一行 |

---

## 8 交付物 checklist（一轮实验结束）

- [ ] `README.md`：结论、按维度榜单、数据、方法、带图对比、复现
- [ ] `docs/overview.md`：目标 / 数据 / 评测口径 / 复现 / 目录结构
- [ ] `docs/io_contract.md`：输入 / 输出 / 坐标 / 指标字段
- [ ] `methods/<name>/`：`method.json + adapter.py + README.md + paper/ + results/ + data/` 齐全
- [ ] `docs/metrics/raw/summary.json` 与 README 数字一致
- [ ] `docs/figures/`：数据预览 + 方案对比图，README 已引用
- [ ] `pytest tests -q` 全绿；`python scripts/make_figures.py` 无 broken link
- [ ] 没有保密数据 / 未公开权重进入仓库（`methods/*/outputs/` 与 `methods/*/weights/` 已忽略）
