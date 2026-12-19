# PlotJuggler 4.2.1-zh.1.rc.2 · 安装与使用

[项目首页](../../README.md) · [发布说明](RELEASE-4.2.1-zh.1.rc.2.md) · [独立配置目录](ISOLATED_PROFILE.zh-CN.md)

## 版本与来源

上游标签 [`4.2.1`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) 对应提交 [`a6889a2ff5c0`](https://github.com/PlotJuggler/PlotJuggler/commit/a6889a2ff5c0c56b3cccb286cb1218a66829496d)。汉化候选标签 `v4.2.1-zh.1.rc.2`，应用版本 `4.2.1-zh.1.rc.2`。这是非官方中文预发布候选，保留 [正式版 4.1.0+zh.1](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/latest) 的 Latest 状态。

## 本版改动

- 上游改进了大日志的载入和索引，修复了日志面板合并、重载、回退定位以及同名话题显示问题。
- 曲线列表可显示插件提供的字段说明与单位。同时指定数据文件与布局时，应用会复用布局中的加载器配置。
- 简体和繁体中文统一了日志面板中“播放位置之后的记录”的提示。保留 CSV 中文路径修复与独立 BIN 加载器。
- Windows 的 ULog Loader 1.1.2 现在能预览和导入中文目录、中文文件名下的日志。修复沿用原始数据格式和插件标识。Ubuntu 继续使用上游 ULog 插件。

## 下载与校验

在[本仓库发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases)按完整汉化标签查找附件。下表列出候选包名，实际可下载的文件以发布页附件为准。

| 平台 | 格式 | 文件名 |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | AppImage | `PlotJuggler-4.2.1-zh.1.rc.2-x86_64-zh-CN.AppImage` |
| Ubuntu 24.04 amd64 | DEB | `plotjuggler4_4.2.1.zh.1.rc.2-1_amd64-zh-CN.deb` |
| Windows x64 | 便携 ZIP | `PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-portable-zh-CN.zip` |
| Windows x64 | 离线安装器 | `PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-zh-CN.exe` |

下载后将文件的 SHA-256 与同一发布页的 `SHA256SUMS.txt` 逐项核对。GitHub 自动生成的源码压缩包不含子模块。

在下载目录执行相应命令。若计算结果与清单不同，请重新下载并再次核对。

```bash
sha256sum -- PlotJuggler-4.2.1-zh.1.rc.2-x86_64-zh-CN.AppImage
sha256sum -- plotjuggler4_4.2.1.zh.1.rc.2-1_amd64-zh-CN.deb
```

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-portable-zh-CN.zip'
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.1-zh.1.rc.2-Windows-x64-zh-CN.exe'
```

## 安装与使用

先备份布局和配置。首次启动默认使用简体中文，可在首选项中切换至繁體中文（台灣）或 English，重启后生效。

- **Ubuntu** 任选一种格式。给 AppImage 添加执行权限后直接打开，或在下载目录执行 `sudo apt install ./plotjuggler4_4.2.1.zh.1.rc.2-1_amd64-zh-CN.deb`，安装后运行 `plotjuggler4`。
- **Windows** 将便携 ZIP 完整解压后运行 `bin\PlotJuggler4.exe`，或用未签名的离线安装器安装到独立空目录。卸载会删除整个安装目录。
- **导入日志** 打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，在左侧展开数据集，拖动数值字段到图表中。

### Ubuntu

```bash
chmod +x ./PlotJuggler-4.2.1-zh.1.rc.2-x86_64-zh-CN.AppImage
./PlotJuggler-4.2.1-zh.1.rc.2-x86_64-zh-CN.AppImage
```

缺少 FUSE 时可改用 `APPIMAGE_EXTRACT_AND_RUN=1 ./PlotJuggler-4.2.1-zh.1.rc.2-x86_64-zh-CN.AppImage`。DEB 包内版本为 `4.2.1~zh.1~rc.2-1`，下载文件名中的点号对应包内版本的波浪号。

### Windows

安装器的组件版本为 `4.2.1.1.0.2`。试用便携包时可用以下命令为本版建立独立配置。便携包与安装版默认共用用户配置。

```powershell
.\bin\PlotJuggler4.exe --profile-dir "$env:LOCALAPPDATA\PlotJuggler-4.2.1-zh.1.rc.2-test"
```

### 检查导入结果

导入 CSV 时先核对分隔符和时间列。加载日志后，检查曲线起止时间、数值范围和单位。保存布局后，保留原始日志文件，便于再次打开布局。

## 测试结果

Qt 6.12.0 源码提取覆盖简体和繁体中文各 2,358 条消息。28 项独立 Qt 测试通过。BIN 解析器在公开样例中读出 1,940 条数值序列、444,443 个样本。

Ubuntu 24.04 和 Windows 10 x64 的启动、日志导入及各格式验收结果以本版发布记录为准。未列出实测结果的平台不在验证范围内。

## 已知问题与备注

- 曲线列表中的说明与单位取决于插件提供的元数据。旧插件可能不显示这些字段。 早期候选 `4.2.1-zh.1.rc.1` 在 Windows 打不开中文路径的 ULog，未打标签或发布。
- Ubuntu 本地构建仅面向 24.04。ROS 2 订阅插件需要另行安装并配置 ROS 2。Windows 安装器未签名。
- 3.x 的 Qt 5 插件不能直接加载。扩展市场更新可能替换随包插件，第三方插件的部分界面可能保留英文。
- 本版不提供 macOS、ARM 或 WebAssembly 中文包。
