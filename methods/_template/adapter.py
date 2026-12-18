"""``<method>`` 适配器：唯一入口 ``run(...) -> MethodResult``。

复制 ``methods/_template/`` 为 ``methods/<name>/`` 后：
1. 把 ``method.json`` 的 ``name`` 改成目录名（snake_case）、补 ``display_name`` / ``status`` / ``license``；
2. 在本文件实现 ``run(...)``；方案专属代码、配置、``scripts/``、``weights/`` 都放本目录；
3. 运行产物写 ``method_outputs_dir("<name>")``（已 gitignore），指标归档到 ``results/metrics.json``。
"""

from __future__ import annotations

from sota_real_template.paths import method_outputs_dir
from sota_real_template.types import MethodResult

METHOD = "example_method"
DATASET = "<dataset>"


def run(dataset: str = DATASET, limit: int | None = None) -> MethodResult:
    """在固定评测集上跑本方案，返回统一 ``MethodResult``。"""
    out_dir = method_outputs_dir(METHOD)
    out_dir.mkdir(parents=True, exist_ok=True)
    # TODO: 在这里调用模型 / 预处理 / 写出产物到 out_dir（limit 可用于小样本冒烟）
    metrics: dict[str, float] = {}
    return MethodResult(
        method=METHOD,
        dataset=dataset,
        metrics=metrics,
        artifacts={},
        notes="TODO：计时口径（纯推理 / 端到端）/ 失败模式 / 许可",
    )
