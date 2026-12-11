# 统一格式数据

由 `python scripts/build_dataset.py` 从 `data/raw/` 生成；`normalize()` 里实现真正的格式转换。

建议产物：

- 统一命名的样本（`<id>_<variant>.<ext>`）；
- `MANIFEST.json`：逐条记录 `id / 路径 / 尺寸 / 校验 / 变体`，供评测脚本读取；
- 预览图写到 `docs/figures/data_<id>.png`。

不要手工修改本目录；改数据请改 `scripts/build_dataset.py` 后重跑。
