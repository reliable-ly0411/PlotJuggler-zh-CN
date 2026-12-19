# PlotJuggler 中文版 · 安装与使用

请按下载文件的完整版本号选择指南。每份指南都列出本版的安装包、SHA-256、安装命令、日志导入步骤和测试范围。

| 中文正式版 | Ubuntu 与 Windows x64 | 改动和限制 |
| --- | --- | --- |
| [4.2.2+zh.1](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2%2Bzh.1) | [下载、校验与安装](INSTALL-4.2.2+zh.1.md) | [发布说明](RELEASE-4.2.2+zh.1.md) |
| [4.2.1+zh.1](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1%2Bzh.1) | [下载、校验与安装](INSTALL-4.2.1+zh.1.md) | [发布说明](RELEASE-4.2.1+zh.1.md) |

[全部版本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases) · [独立配置目录](ISOLATED_PROFILE.zh-CN.md) · [项目首页](../../README.md)

## 安装前

- 备份布局和配置。试用不同版本时使用独立目录，避免共用扩展市场插件和设置。
- 从同一发布页下载安装包和 `SHA256SUMS.txt`。请先核对所选文件的 SHA-256，校验不一致时请重新下载。
- Windows 离线安装器（IFW）不支持非 ASCII 安装路径。请使用路径仅含 ASCII 字符的独立空目录，或选择便携 ZIP。卸载会删除整个安装目录，请把日志和布局保存在其他位置。

## 首次使用

应用默认使用简体中文。可在首选项中切换到繁體中文（台灣）或 English，重启后生效。打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`），在左侧展开数据集，将数值字段拖入图表。保存布局后请保留原始日志。
