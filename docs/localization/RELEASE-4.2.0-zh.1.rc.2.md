# PlotJuggler 4.2.0-zh.1.rc.2 · 中文 + ArduPilot BIN（预发布）

**历史发布补充说明**　根据 2026-11-29 的中文预发布版发布记录及对应源码整理。本版沿用首个候选的上游基线，补齐 7 个随包插件的名称与说明，改进异常检测和 CSV/Parquet 导出面板的简繁中文。

[本版 README](../../README-4.2.0-zh.1.rc.2.md) · [安装与使用](INSTALL-4.2.0-zh.1.rc.2.md) · [原发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.0-zh.1.rc.2)

## 版本与来源

| 来源 | 标签 | 源码提交 |
| --- | --- | --- |
| 上游正式基线 | [`4.2.0`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.0) | [`bca28a7aadca`](https://github.com/PlotJuggler/PlotJuggler/commit/bca28a7aadca75beed138bb3c2cc27184a65fea4) |
| 中文预发布版 | [`v4.2.0-zh.1.rc.2`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.0-zh.1.rc.2) | [`b357960b3a92`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/b357960b3a92355f3faf720ee23e127351402840) |

本版锁定上游正式标签对应的应用源码，另含本仓汉化和打包改动。预发布版未替换当时的 Latest。

<details>
<summary>源码、插件与包内版本</summary>

- 汉化提交 [`b357960b3a92355f3faf720ee23e127351402840`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/b357960b3a92355f3faf720ee23e127351402840)，文件树 `801082a31968b35f36fcb4738618b4a014f9579c`。
- 实际上游提交 [`bca28a7aadca75beed138bb3c2cc27184a65fea4`](https://github.com/PlotJuggler/PlotJuggler/commit/bca28a7aadca75beed138bb3c2cc27184a65fea4)。[源码基线记录](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/b357960b3a92355f3faf720ee23e127351402840/docs/localization/upstream-baseline.json)
- Qt `6.12.0`，宿主 SDK `1.1.0`。独立 BIN 插件 `1.3.0-pj4.rc.1` 固定在 [`bda1161851395ba3c7499546fdabb4269ffc8ff2`](https://github.com/reliable-ly0411/plotjuggler-apbin-plugins/commit/bda1161851395ba3c7499546fdabb4269ffc8ff2)。
- DEB 包内版本为 `4.2.0~zh.1~rc.2-1`，Windows 离线安装器（IFW）组件版本为 `4.2.0.1.0.2`。DEB 公开文件名将包内版本的 `~` 映射为 `.`。

</details>

以下保留[上游 4.2.0 发布说明](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.0)全文。上游介绍的其他平台和分发渠道不属于本版中文包的交付范围。

<details>
<summary>上游 4.2.0 发布说明（全文）</summary>

>   PlotJuggler 4.2 covers 275 commits since 4.1.0. The main changes:
>
>   - **AI agents over MCP.** Claude, Codex and other MCP clients can drive PlotJuggler, on the desktop or in the browser: open files, read and export series, create derived series and markers, and show results in their own tabs.
>   - **A built-in Log panel**, replacing the Log Widget plugin.
>   - **Text-valued derived series:** a formula can name a state ("walking", "falling"), shown in a State Transitions panel.
>   - **Layouts that fit several datasets:** a layout made for one dataset asks which loaded datasets it shows.
>   - **Robots from your ROS workspace:** robot packages are found in a workspace or in Preferences folders, or from a dropped `.urdf`.
>   - **The browser app** at **[app.plotjuggler.io](https://app.plotjuggler.io)** ships nine official plugins and six samples ([examples](https://plotjuggler.io/examples/)).
>   - **A macOS arm64 disk image**, and a dark-theme readability pass.
>
>   ---
>
>   ## ✨ New features
>
>   ### AI agents (MCP)
>   - **Drive PlotJuggler from an AI agent** over the Model Context Protocol. The tools cover:
>     - listing and describing topics, reading series (statistics, min/max buckets, raw samples) and evaluating Luau over series or objects;
>     - creating derived series, script series, filters, markers and derived objects, which the user keeps in the layout;
>     - opening the agent's own plot tabs and 2D/3D views, moving the playhead and taking screenshots;
>     - `widget_state`, which reads, describes and changes any dock's settings;
>     - `save_layout` and `load_layout`.
>   - **The browser build too**, through a local relay that the agent's session starts.
>   - **Long calls become jobs** that the agent can wait on or cancel.
>   - Tool annotations, redaction of secrets in tool output, a guarded export, and a summary of what is loaded when an agent connects.
>   - Exports are exact: CSV in the C locale, or `.npy`.
>
>   ### Panels and widgets
>   - **Log panel:** log topics merged by time in a filterable list. It replaces the Log Widget plugin.
>   - **Custom Widgets:**
>     - object history, playback and canonical objects;
>     - pick a Custom Widget from a menu;
>     - topics only a Custom Widget can show are badged.
>   - **Plot tabs:** drag a tab to reorder the tab strip; duplicate a tab from its context menu.
>   - **Clock time:** time can show as a clock, with a date-time toggle in the bottom-left corner.
>   - **Tracker value box:** glides to its value at a capped speed and stays inside the canvas.
>   - **The curve list** marks the series the selected widget shows.
>
>   ### Derived data and scripting
>   - **Derived series can output text** (`output = "string"`), and formulas receive text inputs as text.
>   - **Marker rules:** `when(series, condition)` and Qt colour names.
>   - **Custom Topics:**
>     - view another owner's custom topic read-only;
>     - a transform's row is its output.
>     - Deleting a transform, and a plugin's change to a persistent processor, are undo steps.
>   - **`bandPower`** is computed with pocketfft.
>
>   ### Layouts and loading
>   - **A layout made for one dataset asks which loaded datasets it shows**, with one tab copy each.
>   - **Several files ask once, before loading:** configuration dialogs, and which files get the layout's tabs.
>   - **Streaming sources:**
>     - a layout restarts its streaming sources on the desktop;
>     - Start streams the source a loaded layout shows, with its buffer.
>   - **Browser layouts** save and replay plugin side files, such as a DBC.
>   - **Saved state is kept:** curves that bind late keep their saved order and the plot its saved window.
>
>   ### Scene 2D / 3D
>   - **Robot packages:** found in a ROS workspace and in Preferences folders; a `.urdf` can be dropped on the view.
>   - **MeshMap layer** for canonical MeshMap objects.
>   - **Colour:** one exact sRGB decode for every colour source, and sRGB mesh textures decoded in the shader on every backend.
>   - **Robot models from URLs:**
>     - mesh downloads overlap, while imports stay bounded;
>     - model content reaches only hosts the user chose, never a network share.
>   - **Playback:** cloud and marker placement during playback, and interpolated transforms.
>
>   ### Application
>   - **Startup and window:**
>     - the main window reopens where it was closed;
>     - dropped files load as a copy, and the system file dialog is offered.
>   - **Defaults:** "Use time offset" is on, and "Show point in plot" off.
>   - **Theme:** dark-theme readability (contrast, focus rings, icons, tracker text) and a darker data backdrop.
>   - **Plugins:** every Toolbox and DataSource plugin gets its own settings store.
>   - **Telemetry:** an anonymous daily usage report of the features and plugins used, from installed desktop releases only, with an opt-out in Preferences ([details](https://github.com/PlotJuggler/PlotJuggler/blob/4.2.0/docs/TELEMETRY.md)).
>
>   ### PlotJuggler in the browser (WebAssembly)
>   - **Plugins:** nine official plugins are built in, including the log viewer Custom Widget.
>   - **Samples:** six, opened from the welcome dialog or by link:
>     - ANYmal GrandTour;
>     - PandaSet self-driving car (replaces the Boreas drive);
>     - LILocBench office robot;
>     - UZH-FPV racing drone;
>     - Microduck walking biped;
>     - built-in filters.
>   - **Large files:** picked files stream into memory without passing through the wasm heap, up to 2 GiB.
>   - **Lighter startup:** the Python standard library downloads on first Python use, and the splash memes are dropped (−2.7 MB).
>   - **Persistence:** preferences and durable plugin settings survive a reload.
>   - **Releases** attach the browser app as `PlotJuggler4-web-bundle.zip`.
>
>   ### Packaging and distribution
>   - **macOS:** an arm64 app bundle and disk image.
>   - **Linux:** packages bundle native Wayland support.
>   - **Windows:** the executable has an icon and version information, and builds as a GUI-subsystem program.
>   - **Plugins:** desktop packages bundle the browser build's plugins and the newest registry release of each plugin.
>     - The bundled 3D Loader (1.2.0) opens LiDAR `.las` files as point clouds.
>   - **Notices:** desktop packages ship third-party notices and licence texts.
>   - **Conda:** builds against the environment's Qt and Python, uses conda-forge's cloudini, and pins lz4-c 1.10 to install next to RoboStack.
>   - **SDK:** plotjuggler_sdk 1.1.0.
>
>   ---
>
>   - **Looping playback** costs 20 to 50% less CPU.
>   - **Datastore:** series bounds come from chunk statistics, not a full scan.
>   - **Undo** leaves the plots it does not change alone, and a restored plot's max zoom area is computed once.
>   - **MCP:** reads cover only the requested time window.
>   - **Browser:**
>     - no full-window texture uploads during playback at HiDPI;
>     - a shorter ANYmal layout restore.
>
>   ---
>
>   ## 🐛 Bug fixes
>
>   - **Playback and time:**
>     - the playhead stays seeded when a stream is followed, reloaded, or the data it was seeded on is removed;
>     - the speed scrubber, the playback tool and plugins agree on one rate range;
>     - reloading a dataset keeps the playhead and the time origin.
>   - **Datasets:**
>     - same-named datasets each keep one stable label;
>     - "Remove all Datasets" also removes the derived series built on them;
>     - a reload that loses a column no longer leaves an all-null series.
>   - **Plots:**
>     - a duplicated tab keeps its curves;
>     - a new curve never takes a colour its plot already wears;
>     - wheel zoom beyond the data no longer collapses the X axis;
>     - an XY plot keeps its saved range at startup.
>   - **Undo:** renaming a plot area, Lines and Dots styles, and a Custom Widget's own UI changes are undo steps; Ctrl+Y and Ctrl+Shift+Z redo again.
>   - **Datastore:** several writer, resume and replay races fixed.
>   - **Locales and Windows:**
>     - Luau scripts compile under decimal-comma locales;
>     - extension folder names stay intact on Windows.
>   - **Browser:**
>     - right-clicking a plot tab no longer aborts the app;
>     - a stream with a configuration dialog starts.
>   - **3D:**
>     - lines draw correctly under software rasterizers;
>     - opaque and mask materials ignore texture alpha;
>     - `package://` marker meshes resolve.
>   - **4.2.0 QA pass:** dark Log rows, clock-time tracker, duplicate-tab undo and live theme switch.
>
>   ---
>
>   ## 🔧 Internal changes
>
>   - **QA:** an isolated offscreen app drives exploratory QA of the desktop and browser builds through MCP UI tools (`scripts/qa/pjqa.py`), with regression scripts.
>   - **CI:**
>     - every test step gates CI;
>     - a daily workflow proposes the official-plugins pin for the browser build;
>     - TSan reports at Qt hand-offs are fixed or audited.
>   - **Browser hosting:** app.plotjuggler.io reads its sample index from R2.
>
>   ---
>
>   **Contributors:** @facontidavide, @Alvvalencia, @Tobias-Fischer (first contribution 🎉)

</details>

## 本版改动

- 7 个插件分别涉及 BLF、candump、InfluxDB 行协议、MF4/MDF、NavMap、异常检测及 CSV/Parquet 导出。异常检测面板补译了 13 个内置函数的显示名、空状态和规则文件对话框，Lua 代码与用户数据保持原样。
- 对指定版本的 BIN 插件启用已核对的中文说明和错误提示。扩展市场及首选项统一使用“扩展清单”。繁中图表分别标明水平缩放至完整范围与垂直缩放至可见数据范围。
- Windows 简体中文向导明确提示卸载会删除整个安装目录，并说明取消勾选组件的后果。

对照[首个候选的发布说明](RELEASE-4.2.0-zh.1.rc.1.md)时，请分别核对两个版本的校验清单。

按[随包清单生成脚本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/b357960b3a92355f3faf720ee23e127351402840/packaging/localization/prepare_payload.py)统计，Windows 包含 26 个官方插件和独立 BIN 插件。Linux 另含助手和 ROS 2 订阅插件。这是打包清单，实际加载情况取决于运行环境。

## 下载与校验

| 平台 | 格式 | 下载文件 |
| --- | --- | --- |
| Ubuntu x86_64 | AppImage | [PlotJuggler-4.2.0-zh.1.rc.2-x86_64-zh-CN.AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.0-zh.1.rc.2/PlotJuggler-4.2.0-zh.1.rc.2-x86_64-zh-CN.AppImage) |
| Ubuntu amd64 | DEB | [plotjuggler4_4.2.0.zh.1.rc.2-1_amd64-zh-CN.deb](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.0-zh.1.rc.2/plotjuggler4_4.2.0.zh.1.rc.2-1_amd64-zh-CN.deb) |
| Windows x64 | 便携 ZIP | [PlotJuggler-4.2.0-zh.1.rc.2-Windows-x64-portable-zh-CN.zip](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.0-zh.1.rc.2/PlotJuggler-4.2.0-zh.1.rc.2-Windows-x64-portable-zh-CN.zip) |
| Windows x64 | 离线安装器 | [PlotJuggler-4.2.0-zh.1.rc.2-Windows-x64-zh-CN.exe](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.0-zh.1.rc.2/PlotJuggler-4.2.0-zh.1.rc.2-Windows-x64-zh-CN.exe) |

校验清单为 [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.0-zh.1.rc.2/SHA256SUMS.txt)。下列大小和 SHA-256 来自当时的发布记录，整理时未重新下载或计算原包哈希。

<details>
<summary>四个原包的历史校验值</summary>

| 文件 | 字节数 | SHA-256 |
| --- | ---: | --- |
| `PlotJuggler-4.2.0-zh.1.rc.2-x86_64-zh-CN.AppImage` | 180,001,272 | `e930f42aae9c3a1a87219856bc617d81d2d85cb6477ebf3cbe3586cf11ea0202` |
| `plotjuggler4_4.2.0.zh.1.rc.2-1_amd64-zh-CN.deb` | 137,933,816 | `52d4faf9857ac7c8e5d97245208c14aedefbb278cf618fc37b471de7c6da765e` |
| `PlotJuggler-4.2.0-zh.1.rc.2-Windows-x64-portable-zh-CN.zip` | 162,552,235 | `280f03c77edfd56e8689af121cb2f7763af988f19a32d6a9e06a7ba4ddade5c0` |
| `PlotJuggler-4.2.0-zh.1.rc.2-Windows-x64-zh-CN.exe` | 147,767,829 | `bebd76d8a87c2dd1d06f55a7480dea34b1202a84f2b20f09cfd779c428b5434c` |

</details>

## 安装与使用

请核对文件名中的 `rc.2`。Windows 简中向导会提示卸载时删除整个安装目录，选组件时也请留意取消勾选的后果。

校验后运行 AppImage、安装 DEB、完整解压便携 ZIP 或运行离线安装器。新配置默认使用简体中文。在首选项中可切换至繁體中文（台灣）或 English，重启应用后生效。打开 CSV 或 ArduPilot DataFlash（`.BIN`）后，将数值字段拖入图表。

[查看安装命令与校验步骤](INSTALL-4.2.0-zh.1.rc.2.md)。

## 测试结果

[GitHub Actions 运行 46247938814](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/actions/runs/46247938814) 的提交与汉化标签一致。第 1 次运行的 7 个任务全部成功，4 个干净环境验收任务覆盖 6 种系统与格式组合。

| 自动验收环境 | AppImage | DEB | 离线安装器 | 便携 ZIP |
| --- | --- | --- | --- | --- |
| Ubuntu 22.04 容器 | 通过 | 通过 | — | — |
| Ubuntu 24.04 容器 | 通过 | 通过 | — | — |
| Windows Server 2022 x64 | — | — | 通过 | 通过 |

[构建与验收流程](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/b357960b3a92355f3faf720ee23e127351402840/.github/workflows/zh-4x-packages.yml)在两个打包任务中通过实际 FileLoader 验证了重建的 CSV 插件。最后的 `release-manifest` 任务成功将四个原包与对应的干净环境验收报告关联。

[Ubuntu 验收脚本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/b357960b3a92355f3faf720ee23e127351402840/packaging/localization/verify_linux.sh)在两个版本的容器内分别运行 AppImage 并安装 DEB。[Windows 验收脚本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/b357960b3a92355f3faf720ee23e127351402840/packaging/localization/verify_windows.ps1)在独立任务中安装、验证并卸载 IFW 包，另行解压和验证原始便携 ZIP。

这次验收使用第二个候选的原包。自动化结果不能确认异常检测和 CSV/Parquet 导出面板的每条译文均已由人工审阅。

[发布流程](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/b357960b3a92355f3faf720ee23e127351402840/.github/workflows/zh-4x-publish.yml)和[原包检查脚本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/b357960b3a92355f3faf720ee23e127351402840/packaging/localization/verify_package.py)要求三种语言的截图，并检查 CSV 路径、公开 BIN 样例的 1,940 条数值序列和曲线显示。任务状态未列出逐用例通过数、跳过数或各张截图的审阅结论。这份记录不能确认人工目视结果、ULog 导入或 Windows 11 兼容性。

汉化提交中的[简体中文](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/b357960b3a92355f3faf720ee23e127351402840/pj_app/translations/plotjuggler4_zh_CN.ts)和[繁體中文（台灣）](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/b357960b3a92355f3faf720ee23e127351402840/pj_app/translations/plotjuggler4_zh_TW.ts)主程序翻译目录各有 2,351 条活跃消息，未完成条目为 0。此统计不涵盖所有第三方插件界面。

## 已知问题与备注

- 插件提示按已核对的版本匹配。自行更新插件后，名称、说明或报错可能恢复为英文。
- Windows 离线安装器未签名。ROS 2 订阅需要另行配置 ROS 2。实体 GPU 和特殊缩放组合不在常规安装验收范围内。
- 3.x 的 Qt 5 插件无法直接加载。旧布局迁移前请保留备份。此版仅提供上述 Windows 与 Ubuntu 桌面包。
