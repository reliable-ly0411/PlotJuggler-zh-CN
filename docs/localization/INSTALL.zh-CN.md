# PlotJuggler 中文版 · 安装与使用

请按完整版本号选择指南，从同一发布页下载安装包和 `SHA256SUMS.txt`。下载链接在发布后生效。请以对应发布页列出的系统版本、测试结果和附件为准。

| 上游标签 | 汉化标签 | 版本状态 | 使用与发布说明 |
| --- | --- | --- | --- |
| [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) | [`v4.2.3+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3%2Bzh.1) | 中文正式版 | [README](../../README-4.2.3+zh.1.md) · [安装指南](INSTALL-4.2.3+zh.1.md) · [发布说明](RELEASE-4.2.3+zh.1.md) |
| [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) | `4.2.3-zh.1.rc.2`（未建公开标签） | 内部修复候选 | [README](../../README-4.2.3-zh.1.rc.2.md) · [安装指南](INSTALL-4.2.3-zh.1.rc.2.md) · [发布说明](RELEASE-4.2.3-zh.1.rc.2.md) |
| [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) | [`v4.2.3-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3-zh.1.rc.1) | 历史预发布版 | [README](../../README-4.2.3-zh.1.rc.1.md) · [安装指南](INSTALL-4.2.3-zh.1.rc.1.md) · [发布说明](RELEASE-4.2.3-zh.1.rc.1.md) |
| [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) | [`v4.2.2+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2%2Bzh.1) | 中文正式版 | [README](../../README-4.2.2+zh.1.md) · [安装指南](INSTALL-4.2.2+zh.1.md) · [发布说明](RELEASE-4.2.2+zh.1.md) |
| [`4.2.1`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) | [`v4.2.1+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1%2Bzh.1) | 中文正式版 | [README](../../README-4.2.1+zh.1.md) · [安装指南](INSTALL-4.2.1+zh.1.md) · [发布说明](RELEASE-4.2.1+zh.1.md) |
| [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) | [`v4.2.2-zh.1.rc.3`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2-zh.1.rc.3) | 历史预发布版 | [README](../../README-4.2.2-zh.1.rc.3.md) · [安装指南](INSTALL-4.2.2-zh.1.rc.3.md) · [发布说明](RELEASE-4.2.2-zh.1.rc.3.md) |
| [`4.2.1`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) | [`v4.2.1-zh.1.rc.2`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1-zh.1.rc.2) | 历史预发布版 | [README](../../README-4.2.1-zh.1.rc.2.md) · [安装指南](INSTALL-4.2.1-zh.1.rc.2.md) · [发布说明](RELEASE-4.2.1-zh.1.rc.2.md) |

[中文正式版](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/latest) · [全部发布](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases) · [独立配置目录](ISOLATED_PROFILE.zh-CN.md) · [仓库首页](../../README.md)

## 安装前

- 正式版请参阅 [4.2.3+zh.1 安装指南](INSTALL-4.2.3+zh.1.md)。本版中文 Linux 包面向 Ubuntu 24.04 x86_64，不支持 Ubuntu 22.04。
- `4.2.3-zh.1.rc.2` 为内部修复候选，未发行安装包。
- `4.2.3-zh.1.rc.1` 的中文 Linux 包面向 Ubuntu 24.04 x86_64，不支持 Ubuntu 22.04。
- 旧预发布版 `4.2.2-zh.1.rc.3` 和 `4.2.1-zh.1.rc.2` 的 Ubuntu 包面向 24.04。请按版本查看支持范围。
- 核对所选文件的 SHA-256。校验不一致时请重新下载。Windows 离线安装器请选独立空目录，卸载会删除整个安装目录。
- 试用不同版本时可用 `--profile-dir` 指定独立的应用配置目录。此选项不影响安装器及维护工具。

## 首次使用

首选项“外观”页的“无边框窗口”和“启动时检查更新”两行已调整布局，修复了文字裁切问题。升级后无需重新设置这两个开关。

升级前请备份布局和配置。新配置默认使用简体中文。可在首选项中切换至繁體中文（台灣）或 English，重启后生效。Windows 离线安装器仅提供简体中文和英语。

打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`），在左侧展开数据集，将数值字段拖入图表。保存布局后请保留原始日志。

使用 `4.2.3+zh.1` 查看实时数据时，请区分暂停显示和停止数据流。暂停实时显示时，播放也会暂停，可拖动时间轴回看。应用会继续接收并缓冲新数据。要停止接收，请停止数据流。
