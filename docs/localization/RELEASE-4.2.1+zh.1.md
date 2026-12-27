# PlotJuggler 4.2.1+zh.1 · 中文 + ArduPilot BIN（正式版）

**Windows 版现在可以预览和导入中文路径下的 ULog 日志。大日志加载、曲线字段说明和布局复用也有改进。**

[本版 README](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/v4.2.1%2Bzh.1/README-4.2.1%2Bzh.1.md) · [安装与使用](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/v4.2.1%2Bzh.1/docs/localization/INSTALL-4.2.1%2Bzh.1.md#安装与使用) · [源码](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.1%2Bzh.1)

## 版本与来源

| 来源 | Git 标签 | 源码提交 |
| --- | --- | --- |
| 上游正式版 | [`4.2.1`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) | [`a6889a2ff5c0`](https://github.com/PlotJuggler/PlotJuggler/commit/a6889a2ff5c0c56b3cccb286cb1218a66829496d) |
| 中文正式版 | [`v4.2.1+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.1%2Bzh.1) | [标签对应的提交](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commits/v4.2.1%2Bzh.1) |

本仓库的非官方中文正式版 `4.2.1+zh.1` 沿用上游 4.2.1 的版本号。`+zh.1` 为汉化构建标识。

<details>
<summary>源码、插件与包内版本</summary>

- 汉化基线为候选版 [`v4.2.1-zh.1.rc.2`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1-zh.1.rc.2)，对应提交 [`4654508c1934`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/4654508c1934dd3d56f8345926f736613b6d6e54)。正式版源码以正式标签为准。
- 上游源码提交 `a6889a2ff5c0c56b3cccb286cb1218a66829496d`。
- 独立 BIN 插件 `1.3.0-pj4.rc.1` 随宿主编译，固定提交为 [`bda1161851395ba3c7499546fdabb4269ffc8ff2`](https://github.com/reliable-ly0411/plotjuggler-apbin-plugins/commit/bda1161851395ba3c7499546fdabb4269ffc8ff2)。
- DEB 包内版本为 `4.2.1+zh.1-1`，Windows 离线安装器组件版本为 `4.2.1.1.1.0`。

</details>

[上游发布页](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) 连续列出两份相同的变更记录。下方保留原有顺序和重复内容，PR 链接使用单向跳转。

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
>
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

- 改进大日志的加载和索引，修复日志面板的合并、重新加载、回退定位和同名话题显示问题。
- 曲线列表可显示插件提供的字段说明和单位。同时打开布局和数据文件时，应用会复用布局中保存的加载器配置。
- 统一简体中文与繁體中文（台灣）界面中日志面板对“播放位置之后的记录”的提示。继续支持 CSV 中文路径，并保留独立的 BIN 加载器。
- Windows 版的 ULog 加载器 `1.1.2` 支持预览和导入中文目录或中文文件名下的日志，数据格式和插件标识保持不变。Ubuntu 版沿用上游 ULog 插件。
- 修复首选项中匿名统计说明链接换行后显示不全的问题。统计开关的默认值和数据发送规则保持不变。
- 更新 Linux 打包工具的下载项和校验值，并在原生测试恢复配置前检查目录所有者。

本版使用 Qt `6.12.0` 和宿主 SDK `1.2.0`。两端的插件清单均包含 BIN `1.3.0-pj4.rc.1`、CSV `1.0.7` 和 ULog `1.1.2`。

## 下载与校验

| 平台 | 格式 | 下载文件 |
| --- | --- | --- |
| Ubuntu 22.04 / 24.04 x86_64 | AppImage | [PlotJuggler-4.2.1+zh.1-x86_64-zh-CN.AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1%2Bzh.1/PlotJuggler-4.2.1%2Bzh.1-x86_64-zh-CN.AppImage) |
| Ubuntu 22.04 / 24.04 amd64 | DEB | [plotjuggler4_4.2.1+zh.1-1_amd64-zh-CN.deb](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1%2Bzh.1/plotjuggler4_4.2.1%2Bzh.1-1_amd64-zh-CN.deb) |
| Windows x64 | 便携 ZIP | [PlotJuggler-4.2.1+zh.1-Windows-x64-portable-zh-CN.zip](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1%2Bzh.1/PlotJuggler-4.2.1%2Bzh.1-Windows-x64-portable-zh-CN.zip) |
| Windows x64 | 离线安装器 | [PlotJuggler-4.2.1+zh.1-Windows-x64-zh-CN.exe](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1%2Bzh.1/PlotJuggler-4.2.1%2Bzh.1-Windows-x64-zh-CN.exe) |

按平台选择一种格式，下载 [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1%2Bzh.1/SHA256SUMS.txt) 核对所选文件的 SHA-256。GitHub 自动生成的源码压缩包不含子模块。

## 安装与使用

升级前请备份布局和配置。首次启动默认使用简体中文。可在首选项中切换至繁體中文（台灣）或 English，重启后生效。

- **Ubuntu 22.04 / 24.04**　为 AppImage 添加执行权限后直接运行，或执行 `sudo apt install ./plotjuggler4_4.2.1+zh.1-1_amd64-zh-CN.deb` 安装 DEB，再运行 `plotjuggler4`。
- **Windows x64**　完整解压便携 ZIP，运行 `bin\PlotJuggler4.exe`。也可使用离线安装器，安装到独立的空目录。卸载会删除整个安装目录。
- **导入日志**　打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，展开左侧数据集，拖动数值字段到图表中。

## 测试结果

验收范围包括 Ubuntu 的 AppImage、DEB 和 Windows 的便携 ZIP、离线安装器，检查简体中文、繁體中文（台灣）和 English 启动、插件加载以及 CSV、ArduPilot BIN、PX4 ULog 导入。各平台的实测系统、运行方式、通过项和未验证项以[正式发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1%2Bzh.1)为准。

## 已知问题与备注

- 字段说明和单位取决于插件提供的元数据。ROS 2 订阅需要另行安装和配置 ROS 2。
- 3.x 的 Qt 5 插件无法直接加载。扩展市场更新可能替换随包插件，部分第三方插件界面仍为英文。
- 本页列出 Ubuntu 和 Windows 的 x86_64 包。其他平台及系统版本的兼容性请查阅正式发布页。
