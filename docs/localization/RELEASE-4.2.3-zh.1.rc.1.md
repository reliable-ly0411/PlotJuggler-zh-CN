# PlotJuggler 4.2.3-zh.1.rc.1 · 中文 + ArduPilot BIN（预发布）

**暂停实时显示后可回看已接收的数据，应用仍会接收并缓冲新数据。本版新增图像与点云的流式内存上限设置，并更新简繁中文界面提示。**

[本版 README](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/v4.2.3-zh.1.rc.1/README-4.2.3-zh.1.rc.1.md) · [安装与使用](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/v4.2.3-zh.1.rc.1/docs/localization/INSTALL-4.2.3-zh.1.rc.1.md#安装与使用) · [源码](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.3-zh.1.rc.1)

## 版本与来源

| 来源 | Git 标签 | 源码提交 |
| --- | --- | --- |
| 上游正式版 | [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) | [`f4532d08bfac`](https://github.com/PlotJuggler/PlotJuggler/commit/f4532d08bfacf78af5490265890ca76c5f8f5b11) |
| 中文预发布版 | [`v4.2.3-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.3-zh.1.rc.1) | [`779a34c09896`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/779a34c098967d9703b1694663220921384bbb59) |

本仓库的非官方中文预发布版 `4.2.3-zh.1.rc.1` 不设置为 Latest。DEB 包内版本为 `4.2.3~zh.1~rc.1-1`，公开文件名把 `~` 改为 `.`。Windows 离线安装器使用 Qt Installer Framework（IFW）`4.11.1`，组件版本为 `4.2.3.1.0.1`。

<details>
<summary>源码与插件版本</summary>

- 汉化源码 [`779a34c098967d9703b1694663220921384bbb59`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/779a34c098967d9703b1694663220921384bbb59)，文件树 `cf247cb0af0c27a291bfd75fe69245b57f311bb8`。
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

- **实时数据**　在首选项中调节“图像和点云的流式内存上限（MiB）”。所有实时流共用这一额度。暂停实时显示时，播放也会暂停，可拖动时间轴回看。应用会继续接收并缓冲新数据。要停止接收，请停止数据流。
- **多输入脚本**　使用 `join = "hold"` 时，`clock_input` 从 0 开始编号，用于指定时间基准。`max_age` 的单位为秒，0 或正无穷表示不限。只要有一个沿用的样本超龄，整行就不会写入。实时计算先使用最新可用样本，发现迟到样本后再调整等待时间。
- **绘图与日志**　上游修复了图表标签过多时窗口超出屏幕的问题，并修正了部分平台上日志来源和类别的筛选行为。
- **中文界面与插件**　与 `4.2.2+zh.1` 相比，简体中文和繁體中文（台灣）各新增 2 条流式内存设置相关词条，另修订已有译文 15 条，其中简中 3 条、繁中 12 条。两种中文均明确提示暂停显示时仍会接收数据。繁中修订还包括「重新整理衍生標記」「已轉為檔案資料來源」「標準格式」和「顯示游標所在資料點的數值」。保留 CSV、Windows ULog 中文路径修复和独立的 ArduPilot DataFlash BIN 加载器。
- **Windows 安装器**　上游修正了通过 Windows 11 设置卸载的问题。本版仅在 Windows 10 上验证卸载。

本版使用 Qt `6.12.0`、宿主 SDK `1.2.0`。原生插件沿用 `4.2.2+zh.1` 的版本锁，包括 BIN `1.3.0-pj4.rc.1`、CSV `1.0.7` 和 ULog `1.1.2`。

## 下载与校验

本版中文 Linux 包面向 Ubuntu 24.04 x86_64，不支持 Ubuntu 22.04。

| 平台 | 格式 | 下载文件 |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | AppImage | [PlotJuggler-4.2.3-zh.1.rc.1-x86_64-zh-CN.AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/PlotJuggler-4.2.3-zh.1.rc.1-x86_64-zh-CN.AppImage) |
| Ubuntu 24.04 amd64 | DEB | [plotjuggler4_4.2.3.zh.1.rc.1-1_amd64-zh-CN.deb](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/plotjuggler4_4.2.3.zh.1.rc.1-1_amd64-zh-CN.deb) |
| Windows x64 | 便携 ZIP | [PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-portable-zh-CN.zip](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-portable-zh-CN.zip) |
| Windows x64 | 离线安装器 | [PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-zh-CN.exe](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-zh-CN.exe) |

按平台选择一种格式，下载同版 [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/SHA256SUMS.txt) 核对所选文件的 SHA-256。GitHub 自动生成的源码压缩包不含子模块。

<details>
<summary>四个原包的文件大小与 SHA-256</summary>

| 文件 | 字节数 | SHA-256 |
| --- | ---: | --- |
| `PlotJuggler-4.2.3-zh.1.rc.1-x86_64-zh-CN.AppImage` | 167,225,848 | `84dc411e6ff3317db3cd96293bae7ac46dc7c1f62e2a8905c7a078b400dc16b0` |
| `plotjuggler4_4.2.3.zh.1.rc.1-1_amd64-zh-CN.deb` | 127,855,488 | `752d915dc427b22e72f93d5d722e08bbefb87431657fd860e25b641ebed8d17a` |
| `PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-portable-zh-CN.zip` | 132,195,177 | `a9e7b29f5c28f513d3bbadf60386c3ea92bec4e0d60862428bc8e3ffe5fd73df` |
| `PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-zh-CN.exe` | 124,260,269 | `409a5beb21fda73bb40f545f09e8c7b3392b0ead083ff267aca8b9a6f3936067` |

</details>

## 安装与使用

升级前请备份布局和配置。新配置默认使用简体中文。可在首选项中切换至繁體中文（台灣）或 English，重启后生效。Windows 离线安装器仅提供简体中文和英语。

- **Ubuntu**　给 AppImage 添加执行权限后运行，或在下载目录执行 `sudo apt install ./plotjuggler4_4.2.3.zh.1.rc.1-1_amd64-zh-CN.deb` 安装 DEB，再运行 `plotjuggler4`。
- **Windows x64**　完整解压便携 ZIP 后运行 `bin\PlotJuggler4.exe`，也可使用离线安装器。安装器未签名，请先核对 SHA-256。
- **导入日志**　打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，展开左侧数据集，将数值字段拖入图表。

## 测试结果

四个原包均通过定向检查。在简体中文、繁體中文（台灣）和 English 三种界面下，应用都能启动、导入 CSV、ArduPilot BIN 和 PX4 ULog 并显示曲线。两端主程序的简繁翻译目录各有 2,403 条活跃词条，编译后的同语言翻译文件逐字节一致，15 条修订译文均已核对。

| 验收环境 | 原包与运行方式 | 每包插件加载 | 定向 CTest（顶层） |
| --- | --- | ---: | ---: |
| Ubuntu 24.04 x86_64，Xvfb、Mesa llvmpipe 软件 OpenGL | AppImage 解包运行（`extract-and-run`），DEB 模拟安装后解包运行 | 28/29 | 83/83 |
| Windows 10 22H2 x64 虚拟机 | 便携 ZIP 完整解压，IFW 离线安装器实际安装、运行并卸载 | 27/27 | 81/81 |

- **日志与曲线**　覆盖中文和 ASCII 路径。四包共核对 60 组绘图结果、84 条曲线的名称、点数、范围和可见性，未逐点比较全部样本。合成 CSV 的两列和合成 ULog 的 `sensor.value` 各显示 3 个点。真实 BIN 读出 1,940 个数值序列，`RCOU/C1` 的 1,318 个点全部可见。另测的公开 ULog 中，`vehicle_local_position.z` 的 636 个点全部可见。
- **Windows 安装与卸载**　ZIP 和安装版各通过 11/11 项检查。实际安装后的 4,403 个应用文件与 ZIP 逐文件校验一致，另有 11 个安装器管理文件。卸载后，测试安装目录、两处快捷方式和本次注册表项均已移除。
- **插件与界面**　两端各重建 6 个插件，离线测试在 Ubuntu 通过 75/75 项，在 Windows 通过 70/70 项。两端均核对三语界面截图和暂停、恢复按钮的提示属性，未做人工鼠标悬停检查。

<details>
<summary>条件跳过与 Windows 首次测试结果</summary>

两端顶层 CTest 均无跳过。内部测试中，两端各有 1 个仅供子进程运行的入口在单独执行时跳过，对应父用例均通过。Windows 另有 7 项因符号链接权限或 Linux／POSIX 平台条件跳过，这 7 项在 Ubuntu 上均通过。

Windows 首次定向 CTest 通过 75/81 项。离屏测试未加载指定字体，6 项截图检查缺字，补设测试字体后同一程序通过 81/81 项。便携 ZIP 首测通过 10/11 项，测试观察器将配置换行写成了字面字符，导致预置繁中未生效。修正观察器后，同一 ZIP 复测通过 11/11 项。两次复测均未修改程序、重打包或降低测试要求。

</details>

## 已知问题与备注

- **Ubuntu 兼容性**　GLIBC 2.35 兼容检查未通过。随包二进制文件引用的最高符号版本为 `GLIBC 2.38` 和 `GLIBCXX 3.4.32`，DEB 要求 `libc6 >= 2.39` 和 `libstdc++6 >= 14`。未在 Ubuntu 22.04 运行，未验证 AppImage 直接挂载、DEB 系统安装或 ROS 2 连接。未加载的 1 个插件为需要外部 ROS 2 环境的订阅插件。
- **Windows 与图形环境**　离线安装器采用无交互方式完成安装，未逐页人工检查向导。未测试 Windows 11 或实体 GPU，图形驱动组合未全面覆盖。
- **BIN 样本提示**　测试日志中有 615 条记录缺少受支持的时间戳，另有 51 字节内容无法识别、损坏或截断。导入器跳过这些数据并保留警告。
- 首选项中的内存上限只约束所有实时流共享的图像、点云等对象。进程总内存还包括其他分配。超过上限时，即使仍在缓冲时长内，也会先丢弃最早的对象。暂停期间，新到数据最多还可额外占用同等大小的内存。
- Windows 离线安装器请选用路径仅含 ASCII 字符的独立空目录。卸载会删除整个安装目录，请将日志和布局保存在其他位置。
- 3.x 的 Qt 5 插件无法直接加载。扩展市场更新可能替换随包插件，部分第三方插件界面仍为英文。
- 本版中文下载包仅面向 Ubuntu 24.04 x86_64 和 Windows x64。上游浏览器版、macOS 和 ARM 发行包不在本版中文包的验证范围内。
