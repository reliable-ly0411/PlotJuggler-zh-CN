# PlotJuggler 4.2.0-zh.1.rc.2 · 中文版

**历史版本补充说明**　本仓库是 [PlotJuggler](https://github.com/PlotJuggler/PlotJuggler) 的非官方中文分支。本页整理 2026-11-29 发布的中文预发布版，支持简体中文、繁體中文（台灣）和 English，随包提供独立的 ArduPilot DataFlash BIN 加载器。

[安装与使用](docs/localization/INSTALL-4.2.0-zh.1.rc.2.md) · [发布说明](docs/localization/RELEASE-4.2.0-zh.1.rc.2.md) · [原发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.0-zh.1.rc.2)

## 版本与来源

上游正式标签 [`4.2.0`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.0)，对应提交 [`bca28a7aadca`](https://github.com/PlotJuggler/PlotJuggler/commit/bca28a7aadca75beed138bb3c2cc27184a65fea4)。汉化标签 [`v4.2.0-zh.1.rc.2`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.0-zh.1.rc.2)，源码 [`b357960b3a92`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/b357960b3a92355f3faf720ee23e127351402840)。

## 本版改动

本版沿用首个候选的上游基线，补齐 7 个随包插件的名称与说明，改进异常检测和 CSV/Parquet 导出面板的简繁中文。

Qt `6.12.0`，宿主 SDK `1.1.0`。独立 BIN 插件 `1.3.0-pj4.rc.1` 固定在 [`bda116185139`](https://github.com/reliable-ly0411/plotjuggler-apbin-plugins/commit/bda1161851395ba3c7499546fdabb4269ffc8ff2)。

## 下载与校验

| Ubuntu x86_64 | Windows x64 | SHA-256 |
| --- | --- | --- |
| [AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.0-zh.1.rc.2/PlotJuggler-4.2.0-zh.1.rc.2-x86_64-zh-CN.AppImage) · [DEB](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.0-zh.1.rc.2/plotjuggler4_4.2.0.zh.1.rc.2-1_amd64-zh-CN.deb) | [便携 ZIP](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.0-zh.1.rc.2/PlotJuggler-4.2.0-zh.1.rc.2-Windows-x64-portable-zh-CN.zip) · [离线安装器](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.0-zh.1.rc.2/PlotJuggler-4.2.0-zh.1.rc.2-Windows-x64-zh-CN.exe) | [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.0-zh.1.rc.2/SHA256SUMS.txt) |

请选择同一版本的安装包和清单。历史哈希取自发布记录，本次整理未重新下载原包。

## 安装与使用

校验后运行 AppImage、安装 DEB、完整解压便携 ZIP 或运行离线安装器。新配置默认使用简体中文。在首选项中可切换至繁體中文（台灣）或 English，重启应用后生效。打开 CSV 或 ArduPilot DataFlash（`.BIN`）后，将数值字段拖入图表。

## 测试结果

[GitHub Actions 运行 46247938814](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/actions/runs/46247938814) 的提交与汉化标签一致。第 1 次运行的 7 个任务全部成功，4 个干净环境验收任务覆盖 6 种系统与格式组合。Ubuntu 22.04 和 24.04 的 AppImage、DEB，以及 Windows Server 2022 的离线安装器和便携 ZIP 均通过自动验收。

这份记录不能确认人工目视结果、ULog 导入或 Windows 11 兼容性。

## 已知问题与备注

插件提示按已核对的版本匹配。自行更新插件后，名称、说明或报错可能恢复为英文。

Windows 离线安装器未签名。ROS 2 订阅需要另行配置 ROS 2。实体 GPU 和特殊缩放组合不在常规安装验收范围内。

以下为[对应上游源码的 README](https://github.com/PlotJuggler/PlotJuggler/blob/bca28a7aadca75beed138bb3c2cc27184a65fea4/README.md) 原文。下方的下载链接、安装命令和徽章属于上游项目。

---

![](docs/plotjuggler_banner.svg)

[![Linux CI](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/linux-ci.yml/badge.svg?branch=main)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/linux-ci.yml?query=branch%3Amain) [![Windows CI](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/windows-ci.yml/badge.svg?branch=main)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/windows-ci.yml?query=branch%3Amain) [![macOS CI](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/macos-ci.yml/badge.svg?branch=main)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/macos-ci.yml?query=branch%3Amain) [![WASM CI](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/wasm-ci.yml/badge.svg?branch=main)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/wasm-ci.yml?query=branch%3Amain) [![Pixi CI](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/pixi-ci.yml/badge.svg?branch=main)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/pixi-ci.yml?query=branch%3Amain)


PlotJuggler 4 is an extensible, performant and open-source multi-modal visualization platform.

Explore recorded or live data, compare test runs, and analyze and transform your data,
in a single application.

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

Every build is attached to the
[latest release](https://github.com/PlotJuggler/PlotJuggler/releases/latest).
Pick the one that fits your system.

### Windows

Download `PlotJuggler-<version>-Windows-x64.exe` from the
[latest release](https://github.com/PlotJuggler/PlotJuggler/releases/latest)
and run it.

To run it without installing, download
`PlotJuggler-<version>-Windows-x64-portable.zip` instead, extract it anywhere
and start `bin\PlotJuggler4.exe`.

### Debian and Ubuntu (apt repository)

Recommended on Ubuntu 22.04+ and Debian 12+: add the apt repository once, and
future releases arrive with `sudo apt upgrade`.

```bash
curl -fsSL https://apt.plotjuggler.io/pj4_install.sh | sudo sh
```

### Any Linux distribution (AppImage)

Download `PlotJuggler-<version>-x86_64.AppImage` from the
[latest release](https://github.com/PlotJuggler/PlotJuggler/releases/latest),
then make it executable and run it:

```bash
chmod +x PlotJuggler-*-x86_64.AppImage
./PlotJuggler-*-x86_64.AppImage
```

It needs glibc 2.35 or newer (Ubuntu 22.04 and later, or equivalent).

### Conda and pixi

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
Third-party dependencies retain their own licenses.
