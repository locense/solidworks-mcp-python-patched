# SolidWorks MCP Python — 中文本地化补丁版

[![Python 3.13+](https://img.shields.io/badge/python-3.13%2B-blue.svg)](https://www.python.org/downloads/)
[![SolidWorks 2026](https://img.shields.io/badge/SolidWorks-2026-red.svg)](https://www.solidworks.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![M8ven Score](https://m8ven.ai/badge/mcp/locense/solidworks-mcp-python-patched)](https://m8ven.ai/mcp/locense/solidworks-mcp-python-patched?s=readme)

本仓库是 [andrewbartels1/SolidworksMCP-python](https://github.com/andrewbartels1/SolidworksMCP-python) 的补丁版本，增加了对简体中文 SolidWorks 的视图名称兼容，并加强了一键工程图的布局校验。

> 这是非官方补丁仓库，与 Dassault Systèmes 及上游仓库维护者没有隶属关系。

完整的上游功能说明请参阅上游项目 README。

## 补丁内容

- SolidWorks 英文视图名失败时，自动尝试简体中文名称：
  - `*Front` → `*前视`
  - `*Back` → `*后视`
  - `*Left` → `*左视`
  - `*Right` → `*右视`
  - `*Top` → `*上视`
  - `*Bottom` → `*下视`
  - `*Isometric` → `*等轴测`
  - `*Trimetric` → `*三轴测`
  - `*Dimetric` → `*二轴测`
  - `*Current` → `*当前视图`
- 单个工程图视图与 `generate_drawing_package` 共用本地化名称回退。
- 中文视图方向可以正确识别为前视图、俯视图和侧视图。
- 自动布局会读取实际视图边界；视图移动失败或超出图纸时自动降低比例。
- 保存和导出 PDF 前强制重建图纸，并再次验证所有视图仍在规划区域内。
- 无法得到合格版面时返回明确错误，不再静默生成“看似成功”的图纸。

## 已验证环境

- Windows 11
- SolidWorks 2026 SP0.0，简体中文
- Python 3.13.4
- `solidworks-mcp-python` 2.1.0 + 本仓库补丁

验证结果：

- 上游相关适配器测试：496 项通过
- 工程图与本地化专项测试：102 项通过
- 实机自检：零件、装配体、工程图和 STEP 导出 4/4 通过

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

`SOLIDWORKS_MCP_TOOL_MODE="search"` 只向模型暴露四个入口工具，避免一次加载全部 150 多个工具。删除该环境变量可恢复完整工具列表。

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
