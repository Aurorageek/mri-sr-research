# 整理版验证记录

日期：2026-12-05。执行环境：原工作站的 Python `mri` 环境。所有命令在整理版根目录运行，未使用原工作目录中的 MRI 或检查点作为新仓库的测试输入。

| 检查 | 实际结果 |
|---|---|
| `python scripts/verify_release.py` | 187 个迁移文件、684 个归档成员和 38 个冻结文件的 SHA-256 均一致；相对文档链接检查通过 |
| `python tests/test_dataset.py` | 11 通过 |
| `python tests/test_degradation.py` | 10 通过 |
| `python tests/test_losses.py` | 6 通过 |
| `python -m unittest discover -s empirical_study/tests -v` | 34 通过，1 项真实 MRI 集成测试因未提供输入而跳过 |
| `python scripts/reproduce_statistics.py` | 六张公开表逐项一致，详见下表 |
| `python scripts/restore_run_records.py`，连续两次 | 首次还原 684 个文件；第二次 684 个均相同，未再次写入 |
| 待提交清单及压缩包成员检查 | 无 MRI、权重、私有映射文件或匹配已知凭据格式的内容；还原日志被 Git 忽略 |

统计复核使用原统计函数和冻结配置，不覆盖已提交表格：

| 表格 | 复核行数 |
|---|---:|
| `stage4_paired_statistics.csv` | 648 |
| `stage4_paired_differences.csv` | 9,498 |
| `stage4_method_summary.csv` | 1,404 |
| `stage4_source_sensitivity.csv` | 144 |
| `stage4_source_statistics.csv` | 75 |
| `stage4_source_ranges.csv` | 60 |

整理版有 202 个跟踪文件，合计约 12.84 MiB，不含 Git 历史。原版本为 1,435 个、约 62.79 MiB。CSV/JSON 历史记录并未丢弃，而是压缩为一个可核验、可还原的文件。

此处报告的是整理版代码检查、来源校验及公开统计复核；未重新运行历史 GPU 训练，也未声称在缺少本地 MRI/检查点时完成完整运行谱系审计。
