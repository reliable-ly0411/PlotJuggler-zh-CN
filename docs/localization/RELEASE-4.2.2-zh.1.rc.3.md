# PlotJuggler 4.2.2-zh.1.rc.3 · 中文 + ArduPilot BIN（预发布）

**图表支持查看统计信息和固定 Y 轴范围。批量导入时可以选择加载器，本版还修复了导入结束时的重复刷新。**

[本版 README](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/zh-CN-4.x-dev/README-4.2.2-zh.1.rc.3.md) · [安装与使用](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/zh-CN-4.x-dev/docs/localization/INSTALL-4.2.2-zh.1.rc.3.md#安装与使用) · [源码](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.2-zh.1.rc.3)

## 版本与来源

| 来源 | Git 标签 | 源码提交 |
| --- | --- | --- |
| 上游正式版 | [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) | [`96b58eb16173`](https://github.com/PlotJuggler/PlotJuggler/commit/96b58eb16173d92b4a959553870b2a9cfc40b506) |
| 中文预发布 | [`v4.2.2-zh.1.rc.3`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.2-zh.1.rc.3) | [`c99ef9afdaac`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/c99ef9afdaac698666eaba1892ad09a4d548ffc8) |

应用版本为 `4.2.2-zh.1.rc.3`，于 2026-12-19 发布，属于非官方中文预发布版。发布时的正式版为 [4.1.0+zh.1](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.0%2Bzh.1)（Latest）。

<details>
<summary>源码、插件与包内版本</summary>

- 汉化源码提交 `c99ef9afdaac698666eaba1892ad09a4d548ffc8`，文件树 `abcb91667947720647e1924dfcd6b7fda530bcc6`。
- 上游源码提交 `96b58eb16173d92b4a959553870b2a9cfc40b506`。
- 独立 BIN 插件 `1.3.0-pj4.rc.1` 随宿主编译，固定提交为 [`bda1161851395ba3c7499546fdabb4269ffc8ff2`](https://github.com/reliable-ly0411/plotjuggler-apbin-plugins/commit/bda1161851395ba3c7499546fdabb4269ffc8ff2)。
- DEB 包内版本为 `4.2.2~zh.1~rc.3-1`，Windows 离线安装器组件版本为 `4.2.2.1.0.3`。

</details>

<details>
<summary>上游 4.2.2 发布说明（全文）</summary>

> ## What's Changed
> * fix(installer): refuse a directory that already holds an installation by @Alvvalencia in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1778
> * build(deps): mcap 2.1.3 with zstd 1.5.7 and lz4 1.10.0, libpng 1.6.59, openssl 3.6.5; browser pins match the desktop by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1764
> * build(wasm): official plugins at 11ff266e43 by @github-actions[bot] in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1777
> * fix(runtime): TF a toolbox writes through the write API reaches the 3D view by @RickyWu18 in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1775
> * fix(marketplace): latest diagnostic read from a destroyed list on window open ([1782](https://redirect.github.com/PlotJuggler/PlotJuggler/issues/1782)) by @Alvvalencia in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1784
> * Fixed the plot canvas jumping when X tick labels scroll past its right end by @MatinF in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1780
> * fix(layout): a derived series the layout skipped is restored when its input arrives by @lamchakchan in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1766
> * feat(scripting): a multi-input transform can join inputs sampled at different times by @lamchakchan in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1770
> * fix(runtime): parser bindings no longer race the GUI thread's walks by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1785
> * fix(app): a stream that ends while paused is caught up at the resume by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1786
> * fix(runtime): the binding flushes walk the parser bindings under their lock by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1789
> * fix(app): a resume skips paused rows of a dataset the main store no longer lists by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1790
> * fix(app): "Remove all Datasets" asks first, then leaves the app as a restart would by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1787
> * Fixed the file picker of stream dialogs in the browser build by @MatinF in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1781
> * test(app): a seeded operation driver and runtime audits by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1791
> * fix(wasm): a dialog pick nobody records skips the full-file hash by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1792
> * feat(scripting): filter scripts read their time origin as pj.time_origin by @Alvvalencia in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1771
> * fix(plotting): grid and marker lines snap with their own axis's device scale by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1793
> * test(wasm): the streaming spec answers the "Remove all Datasets" question by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1794
> * fix: the four defects the operation driver avoided by tag by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1795
> * ci: a fix PR's new tests must fail on its base by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1796
> * test(runtime): the playhead policy as a table the maintainer owns by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1797
> * fix(ci): the sanitizer nightly builds msan and passes asan again by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1798
> * fix(runtime): the playhead policy table's decisions, owned by AppSession by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1799
> * fix(widgets): a timeline's saved left edge loads back exactly after its origin moved by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1800
> * fix: QA findings from the playhead pass (timeline name column undo, two tooltips) by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1801
> * fix(ci): fail_on_base.sh refuses to swap out uncommitted product edits by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1805
> * fix(plotting): a single-sample curve zooms out to a window around its instant by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1807
> * fix(runtime): rows a load publishes reach the eager filters and marker rules by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1804
> * fix(app): a stream's final rows are announced when it ends by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1803
> * fix(runtime): an ingest's end publishes the rows of the producer's final flush by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1808
> * ci: fail-on-base credits only a behavioural failure; lifecycle PRs run the full browser suite by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1809
> * fix(runtime): every producer publishes its rows by one contract, checked by a conformance suite by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1811
> * test(app): the operation driver reloads, merges, grows loads and checks values; three fixes it found by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1813
> * fix(runtime): save, load, save keeps the layout; a merge moves its sources' filters and transforms by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1814
> * fix: a reload's rules see the topics it dropped; removing a dataset cancels the load writing into it by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1815
> * ci(pre-commit): refuse a raw string holding \" inside a macro argument (MSVC C2017) by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1817
> * fix: pause and removal keep their owners' invariants: paused TF freezes, a stop drops paused rows, ids are never reused, robot layers prune by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1819
> * test(app): the operation driver releases stream rows and checks pause equivalence by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1820
> * fix(app): Remove all drops each dataset from the catalog before erasing it by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1821
> * test(app): every widget family's saved state survives a restart, and docks never shown save what they save once shown by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1822
> * test(app): FileLoader's worker posts show their hand-off to ThreadSanitizer by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1823
> * fix(plotting): plot trackers reconcile against their inputs at every replot by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1824
> * build(wasm): official plugins at 4174eb8c0f by @github-actions[bot] in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1816
> * perf(filters): windowed builtin filters cost O(1) per sample; the tracker's value precision is cached by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1827
> * perf(runtime): a load's flush advances the derived series in time slices; a derived-settled state by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1829
> * perf(runtime): a marker rule stages its inputs by chunk runs, decoded in bulk by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1830
> * perf(plotting): a plot's window rebuild copies its samples by chunk runs by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1831
> * refactor(runtime): AppSession owns the TransformService and rebuilds TF after a merge by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1832
> * refactor(runtime): the row publication publishes the dataset's TF; fixes lost and leftover reload TF by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1833
> * refactor(runtime): a PauseBuffer owns the paused stores and reconciles against the main store; fixes a trash that broke every resume by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1834
> * fix(datastore): a source's object topics keep their entries across a pause by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1835
> * refactor(runtime): one storage erase for a single dataset; fixes a cancelled stream start keeping its TF by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1837
> * refactor(runtime): QtDiagnosticBridge moves to pj_runtime and posts through tsan::invokeQueued by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1838
> * refactor(marketplace): the install queue moves into ExtensionManager; an install during the replace question no longer loses its folder by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1839
> * fix: Remove all stops loads in flight; a toolbox's TF-only writes are published; a tap lease waits for its calls by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1840
> * refactor(app): one LayoutRestoreSession per layout load, settled through one exit by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1841
> * fix(plotting): the zoom-out extent reconciles against its inputs at every replot by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1844
> * fix(app): side-panel pages reconcile against the dock and the catalog by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1843
> * fix(datastore): appendScalar stores a value as the series' declared type by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1845
> * fix(plotting): a series several loaded files share shows its file in its name by @Alvvalencia in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1825
> * feat(plotting): a statistics window for a plot by @RickyWu18 in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1818
> * fix(datastore): a chunk write of another type converts or is refused in Release builds by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1846
> * Added a choice of loader when several plugins open the same file type by @MatinF in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1828
> * build(sanitizers): local ASan/TSan lanes fall back to GCC 15; TSan suite runs at -j4 by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1847
> * Feat/pj4 snap by @Guillaumebeuzeboc in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1739
> * Clear data points for active streaming datasets by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1848
> * build(wasm): official plugins at 62a67ebba8 by @github-actions[bot] in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1849
> * chore(release): PlotJuggler 4.2.2 by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1853
> * feat(plotting): fixed Y min/max per plot (Y Range in the side panel) by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1854
> * Fix/pj4 snap by @Guillaumebeuzeboc in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1852
> * feat(tf): scripted TF creation via on-demand kFrameTransforms (Luau & Python) by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1855
> * fix: nightly sanitizer failures (TSan queued posts, Qwt int rounding past the view) by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1856
> * feat(snap): adapt UpdateChecker to snap refresh and add --app to pjqa.py by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1857
>
> ## Known limits
>
> - **Scripted TF ([1855](https://redirect.github.com/PlotJuggler/PlotJuggler/issues/1855)):** an error in a TF script is not shown in the UI yet; the script's frames simply stay missing.
> - **Scripted TF:** a script that reads another scripted frame through `pj.tf.lookup` is not recomputed when that frame changes.
> - **macOS:** no disk image for this release; notarization is blocked on an expired Apple developer agreement.
> - **Snap:** not published yet; the arm64 build stops on a compiler error in the Log panel filter, and the Store upload takes both architectures together.
>
> ## New Contributors
> * @MatinF made their first contribution in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1780
> * @lamchakchan made their first contribution in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1766
>
> **Full Changelog**: https://github.com/PlotJuggler/PlotJuggler/compare/4.2.1...4.2.2

</details>

## 本版改动

- 图表可显示当前可见范围或整个序列的统计信息。右侧面板支持分别固定 Y 轴上下限、调整线宽和曲线样式。
- 多个加载器支持同一种格式时，可在批量导入前选择加载器。清空流式数据点与移除所有数据集是两个独立操作。
- 简体中文与繁體中文（台灣）覆盖统计面板、图例、批量导入、数据集操作和扩展市场队列。保留 CSV 和 Windows ULog 中文路径修复及独立的 BIN 加载器。
- 修复导入结束时的重复刷新。单文件和多条目导入均在通知图表后报告完成。已适配的加载器显示中文名称，保存的插件标识保持不变。
- 更新 MCAP、zstd、LZ4、libpng 和 OpenSSL 的依赖锁，浏览器插件源码与上游对齐。本版只提供桌面包。
- Windows 离线安装器发现目录内已有安装时会禁用“下一步”。请先卸载旧版或选择其他空目录。
- 修正 CSV 加载器测试引用的诊断接口路径和 BIN 导入测试查找公共头文件的路径。

本版使用 Qt `6.12.0` 和宿主 SDK `1.2.0`。Ubuntu 版随包提供 29 个插件，Windows 版提供 27 个。两端均包含 BIN `1.3.0-pj4.rc.1`、CSV `1.0.7` 和 ULog `1.1.2`。

## 下载与校验

| 平台 | 格式 | 下载文件 |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | AppImage | [PlotJuggler-4.2.2-zh.1.rc.3-x86_64-zh-CN.AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2-zh.1.rc.3/PlotJuggler-4.2.2-zh.1.rc.3-x86_64-zh-CN.AppImage) |
| Ubuntu 24.04 amd64 | DEB | [plotjuggler4_4.2.2.zh.1.rc.3-1_amd64-zh-CN.deb](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2-zh.1.rc.3/plotjuggler4_4.2.2.zh.1.rc.3-1_amd64-zh-CN.deb) |
| Windows x64 | 便携 ZIP | [PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-portable-zh-CN.zip](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2-zh.1.rc.3/PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-portable-zh-CN.zip) |
| Windows x64 | 离线安装器 | [PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-zh-CN.exe](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2-zh.1.rc.3/PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-zh-CN.exe) |

按平台选择一种格式，下载 [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2-zh.1.rc.3/SHA256SUMS.txt) 核对所选文件的 SHA-256。GitHub 自动生成的源码压缩包不含子模块。

<details>
<summary>查看四个安装包的字节数与 SHA-256</summary>

| 格式 | 字节数 | SHA-256 |
| --- | --- | --- |
| AppImage | 167,131,640 | `1f75b259934e85128a78c9d608f440f9ccbc3b363bc326445cc5bc198d413011` |
| DEB | 127,780,464 | `077fcafa91e80741a3a4752f06b32ffb044cbb11dd62f8386226acda02179736` |
| 便携 ZIP | 137,882,816 | `4815c07f21f0087c56dd12015c94c45a24f61325bee86dc171721e34e8627dcf` |
| 离线安装器 | 123,899,816 | `884aebfd02288cf8540dd1ec7c84a7070ecfbdfff23c71962c0b8f6a3c2db399` |

</details>

## 安装与使用

升级前请备份布局和配置。首次启动默认使用简体中文。可在首选项中切换至繁體中文（台灣）或 English，重启后生效。

- **Ubuntu 24.04**　为 AppImage 添加执行权限后直接运行，或执行 `sudo apt install ./plotjuggler4_4.2.2.zh.1.rc.3-1_amd64-zh-CN.deb` 安装 DEB，再运行 `plotjuggler4`。
- **Windows x64**　完整解压便携 ZIP，运行 `bin\PlotJuggler4.exe`。也可使用未签名的离线安装器，安装到独立的空目录。若“下一步”不可用，请先卸载旧版或选择其他空目录。卸载会删除整个安装目录。
- **导入日志**　打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，展开左侧数据集，拖动数值字段到图表中。

## 测试结果

简体中文与繁體中文（台灣）各覆盖 2,401 条 Qt 可提取消息。28 项独立 Qt 测试通过。

本版分别在 Ubuntu 24.04 宿主机和 Windows 10 x64 虚拟机上本地构建。四种包均以简体中文、繁體中文（台灣）和 English 启动，检查内嵌版本、Python 后端、插件加载和日志曲线。

| 实测平台 | 格式 | 运行方式 | 启动与 CSV、BIN、ULog 导入 | 已加载插件 |
| --- | --- | --- | --- | --- |
| Ubuntu 24.04 | AppImage | 解压原包后运行 | 通过 | 28/29 |
| Ubuntu 24.04 | DEB | 检查依赖、模拟安装并解包运行 | 通过 | 28/29 |
| Windows 10 x64 | 便携 ZIP | 完整解压后运行 | 通过 | 27/27 |
| Windows 10 x64 | 离线安装器 | 提取原包中的程序后运行 | 通过 | 27/27 |

- 四种包均从公开 BIN 样例导入 1,940 条数值序列。中文文件名的公开 ULog 样例中，`vehicle_local_position.z` 曲线可见 636 个样本，跨度 6.496152 秒。合成 CSV 和 ULog 还覆盖了中英文目录与文件名。
- Ubuntu 上的 FileLoader 回归测试通过 137 项。另跳过 1 个仅供子进程调用的用例，对应的父进程测试通过。导入通知次数、混合条目和关闭回调相关的 6 项用例连续运行 10 轮，60 次均通过。
- 原生 CMake 测试中，CSV 插件在三种语言下各通过 7 项，BIN 导入通过 3 项，扩展管理器通过 150 项。
- AppImage 首轮验收在截图阶段中断，使用同一文件完整复测通过。Windows 安装向导提供简体中文和英语，应用界面支持三种语言。
- 已检查 Ubuntu 两种包的三种语言界面。Ubuntu 测试环境缺少 ROS 2，未验证订阅功能。未在系统中实际安装 DEB，未验证 Windows 安装向导和卸载流程。

## 已知问题与备注

- 移除所有数据集会停止运行中的数据流和加载任务，只保留空图表和面板。此操作无法撤销，重新加载相同数据也不会自动恢复原图表。
- Ubuntu 包面向 24.04，所需最高符号版本为 GLIBC 2.38 和 GLIBCXX 3.4.32，不支持 Ubuntu 22.04。使用订阅插件须另行安装并配置 ROS 2。
- Windows 离线安装器未签名。本版不提供 macOS、ARM 或 WebAssembly 中文包。
- 3.x 的 Qt 5 插件无法直接加载。扩展市场更新可能替换随包插件，部分第三方插件界面仍为英文。
- 内部候选 `4.2.2-zh.1.rc.1` 在导入完成时重复通知，关闭加载器的回归测试发生崩溃。`4.2.2-zh.1.rc.2` 修复了此问题，但两个独立导入测试目标无法直接编译。两版均未打标签或发布。
