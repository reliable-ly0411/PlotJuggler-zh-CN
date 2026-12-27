# Windows 汉化安装器

## 安装与升级

安装包文件名以 `-zh-CN.exe` 结尾，开发快照还会标明源码提交。默认安装目录为
`%LOCALAPPDATA%\PlotJuggler4-zh-CN`，开始菜单组、快捷方式和组件显示名带有
`zh-CN`。安装程序不会自动卸载或迁移上游版本。组件标识继续使用
`io.plotjuggler.application`。构建时可显式覆盖 `-NameSuffix`，默认值为 `-zh-CN`。

从上游 4.2.2 起，图形安装程序检测到目标目录中的 `maintenancetool.exe` 时会禁用“下一步”。
可选择其他空目录，或先运行旧目录中的 `maintenancetool.exe` 并选择“移除所有组件”，
也可通过 Windows 设置卸载旧版。等待卸载完成后重新运行安装程序。请勿在安装目录存放个人文件，卸载时会清空该目录。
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

构建器用选定 Qt 工具链的 `lrelease` 编译 646 条标准译文和组件译文，通过
`binarycreator -r` 嵌入向导和 Qt 对话框翻译资源。升级 IFW 后如新增标准字符串，需重新核对翻译。
详见[词典来源和许可](translations/README.md)。

## IFW 工具获取与版本检测

`versions.env` 指定 IFW 4.11 系列，汉化构建在 `.github/windows-native-kit/tool-pins.json`
固定 [Qt 官方 Windows x64 工具 4.11.1](https://download.qt.io/online/qtsdkrepository/windows_x86/ifw/tools_ifw_411/qt.tools.ifw.411/4.11.1-0-202612021339ifw-win-x64.7z)。
[仓库元数据](https://download.qt.io/online/qtsdkrepository/windows_x86/ifw/tools_ifw_411/Updates.xml)
的组件名为 `qt.tools.ifw.411`。实际归档为 57,754,522 字节，
[官方 SHA-256](https://download.qt.io/online/qtsdkrepository/windows_x86/ifw/tools_ifw_411/qt.tools.ifw.411/4.11.1-0-202612021339ifw-win-x64.7z.sha256)
为 `f97a2911755d0d7022e12b1e87eafa130e4a22ab3bacbc49d47b314e89983b6f`。

可将已验证的工具 `bin` 目录传给 `-IfwDir`。显式指定的工具不匹配时，构建立即停止。
省略时依次查找 `.qt/Tools/QtInstallerFramework/4.11.1-pinned/bin`、Qt 工具目录中的
`QtInstallerFramework/4.11/bin` 和 PATH。构建器先核对同一目录下
`binarycreator.exe`、`installerbase.exe`、`repogen.exe` 的 SHA-256，
再运行 `installerbase.exe --version` 校验版本。`binarycreator` 不支持 `--version`。

自动发现失败时，`install_ifw.ps1` 在解压前核对归档大小和哈希，需要 PATH 中的 `7z`。
它核对 IFW 4.11.1 和[源码提交](https://code.qt.io/cgit/installer-framework/installer-framework.git/tag/?h=4.11.1)
`00d280b12fc91b7f8f6bf5526d36c570aad4c66e` 后保留完整工具树，不覆盖已有目录。
版本命令不会运行安装向导。默认使用 `--offline-only`，仅传入 `-UpdateUrl` 时使用
`--hybrid` 以保留更新源。两种模式均用 `-r` 嵌入双语资源。实验性繁中只限单独的离线测试包。
`-RepoOutDir` 生成的更新仓库与离线安装器及便携包须分别核对来源、许可和分发范围。

## Windows 资源与语言机制回归测试

启用 `PJ_BUILD_TESTS` 时，`WindowsInstallerResourceContract` 使用已安装 Qt 的
`lrelease` 与现有官方校验下载助手，实际运行 IFW 4.11.1 `binarycreator`。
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
API 依据为 QtIFW 4.11.1 的
[PackageManagerGui](https://github.com/qtproject/installer-framework/blob/4.11.1/src/libs/installer/packagemanagergui.cpp)
与 [GuiProxy](https://github.com/qtproject/installer-framework/blob/4.11.1/src/libs/installer/scriptengine.cpp)。

Windows 原生验收还需检查双向重启、标准页与自定义页、返回和取消、维护模式，
以及包含空格和单引号的路径。仅检查词典或运行 Linux 上的脚本测试无法确认这些界面行为。

## 组件信息与许可文件

IFW 4.11.1 根据系统 `QLocale` 选择 `DisplayName` 和 `Description` 的
`xml:lang` 项，选择结果可能与向导的 `--lang` 不同。组件脚本在加载和
`retranslateUi` 回调中使用 `PlotJugglerInstaller` 词典刷新这两项，包括维护模式。
回调不依赖接收对象，英语和简体中文与 `package.xml` 对齐。原生重启测试检查两项显示值，
并核对 `DesktopDir`、`StartMenuDir` 和 `ProductUUID` 在重启前后一致。实现见
[`UpdatesInfoData::processLocalizedTag`](https://github.com/qtproject/installer-framework/blob/00d280b12fc91b7f8f6bf5526d36c570aad4c66e/src/libs/kdtools/updatesinfo.cpp)
和 [`Component::setValue` / `updateModelData`](https://github.com/qtproject/installer-framework/blob/00d280b12fc91b7f8f6bf5526d36c570aad4c66e/src/libs/installer/component.cpp).

便携 ZIP 从 IFW 暂存目录的组件元数据复制 `license_mpl.txt` 和 `license_lgpl.txt`。
直接提取 IFW 数据归档时，可能看到与元数据不同的历史 LGPL 文本，需分开核对。
构建器在替换元数据前逐字节保留上游旧版 LGPL 声明和版权头，连同
[`LICENSE-PROVENANCE.txt`](LICENSE-PROVENANCE.txt) 存放在
`share/licenses/PlotJuggler-installer-history/`。独立的 MPL、Qt LGPL 和 GPL 文本及其哈希检查保持不变。
此处理只用于保持打包和署名一致，不改变许可。源码变更后应重新构建和验收，已验证的制品不可原地修改。
