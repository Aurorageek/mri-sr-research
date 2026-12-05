# MRI-SR Research

**Learning from the Image Itself: An Empirical Study of Self-Supervised MRI Super-Resolution**

基于 IXI-T1 的自监督 MRI 超分辨率实证研究。比较目标图像自适应、放大倍率、频域损失、采集模型匹配与骨干网络，包含原始 8 例探索实验和来自三个中心的 24 例独立验证。

**当前状态：Stage 1–4 已完成。** 独立队列的 432 项评价全部完成；另有 12 个目标、三个预训练来源的敏感性分析。本仓库是研究成果的整理版，实验来源、原始记录及整理范围见[迁移记录](docs/MIGRATION.md)。

## 从这里开始

| 目的 | 入口 |
|---|---|
| 阅读完整研究 | [英文总报告](empirical_study/reports/EMPIRICAL_STUDY_FINAL_REPORT.md) |
| 查看最新验证结果 | [Stage 4 报告](empirical_study/reports/STAGE4_REPORT.md) · [来源敏感性](empirical_study/reports/SOURCE_SENSITIVITY_REPORT.md) |
| 按阶段查找协议、结果和图 | [实验索引](docs/EXPERIMENTS.md) |
| 安装、检查和复现 | [复现指南](docs/REPRODUCIBILITY.md) |
| 查找早期探索和旧日志 | [历史实验](docs/HISTORY.md) · [训练记录归档](artifacts/README.md) |

## 主要结果

以下数值为新增 24 例验证队列的平均配对 PSNR 差值，单位 dB。完整置信区间、多指标比较和统计检验见报告。

| 问题 | 对照 | 结果 |
|---|---|---|
| RQ1：目标自适应 | Adapted − Frozen / Scratch | +0.123 / +0.171 |
| RQ2：倍率影响 | r=4 与 r=2 的自适应收益之差 | +0.035，95% CI 跨零 |
| RQ3：频域损失 | Haar / Fourier − L1 | −0.007 / +0.007，95% CI 均跨零 |
| RQ4：采集模型匹配 | Matched − Legacy，无 / 有层间隙 | +0.250 / +0.494，两组均 24/24 改善 |
| RQ5：骨干替换 | WDSR − EDSR，无 / 有层间隙 | +0.021 / −0.015；WDSR 时间与显存成本更高 |

![独立验证的主要配对效应](empirical_study/figures/stage4/fig02_primary_effects.png)

该实现研究 SMORE 启发的自监督方案和受控组件替换，并非完整复现 SMORE 或 ECLARE。数据来自模拟采集；原始 IXI-T1 本身具有各向异性，结果不构成临床验证。

## 目录

```text
mri-sr-research/
├── src/                 # MRI 读取、退化、指标、EDSR/WDSR 与自监督数据集
├── empirical_study/     # 正式研究：脚本、冻结配置、结果表、报告、定量图、测试
├── scripts/             # 环境检查、数据获取、归档还原、公开结果复核
├── tests/               # 核心数据与数值模块检查
├── docs/                # 实验索引、复现指南、历史与迁移说明
├── artifacts/           # 训练记录压缩包与逐文件 SHA-256 来源清单
└── requirements.txt     # 实验使用的依赖版本（PyTorch 另行安装）
```

## 快速核验

从仓库根目录运行。第一条命令仅依赖 Python 标准库；后续命令需要[实验环境](docs/REPRODUCIBILITY.md)。

```bash
python scripts/verify_release.py
python -m unittest discover -s empirical_study/tests -v
python scripts/reproduce_statistics.py
```

原始 MRI、私有受试者映射、重建体积、模型权重和逐次运行输出保留在本地。公开表格可直接复核 Stage 4 主分析；完整训练需要另外准备数据及历史运行依赖，详见复现指南。

## 数据与出处

数据来自 [IXI Dataset](https://brain-development.org/ixi-dataset/)。数据使用与署名请遵循其发布条款。方法来源与实现差异见[文献审计](empirical_study/reports/STAGE3_LITERATURE.md)。代码的原始提交与文件哈希记录在 [provenance.json](artifacts/provenance.json)；本次整理未新增软件许可证。
