# PlotJuggler 4.2.2-zh.1.rc.2 · 内部候选未发布

上游标签为 [4.2.2](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2)。本候选提交为 `c707ae88beb106c12f4cfd1117c0ff620d4e7eae`。没有公开标签、安装包或下载链接。

导入完成通知和关闭回调的六项回归连续十轮通过。另行构建独立测试时，CSV 测试仍引用迁移前的诊断头文件，BIN 导入测试缺少公共测试头文件的搜索路径。因此停止发布该候选，修复两个测试目标后，以 [4.2.2-zh.1.rc.3](RELEASE-4.2.2-zh.1.rc.3.md) 重新验收。
