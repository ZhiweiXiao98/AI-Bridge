# AI-Bridge 项目结构

AI-Bridge 由 FastAPI 服务端、PySide6 桌面客户端和 Flet 客户端组成。服务端协调模型、工具和项目会话，客户端通过 HTTP 和 WebSocket 连接。启动方式见 [README](../README.md)。

| 范围 | 入口 | 职责 |
| --- | --- | --- |
| 服务端 | [`server.py`](../server.py) | 认证、HTTP API、WebSocket 事件与后台工作线程 |
| 桌面端 | [`boot_remote.py`](../boot_remote.py)、[`app/ui/`](../app/ui/) | 登录、聊天、设置、面板和工具结果展示 |
| 浏览器消息 | [`app/core/driver/`](../app/core/driver/)、[`browser_sync/`](../app/core/browser_sync/) | Chrome 连接、网页解析、规范化与增量同步 |
| Browser 回合 | [`app/core/round_state/`](../app/core/round_state/) | 浏览器模式的回合状态转换 |
| Legacy API | [`app/core/api_source.py`](../app/core/api_source.py)、[`llm_provider.py`](../app/core/llm_provider.py) | 模型接入、会话和工具调用 |
| Pi 运行时 | [`app/core/agent_runtime/`](../app/core/agent_runtime/)、[`runtime/pi/`](../runtime/pi/) | Python 宿主到 Node sidecar 的适配及合约测试 |
| 项目与上下文 | [`project_context.py`](../app/core/project_context.py)、[`context_manager.py`](../app/core/context_manager.py) | 项目路径、上下文预算与压缩 |
| 工具与扩展 | [`app/core/skills/`](../app/core/skills/)、[`plugins/panels/`](../plugins/panels/) | Skills 加载与执行、桌面面板扩展 |
| 手机端 | [`mobile/`](../mobile/) | Flet 客户端与服务端连接 |
| 验证与构建 | [`tests/`](../tests/)、[`.github/workflows/`](../.github/workflows/) | 公开源码边界、离线回归、Pi 合约与桌面构建 |

## 配置与本地数据

- 将 [`.env.example`](../.env.example) 作为进程环境变量的参考。
- [API Profile 示例](../config/api_mode.example.json) 对应本地 `config/api_mode.json`，其中的实际密钥与会话由使用者保管。
- 运行数据库、应用状态、会话、日志与用户生成物由本地环境维护。

## 文档生成

`DocOrganizerService` 从 Markdown 生成 HTML，默认输出到 `docs/导出HTML/`。转换后，相对链接仍指向源文档指定的文件。目录索引列出生成的文档页。

运行 `python tools/smart_update_structure.py` 可为当前 Git 检出生成独立的 `docs/PROJECT_STRUCTURE_DUMP.md` 文件清单。本页用于说明模块职责。

进一步阅读 [Agent 运行时](AGENT_RUNTIMES.md)、[桌面客户端构建](DESKTOP_BUILDS.md) 和 [测试说明](../tests/README.md)。
