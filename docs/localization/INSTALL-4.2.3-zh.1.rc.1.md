# PlotJuggler 4.2.3-zh.1.rc.1 · 安装与使用

[本版 README](../../README-4.2.3-zh.1.rc.1.md) · [下载与校验](#下载与校验) · [安装与使用](#安装与使用) · [发布说明](RELEASE-4.2.3-zh.1.rc.1.md) · [GitHub 发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3-zh.1.rc.1)

## 版本与来源

| 来源 | Git 标签 | 源码提交 |
| --- | --- | --- |
| 上游正式版 | [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) | [`f4532d08bfac`](https://github.com/PlotJuggler/PlotJuggler/commit/f4532d08bfacf78af5490265890ca76c5f8f5b11) |
| 中文预发布版 | [`v4.2.3-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.3-zh.1.rc.1) | [`779a34c09896`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/779a34c098967d9703b1694663220921384bbb59) |

本仓库的非官方中文预发布版 `4.2.3-zh.1.rc.1` 不设置为 Latest。DEB 包内版本为 `4.2.3~zh.1~rc.1-1`，公开文件名把 `~` 改为 `.`。Windows 离线安装器使用 Qt Installer Framework（IFW）`4.11.1`，组件版本为 `4.2.3.1.0.1`。

## 本版改动

- **实时数据**　在首选项中调节“图像和点云的流式内存上限（MiB）”。所有实时流共用这一额度。暂停实时显示时，播放也会暂停，可拖动时间轴回看。应用会继续接收并缓冲新数据。要停止接收，请停止数据流。
- **多输入脚本**　使用 `join = "hold"` 时，`clock_input` 从 0 开始编号，用于指定时间基准。`max_age` 的单位为秒，0 或正无穷表示不限。只要有一个沿用的样本超龄，整行就不会写入。实时计算先使用最新可用样本，发现迟到样本后再调整等待时间。
- **绘图与日志**　上游修复了图表标签过多时窗口超出屏幕的问题，并修正了部分平台上日志来源和类别的筛选行为。
- **中文界面与插件**　与 `4.2.2+zh.1` 相比，简体中文和繁體中文（台灣）各新增 2 条流式内存设置相关词条，另修订已有译文 15 条，其中简中 3 条、繁中 12 条。两种中文均明确提示暂停显示时仍会接收数据。繁中修订还包括「重新整理衍生標記」「已轉為檔案資料來源」「標準格式」和「顯示游標所在資料點的數值」。保留 CSV、Windows ULog 中文路径修复和独立的 ArduPilot DataFlash BIN 加载器。
- **Windows 安装器**　上游修正了通过 Windows 11 设置卸载的问题。本版仅在 Windows 10 上验证卸载。

本版使用 Qt `6.12.0`、宿主 SDK `1.2.0`。原生插件沿用 `4.2.2+zh.1` 的版本锁，包括 BIN `1.3.0-pj4.rc.1`、CSV `1.0.7` 和 ULog `1.1.2`。

## 下载与校验

本版中文 Linux 包面向 Ubuntu 24.04 x86_64，不支持 Ubuntu 22.04。

| 平台 | 格式 | 下载文件 |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | AppImage | [PlotJuggler-4.2.3-zh.1.rc.1-x86_64-zh-CN.AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/PlotJuggler-4.2.3-zh.1.rc.1-x86_64-zh-CN.AppImage) |
| Ubuntu 24.04 amd64 | DEB | [plotjuggler4_4.2.3.zh.1.rc.1-1_amd64-zh-CN.deb](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/plotjuggler4_4.2.3.zh.1.rc.1-1_amd64-zh-CN.deb) |
| Windows x64 | 便携 ZIP | [PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-portable-zh-CN.zip](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-portable-zh-CN.zip) |
| Windows x64 | 离线安装器 | [PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-zh-CN.exe](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-zh-CN.exe) |

按平台选择一种格式，下载同版 [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.3-zh.1.rc.1/SHA256SUMS.txt) 核对所选文件的 SHA-256。GitHub 自动生成的源码压缩包不含子模块。

公开的四个原包和校验清单均已通过匿名下载逐字节核对。如需单独比对文件大小和 SHA-256，见[四个原包的校验值](RELEASE-4.2.3-zh.1.rc.1.md#下载与校验)。

<details>
<summary>在 Ubuntu 或 Windows 上校验下载文件</summary>

在下载目录中只运行所选文件对应的命令。若结果与清单不符，请重新下载并再次核对。

```bash
sha256sum -- PlotJuggler-4.2.3-zh.1.rc.1-x86_64-zh-CN.AppImage
sha256sum -- plotjuggler4_4.2.3.zh.1.rc.1-1_amd64-zh-CN.deb
```

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-portable-zh-CN.zip'
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.3-zh.1.rc.1-Windows-x64-zh-CN.exe'
```

</details>

## 安装与使用

升级前请备份布局和配置。新配置默认使用简体中文。可在首选项中切换至繁體中文（台灣）或 English，重启后生效。Windows 离线安装器仅提供简体中文和英语。

### Ubuntu 24.04 x86_64

**AppImage** 适合免安装试用。在下载目录执行以下命令。

```bash
chmod +x ./PlotJuggler-4.2.3-zh.1.rc.1-x86_64-zh-CN.AppImage
./PlotJuggler-4.2.3-zh.1.rc.1-x86_64-zh-CN.AppImage
```

缺少 FUSE 时可运行 `APPIMAGE_EXTRACT_AND_RUN=1 ./PlotJuggler-4.2.3-zh.1.rc.1-x86_64-zh-CN.AppImage`。

**DEB** 适合系统安装。本版要求 `libc6 >= 2.39`、`libstdc++6 >= 14`。包内版本为 `4.2.3~zh.1~rc.1-1`。

若只想检查依赖和安装计划，可先运行 `apt -s install ./plotjuggler4_4.2.3.zh.1.rc.1-1_amd64-zh-CN.deb`，这一步不会安装应用。

确认后再执行系统安装。

```bash
sudo apt install ./plotjuggler4_4.2.3.zh.1.rc.1-1_amd64-zh-CN.deb
plotjuggler4
```

### Windows x64

**便携 ZIP** 需要完整解压。打开 `bin\PlotJuggler4.exe` 即可启动。便携包与安装版默认共用用户配置，试用时可在解压目录用 PowerShell 指定[独立配置目录](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/v4.2.3-zh.1.rc.1/docs/localization/ISOLATED_PROFILE.zh-CN.md)。

```powershell
.\bin\PlotJuggler4.exe --profile-dir "$env:LOCALAPPDATA\PlotJuggler-4.2.3-zh.1.rc.1-test"
```

**离线安装器** 未签名，组件版本为 `4.2.3.1.0.1`。请先核对文件校验值，并选择路径仅含 ASCII 字符的独立空目录。若提示目录中已有安装，请先卸载旧版或更换目录。卸载会删除整个安装目录，请勿把日志或布局存放在其中。

### 暂停显示与停止接收

要查看刚才的数据，请暂停实时显示并拖动时间轴。暂停期间新数据会进入缓冲区。恢复显示时，程序会合并缓冲区内保留的数据。如果不希望再接收新数据，请停止相应的数据流。

### 导入与检查日志

1. 打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，展开左侧数据集，拖动数值字段到图表中。
2. 导入 CSV 时核对分隔符和时间列，检查曲线的起止时间、数值范围与单位。
3. 批量导入时，如果多个插件都支持同一文件格式，请先选择所需的加载器。
4. 保存布局后保留原始日志文件，以便下次打开布局时重新加载数据。

## 测试结果

四个原包均通过定向检查。简体中文、繁體中文（台灣）和 English 三种界面下均可启动应用、导入 CSV、ArduPilot BIN 和 PX4 ULog 并显示曲线。

| 验收环境 | 原包与运行方式 | 每包插件加载 | 定向 CTest（顶层） |
| --- | --- | ---: | ---: |
| Ubuntu 24.04 x86_64，Xvfb、Mesa llvmpipe 软件 OpenGL | AppImage 解包运行（`extract-and-run`），DEB 模拟安装后解包运行 | 28/29 | 83/83 |
| Windows 10 22H2 x64 虚拟机 | 便携 ZIP 完整解压，IFW 离线安装器实际安装、运行并卸载 | 27/27 | 81/81 |

Windows 两种格式各通过 11/11 项检查。安装版与便携版的 4,403 个应用文件逐一校验一致。卸载后测试目录、两处快捷方式和本次注册表项均已移除。Ubuntu 下未验证 AppImage 直接挂载或 DEB 系统安装。

两端顶层 CTest 均无跳过。Windows 按平台条件跳过的 7 个内部用例均在 Ubuntu 通过。两端各有 1 个仅供子进程执行的入口在单独运行时跳过，父用例均通过。首次测试异常及复测结果见[发布说明](RELEASE-4.2.3-zh.1.rc.1.md#测试结果)。

## 已知问题与备注

- **Ubuntu 兼容性**　GLIBC 2.35 兼容检查未通过。随包二进制文件引用的最高符号版本为 `GLIBC 2.38` 和 `GLIBCXX 3.4.32`，DEB 要求 `libc6 >= 2.39` 和 `libstdc++6 >= 14`。未在 Ubuntu 22.04 运行，未验证 AppImage 直接挂载、DEB 系统安装或 ROS 2 连接。未加载的 1 个插件为需要外部 ROS 2 环境的订阅插件。
- **Windows 与图形环境**　离线安装器采用无交互方式完成安装，未逐页人工检查向导。未测试 Windows 11 或实体 GPU，图形驱动组合未全面覆盖。
- **BIN 样本提示**　测试日志中有 615 条记录缺少受支持的时间戳，另有 51 字节内容无法识别、损坏或截断。导入器跳过这些数据并保留警告。
- 首选项中的内存上限只约束所有实时流共享的图像、点云等对象。进程总内存还包括其他分配。超过上限时，即使仍在缓冲时长内，也会先丢弃最早的对象。暂停期间，新到数据最多还可额外占用同等大小的内存。
- Windows 离线安装器请选用路径仅含 ASCII 字符的独立空目录。卸载会删除整个安装目录，请将日志和布局保存在其他位置。
- 3.x 的 Qt 5 插件无法直接加载。扩展市场更新可能替换随包插件，部分第三方插件界面仍为英文。
- 本版中文下载包仅面向 Ubuntu 24.04 x86_64 和 Windows x64。上游浏览器版、macOS 和 ARM 发行包不在本版中文包的验证范围内。
