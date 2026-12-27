# PlotJuggler 4.2.2+zh.1 · 安装与使用

[本版 README](../../README-4.2.2+zh.1.md) · [下载与校验](#下载与校验) · [安装与使用](#安装与使用) · [发布说明](RELEASE-4.2.2+zh.1.md) · [GitHub 发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2%2Bzh.1)

## 版本与来源

| 来源 | Git 标签 | 源码提交 |
| --- | --- | --- |
| 上游正式版 | [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) | [`96b58eb16173`](https://github.com/PlotJuggler/PlotJuggler/commit/96b58eb16173d92b4a959553870b2a9cfc40b506) |
| 中文正式版 | [`v4.2.2+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.2%2Bzh.1) | [标签对应的提交](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commits/v4.2.2%2Bzh.1) |

本仓库的非官方中文正式版 `4.2.2+zh.1` 沿用上游 4.2.2 的版本号。`+zh.1` 为汉化构建标识。

## 本版改动

- 图表可显示可见范围或整个序列的统计信息。右侧面板可单独固定 Y 轴上下限，并调整曲线宽度和样式。
- 多个插件都能打开同一格式时，可在批量导入前选择加载器。清空流式数据点与移除所有数据集是两个独立操作。
- 简体中文和繁體中文（台灣）界面新增统计面板、图例、批量导入、数据集操作和扩展市场队列的译文。保留 CSV 与 Windows ULog 中文路径修复及独立的 BIN 加载器。
- 修复日志导入结束时的重复刷新。单文件和多条目加载都在通知图表后报告完成。选择加载器时，已适配插件显示中文名称，保存的插件标识保持不变。
- Windows 图形安装器检测到目录中已有安装时会禁用“下一步”。请先卸载旧版或选择其他空目录。
- 沿用正式版对首选项匿名统计说明链接换行显示的修复。窗口较矮时可向下滚动查看第二条链接。统计开关的默认值和数据发送规则保持不变。

本版使用 Qt `6.12.0` 和宿主 SDK `1.2.0`。两端的插件清单均包含 BIN `1.3.0-pj4.rc.1`、CSV `1.0.7` 和 ULog `1.1.2`。

## 下载与校验

| 平台 | 格式 | 下载文件 |
| --- | --- | --- |
| Ubuntu 22.04 / 24.04 x86_64 | AppImage | [PlotJuggler-4.2.2+zh.1-x86_64-zh-CN.AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2%2Bzh.1/PlotJuggler-4.2.2%2Bzh.1-x86_64-zh-CN.AppImage) |
| Ubuntu 22.04 / 24.04 amd64 | DEB | [plotjuggler4_4.2.2+zh.1-1_amd64-zh-CN.deb](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2%2Bzh.1/plotjuggler4_4.2.2%2Bzh.1-1_amd64-zh-CN.deb) |
| Windows x64 | 便携 ZIP | [PlotJuggler-4.2.2+zh.1-Windows-x64-portable-zh-CN.zip](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2%2Bzh.1/PlotJuggler-4.2.2%2Bzh.1-Windows-x64-portable-zh-CN.zip) |
| Windows x64 | 离线安装器 | [PlotJuggler-4.2.2+zh.1-Windows-x64-zh-CN.exe](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2%2Bzh.1/PlotJuggler-4.2.2%2Bzh.1-Windows-x64-zh-CN.exe) |

按平台选择一种格式，下载 [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2%2Bzh.1/SHA256SUMS.txt) 核对所选文件的 SHA-256。GitHub 自动生成的源码压缩包不含子模块。

<details>
<summary>在 Ubuntu 或 Windows 上校验下载文件</summary>

在下载目录中只运行所选文件对应的命令。若结果与清单不符，请重新下载并再次核对。

```bash
sha256sum -- PlotJuggler-4.2.2+zh.1-x86_64-zh-CN.AppImage
sha256sum -- plotjuggler4_4.2.2+zh.1-1_amd64-zh-CN.deb
```

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.2+zh.1-Windows-x64-portable-zh-CN.zip'
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.2+zh.1-Windows-x64-zh-CN.exe'
```

</details>

## 安装与使用

升级前请备份布局和配置。首次启动默认使用简体中文。可在首选项中切换至繁體中文（台灣）或 English，重启后生效。

### Ubuntu 22.04 / 24.04

**AppImage** 可直接运行。在下载目录执行以下命令。

```bash
chmod +x ./PlotJuggler-4.2.2+zh.1-x86_64-zh-CN.AppImage
./PlotJuggler-4.2.2+zh.1-x86_64-zh-CN.AppImage
```

缺少 FUSE 时可运行 `APPIMAGE_EXTRACT_AND_RUN=1 ./PlotJuggler-4.2.2+zh.1-x86_64-zh-CN.AppImage`。

**DEB** 适合系统安装。包内版本为 `4.2.2+zh.1-1`。

```bash
sudo apt install ./plotjuggler4_4.2.2+zh.1-1_amd64-zh-CN.deb
plotjuggler4
```

### Windows x64

**便携 ZIP** 需要完整解压。打开 `bin\PlotJuggler4.exe` 即可启动。便携包与安装版默认共用用户配置，试用时可在解压目录用 PowerShell 指定[独立配置目录](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/v4.2.2%2Bzh.1/docs/localization/ISOLATED_PROFILE.zh-CN.md)。

```powershell
.\bin\PlotJuggler4.exe --profile-dir "$env:LOCALAPPDATA\PlotJuggler-4.2.2+zh.1-test"
```

**离线安装器** 的组件版本为 `4.2.2.1.1.0`。请先核对文件校验值，并选择路径仅含 ASCII 字符的独立空目录。若提示目录中已有安装，请先卸载旧版或更换目录。卸载会删除整个安装目录，请勿把日志或布局存放在其中。

### 导入与检查日志

1. 打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，展开左侧数据集，拖动数值字段到图表中。
2. 导入 CSV 时核对分隔符和时间列，检查曲线的起止时间、数值范围与单位。
3. 批量导入时，如果多个插件都支持同一文件格式，请先选择所需的加载器。
4. 保存布局后保留原始日志文件，以便下次打开布局时重新加载数据。

## 测试结果

验收范围包括 Ubuntu 的 AppImage、DEB 和 Windows 的便携 ZIP、离线安装器，检查简体中文、繁體中文（台灣）和 English 启动、插件加载以及 CSV、ArduPilot BIN、PX4 ULog 导入。各平台的实测系统、运行方式、通过项和未验证项以[正式发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2%2Bzh.1)为准。

## 已知问题与备注

- Windows 离线安装器（IFW）不支持非 ASCII 安装路径。请使用路径仅含 ASCII 字符的独立空目录，或选择便携 ZIP。
- 移除所有数据集会停止数据流和加载任务，保留空图表和面板。该操作无法撤销，重新加载相同数据也不会自动恢复原图表。操作前请保存布局。
- 字段说明和单位取决于插件提供的元数据。ROS 2 订阅需要另行安装和配置 ROS 2。
- 3.x 的 Qt 5 插件无法直接加载。扩展市场更新可能替换随包插件，部分第三方插件界面仍为英文。
- 本页列出 Ubuntu 和 Windows 的 x86_64 包。其他平台及系统版本的兼容性请查阅正式发布页。
