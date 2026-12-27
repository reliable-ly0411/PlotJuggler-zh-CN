# PlotJuggler 4.1.1-zh.1.rc.1 · 中文 + ArduPilot BIN（预发布）

**历史发布补充说明**　根据 2026-11-25 的中文预发布版发布记录及对应源码整理。本版采用 4.1.0 之后的开发快照。可拖动图表标签调整顺序，3D 场景可在 ROS 工作区和首选项指定的目录中查找机器人包。

[本版 README](../../README-4.1.1-zh.1.rc.1.md) · [安装与使用](INSTALL-4.1.1-zh.1.rc.1.md) · [原发布页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.1-zh.1.rc.1)

## 版本与来源

| 来源 | 标签 | 源码提交 |
| --- | --- | --- |
| 上游正式基线 | [`4.1.0`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.1.0) | [`1b8fb491f56c`](https://github.com/PlotJuggler/PlotJuggler/commit/1b8fb491f56cc185ae395e2c7a0561443ad18d07) |
| 实际上游快照 | 无独立正式标签 | [`a7814caa0c20`](https://github.com/PlotJuggler/PlotJuggler/commit/a7814caa0c20c6115613e71638fe61ccadd6131c) |
| 中文预发布版 | [`v4.1.1-zh.1.rc.1`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/tag/v4.1.1-zh.1.rc.1) | [`5c66b514fb75`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/5c66b514fb75f507d721e6717c0cef4d415ae43e) |

上游基线为 [`4.1.0`](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.1.0) 之后的快照 [`a7814caa0c20`](https://github.com/PlotJuggler/PlotJuggler/commit/a7814caa0c20c6115613e71638fe61ccadd6131c)，源码版本为 `4.2.0`。上游没有 `4.1.1` 正式标签。快照也早于正式 `4.2.0`。预发布版未替换当时的 Latest。

<details>
<summary>源码、插件与包内版本</summary>

- 汉化提交 [`5c66b514fb75f507d721e6717c0cef4d415ae43e`](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/commit/5c66b514fb75f507d721e6717c0cef4d415ae43e)，文件树 `5b2743b078ae468dd36f428c59ddee4d0a2b3c0c`。
- 实际上游提交 [`a7814caa0c20c6115613e71638fe61ccadd6131c`](https://github.com/PlotJuggler/PlotJuggler/commit/a7814caa0c20c6115613e71638fe61ccadd6131c)。[源码基线记录](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/5c66b514fb75f507d721e6717c0cef4d415ae43e/docs/localization/upstream-baseline.json)
- Qt `6.12.0`，宿主 SDK `1.1.0`。独立 BIN 插件 `1.3.0-pj4.rc.1` 固定在 [`bda1161851395ba3c7499546fdabb4269ffc8ff2`](https://github.com/reliable-ly0411/plotjuggler-apbin-plugins/commit/bda1161851395ba3c7499546fdabb4269ffc8ff2)。
- DEB 包内版本为 `4.1.1~zh.1~rc.1-1`，Windows 离线安装器（IFW）组件版本为 `4.1.1.1.0.1`。DEB 公开文件名将包内版本的 `~` 映射为 `.`。

</details>

这是较早的正式基线说明。该快照没有单独的上游发布正文。以下保留[上游 4.1.0 发布说明](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.1.0)全文。Issue 和 PR 引用采用单向链接。上游介绍的其他平台和分发渠道不属于本版中文包的交付范围。

<details>
<summary>上游 4.1.0 发布说明（全文）</summary>

> # PlotJuggler 4.1.0
>
> PlotJuggler 4.1 is a large release. It covers 171 commits since 4.0.0. The main changes:
>
> - **Native GPU rendering everywhere.** Plots, the 3D scene and the media viewer now render through Qt's RHI. They use Direct3D 11 on Windows, Metal on macOS, OpenGL/Vulkan on Linux and WebGL2 in the browser.
> - **Derived objects and Custom Topics.** Luau and Python scripts can now produce point clouds, 3D scene entities, image annotations, voxel grids and plottable series from recorded objects. All of this is managed in the new **Custom Topics** panel.
> - **Custom Widget panels.** Docks whose content is a Qt widget provided by a Widget plugin.
> - **PlotJuggler in the browser** at **[app.plotjuggler.io](https://app.plotjuggler.io)**, with ready-to-open sample datasets.
> - **New ways to install:** a conda package for RoboStack users, a Nix flake, a portable Windows ZIP, an apt repository and Windows auto-update.
> - **Qt 6.12 LTS**, plus many correctness and performance fixes in the data store (large-file import is up to ~3x faster).
>
> ---
>
> ## ✨ New features
>
> ### Rendering
> - **QRhi renderer for every GPU view.** The Scene3D view, the plot canvas and the media viewer use the platform's native graphics API:
>   - Direct3D 11 on Windows, with Qt falling back to WARP.
>   - Metal on macOS, with a probe that falls back to OpenGL.
>   - OpenGL on Linux and WebGL2 in the browser.
>
>   `PJ_GRAPHICS_API` overrides the choice at run time for diagnostics. The plot canvas is faster than the previous OpenGL canvas on large static, streaming and zoom/pan workloads. If its GPU pipelines cannot be created, it falls back to the raster canvas.
>
> ### Derived objects, scripting and Custom Topics
> - **Custom Topics panel** (replaces "Custom Series"):
>   - It lists transform outputs, the object outputs of on-demand recipes and the number columns of scripted series.
>   - Each row shows its owner's badge and its compute state (computing, lag, errors, findings).
>   - A series replaying over a recording shows a cancellable progress bar. Stopping keeps the rows already computed.
>   - Deleting a recipe is an undoable step. A recipe owned by another plugin, or one that other recipes depend on, is protected.
>   - "+" and the pencil open the editor extension that declares the `custom_topics_editor` capability (for example the Transform Editor).
> - **On-demand recipes.** Scripts run off the GUI thread on a worker pool and are evaluated at the cursor, at the live edge while streaming, or over a window or instant. Results are cached and computed upstream first along the recipe graph. A result that becomes stale keeps showing the previous one until the new one is ready.
> - **Inputs** can be point clouds, images, depth, video frames, string and number series, and TF.
> - **Script outputs:**
>   - `pj.scene`: spheres, cubes, text and line strips.
>   - `pj.annotations`: points, circles and text over images.
>   - `pj.cloud`: point clouds with xyz, xyzi and xyzrgb presets.
>   - VoxelGrid builders and voxel downsampling.
>   - Image and depth operations.
>   - Plottable number series.
> - **Luau and Python** are both supported. Python runs in an embedded interpreter with a strict sandbox profile, memory caps and a watchdog. Each run gets a fresh namespace, and a script is compiled once.
> - **Series compute the visible range first,** then backfill the rest of the recording. Plots say when a series is not computed yet.
> - **Scene layers on derived topics** explain why they are empty (missing input, error), show the compute lag and frame findings.
> - **Marker rules run off the GUI thread.**
>   - An "Automatic" reload brake coalesces input changes.
>   - Plots show a "Computing markers…" / "Marker rule failed" note while the markers stay drawn.
>   - A cancelled run stops its script.
>   - Marker topics are recognised by their metadata instead of their names.
> - **Layouts** save and restore on-demand recipes. Recipes that did not change stay live across an undo or a layout reload instead of being recomputed.
>
> ### Plugins and extensions
> - **Custom Widget panels:** a dock that hosts a Qt widget created by a Widget plugin.
>   - The panel wires series to the widget's named inputs and pushes values at the tracker time.
>   - The panel is saved in the layout.
>   - If the plugin is missing or fails, the panel shows a placeholder with the reason and keeps the layout entry.
> - **Plugins can embed live 2D/3D scene views** in their dialogs and panels.
> - **Plugins can create their own 3D/2D tabs,** attach object topics to them and focus them.
> - **Catalog snapshot v2** gives plugins every object, derived and marker topic, with its metadata and time range.
> - **Feature catalog service** (`pj.feature_catalog.v1`) tells a plugin what this PlotJuggler build and its installed extensions offer.
> - **Drag and drop onto plugin panels:**
>   - Object topics drop by name, or as `source:topic` when two datasets share the name.
>   - The drop says which data source it came from.
>   - `CameraInfo` rows can be dragged to plugin panels.
> - **Plugin file pickers** open at the folder and file name the plugin suggests ([Issue 1453](https://redirect.github.com/PlotJuggler/PlotJuggler/issues/1453)).
> - **Plugin chart previews** (Anomaly Detector, FFT, Transform Editor) pan live, and wheel zoom-out stops at the data extent.
> - SDK moved to **plotjuggler_sdk 0.39.0**.
>
> ### Scene 2D / 3D
> - **Scene2D:**
>   - Dropping a full-frame image, depth or video onto a dock **replaces the background** instead of stacking another one. Overlays keep stacking.
>   - **View rotation** of 0°, 90°, −90° or 180°, saved in the layout. Text labels stay upright.
>   - Zoom and pan keep the image point under the cursor when the image is letterboxed.
> - **Scene3D:**
>   - Robot meshes loaded over http(s) also fetch their textures.
>   - Cloudini V4–V6 point clouds decode (Cloudini 1.4.1).
> - **TF:**
>   - Each sample keeps both its header stamp and its log time, so objects are placed with the transform of their own instant.
>   - Identical republished transforms are no longer stored.
> - **Mixed-dataset layouts.** A layout whose scene saved topics from two datasets now binds to the first saved dataset, whatever the load order. The other dataset's elements are refused visibly.
>
> ### Application
> - **File → Open Data File...** (Ctrl+O).
> - **System title bar by default.** The custom frameless look is now an option: Preferences → Appearance → "Frameless window". On Windows and macOS the title bar follows the app's light/dark theme.
> - **Command line:** repeatable `-d/--datafile` options and positional file paths. The files finish loading before an optional layout (`-l`), and they replace the sources saved in that layout.
> - **Update check** asks the install's own channel:
>   - Debian package: `apt-cache policy`.
>   - Windows installer: the maintenance tool, with an "Update now" link.
>   - Other installs: GitHub releases.
> - **X/Y wheel zoom:** holding X or Y while scrolling over the focused plot zooms only that axis.
> - **State Transitions** accepts float columns that only ever held whole numbers (for example JSON integers parsed as double).
> - **Linked time ranges** are kept when a new plot is added ([PR 1437](https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1437)).
> - **Diagnostics:** file-loader failures and plugin warnings now reach the diagnostics bell and `--dump-diagnostics`.
> - **Streaming:** a derived node that falls behind the retention window skips to the live edge and records the gap.
>
> ### PlotJuggler in the browser (WebAssembly)
> - **Hosted at [app.plotjuggler.io](https://app.plotjuggler.io).**
> - **Welcome dialog with samples:**
>   - Built-in filters on a Nissan Leaf drive.
>   - A Franka FR3 arm.
>   - ANYmal walking the GrandTour forest trail (cameras, lidar, robot model).
>   - A Boreas self-driving city drive (camera, 128-beam lidar, car model).
>   - "Upload your own…".
> - **Deep links and hosted layouts:**
>   - `?preset=<id>` opens a sample directly; its recordings are fetched while the app boots and kept in the browser cache for later visits.
>   - Layouts can be opened by URL.
>   - A robot can serve the app next to `plotjuggler_bridge` and stream live with no setup dialog.
> - **Feature parity with the desktop:**
>   - Video playback (FFmpeg/dav1d), Scene2D, Scene3D and on-demand Python scripts.
>   - Firefox support.
> - **Loading:**
>   - PlotJuggler's own loading page with real download progress, and a warning before downloading on phones.
>   - A clear message when the browser cannot isolate the page.
> - **Memory:** about 52% lower (the 261 MB Boreas sample: wasm heap 1084 → 443 MiB).
>
> ### Packaging and distribution
> - **conda package for RoboStack users** (Jazzy, Kilted), on the prefix.dev `plotjuggler` channel.
> - **Nix flake** (community-maintained) for a native Linux build ([PR 1423](https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1423), thanks @mevatron).
> - **Portable Windows ZIP** next to the installer.
> - **apt repository and Windows auto-update channel.**
> - Documentation for direct builds, offline dependency preparation and migration ([PR 1442](https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1442)).
>
> ---
>
> ## ⚡ Performance
> - **Faster import.** Large files load up to ~3x faster after a hash-collision fix on the append hot path. A 1.07 GB PX4 ULog drops from 79 s to 37 s, or from 62 s to 21 s with bound appends.
> - **Smaller float columns.** Float columns that only hold whole numbers are stored frame-of-reference encoded.
> - **Marker rules** copy their input series in linear time instead of quadratic: a 50k-sample series takes milliseconds instead of ~7 s.
> - **Luau scripts** reuse one sandboxed state per thread, about 7x faster per run. A 36k-row series replay goes from 1.09 s to 0.40 s.
> - **Retention eviction** is linear; Python list views are reused; video frames convert to RGB faster.
> - **Scene3D:**
>   - Point-cloud uploads no longer copy the batch.
>   - Markers are cached per layer.
>   - 10M-point clouds render at parity with the previous renderer.
> - **Browser:** downloads are hashed with a single WebCrypto digest (Boreas sample 7.8 → 6.7 s to data).
>
> ---
>
> ## 🐛 Bug fixes
> - **Plots stayed empty after a dataset reload or replace** ([Issue 1456](https://redirect.github.com/PlotJuggler/PlotJuggler/issues/1456)).
> - **A record was dropped when a field changed type** (e.g. a JSON integer becoming 1.5). Values are now converted when the conversion is exact. Otherwise only that field is null, and the rest of the record is kept ([Issue 1427](https://redirect.github.com/PlotJuggler/PlotJuggler/issues/1427)).
> - **File dialogs froze for over a minute** when the start folder was on an unreachable network drive. They now fall back to the home folder after 2 s ([Issue 1446](https://redirect.github.com/PlotJuggler/PlotJuggler/issues/1446)).
> - **Moved or copied layouts:** a layout folder moved or copied together with its data now keeps its data, scenes and robot model.
> - **Generic layouts:**
>   - Marker generators follow their dataset when a layout moves.
>   - A generic marker rule with no inputs binds.
>   - On-demand recipes restore when the layout is opened on another recording.
> - **Recipe chains:** chaining recipes in the Transform Editor no longer fails with "unknown input" when an input is dataset-qualified.
> - **Crashes on quit:**
>   - While a video was playing in Scene2D.
>   - With Scene2D video docks open (docks are now destroyed before plugins unload).
>   - From the Marketplace window outliving its manager.
> - **XY curves:** creating an XY curve from a previewed topic crashed ([PR 1433](https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1433)).
> - **Playback:**
>   - The step control stopped working after the range changed ([PR 1443](https://redirect.github.com/PlotJuggler/PlotJuggler/pull/1443)).
>   - Playback controls and scene settings give clearer feedback.
>   - Deferred depth drops are validated.
> - **Plot behaviour:**
>   - A plot fitted before it had data now frames its rows once data arrives.
>   - The topic streaming menu no longer gets in the way of right-dragging two selected series to make an XY plot.
> - **Scene2D:**
>   - A restored dock with no other GPU view in the window showed a black view.
>   - Odd-sized 4:2:0 video (e.g. AV1) had shifted chroma, on both the CPU and GPU paths.
>   - Hardware-decoded video lost its colour tags, and full-range video lost its range.
>   - A vertically panned image was clipped incorrectly.
> - **Data store:**
>   - Null handling in constant-encoded chunks.
>   - Precision above 2^53.
>   - Partial Arrow batches.
>   - Locking in dataset merges.
>   - Retention floors.
>   - Several ObjectStore lifetime issues (a double free on a rejected lazy push, destruction under locks, merges of mismatched payload encodings).
> - **Derived transforms** skip null input cells instead of treating them as 0 or "".
> - **Python:** a failed Python startup stays failed, reports its cause and frees the interpreter lock.
>
> ---
>
> ## 🔧 Internal changes and refactoring
> - **Toolchain:**
>   - **Qt 6.12.0 LTS** and **Emscripten 5.0.5**.
>   - One Qt pin shared by the desktop and browser builds.
>   - Qwt is built from source everywhere.
> - **Dependencies:** plotjuggler_sdk 0.34.1 → **0.39.0**, Cloudini 1.4.1, refreshed `conan.lock`.
> - **Renderer:**
>   - The legacy OpenGL Scene3D renderer and the separate browser layer/dock forks (~12k lines) are deleted.
>   - One layer set, and one pass per layer family, behind a single contract.
>   - Shader packs are baked for every backend and hash-checked at configure time.
> - **New `pj_tf` module:** a Qt-free TF library. `TransformService` moved to `pj_runtime`, and TF snapshots are immutable (copy on write).
> - **Engines** are named by their trigger: `DerivedEngine` → `IncrementalEngine` and `MarkerService` → `BatchEngine`. The new on-demand stack:
>   - `EnginePool`, a worker pool plus a Python lane.
>   - `RecipeGraph`, `ResultHistory`, `InputStager`, `NodeScheduler`, `OnDemandService`, `GridRunner` and `SeriesRunner`.
>   - The ObjectStore gains atomic multi-topic bundles.
> - **Persistence:** derived-recipe persistence moved out of `MainWindow` into `DerivedObjects`.
> - **One embedded Python interpreter,** with cooperative limits, shared by filters and on-demand scripts.
> - **Browser code:**
>   - One size-capped fetch (`fetchBytesWithLimit`) and a streaming `BrowserFetch` that works around a Qt WebAssembly network leak.
>   - One HTTP contract shared by the dev server and the Cloudflare Worker.
> - **Browser licensing:** the bundle is distributed under GPL-3.0 (it statically links Qt's WebAssembly plugin). Licences are listed in About, and a source offer ships with each deployment. The desktop app stays MPL-2.0.
> - **Build:**
>   - `build.sh` caps parallel jobs by available memory (`PJ_BUILD_JOBS` overrides).
>   - It links with mold when installed.
>   - A pre-commit rule rejects `near`/`far` identifiers, which `windows.h` defines as macros.
> - **Tests and CI:**
>   - `PJ_REQUIRE_GPU_TESTS=1` makes GPU-availability skips fail on CI.
>   - Point-cloud golden images run in CI.
>   - Several flaky tests fixed.
>   - The Pixi, WASM, Sanitizers and macOS lanes run nightly, only when main moved.
>   - Faster macOS, Linux and WASM lanes.
> - **Docs:**
>   - Slimmer agent-facing `CLAUDE.md` files.
>   - New `ARCHITECTURE.md` files for `pj_app`, `pj_runtime` and `pj_plotting`.
>   - The derived-objects design docs turned into a maintenance reference.
>
> ---
>
> **Contributors:** @facontidavide, @Alvvalencia, @mevatron (first contribution 🎉)
>
> **Full Changelog**: https://github.com/PlotJuggler/PlotJuggler/compare/4.0.0...4.1.0

</details>

## 本版改动

- 该快照还调整了深色主题下日志行的显示、时钟时间跟踪和图表标签复制的撤销操作。
- 与上一个中文正式版相比，宿主 SDK 升至 `1.1.0`，随包 BIN 插件升至 `1.3.0-pj4.rc.1`。汉化版本号中的 `4.1.1` 用于标识本仓预发布序列。

快照源码可查阅[图表标签排序](https://github.com/PlotJuggler/PlotJuggler/commit/f31c0f707b7e9732edce0156ba217b42845b0a66)、[机器人包查找](https://github.com/PlotJuggler/PlotJuggler/commit/ca0054f6b32e08398ec60d1e9dddd4c03e09c7ba)、[主题与撤销修复](https://github.com/PlotJuggler/PlotJuggler/commit/a7814caa0c20c6115613e71638fe61ccadd6131c)。

按[随包清单生成脚本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/5c66b514fb75f507d721e6717c0cef4d415ae43e/packaging/localization/prepare_payload.py)统计，Windows 包含 26 个官方插件和独立 BIN 插件。Linux 另含助手和 ROS 2 订阅插件。这是打包清单，实际加载情况取决于运行环境。

## 下载与校验

| 平台 | 格式 | 下载文件 |
| --- | --- | --- |
| Ubuntu x86_64 | AppImage | [PlotJuggler-4.1.1-zh.1.rc.1-x86_64-zh-CN.AppImage](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.1.1-zh.1.rc.1/PlotJuggler-4.1.1-zh.1.rc.1-x86_64-zh-CN.AppImage) |
| Ubuntu amd64 | DEB | [plotjuggler4_4.1.1.zh.1.rc.1-1_amd64-zh-CN.deb](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.1.1-zh.1.rc.1/plotjuggler4_4.1.1.zh.1.rc.1-1_amd64-zh-CN.deb) |
| Windows x64 | 便携 ZIP | [PlotJuggler-4.1.1-zh.1.rc.1-Windows-x64-portable-zh-CN.zip](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.1.1-zh.1.rc.1/PlotJuggler-4.1.1-zh.1.rc.1-Windows-x64-portable-zh-CN.zip) |
| Windows x64 | 离线安装器 | [PlotJuggler-4.1.1-zh.1.rc.1-Windows-x64-zh-CN.exe](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.1.1-zh.1.rc.1/PlotJuggler-4.1.1-zh.1.rc.1-Windows-x64-zh-CN.exe) |

校验清单为 [SHA256SUMS.txt](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/releases/download/v4.1.1-zh.1.rc.1/SHA256SUMS.txt)。下列大小和 SHA-256 来自当时的发布记录，整理时未重新下载或计算原包哈希。

<details>
<summary>四个原包的历史校验值</summary>

| 文件 | 字节数 | SHA-256 |
| --- | ---: | --- |
| `PlotJuggler-4.1.1-zh.1.rc.1-x86_64-zh-CN.AppImage` | 179,927,544 | `33b904b49e505ba31ef25fd353c05feda4318ac40aee9b2effe35085bd1e633a` |
| `plotjuggler4_4.1.1.zh.1.rc.1-1_amd64-zh-CN.deb` | 137,967,620 | `de2b013912ce2eaa4d5bd5b3d9a0a9265ce3d6ba5779811aa3cf48b486607c41` |
| `PlotJuggler-4.1.1-zh.1.rc.1-Windows-x64-portable-zh-CN.zip` | 162,451,973 | `ab2425e664d75911c6465c09cd644635cff1769841a602b47518090915651c5f` |
| `PlotJuggler-4.1.1-zh.1.rc.1-Windows-x64-zh-CN.exe` | 147,692,675 | `cd58090c0ce4601c9c5bc5a385f58e39324968005c14c8246edbe36a2f942238` |

</details>

## 安装与使用

请使用文件名中带 `4.1.1-zh.1.rc.1` 的附件。上游快照中显示的 `4.2.0` 不适用于本版安装命令。

校验后运行 AppImage、安装 DEB、完整解压便携 ZIP 或运行离线安装器。新配置默认使用简体中文。在首选项中可切换至繁體中文（台灣）或 English，重启应用后生效。打开 CSV 或 ArduPilot DataFlash（`.BIN`）后，将数值字段拖入图表。

[查看安装命令与校验步骤](INSTALL-4.1.1-zh.1.rc.1.md)。

## 测试结果

[GitHub Actions 运行 45587534414](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/actions/runs/45587534414) 的提交与汉化标签一致。第 1 次运行的 7 个任务全部成功，4 个干净环境验收任务覆盖 6 种系统与格式组合。

| 自动验收环境 | AppImage | DEB | 离线安装器 | 便携 ZIP |
| --- | --- | --- | --- | --- |
| Ubuntu 22.04 容器 | 通过 | 通过 | — | — |
| Ubuntu 24.04 容器 | 通过 | 通过 | — | — |
| Windows Server 2022 x64 | — | — | 通过 | 通过 |

[构建与验收流程](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/5c66b514fb75f507d721e6717c0cef4d415ae43e/.github/workflows/zh-4x-packages.yml)在两个打包任务中通过实际 FileLoader 验证了重建的 CSV 插件。最后的 `release-manifest` 任务成功将四个原包与对应的干净环境验收报告关联。

[Ubuntu 验收脚本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/5c66b514fb75f507d721e6717c0cef4d415ae43e/packaging/localization/verify_linux.sh)在两个版本的容器内分别运行 AppImage 并安装 DEB。[Windows 验收脚本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/5c66b514fb75f507d721e6717c0cef4d415ae43e/packaging/localization/verify_windows.ps1)在独立任务中安装、验证并卸载 IFW 包，另行解压和验证原始便携 ZIP。

[后续版本首页](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/9cd0c9bd7d91dfd7a771c31b62df49eb72ada2c2/README.md)另有 Ubuntu 两版原包的验收记载。上表的 Windows 结果取自该快照对应的运行。

[发布流程](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/5c66b514fb75f507d721e6717c0cef4d415ae43e/.github/workflows/zh-4x-publish.yml)和[原包检查脚本](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/5c66b514fb75f507d721e6717c0cef4d415ae43e/packaging/localization/verify_package.py)要求三种语言的截图，并检查 CSV 路径、公开 BIN 样例的 1,940 条数值序列和曲线显示。任务状态未列出逐用例通过数、跳过数或各张截图的审阅结论。这份记录不能确认人工目视结果、ULog 导入或 Windows 11 兼容性。

汉化提交中的[简体中文](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/5c66b514fb75f507d721e6717c0cef4d415ae43e/pj_app/translations/plotjuggler4_zh_CN.ts)和[繁體中文（台灣）](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/blob/5c66b514fb75f507d721e6717c0cef4d415ae43e/pj_app/translations/plotjuggler4_zh_TW.ts)主程序翻译目录各有 2,238 条活跃消息，未完成条目为 0。此统计不涵盖所有第三方插件界面。

## 已知问题与备注

- 本版只对应所列快照。请勿按上游 4.2.0 正式版的功能清单或其安装包推断本版行为。
- Windows 离线安装器未签名。ROS 2 订阅需要另行配置 ROS 2。实体 GPU 和特殊缩放组合不在常规安装验收范围内。
- 3.x 的 Qt 5 插件无法直接加载。旧布局迁移前请保留备份。此版仅提供上述 Windows 与 Ubuntu 桌面包。
