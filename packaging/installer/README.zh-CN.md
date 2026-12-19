# Windows 汉化安装器

## 安装与升级

安装包文件名以 `-zh-CN.exe` 结尾，开发快照还会标明源码提交。默认安装目录为
`%LOCALAPPDATA%\PlotJuggler4-zh-CN`，开始菜单组、快捷方式和组件显示名带有
`zh-CN`。安装程序不会自动卸载或迁移上游版本。组件标识继续使用
`io.plotjuggler.application`。构建时可显式覆盖 `-NameSuffix`，默认值为 `-zh-CN`。

从上游 4.2.2 起，图形安装程序检测到目标目录中的 `maintenancetool.exe` 时会禁用“下一步”。
可选择其他空目录，或先通过 Windows 设置卸载旧版，也可运行旧目录中的维护工具并选择
“移除所有组件”。等待卸载完成后重新运行安装程序。请勿在安装目录存放个人文件，卸载时会清空该目录。
若离开目录页时发现维护工具刚刚出现，安装程序会关闭。维护模式和命令行不经过此目录页。

## 选择语言

默认安装向导和维护工具支持简体中文和英语，初始语言跟随系统区域设置。欢迎页之后可选择语言并重启向导。
若系统策略限制 Windows PowerShell 或 CIM，请关闭向导，手动运行
`installer.exe --lang zh_CN` 或 `installer.exe --lang en_US`，将文件名换成实际安装包名称。
维护工具同样支持这两个参数。

应用程序语言独立于安装器。安装后可在偏好设置中选择“繁體中文（台灣）”，也可运行
`PlotJuggler4.exe --language zh_TW`。安装器的繁体中文选项只用于单独的试验包。
参见[多语言开发说明](../../docs/localization/MULTILINGUAL.zh-CN.md)。

切换语言时，向导先通过 PowerShell 和 CIM 确认父进程标识，失败时显示手动操作方式并保留当前窗口。
确认成功后，独立的 PowerShell 进程最多等待 30 秒，在旧进程退出后用新语言参数重启同一安装程序，
避免触发单实例锁。按钮会立即禁用以防重复点击。此过程不安装、不卸载、不接受许可协议，也不请求提升权限。

构建器用选定 Qt 工具链的 `lrelease` 编译 700 条标准译文和组件译文，通过
`binarycreator -r` 嵌入向导和 Qt 对话框翻译资源。升级 IFW 后如新增标准字符串，需重新核对翻译。
详见[词典来源和许可](translations/README.md)。

## IFW 工具获取与版本检测

候选固定使用 Qt 官方 IFW 4.10.0 Windows x64 原始工具包：
https://download.qt.io/online/qtsdkrepository/windows_x86/ifw/tools_ifw_410/qt.tools.ifw.410/4.10.0-0-202506090530ifw-win-x64.7z

文件大小 54,561,536 字节，SHA-256：
`bf460f2f60b858d9bfb6c709fc4687fd6967856984bd730711df2c4df9dd49f2`。
`install_ifw.ps1` 必须先校验再解压。官方 `Updates.xml` 的组件名为
`qt.tools.ifw.410`，不是 `.4100`。aqtinstall 3.3.0 的
`list-tool windows desktop tools_ifw` 实测只列出旧目录中的 4.7，故此处不能
直接使用该 aqt 命令获取 4.10。

`binarycreator` 不支持 `--version`。构建器调用其同目录的
`installerbase.exe --version`，检查退出码后读取语义版本。IFW 4.10.0
固定源码 `326d161c66eef5b02a54f01867bc593e0c5f41ac` 的
`src/sdk/main.cpp` 在读取安装元数据前处理该选项，依次输出版本、构建日期、
提交标识并成功退出；这不是安装或发布操作。共用构建器要求至少 4.10，
自动获取的固定工具包则要求 `IFW Version: 4.10.0, built with Qt ...` 前缀。以上不替代 Windows 原生安装界面验收。

构建器未指定 `-IfwDir` 且自动发现工具不存在、版本过旧或不能查询时，会调用
`install_ifw.ps1` 获取以上固定官方工具包。下载、哈希、解压或版本检查任一失败即停止，
不会继续使用旧版。默认放入 `.qt/Tools/QtInstallerFramework/4.10.0-pinned`，
保留包内许可证；已有目标目录不会被覆盖。下载所需 `7z` 不存在也会明确失败。
显式 `-IfwDir` 只从该目录读取工具，不从 PATH 或别处替代，也不自动下载；
离线环境可以提前准备 IFW 4.10 或更新版本，并传入它的 `bin` 目录。
此流程不修改旧发布工作流，不运行安装器 GUI。标准页真实加载、中英文重启与
安装/维护行为仍需要 Windows 原生验收，参数和静态测试不代表界面通过。

## Windows 资源与语言机制回归测试

启用 `PJ_BUILD_TESTS` 时，`WindowsInstallerResourceContract` 使用已安装 Qt 的
`lrelease` 与现有官方校验下载助手，实际运行 IFW 4.10 `binarycreator`。
真实配置、标准/自定义中文词典与页面只配合明确标记的合成数据，生成临时离线
fixture，断言 PE 及两份内嵌词典和独有资源标记。随后使用 Windows 平台启动此合成
fixture，读取真实欢迎页控件及 QWizard 默认按钮文字，并通过实际语言按钮执行
中文→English→中文重启。测试在目录页修改路径后返回，检查重启保留 `--script`、
`--root` 和所选目录（含空格、中文、单引号），读取中英文自定义目录页文字。
三个进程必须依次自然退出，且始终不进入组件选择或安装阶段，不产生安装目标。
超时只清理唯一临时 fixture 路径对应的进程，不按通用进程名终止其他程序。

另一个独立测试使用临时目录和专用 UUID，在当前用户范围内安装仅含测试标记的模拟旧版。
它在重复注册和正常注册两种情况下检查目录页已阻止继续，并验证旧标记、维护工具、注册信息和快捷方式不变。
测试脚本核实身份后单独卸载模拟旧版，再在同一目录安装和清理模拟新版。
该清理脚本不会嵌入发布包。测试失败时保留现场，避免与延迟退出的卸载程序同时操作同一目录。

此项必须以对应提交的 Windows CTest 结果为准；Linux 的 mock/解析检查不是执行证据。
默认按钮文字来自 IFW 对真实 QWizard 的缓存，不宣称是截图或当前按钮的无障碍读数。
合成机制测试不替代完整应用安装/升级、Explorer/快捷方式和人工视觉验收。
API 依据为 QtIFW 4.10 的
[PackageManagerGui](https://github.com/qtproject/installer-framework/blob/4.10/src/libs/installer/packagemanagergui.cpp)
与 [GuiProxy](https://github.com/qtproject/installer-framework/blob/4.10/src/libs/installer/scriptengine.cpp)。

Windows 原生验收还需检查双向重启、标准页与自定义页、返回和取消、维护模式，
以及包含空格和单引号的路径。仅检查词典或运行 Linux 上的脚本测试无法确认这些界面行为。

## 组件信息与许可文件

IFW 4.10.0 根据系统 `QLocale` 选择 `DisplayName` 和 `Description` 的
`xml:lang` 项，选择结果可能与向导的 `--lang` 不同。组件脚本在加载和
`retranslateUi` 回调中使用 `PlotJugglerInstaller` 词典刷新这两项，包括维护模式。
回调不依赖接收对象，英语和简体中文与 `package.xml` 对齐。原生重启测试检查两项显示值，
并核对 `DesktopDir`、`StartMenuDir` 和 `ProductUUID` 在重启前后一致。实现见
[`UpdatesInfoData::processLocalizedTag`](https://github.com/qtproject/installer-framework/blob/326d161c66eef5b02a54f01867bc593e0c5f41ac/src/libs/kdtools/updatesinfo.cpp)
和 [`Component::setValue` / `updateModelData`](https://github.com/qtproject/installer-framework/blob/326d161c66eef5b02a54f01867bc593e0c5f41ac/src/libs/installer/component.cpp).

便携 ZIP 从 IFW 暂存目录的组件元数据复制 `license_mpl.txt` 和 `license_lgpl.txt`。
直接提取 IFW 数据归档时，可能看到与元数据不同的历史 LGPL 文本，需分开核对。
构建器在替换元数据前逐字节保留上游旧版 LGPL 声明和版权头，连同
[`LICENSE-PROVENANCE.txt`](LICENSE-PROVENANCE.txt) 存放在
`share/licenses/PlotJuggler-installer-history/`。独立的 MPL、Qt LGPL 和 GPL 文本及其哈希检查保持不变。
此处理只用于保持打包和署名一致，不改变许可。源码变更后应重新构建和验收，已验证的制品不可原地修改。
