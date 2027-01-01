# PlotJuggler 4 中文与多语言开发说明

这是 [PlotJuggler](https://github.com/PlotJuggler/PlotJuggler) 的非官方中文分支，
在真实上游 Git 历史上实现中文界面及独立的 ArduPilot DataFlash BIN 加载器。
安装入口见[项目首页](../../README.md#下载与安装中文版)。

## 已发布版本与开发源码

日常使用可下载正式版 [`v4.2.2+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2%2Bzh.1)（Latest）。如需试用上游 4.2.3 的新功能，请选择预发布版 [`v4.2.3-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3-zh.1.rc.1)。

开发线 `4.2.3-zh.2.dev.3` 同步到上游 [`main` 的 `5c9e6717`](https://github.com/PlotJuggler/PlotJuggler/commit/5c9e6717ec0fbe7d6a3ea32be925718692ed7f32)，包含正式标签 [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) 之后的 20 个提交。本次同步纳入上游的界面语言选择和命令行帮助翻译。新配置默认使用简体中文，保留繁體中文（台灣）、English 和本仓随包插件的中文支持。该开发版本未发布，没有对应的标签或安装包。

| 上游来源 | 汉化标签与下载 | 版本与主要改动 | 本仓库文档 |
| --- | --- | --- | --- |
| [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) | [`v4.2.3-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3-zh.1.rc.1) | 预发布版 · 暂停回看与流式内存上限 | [README](../../README-4.2.3-zh.1.rc.1.md) · [安装指南](INSTALL-4.2.3-zh.1.rc.1.md) · [发布说明](RELEASE-4.2.3-zh.1.rc.1.md) |
| [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) | [`v4.2.2+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2%2Bzh.1) | 正式版（Latest）· 图表统计与批量导入 | [README](../../README-4.2.2+zh.1.md) · [安装指南](INSTALL-4.2.2+zh.1.md) · [发布说明](RELEASE-4.2.2+zh.1.md) |
| [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) | [`v4.2.2-zh.1.rc.3`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2-zh.1.rc.3) | 预发布版 · 图表统计与导入完成通知 | [README](../../README-4.2.2-zh.1.rc.3.md) · [安装指南](INSTALL-4.2.2-zh.1.rc.3.md) · [发布说明](RELEASE-4.2.2-zh.1.rc.3.md) |
| [`4.2.1`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) | [`v4.2.1+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1%2Bzh.1) | 正式版 · Windows 中文路径下的 ULog 导入 | [README](../../README-4.2.1+zh.1.md) · [安装指南](INSTALL-4.2.1+zh.1.md) · [发布说明](RELEASE-4.2.1+zh.1.md) |
| [`4.2.1`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) | [`v4.2.1-zh.1.rc.2`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1-zh.1.rc.2) | 预发布版 · Windows ULog 中文路径修复 | [README](../../README-4.2.1-zh.1.rc.2.md) · [安装指南](INSTALL-4.2.1-zh.1.rc.2.md) · [发布说明](RELEASE-4.2.1-zh.1.rc.2.md) |
| [`4.2.0`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.0) | [`v4.2.0-zh.1.rc.2`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.0-zh.1.rc.2) | 预发布版 · 补译 7 个插件，改进安装提示 | [README](../../README-4.2.0-zh.1.rc.2.md) · [安装指南](INSTALL-4.2.0-zh.1.rc.2.md) · [发布说明](RELEASE-4.2.0-zh.1.rc.2.md) |
| [`4.2.0`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.0) | [`v4.2.0-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.0-zh.1.rc.1) | 预发布版 · 对齐上游正式标签，支持多数据集布局 | [README](../../README-4.2.0-zh.1.rc.1.md) · [安装指南](INSTALL-4.2.0-zh.1.rc.1.md) · [发布说明](RELEASE-4.2.0-zh.1.rc.1.md) |
| [4.1.0 后快照 `a7814caa`](https://github.com/PlotJuggler/PlotJuggler/commit/a7814caa0c20c6115613e71638fe61ccadd6131c) | [`v4.1.1-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.1-zh.1.rc.1) | 预发布版 · 开发快照，源码版本为 `4.2.0` | [README](../../README-4.1.1-zh.1.rc.1.md) · [安装指南](INSTALL-4.1.1-zh.1.rc.1.md) · [发布说明](RELEASE-4.1.1-zh.1.rc.1.md) |
| [`4.1.0`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.1.0) | [`v4.1.0+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.0%2Bzh.1) | 正式版 · 繁體中文（台灣）与便携 ZIP | [README](../../README-4.1.0+zh.1.md) · [安装指南](INSTALL-4.1.0+zh.1.md) · [发布说明](releases/4.1.0+zh.1/RELEASE.md) |

[当前安装指南](INSTALL.zh-CN.md) · [中文正式版](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/latest) · [历史正式版 4.1.0+zh.1](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.0%2Bzh.1) · [全部版本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases)

开发线与 `4.2.3-zh.1.rc.1` 均使用 Qt `6.12.0`、宿主 SDK `1.2.0`。原生插件沿用 `4.2.2+zh.1` 的版本锁，包括 BIN `1.3.0-pj4.rc.1`、CSV `1.0.7` 和 ULog `1.1.2`。

[分支规范](../BRANCHING.zh-CN.md) · [发布规范](../../RELEASING.md)

## 上游与移植边界

开发线的 Conan 和 Nix 构建配置将点云编解码库 Cloudini 从 `1.5.0` 更新到 `1.6.0`。WebAssembly 启用压缩点云支持时也使用 `1.6.0`。为使激光雷达模型在解码第 7 版数据时与编码端采用相同的舍入方式，WebAssembly 构建对该库关闭浮点收缩。

开发线为控件添加了无障碍名称，修正了菜单中文件名和插件名含 `&` 时的显示问题，并改进了 3D 场景的光照与点云显示。暂停时将主题拖入新建的 3D 视图，视图会立即调整到合适的范围。这些变化仅对应开发线。上游还修正了迟到批次与旧记录重叠时 XY 图表的时间顺序，以及 Arrow 未计算空值数量时的空值处理。

中文预发布版 `4.2.3-zh.1.rc.1` 对应上游正式标签 [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3)。首选项可设置实时流中图像、点云等对象的共享内存上限。暂停实时显示时，播放也会暂停，可拖动时间轴回看。应用会继续接收并缓冲新数据。要停止接收，请停止数据流。多输入脚本可选择时间基准并跳过过期样本。上游还修复了多标签页窗口过宽及部分平台的日志筛选问题。

该预发布版的 Linux 包面向 Ubuntu 24.04 x86_64，不支持 Ubuntu 22.04。

多输入脚本使用 `join = "hold"` 时，`clock_input` 从 0 开始编号，用于指定时间基准。`max_age` 的单位为秒，0 或正无穷表示不限。只要有一个沿用的样本超龄，整行就不会写入。

| 项目 | 基准 |
|---|---|
| PlotJuggler 官方上游 | `PlotJuggler/PlotJuggler`，`main` |
| 开发线上游提交 | `5c9e6717ec0fbe7d6a3ea32be925718692ed7f32` |
| 预发布版上游提交 | `f4532d08bfacf78af5490265890ca76c5f8f5b11` |
| 3.x 翻译参考 | 本仓库 `zh-CN` 的 `766a88d8e689c7803f32acb315ac872a0a67a57b` |
| Qt | `6.12.0`，以 `versions.env` 为准 |
| C++ / 构建 | C++20、CMake、Conan 2 |
| 插件 SDK | `plotjuggler_sdk/1.2.0`，以 `conanfile.txt` 及锁文件为准 |

4.x 是重新设计的模块化应用：界面、数据存储、脚本、插件宿主和 2D/3D 视图已分离。
3.x 的 Qt5 插件不能直接加载；旧工程配置、发布工作流及诊断补丁没有整体合并进来。
基准与来源的机器可读记录位于 [upstream-baseline.json](upstream-baseline.json)。
开发线保留上游 4.2.3 及后续提交的历史和本仓汉化改动。宿主及随宿主编译的 BIN 使用 SDK 1.2.0。
独立重建的外部插件沿用各自的源码和 SDK 锁，浏览器官方插件单独锁定到 [`bed43236d647`](https://github.com/PlotJuggler/pj-official-plugins/commit/bed43236d647ac7c26a1b44851fae5c92f859b91)。

## 界面语言

- 4.1.0+zh.1 已提供繁體中文（台灣）；历史 rc.4 仍只提供简体中文和英文。
  具体 locale、术语、插件、安装器及验证边界见[多语言开发说明](MULTILINGUAL.zh-CN.md)。
- 新配置默认使用简体中文。首选项的“语言”可选择简体中文、繁體中文（台灣）或 English，确认后在下次启动生效。网页版在确认时保存语言，刷新页面后生效。取消不保存。
- `plotjuggler4 --language en_US`、`--language zh_CN` 或 `--language zh_TW` 只覆盖当前会话，不改写保存的选择。可在同一条命令后加 `--help` 查看相应语言的帮助。
- 无效的已保存语言值回退到英文源文。语言设置不修改数据解析或数值格式使用的 locale。
- 翻译目录与 Qt 标准对话框译文编译进程序，无须在运行时下载语言包。
- 英文源字符串和数据、主题、插件等序列化标识保留原值，便于合并上游更新。

提取范围覆盖应用、扩展市场、插件对话框宿主、绘图、2D/3D 场景和通用控件。

开发线 `4.2.3-zh.2.dev.3` 的简体中文和繁體中文（台灣）目录各收录 **2,447 条 Qt 可提取消息**。与上一开发快照 `4.2.3-zh.2.dev.2` 相比，每种语言新增 30 条、移除 14 条，净增 16 条。新增内容主要是命令行帮助、浏览器提示和迁移到新上下文的标签页名称。已有词条中，简中修订 10 条，繁中修订 95 条。浏览器中文字体按应用及 Qt 标准控件的合并译文生成，保留原开发线的字形，新增 60 个字形。

已发布的 `4.2.3-zh.1.rc.1` 简中与繁中目录各收录 **2,403 条 Qt 可提取消息**。与 `4.2.2+zh.1` 相比，简体中文和繁體中文（台灣）各新增 2 条流式内存设置相关词条，另修订已有译文 15 条，其中简中 3 条、繁中 12 条。两种中文均明确提示暂停显示时仍会接收数据。繁中修订还包括「重新整理衍生標記」「已轉為檔案資料來源」「標準格式」和「顯示游標所在資料點的數值」。

提取数量取决于版本。目录覆盖不代表所有可见内容均已汉化。
内置 Lua 滤波器的名称、说明及参数标签仅在显示时翻译，稳定 ID、参数值、源码和生成的
曲线名称保持不变，自定义滤波器元数据不改写。启动横幅的 15 条随机文案可翻译。
两种中文会话均尊重趣图/严肃启动图设置。现有无文字哭猫/胜利小孩底图配合 Qt 可翻译排版组成
8 组已审阅的额外中文双格趣图；这不是原 37 张的翻译。原图原梗另有 33 张可用
（31 张简中像素版本及 2 张仅含产品/技术名的原图），共组成 41 项简中池。繁中仅使用前述 8 组动态字幕趣图，不使用简中像素版本。原编号
09/11/13/24 暂不可用，未进入中文池，也不回退到英文图。本版保留上游新增的桌面原图 38–47，英文原池共 47 项。新增 10 项未纳入中文池；
[来源与哈希清单](../../resources/memes/upstream-38-47.json)仅核对原图完整性，不代表完成翻译、目视验收或取得再分发许可。
这也不能声称原 37 张已全部完成汉化。
市场当前固定目录共 34 项（Windows 平台显示 33 项），未安装项目的名称、描述和分类也翻译；
保留英文搜索和 canonical ID，未知或改变的原文保守回退。
固定随包官方插件的面板使用精确 UI 字节哈希和控件属性匹配，菜单另按固定版本匹配；Windows CRLF 仅在身份哈希前规范化为 LF。
两端各重建 6 个锁定源码的插件。Protobuf、转换编辑器、WebRTC、MCAP 和 CSV 为两端共有。Ubuntu 另含助手插件，Windows 另含 ULog 中文路径修复。保留原有协议、数据格式和插件标识。
Mosaico 1.3.0 保留官方原包与混合正文剩余英文，不重建其独立 SDK；例外及原因见 [#20](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/issues/20)。
后装官方 FFT 1.0.1 新增精确 UI 显示映射，支持菜单、动态状态、报错及导出文案；
已安装插件的作者、许可证、网站和仓库地址从嵌入清单传递，未收录时也可显示详情。
两项已纳入 4.1.0+zh.1，来源及验收边界见[插件反馈回归](PLUGIN-FEEDBACK.zh-CN.md)。
其他后装第三方插件不在固定随包范围；部分浏览器上传错误、WebAssembly、macOS 仍需单独验证；
原生候选包的独立验收入口见下文。rc.2 另外覆盖扩展安装/解压、URDF/网格错误和安装器自定义页。
发布状态与最终验收范围以对应 Release 和固定提交的 CI 记录为准；旧 rc.1/rc.2 包不变。
本段原有修复纳入 rc.3；繁中、元数据和 FFT 修复随 4.1.0+zh.1 正式发布。后续维护源码须单独验收成品；最终原包范围见对应 Release 及其精确提交的 CI 记录。
历史发布说明对应各版已发布的原包。当前开发线的源码变化不改变旧标签或附件。
Windows GUI 子系统、嵌入图标和重定向 CLI 的新检查针对实际 PE；自动化不能替代 Windows 桌面视觉验收。
更新检查只查询本仓同一主版本汉化发布列表，包含候选序号比较，不调用未配置的 IFW/APT 上游更新。
Windows 离线安装器的工具目标为 IFW 4.11.1，安装器提供简体中文和英语，应用提供三种语言。安装器标准页中文和重启式语言切换实现见[安装器中文说明](../../packaging/installer/README.zh-CN.md)，实际安装验收另行记录。
同一系统用户下验证新原生候选包时，可显式使用
[`--profile-dir` 独立测试目录](ISOLATED_PROFILE.zh-CN.md)，隔离应用设置、市场仓库及核心缓存。
该选项不是插件沙箱，也不约束 IFW 安装器。

## Windows ULog 中文路径修复

Windows 在 ULog Loader 1.1.2 的预览和实际导入中使用原生文件路径，数据源仍传递 UTF-8。只有匹配锁定版本和官方 DLL 哈希的旧插件才符合首次自动迁移条件。自行修改或更新后的文件受保护，若要单独验证随包版本，可用 `--profile-dir` 指定全新的配置目录。
源码、SDK 和依赖的固定版本见[插件补丁说明](../../packaging/localization/plugin-patches/README.md)。随包回归需分别检查两种 Windows 包和两种 Ubuntu 包的英文与中文路径。

## CSV 中文路径修复

本分支将官方 CSV Loader 1.0.7 的 UTF-8 路径修复接入固定源码重建链，
同时覆盖预览和实际导入的文件打开。不改变 CSV 字节解码、数值、时间轴或配置语义。
插件补丁、源提交、SDK、测试选择、许可证和重建产物身份均由现有打包工具校验；
官方原包校验和仍只标识官方下载。回归输入全部为合成数据，不使用私人日志。
这是独立于上述五个显示层补丁的功能修复，自 rc.4 起纳入新候选构建；已发布的 rc.1/rc.2/rc.3 原包不变。
历史源代码验证见[CSV 集成补充报告](CSV-UTF8-INTEGRATION-20261026.md)，
早期正式版的实际构建、最终包验收及限制见[4.1.0+zh.1 发布说明](RELEASE-4.1.0+zh.1.md)和对应 Release。

## ArduPilot BIN 插件

原始项目是 LGPLv3 的
[ArduPilot/plotjuggler-apbin-plugins](https://github.com/ArduPilot/plotjuggler-apbin-plugins)。
独立的真实 fork 位于
[reliable-ly0411/plotjuggler-apbin-plugins](https://github.com/reliable-ly0411/plotjuggler-apbin-plugins)：
`main` 跟随上游主线并保留最小同步管理文件，`plotjuggler-4.x-sdk` 保存新 SDK 适配。
同步规则、上游来源及许可证保留在插件仓库中。

本工程用 Git 子模块的**固定提交**引用 SDK 适配版本，在构建时编译独立的共享插件，
不把 LGPL 解析器静态链接到 MPL 应用，也不在运行时下载或追踪插件分支的最新内容。
当前固定提交为 `bda1161851395ba3c7499546fdabb4269ffc8ff2`，插件版本为
`1.3.0-pj4.rc.1`。独立插件的构建声明仍为 SDK 0.34.1；随本宿主构建时复用宿主的
SDK 1.2.0。对应源代码及许可证随子模块保留，具体适配见插件 `sdk4/UPSTREAM.md`。

## 构建与回归

先按[上游构建指南](../BUILDING.md)准备系统依赖与 Qt，然后初始化子模块：

```sh
git submodule update --init --recursive
./scripts/install_qt6.sh
./build.sh
```

Windows 使用上游的 `build.bat` 入口及固定的 MSVC 2022 / Qt 6.12.0 工具链。
`PJ_BUILD_ARDUPILOT_PLUGIN=OFF` 可以显式关闭原生 BIN 插件。没有初始化插件子模块且保持
默认启用时，配置会明确失败，避免生成看似完整却缺少 BIN 功能的构建。
WebAssembly 不启用这个原生共享插件。

不构建完整 SDK/渲染依赖也能运行语言专项测试：

```sh
python3 tests/test_branch_policy.py
python3 tests/test_check_translations_4x.py
python3 tests/check_translations_4x.py --lupdate .qt/6.12.0/gcc_64/bin/lupdate
cmake -S pj_app/tests/i18n -B build-i18n \
  -DCMAKE_PREFIX_PATH="$PWD/.qt/6.12.0/gcc_64"
cmake --build build-i18n
ctest --test-dir build-i18n --output-on-failure
```

完整原生构建启用 `PJ_BUILD_TESTS=ON`，会额外注册应用首选项、浏览器设置白名单、
BIN 解析及动态插件 ABI 回归。`ArduPilotFileLoaderTest` 还通过真实 `FileLoader`、
数据存储及曲线目录验证中文路径、重复导入、多个文件间的状态隔离、损坏格式回滚，
以及上游真实日志。Linux 的渲染测试需要有效的 OpenGL/X11 环境；
`ArduPilotLayoutRestoreTest` 还启动真实应用，在中英文下恢复同一中文路径日志与
曲线布局，要求实际绘图适配器提供有限样本、正确的物理范围及可见视口；
不会用重新绑定曲线、重置缓存或手动缩放掩盖首次恢复失败。
CI 使用 Xvfb 并要求 GPU 测试实际运行。Windows CI 使用相同 SDK 与 MSVC 版本。
`PreferencesLanguageTest` 还构造真实主窗口和首选项窗口，分别检查中文、英文菜单与语言控件，
并执行窗口像素抓取。CI 将这些仅含合成数据与独立测试配置的截图保存到测试报告中，
供检查文字缺字、截断和布局；自动断言通过不能替代截图的人工视觉检查。
截图用例还要求 Latin 与常用中文字形实际可用，避免只有方框的图片被误判为通过。
Windows 的 Qt offscreen 平台不读取原生系统字体数据库；CI 为测试下载固定提交及
SHA-256 校验的 Noto Sans CJK SC 2.004（SIL OFL-1.1），通过 `QT_QPA_FONTDIR`
提供字体。发布包另行暂存并校验同源字体及许可，应用启动时从包内 `bin/fonts` 注册
CJK 回退；原生产品不依赖测试专用环境变量，也不改变用户选择的字体族。

翻译更新只在显式执行下列命令时改写目录，普通构建不会修改源文件：

```sh
python3 tests/check_translations_4x.py --lupdate /path/to/lupdate --update-ts
```

检查器验证提取集合、上下文、占位符数量、复数、富文本及链接属性。
`--catalog-only` 仅检查已有目录结构，明确不验证源代码覆盖率，不能替代带 lupdate 的检查。

[Chinese 4.x development checks](../../.github/workflows/zh-4x-ci.yml)
仅构建、测试并保留测试报告，不创建 tag、Release 或生产安装包。
具体通过、失败和待验证项目应以对应提交的 CI 结果与 PR 验证记录为准。

## 已知诊断边界

3.x 的 [Issue #3](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/issues/3)
及 [PR #6](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/pull/6) 中的 Qt5
启动图像诊断仍未解决，未作为修复移植到 Qt6 的 4.x 生产代码。
4.x 保留本代启动图像管线；专项语言测试通过不等于该历史问题已修复，也不等于所有平台
完整应用与安装包均已验收。

## 发布候选与最终包验收

发布规范见根目录 [RELEASING.md](../../RELEASING.md)。
`zh-4x-packages.yml` 在标准 Linux/Windows runner 上构建候选，保留与开发回归
相同的 SDK、Qt 和工具链约束，额外暂存固定 BIN DSO、许可及中文字体。它不写标签或 Release。
发布流程要求在独立环境中检查 IFW 安装、便携 ZIP、AppImage 原包运行及 DEB 安装，核对实际内嵌版本、插件、
Python、中文文件名真实 BIN、实际曲线样本与视口及三语截图。导入日志及绑定存在
不等于曲线可见，自动样本断言也不替代最终截图的视觉审阅。详情见
[包装验收说明](../../packaging/localization/README.md)。

已发布的 `4.2.3-zh.1.rc.1` 通过定向检查，范围包括 Ubuntu 24.04 x86_64 上的 AppImage 解包运行、DEB 模拟安装与解包运行，以及 Windows 10 x64 虚拟机中的便携 ZIP 和 IFW 离线安装器原包。四种原包均完成三语启动和 CSV、ArduPilot BIN、PX4 ULog 导入与曲线显示检查。Ubuntu 每包加载 28/29 个插件，ROS 2 订阅缺少外部依赖。Windows 每包加载 27/27 个插件。
Ubuntu 的解包运行和模拟安装不覆盖 DEB 系统安装。Windows 安装器已实际安装并卸载。这些结论只适用于该预发布版。完整结果见[对应发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3-zh.1.rc.1)。

候选不启用上游 APT/Windows 自动更新发布，不冒充上游正式发布。

rc.4 原包干净环境验收区分插件清单与运行状态：Linux 包含 21 个插件，其中 ROS 2 订阅插件需要外部 ROS 安装及环境设置。无 ROS 的验收环境要求其给出明确的未安装诊断，其余 20 个插件仍须全部加载并匹配版本；不将该边界视为 ROS 功能通过。Windows 包含并验证 19 个插件。
这些是历史已发布版本的范围，不是当前 Qt 6.12 / SDK 1.2.0 维护源码的完整包验收结果。
没有 macOS、ARM 或 WebAssembly 中文发布包；正式版的系统与人工视觉验证限制见[4.2.2+zh.1 发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2%2Bzh.1)。
