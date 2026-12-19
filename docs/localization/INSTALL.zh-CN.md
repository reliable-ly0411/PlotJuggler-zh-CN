# PlotJuggler 4.2.2-zh.1.rc.3 · 安装与使用

[项目首页](../../README.md) · [发布说明](RELEASE-4.2.2-zh.1.rc.3.md) · [独立配置目录](ISOLATED_PROFILE.zh-CN.md)

## 版本与来源

上游标签 [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) 对应提交 [`96b58eb16173`](https://github.com/PlotJuggler/PlotJuggler/commit/96b58eb16173d92b4a959553870b2a9cfc40b506)。汉化候选标签 `v4.2.2-zh.1.rc.3`，应用版本 `4.2.2-zh.1.rc.3`。这是非官方中文预发布候选，保留 [正式版 4.1.0+zh.1](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/latest) 的 Latest 状态。

## 本版改动

- 图表可显示可见范围或整个序列的统计信息。右侧面板可单独固定 Y 轴上下限，并调整曲线宽度和样式。
- 多个插件都能打开同一格式时，可在批量导入前选择加载器。清空流式数据点与移除所有数据集是两个独立操作。
- 简体和繁体中文同步覆盖统计面板、图例、批量导入、数据集操作与扩展市场队列。保留 CSV 和 Windows ULog 中文路径修复，以及独立 BIN 加载器。
- 修复日志导入结束时的重复刷新。单文件和多条目加载都在通知图表后报告完成。选择加载器时，已适配插件显示中文名称，保存的插件标识保持不变。
- 更新 MCAP、zstd、LZ4、libpng 和 OpenSSL 依赖锁。浏览器插件另行对齐上游源码，本版分发桌面包。
- Windows 图形安装器检测到目录中已有安装时会禁用“下一步”。请先卸载旧版或选择其他空目录。
- 修正 CSV 加载器测试引用的诊断接口路径，以及 BIN 导入测试查找公共测试头文件的路径。

## 下载与校验

在[本仓库发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases)按完整汉化标签查找附件。下表列出候选包名，实际可下载的文件以发布页附件为准。

| 平台 | 格式 | 文件名 |
| --- | --- | --- |
| Ubuntu 24.04 x86_64 | AppImage | `PlotJuggler-4.2.2-zh.1.rc.3-x86_64-zh-CN.AppImage` |
| Ubuntu 24.04 amd64 | DEB | `plotjuggler4_4.2.2.zh.1.rc.3-1_amd64-zh-CN.deb` |
| Windows x64 | 便携 ZIP | `PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-portable-zh-CN.zip` |
| Windows x64 | 离线安装器 | `PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-zh-CN.exe` |

下载后将文件的 SHA-256 与同一发布页的 `SHA256SUMS.txt` 逐项核对。GitHub 自动生成的源码压缩包不含子模块。

在下载目录执行相应命令。若计算结果与清单不同，请重新下载并再次核对。

```bash
sha256sum -- PlotJuggler-4.2.2-zh.1.rc.3-x86_64-zh-CN.AppImage
sha256sum -- plotjuggler4_4.2.2.zh.1.rc.3-1_amd64-zh-CN.deb
```

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-portable-zh-CN.zip'
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.2-zh.1.rc.3-Windows-x64-zh-CN.exe'
```

## 安装与使用

先备份布局和配置。首次启动默认使用简体中文，可在首选项中切换至繁體中文（台灣）或 English，重启后生效。

- **Ubuntu** 任选一种格式。给 AppImage 添加执行权限后直接打开，或在下载目录执行 `sudo apt install ./plotjuggler4_4.2.2.zh.1.rc.3-1_amd64-zh-CN.deb`，安装后运行 `plotjuggler4`。
- **Windows** 将便携 ZIP 完整解压后运行 `bin\PlotJuggler4.exe`，或用未签名的离线安装器安装到独立空目录。若安装向导提示目录中已有安装，请先卸载旧版或选择其他空目录。卸载会删除整个安装目录。
- **导入日志** 打开 CSV、ArduPilot DataFlash（`.BIN`）或 PX4 ULog（`.ulg`）文件，在左侧展开数据集，拖动数值字段到图表中。

### Ubuntu

```bash
chmod +x ./PlotJuggler-4.2.2-zh.1.rc.3-x86_64-zh-CN.AppImage
./PlotJuggler-4.2.2-zh.1.rc.3-x86_64-zh-CN.AppImage
```

缺少 FUSE 时可改用 `APPIMAGE_EXTRACT_AND_RUN=1 ./PlotJuggler-4.2.2-zh.1.rc.3-x86_64-zh-CN.AppImage`。DEB 包内版本为 `4.2.2~zh.1~rc.3-1`，下载文件名中的点号对应包内版本的波浪号。

### Windows

安装器的组件版本为 `4.2.2.1.0.3`。试用便携包时可用以下命令为本版建立独立配置。便携包与安装版默认共用用户配置。

```powershell
.\bin\PlotJuggler4.exe --profile-dir "$env:LOCALAPPDATA\PlotJuggler-4.2.2-zh.1.rc.3-test"
```

### 检查导入结果

导入 CSV 时先核对分隔符和时间列。加载日志后，检查曲线起止时间、数值范围和单位。保存布局后，保留原始日志文件，便于再次打开布局。

## 测试结果

Qt 6.12.0 源码提取覆盖简体和繁体中文各 2,401 条消息。28 项独立 Qt 测试通过。

Ubuntu 24.04 和 Windows 10 x64 的启动、日志导入及各格式验收结果以本版发布记录为准。未列出实测结果的平台不在验证范围内。

## 已知问题与备注

- 移除所有数据集会停止正在运行的数据流和加载任务，保留空图表和面板。此操作无法撤销，即使重新加载相同数据，原图表也不会自动恢复。
- 内部候选 `4.2.2-zh.1.rc.1` 在导入完成时重复通知，关闭加载器的回归测试发生崩溃。`4.2.2-zh.1.rc.2` 已修复此问题，但两个独立导入测试目标无法直接编译。两版均未打标签或发布。
- Ubuntu 本地构建仅面向 24.04。ROS 2 订阅插件需要另行安装并配置 ROS 2。Windows 安装器未签名。
- 3.x 的 Qt 5 插件不能直接加载。扩展市场更新可能替换随包插件，第三方插件的部分界面可能保留英文。
- 本版不提供 macOS、ARM 或 WebAssembly 中文包。
