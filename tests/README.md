# 测试与公开源码检查

开发环境使用 Python 3.12。在仓库根目录安装离线回归所需依赖：

```bash
python -m pip install -r requirements-ci.txt
```

```bash
python tools/check_public_tree.py
python -m unittest discover -s tests/public_ci -v
python -m pytest tests/test_remote_protocol.py tests/test_doc_export_links.py tests/test_journal_search.py tests/test_structure_dump.py
```

Windows PowerShell 可使用 `.un_checks.ps1` 运行远程协议回归。脚本使用仓库中的 `.venv`，可用 `-TestPaths` 指定其他 pytest 目标。

GitHub Actions 分别运行核心逻辑、无界面 Qt 和 Pi SDK 合约测试。离线运行方式与 Node 依赖见 [Agent 运行时](../docs/AGENT_RUNTIMES.md)，构建范围见 [桌面构建](../docs/DESKTOP_BUILDS.md)。真实模型、Docker 与外部网络相关测试按场景单独执行。
