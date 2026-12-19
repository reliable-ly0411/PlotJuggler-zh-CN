# PlotJuggler 4.2.1-zh.1.rc.2 · 安装与使用

[本版 README](../../README-4.2.1-zh.1.rc.2.md) · [下载与校验](#下载与校验) · [安装与使用](#安装与使用) · [发布说明](RELEASE-4.2.1-zh.1.rc.2.md) · [GitHub 发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1-zh.1.rc.2)

## 版本与来源

| 来源 | Git 标签 | 源码提交 |
| --- | --- | --- |
| 上游正式版 | [`4.2.1`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) | [`a6889a2ff5c0`](https://github.com/PlotJuggler/PlotJuggler/commit/a6889a2ff5c0c56b3cccb286cb1218a66829496d) |
| 中文预发布 | [`v4.2.1-zh.1.rc.2`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.1-zh.1.rc.2) | [`4654508c1934`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/4654508c1934dd3d56f8345926f736613b6d6e54) |

应用版本为 `4.2.1-zh.1.rc.2`，于 2026-12-19 发布，属于非官方中文预发布版。发布时的正式版为 [4.1.0+zh.1](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.0%2Bzh.1)（Latest）。

## 本版改动

- 改进大日志的加载和索引，修复日志面板的合并、重新加载、回退定位和同名话题显示问题。
- 曲线列表可显示插件提供的字段说明和单位。同时打开布局和数据文件时，应用会复用布局中保存的加载器配置。
- 统一简体中文与繁體中文（台灣）界面中日志面板对“播放位置之后的记录”的提示。继续支持 CSV 中文路径，并保留独立的 BIN 加载器。
- Windows 版的 ULog 加载器 `1.1.2` 支持预览和导入中文目录或中文文件名下的日志，数据格式和插件标识保持不变。Ubuntu 版沿用上游 ULog 插件。

本版使用 Qt `6.12.0` 和宿主 SDK `1.2.0`。Ubuntu 版随包提供 29 个插件，Windows 版提供 27 个。两端均包含 BIN `1.3.0-pj4.rc.1`、CSV `1.0.7` 和 ULog `1.1.2`。

## 下载与校验

| 平台 | 格式 | 下载文件 |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | AppImage | [PlotJuggler-4.2.1-zh.1.rc.2-x86_64-zh-CN.AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1-zh.1.rc.2/PlotJuggler-4.2.1-zh.1.rc.2-x86_64-zh-CN.AppImage) |
| Ubuntu 24.04 amd64 | DEB | [plotjuggler4_4.2.1.zh.1.rc.2-1_amd64-zh-CN.deb](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1-zh.1.rc.2/plotjuggler4_4.2.1.zh.1.rc.2-1_amd64-zh-CN.deb) |
| Windows x64 | 便携 ZIP | [PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-portable-zh-CN.zip](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1-zh.1.rc.2/PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-portable-zh-CN.zip) |
| Windows x64 | 离线安装器 | [PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-zh-CN.exe](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1-zh.1.rc.2/PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-zh-CN.exe) |

按平台选择一种格式，下载 [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.1-zh.1.rc.2/SHA256SUMS.txt) 核对所选文件的 SHA-256。GitHub 自动生成的源码压缩包不含子模块。

<details>
<summary>查看四个安装包的字节数与 SHA-256</summary>

| 格式 | 字节数 | SHA-256 |
| --- | --- | --- |
| AppImage | 166,816,248 | `31fb611e8f3fb471980c23c801e23640d23a24c38d5872291a8046669f4ed5ee` |
| DEB | 127,430,960 | `51c45ba431dde2da78ad49be167d93b9a7a3a82a3411fd9c8c33b4a6d5cb574f` |
| 便携 ZIP | 137,634,564 | `f3a463a077e7c42a0a8bb60190e717f6b26864745c17f882a65e0a32748de3c4` |
| 离线安装器 | 123,763,026 | `0503e65090316d9692c9cbb1c2c431615f0e93598a6d3b2c9d20bdd5cfcd1537` |

</details>

<details>
<summary>在 Ubuntu 或 Windows 上校验下载文件</summary>

在下载目录中只运行所选文件对应的命令。若结果与清单不符，请重新下载并再次核对。

```bash
sha256sum -- PlotJuggler-4.2.1-zh.1.rc.2-x86_64-zh-CN.AppImage
sha256sum -- plotjuggler4_4.2.1.zh.1.rc.2-1_amd64-zh-CN.deb
```

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-portable-zh-CN.zip'
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-zh-CN.exe'
```

</details>

## 安装与使用

升级前请备份布局和配置。首次启动默认使用简体中文。可在首选项中切换至繁體中文（台灣）或 English，重启后生效。

### Ubuntu 24.04

**AppImage** 可直接运行。在下载目录执行以下命令。

```bash
chmod +x ./PlotJuggler-4.2.1-zh.1.rc.2-x86_64-zh-CN.AppImage
./PlotJuggler-4.2.1-zh.1.rc.2-x86_64-zh-CN.AppImage
```

缺少 FUSE 时可运行 `APPIMAGE_EXTRACT_AND_RUN=1 ./PlotJuggler-4.2.1-zh.1.rc.2-x86_64-zh-CN.AppImage`。

**DEB** 适合系统安装。包内版本为 `4.2.1~zh.1~rc.2-1`，下载文件名中的点号对应包内版本的波浪号。

```bash
sudo apt install ./plotjuggler4_4.2.1.zh.1.rc.2-1_amd64-zh-CN.deb
plotjuggler4
```

### Windows x64

**便携 ZIP** 需要完整解压。打开 `bin\PlotJuggler4.exe` 即可启动。便携包与安装版默认共用用户配置，试用时可在解压目录用 PowerShell 指定[独立配置目录](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/v4.2.1-zh.1.rc.2/docs/localization/ISOLATED_PROFILE.zh-CN.md)。

```powershell
.\bin\PlotJuggler4.exe --profile-dir "$env:LOCALAPPDATA\PlotJuggler-4.2.1-zh.1.rc.2-test"
```

**离线安装器** 的组件版本为 `4.2.1.1.0.2`。安装器未签名，请先核对文件校验值，并选择独立的空目录。卸载会删除整个安装目录，请勿把日志或布局存放在其中。

### 导入与检查日志

1. 打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，展开左侧数据集，拖动数值字段到图表中。
2. 导入 CSV 时核对分隔符和时间列，检查曲线的起止时间、数值范围与单位。
3. 保存布局后保留原始日志文件，以便下次打开布局时重新加载数据。

## 测试结果

简体中文与繁體中文（台灣）各覆盖 2,358 条 Qt 可提取消息。28 项独立 Qt 测试通过。BIN 解析器从公开样例读出 1,940 条数值序列、444,443 个样本。

本版分别在 Ubuntu 24.04 宿主机和 Windows 10 x64 虚拟机上本地构建。四种包均以简体中文、繁體中文（台灣）和 English 启动，检查内嵌版本、Python 后端、插件加载和日志曲线。

| 实测平台 | 格式 | 运行方式 | 启动与 CSV、BIN、ULog 导入 | 已加载插件 |
| --- | --- | --- | --- | --- |
| Ubuntu 24.04 | AppImage | 解压原包后运行 | 通过 | 28/29 |
| Ubuntu 24.04 | DEB | 检查依赖、模拟安装并解包运行 | 通过 | 28/29 |
| Windows 10 x64 | 便携 ZIP | 完整解压后运行 | 通过 | 27/27 |
| Windows 10 x64 | 离线安装器 | 提取原包中的程序后运行 | 通过 | 27/27 |

Ubuntu 测试环境缺少 ROS 2，未验证订阅功能。未在系统中实际安装 DEB，未验证 Windows 安装向导和卸载流程。

## 已知问题与备注

- 曲线列表中的字段说明和单位来自插件提供的元数据。旧插件可能不显示这些信息。
- Ubuntu 包面向 24.04，所需最高符号版本为 GLIBC 2.38 和 GLIBCXX 3.4.32，不支持 Ubuntu 22.04。使用订阅插件须另行安装并配置 ROS 2。
- Windows 离线安装器未签名。本版不提供 macOS、ARM 或 WebAssembly 中文包。
- 3.x 的 Qt 5 插件无法直接加载。扩展市场更新可能替换随包插件，部分第三方插件界面仍为英文。
- 内部候选 `4.2.1-zh.1.rc.1` 在 Windows 上无法打开中文路径的 ULog 文件，未打标签或发布。
