# PlotJuggler 中文版 · 安装与使用

请按下载文件的完整版本号选择指南。每份指南都列出本版的安装包、SHA-256、安装命令、日志导入步骤和测试范围。

| 中文预发布版 | Ubuntu 24.04 与 Windows x64 | 改动和限制 |
| --- | --- | --- |
| [4.2.2-zh.1.rc.3](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2-zh.1.rc.3) | [下载、校验与安装](INSTALL-4.2.2-zh.1.rc.3.md) | [发布说明](RELEASE-4.2.2-zh.1.rc.3.md) |
| [4.2.1-zh.1.rc.2](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1-zh.1.rc.2) | [下载、校验与安装](INSTALL-4.2.1-zh.1.rc.2.md) | [发布说明](RELEASE-4.2.1-zh.1.rc.2.md) |

[中文正式版](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/latest) · [独立配置目录](ISOLATED_PROFILE.zh-CN.md) · [开发线首页](../../README.md)

## 安装前

- 备份布局和配置。试用不同版本时使用独立目录，避免共用扩展市场插件和设置。
- 从同一发布页下载安装包和 `SHA256SUMS.txt`。请先核对所选文件的 SHA-256，校验不一致时请重新下载。
- 这两个预发布版的 Ubuntu 包面向 24.04。Windows 离线安装器未签名，卸载会删除整个安装目录。

## 首次使用

应用默认使用简体中文。可在首选项中切换到繁體中文（台灣）或 English，重启后生效。打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`），在左侧展开数据集，将数值字段拖入图表。保存布局后请保留原始日志。
