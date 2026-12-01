<h1 align="center">AI-Bridge</h1>

<p align="center">
  <strong>把网页 AI、模型 API 和本地工具放进同一个工作台。</strong><br />
  连接模型、检索项目资料，在桌面工作台里调用工具并查看结果。
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?logo=python&amp;logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/PySide6-41CD52?logo=qt&amp;logoColor=white" alt="PySide6 桌面客户端" />
  <img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&amp;logoColor=white" alt="FastAPI 服务端" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue" alt="MIT 许可证" /></a>
</p>

<p align="center">
  <a href="#quick-start">快速开始</a> ·
  <a href="docs/PROJECT_STRUCTURE.md">项目结构</a> ·
  <a href="docs/AGENT_RUNTIMES.md">Agent 运行时</a> ·
  <a href="https://github.com/ZhiweiXiao98/AI-Bridge/issues">反馈问题</a>
</p>

## 特性

<table>
<tr>
<td width="50%" valign="top">
<h3>网页与 API，按任务选择</h3>
<p>通过 Chrome 连接已适配的 AI 网页，或在 API 模式中配置 OpenAI 兼容、Gemini、MiMo 等模型服务。多个 Profile 可以保存不同的模型和服务配置。</p>
</td>
<td width="50%" valign="top">
<h3>调用工具并查看结果</h3>
<p>使用 Skills 操作文件、执行代码、检索项目知识或搜索网页。Python 工具由宿主运行，代码执行可使用 Docker 沙箱。</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3>管理对话上下文</h3>
<p>Legacy API 会话支持分层上下文预算、请求快照和历史压缩。新 API 会话还可以选择实验性的 Pi 运行时。</p>
<p><a href="docs/AGENT_RUNTIMES.md">运行时说明 →</a></p>
</td>
<td width="50%" valign="top">
<h3>检索项目资料</h3>
<p>使用 KnowledgeSearch 从向量索引中召回资料，并通过重排筛选相关结果。索引按项目隔离。</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3>组织桌面工作区</h3>
<p>用停靠面板组织对话、日志和资料。内置浏览器可预览本地 HTML，面板插件可扩展工作台。</p>
<p><a href="plugins/panels/README.md">面板插件 →</a></p>
</td>
<td width="50%" valign="top">
<h3>从手机连接服务端</h3>
<p>使用仓库中的 Flet 客户端登录 AI-Bridge 服务、浏览消息和发送提示。</p>
<p><a href="mobile/main.py">移动端入口 →</a></p>
</td>
</tr>
</table>

<a name="quick-start"></a>

## 快速开始

以下命令使用 `develop` 分支和 Python 3.12。先安装依赖，再分别启动服务端和桌面客户端。

```bash
git clone --branch develop https://github.com/ZhiweiXiao98/AI-Bridge.git
cd AI-Bridge
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Windows PowerShell 使用 `py -3.12 -m venv .venv` 创建环境，执行 `.\.venv\Scripts\Activate.ps1` 激活，再安装依赖。也可以直接调用 `.\.venv\Scripts\python.exe`。

### 启动服务端

首次初始化时，在启动终端中设置 `AUTH_ADMIN_PASSWORD` 为独立的管理员密码，至少 12 个字符。应用从进程环境读取配置。用同一台电脑体验时，将 `SERVER_HOST` 设为 `127.0.0.1`。配置项见 [`.env.example`](.env.example)。

```bash
python server.py --mode api
```

### 启动桌面客户端

在另一个终端激活同一虚拟环境，然后运行：

```bash
python boot_remote.py --mode api
```

连接 `127.0.0.1:8765`，使用账号 `admin` 和初始化密码登录。在 API 设置中保存模型及 API Key，再新建会话。已有数据库继续使用原有账号和密码。API 配置格式见[示例 Profile](config/api_mode.example.json)。

<details>
<summary><strong>Browser 模式与手机端</strong></summary>

- **Browser**：安装 Chrome，按实际网页配置 `UPSTREAM_AI_URL`。Chrome 调试端口由 `CHROME_PORT` 控制，默认 `9527`；服务端和桌面端使用 `--mode browser`。
- **手机端**：让手机与服务端处于可互通的网络，服务端监听可达地址，再从移动端使用该地址和服务端端口登录。开发时可以运行 `python -m pip install -r mobile/requirements_mobile.txt`，然后用 `python mobile/main.py` 验证 Flet 客户端。

</details>

## 开发

| 任务 | 入口 |
| --- | --- |
| 查找模块、配置和文档导出工具 | [项目结构](docs/PROJECT_STRUCTURE.md) |
| 配置 Pi 与运行离线合约测试 | [Agent 运行时](docs/AGENT_RUNTIMES.md) |
| 运行离线测试和公开源码检查 | [测试说明](tests/README.md) |
| 了解桌面远程客户端构建 | [桌面构建验证](docs/DESKTOP_BUILDS.md) |
| 扩展桌面面板 | [插件指南](plugins/panels/README.md) |

## 许可证

本项目源代码按 [MIT 许可证](LICENSE) 提供。第三方依赖各自适用其许可证。
