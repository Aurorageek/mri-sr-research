# 研究记录归档

- [stage1-3-run-records.zip](stage1-3-run-records.zip)：原仓库已跟踪的 684 份 CSV/JSON，包含训练/验证曲线数据、元数据、运行批次及评价记录。
- [provenance.json](provenance.json)：来源提交、复制文件的前后 SHA-256、压缩包及每个成员的 SHA-256，以及省略的旧文件列表。

```bash
python scripts/verify_release.py
python scripts/restore_run_records.py
```

从项目根目录运行。还原脚本仅写入 `empirical_study/logs/`，跳过内容相同的文件，拒绝覆盖内容不同的文件。压缩包不包含模型权重、MRI、私有映射或本地 Stage 4 运行日志。使用压缩归档是为了保留可追溯记录，同时简化日常浏览。
