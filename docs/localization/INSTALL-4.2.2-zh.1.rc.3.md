# PlotJuggler 4.2.2-zh.1.rc.3 · 安装与使用

[本版 README](../../README-4.2.2-zh.1.rc.3.md) · [下载与校验](#下载与校验) · [安装与使用](#安装与使用) · [发布说明](RELEASE-4.2.2-zh.1.rc.3.md) · [GitHub 发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2-zh.1.rc.3)

## 版本与来源

| 来源 | Git 标签 | 源码提交 |
| --- | --- | --- |
| 上游正式版 | [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) | [`96b58eb16173`](https://github.com/PlotJuggler/PlotJuggler/commit/96b58eb16173d92b4a959553870b2a9cfc40b506) |
| 中文预发布 | [`v4.2.2-zh.1.rc.3`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/tree/v4.2.2-zh.1.rc.3) | [`c99ef9afdaac`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/c99ef9afdaac698666eaba1892ad09a4d548ffc8) |

应用版本为 `4.2.2-zh.1.rc.3`，于 2026-12-19 发布，属于非官方中文预发布版。发布时的正式版为 [4.1.0+zh.1](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.0%2Bzh.1)（Latest）。

## 本版改动

- 图表可显示当前可见范围或整个序列的统计信息。右侧面板支持分别固定 Y 轴上下限、调整线宽和曲线样式。
- 多个加载器支持同一种格式时，可在批量导入前选择加载器。清空流式数据点与移除所有数据集是两个独立操作。
- 简体中文与繁體中文（台灣）覆盖统计面板、图例、批量导入、数据集操作和扩展市场队列。保留 CSV 和 Windows ULog 中文路径修复及独立的 BIN 加载器。
- 修复导入结束时的重复刷新。单文件和多条目导入均在通知图表后报告完成。已适配的加载器显示中文名称，保存的插件标识保持不变。
- 更新 MCAP、zstd、LZ4、libpng 和 OpenSSL 的依赖锁，浏览器插件源码与上游对齐。本版只提供桌面包。
- Windows 离线安装器发现目录内已有安装时会禁用“下一步”。请先卸载旧版或选择其他空目录。
- 修正 CSV 加载器测试引用的诊断接口路径和 BIN 导入测试查找公共头文件的路径。

本版使用 Qt `6.12.0` 和宿主 SDK `1.2.0`。Ubuntu 版随包提供 29 个插件，Windows 版提供 27 个。两端均包含 BIN `1.3.0-pj4.rc.1`、CSV `1.0.7` 和 ULog `1.1.2`。

## 下载与校验

| 平台 | 格式 | 下载文件 |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | AppImage | [PlotJuggler-4.2.2-zh.1.rc.3-x86_64-zh-CN.AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2-zh.1.rc.3/PlotJuggler-4.2.2-zh.1.rc.3-x86_64-zh-CN.AppImage) |
| Ubuntu 24.04 amd64 | DEB | [plotjuggler4_4.2.2.zh.1.rc.3-1_amd64-zh-CN.deb](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2-zh.1.rc.3/plotjuggler4_4.2.2.zh.1.rc.3-1_amd64-zh-CN.deb) |
| Windows x64 | 便携 ZIP | [PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-portable-zh-CN.zip](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2-zh.1.rc.3/PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-portable-zh-CN.zip) |
| Windows x64 | 离线安装器 | [PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-zh-CN.exe](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2-zh.1.rc.3/PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-zh-CN.exe) |

按平台选择一种格式，下载 [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.2-zh.1.rc.3/SHA256SUMS.txt) 核对所选文件的 SHA-256。GitHub 自动生成的源码压缩包不含子模块。

<details>
<summary>查看四个安装包的字节数与 SHA-256</summary>

| 格式 | 字节数 | SHA-256 |
| --- | --- | --- |
| AppImage | 167,131,640 | `1f75b259934e85128a78c9d608f440f9ccbc3b363bc326445cc5bc198d413011` |
| DEB | 127,780,464 | `077fcafa91e80741a3a4752f06b32ffb044cbb11dd62f8386226acda02179736` |
| 便携 ZIP | 137,882,816 | `4815c07f21f0087c56dd12015c94c45a24f61325bee86dc171721e34e8627dcf` |
| 离线安装器 | 123,899,816 | `884aebfd02288cf8540dd1ec7c84a7070ecfbdfff23c71962c0b8f6a3c2db399` |

</details>

<details>
<summary>在 Ubuntu 或 Windows 上校验下载文件</summary>

在下载目录中只运行所选文件对应的命令。若结果与清单不符，请重新下载并再次核对。

```bash
sha256sum -- PlotJuggler-4.2.2-zh.1.rc.3-x86_64-zh-CN.AppImage
sha256sum -- plotjuggler4_4.2.2.zh.1.rc.3-1_amd64-zh-CN.deb
```

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-portable-zh-CN.zip'
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-zh-CN.exe'
```

</details>

## 安装与使用

升级前请备份布局和配置。首次启动默认使用简体中文。可在首选项中切换至繁體中文（台灣）或 English，重启后生效。

### Ubuntu 24.04

**AppImage** 可直接运行。在下载目录执行以下命令。

```bash
chmod +x ./PlotJuggler-4.2.2-zh.1.rc.3-x86_64-zh-CN.AppImage
./PlotJuggler-4.2.2-zh.1.rc.3-x86_64-zh-CN.AppImage
```

缺少 FUSE 时可运行 `APPIMAGE_EXTRACT_AND_RUN=1 ./PlotJuggler-4.2.2-zh.1.rc.3-x86_64-zh-CN.AppImage`。

**DEB** 适合系统安装。包内版本为 `4.2.2~zh.1~rc.3-1`，下载文件名中的点号对应包内版本的波浪号。

```bash
sudo apt install ./plotjuggler4_4.2.2.zh.1.rc.3-1_amd64-zh-CN.deb
plotjuggler4
```

### Windows x64

**便携 ZIP** 需要完整解压。打开 `bin\PlotJuggler4.exe` 即可启动。便携包与安装版默认共用用户配置，试用时可在解压目录用 PowerShell 指定[独立配置目录](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/v4.2.2-zh.1.rc.3/docs/localization/ISOLATED_PROFILE.zh-CN.md)。

```powershell
.\bin\PlotJuggler4.exe --profile-dir "$env:LOCALAPPDATA\PlotJuggler-4.2.2-zh.1.rc.3-test"
```

**离线安装器** 的组件版本为 `4.2.2.1.0.3`。安装器未签名，请先核对文件校验值，并选择独立的空目录。若“下一步”不可用，请先卸载旧版或选择其他空目录。卸载会删除整个安装目录，请勿把日志或布局存放在其中。

### 导入与检查日志

1. 打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，展开左侧数据集，拖动数值字段到图表中。
2. 导入 CSV 时核对分隔符和时间列，检查曲线的起止时间、数值范围与单位。
3. 保存布局后保留原始日志文件，以便下次打开布局时重新加载数据。

## 测试结果

简体中文与繁體中文（台灣）各覆盖 2,401 条 Qt 可提取消息。28 项独立 Qt 测试通过。

本版分别在 Ubuntu 24.04 宿主机和 Windows 10 x64 虚拟机上本地构建。四种包均以简体中文、繁體中文（台灣）和 English 启动，检查内嵌版本、Python 后端、插件加载和日志曲线。

| 实测平台 | 格式 | 运行方式 | 启动与 CSV、BIN、ULog 导入 | 已加载插件 |
| --- | --- | --- | --- | --- |
| Ubuntu 24.04 | AppImage | 解压原包后运行 | 通过 | 28/29 |
| Ubuntu 24.04 | DEB | 检查依赖、模拟安装并解包运行 | 通过 | 28/29 |
| Windows 10 x64 | 便携 ZIP | 完整解压后运行 | 通过 | 27/27 |
| Windows 10 x64 | 离线安装器 | 提取原包中的程序后运行 | 通过 | 27/27 |

Ubuntu 测试环境缺少 ROS 2，未验证订阅功能。未在系统中实际安装 DEB，未验证 Windows 安装向导和卸载流程。

## 已知问题与备注

- 移除所有数据集会停止运行中的数据流和加载任务，只保留空图表和面板。此操作无法撤销，重新加载相同数据也不会自动恢复原图表。
- Ubuntu 包面向 24.04，所需最高符号版本为 GLIBC 2.38 和 GLIBCXX 3.4.32，不支持 Ubuntu 22.04。使用订阅插件须另行安装并配置 ROS 2。
- Windows 离线安装器未签名。本版不提供 macOS、ARM 或 WebAssembly 中文包。
- 3.x 的 Qt 5 插件无法直接加载。扩展市场更新可能替换随包插件，部分第三方插件界面仍为英文。
- 内部候选 `4.2.2-zh.1.rc.1` 在导入完成时重复通知，关闭加载器的回归测试发生崩溃。`4.2.2-zh.1.rc.2` 修复了此问题，但两个独立导入测试目标无法直接编译。两版均未打标签或发布。
