# PlotJuggler 4.2.1-zh.1.rc.2 · 中文 + ArduPilot BIN（预发布）

**Windows 版现在可以预览和导入中文路径下的 ULog 日志。大日志加载、曲线字段说明和布局复用也有改进。**

[本版 README](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/zh-CN-4.x-dev/README-4.2.1-zh.1.rc.2.md) · [安装与使用](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/zh-CN-4.x-dev/docs/localization/INSTALL-4.2.1-zh.1.rc.2.md#安装与使用) · [源码](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.1-zh.1.rc.2)

## 版本与来源

| 来源 | Git 标签 | 源码提交 |
| --- | --- | --- |
| 上游正式版 | [`4.2.1`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) | [`a6889a2ff5c0`](https://github.com/PlotJuggler/PlotJuggler/commit/a6889a2ff5c0c56b3cccb286cb1218a66829496d) |
| 中文预发布 | [`v4.2.1-zh.1.rc.2`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.1-zh.1.rc.2) | [`4654508c1934`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/4654508c1934dd3d56f8345926f736613b6d6e54) |

应用版本为 `4.2.1-zh.1.rc.2`，于 2026-12-19 发布，属于非官方中文预发布版。发布时的正式版为 [4.1.0+zh.1](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.0%2Bzh.1)（Latest）。

<details>
<summary>源码、插件与包内版本</summary>

- 汉化源码提交 `4654508c1934dd3d56f8345926f736613b6d6e54`，文件树 `1cbb16949b77da04104657876abdd711887a8e13`。
- 上游源码提交 `a6889a2ff5c0c56b3cccb286cb1218a66829496d`。
- 独立 BIN 插件 `1.3.0-pj4.rc.1` 随宿主编译，固定提交为 [`bda1161851395ba3c7499546fdabb4269ffc8ff2`](https://github.com/reliable-ly0411/plotjuggler-apbin-plugins/commit/bda1161851395ba3c7499546fdabb4269ffc8ff2)。
- DEB 包内版本为 `4.2.1~zh.1~rc.2-1`，Windows 离线安装器组件版本为 `4.2.1.1.0.2`。

</details>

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

- 改进大日志的加载和索引，修复日志面板的合并、重新加载、回退定位和同名话题显示问题。
- 曲线列表可显示插件提供的字段说明和单位。同时打开布局和数据文件时，应用会复用布局中保存的加载器配置。
- 统一简体中文与繁體中文（台灣）界面中日志面板对“播放位置之后的记录”的提示。继续支持 CSV 中文路径，并保留独立的 BIN 加载器。
- Windows 版的 ULog 加载器 `1.1.2` 支持预览和导入中文目录或中文文件名下的日志，数据格式和插件标识保持不变。Ubuntu 版沿用上游 ULog 插件。

本版使用 Qt `6.12.0` 和宿主 SDK `1.2.0`。Ubuntu 版随包提供 29 个插件，Windows 版提供 27 个。两端均包含 BIN `1.3.0-pj4.rc.1`、CSV `1.0.7` 和 ULog `1.1.2`。

## 下载与校验

| 平台 | 格式 | 下载文件 |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | AppImage | [PlotJuggler-4.2.1-zh.1.rc.2-x86_64-zh-CN.AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1-zh.1.rc.2/PlotJuggler-4.2.1-zh.1.rc.2-x86_64-zh-CN.AppImage) |
| Ubuntu 24.04 amd64 | DEB | [plotjuggler4_4.2.1.zh.1.rc.2-1_amd64-zh-CN.deb](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1-zh.1.rc.2/plotjuggler4_4.2.1.zh.1.rc.2-1_amd64-zh-CN.deb) |
| Windows x64 | 便携 ZIP | [PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-portable-zh-CN.zip](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1-zh.1.rc.2/PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-portable-zh-CN.zip) |
| Windows x64 | 离线安装器 | [PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-zh-CN.exe](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1-zh.1.rc.2/PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-zh-CN.exe) |

按平台选择一种格式，下载 [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1-zh.1.rc.2/SHA256SUMS.txt) 核对所选文件的 SHA-256。GitHub 自动生成的源码压缩包不含子模块。

<details>
<summary>查看四个安装包的字节数与 SHA-256</summary>

| 格式 | 字节数 | SHA-256 |
| --- | --- | --- |
| AppImage | 166,816,248 | `31fb611e8f3fb471980c23c801e23640d23a24c38d5872291a8046669f4ed5ee` |
| DEB | 127,430,960 | `51c45ba431dde2da78ad49be167d93b9a7a3a82a3411fd9c8c33b4a6d5cb574f` |
| 便携 ZIP | 137,634,564 | `f3a463a077e7c42a0a8bb60190e717f6b26864745c17f882a65e0a32748de3c4` |
| 离线安装器 | 123,763,026 | `0503e65090316d9692c9cbb1c2c431615f0e93598a6d3b2c9d20bdd5cfcd1537` |

</details>

## 安装与使用

升级前请备份布局和配置。首次启动默认使用简体中文。可在首选项中切换至繁體中文（台灣）或 English，重启后生效。

- **Ubuntu 24.04**　为 AppImage 添加执行权限后直接运行，或执行 `sudo apt install ./plotjuggler4_4.2.1.zh.1.rc.2-1_amd64-zh-CN.deb` 安装 DEB，再运行 `plotjuggler4`。
- **Windows x64**　完整解压便携 ZIP，运行 `bin\PlotJuggler4.exe`。也可使用未签名的离线安装器，安装到独立的空目录。卸载会删除整个安装目录。
- **导入日志**　打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，展开左侧数据集，拖动数值字段到图表中。

## 测试结果

简体中文与繁體中文（台灣）各覆盖 2,358 条 Qt 可提取消息。28 项独立 Qt 测试通过。BIN 解析器从公开样例读出 1,940 条数值序列、444,443 个样本。

本版分别在 Ubuntu 24.04 宿主机和 Windows 10 x64 虚拟机上本地构建。四种包均以简体中文、繁體中文（台灣）和 English 启动，检查内嵌版本、Python 后端、插件加载和日志曲线。

| 实测平台 | 格式 | 运行方式 | 启动与 CSV、BIN、ULog 导入 | 已加载插件 |
| --- | --- | --- | --- | --- |
| Ubuntu 24.04 | AppImage | 解压原包后运行 | 通过 | 28/29 |
| Ubuntu 24.04 | DEB | 检查依赖、模拟安装并解包运行 | 通过 | 28/29 |
| Windows 10 x64 | 便携 ZIP | 完整解压后运行 | 通过 | 27/27 |
| Windows 10 x64 | 离线安装器 | 提取原包中的程序后运行 | 通过 | 27/27 |

- 四种包均从公开 BIN 样例导入 1,940 条数值序列。中文文件名的公开 ULog 样例中，`vehicle_local_position.z` 曲线可见 636 个样本，跨度 6.496152 秒。合成 CSV 和 ULog 还覆盖了中英文目录与文件名。
- Windows 便携 ZIP 另用首轮候选的独立配置测试升级。旧版官方 ULog 插件被替换，自定义文件保留，重启后仍能读取同一日志。
- 已检查 Ubuntu 两种包的三种语言界面。Ubuntu 测试环境缺少 ROS 2，未验证订阅功能。未在系统中实际安装 DEB，未验证 Windows 安装向导和卸载流程。

## 已知问题与备注

- 曲线列表中的字段说明和单位来自插件提供的元数据。旧插件可能不显示这些信息。
- Ubuntu 包面向 24.04，所需最高符号版本为 GLIBC 2.38 和 GLIBCXX 3.4.32，不支持 Ubuntu 22.04。使用订阅插件须另行安装并配置 ROS 2。
- Windows 离线安装器未签名。本版不提供 macOS、ARM 或 WebAssembly 中文包。
- 3.x 的 Qt 5 插件无法直接加载。扩展市场更新可能替换随包插件，部分第三方插件界面仍为英文。
- 内部候选 `4.2.1-zh.1.rc.1` 在 Windows 上无法打开中文路径的 ULog 文件，未打标签或发布。
