"""sota_real 系列实验模板（方向无关）。

复制本目录用于一个新的 SOTA 实验方向后，按 README.md「复制后替换清单」：
1. 包名 ``sota_real_template`` → ``sota_real_<direction>``（同步 pyproject / tests / 脚本）；
2. CLI ``sota-real-template`` → ``sota-real-<direction>``；
3. 环境变量前缀 ``SOTA_REAL_TEMPLATE_*`` → ``SOTA_REAL_<DIRECTION>_*``；
4. 把文档里的 ``<direction>`` / ``<dataset>`` / ``<method>`` 占位符替换为真实内容。

目录与工作流约定见 AGENTS.md。
"""

__version__ = "0.1.0"
