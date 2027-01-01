# PlotJuggler 4.2.3-zh.1.rc.2 · 中文 + ArduPilot BIN（内部修复候选）

**本版调整首选项“外观”页的布局，修正“无边框窗口”和“启动时检查更新”在部分尺寸下的文字裁切。暂停实时显示时仍可回看，应用继续接收并缓冲数据。**

[本版 README](../../README-4.2.3-zh.1.rc.2.md) · [安装与使用](INSTALL-4.2.3-zh.1.rc.2.md#安装与使用) · [版本与来源](#版本与来源)

## 版本与来源

`4.2.3-zh.1.rc.2` 为内部修复候选。`v4.2.3-zh.1.rc.2` 仅表示标签命名格式，不创建 Git 标签或公开下载。本轮只验证本地构建，不制作四种发行包。请按完整提交号识别源码和测试记录。

| 来源 | Git 标签 | 源码提交 |
| --- | --- | --- |
| 上游正式版 | [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) | [`f4532d08bfac`](https://github.com/PlotJuggler/PlotJuggler/commit/f4532d08bfacf78af5490265890ca76c5f8f5b11) |
| 内部修复候选 | `v4.2.3-zh.1.rc.2`（命名格式） | 以本地验收记录中的完整提交为准 |

内部修复候选 `4.2.3-zh.1.rc.2` 不改变 Latest。DEB 版本映射为 `4.2.3~zh.1~rc.2-1`。文件名示例按命名规则把 `~` 映射为 `.`。Windows 安装器工具链固定为 Qt Installer Framework（IFW）`4.11.1`，组件版本为 `4.2.3.1.0.2`。

<details>
<summary>源码与插件版本</summary>

- 上游源码提交 `f4532d08bfacf78af5490265890ca76c5f8f5b11`。汉化源码以本地验收记录中的完整提交为准。
- 独立 BIN 插件 `1.3.0-pj4.rc.1` 随宿主编译，固定提交为 [`bda1161851395ba3c7499546fdabb4269ffc8ff2`](https://github.com/reliable-ly0411/plotjuggler-apbin-plugins/commit/bda1161851395ba3c7499546fdabb4269ffc8ff2)。
- 浏览器官方插件固定在 [`bed43236d647`](https://github.com/PlotJuggler/pj-official-plugins/commit/bed43236d647ac7c26a1b44851fae5c92f859b91)，与桌面原生插件分别管理。

</details>

[上游发布页](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) 的说明全文如下，PR 链接使用单向跳转。

<details>
<summary>上游 4.2.3 发布说明（全文）</summary>

> ## What's Changed
> * fix(log): the source and category filters work where char is unsigned (arm64 snap build) by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1858
> * docs(skills): drop a missing Agent parameter and an empty emphasis marker by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1865
> * feat(streaming): one memory budget for all live images and clouds, set in Preferences by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1867
> * fix(plotting): many plot tabs no longer widen the window past the screen by @Alvvalencia in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1861
> * feat(datastore): a live hold join uses the newest sample, and waits only after a late one by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1868
> * feat(scripting): a hold join can follow any input and leave out stale samples by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1870
> * fix(streaming): pausing the stream pauses playback, so the slider scrubs back by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1869
> * fix(wasm): a warning opened while the welcome dialog is up stacks over it by @AlexandreLOTTE in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1864
> * ci: remove the daily workflow that opens the browser plugins pin PR by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1872
> * chore(release): PlotJuggler 4.2.3 by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1873
> * fix(build): Qwt downloads from the PlotJuggler/Qwt mirror, then SourceForge by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1875
> * fix(packaging): fix uninstalling via Windows 11 settings by @fwolter in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1874
>
> ## New Contributors
> * @AlexandreLOTTE made their first contribution in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1864
> * @fwolter made their first contribution in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1874
>
> **Full Changelog**: https://github.com/PlotJuggler/PlotJuggler/compare/4.2.2...4.2.3

</details>

汉化基线为预发布版 [`v4.2.3-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3-zh.1.rc.1)，对应提交 [`779a34c09896`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/779a34c098967d9703b1694663220921384bbb59)。

## 本版改动

**外观页文字裁切**　在首选项的“外观”页，部分窗口尺寸下有两处文字可能被裁切。在 Ubuntu 24.04 上，已发布的 `4.2.3-zh.1.rc.1` AppImage 和 DEB 均复现了繁中「無邊框視窗（需重新啟動）」的裁字问题，涉及 560×400、760×600 和 980×740 三种尺寸。另在本地试验构建中，英文界面放大至 980×740 时，截图显示 `Check for updates on startup`（启动时检查更新）也有裁字。本版调整这两行的布局并补充三语回归检查，保留原译文、开关行为和配置键。

- **实时数据**　在首选项中调节“图像和点云的流式内存上限（MiB）”。所有实时流共用这一额度。暂停实时显示时，播放也会暂停，可拖动时间轴回看。应用会继续接收并缓冲新数据。要停止接收，请停止数据流。
- **多输入脚本**　使用 `join = "hold"` 时，`clock_input` 从 0 开始编号，用于指定时间基准。`max_age` 的单位为秒，0 或正无穷表示不限。只要有一个沿用的样本超龄，整行就不会写入。实时计算先使用最新可用样本，发现迟到样本后再调整等待时间。
- **绘图与日志**　上游修复了图表标签过多时窗口超出屏幕的问题，并修正了部分平台上日志来源和类别的筛选行为。
- **中文界面与插件**　与 `4.2.2+zh.1` 相比，简体中文和繁體中文（台灣）各新增 2 条流式内存设置相关词条，另修订已有译文 15 条，其中简中 3 条、繁中 12 条。两种中文均明确提示暂停显示时仍会接收数据。繁中修订还包括「重新整理衍生標記」「已轉為檔案資料來源」「標準格式」和「顯示游標所在資料點的數值」。保留 CSV、Windows ULog 中文路径修复和独立的 ArduPilot DataFlash BIN 加载器。
- **Windows 安装器**　上游修正了通过 Windows 11 设置卸载的问题。这一行为需在 Windows 11 上单独验证。

本版使用 Qt `6.12.0`、宿主 SDK `1.2.0`。原生插件沿用 `4.2.2+zh.1` 的版本锁，包括 BIN `1.3.0-pj4.rc.1`、CSV `1.0.7` 和 ULog `1.1.2`。

## 下载与校验

以下只列命名规则。本候选不生成安装包、便携包或 `SHA256SUMS.txt`。日常使用请下载[中文正式版](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/latest)。

Linux 本地验收面向 Ubuntu 24.04 x86_64，不涉及 Ubuntu 22.04。

| 目标平台 | 格式 | 文件名示例（未打包） |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | AppImage | `PlotJuggler-4.2.3-zh.1.rc.2-x86_64-zh-CN.AppImage` |
| Ubuntu 24.04 amd64 | DEB | `plotjuggler4_4.2.3.zh.1.rc.2-1_amd64-zh-CN.deb` |
| Windows x64 | 便携 ZIP | `PlotJuggler-4.2.3-zh.1.rc.2-Windows-x64-portable-zh-CN.zip` |
| Windows x64 | 离线安装器 | `PlotJuggler-4.2.3-zh.1.rc.2-Windows-x64-zh-CN.exe` |

## 安装与使用

本候选无需安装。请从独立的本地构建目录启动应用，使用 `--profile-dir` 指定新的配置目录，避免改写日常设置。新配置默认使用简体中文。切换至繁體中文（台灣）或 English 后重启生效。

- **导入日志**　打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，展开左侧数据集，将数值字段拖入图表。

## 测试结果

复验时需分别记录 Ubuntu 和 Windows 的实际窗口尺寸，在简中、繁中和英文界面分别检查“无边框窗口”和“启动时检查更新”两行的文字边界、相邻控件与开关操作，并逐张审阅截图。应区分默认尺寸、系统最小尺寸与放大窗口，注明原问题中各尺寸的复测情况。

修复候选仅做本地验证。只有正式版进入 AppImage、DEB、便携 ZIP 和离线安装器的打包与原包验收阶段。

结果按候选提交和平台分别记录通过、失败、跳过与未运行项。

## 已知问题与备注

- 首选项中的内存上限只约束所有实时流共享的图像、点云等对象。进程总内存还包括其他分配。超过上限时，即使仍在缓冲时长内，也会先丢弃最早的对象。暂停期间，新到数据最多还可额外占用同等大小的内存。
- 3.x 的 Qt 5 插件无法直接加载。部分第三方插件界面仍为英文。ROS 2 订阅需要另行安装和配置 ROS 2。
- 本次不发布任何安装包。浏览器回归与桌面应用的验证分别记录。
