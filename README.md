# PlotJuggler 4.2.2-zh.1.rc.3 · 中文版

用 PlotJuggler 分析时序数据和飞控日志。这个非官方版本提供简体中文、繁體中文（台灣）和 English，附带独立的 ArduPilot DataFlash BIN 插件。

[安装与使用](docs/localization/INSTALL.zh-CN.md) · [发布说明](docs/localization/RELEASE-4.2.2-zh.1.rc.3.md) · [汉化与插件](docs/localization/README.zh-CN.md) · [3.x 中文版](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v3.18.1-rc.17) · [全部版本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases)

## 版本与来源

上游标签 [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) 对应提交 [`96b58eb16173`](https://github.com/PlotJuggler/PlotJuggler/commit/96b58eb16173d92b4a959553870b2a9cfc40b506)。汉化候选标签 `v4.2.2-zh.1.rc.3`，应用版本 `4.2.2-zh.1.rc.3`。这是非官方中文预发布候选，保留 [正式版 4.1.0+zh.1](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/latest) 的 Latest 状态。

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

<a id="下载与安装中文版"></a>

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

### 源码构建与贡献

先确认要构建的标签或分支，再阅读[构建指南](docs/BUILDING.md)及
[本分支构建与回归说明](docs/localization/README.zh-CN.md#构建与回归)。
GitHub 自动生成的源码 ZIP/TAR 不含子模块；构建时需递归初始化子模块。
版本和工具链以所检出源码的 [versions.env](versions.env) 为准。

问题反馈请附版本、操作系统、复现步骤及可公开的最小样例，提交到
[本分支 Issues](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/issues)。
不要上传含私人信息的飞控日志。开发流程见[分支规范](docs/BRANCHING.zh-CN.md)与
[发布规范](RELEASING.md)；草稿 PR 不代表已合并或已发布功能。

## 上游功能概览 / Upstream capabilities

以下保留上游的功能介绍与示例。部分格式、流和工具需要单独安装兼容插件或配置外部环境；
不表示所有功能都已随本分支的安装包提供或完成验证。截图展示上游工作区，不是中文版验收截图。

![](docs/plotjuggler_banner.svg)

[![Linux CI](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/linux-ci.yml/badge.svg?branch=main)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/linux-ci.yml?query=branch%3Amain) [![Windows CI](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/windows-ci.yml/badge.svg?branch=main)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/windows-ci.yml?query=branch%3Amain) [![macOS CI](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/macos-ci.yml/badge.svg?branch=main)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/macos-ci.yml?query=branch%3Amain) [![WASM CI](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/wasm-ci.yml/badge.svg?branch=main)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/wasm-ci.yml?query=branch%3Amain) [![Pixi CI](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/pixi-ci.yml/badge.svg?branch=main)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/pixi-ci.yml?query=branch%3Amain)


PlotJuggler 4 is an extensible, performant and open-source multi-modal visualization platform.

Explore recorded or live data, compare test runs, and analyze and transform your data,
in a single application.

**[Try it in your browser](https://app.plotjuggler.io): no install, no account.** It is the same
multi-threaded C++ application, compiled to WebAssembly and rendering with hardware acceleration
(WebGL2), in a download around 17 MB. Your files are opened in the browser tab and stay on your machine.
Open one of the sample datasets to see it in action, or drop in your own file.

<!-- Original screenshots: https://plotjuggler.io/videos/pj-scene3D-800.jpg,
     https://plotjuggler.io/videos/pj-plotting-800.jpg,
     https://plotjuggler.io/videos/pj-waymo-800.jpg. -->

![Robot model, camera feeds, depth images and joint torque plots in a shared PJ4 workspace](docs/images/anymal.png)

### From data to insight

- **Drag and drop your data.** Drag signals into time-series and XY plots, zoom into events, and inspect individual samples.
- **Validate changes across runs.** Load several recordings, align their timelines, and overlay signals to compare behavior.
- **Analyze the signal.** Filter noise, measure rates of change, integrate values, or inspect frequency content with Fast Fourier Transforms.
- **Add your own functions.** Create derived series with custom transforms in Lua and Python, alongside the built-in filters.
- **Reuse your analysis.** Arrange plots in tabs and dockable panels, then save your layout and transforms for the next investigation.

### Multimodal visualization

Efficient data storage, GPU-accelerated rendering and on-demand media decoding
help keep large recordings responsive as you explore.

<table>
  <tr>
    <td valign="top">
      <h3>Images and Videos</h3>
      <ul>
        <li>Raw and encoded images</li>
        <li>H.264, H.265 or AV1 video</li>
        <li>Live video streaming through WebRTC</li>
        <li>2D annotations and markers</li>
      </ul>
    </td>
    <td valign="top">
      <h3>3D rendering</h3>
      <ul>
        <li>Pointcloud, including compressed</li>
        <li>Meshes and URDF robot models</li>
        <li>Occupancy grids and maps (2D)</li>
        <li>Elevation grid maps (2.5D)</li>
        <li>3D annotations, trajectories and markers</li>
      </ul>
    </td>
  </tr>
</table>

### Whatever your data is, we've got you covered

Open supported formats directly and connect to your existing sensor and messaging
systems. Install ready-to-use loaders, streamers and tools through
**File → Marketplace**:

| Sources | Formats |
| --- | --- |
| **Files** | CSV, MCAP, Parquet, PX4 ULog, LeRobot, MP4, PCD and PLY |
| **Live streams** | ROS 2, MQTT, ZeroMQ, UDP, WebSocket bridges, WebRTC and Lab Streaming Layer |
| **Message encodings** | ROS 1/2, Protobuf, JSON, CBOR, BSON, Apache Arrow and MessagePack |
| **Cloud storage** | [Mosaico](https://mosaico.dev/) |

Need a custom integration? Build a loader, streamer, parser or toolbox with the
[plugin SDK](https://github.com/PlotJuggler/plotjuggler_sdk), or start from the
[official plugins](https://github.com/PlotJuggler/pj-official-plugins).

### Claude Code and Codex plugins

The [PlotJuggler agent plugin](https://github.com/PlotJuggler/plotjuggler-agent)
lets Claude Code and Codex open your logs, read and compute over signals, create
derived series and markers, build plots and 3D scenes, and take screenshots.

Claude Code:

```bash
claude plugin marketplace add PlotJuggler/plotjuggler-agent
claude plugin install plotjuggler@plotjuggler
```

Codex:

```bash
codex plugin marketplace add PlotJuggler/plotjuggler-agent
codex plugin add plotjuggler@plotjuggler
```

Then ask, for example: *"Open ~/logs/run3.mcap in PlotJuggler and plot the wheel speeds."*

> Required version 4.2 or higher.

## 官方英文版与源码构建

以下内容介绍上游的体验和安装渠道。中文版请使用本文开头列出的汉化标签和附件。

### In your browser

Open [app.plotjuggler.io](https://app.plotjuggler.io) in Chrome or Edge 91+, Firefox 89+ or Safari 16.4+,
on any operating system. Nothing to install.

### Desktop

Every desktop build is attached to the
[latest release](https://github.com/PlotJuggler/PlotJuggler/releases/latest).
Pick the one that fits your system.

#### Windows

Download `PlotJuggler-<version>-Windows-x64.exe` from the
[latest release](https://github.com/PlotJuggler/PlotJuggler/releases/latest)
and run it.

To run it without installing, download
`PlotJuggler-<version>-Windows-x64-portable.zip` instead, extract it anywhere
and start `bin\PlotJuggler4.exe`.

#### macOS (Apple Silicon)

Download `PlotJuggler-<version>-macOS-arm64.dmg` from the
[latest release](https://github.com/PlotJuggler/PlotJuggler/releases/latest),
open it, and drag `PlotJuggler.app` into `Applications` (macOS 14+ on Apple Silicon).

#### Debian and Ubuntu (apt repository)

Recommended on Ubuntu 22.04+ and Debian 12+: add the apt repository once, and
future releases arrive with `sudo apt upgrade`.

```bash
curl -fsSL https://apt.plotjuggler.io/pj4_install.sh | sudo sh
```

#### Any Linux distribution (AppImage)

Download `PlotJuggler-<version>-x86_64.AppImage` from the
[latest release](https://github.com/PlotJuggler/PlotJuggler/releases/latest),
then make it executable and run it:

```bash
chmod +x PlotJuggler-*-x86_64.AppImage
./PlotJuggler-*-x86_64.AppImage
```

It needs glibc 2.35 or newer (Ubuntu 22.04 and later, or equivalent).

#### Snap

See [snap packaging](packaging/snap/README.md) for build, installation and testing
instructions.

#### Conda and pixi

The `plotjuggler4` package on the
[prefix.dev `plotjuggler` channel](https://prefix.dev/channels/plotjuggler)
is built for Linux x86_64 and macOS arm64 (macOS 14+):

```bash
pixi global install -c conda-forge -c https://prefix.dev/plotjuggler plotjuggler4
```

### Building from source

For compilation and development setup, see [Building from source](docs/BUILDING.md).
For the code layout, the conventions and what CI checks on a pull request, see the
[Developer guide](docs/DEVELOPER_GUIDE.md).

## License

Released under the [Mozilla Public License 2.0](LICENSE).
The browser build at app.plotjuggler.io is distributed under GPL-3.0, because it statically links
Qt's GPL-3.0 WebAssembly plugin.
Third-party dependencies retain their own licenses.
