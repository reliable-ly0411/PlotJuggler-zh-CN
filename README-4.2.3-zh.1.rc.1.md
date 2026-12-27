# PlotJuggler 4.2.3-zh.1.rc.1 · 中文版

本仓库是 [PlotJuggler](https://github.com/PlotJuggler/PlotJuggler) 的非官方中文分支。桌面应用支持简体中文、繁體中文（台灣）和 English，附带独立的 [ArduPilot DataFlash BIN 加载器](https://github.com/reliable-ly0411/plotjuggler-apbin-plugins)。

[发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3-zh.1.rc.1) · [安装指南](docs/localization/INSTALL-4.2.3-zh.1.rc.1.md) · [发布说明与实测结果](docs/localization/RELEASE-4.2.3-zh.1.rc.1.md) · [全部版本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases)

## 版本与来源

上游标签 [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3)（[源码 `f4532d08bfac`](https://github.com/PlotJuggler/PlotJuggler/commit/f4532d08bfacf78af5490265890ca76c5f8f5b11)），汉化标签 [`v4.2.3-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3-zh.1.rc.1)（[源码 `779a34c09896`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/779a34c098967d9703b1694663220921384bbb59)）。本版为非官方中文预发布版。

## 本版改动

首选项可设置实时流中图像、点云等对象的共享内存上限。暂停实时显示时，播放也会暂停，可拖动时间轴回看。应用会继续接收并缓冲新数据。要停止接收，请停止数据流。多输入脚本可选择时间基准并跳过过期样本。

与 `4.2.2+zh.1` 相比，简体中文和繁體中文（台灣）各新增 2 条流式内存设置相关词条，另修订已有译文 15 条，其中简中 3 条、繁中 12 条。两种中文均明确提示暂停显示时仍会接收数据。繁中修订还包括「重新整理衍生標記」「已轉為檔案資料來源」「標準格式」和「顯示游標所在資料點的數值」。

## 下载与校验

本版中文 Linux 包面向 Ubuntu 24.04 x86_64，不支持 Ubuntu 22.04。下方上游 README 的系统要求与安装渠道仅适用于上游版本。

| 平台 | 格式 | 下载文件 |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | AppImage | [PlotJuggler-4.2.3-zh.1.rc.1-x86_64-zh-CN.AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/PlotJuggler-4.2.3-zh.1.rc.1-x86_64-zh-CN.AppImage) |
| Ubuntu 24.04 amd64 | DEB | [plotjuggler4_4.2.3.zh.1.rc.1-1_amd64-zh-CN.deb](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/plotjuggler4_4.2.3.zh.1.rc.1-1_amd64-zh-CN.deb) |
| Windows x64 | 便携 ZIP | [PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-portable-zh-CN.zip](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-portable-zh-CN.zip) |
| Windows x64 | 离线安装器 | [PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-zh-CN.exe](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-zh-CN.exe) |

按平台选择一种格式，下载同版 [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/SHA256SUMS.txt) 核对所选文件的 SHA-256。GitHub 自动生成的源码压缩包不含子模块。

公开的四个原包和校验清单均已通过匿名下载逐字节核对。

## 安装与使用

升级前请备份布局和配置。新配置默认使用简体中文。可在首选项中切换至繁體中文（台灣）或 English，重启后生效。Windows 离线安装器仅提供简体中文和英语。

- **Ubuntu**　给 AppImage 添加执行权限后运行，或在下载目录执行 `sudo apt install ./plotjuggler4_4.2.3.zh.1.rc.1-1_amd64-zh-CN.deb` 安装 DEB，再运行 `plotjuggler4`。
- **Windows x64**　完整解压便携 ZIP 后运行 `bin\PlotJuggler4.exe`，也可使用离线安装器。安装器未签名，请先核对 SHA-256。
- **导入日志**　打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，展开左侧数据集，将数值字段拖入图表。

## 测试结果

四个原包均通过定向检查。在简体中文、繁體中文（台灣）和 English 三种界面下，应用都能启动、导入 CSV、ArduPilot BIN 和 PX4 ULog 并显示曲线。两端主程序的简繁翻译目录各有 2,403 条活跃词条，编译后的同语言翻译文件逐字节一致，15 条修订译文均已核对。

| 验收环境 | 原包与运行方式 | 每包插件加载 | 定向 CTest（顶层） |
| --- | --- | ---: | ---: |
| Ubuntu 24.04 x86_64，Xvfb、Mesa llvmpipe 软件 OpenGL | AppImage 解包运行（`extract-and-run`），DEB 模拟安装后解包运行 | 28/29 | 83/83 |
| Windows 10 22H2 x64 虚拟机 | 便携 ZIP 完整解压，IFW 离线安装器实际安装、运行并卸载 | 27/27 | 81/81 |

两端顶层 CTest 均无跳过。Windows 按平台条件跳过的 7 个内部用例均在 Ubuntu 通过。两端各有 1 个仅供子进程执行的入口在单独运行时跳过，父用例均通过。首次测试异常及复测结果见[发布说明](docs/localization/RELEASE-4.2.3-zh.1.rc.1.md#测试结果)。

## 已知问题与备注

- 多输入脚本使用 `join = "hold"` 时，`clock_input` 从 0 开始编号，用于指定时间基准。`max_age` 的单位为秒，0 或正无穷表示不限。只要有一个沿用的样本超龄，整行就不会写入。
- **Ubuntu 兼容性**　GLIBC 2.35 兼容检查未通过。随包二进制文件引用的最高符号版本为 `GLIBC 2.38` 和 `GLIBCXX 3.4.32`，DEB 要求 `libc6 >= 2.39` 和 `libstdc++6 >= 14`。未在 Ubuntu 22.04 运行，未验证 AppImage 直接挂载、DEB 系统安装或 ROS 2 连接。未加载的 1 个插件为需要外部 ROS 2 环境的订阅插件。
- **Windows 与图形环境**　离线安装器采用无交互方式完成安装，未逐页人工检查向导。未测试 Windows 11 或实体 GPU，图形驱动组合未全面覆盖。
- **BIN 样本提示**　测试日志中有 615 条记录缺少受支持的时间戳，另有 51 字节内容无法识别、损坏或截断。导入器跳过这些数据并保留警告。
- 首选项中的内存上限只约束所有实时流共享的图像、点云等对象。进程总内存还包括其他分配。超过上限时，即使仍在缓冲时长内，也会先丢弃最早的对象。暂停期间，新到数据最多还可额外占用同等大小的内存。
- Windows 离线安装器请选用路径仅含 ASCII 字符的独立空目录。卸载会删除整个安装目录，请将日志和布局保存在其他位置。
- 3.x 的 Qt 5 插件无法直接加载。扩展市场更新可能替换随包插件，部分第三方插件界面仍为英文。
- 本版中文下载包仅面向 Ubuntu 24.04 x86_64 和 Windows x64。上游浏览器版、macOS 和 ARM 发行包不在本版中文包的验证范围内。

以下为[上游 PlotJuggler 4.2.3 的 README](https://github.com/PlotJuggler/PlotJuggler/blob/f4532d08bfacf78af5490265890ca76c5f8f5b11/README.md) 原文。下方的 CI 徽章、下载链接和安装命令属于上游项目。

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
