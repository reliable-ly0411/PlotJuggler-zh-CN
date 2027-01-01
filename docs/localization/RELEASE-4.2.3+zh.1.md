# PlotJuggler 4.2.3+zh.1 · 中文 + ArduPilot BIN（正式版）

**本版调整首选项“外观”页的布局，修正“无边框窗口”和“启动时检查更新”在部分尺寸下的文字裁切。暂停实时显示时仍可回看，应用继续接收并缓冲数据。**

[本版 README](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/v4.2.3%2Bzh.1/README-4.2.3%2Bzh.1.md) · [安装与使用](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/v4.2.3%2Bzh.1/docs/localization/INSTALL-4.2.3%2Bzh.1.md#安装与使用) · [源码](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.3%2Bzh.1)

## 版本与来源

| 来源 | Git 标签 | 源码提交 |
| --- | --- | --- |
| 上游正式版 | [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) | [`f4532d08bfac`](https://github.com/PlotJuggler/PlotJuggler/commit/f4532d08bfacf78af5490265890ca76c5f8f5b11) |
| 中文正式版 | [`v4.2.3+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.3%2Bzh.1) | [标签对应的提交](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commits/v4.2.3%2Bzh.1) |

本版沿用上游 `4.2.3` 的版本号，`+zh.1` 为汉化构建标识。DEB 包内版本为 `4.2.3+zh.1-1`，Windows 离线安装器的构建目标为 Qt Installer Framework（IFW）`4.11.1`，组件版本为 `4.2.3.1.1.0`。

正式版以内部修复候选 `4.2.3-zh.1.rc.2`（提交 `dbd8b2c53b9ec4a1e833cdde7fe799eaef73dcbe`）为基础。原预发布版为 [`v4.2.3-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3-zh.1.rc.1)，对应提交 [`779a34c09896`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/779a34c098967d9703b1694663220921384bbb59)。正式版源码以正式标签为准。

<details>
<summary>源码与插件版本</summary>

- 上游源码提交 `f4532d08bfacf78af5490265890ca76c5f8f5b11`。汉化源码以本版标签对应的提交为准。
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

## 本版改动

**外观页文字裁切**　在 Ubuntu 24.04 上，已发布的 `4.2.3-zh.1.rc.1` AppImage 和 DEB 均复现了繁中「無邊框視窗（需重新啟動）」的裁字问题，涉及 560×400、760×600 和 980×740 三种尺寸。另在本地试验构建中，英文界面放大至 980×740 时，截图显示 `Check for updates on startup`（启动时检查更新）也有裁字。本版调整了这两行的布局，保留原有开关设置。

- **实时数据**　在首选项中调节“图像和点云的流式内存上限（MiB）”。所有实时流共用这一额度。暂停实时显示时，播放也会暂停，可拖动时间轴回看。应用会继续接收并缓冲新数据。要停止接收，请停止数据流。
- **多输入脚本**　使用 `join = "hold"` 时，`clock_input` 从 0 开始编号，用于指定时间基准。`max_age` 的单位为秒，0 或正无穷表示不限。只要有一个沿用的样本超龄，整行就不会写入。实时计算先使用最新可用样本，发现迟到样本后再调整等待时间。
- **绘图与日志**　上游修复了图表标签过多时窗口超出屏幕的问题，并修正了部分平台上日志来源和类别的筛选行为。
- **中文界面与插件**　与 `4.2.2+zh.1` 相比，简体中文和繁體中文（台灣）各新增 2 条流式内存设置相关词条，另修订已有译文 15 条，其中简中 3 条、繁中 12 条。两种中文均明确提示暂停显示时仍会接收数据。繁中修订还包括「重新整理衍生標記」「已轉為檔案資料來源」「標準格式」和「顯示游標所在資料點的數值」。保留 CSV、Windows ULog 中文路径修复和独立的 ArduPilot DataFlash BIN 加载器。
- **Windows 安装器**　上游修正了通过 Windows 11 设置卸载的问题。有关 Windows 11 设置中卸载功能的验证情况，请参阅[正式发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3%2Bzh.1)。

本版使用 Qt `6.12.0`、宿主 SDK `1.2.0`。原生插件沿用 `4.2.2+zh.1` 的版本锁，包括 BIN `1.3.0-pj4.rc.1`、CSV `1.0.7` 和 ULog `1.1.2`。

## 下载与校验

本版中文 Linux 包面向 Ubuntu 24.04 x86_64，不支持 Ubuntu 22.04。

| 平台 | 格式 | 下载文件 |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | AppImage | [PlotJuggler-4.2.3+zh.1-x86_64-zh-CN.AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3%2Bzh.1/PlotJuggler-4.2.3%2Bzh.1-x86_64-zh-CN.AppImage) |
| Ubuntu 24.04 amd64 | DEB | [plotjuggler4_4.2.3+zh.1-1_amd64-zh-CN.deb](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3%2Bzh.1/plotjuggler4_4.2.3%2Bzh.1-1_amd64-zh-CN.deb) |
| Windows x64 | 便携 ZIP | [PlotJuggler-4.2.3+zh.1-Windows-x64-portable-zh-CN.zip](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3%2Bzh.1/PlotJuggler-4.2.3%2Bzh.1-Windows-x64-portable-zh-CN.zip) |
| Windows x64 | 离线安装器 | [PlotJuggler-4.2.3+zh.1-Windows-x64-zh-CN.exe](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3%2Bzh.1/PlotJuggler-4.2.3%2Bzh.1-Windows-x64-zh-CN.exe) |

按平台选择一种格式，下载同版 [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3%2Bzh.1/SHA256SUMS.txt) 核对所选文件的 SHA-256。GitHub 自动生成的源码压缩包不含子模块。

下载链接在发布后生效。四个原包的文件大小与 SHA-256 见[本版发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3%2Bzh.1)。

## 安装与使用

升级前请备份布局和配置。新配置默认使用简体中文。可在首选项中切换至繁體中文（台灣）或 English，重启后生效。Windows 离线安装器仅提供简体中文和英语。

- **Ubuntu**　给 AppImage 添加执行权限后运行，或在下载目录执行 `sudo apt install ./plotjuggler4_4.2.3+zh.1-1_amd64-zh-CN.deb` 安装 DEB，再运行 `plotjuggler4`。
- **Windows x64**　完整解压便携 ZIP 后运行 `bin\PlotJuggler4.exe`，也可使用离线安装器。
- **导入日志**　打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，展开左侧数据集，将数值字段拖入图表。

## 测试结果

验收范围包括 Ubuntu 的 AppImage、DEB 和 Windows 的便携 ZIP、离线安装器，检查简体中文、繁體中文（台灣）和 English 启动、插件加载以及 CSV、ArduPilot BIN、PX4 ULog 导入与曲线显示。首选项“外观”页的专项检查涵盖四种窗口尺寸（默认、最小、760×600、980×740）下的文字布局、两项开关的点击操作，以及保存后重新打开首选项时的开关状态。各平台的实测系统、运行方式、完整结果、限制和未验证项见[正式发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3%2Bzh.1)。

## 已知问题与备注

- 首选项中的内存上限只约束所有实时流共享的图像、点云等对象。进程总内存还包括其他分配。超过上限时，即使仍在缓冲时长内，也会先丢弃最早的对象。暂停期间，新到数据最多还可额外占用同等大小的内存。
- Windows 离线安装器请选用路径仅含 ASCII 字符的独立空目录。卸载会删除整个安装目录，请将日志和布局保存在其他位置。
- 3.x 的 Qt 5 插件无法直接加载。扩展市场更新可能替换随包插件，部分第三方插件界面仍为英文。ROS 2 订阅需要另行安装和配置 ROS 2。
- 本版中文下载包仅面向 Ubuntu 24.04 x86_64 和 Windows x64。上游浏览器版、macOS 和 ARM 发行包不在本版中文包的验证范围内。
