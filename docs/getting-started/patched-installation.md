# 中文补丁版安装指南

从当前仓库安装 `2.2.0.post1`，在自己的环境中生成 MCP 客户端配置，并检查 SolidWorks 连接。所有命令均从仓库根目录执行。

## 环境要求

- 真实 SolidWorks 操作：Windows、已安装并启动的 SolidWorks。
- Python 3.13+，以及用于创建环境和安装依赖的 [uv](https://docs.astral.sh/uv/)。
- Git，用于获取源码。
- Linux 或 WSL 可以运行模拟模式、测试和文档构建；真实 COM 操作运行在 Windows。

## 获取和安装源码

在 PowerShell 中执行：

```powershell
git clone https://github.com/locense/solidworks-mcp-python-patched.git
cd solidworks-mcp-python-patched
uv venv .venv --python 3.13
uv pip install --python .venv\Scripts\python.exe -e .
.\.venv\Scripts\python.exe -c "from importlib.metadata import version; print(version('solidworks-mcp-python'))"
```

版本应为 `2.2.0.post1`。本仓库保留上游包名和命令名，源码来源决定安装的是补丁版还是上游原版。`uvx solidworks-mcp-python` 和不带源码位置的 `pip install solidworks-mcp-python` 使用 PyPI 发布内容，不是本仓库的安装步骤。

## 配置 MCP 客户端

从当前虚拟环境运行配置向导：

```powershell
.\.venv\Scripts\solidworks-mcp-python.exe setup
```

向导支持 Claude Desktop、Claude Code、VS Code、Cursor 和 LM Studio；从仓库环境运行时，会使用该环境中的启动程序。可先加 `--dry-run` 预览配置。

其他客户端可手动添加 **stdio** 服务。启动参数如下：

| 项目 | 设置方式 |
| --- | --- |
| 启动程序 | 当前虚拟环境中的 `solidworks-mcp-python` 可执行程序 |
| 参数 | `--year` 和已安装的 SolidWorks 年份，例如 `--year 2026` |
| 工作目录 | 客户端有此设置时，选择源码仓库目录 |
| 工具列表 | 默认列出完整工具集；可选 `SOLIDWORKS_MCP_TOOL_MODE=search` 按需发现工具 |
| 超时 | 按客户端能力及实际 CAD 操作耗时设置 |

PowerShell 可输出安装程序的位置，供填写客户端配置：

```powershell
(Resolve-Path .\.venv\Scripts\solidworks-mcp-python.exe).Path
```

配置完成后重启客户端，并确认加载的是这份安装。个人配置文件、凭据和运行日志不属于仓库内容。

## 检查连接

先启动 SolidWorks，再运行基础自检。以下以 2026 版为例：

```powershell
.\.venv\Scripts\solidworks-mcp-python.exe selftest --year 2026
```

自检检查零件、装配体、工程图和 STEP 导出。中文兼容验证的版本范围见 [补丁验证报告](../patches/2.2.0-review-zh.md)。

不连接 SolidWorks 时，可以使用模拟模式检查 MCP 客户端通信：

```powershell
.\.venv\Scripts\solidworks-mcp-python.exe --mock
```

该命令等待 stdio 客户端输入。模拟结果用于测试调用流程，不能作为实际 CAD 测量结果。

## 开发和文档检查 {#development-checks}

安装开发依赖：

```powershell
uv sync --locked --extra test --extra dev --extra docs
```

不依赖真实 SolidWorks 或外部模型凭据的回归测试：

```powershell
.\.venv\Scripts\python.exe -m pytest tests -m "not solidworks_only and not smoke" -n 4 --dist=worksteal
```

文档检查和构建：

```powershell
.\.venv\Scripts\python.exe -m solidworks_mcp.doc_links check
.\.venv\Scripts\python.exe -m mkdocs build --clean
```

中文专项实机脚本需要 SolidWorks 2026。输出目录必须尚不存在：

```powershell
.\.venv\Scripts\python.exe tests/scripts/verify_chinese_names_live.py --output-dir .generated/chinese-name-check
```

脚本输出的调用记录和 CAD 文件保存在被 Git 忽略的 `.generated` 目录中。分享测试结果时，应使用去除个人路径和配置后的摘要。
