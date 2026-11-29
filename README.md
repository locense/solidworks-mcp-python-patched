<div align="center">

# ⚙️ SolidWorks MCP Python

### 中文兼容补丁 · 让 AI 更自然地驱动 SolidWorks

为 MCP 客户端提供零件、装配体与工程图自动化能力，<br>
重点增强中文基准面、标准视图名称和工程图布局。

[![Version](https://img.shields.io/badge/version-2.2.0.post1-2563eb?style=flat-square)](https://github.com/locense/solidworks-mcp-python-patched)
[![Python](https://img.shields.io/badge/Python-3.13%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![SolidWorks](https://img.shields.io/badge/SolidWorks-2026-E51837?style=flat-square)](https://www.solidworks.com/)
[![CI](https://img.shields.io/github/actions/workflow/status/locense/solidworks-mcp-python-patched/ci.yml?branch=main&label=CI&style=flat-square)](https://github.com/locense/solidworks-mcp-python-patched/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/License-MIT-F4B400?style=flat-square&logo=opensourceinitiative&logoColor=white)](LICENSE)

**当前版本** `2.2.0.post1`　·　**上游基线** `v2.2.0`　·　**非官方独立维护**

</div>

---

> **🎯 定位**
>
> 这不是一个“从零重写”的 SolidWorks 工具，而是在上游完整工具链之上，针对中文 CAD 工作流做的专项兼容补丁。保留上游能力，同时让模型名称、视图名称和工程图排版更符合中文 SolidWorks 环境。

| 🧩 项目 | 当前状态 |
| --- | --- |
| 🏷️ 补丁版本 | `2.2.0.post1` |
| 🌱 上游基线 | [andrewbartels1/SolidworksMCP-python](https://github.com/andrewbartels1/SolidworksMCP-python) `v2.2.0` |
| 🐍 运行环境 | Windows + Python 3.13+ |
| 🧪 实机验证 | SolidWorks 2026 简体中文环境 |
| 📜 许可协议 | MIT |

## ✨ 核心改进

| 能力 | 优化内容 |
| --- | --- |
| 🧭 **基准面与原点** | 接受简体、繁体名称及 `XY` / `XZ` / `YZ`，按模型中的实际实体识别默认基准面，并兼容重命名 |
| 🎥 **标准视图** | 优先读取模型自己的视图名称，再依次匹配英文、简体和繁体名称 |
| 🧊 **轴测与当前视图** | 支持 `三轴测` / `二轴测` / `当前视图` 等输入，适配中文视图调色板 |
| 📐 **工程图布局** | 基于实际视图边界检查排版，必要时降低比例；保存和导出前重建并复核布局 |
| 🧪 **模拟模式** | 与真实适配器共用标准方向名称表，无需连接 SolidWorks 也能测试工具调用 |

### 名称别名速查

| 输入示例 | 对应方向或实体 |
| --- | --- |
| `前视基准面` / `前視基準面` / `XY` | 前视基准面 |
| `上视基准面` / `上視基準面` / `XZ` | 上视基准面 |
| `右视基准面` / `右視基準面` / `YZ` | 右视基准面 |
| `前视` / `前視` / `front` | 前视图 |
| `等轴测` / `等角視` / `isometric` | 等轴测视图 |
| `三轴测` / `trimetric` | 上下二等角轴测 |
| `二轴测` / `dimetric` | 左右二等角轴测 |
| `当前视图` / `current` | 模型当前视图 |

> [!NOTE]
> `XY`、`XZ`、`YZ` 的对应关系沿用上游 2.2.0。从旧版升级时，建议核对依赖坐标面缩写的脚本。

## 🚀 快速开始

### 1. 准备环境

- Windows 系统
- Python **3.13+**
- 已安装并启动的 SolidWorks
- [uv](https://docs.astral.sh/uv/) 与 Git

### 2. 从源码安装

```powershell
git clone https://github.com/locense/solidworks-mcp-python-patched.git
cd solidworks-mcp-python-patched
uv venv .venv --python 3.13
uv pip install --python .venv\Scripts\python.exe -e .
```

### 3. 确认版本

```powershell
.\.venv\Scripts\python.exe -c "from importlib.metadata import version; print(version('solidworks-mcp-python'))"
```

输出应为：

```text
2.2.0.post1
```

> [!IMPORTANT]
> 本补丁应从当前仓库源码安装。直接执行 `pip install solidworks-mcp-python` 或 `uvx solidworks-mcp-python` 会使用 PyPI 上的上游发布内容，而不是本仓库的中文补丁。

## 🔌 连接 MCP 客户端

安装完成后，运行交互式配置向导：

```powershell
.\.venv\Scripts\solidworks-mcp-python.exe setup
```

向导可为支持的客户端生成启动配置。手动配置其他 MCP 客户端时：

- 连接方式选择 **stdio**
- 启动程序选择当前虚拟环境中的 `solidworks-mcp-python`
- 使用 `--year` 指定实际安装的 SolidWorks 版本

### 启动自检

以下示例使用 SolidWorks 2026：

```powershell
.\.venv\Scripts\solidworks-mcp-python.exe selftest --year 2026
```

完整的安装步骤、通用启动参数和开发检查，请参阅 [补丁版安装指南](docs/getting-started/patched-installation.md)。

## ✅ 兼容性与验证

当前补丁的实机验证覆盖 **SolidWorks 2026 简体中文环境**。繁体名称输入已在同一环境验证；其他年份和安装语言仍需分别验证。

> [!WARNING]
> 工程图检查可能提示尺寸未标注等问题。自动生成后仍应人工核对尺寸、比例和布局；名称兼容与排版检查不能替代完整的工程图审查。

## 📚 文档与反馈

| 资源 | 内容 |
| --- | --- |
| 🌐 [补丁文档网站](https://locense.github.io/solidworks-mcp-python-patched/) | 安装、使用与补丁说明 |
| 🧾 [2.2.0 补丁说明](docs/patches/2.2.0-review-zh.md) | 版本范围与验证内容 |
| 🧪 [实机自检结果](docs/patches/2.2.0-selftest.md) | SolidWorks 2026 自检记录 |
| 🤖 [自动化检查](https://github.com/locense/solidworks-mcp-python-patched/actions) | CI 与测试结果 |
| 📘 [上游 README 快照](README.upstream.md) | 原版功能与完整用法参考 |
| 📝 [上游更新记录](CHANGELOG.md) | 功能演进与历史变更 |
| 💬 [问题与建议](https://github.com/locense/solidworks-mcp-python-patched/issues) | 提交兼容性问题或改进建议 |

## ⚖️ 许可

本项目及上游代码采用 [MIT License](LICENSE)，并保留原始版权声明。

<div align="center">

**Made for a more natural Chinese SolidWorks workflow.**

如果这个补丁对你有帮助，欢迎点亮 ⭐ Star，或提交真实的兼容性反馈。

</div>
