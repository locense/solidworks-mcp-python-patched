# SolidWorks MCP Python — 中文本地化补丁版

[![Python 3.13+](https://img.shields.io/badge/python-3.13%2B-blue.svg)](https://www.python.org/downloads/)
[![SolidWorks 2026](https://img.shields.io/badge/SolidWorks-2026-red.svg)](https://www.solidworks.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![M8ven Score](https://m8ven.ai/badge/mcp/locense/solidworks-mcp-python-patched)](https://m8ven.ai/mcp/locense/solidworks-mcp-python-patched?s=readme)

本仓库是 [andrewbartels1/SolidworksMCP-python](https://github.com/andrewbartels1/SolidworksMCP-python) 的补丁版本，增加了对简体中文 SolidWorks 的视图名称兼容，并加强了一键工程图的布局校验。

> 这是非官方补丁仓库，与 Dassault Systèmes 及上游仓库维护者没有隶属关系。

完整的上游功能说明见 [README.upstream.md](README.upstream.md)。

## 补丁内容

- 优先读取模型真实的标准视图名；无法使用时自动尝试英文、简体和繁体名称，包括：
  - `*Front` → `*前视`
  - `*Back` → `*后视`
  - `*Left` → `*左视`
  - `*Right` → `*右视`
  - `*Top` → `*上视`
  - `*Bottom` → `*下视`
  - `*Isometric` → `*等轴测`
  - `*Trimetric` → `*上下二等角轴测`（也接受 `三轴测` 输入）
  - `*Dimetric` → `*左右二等角轴测`（也接受 `二轴测` 输入）
  - `current` / `当前视图` → 视图调色板中的 `*当前`（简体中文实测）
- 单个工程图视图与 `generate_drawing_package` 共用本地化名称回退。
- 中文视图方向可以正确识别为前视图、俯视图和侧视图。
- 自动布局会读取实际视图边界；视图移动失败或超出图纸时自动降低比例。
- 保存和导出 PDF 前强制重建图纸，并再次验证所有视图仍在规划区域内。
- 无法得到合格版面时返回明确错误，不再静默生成“看似成功”的图纸。

## 2.2.0 同步说明

- 上游基线：`v2.2.0`，提交 `db355dee2cc41e2f9d3e7d60d7d8f491aa3bed6e`。
- 补丁版本：`2.2.0.post1`。完整保留 2.2.0 的装配体工具、COM 兼容与修复。
- 采用上游按模型自身信息识别标准视图与默认基准面的机制，兼容重命名。
- 基准面支持直接传入 `前视基准面`、`上视基准面`、`右视基准面`、`原点`，以及繁体名称；装配体的 `@零件@装配体` 后缀保持不变。
- 视图支持直接传入 `前视`、`上视`、`等轴测` 等中文名称。优先读取模型真实视图名，失败时再尝试英文及中文名称，且不重复创建视图。
- 自定义 `*视图名称` 保留；无法识别的普通名称返回错误。
- 当前视图通过视图调色板接口放置，支持 `current`、`当前视图` 和 `*当前`；同样以图纸实际增加一个视图确认成功。
- 上游 2.2.0 修正了坐标面映射：`XY` 为前视基准面，`XZ` 为上视基准面，`YZ` 为右视基准面。
- 保留实际视图边界、缩小比例重试、导出前重建与布局复核；最终重建失败也会阻止导出。

上游的完整说明见 [README.upstream.md](README.upstream.md)，版本记录见 [CHANGELOG.md](CHANGELOG.md)。本次验证与待检查项见 [本地验收报告](docs/patches/2.2.0-review-zh.md)。

本分支仅本地制作，等待检查后上传 GitHub。`server.json` 描述本补丁仓库，不指向上游 PyPI 包；当前安装方式是本地源码或本地 wheel。继承的上游发布流程仅允许在上游仓库运行，不会从本仓库发布到其 PyPI/MCP Registry。

## 安装

需要 Windows、Python 3.13+、`uv`，以及至少启动过一次的 SolidWorks。

```powershell
git clone https://github.com/locense/solidworks-mcp-python-patched.git
cd solidworks-mcp-python-patched

uv venv .venv --python 3.13
uv pip install --python .venv\Scripts\python.exe -e .
```

运行实机自检：

```powershell
.\.venv\Scripts\solidworks-mcp-python.exe selftest --year 2026
```

运行测试依赖：

```powershell
uv pip install --python .venv\Scripts\python.exe -e ".[test]"
```

## Codex MCP 配置

将路径替换为本仓库的实际位置：

```toml
[mcp_servers.solidworks]
command = 'C:\path\to\solidworks-mcp-python-patched\.venv\Scripts\solidworks-mcp-python.exe'
args = ["--year", "2026"]
cwd = 'C:\path\to\solidworks-mcp-python-patched'
startup_timeout_sec = 240.0
tool_timeout_sec = 1800.0

[mcp_servers.solidworks.env]
SOLIDWORKS_MCP_TOOL_MODE = "search"
PYTHONIOENCODING = "utf-8"
PYTHONUNBUFFERED = "1"
PYTHONUTF8 = "1"
```

`SOLIDWORKS_MCP_TOOL_MODE="search"` 只向模型暴露四个入口工具，按需查找完整工具集。删除该环境变量可恢复完整工具列表。

配置变更后需要完全退出并重新打开 Codex。

## 已知限制

- 一键工程图遇到极小的尺寸标注时，仍可能报告 `line_through_own_view` 等标注冲突。
- 此类冲突现在会明确返回错误，不会将存在排版问题的图纸标记为成功。
- 建议生成图纸后打开 PDF 做一次视觉检查，尤其是尺寸密集的小型零件。

## 来源与许可

本项目基于上游 MIT 许可代码修改。原始版权声明保留在 [LICENSE](LICENSE) 中。
本仓库同样以 [MIT License](LICENSE) 发布。

- 上游项目：<https://github.com/andrewbartels1/SolidworksMCP-python>
- 上游完整 README：<https://github.com/andrewbartels1/SolidworksMCP-python#readme>
