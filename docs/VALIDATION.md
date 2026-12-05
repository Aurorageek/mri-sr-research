# Validation record

## Stage 5 — repository polish, 2026-12-05

Baseline: `main` at `4ebcf52fd6fe7e359b3552320c129dac7d5e9a04`, initially clean.
This section records local validation completed before publication. Publication
was subsequently authorized on 2026-12-05; see [GitHub Actions](https://github.com/Aurorageek/mri-sr-research/actions/workflows/validate.yml)
for hosted workflow status. No merge, history rewrite, new research experiment
or GPU training was performed. The earlier migration record is retained below.

| Check | Result | Evidence and limits |
|---|---|---|
| README display | **Pass** | English landing page with two valid local images, clear cohort labels and documentation links. Verified in a local preview before publication. |
| Figure sources and accuracy | **Pass** | Existing strategy schematic reused unchanged. New RQ4 plot reads two stored validation-cohort means and CIs; no MRI pixels, third-party artwork or recalculated estimates. All nine displayed README contrasts match the official CSV. |
| License audit | **Needs Review** | [Audit](LICENSE_AUDIT.md) covers source lineage, upstream projects, dependencies and IXI. Contributor rights and possible WDSR/other code adaptation need maintainer confirmation. No software license added. |
| Unit tests | **Pass** | 27 core checks and 33 empirical checks passed on CPU; 2 existing tests explicitly skipped for missing CUDA / real MRI. |
| Statistical reproduction | **Pass** | All six public tables reproduced and compared field by field: 648, 9,498, 1,404, 144, 75 and 60 rows respectively. |
| Release integrity | **Pass** | 187 migrated files, 684 archive members and 38 frozen files match recorded hashes. Local Markdown file/image links resolve. |
| GitHub Actions | **Not Run at local sign-off** | Workflow YAML, triggers, pinned actions, CPU install route, timeout and permissions inspected; command suite run locally. Hosted results are reported separately in GitHub Actions; no passing badge is claimed here. |
| Frozen research files | **Unchanged** | 196 existing files across source, study, helpers, tests, archives, requirements and Git attributes/ignores compare byte-for-byte with baseline. Original CSV/JSON, subject lists, provenance and hashes are unchanged. |

### Executed checks

Used the existing Windows Python 3.11 environment with PyTorch 2.7.1+cu118 and
`CUDA_VISIBLE_DEVICES=-1`. Device preflight explicitly confirmed CUDA unavailable.
This is CPU execution of the existing installation, not a claim that the Linux
CPU wheel was installed locally. An initial empty device mask did not hide CUDA
on this workstation; the explicit `-1` mask was verified and the suite rerun.
The proposed CI additionally asserts that its installed wheel has no CUDA build.

```bash
python scripts/verify_release.py
python tests/test_dataset.py
python tests/test_degradation.py
python tests/test_losses.py
python -m unittest discover -s empirical_study/tests -v
python scripts/reproduce_statistics.py
python -m pip check
```

No broken installed requirements were reported. The archive was separately
restored into an empty temporary directory: 684 files restored, a second run
wrote none, every member hash matched, and a deliberately conflicting temporary
file was rejected without overwrite. The original archive and local run records
were not changed.

The new figure was visually inspected for legible labels, a zero-referenced dB
axis, sample size and interval legend. Original research figures are unchanged.
The final scope is README/documentation, one plot and its small renderer, and the
workflow. No raw MRI, checkpoint, private map, credential, absolute workstation
path or validation-output directory is added to the release changes.

### GitHub metadata — manual update required

The public API read found description `final project` and no topics. No
authenticated repository-metadata API/CLI was available, so these fields **were
not changed**. On the repository homepage, edit **About** with the following:

**Description**

```text
Empirical study of self-supervised MRI super-resolution: adaptation, degradation modeling, spectral losses, and reconstruction efficiency.
```

**Topics**

```text
mri super-resolution self-supervised-learning medical-imaging deep-learning reproducible-research
```

No Pages site or fabricated publication metadata is proposed. After an explicitly
authorized publication of Stage 5, check the actual Actions result before adding
a CI badge. Licensing remains a separate maintainer decision.

## Earlier migration validation — 整理版验证记录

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
