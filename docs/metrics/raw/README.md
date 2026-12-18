# 跨方案汇总指标

这里放**机器可读**的跨方案汇总，由 `sota-real-<direction> report` 生成：

```
docs/metrics/raw/summary.json
```

## summary.json 结构

```json
{
  "version": "0.1.0",
  "methods": {
    "<method>": {
      "dataset": "<dataset>",
      "metrics": {"<primary_metric>": 0.0, "<secondary_metric>": 0.0, "inference_s": 0.0},
      "artifacts": {"<name>": "methods/<method>/outputs/..."},
      "notes": "计时口径 / 失败模式 / 许可"
    }
  }
}
```

## 规则

- `report` 的唯一输入是各方案 `methods/<method>/results/metrics.json`（入库的指标归档）；
- 方案专属指标先写 `methods/<method>/outputs/metrics.json`，再归档到 `methods/<method>/results/metrics.json`；
- 历史证据不要覆盖；重跑后用根 README §变更记录 写一行；
- 没有本机实测的方案不写数字，只写「未实测」。
