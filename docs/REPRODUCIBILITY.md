# 安装与复现

[返回首页](../README.md) · [实验索引](EXPERIMENTS.md)

## 环境

已记录的运行环境为 Python 3.11.18、PyTorch 2.7.1+cu118、RTX 2080 Ti；其余版本见 [requirements.txt](../requirements.txt) 和 [environment.json](../empirical_study/results/environment.json)。这些是实验版本记录，并不意味着已验证所有其他操作系统或 CUDA 组合。

如果已有 `mri` 环境，直接激活。新环境先按本机硬件安装兼容的 PyTorch，再安装其余依赖：

```bash
python -m pip install -r requirements.txt
python scripts/check_env.py
python scripts/verify_release.py
```

`requirements.txt` 保留原实验版本，不会自动安装 PyTorch。统计复核不需要 GPU，但历史模块的导入仍需要 PyTorch。

## 不需要 MRI 的检查

```bash
python scripts/verify_release.py
python tests/test_dataset.py
python tests/test_degradation.py
python tests/test_losses.py
python -m unittest discover -s empirical_study/tests -v
python scripts/reproduce_statistics.py
```

`verify_release.py` 检查迁移清单、训练记录归档及 Stage 3/4 冻结哈希。`.gitattributes` 禁止 Git 自动转换文件换行，避免不同系统检出后改变冻结字节。

正式研究测试中，有一项集成测试要求本地准备好的真实 RQ1 来源 MRI；缺少该文件时明确跳过。其余测试使用数值或合成输入，合成输入不用于研究结果。

`reproduce_statistics.py` 从公开的 576 行逐例测量调用原始统计函数，重新计算配对差值、648 行配对统计和方法汇总，与提交的表格逐项比较。它保留拟合时间排除规则，并检查来源敏感性文件的配对效应。脚本不覆盖已发表表格，不需要私有受试者映射、原始 MRI 或检查点。这是统计复核，不等于重新训练或完整原始运行谱系审计。

## 还原训练记录

```bash
python scripts/restore_run_records.py
```

归档包括原仓库已跟踪的 684 份 Stage 1–3 CSV/JSON 记录，按原路径还原到 `empirical_study/logs/`。脚本校验压缩包和每个文件的 SHA-256；遇到不同内容的本地文件会停止。还原内容被 Git 忽略，不会重新挤满版本库。逐次训练曲线 PNG 可由 CSV 重画，旧版图片保留在[原仓库](HISTORY.md)。

## 重新训练与完整谱系审计

本次创建了新的 Git 历史。原始训练流程的一些步骤读取旧 Git 历史来排除已见受试者，或者用旧提交生成历史报告；旧版 Stage 4 流程还读取本地私有映射、检查点和逐次评价 JSON。因此，不能在本仓库的新克隆上直接运行所有旧命令并声称完成原实验复现。

要精确复现历史完整流程，在独立目录检出原工作流：

```bash
git clone --branch research/empirical-study https://github.com/Aurorageek/mri-sr.git mri-sr-experiment-workspace
cd mri-sr-experiment-workspace
git checkout d22b947e470da548b6009f8155e8ebc44cbf3d32
```

然后按[原工作流说明](https://github.com/Aurorageek/mri-sr/blob/d22b947e470da548b6009f8155e8ebc44cbf3d32/empirical_study/README.md)和各阶段冻结协议准备数据与历史依赖。Stage 4 要求两个已冻结的来源检查点、对应元数据、历史采集清单以及本地队列映射；这些文件未包含在本次公开整理中。原工作目录中的文件仍可使用。重新训练的权重若与冻结哈希不同，应作为新实验记录，不能改写旧冻结记录以冒充历史复现。

后续新实验可以在整理版代码上建立新配置、新运行目录和新协议，保留本次迁移的冻结结果作为比较基线。运行输出应写入忽略目录，只有完成核验的表格、配置和报告才加入版本控制。
