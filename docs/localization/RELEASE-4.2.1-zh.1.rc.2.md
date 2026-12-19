# PlotJuggler 4.2.1-zh.1.rc.2 · 中文预发布

## 版本与来源

上游标签 [`4.2.1`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) 对应提交 [`a6889a2ff5c0`](https://github.com/PlotJuggler/PlotJuggler/commit/a6889a2ff5c0c56b3cccb286cb1218a66829496d)。汉化候选标签 `v4.2.1-zh.1.rc.2`，应用版本 `4.2.1-zh.1.rc.2`。这是非官方中文预发布候选，保留 [正式版 4.1.0+zh.1](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/latest) 的 Latest 状态。

汉化源码提交 `@SOURCE_SHA@`，文件树 `@SOURCE_TREE@`。BIN 插件 `@BIN_VERSION@` 的固定提交为 `@BIN_SHA@`。

<details>
<summary>上游 4.2.1 发布说明（全文）</summary>

> ## What's Changed
> * perf: loading a bag with ~100k series no longer stalls on the catalog sort and column copies by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1741
> * feat(mcp): serve the agent guide as an MCP skill by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1746
> * perf: ingest of a wide catalog: lazy nulls, deferred catalog rebuilds, a 250 ms file-load flush by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1743
> * perf(datastore): a topic's chunks are cut by its rows, not by how often its writer commits by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1744
> * perf: the GUI thread no longer stalls on the catalog and the curve tree during a large load by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1745
> * fix(dialog_host): a tooltip over the empty area of a plugin list or table no longer crashes by @Alvvalencia in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1752
> * perf(log): store kLog topics as compressed columns; the Log panel keeps no copy by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1754
> * fix(log): Log panel QA fixes: merge, reload, seek back, same-name topics by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1756
> * build(wasm): official plugins at 08851777d2 by @github-actions[bot] in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1755
> * feat(mcp): get_status says whether the window draws; undeclared arguments refused; pjqa --display; -geometry off X11 by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1757
> * feat(datastore): show a plugin-supplied description as a tooltip on fields and topics by @RickyWu18 in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1750
> * fix(log): the Time column fits every time; the future-rows tooltip names the click by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1758
> * feat(mcp): describe_topic returns the metadata a plugin gave a topic and its fields by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1759
> * fix(plotting): the clock-time toggle redraws the tracker's time at once by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1761
> * GrandTour batch: scene restore skips bad layers, follow after reload, -d with -l skips the dialog, left panel in layout, pjqa offscreen/xvfb, MCP reply latency by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1760
> * fix(app): -d files opened with -l take the layout's loader configuration, without the dialog by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1762
> * chore(release): PlotJuggler 4.2.1; browser plugins at 9361d663, ulog_cpp 1.1.0 by @facontidavide in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1763
>
> ## New Contributors
> * @github-actions[bot] made their first contribution in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1755
> * @RickyWu18 made their first contribution in https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1750
>
> **Full Changelog**: https://github.com/PlotJuggler/PlotJuggler/compare/4.2.0...4.2.1

</details>

## 本版改动

- 上游改进了大日志的载入和索引，修复了日志面板合并、重载、回退定位以及同名话题显示问题。
- 曲线列表可显示插件提供的字段说明与单位。同时指定数据文件与布局时，应用会复用布局中的加载器配置。
- 简体和繁体中文统一了日志面板中“播放位置之后的记录”的提示。保留 CSV 中文路径修复与独立 BIN 加载器。
- Windows 的 ULog Loader 1.1.2 现在能预览和导入中文目录、中文文件名下的日志。修复沿用原始数据格式和插件标识。Ubuntu 继续使用上游 ULog 插件。

本版使用 Qt `6.12.0` 和宿主 SDK `1.2.0`。打包清单列出 Ubuntu 版的 29 个插件和 Windows 版的 27 个插件，包括 BIN `1.3.0-pj4.rc.1`、CSV `1.0.7` 和 ULog `1.1.2`。

## 下载与校验

在[本仓库发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases)按完整汉化标签查找附件。下表列出候选包名，实际可下载的文件以发布页附件为准。

| 平台 | 格式 | 文件名 |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | AppImage | `PlotJuggler-4.2.1-zh.1.rc.2-x86_64-zh-CN.AppImage` |
| Ubuntu 24.04 amd64 | DEB | `plotjuggler4_4.2.1.zh.1.rc.2-1_amd64-zh-CN.deb` |
| Windows x64 | 便携 ZIP | `PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-portable-zh-CN.zip` |
| Windows x64 | 离线安装器 | `PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-zh-CN.exe` |

下载后将文件的 SHA-256 与同一发布页的 `SHA256SUMS.txt` 逐项核对。GitHub 自动生成的源码压缩包不含子模块。

@ASSET_TABLE@

## 安装与使用

先备份布局和配置。首次启动默认使用简体中文，可在首选项中切换至繁體中文（台灣）或 English，重启后生效。

- **Ubuntu** 任选一种格式。给 AppImage 添加执行权限后直接打开，或在下载目录执行 `sudo apt install ./plotjuggler4_4.2.1.zh.1.rc.2-1_amd64-zh-CN.deb`，安装后运行 `plotjuggler4`。
- **Windows** 将便携 ZIP 完整解压后运行 `bin\PlotJuggler4.exe`，或用未签名的离线安装器安装到独立空目录。卸载会删除整个安装目录。
- **导入日志** 打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，在左侧展开数据集，拖动数值字段到图表中。

## 测试结果

Qt 6.12.0 源码提取覆盖简体和繁体中文各 2,358 条消息。28 项独立 Qt 测试通过。BIN 解析器在公开样例中读出 1,940 条数值序列、444,443 个样本。

Ubuntu 24.04 和 Windows 10 x64 的启动、日志导入及各格式验收结果以本版发布记录为准。未列出实测结果的平台不在验证范围内。

## 已知问题与备注

- 曲线列表中的说明与单位取决于插件提供的元数据。旧插件可能不显示这些字段。 早期候选 `4.2.1-zh.1.rc.1` 在 Windows 打不开中文路径的 ULog，未打标签或发布。
- Ubuntu 本地构建仅面向 24.04。ROS 2 订阅插件需要另行安装并配置 ROS 2。Windows 安装器未签名。
- 3.x 的 Qt 5 插件不能直接加载。扩展市场更新可能替换随包插件，第三方插件的部分界面可能保留英文。
- 本版不提供 macOS、ARM 或 WebAssembly 中文包。
