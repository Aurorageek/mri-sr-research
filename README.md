# Learning from the Image Itself: An Empirical Study of Self-Supervised MRI Super-Resolution

How much can an MRI reconstruction improve by learning from the image being
reconstructed? This course research project studies target adaptation,
pretraining, acquisition modeling, spectral losses and reconstruction efficiency
through five controlled comparisons on IXI-T1. It is a **SMORE-inspired component
study**, with a simplified EDSR baseline and a WDSR-B-inspired comparison.

**Research complete through Stage 4; manuscript in preparation.**
[Paper entry](docs/PAPER.md) · [Full research report](empirical_study/reports/EMPIRICAL_STUDY_FINAL_REPORT.md) · [Reproduction](docs/REPRODUCIBILITY.md)

中文说明：本仓库配套英文课程论文，包含 8 例探索实验、24 例独立验证及来源敏感性分析；[中文实验索引](docs/EXPERIMENTS.md)保留完整阶段导航。

## Study overview

![Four learning strategies: source self-supervision and target reconstruction with Sinc, Frozen, Adapted or Scratch.](empirical_study/figures/fig01_four_learning_strategies.png)

*Existing project schematic, not an MRI image.* A low-resolution volume is first
interpolated onto the reconstruction grid. Frozen uses a source-trained model;
Adapted updates that model using internal target-image examples; Scratch learns
from the target with random initialization. Reference images are used for
evaluation, not as target-training inputs. [Protocol](empirical_study/EXPERIMENT_PROTOCOL.md)

The **8 original participants** form the exploratory cohort. **24 additional
participants**, eight from each of three IXI centers, independently validate the
frozen settings. The **combined 32** provide a descriptive analysis, not a second
independent validation cohort. Stage 4 completed 432 new-cohort method evaluations
and a three-source sensitivity supplement on 12 targets.

## Main findings

All estimates below are **mean paired PSNR differences in the 24-person validation
cohort**, in dB, with 95% participant-bootstrap confidence intervals. Values are
copied from the [Stage 4 report](empirical_study/reports/STAGE4_REPORT.md).

| Question | Validation result, dB [95% CI] | Interpretation |
|---|---|---|
| **RQ1 · Learning strategy** | Adapted − Frozen: **+0.123 [+0.079, +0.162]**; Adapted − Scratch: **+0.171 [+0.123, +0.212]** | Target adaptation and pretrained initialization both help under the controlled target budget. |
| **RQ2 · Scale** | Change in adaptation benefit, r=4 minus r=2: **+0.035 [−0.025, +0.102]** | The direction of scale dependence remains uncertain. |
| **RQ3 · Spectral losses** | Haar − L1: **−0.007 [−0.040, +0.025]**; Fourier − L1: **+0.007 [−0.030, +0.047]** | Small, mixed effects; neither interval excludes zero. |
| **RQ4 · Acquisition matching** | Matched − Legacy: **+0.250 [+0.190, +0.320]** without a gap; **+0.494 [+0.440, +0.552]** with a gap | Matching the known simulated acquisition improves PSNR in **24/24 participants** in each setting. |
| **RQ5 · Backbone and cost** | WDSR − EDSR: **+0.021 [+0.007, +0.036]** without a gap; **−0.015 [−0.030, +0.001]** with a gap | A small, condition-dependent PSNR change accompanies higher fit/inference time and memory use. |

See the report for SSIM, HFEN, spectral errors, paired tests, Holm correction and
timing exclusions. PSNR alone does not establish structural or clinical benefit.

## Acquisition matching under simulated slice gaps

![RQ4 independent validation, n=24: Matched minus Legacy mean PSNR is +0.250 dB without a gap and +0.494 dB with a gap; 95% confidence intervals are shown.](docs/assets/rq4_matching.png)

Both arms receive the same simulated observation and use the same EDSR backbone.
Legacy uses the nominal historical pseudo-pair operator; Matched uses the known
Gaussian acquisition settings. This tests acquisition-model matching, including
sampling and regridding, rather than blind PSF estimation.

*The figure reads the two estimates and intervals directly from the*
[frozen analysis table](empirical_study/results/stage4_paired_statistics.csv).
*No estimates were recomputed for this visualization.*
[Plot source](docs/assets/render_rq4.py) · [Full figure index](empirical_study/reports/STAGE4_FIGURES.md)

## Quick start

### Public reproduction — no MRI or checkpoints

Clone the repository and use Python 3.11 in a dedicated environment. The integrity
check needs only the standard library. For the remaining checks, install the CPU
build of the experiment's PyTorch version and the recorded dependencies:

```bash
git clone https://github.com/Aurorageek/mri-sr-research.git
cd mri-sr-research
python scripts/verify_release.py

python -m pip install torch==2.7.1 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
python -m pip check
python tests/test_dataset.py
python tests/test_degradation.py
python tests/test_losses.py
python -m unittest discover -s empirical_study/tests -v
python scripts/reproduce_statistics.py
```

The last command reproduces **six statistical tables** from public participant
measurements and compares every output field with the recorded tables. The
existing real-MRI and CUDA-comparison tests explicitly skip when their inputs or
hardware are absent. [Detailed setup and validation scope](docs/REPRODUCIBILITY.md)

### Full experimental reproduction

Training and the complete lineage audit additionally require IXI scans, historical
source checkpoints, frozen acquisition records and the local cohort mapping.
Some historical commands also read the original Git history. Follow the
[full-reproduction guide](docs/REPRODUCIBILITY.md#full-experimental-reproduction)
and stage protocols; the public statistical check is not a replacement for those
inputs or for retraining.

## Documentation

| Resource | Entry |
|---|---|
| Experiment index | [Stages 1–4 and RQ1–RQ5](docs/EXPERIMENTS.md) |
| Stage 4 results | [Independent validation](empirical_study/reports/STAGE4_REPORT.md) · [Source sensitivity](empirical_study/reports/SOURCE_SENSITIVITY_REPORT.md) |
| Reproducibility | [Installation, CPU checks and full experiments](docs/REPRODUCIBILITY.md) |
| Data provenance | [File hashes and migration manifest](artifacts/provenance.json) · [Migration record](docs/MIGRATION.md) |
| Validation | [Executed checks and remaining release items](docs/VALIDATION.md) · [CI workflow](.github/workflows/validate.yml) |
| Historical archive | [Early experiments](docs/HISTORY.md) · [Restorable training records](artifacts/README.md) |
| Paper and references | [Draft manuscript entry](docs/PAPER.md) · [Method literature audit](empirical_study/reports/STAGE3_LITERATURE.md) |
| Licensing | [Source and license audit — maintainer review required](docs/LICENSE_AUDIT.md) |

## Scope and limitations

- Acquisitions are simulated. The native IXI-T1 references are anisotropic and
  are not an isotropic clinical ground truth.
- The known-Gaussian matching experiment and same-grid WDSR block substitution
  are component comparisons, not complete reproductions of SMORE or ECLARE.
- Center-specific results are exploratory. These experiments do not establish
  generalization to real clinical slice profiles or clinical utility.

Data originate from the [IXI Dataset](https://brain-development.org/ixi-dataset/),
released under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).
Raw scans, reconstructions, weights and private mappings are not distributed here.
The code's licensing status is separate: **no repository-wide software license has
been granted**. The [license audit](docs/LICENSE_AUDIT.md) records the available
evidence and outstanding ownership questions. This repository and its draft report
do not represent an accepted or published paper.
