# 实验索引

[返回首页](../README.md) · [复现指南](REPRODUCIBILITY.md)

| 阶段 | 研究内容 | 协议 | 报告 | 数据 / 图 |
|---|---|---|---|---|
| Stage 1 / RQ1 | Sinc、Frozen、Adapted、Scratch，8 例 | [协议](../empirical_study/EXPERIMENT_PROTOCOL.md) | [RQ1](../empirical_study/reports/RQ1_REPORT.md) | [逐例数据](../empirical_study/results/RQ1_per_subject.csv) |
| Stage 2 / RQ2–3 | r=2/4；L1、Haar、Fourier | [协议](../empirical_study/reports/STAGE2_PROTOCOL.md) | [Stage 2](../empirical_study/reports/STAGE2_REPORT.md) | [图索引](../empirical_study/reports/STAGE2_FIGURES.md) |
| Stage 3 / RQ4–5 | 无/有层间隙；采集匹配；EDSR/WDSR | [协议](../empirical_study/reports/STAGE3_PROTOCOL.md) | [Stage 3](../empirical_study/reports/STAGE3_REPORT.md) | [图索引](../empirical_study/reports/STAGE3_FIGURES.md) |
| Stage 4 | 原配置在 24 例新受试者上验证 | [协议](../empirical_study/reports/STAGE4_PROTOCOL.md) | [Stage 4](../empirical_study/reports/STAGE4_REPORT.md) | [逐例数据](../empirical_study/results/stage4_subject_metrics.csv) · [图索引](../empirical_study/reports/STAGE4_FIGURES.md) |
| 来源敏感性 | 12 个目标，三个预训练来源 | [Stage 4 协议](../empirical_study/reports/STAGE4_PROTOCOL.md) | [补充报告](../empirical_study/reports/SOURCE_SENSITIVITY_REPORT.md) | [来源统计](../empirical_study/results/stage4_source_statistics.csv) |

## 结果文件的含义

- `RQ*_per_subject.csv`：原始探索队列的逐受试者结果。
- `*_paired_differences.csv`：先在同一受试者内计算的差值。
- `*_summary.csv`、`*_paired_comparison.csv`：原始队列的描述与配对统计。
- `stage4_subject_metrics.csv`：8 + 24 人的 576 项主矩阵测量。
- `stage4_paired_statistics.csv`：原始、新增、合并及中心分组的配对统计；十项新增队列主要 PSNR 对比使用 Holm 校正。
- `stage4_run_matrix.csv`：运行状态、随机种子、方法、配置及复用来源；含预训练和补充单元，不能把总行数当作新队列评价数。
- `stage4_timing_exclusions.csv`：受中断影响而成对排除的拟合时间记录；准确性结果仍保留。
- `*_development*`、`*_pilot*`：开发和试运行记录，不属于正式测试结果。

配置、历史表格和科学计算代码保留原路径与冻结哈希。旧阶段报告中的运行路径描述的是原实验布局；整理版的复现方式以[复现指南](REPRODUCIBILITY.md)为准。
