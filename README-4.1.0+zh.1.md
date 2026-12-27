# PlotJuggler 4.1.0+zh.1 · 中文版

**历史版本补充说明**　本仓库是 [PlotJuggler](https://github.com/PlotJuggler/PlotJuggler) 的非官方中文分支。本页整理 2026-11-12 发布的中文正式版，支持简体中文、繁體中文（台灣）和 English，随包提供独立的 ArduPilot DataFlash BIN 加载器。

[安装与使用](docs/localization/INSTALL-4.1.0+zh.1.md) · [发布说明](docs/localization/releases/4.1.0+zh.1/RELEASE.md) · [原发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.0%2Bzh.1)

## 版本与来源

上游正式标签 [`4.1.0`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.1.0)，对应提交 [`1b8fb491f56c`](https://github.com/PlotJuggler/PlotJuggler/commit/1b8fb491f56cc185ae395e2c7a0561443ad18d07)。汉化标签 [`v4.1.0+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.0%2Bzh.1)，源码 [`0113492d7a7f`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/0113492d7a7f96e486de1f9adcde6e43893ab630)。

## 本版改动

本版提供繁體中文（台灣）界面和 Windows 便携 ZIP。新配置默认使用简体中文。

Qt `6.12.0`，宿主 SDK `0.39.0`（含 Unicode 路径修复）。独立 BIN 插件 `1.2.0-pj4.rc.1` 固定在 [`0cc7cc10a25a`](https://github.com/reliable-ly0411/plotjuggler-apbin-plugins/commit/0cc7cc10a25af3cb2ab122861b9be4fc01c99da5)。

## 下载与校验

| Ubuntu x86_64 | Windows x64 | SHA-256 |
| --- | --- | --- |
| [AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.1.0%2Bzh.1/PlotJuggler-4.1.0%2Bzh.1-x86_64-zh-CN.AppImage) · [DEB](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.1.0%2Bzh.1/plotjuggler4_4.1.0%2Bzh.1-1_amd64-zh-CN.deb) | [便携 ZIP](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.1.0%2Bzh.1/PlotJuggler-4.1.0%2Bzh.1-Windows-x64-portable-zh-CN.zip) · [离线安装器](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.1.0%2Bzh.1/PlotJuggler-4.1.0%2Bzh.1-Windows-x64-zh-CN.exe) | [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.1.0%2Bzh.1/SHA256SUMS.txt) |

请选择同一版本的安装包和清单。历史哈希取自发布记录，本次整理未重新下载原包。

## 安装与使用

校验后运行 AppImage、安装 DEB、完整解压便携 ZIP 或运行离线安装器。新配置默认使用简体中文。在首选项中可切换至繁體中文（台灣）或 English，重启应用后生效。打开 CSV 或 ArduPilot DataFlash（`.BIN`）后，将数值字段拖入图表。

## 测试结果

[GitHub Actions 运行 43194300434](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/actions/runs/43194300434) 的提交与汉化标签一致。第 1 次运行的 7 个任务全部成功，4 个干净环境验收任务覆盖 6 种系统与格式组合。Ubuntu 22.04 和 24.04 的 AppImage、DEB，以及 Windows Server 2022 的离线安装器和便携 ZIP 均通过自动验收。

这份记录不能确认人工目视结果、ULog 导入或 Windows 11 兼容性。

## 已知问题与备注

Linux 包要求 glibc 2.35 或更新版本，使用 X11/xcb，Wayland 桌面须提供 XWayland。Mosaico 1.3.0 部分内容仍显示英文。指定 `--profile-dir` 后，组件恢复标记和 Qt 文件选择器的部分设置仍可能由多个配置共用。

Windows 离线安装器未签名。ROS 2 订阅需要另行配置 ROS 2。第三方插件和不同图形驱动组合未全面验证。

以下为[对应上游源码的 README](https://github.com/PlotJuggler/PlotJuggler/blob/1b8fb491f56cc185ae395e2c7a0561443ad18d07/README.md) 原文。下方的下载链接、安装命令和徽章属于上游项目。

---

![](docs/plotjuggler_banner.svg)


PlotJuggler 4 is an extensible, performant and open-source multi-modal visualization platform.

Explore recorded or live data, compare test runs, and analyze and transform your data,
in a single application.

<!-- Original screenshots: https://plotjuggler.io/videos/pj-scene3D-800.jpg,
     https://plotjuggler.io/videos/pj-plotting-800.jpg,
     https://plotjuggler.io/videos/pj-waymo-800.jpg. -->

![Robot model, camera feeds, depth images and joint torque plots in a shared PJ4 workspace](docs/images/workspace.jpg)

## Analyze signals interactively

- **Drag and drop your data.** Drag signals into time-series and XY plots, zoom into events, and inspect individual samples.
- **Validate changes across runs.** Load several recordings, align their timelines, and overlay signals to compare behavior.
- **Analyze the signal.** Filter noise, measure rates of change, integrate values, or inspect frequency content with Fast Fourier Transforms.
- **Add your own functions.** Create derived series with custom transforms in Lua and Python, alongside the built-in filters.
- **Reuse your analysis.** Arrange plots in tabs and dockable panels, then save your layout and transforms for the next investigation.

## Multimodal data, synchronized in time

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

## Work with the data you already have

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

## How to get started

Every build is attached to the
[latest release](https://github.com/PlotJuggler/PlotJuggler/releases/latest).
Pick the one that fits your system.

### Windows

Download `PlotJuggler-<version>-Windows-x64.exe` from the
[latest release](https://github.com/PlotJuggler/PlotJuggler/releases/latest)
and run it. It installs for the current user, so no administrator rights are
needed.

### Debian and Ubuntu (apt repository)

Recommended on Ubuntu 22.04+ and Debian 12+: add the apt repository once, and
future releases arrive with `sudo apt upgrade`.

```bash
curl -fsSL https://apt.plotjuggler.io/pj4_install.sh | sudo sh
```

<details>
<summary>Prefer to run the steps yourself?</summary>

The script ([`packaging/deb/pj4_install.sh`](packaging/deb/pj4_install.sh)) does exactly this:

```bash
sudo install -d -m 0755 /etc/apt/keyrings
sudo curl -fsSL https://apt.plotjuggler.io/plotjuggler-archive-keyring.asc \
  -o /etc/apt/keyrings/plotjuggler.asc
echo "deb [arch=amd64 signed-by=/etc/apt/keyrings/plotjuggler.asc] https://apt.plotjuggler.io stable main" \
  | sudo tee /etc/apt/sources.list.d/plotjuggler.list
sudo apt update && sudo apt install plotjuggler4
```

</details>

To install a single release without adding the repository, download
`plotjuggler4_<version>_amd64.deb` from the
[latest release](https://github.com/PlotJuggler/PlotJuggler/releases/latest)
and run `sudo apt install ./plotjuggler4_<version>_amd64.deb`. A package
installed this way is not updated by `apt upgrade`.

### Any Linux distribution (AppImage)

Download `PlotJuggler-<version>-x86_64.AppImage` from the
[latest release](https://github.com/PlotJuggler/PlotJuggler/releases/latest),
then make it executable and run it:

```bash
chmod +x PlotJuggler-*-x86_64.AppImage
./PlotJuggler-*-x86_64.AppImage
```

It needs glibc 2.35 or newer (Ubuntu 22.04 and later, or equivalent).

### Building from source

For compilation and development setup, see [Building from source](docs/BUILDING.md).

## License

Released under the [Mozilla Public License 2.0](LICENSE).
Third-party dependencies retain their own licenses.
