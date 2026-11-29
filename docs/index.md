# SolidWorks MCP 中文兼容补丁

为 SolidWorks MCP 增加中文基准面、标准视图和工程图布局兼容。当前补丁版本为 `2.2.0.post1`，基于上游 `v2.2.0`，从本仓库源码安装。

[![CI](https://github.com/locense/solidworks-mcp-python-patched/actions/workflows/ci.yml/badge.svg)](https://github.com/locense/solidworks-mcp-python-patched/actions/workflows/ci.yml)

## 开始使用

1. 按 [补丁版安装指南](getting-started/patched-installation.md) 获取源码并创建独立环境。
2. 在安装环境中运行 `solidworks-mcp-python setup`，或为 MCP 客户端配置 stdio 启动程序。
3. 启动 SolidWorks，运行自检并确认客户端已连接。

真实 CAD 操作需要 Windows；模拟模式、测试和文档构建可在其他平台运行。

## 补丁范围

- 接受简体、繁体基准面及原点名称，兼容默认实体重命名。
- 优先使用模型实际标准视图名，再尝试英文、简体和繁体名称。
- 支持中文轴测名称及当前视图调色板。
- 按实际视图边界检查布局，并在保存和导出前重建及复核。

上游 2.2.0 的坐标面映射为 `XY` → 前视基准面、`XZ` → 上视基准面、`YZ` → 右视基准面。

## 验证范围

已记录的实机验证覆盖 SolidWorks 2026 简体中文环境。完整结果、复现方式及兼容性范围见 [补丁验证报告](patches/2.2.0-review-zh.md) 和 [基础自检结果](patches/2.2.0-selftest.md)。自动化检查以 [GitHub Actions](https://github.com/locense/solidworks-mcp-python-patched/actions) 的对应提交结果为准。

## 技术文档

本站保留上游的工具、架构和教程参考。上游文档中的 PyPI 安装、上游发布和历史演示数据属于原版；安装中文补丁时使用本站的补丁版安装指南。

- [工具目录](user-guide/tool-catalog/index.md)
- [架构说明](user-guide/architecture.md)
- [平台和连接方式](user-guide/platform-connectivity.md)
- [功能进度](progress.md)
- [原版安装参考](getting-started/installation.md)

## 反馈与许可

问题和建议请提交到 [补丁仓库 Issues](https://github.com/locense/solidworks-mcp-python-patched/issues)，并注明补丁版本、SolidWorks 年份和安装语言。日志或截图应去除个人路径、账号和凭据。

本项目基于 [上游项目](https://github.com/andrewbartels1/SolidworksMCP-python) 独立维护，采用 [MIT License](https://github.com/locense/solidworks-mcp-python-patched/blob/main/LICENSE)，保留原始版权声明。
