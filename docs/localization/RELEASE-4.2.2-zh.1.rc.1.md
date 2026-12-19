# PlotJuggler 4.2.2-zh.1.rc.1 · 内部候选未发布

上游标签为 [4.2.2](https://github.com/PlotJuggler/PlotJuggler/releases/tag/4.2.2)。本候选提交为 `bc66a307e225b83ec6eb8955d5bcf4f760829924`。没有公开标签、安装包或下载链接。

Ubuntu 24.04 的 FileLoader 回归测试确认，单文件导入完成时重复通知图表，多条目导入的两个数据集发出了六次通知。在通知回调中立即关闭加载器时，单文件和多条目测试都发生了段错误。因此停止发布该候选，修复通知次数和关闭时序后，以 [4.2.2-zh.1.rc.2](RELEASE-4.2.2-zh.1.rc.2.md) 重新验收。
