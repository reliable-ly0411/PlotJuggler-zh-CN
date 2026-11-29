# PlotJuggler 三语言 / ArduPilot Qt5 分支

本 fork 基于官方 Qt5 / C++17 3.x 维护线，提供 English、简体中文、繁體中文、
独立启动器和随包的 ArduPilot DataFlash BIN 加载器。当前已公开的 3.x 版本为
[v3.18.1-rc.17](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v3.18.1-rc.17)（预发布，2026-11-14），不是上游 3.18.1 正式版。
产品源码为 `baf7d62133db26bb14911d446a1ce623fe704274`；
完整版本为 `3.18.1-rc.17+upstream.3.17.2.apbin.1.gbaf7d62133db`。
此前候选的证据作为历史保留；当前下载、SHA-256、验收及限制以该 Release 为准。
上游 `main-3.x` 固定为 `df5cbaad9bb087413470e818fa5cdb88d6357ce5`，其声明版本为 3.17.2；
3.18.1 是下游发行目标。Qt6 / 4.x 的功能、插件 ABI 和验收记录不适用于这里。
简体模式保留既有离线图库；繁体模式使用英文原图。
普通启动直接进入主程序，不再弹出语言选择；首次跟随系统界面语言，
之后优先使用已保存的选择。语言可在主窗口的语言菜单中切换，重启生效。

3.x 下载请直接进入 [v3.18.1-rc.17](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v3.18.1-rc.17)：
Windows x64 安装器/便携 ZIP、x86_64/aarch64 AppImage，以及 Ubuntu 24.04、
Debian bookworm/trixie amd64 DEB，共七个软件包；不同发行版的 DEB 不可混装。
该版本是预发布，仓库通用 Latest 指向独立的 4.x，不能作为 3.x 下载入口。
`zh-CN` 为 3.x 稳定维护线，`zh-CN-dev` 为开发集成线，候选在独立主题分支。
仓库默认分支为独立的 `zh-CN-4.x`；4.x 的 [v4.1.0+zh.1](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.0%2Bzh.1)
使用 Qt6/PJ4 SDK，两代插件不能混用。下方官方徽章和下载源供参考，不是本仓中文版的验收或下载入口。

对应[原生、GUI 与成品验收](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/actions/runs/43577802686)已完成并通过，
该记录只适用于 rc.17 固定产品及原包，不代表后续源码自动通过。
繁体启动图仍回退英文，150%/200% 缩放、小窗口及 IFW 全面汉化为有限支持。
若要试用 4.x 中文版，请见 [4.2.0-zh.1.rc.2](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.0-zh.1.rc.2)；[官方 4.2.1](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1)对应的[`zh-CN-4.x-dev`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/zh-CN-4.x-dev)尚未发包。
本分支仍为 Qt5 3.x，不与 Qt6/PJ4 SDK 插件混用。

- [汉化分支命名、开发流程与发布规则](docs/BRANCHING.zh-CN.md)
- [使用、解析范围、许可和同步说明](docs/zh-CN.md)
- [本轮实施与验收状态](docs/localization/3.18.1-validation.md)
- [翻译修订逐项回移记录](docs/localization/3.18.1-backport.json)
- [Windows 安装器与 portable 构建](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/actions/workflows/zh-windows.yml)
- [Linux AppImage 构建](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/actions/workflows/zh-linux.yml)
- [每日上游同步及冲突报告](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/actions/workflows/zh-sync.yml)

以下保留官方项目说明与作者信息。

---

# ALERT: do NOT visit plotjuggler.com
## That is probably a Malware / Phishing page impersonating us.
We are taking urgent actions to brint it down.


![PlotJuggler](docs/plotjuggler3_banner.svg)

[![windows](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/windows.yaml/badge.svg)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/windows.yaml)
[![ubuntu](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/ubuntu.yaml/badge.svg)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/ubuntu.yaml)
[![macos](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/macos.yaml/badge.svg)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/macos.yaml)
[![ros2-humble](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/ros2-humble.yaml/badge.svg)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/ros2-humble.yaml)
[![ros2-jazzy](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/ros2-jazzy.yaml/badge.svg)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/ros2-jazzy.yaml)
[![ros2-rolling](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/ros2-rolling.yaml/badge.svg)](https://github.com/PlotJuggler/PlotJuggler/actions/workflows/ros2-rolling.yaml)
[![Tweet](https://img.shields.io/twitter/url/http/shields.io.svg?style=social)](https://twitter.com/intent/tweet?text=I%20use%20PlotJuggler%20and%20it%20is%20amazing%0D%0A&url=https://github.com/PlotJuggler/PlotJuggler&via=facontidavide&hashtags=dataviz,plotjuggler,GoROS,PX4)

## Gold Sponsor:
[![Greenzie](docs/sponsor_greenzie.png)](https://www.greenzie.com/)
[![Intermodalics](docs/sponsor_intermodalics.png)](https://www.intermodalics.ai/)
[![Greenzie](docs/sponsor_ark.png)](https://arkelectron.com/)

# PlotJuggler 3.17

PlotJuggler is a tool to visualize time series that is **fast**, **powerful** and  **intuitive**.

Noteworthy features:

- Simple Drag & Drop user interface.
- Load __data from file__.
- Connect to live __streaming__ of data.
- Save the visualization layout and configurations to reuse them later.
- Fast **OpenGL** visualization.
- Can handle **thousands** of timeseries and **millions** of data points.
- Transform your data using a simple editor: derivative, moving average, integral, etc…
- PlotJuggler can be easily extended using __plugins__.

![PlotJuggler](docs/plotjuggler3.gif)


## Data sources (file and streaming)

- Load CSV files.
- Load [ULog](https://docs.px4.io/main/en/dev_log/ulog_file_format) (PX4).
- Subscribe to many different streaming sources: MQTT, WebSockets, ZeroMQ, UDP, etc.
- Understand data formats such as JSON, CBOR, BSON, Message Pack, etc.
- Well integrated with [ROS](https://www.ros.org/): open *rosbags* and/or subscribe to ROS *topics* (both ROS1 and ROS2).
- Supports the [Lab Streaming Layer](https://labstreaminglayer.readthedocs.io/info/intro.html), that is used by [many devices](https://labstreaminglayer.readthedocs.io/info/supported_devices.html).
- Easily add your custom data source and/or formats...

![](docs/data_sources.svg)

## Transform and analyze your data
PlotJuggler makes it easy to visualize data but also to analyze it.
You can manipulate your time series using a simple and extendable Transform Editor.

![](docs/function_editor.png)

Alternatively, you may use the Custom Function Editor, which allows you to create Multi-input / Single-output functions
using a scripting language based on [Lua](https://www.tutorialspoint.com/lua/index.htm).

If you are not familiar with Lua, don't be afraid, you won't need more than 5 minutes to learn it ;)

![](docs/custom_editor.png)

## Tutorials

To learn how to use PlotJuggler, check the tutorials here:

| Tutorial 1   |  Tutorial 2 | Tutorial 3 |
:-------------------------:|:-------------------------:|:-------------------------:
| [![](docs/tutorial_1.png)](https://slides.com/davidefaconti/introduction-to-plotjuggler) | [![](docs/tutorial_2.png)](https://slides.com/davidefaconti/plotjuggler-data) | [![](docs/tutorial_3.png)](https://slides.com/davidefaconti/plotjuggler-transforms) |

## Supported plugins

Some plugins can be found in a different repository. The individual README files
*should* include all the information needed to compile and use the plugin.

Please submit specific issues, Pull Requests and questions on the related Github repository:

- [MQTT DataStreamer](https://github.com/PlotJuggler/plotjuggler-mqtt).
- [Lab Streaming Layer DataStreamer](https://github.com/PlotJuggler/plotjuggler-lsl).
- [ROS plugins](https://github.com/PlotJuggler/plotjuggler-ros-plugins).
- [CAN .dbg DataLoader](https://github.com/PlotJuggler/plotjuggler-CAN-dbs).

If you want a simple example to learn how to write your own plugins, have a look at
[PlotJuggler/plotjuggler-sample-plugins](https://github.com/PlotJuggler/plotjuggler-sample-plugins)

# Installation

You can download the latest ready to use binaries from the [Release page](https://github.com/PlotJuggler/PlotJuggler/releases).

<div align="center">

| 🐧 Linux | 🍎 macOS | 🪟 Windows | 📦 Debian |
|:--------:|:--------:|:----------:|:---------:|
| **AppImage** | **Installer** | **Installer** | **Packages** |
| x86 / arm64 | x86 / arm64 | x64 | bookworm, trixie |

</div>

## Snap (recommended in Ubuntu, to ROS users too)

The snap contains a version of PlotJuggler that works (with some limitations) with ROS2.

![Get it from the Snap Store](https://snapcraft.io/static/images/badges/en/snap-store-black.svg)

To install it in Ubuntu, run:

```
sudo snap install plotjuggler
```

### Debian packages for ROS User

Install the ROS packages with:

```
sudo apt install ros-$ROS_DISTRO-plotjuggler-ros
```
To launch PlotJuggler, use the command:

```
ros2 run plotjuggler plotjuggler
```

ROS plugins are available in a separate repository: https://github.com/PlotJuggler/plotjuggler-ros-plugins

Please take a look at the instructions in that repository if you want to compile PJ and its ROS plugins from source.


## Compile from source

You can find the detailed instructions here: [COMPILE.md](COMPILE.md).

# Sponsorship and commercial support

PlotJuggler required a lot of work to develop and maintain; my goal is to build the most
intuitive and powerful tool to visualize data and timeseries.

If you find PlotJuggler useful, consider donating [PayPal](https://www.paypal.me/facontidavide) or becoming a
[Github Sponsor](https://github.com/sponsors/facontidavide).

If you need to extend any of the functionalities of PlotJuggler to cover a specific
need or to parse your custom data formats, you can receive commercial
support from the main author, [Davide Faconti](mailto:davide.faconti@gmail.com).

# License

PlotJuggler is released under the [Mozilla Public License Version 2.0](LICENSE.md),
which allows users to develop closed-source plugins.

Please note that some third-party dependencies (including Qt) use the
**GNU Lesser General Public License**.

# Star History

[![Star History Chart](https://api.star-history.com/svg?repos=PlotJuggler/PlotJuggler&type=Date)](https://star-history.com/#PlotJuggler/PlotJuggler&Date)

# Contributors

<a href="https://github.com/PlotJuggler/PlotJuggler/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=PlotJuggler/PlotJuggler" />
</a>

