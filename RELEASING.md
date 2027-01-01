# 发布与分支规范

## 当前发布入口

日常使用可下载正式版 [`v4.2.2+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2%2Bzh.1)（Latest）。如需试用上游 4.2.3 的新功能，请选择预发布版 [`v4.2.3-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3-zh.1.rc.1)。

开发线 `4.2.3-zh.2.dev.3` 同步到上游 [`main` 的 `5c9e6717`](https://github.com/PlotJuggler/PlotJuggler/commit/5c9e6717ec0fbe7d6a3ea32be925718692ed7f32)，包含正式标签 [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) 之后的 20 个提交。本次同步纳入上游的界面语言选择和命令行帮助翻译。新配置默认使用简体中文，保留繁體中文（台灣）、English 和本仓随包插件的中文支持。该开发版本未发布，没有对应的标签或安装包。

| 上游来源 | 汉化标签与下载 | 版本与主要改动 | 本仓库文档 |
| --- | --- | --- | --- |
| [`4.2.3`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.3) | [`v4.2.3-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.3-zh.1.rc.1) | 预发布版 · 暂停回看与流式内存上限 | [README](README-4.2.3-zh.1.rc.1.md) · [安装指南](docs/localization/INSTALL-4.2.3-zh.1.rc.1.md) · [发布说明](docs/localization/RELEASE-4.2.3-zh.1.rc.1.md) |
| [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) | [`v4.2.2+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2%2Bzh.1) | 正式版（Latest）· 图表统计与批量导入 | [README](README-4.2.2+zh.1.md) · [安装指南](docs/localization/INSTALL-4.2.2+zh.1.md) · [发布说明](docs/localization/RELEASE-4.2.2+zh.1.md) |
| [`4.2.2`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2) | [`v4.2.2-zh.1.rc.3`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.2-zh.1.rc.3) | 预发布版 · 图表统计与导入完成通知 | [README](README-4.2.2-zh.1.rc.3.md) · [安装指南](docs/localization/INSTALL-4.2.2-zh.1.rc.3.md) · [发布说明](docs/localization/RELEASE-4.2.2-zh.1.rc.3.md) |
| [`4.2.1`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) | [`v4.2.1+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1%2Bzh.1) | 正式版 · Windows 中文路径下的 ULog 导入 | [README](README-4.2.1+zh.1.md) · [安装指南](docs/localization/INSTALL-4.2.1+zh.1.md) · [发布说明](docs/localization/RELEASE-4.2.1+zh.1.md) |
| [`4.2.1`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.1) | [`v4.2.1-zh.1.rc.2`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.1-zh.1.rc.2) | 预发布版 · Windows ULog 中文路径修复 | [README](README-4.2.1-zh.1.rc.2.md) · [安装指南](docs/localization/INSTALL-4.2.1-zh.1.rc.2.md) · [发布说明](docs/localization/RELEASE-4.2.1-zh.1.rc.2.md) |
| [`4.2.0`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.0) | [`v4.2.0-zh.1.rc.2`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.0-zh.1.rc.2) | 预发布版 · 补译 7 个插件，改进安装提示 | [README](README-4.2.0-zh.1.rc.2.md) · [安装指南](docs/localization/INSTALL-4.2.0-zh.1.rc.2.md) · [发布说明](docs/localization/RELEASE-4.2.0-zh.1.rc.2.md) |
| [`4.2.0`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.0) | [`v4.2.0-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.2.0-zh.1.rc.1) | 预发布版 · 对齐上游正式标签，支持多数据集布局 | [README](README-4.2.0-zh.1.rc.1.md) · [安装指南](docs/localization/INSTALL-4.2.0-zh.1.rc.1.md) · [发布说明](docs/localization/RELEASE-4.2.0-zh.1.rc.1.md) |
| [4.1.0 后快照 `a7814caa`](https://github.com/PlotJuggler/PlotJuggler/commit/a7814caa0c20c6115613e71638fe61ccadd6131c) | [`v4.1.1-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.1-zh.1.rc.1) | 预发布版 · 开发快照，源码版本为 `4.2.0` | [README](README-4.1.1-zh.1.rc.1.md) · [安装指南](docs/localization/INSTALL-4.1.1-zh.1.rc.1.md) · [发布说明](docs/localization/RELEASE-4.1.1-zh.1.rc.1.md) |
| [`4.1.0`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.1.0) | [`v4.1.0+zh.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.0%2Bzh.1) | 正式版 · 繁體中文（台灣）与便携 ZIP | [README](README-4.1.0+zh.1.md) · [安装指南](docs/localization/INSTALL-4.1.0+zh.1.md) · [发布说明](docs/localization/releases/4.1.0+zh.1/RELEASE.md) |

[当前安装指南](docs/localization/INSTALL.zh-CN.md) · [中文正式版](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/latest) · [历史正式版 4.1.0+zh.1](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.0%2Bzh.1) · [全部版本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases)

当前中文预发布版为 `4.2.3-zh.1.rc.1`，对应上游 `4.2.3`（`f4532d08bfacf78af5490265890ca76c5f8f5b11`）。DEB 包内版本为 `4.2.3~zh.1~rc.1-1`，公开文件名把 `~` 改为 `.`。Windows 离线安装器使用 Qt Installer Framework（IFW）`4.11.1`，组件版本为 `4.2.3.1.0.1`。候选版设置 `prerelease=true`，不改变 Latest。四个原包和 `SHA256SUMS.txt` 均已在发布后通过匿名下载逐字节核对。

该预发布版的 Linux 包面向 Ubuntu 24.04 x86_64，不支持 Ubuntu 22.04。

`4.1.0+zh.1` 的[可读发布说明](docs/localization/releases/4.1.0+zh.1/RELEASE.md)与[历史模板](docs/localization/RELEASE-4.1.0+zh.1.md)分开保留。`4.1.1-zh.1.rc.1` 使用 4.1.0 之后的快照，上游没有 4.1.1 正式标签。

开发线的 `README.md` 在开头列出本仓库说明、版本和下载入口。每版的 `README-<版本>.md` 在开头概述该版汉化与插件。两者均以水平线分隔，之后完整保留对应上游提交的 README 原文。版本 README 与项目首页同放在根目录，以沿用上游图片和文档的相对路径。

每版依次记录版本与来源、本版改动、下载与校验、安装与使用、测试结果、已知问题与备注。
按版本核对上游源码与 SDK、简繁目录、插件锁和四种包名。区分本地双端定向测试与 CI 全平台验收，列出实际测试的平台、格式、日志类型与限制。未通过的候选不打标签、不上传附件。

## 版本与来源

- 发布版本遵循 [SemVer 2.0.0](https://semver.org/lang/zh-CN/)。先定义 API、宿主/SDK ABI、命令或文件格式的兼容性边界，再决定主、次、修订版本递增。
- 固定本仓的标签前缀、预发布序列及版本文件映射。预发布使用有序标识，例如 `-rc.1`；`v` 仅为标签前缀；构建元数据不参与优先级比较，不能用改哈希替代版本递增。
- 上游版本、包管理器版本和本仓发布版本须分别记录，准确说明真实基线。不要伪造上游身份、宿主版本或二进制兼容性。
- 发布后不移动标签，不覆盖或删除既有附件以替换版本；修复用新版本。历史链接需要变化时单独列影响并取得授权，不绕过不可变保护。

## 分支与历史

- 保留稳定线和开发线；专项改动通过 `feat/`、`fix/`、`ci/`、`docs/` 等独立主题分支进入实际维护线。现有仓库命名和主版本隔离见下方映射。
- 纯上游镜像维持上游历史和命名，不混入本地规范或汉化改动。保留有意义的提交及真实上游祖先；普通 merge，不 squash、不强推、不改写公开历史。
- 不因整理而删除未合入、未证明等价替代的改动。删除分支须有适用授权和恢复依据。

## 包与附件

- 有上游时，输出清单与包名结构应接近对应上游；多版本或多架构可按实际需要扩展。汉化产物在上游风格中添加 `-zh-CN`，不添加 `Codex-AI` 过程标识；非汉化插件不强加语言标识。
- 架构、操作系统、最低系统版本、Python/SDK ABI 必须真实，未验兼容性不得冒称。
- 下载附件保留成果和必要校验清单，最多额外一个简介文本。构建记录、截图、过程日志和交接材料放包内、源码技术文档或 CI 工件，不堆进 Release 下载区。
- 校验清单必须匹配实际文件名、字节数和 SHA-256；手工源码包须与 GitHub 自动 Source code ZIP/TAR 区分。
- 发布时先按原候选清单验证包，再复制为公开下载名，仅将文件名中的 `~` 映射为 `.`；Debian 包内版本及原包字节不变。公开校验清单和正文文件表使用公开下载名。上传响应、草稿实际资产清单与重新下载字节均通过名称、大小及 SHA-256 检查后，才可公开草稿；未知改名或缺少 digest 必须失败，不以重写清单或覆盖附件绕过。

## 正文与公开沟通

- 同仓库各版本的标题、章节和包名保持相近风格。
- Release 正文保留对应上游发布说明全文，并给来源链接和版本；然后补本分支差异、安装、兼容性、已知限制、验证范围及校验信息。不能只给上游链接。无对应上游 Release 时明确说明，不编造说明。
- 若采用上游发布后的快照，分别列上游发布基线和新增提交，避免以基础版本号掩盖开发快照。
- 公开说明只写客观项目事实。去除 AI 完成用户任务、私人审批、内部交接或与复现无关的私人操作过程；产品本身涉及 Codex/AI 的技术名称正常保留。
- Issue 只在原验收范围和精确证据相符时关闭；部分解决需列剩余项。

## 发布检查

1. 核对基线、许可证、标签、软件内嵌版本、包管理器版本和下载名的映射。
2. 独立主题提交、轻量文档检查或相关代码测试、审阅、普通合并；分别记录通过、失败、跳过和未运行。
3. 固定源码和构建流程提交，验收最终原包，不以临时包结果冒充最终包，也不在验收后悄悄重建。
4. 正确设置正式/预发布和 Latest；开发 SDK 不替换稳定版 Latest。
5. 发布后重新下载校验附件，并确认旧标签/附件未变。无法验证的项目如实保留为限制。

## 本仓映射

- 3.x：`zh-CN` / `zh-CN-dev`；已有 `v3.18.0-zh.N` 与资产保持不变。
- 4.x：`zh-CN-4.x` / `zh-CN-4.x-dev`；主题分支用 `zh-CN-4.x-{feat,fix,ci,docs}/主题`；`main` 只镜像官方 PJ4 `main`，`main-3.x` 只镜像官方 PJ3 `main-3.x`。
- 应用版本以 `versions.env` 的 `PJ_APP_VERSION` 为准；tag 是 `v` 加该版本。首个候选 `v4.0.0-zh.1.rc.1` 基于上游 4.0.0 之后的 `0345ec513bde7f05ad3148548ac30401f2b6f7a7`，设置 prerelease，不覆盖 Latest。
- 保持上游 Windows IFW、portable ZIP、Linux AppImage、Debian 四种格式；文件末尾增加 `-zh-CN`，只提供实际验收的 x64/x86_64/amd64。旧候选的三格式原包不改动。
- `4.0.0-zh.1.rc.1` 为应用与下载名 SemVer。Debian 映射为 `4.0.0~zh.1~rc.1-1`，使候选排在正式版之前。IFW只允许数字组件，映射为 `4.0.0.1.0.1`（基础版、汉化修订1、候选阶段0、序号1）；这不是另一个应用版本。将来正式阶段使用1，不能倒退覆盖。
- `zh-4x-ci.yml` 仍仅测试。`zh-4x-packages.yml` 只生成候选并验收，不写 Release。`zh-4x-publish.yml` 由人工确认最终截图后提升已验原包且验证源码SHA、流程SHA、所有验收任务与SHA256。
- 上游4.0.0正文只有 Full Changelog 链接，发布时完整保留该原文，再解释快照、汉化、独立BIN插件和验证边界。

`-zh.N` 本身在 SemVer 中仍属于预发布标识，即使没有 `.rc.N` 也不能当作正式版。
正式 4.1.0 使用 `4.1.0+zh.1`，tag `v4.1.0+zh.1`，Debian `4.1.0+zh.1-1`，
IFW `4.1.0.1.1.0`；`+zh.1` 是构建元数据，不影响 SemVer 优先级。
后续正式修复须递增真实版本并准确记录上游基线，不靠 `+zh.2` 伪造升级。
正式发行设置 `prerelease=false`，通过草稿原包验收后公开并设为 Latest；候选保持 `prerelease=true` 且不改变 Latest。
所有草稿都不设 Latest。旧标签、资产和已发布字节仍不可变。

当前默认分支为 `zh-CN-4.x`。`zh-source-sync.yml` 在默认分支提供独立的源码同步入口；
它只更新两条开发线，不执行原生构建、稳定晋级、标签或发布。手动运行默认仅本地验证，
定时运行每日 03:23 UTC 尝试正常推送；冲突或验证失败保留原开发分支并报告。
3.x 与 4.x 使用各自同步逻辑，不合并两代历史；旧 3.x 发布流程不由此入口调用。
4.x 发布可在全部候选验收和截图审阅通过、普通合并完成后，显式首次创建
`zh-CN-4.x-ci/publish-accepted-v4-0-0-zh-1-rc-1-run-RUN-attempt-ATTEMPT` 指向精确已验源码；该专用分支会触发发布。
创建该 ref 就是最终视觉审阅确认，未经确认不得创建。每版本使用新后缀；旧 ref 不复用、不重写，普通后续 push 不发布。工作流只接受 ref 指定的同 SHA 成功候选 run ID 和 attempt，不自动选择后续重跑，
同时验证稳定分支树相同、标签尚不存在、下载原包校验通过，并在发布后复核旧版未变。候选要求 Latest 未变，正式版要求 Latest 精确指向本次正式 Release。

## 4.1.0 标签锁定发行

应用基线必须为官方 `4.1.0` 的 `1b8fb491f56cc185ae395e2c7a0561443ad18d07`。
正在前进的开发线不直接贴旧标签。独立发行主题分支保留公开祖先，显式排除 tag 后功能，
保留已审阅汉化与发行补丁；发布晋级普通合并进入稳定线，不回退开发线，不改写镜像。
固定范围记录见 `docs/localization/RELEASE-4.1.0-INTEGRATION.md`。

首次候选通过首次创建 `zh-CN-4.x-ci/release-candidate-4-1-0-zh-1` 触发。
打包工具锁修复后的新候选使用独立的 `zh-CN-4.x-ci/release-candidate-4-1-0-zh-1-r2`，
不重写首轮源码身份或把旧 run 当作新提交的验收；两者仍仅在首次创建时构建，不发布。
最终验收须有两种 Windows 格式、两版 Ubuntu 各两种 Linux 格式的六份完整报告，
每种三语言，合计18张实际截图；portable 使用独立干净runner，不借用IFW安装目录。
审核截图后，首次创建 `zh-CN-4.x-ci/publish-accepted-v4-1-0-plus-zh-1-run-RUN-attempt-ATTEMPT`，
只提升指定成功 run/attempt 的同一原包。`+` 保留于资产名，上传query编码 `%2B`，服务端名称必须精确相符。
升级检查固定走本仓同主版本手动下载；稳定版拒绝候选，不启用上游APT/IFW/conda/Web发布。
旧rc.4无法识别新的正式标签形状，发行说明提供手动下载安装迁移步骤。

CSV 运行提示与诊断修复使用新的
`zh-CN-4.x-ci/release-candidate-4-1-0-zh-1-r3` 候选入口。必须重新通过全部原生、
原包与视觉门禁，以及暂存后真实 CSV/FileLoader 三语回归；不复用 r2 的 run、
测试结论或产物，r2 原始证据保留。该入口只构建验收，不创建 tag 或 Release。

## 上游源码映射

官方及本仓的 PJ3 维护线均为 `main-3.x`，PJ4 维护线均为 `main`。
纯镜像仅从对应上游分支快进，不混入汉化或维护提交；缺失源 ref、分叉或目标并发变化时停止更新，不强推。
源码同步分别将官方 `main-3.x` 合入 `zh-CN-dev`、官方 `main` 合入 `zh-CN-4.x-dev`，
保留本地自动化与汉化历史。源码冲突必须另行审阅，不通过改映射覆盖解决。
默认分支继续为 `zh-CN-4.x`。镜像改名不改变汉化稳定/开发线、版本、标签或候选包；
既有待验候选继续固定原源码与流程 SHA，维护变更须与发行 PR 分别审阅。

## 开发快照原包验收

`zh-4x-packages.yml` 显式使用 `--development-candidate` 构建并验收开发快照。
应用仍使用 `versions.env` 中的 `4.x.y-zh.N.dev.K`，不自动转换为 rc 或正式版。
例如 `4.1.0-zh.1.dev.3` 的 Debian 版本为 `4.1.0~zh.1~dev.3-1`，
IFW 为 `4.1.0.1.0.0.3`；额外数字组件让开发阶段低于既有 rc 映射，原发行映射不变。
IFW 使用[官方数字组件格式](https://doc.qt.io/qtinstallerframework/ifw-component-description.html)。
候选仍必须通过四种格式、六份干净环境报告、三语言及18张截图和原包哈希校验。
开发包及最终清单标记 `publishable=false`，清单没有发布标签（`tag=null`）；
即使自动验收全部通过，也不能提升为 Release。默认版本映射和发布入口继续拒绝 `.dev`。
准备发行必须另行确定真实版本、提交并重新验收该精确版本的原包。
