# PlotJuggler 中文版 · 安装与使用

已公开的版本请按完整版本号选择指南，从同一发布页下载安装包和 `SHA256SUMS.txt`。内部候选不公开下载。日常使用请选择已发布的正式版。

| 上游标签 | 汉化标签 | 版本状态 | 使用与发布说明 |
| --- | --- | --- | --- |
| [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) | `v4.2.3-zh.1.rc.2` | 内部修复候选 | [README](../../README-4.2.3-zh.1.rc.2.md) · [安装指南](INSTALL-4.2.3-zh.1.rc.2.md) · [发布说明](RELEASE-4.2.3-zh.1.rc.2.md) |
| [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) | [`v4.2.3-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3-zh.1.rc.1) | 历史预发布版 | [README](../../README-4.2.3-zh.1.rc.1.md) · [安装指南](INSTALL-4.2.3-zh.1.rc.1.md) · [发布说明](RELEASE-4.2.3-zh.1.rc.1.md) |
| [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) | [`v4.2.2+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2%2Bzh.1) | 中文正式版 | [README](../../README-4.2.2+zh.1.md) · [安装指南](INSTALL-4.2.2+zh.1.md) · [发布说明](RELEASE-4.2.2+zh.1.md) |
| [`4.2.1`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) | [`v4.2.1+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1%2Bzh.1) | 中文正式版 | [README](../../README-4.2.1+zh.1.md) · [安装指南](INSTALL-4.2.1+zh.1.md) · [发布说明](RELEASE-4.2.1+zh.1.md) |
| [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) | [`v4.2.2-zh.1.rc.3`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2-zh.1.rc.3) | 历史预发布版 | [README](../../README-4.2.2-zh.1.rc.3.md) · [安装指南](INSTALL-4.2.2-zh.1.rc.3.md) · [发布说明](RELEASE-4.2.2-zh.1.rc.3.md) |
| [`4.2.1`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) | [`v4.2.1-zh.1.rc.2`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1-zh.1.rc.2) | 历史预发布版 | [README](../../README-4.2.1-zh.1.rc.2.md) · [安装指南](INSTALL-4.2.1-zh.1.rc.2.md) · [发布说明](RELEASE-4.2.1-zh.1.rc.2.md) |

[中文正式版](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/latest) · [全部发布](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases) · [独立配置目录](ISOLATED_PROFILE.zh-CN.md) · [仓库首页](../../README.md)

## 安装前

- `4.2.3-zh.1.rc.2` 只验证本地构建，不制作安装包或便携包。
- `4.2.3-zh.1.rc.1` 的中文 Linux 包面向 Ubuntu 24.04 x86_64，不支持 Ubuntu 22.04。
- 日常使用可选 [4.2.2+zh.1 安装指南](INSTALL-4.2.2+zh.1.md)。旧预发布版 `4.2.2-zh.1.rc.3` 和 `4.2.1-zh.1.rc.2` 的 Ubuntu 包面向 24.04。请按版本查看支持范围。
- 核对所选文件的 SHA-256。校验不一致时请重新取得同批文件。Windows 离线安装器请选独立空目录，卸载会删除整个安装目录。
- 试用不同版本时可用 `--profile-dir` 指定独立的应用配置目录。此选项不影响安装器及维护工具。

## 首次使用

在首选项的“外观”页，部分窗口尺寸下有两处文字可能被裁切。在 Ubuntu 24.04 上，已发布的 `4.2.3-zh.1.rc.1` AppImage 和 DEB 均复现了繁中「無邊框視窗（需重新啟動）」的裁字问题，涉及 560×400、760×600 和 980×740 三种尺寸。另在本地试验构建中，英文界面放大至 980×740 时，截图显示 `Check for updates on startup`（启动时检查更新）也有裁字。本版调整这两行的布局并补充三语回归检查，保留原译文、开关行为和配置键。

升级前请备份布局和配置。新配置默认使用简体中文。可在首选项中切换至繁體中文（台灣）或 English，重启后生效。已发布版本的 Windows 离线安装器提供简体中文和英语。

打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`），在左侧展开数据集，将数值字段拖入图表。保存布局后请保留原始日志。

使用 `4.2.3-zh.1.rc.2` 查看实时数据时，请区分暂停显示和停止数据流。暂停实时显示时，播放也会暂停，可拖动时间轴回看。应用会继续接收并缓冲新数据。要停止接收，请停止数据流。
