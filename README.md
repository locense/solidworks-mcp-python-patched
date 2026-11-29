# SolidWorks MCP Python — 中文兼容补丁

[![Python 3.13+](https://img.shields.io/badge/python-3.13%2B-blue.svg)](https://www.python.org/downloads/)
[![CI](https://github.com/locense/solidworks-mcp-python-patched/actions/workflows/ci.yml/badge.svg)](https://github.com/locense/solidworks-mcp-python-patched/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

基于 [andrewbartels1/SolidworksMCP-python](https://github.com/andrewbartels1/SolidworksMCP-python) 的中文兼容补丁，为 MCP 客户端提供 SolidWorks 零件、装配体和工程图工具，重点改进中文基准面、标准视图名称及工程图布局。

当前补丁版本为 **`2.2.0.post1`**，基于上游 **`v2.2.0`**。这是独立维护的非官方补丁仓库，采用 MIT 许可。

## 补丁功能

- **基准面与原点**：接受简体、繁体名称，按模型实体识别默认基准面，兼容重命名。
- **标准视图**：优先使用模型实际名称，再依次尝试英文、简体和繁体名称。
- **轴测与当前视图**：支持 `三轴测`、`二轴测`、`当前视图` 等输入，适配中文 SolidWorks 的原生名称和视图调色板。
- **工程图布局**：根据实际视图边界检查排版，必要时降低比例；保存和导出前重建并复核布局，失败时返回错误。
- **模拟模式**：与真实适配器共用标准方向名称表，便于在不连接 SolidWorks 时测试工具调用。

| 输入示例 | 对应方向或实体 |
| --- | --- |
| `前视基准面`、`前視基準面`、`XY` | 前视基准面 |
| `上视基准面`、`上視基準面`、`XZ` | 上视基准面 |
| `右视基准面`、`右視基準面`、`YZ` | 右视基准面 |
| `前视`、`前視`、`front` | 前视图 |
| `等轴测`、`等角視`、`isometric` | 等轴测视图 |
| `三轴测`、`trimetric` | 上下二等角轴测 |
| `二轴测`、`dimetric` | 左右二等角轴测 |
| `当前视图`、`current` | 模型当前视图 |

`XY`、`XZ`、`YZ` 的对应关系沿用上游 2.2.0；从旧版升级时，应核对依赖坐标面缩写的脚本。

## 安装

真实 CAD 操作需要 Windows、已安装并启动的 SolidWorks，以及 Python 3.13+。下面使用 [uv](https://docs.astral.sh/uv/) 在仓库目录创建独立环境：

```powershell
git clone https://github.com/locense/solidworks-mcp-python-patched.git
cd solidworks-mcp-python-patched
uv venv .venv --python 3.13
uv pip install --python .venv\Scripts\python.exe -e .
```

检查已安装版本：

```powershell
.\.venv\Scripts\python.exe -c "from importlib.metadata import version; print(version('solidworks-mcp-python'))"
```

输出应为 `2.2.0.post1`。本补丁从当前仓库源码安装；直接从 PyPI 安装同名包会使用上游发布内容。

## 连接 MCP 客户端

安装后，可运行交互式配置向导，为其支持的客户端生成启动配置：

```powershell
.\.venv\Scripts\solidworks-mcp-python.exe setup
```

手动配置其他客户端时，选择 **stdio** 连接，使用当前安装环境中的 `solidworks-mcp-python` 可执行程序，并按实际 SolidWorks 版本传入 `--year`。客户端配置由使用者在自己的环境中生成。

启动自检示例（SolidWorks 2026）：

```powershell
.\.venv\Scripts\solidworks-mcp-python.exe selftest --year 2026
```

完整步骤、通用启动参数和开发检查见 [补丁版安装指南](docs/getting-started/patched-installation.md)。

## 兼容性与验证

补丁的实机验证覆盖 **SolidWorks 2026 简体中文环境**。繁体名称输入已在该环境验证；其他年份和安装语言的兼容性需要分别验证。

工程图检查可能提示未标注尺寸等问题。自动生成后仍应核对尺寸、比例和布局；名称兼容与排版检查不替代工程图完整性审查。

- [2.2.0 补丁说明与验证范围](docs/patches/2.2.0-review-zh.md)
- [实机自检结果](docs/patches/2.2.0-selftest.md)
- [自动化检查](https://github.com/locense/solidworks-mcp-python-patched/actions)

## 文档与反馈

- [补丁文档网站](https://locense.github.io/solidworks-mcp-python-patched/)
- [上游 README 快照](README.upstream.md)：原版功能和用法参考；安装本补丁请使用本文步骤。
- [上游更新记录](CHANGELOG.md)
- [问题与建议](https://github.com/locense/solidworks-mcp-python-patched/issues)

## 许可

本项目及上游代码采用 [MIT License](LICENSE)，保留原始版权声明。
