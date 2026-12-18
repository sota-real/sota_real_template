# 运行产物

- **方案运行产物默认写各自方案目录**：`methods/<method>/outputs/`（已 gitignore，由 `paths.method_outputs_dir(method)` 返回）。
  典型内容：`metrics.json`、点云 / SVG / 网格 / 预测图等；指标再归档到 `methods/<method>/results/metrics.json`。
- **本目录（根 `outputs/`）只放跨方案共享缓存 / 中间产物**（如重建缓存）与 `README.md`，方案产物不要写到这里。
- 报告引用的证据归档到 `methods/<method>/results/`、`methods/<method>/paper/` 与 `docs/figures/`；不要把中间过程图放进 `docs/`。
