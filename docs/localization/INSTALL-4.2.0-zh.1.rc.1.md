# PlotJuggler 4.2.0-zh.1.rc.1 · 安装与使用

**历史版本安装指南**　以下文件和命令仅适用于 中文预发布版 `4.2.0-zh.1.rc.1`。先备份布局、配置和插件，再选择一种安装包。

[本版 README](../../README-4.2.0-zh.1.rc.1.md) · [发布说明](RELEASE-4.2.0-zh.1.rc.1.md) · [原发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.0-zh.1.rc.1)

## 版本与来源

上游正式标签 [`4.2.0`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.0)，对应提交 [`bca28a7aadca`](https://github.com/PlotJuggler/PlotJuggler/commit/bca28a7aadca75beed138bb3c2cc27184a65fea4)。汉化标签 [`v4.2.0-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.0-zh.1.rc.1)，源码 [`9cd0c9bd7d91`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/9cd0c9bd7d91dfd7a771c31b62df49eb72ada2c2)。

DEB 包内版本为 `4.2.0~zh.1~rc.1-1`，Windows 离线安装器（IFW）组件版本为 `4.2.0.1.0.1`。DEB 公开文件名将包内版本的 `~` 映射为 `.`。

## 本版改动

本版对齐上游正式 4.2.0，提供内置日志面板、文字类型派生序列和多数据集布局。需要用外部客户端操作图表时，可查看上游的 MCP 接入说明。

Qt `6.12.0`，宿主 SDK `1.1.0`。独立 BIN 插件 `1.3.0-pj4.rc.1` 固定在 [`bda116185139`](https://github.com/reliable-ly0411/plotjuggler-apbin-plugins/commit/bda1161851395ba3c7499546fdabb4269ffc8ff2)。

## 下载与校验

| 平台 | 格式 | 下载文件 |
| --- | --- | --- |
| Ubuntu x86_64 | AppImage | [PlotJuggler-4.2.0-zh.1.rc.1-x86_64-zh-CN.AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.0-zh.1.rc.1/PlotJuggler-4.2.0-zh.1.rc.1-x86_64-zh-CN.AppImage) |
| Ubuntu amd64 | DEB | [plotjuggler4_4.2.0.zh.1.rc.1-1_amd64-zh-CN.deb](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.0-zh.1.rc.1/plotjuggler4_4.2.0.zh.1.rc.1-1_amd64-zh-CN.deb) |
| Windows x64 | 便携 ZIP | [PlotJuggler-4.2.0-zh.1.rc.1-Windows-x64-portable-zh-CN.zip](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.0-zh.1.rc.1/PlotJuggler-4.2.0-zh.1.rc.1-Windows-x64-portable-zh-CN.zip) |
| Windows x64 | 离线安装器 | [PlotJuggler-4.2.0-zh.1.rc.1-Windows-x64-zh-CN.exe](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.0-zh.1.rc.1/PlotJuggler-4.2.0-zh.1.rc.1-Windows-x64-zh-CN.exe) |

校验清单为 [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.2.0-zh.1.rc.1/SHA256SUMS.txt)。下列大小和 SHA-256 来自当时的发布记录，整理时未重新下载或计算原包哈希。

<details>
<summary>四个原包的历史校验值</summary>

| 文件 | 字节数 | SHA-256 |
| --- | ---: | --- |
| `PlotJuggler-4.2.0-zh.1.rc.1-x86_64-zh-CN.AppImage` | 179,997,176 | `03a235c665fbb4d9102491f10e347badb22501220ae08449d7c30664292d6407` |
| `plotjuggler4_4.2.0.zh.1.rc.1-1_amd64-zh-CN.deb` | 137,923,916 | `98648c5a3ed041f46829948261c5bf7413fb31b7a2d0335d2f457a5c519a90f1` |
| `PlotJuggler-4.2.0-zh.1.rc.1-Windows-x64-portable-zh-CN.zip` | 162,559,769 | `2b83063255dde6df14a5193d052a16718a6cc3357f5f3b663e6482250290beab` |
| `PlotJuggler-4.2.0-zh.1.rc.1-Windows-x64-zh-CN.exe` | 147,766,446 | `5cb0917d2cf7c72cfd7ca39ed20429eedc0bf7c9388eee9f819686568e137a93` |

</details>

在下载目录中执行所选文件对应的命令。将输出与清单内同名文件的 SHA-256 比较，忽略字母大小写。若不一致，请停止安装，核对版本和文件名后重新下载。

```bash
sha256sum -- 'PlotJuggler-4.2.0-zh.1.rc.1-x86_64-zh-CN.AppImage'
sha256sum -- 'plotjuggler4_4.2.0.zh.1.rc.1-1_amd64-zh-CN.deb'
```

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.0-zh.1.rc.1-Windows-x64-portable-zh-CN.zip'
Get-FileHash -Algorithm SHA256 -LiteralPath '.\PlotJuggler-4.2.0-zh.1.rc.1-Windows-x64-zh-CN.exe'
```

## 安装与使用

请核对文件名中的 `rc.1`。第二个候选沿用相同的上游版本号，但附件和校验值不同。

### Ubuntu

**AppImage** 适合免安装试用。给文件添加执行权限后运行。

```bash
chmod +x './PlotJuggler-4.2.0-zh.1.rc.1-x86_64-zh-CN.AppImage'
'./PlotJuggler-4.2.0-zh.1.rc.1-x86_64-zh-CN.AppImage'
```

**DEB** 适合系统安装。确认依赖和安装计划后再继续。

```bash
sudo apt install './plotjuggler4_4.2.0.zh.1.rc.1-1_amd64-zh-CN.deb'
plotjuggler4
```

### Windows x64

**便携 ZIP** 请完整解压，保留 `bin` 及其相邻目录。运行 `bin\PlotJuggler4.exe`。若要分开试用配置，在解压目录打开 PowerShell。

```powershell
.\bin\PlotJuggler4.exe --profile-dir "$env:LOCALAPPDATA\PlotJuggler-4.2.0-zh.1.rc.1-test"
```

[独立配置目录](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/9cd0c9bd7d91dfd7a771c31b62df49eb72ada2c2/docs/localization/ISOLATED_PROFILE.zh-CN.md)仅影响应用的部分状态，不约束安装器和维护工具。

**离线安装器** 未签名。核对校验值后运行 `PlotJuggler-4.2.0-zh.1.rc.1-Windows-x64-zh-CN.exe`，选择独立空目录。安装向导提供简体中文和英语，应用语言单独设置。

### 启动与导入

新配置默认使用简体中文。在首选项中可切换至繁體中文（台灣）或 English，重启应用后生效。打开 CSV 时核对分隔符和时间列。加载 ArduPilot DataFlash 日志时选择 `.BIN` 文件，展开数据集，把数值字段拖入图表。保存布局后保留原始日志。

## 测试结果

[GitHub Actions 运行 46125373126](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/actions/runs/46125373126) 的提交与汉化标签一致。第 1 次运行的 7 个任务全部成功，4 个干净环境验收任务覆盖 6 种系统与格式组合。

| 自动验收环境 | AppImage | DEB | 离线安装器 | 便携 ZIP |
| --- | --- | --- | --- | --- |
| Ubuntu 22.04 容器 | 通过 | 通过 | — | — |
| Ubuntu 24.04 容器 | 通过 | 通过 | — | — |
| Windows Server 2022 x64 | — | — | 通过 | 通过 |

[Ubuntu 验收脚本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/9cd0c9bd7d91dfd7a771c31b62df49eb72ada2c2/packaging/localization/verify_linux.sh)在两个版本的容器内分别运行 AppImage 并安装 DEB。[Windows 验收脚本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/9cd0c9bd7d91dfd7a771c31b62df49eb72ada2c2/packaging/localization/verify_windows.ps1)在独立任务中安装、验证并卸载 IFW 包，另行解压和验证原始便携 ZIP。这份记录不能确认人工目视结果、ULog 导入或 Windows 11 兼容性。

## 已知问题与备注

本版未包含 rc.2 补充的异常检测、CSV/Parquet 导出面板译文及新版简中安装提示。

Windows 离线安装器未签名。ROS 2 订阅需要另行配置 ROS 2。实体 GPU 和特殊缩放组合不在常规安装验收范围内。请把日志和布局保存在安装目录之外。
