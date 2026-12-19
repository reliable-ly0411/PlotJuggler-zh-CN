# PlotJuggler 4.2.2+zh.1 · 中文版

本仓库的非官方中文正式版支持简体中文、繁體中文（台灣）和 English，附带独立的 ArduPilot DataFlash BIN 加载器。

[发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2%2Bzh.1) · [安装指南](docs/localization/INSTALL-4.2.2+zh.1.md) · [发布说明与验收范围](docs/localization/RELEASE-4.2.2+zh.1.md) · [全部版本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases)

## 版本与来源

上游标签 [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2)（[`96b58eb16173`](https://github.com/PlotJuggler/PlotJuggler/commit/96b58eb16173d92b4a959553870b2a9cfc40b506)），汉化标签 [`v4.2.2+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.2%2Bzh.1)。

## 本版改动

图表新增统计窗口，可查看当前可见范围或整个序列的统计信息。批量导入前可选择加载器，清空流式数据点与移除所有数据集可分别操作。保留中文路径日志导入和首选项统计说明链接的显示修复。

## 下载与校验

| Ubuntu 22.04 / 24.04 x86_64 | Windows x64 | SHA-256 |
| --- | --- | --- |
| [AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2%2Bzh.1/PlotJuggler-4.2.2%2Bzh.1-x86_64-zh-CN.AppImage) · [DEB](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2%2Bzh.1/plotjuggler4_4.2.2%2Bzh.1-1_amd64-zh-CN.deb) | [便携 ZIP](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2%2Bzh.1/PlotJuggler-4.2.2%2Bzh.1-Windows-x64-portable-zh-CN.zip) · [离线安装器](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2%2Bzh.1/PlotJuggler-4.2.2%2Bzh.1-Windows-x64-zh-CN.exe) | [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2%2Bzh.1/SHA256SUMS.txt) |

## 安装与使用

校验后运行 AppImage、安装 DEB、完整解压便携 ZIP 或运行离线安装器。启动后打开 CSV、ArduPilot BIN 或 PX4 ULog，将数值字段拖入图表。

## 测试结果

验收范围包括 Ubuntu 的 AppImage、DEB 和 Windows 的便携 ZIP、离线安装器，检查简体中文、繁體中文（台灣）和 English 启动、插件加载以及 CSV、ArduPilot BIN、PX4 ULog 导入。各平台的实测系统、运行方式、通过项和未验证项以[正式发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2%2Bzh.1)为准。

## 已知问题与备注

- Windows 离线安装器（IFW）不支持非 ASCII 安装路径。请使用路径仅含 ASCII 字符的独立空目录，或选择便携 ZIP。
- 移除所有数据集会停止数据流和加载任务，保留空图表和面板。该操作无法撤销，重新加载相同数据也不会自动恢复原图表。操作前请保存布局。
- 字段说明和单位取决于插件提供的元数据。ROS 2 订阅需要另行安装和配置 ROS 2。
- 3.x 的 Qt 5 插件无法直接加载。扩展市场更新可能替换随包插件，部分第三方插件界面仍为英文。
- 本页列出 Ubuntu 和 Windows 的 x86_64 包。其他平台及系统版本的兼容性请查阅正式发布页。

以下为[上游 PlotJuggler 4.2.2 的 README](https://github.com/PlotJuggler/PlotJuggler/blob/4.2.2/README.md) 原文。下方的 CI 徽章、下载链接和安装命令属于上游项目。

---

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

# From data to insight

- **Drag and drop your data.** Drag signals into time-series and XY plots, zoom into events, and inspect individual samples.
- **Validate changes across runs.** Load several recordings, align their timelines, and overlay signals to compare behavior.
- **Analyze the signal.** Filter noise, measure rates of change, integrate values, or inspect frequency content with Fast Fourier Transforms.
- **Add your own functions.** Create derived series with custom transforms in Lua and Python, alongside the built-in filters.
- **Reuse your analysis.** Arrange plots in tabs and dockable panels, then save your layout and transforms for the next investigation.

## Multimodal visualization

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

## Whatever your data is, we've got you covered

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

## Claude Code and Codex plugins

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

## How to get started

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
