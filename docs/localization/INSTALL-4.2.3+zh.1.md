# PlotJuggler 4.2.3+zh.1 · 安装与使用

[本版 README](../../README-4.2.3+zh.1.md) · [下载与校验](#下载与校验) · [安装与使用](#安装与使用) · [发布说明](RELEASE-4.2.3+zh.1.md) · [GitHub 发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3%2Bzh.1)

## 版本与来源

| 来源 | Git 标签 | 源码提交 |
| --- | --- | --- |
| 上游正式版 | [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) | [`f4532d08bfac`](https://github.com/PlotJuggler/PlotJuggler/commit/f4532d08bfacf78af5490265890ca76c5f8f5b11) |
| 中文正式版 | [`v4.2.3+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.3%2Bzh.1) | [标签对应的提交](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commits/v4.2.3%2Bzh.1) |

本版沿用上游 `4.2.3` 的版本号，`+zh.1` 为汉化构建标识。DEB 包内版本为 `4.2.3+zh.1-1`，Windows 离线安装器的构建目标为 Qt Installer Framework（IFW）`4.11.1`，组件版本为 `4.2.3.1.1.0`。

正式版以内部修复候选 `4.2.3-zh.1.rc.2`（提交 `dbd8b2c53b9ec4a1e833cdde7fe799eaef73dcbe`）为基础。原预发布版为 [`v4.2.3-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3-zh.1.rc.1)，对应提交 [`779a34c09896`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/779a34c098967d9703b1694663220921384bbb59)。正式版源码以正式标签为准。

## 本版改动

- **外观设置**　首选项“外观”页的“无边框窗口”和“启动时检查更新”两行已调整布局，修复了文字裁切问题。升级后无需重新设置这两个开关。
- **实时数据**　在首选项中调节“图像和点云的流式内存上限（MiB）”。所有实时流共用这一额度。暂停实时显示时，播放也会暂停，可拖动时间轴回看。应用会继续接收并缓冲新数据。要停止接收，请停止数据流。
- **多输入脚本**　使用 `join = "hold"` 时，`clock_input` 从 0 开始编号，用于指定时间基准。`max_age` 的单位为秒，0 或正无穷表示不限。只要有一个沿用的样本超龄，整行就不会写入。实时计算先使用最新可用样本，发现迟到样本后再调整等待时间。
- **绘图与日志**　上游修复了图表标签过多时窗口超出屏幕的问题，并修正了部分平台上日志来源和类别的筛选行为。
- **中文界面与插件**　与 `4.2.2+zh.1` 相比，简体中文和繁體中文（台灣）各新增 2 条流式内存设置相关词条，另修订已有译文 15 条，其中简中 3 条、繁中 12 条。两种中文均明确提示暂停显示时仍会接收数据。繁中修订还包括「重新整理衍生標記」「已轉為檔案資料來源」「標準格式」和「顯示游標所在資料點的數值」。保留 CSV、Windows ULog 中文路径修复和独立的 ArduPilot DataFlash BIN 加载器。
- **Windows 安装器**　上游修正了通过 Windows 11 设置卸载的问题。有关 Windows 11 设置中卸载功能的验证情况，请参阅[正式发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3%2Bzh.1)。

本版使用 Qt `6.12.0`、宿主 SDK `1.2.0`。原生插件沿用 `4.2.2+zh.1` 的版本锁，包括 BIN `1.3.0-pj4.rc.1`、CSV `1.0.7` 和 ULog `1.1.2`。

## 下载与校验

本版中文 Linux 包面向 Ubuntu 24.04 x86_64，不支持 Ubuntu 22.04。

| 平台 | 格式 | 下载文件 |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | AppImage | [PlotJuggler-4.2.3+zh.1-x86_64-zh-CN.AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3%2Bzh.1/PlotJuggler-4.2.3%2Bzh.1-x86_64-zh-CN.AppImage) |
| Ubuntu 24.04 amd64 | DEB | [plotjuggler4_4.2.3+zh.1-1_amd64-zh-CN.deb](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3%2Bzh.1/plotjuggler4_4.2.3%2Bzh.1-1_amd64-zh-CN.deb) |
| Windows x64 | 便携 ZIP | [PlotJuggler-4.2.3+zh.1-Windows-x64-portable-zh-CN.zip](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3%2Bzh.1/PlotJuggler-4.2.3%2Bzh.1-Windows-x64-portable-zh-CN.zip) |
| Windows x64 | 离线安装器 | [PlotJuggler-4.2.3+zh.1-Windows-x64-zh-CN.exe](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3%2Bzh.1/PlotJuggler-4.2.3%2Bzh.1-Windows-x64-zh-CN.exe) |

按平台选择一种格式，下载同版 [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3%2Bzh.1/SHA256SUMS.txt) 核对所选文件的 SHA-256。GitHub 自动生成的源码压缩包不含子模块。

下载链接在发布后生效。请以对应发布页列出的系统版本、测试结果和附件为准。

<details>
<summary>在 Ubuntu 或 Windows 上校验下载文件</summary>

在下载目录中只运行所选文件对应的命令。若结果与清单不符，请重新下载并再次核对。

```bash
sha256sum -- PlotJuggler-4.2.3+zh.1-x86_64-zh-CN.AppImage
sha256sum -- plotjuggler4_4.2.3+zh.1-1_amd64-zh-CN.deb
```

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.3+zh.1-Windows-x64-portable-zh-CN.zip'
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.3+zh.1-Windows-x64-zh-CN.exe'
```

</details>

## 安装与使用

升级前请备份布局和配置。新配置默认使用简体中文。可在首选项中切换至繁體中文（台灣）或 English，重启后生效。Windows 离线安装器仅提供简体中文和英语。

### Ubuntu 24.04 x86_64

**AppImage** 适合免安装试用。在下载目录执行以下命令。

```bash
chmod +x ./PlotJuggler-4.2.3+zh.1-x86_64-zh-CN.AppImage
./PlotJuggler-4.2.3+zh.1-x86_64-zh-CN.AppImage
```

缺少 FUSE 时可运行 `APPIMAGE_EXTRACT_AND_RUN=1 ./PlotJuggler-4.2.3+zh.1-x86_64-zh-CN.AppImage`。

**DEB** 适合系统安装。请先在本版发布页确认支持的 Ubuntu 版本。包内版本为 `4.2.3+zh.1-1`。

```bash
sudo apt install ./plotjuggler4_4.2.3+zh.1-1_amd64-zh-CN.deb
plotjuggler4
```

若只想检查依赖和安装计划，可先运行 `apt -s install ./plotjuggler4_4.2.3+zh.1-1_amd64-zh-CN.deb`，这一步不会安装应用。

### Windows x64

**便携 ZIP** 需要完整解压。打开 `bin\PlotJuggler4.exe` 即可启动。便携包与安装版默认共用用户配置，试用时可在解压目录用 PowerShell 指定[独立配置目录](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/v4.2.3%2Bzh.1/docs/localization/ISOLATED_PROFILE.zh-CN.md)。

```powershell
.\bin\PlotJuggler4.exe --profile-dir "$env:LOCALAPPDATA\PlotJuggler-4.2.3+zh.1-test"
```

**离线安装器** 的组件版本为 `4.2.3.1.1.0`。请先核对文件校验值，并选择路径仅含 ASCII 字符的独立空目录。若提示目录中已有安装，请先卸载旧版或更换目录。卸载会删除整个安装目录，请勿把日志或布局存放在其中。

### 暂停显示与停止接收

要查看刚才的数据，请暂停实时显示并拖动时间轴。暂停期间新数据会进入缓冲区。恢复显示时，程序会合并缓冲区内保留的数据。如果不希望再接收新数据，请停止相应的数据流。

### 导入与检查日志

1. 打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，展开左侧数据集，拖动数值字段到图表中。
2. 导入 CSV 时核对分隔符和时间列，检查曲线的起止时间、数值范围与单位。
3. 批量导入时，如果多个插件都支持同一文件格式，请先选择所需的加载器。
4. 保存布局后保留原始日志文件，以便下次打开布局时重新加载数据。

## 测试结果

验收范围包括 Ubuntu 的 AppImage、DEB 和 Windows 的便携 ZIP、离线安装器，检查简体中文、繁體中文（台灣）和 English 启动、插件加载以及 CSV、ArduPilot BIN、PX4 ULog 导入与曲线显示。首选项“外观”页的专项检查涵盖四种窗口尺寸（默认、最小、760×600、980×740）下的文字布局、两项开关的点击操作，以及保存后重新打开首选项时的开关状态。各平台的实测系统、运行方式、完整结果、限制和未验证项见[正式发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3%2Bzh.1)。

## 已知问题与备注

- 首选项中的内存上限只约束所有实时流共享的图像、点云等对象。进程总内存还包括其他分配。超过上限时，即使仍在缓冲时长内，也会先丢弃最早的对象。暂停期间，新到数据最多还可额外占用同等大小的内存。
- Windows 离线安装器请选用路径仅含 ASCII 字符的独立空目录。卸载会删除整个安装目录，请将日志和布局保存在其他位置。
- 3.x 的 Qt 5 插件无法直接加载。扩展市场更新可能替换随包插件，部分第三方插件界面仍为英文。ROS 2 订阅需要另行安装和配置 ROS 2。
- 本版中文下载包仅面向 Ubuntu 24.04 x86_64 和 Windows x64。上游浏览器版、macOS 和 ARM 发行包不在本版中文包的验证范围内。
