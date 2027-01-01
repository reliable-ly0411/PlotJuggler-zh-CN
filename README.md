# PlotJuggler 中文版 · 非官方 4.x 分支

本仓库是 [PlotJuggler](https://github.com/PlotJuggler/PlotJuggler) 的非官方中文分支。桌面应用支持简体中文、繁體中文（台灣）和 English，附带独立的 [ArduPilot DataFlash BIN 加载器](https://github.com/reliable-ly0411/plotjuggler-apbin-plugins)。

日常使用可下载正式版 [`v4.2.2+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2%2Bzh.1)（[Latest](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/latest)）。如需试用上游 4.2.3 的新功能，请选择预发布版 [`v4.2.3-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3-zh.1.rc.1)。

开发线 `4.2.3-zh.2.dev.3` 同步到上游 [`main` 的 `5c9e6717`](https://github.com/PlotJuggler/PlotJuggler/commit/5c9e6717ec0fbe7d6a3ea32be925718692ed7f32)，包含正式标签 [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) 之后的 20 个提交。本次同步纳入上游的界面语言选择和命令行帮助翻译。新配置默认使用简体中文，保留繁體中文（台灣）、English 和本仓随包插件的中文支持。该开发版本未发布，没有对应的标签或安装包。

## 下载与安装中文版

下表为预发布版 `4.2.3-zh.1.rc.1` 的四个原包，基于上游 [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/commit/f4532d08bfacf78af5490265890ca76c5f8f5b11)。Linux 包不支持 Ubuntu 22.04，使用该系统请查看 [4.2.2+zh.1 安装指南](docs/localization/INSTALL-4.2.2+zh.1.md)。Windows 离线安装器未签名。

| Ubuntu 24.04 x86_64 | Windows x64 | SHA-256 |
| --- | --- | --- |
| [AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/PlotJuggler-4.2.3-zh.1.rc.1-x86_64-zh-CN.AppImage) · [DEB](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/plotjuggler4_4.2.3.zh.1.rc.1-1_amd64-zh-CN.deb) | [便携 ZIP](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-portable-zh-CN.zip) · [离线安装器](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-zh-CN.exe) | [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/SHA256SUMS.txt) |

请下载同版校验清单，核对所选文件的 SHA-256。试用前备份布局与配置。详见[安装指南](docs/localization/INSTALL-4.2.3-zh.1.rc.1.md)和[测试结果](docs/localization/RELEASE-4.2.3-zh.1.rc.1.md#测试结果)。

## 中文版历史与文档

| 上游来源 | 汉化标签与下载 | 版本与主要改动 | 本仓库文档 |
| --- | --- | --- | --- |
| [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) | [`v4.2.3-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3-zh.1.rc.1) | 预发布版 · 暂停回看与流式内存上限 | [README](README-4.2.3-zh.1.rc.1.md) · [安装指南](docs/localization/INSTALL-4.2.3-zh.1.rc.1.md) · [发布说明](docs/localization/RELEASE-4.2.3-zh.1.rc.1.md) |
| [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) | [`v4.2.2+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2%2Bzh.1) | 正式版（Latest）· 图表统计与批量导入 | [README](README-4.2.2+zh.1.md) · [安装指南](docs/localization/INSTALL-4.2.2+zh.1.md) · [发布说明](docs/localization/RELEASE-4.2.2+zh.1.md) |
| [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) | [`v4.2.2-zh.1.rc.3`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2-zh.1.rc.3) | 预发布版 · 图表统计与导入完成通知 | [README](README-4.2.2-zh.1.rc.3.md) · [安装指南](docs/localization/INSTALL-4.2.2-zh.1.rc.3.md) · [发布说明](docs/localization/RELEASE-4.2.2-zh.1.rc.3.md) |
| [`4.2.1`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) | [`v4.2.1+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1%2Bzh.1) | 正式版 · Windows 中文路径下的 ULog 导入 | [README](README-4.2.1+zh.1.md) · [安装指南](docs/localization/INSTALL-4.2.1+zh.1.md) · [发布说明](docs/localization/RELEASE-4.2.1+zh.1.md) |
| [`4.2.1`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) | [`v4.2.1-zh.1.rc.2`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1-zh.1.rc.2) | 预发布版 · Windows ULog 中文路径修复 | [README](README-4.2.1-zh.1.rc.2.md) · [安装指南](docs/localization/INSTALL-4.2.1-zh.1.rc.2.md) · [发布说明](docs/localization/RELEASE-4.2.1-zh.1.rc.2.md) |
| [`4.2.0`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.0) | [`v4.2.0-zh.1.rc.2`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.0-zh.1.rc.2) | 预发布版 · 补译 7 个插件，改进安装提示 | [README](README-4.2.0-zh.1.rc.2.md) · [安装指南](docs/localization/INSTALL-4.2.0-zh.1.rc.2.md) · [发布说明](docs/localization/RELEASE-4.2.0-zh.1.rc.2.md) |
| [`4.2.0`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.0) | [`v4.2.0-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.0-zh.1.rc.1) | 预发布版 · 对齐上游正式标签，支持多数据集布局 | [README](README-4.2.0-zh.1.rc.1.md) · [安装指南](docs/localization/INSTALL-4.2.0-zh.1.rc.1.md) · [发布说明](docs/localization/RELEASE-4.2.0-zh.1.rc.1.md) |
| [4.1.0 后快照 `a7814caa`](https://github.com/PlotJuggler/PlotJuggler/commit/a7814caa0c20c6115613e71638fe61ccadd6131c) | [`v4.1.1-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.1-zh.1.rc.1) | 预发布版 · 开发快照，源码版本为 `4.2.0` | [README](README-4.1.1-zh.1.rc.1.md) · [安装指南](docs/localization/INSTALL-4.1.1-zh.1.rc.1.md) · [发布说明](docs/localization/RELEASE-4.1.1-zh.1.rc.1.md) |
| [`4.1.0`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.1.0) | [`v4.1.0+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.0%2Bzh.1) | 正式版 · 繁體中文（台灣）与便携 ZIP | [README](README-4.1.0+zh.1.md) · [安装指南](docs/localization/INSTALL-4.1.0+zh.1.md) · [发布说明](docs/localization/releases/4.1.0+zh.1/RELEASE.md) |

## 源码与开发

开发线为控件添加了无障碍名称，修正了菜单中文件名和插件名含 `&` 时的显示问题，并改进了 3D 场景的光照与点云显示。暂停时将主题拖入新建的 3D 视图，视图会立即调整到合适的范围。这些变化不在已发布的 `4.2.3-zh.1.rc.1` 中。

[`zh-CN-4.x-dev`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/zh-CN-4.x-dev) 是开发线，[`zh-CN-4.x`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/zh-CN-4.x) 是稳定线，[`main`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/main) 镜像上游源码。使用 Qt 5 插件请查看 [3.x 维护分支](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/zh-CN)和 [3.x 中文预发布版](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v3.18.1-rc.17)。

[安装与使用](docs/localization/INSTALL.zh-CN.md) · [汉化与插件](docs/localization/README.zh-CN.md) · [源码构建](docs/BUILDING.md) · [全部发布](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases) · [反馈问题](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/issues)

以下为[上游 PlotJuggler `5c9e6717` 的 README](https://github.com/PlotJuggler/PlotJuggler/blob/5c9e6717ec0fbe7d6a3ea32be925718692ed7f32/README.md) 原文。下方的 CI 徽章、系统要求、下载链接和安装命令属于上游项目。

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
