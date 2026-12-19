# PlotJuggler 4.2.2-zh.1.rc.3 · 中文预发布

## 版本与来源

上游标签 [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) 对应提交 [`96b58eb16173`](https://github.com/PlotJuggler/PlotJuggler/commit/96b58eb16173d92b4a959553870b2a9cfc40b506)。汉化候选标签 `v4.2.2-zh.1.rc.3`，应用版本 `4.2.2-zh.1.rc.3`。这是非官方中文预发布候选，保留 [正式版 4.1.0+zh.1](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/latest) 的 Latest 状态。

汉化源码提交 `@SOURCE_SHA@`，文件树 `@SOURCE_TREE@`。BIN 插件 `@BIN_VERSION@` 的固定提交为 `@BIN_SHA@`。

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

- 图表可显示可见范围或整个序列的统计信息。右侧面板可单独固定 Y 轴上下限，并调整曲线宽度和样式。
- 多个插件都能打开同一格式时，可在批量导入前选择加载器。清空流式数据点与移除所有数据集是两个独立操作。
- 简体和繁体中文同步覆盖统计面板、图例、批量导入、数据集操作与扩展市场队列。保留 CSV 和 Windows ULog 中文路径修复，以及独立 BIN 加载器。
- 修复日志导入结束时的重复刷新。单文件和多条目加载都在通知图表后报告完成。选择加载器时，已适配插件显示中文名称，保存的插件标识保持不变。
- 更新 MCAP、zstd、LZ4、libpng 和 OpenSSL 依赖锁。浏览器插件另行对齐上游源码，本版分发桌面包。
- Windows 图形安装器检测到目录中已有安装时会禁用“下一步”。请先卸载旧版或选择其他空目录。
- 修正 CSV 加载器测试引用的诊断接口路径，以及 BIN 导入测试查找公共测试头文件的路径。

本版使用 Qt `6.12.0` 和宿主 SDK `1.2.0`。打包清单列出 Ubuntu 版的 29 个插件和 Windows 版的 27 个插件，包括 BIN `1.3.0-pj4.rc.1`、CSV `1.0.7` 和 ULog `1.1.2`。

## 下载与校验

在[本仓库发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases)按完整汉化标签查找附件。下表列出候选包名，实际可下载的文件以发布页附件为准。

| 平台 | 格式 | 文件名 |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | AppImage | `PlotJuggler-4.2.2-zh.1.rc.3-x86_64-zh-CN.AppImage` |
| Ubuntu 24.04 amd64 | DEB | `plotjuggler4_4.2.2.zh.1.rc.3-1_amd64-zh-CN.deb` |
| Windows x64 | 便携 ZIP | `PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-portable-zh-CN.zip` |
| Windows x64 | 离线安装器 | `PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-zh-CN.exe` |

下载后将文件的 SHA-256 与同一发布页的 `SHA256SUMS.txt` 逐项核对。GitHub 自动生成的源码压缩包不含子模块。

@ASSET_TABLE@

## 安装与使用

先备份布局和配置。首次启动默认使用简体中文，可在首选项中切换至繁體中文（台灣）或 English，重启后生效。

- **Ubuntu** 任选一种格式。给 AppImage 添加执行权限后直接打开，或在下载目录执行 `sudo apt install ./plotjuggler4_4.2.2.zh.1.rc.3-1_amd64-zh-CN.deb`，安装后运行 `plotjuggler4`。
- **Windows** 将便携 ZIP 完整解压后运行 `bin\PlotJuggler4.exe`，或用未签名的离线安装器安装到独立空目录。若安装向导提示目录中已有安装，请先卸载旧版或选择其他空目录。卸载会删除整个安装目录。
- **导入日志** 打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，在左侧展开数据集，拖动数值字段到图表中。

## 测试结果

Qt 6.12.0 源码提取覆盖简体和繁体中文各 2,401 条消息。28 项独立 Qt 测试通过。

Ubuntu 24.04 和 Windows 10 x64 的启动、日志导入及各格式验收结果以本版发布记录为准。未列出实测结果的平台不在验证范围内。

## 已知问题与备注

- 移除所有数据集会停止正在运行的数据流和加载任务，保留空图表和面板。此操作无法撤销，即使重新加载相同数据，原图表也不会自动恢复。
- 内部候选 `4.2.2-zh.1.rc.1` 在导入完成时重复通知，关闭加载器的回归测试发生崩溃。`4.2.2-zh.1.rc.2` 已修复此问题，但两个独立导入测试目标无法直接编译。两版均未打标签或发布。
- Ubuntu 本地构建仅面向 24.04。ROS 2 订阅插件需要另行安装并配置 ROS 2。Windows 安装器未签名。
- 3.x 的 Qt 5 插件不能直接加载。扩展市场更新可能替换随包插件，第三方插件的部分界面可能保留英文。
- 本版不提供 macOS、ARM 或 WebAssembly 中文包。
