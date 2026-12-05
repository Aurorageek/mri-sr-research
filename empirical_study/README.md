# 正式实验

[项目首页](../README.md) · [阶段索引](../docs/EXPERIMENTS.md) · [复现指南](../docs/REPRODUCIBILITY.md)

| 目录 / 文件 | 用途 |
|---|---|
| [configs](configs/) | Stage 1–4 配置、受试者划分与冻结哈希 |
| [scripts](scripts/) | 原实验的准备、训练、评价、统计和作图实现 |
| [results](results/) | 逐受试者测量、配对统计、运行清单和环境记录 |
| [reports](reports/) | 协议、文献审计、阶段报告及最终总报告 |
| [figures](figures/) | 正式定量图，PNG 与 PDF |
| [tests](tests/) | 数值、数据泄漏、退化模型与配对统计检查 |
| [CURRENT_STATUS.md](CURRENT_STATUS.md) | 各阶段完成情况 |

最新入口：[Stage 4](reports/STAGE4_REPORT.md) · [来源敏感性](reports/SOURCE_SENSITIVITY_REPORT.md) · [英文总报告](reports/EMPIRICAL_STUDY_FINAL_REPORT.md)。

训练日志按需从[归档](../artifacts/README.md)还原到 `logs/`。MRI 与检查点保留为本地运行输入/输出。原流程读取旧 Git 历史和本地依赖的部分，请按复现指南执行。
