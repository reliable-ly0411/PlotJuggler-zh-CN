# PlotJuggler 中文版 · 非官方 4.x 分支

用 PlotJuggler 分析时序信号、飞控日志和多模态数据。本仓库提供简体中文、繁體中文（台灣）和 English，原生中文版附带独立的 [ArduPilot DataFlash BIN 加载器](https://github.com/reliable-ly0411/plotjuggler-apbin-plugins)。

| 版本 | 当前状态 | 本仓库说明 |
| --- | --- | --- |
| [4.1.0+zh.1](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/latest) | 中文正式版（Latest） | [下载与兼容性说明](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.0%2Bzh.1) |
| [4.2.2-zh.1.rc.3](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2-zh.1.rc.3) | 最新预发布，新增图表统计与批量导入选项 | [README](README-4.2.2-zh.1.rc.3.md) · [安装](docs/localization/INSTALL-4.2.2-zh.1.rc.3.md) · [发布说明](docs/localization/RELEASE-4.2.2-zh.1.rc.3.md) |
| [4.2.1-zh.1.rc.2](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1-zh.1.rc.2) | 预发布，修复 Windows 中文路径下的 ULog 导入 | [README](README-4.2.1-zh.1.rc.2.md) · [安装](docs/localization/INSTALL-4.2.1-zh.1.rc.2.md) · [发布说明](docs/localization/RELEASE-4.2.1-zh.1.rc.2.md) |
| [3.18.1-rc.17](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v3.18.1-rc.17) | 独立的 Qt 5 / 3.x 中文预发布 | [3.x 维护分支](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/zh-CN) |

[`zh-CN-4.x-dev`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/zh-CN-4.x-dev) 当前为 `4.2.2-zh.2.dev.1`，已同步至[上游 `main` 的 `023325d8ded6`](https://github.com/PlotJuggler/PlotJuggler/commit/023325d8ded68731916dec9e0e25bc0080b4b5ba)。这是[上游 4.2.2](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) 之后的开发快照，尚未发布。默认分支 [`zh-CN-4.x`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/zh-CN-4.x) 维护稳定版，[`main`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/main) 镜像上游源码。下载包对应各自的发布标签。

## 下载与安装中文版

日常使用可下载[中文正式版](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/latest)。试用下列预发布版时，请在同一列选择安装包和 SHA-256 校验清单。

| 平台 | 4.2.2-zh.1.rc.3 | 4.2.1-zh.1.rc.2 |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | [AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2-zh.1.rc.3/PlotJuggler-4.2.2-zh.1.rc.3-x86_64-zh-CN.AppImage) · [DEB](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2-zh.1.rc.3/plotjuggler4_4.2.2.zh.1.rc.3-1_amd64-zh-CN.deb) | [AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1-zh.1.rc.2/PlotJuggler-4.2.1-zh.1.rc.2-x86_64-zh-CN.AppImage) · [DEB](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1-zh.1.rc.2/plotjuggler4_4.2.1.zh.1.rc.2-1_amd64-zh-CN.deb) |
| Windows x64 | [便携 ZIP](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2-zh.1.rc.3/PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-portable-zh-CN.zip) · [离线安装器](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2-zh.1.rc.3/PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-zh-CN.exe) | [便携 ZIP](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1-zh.1.rc.2/PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-portable-zh-CN.zip) · [离线安装器](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1-zh.1.rc.2/PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-zh-CN.exe) |
| SHA-256 | [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2-zh.1.rc.3/SHA256SUMS.txt) | [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1-zh.1.rc.2/SHA256SUMS.txt) |

这两个预发布版的 Ubuntu 包不支持 22.04，Windows 离线安装器未签名。首次启动默认使用简体中文，在首选项中切换语言后重启生效。3.x 与 4.x 插件不能混用。

[安装与使用](docs/localization/INSTALL.zh-CN.md) · [汉化与插件](docs/localization/README.zh-CN.md) · [源码构建](docs/BUILDING.md) · [全部发布](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases) · [反馈问题](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/issues)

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
