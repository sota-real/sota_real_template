# 权重

- 权重默认放**各方案目录**的 `methods/<method>/weights/`（已 gitignore，由 `paths.method_weights_dir(method)` 返回），
  或软链接到本机已有模型目录；可用环境变量 `SOTA_REAL_<DIRECTION>_WEIGHTS` 覆盖根目录。
- 来源、大小、许可写进 `docs/upstream/README.md` 与方案 `methods/<method>/paper/README.md`；
- 非商用权重（如 Noncommercial）必须在文档里显著标注并同步 `method.json.license`。
