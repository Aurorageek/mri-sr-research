# Paper entry

**Learning from the Image Itself: An Empirical Study of Self-Supervised MRI Super-Resolution**

Status: course manuscript in preparation; not a claimed publication. Authors,
affiliations, venue, DOI and a final PDF have not been confirmed and are not
invented here. The existing [research report](../empirical_study/reports/EMPIRICAL_STUDY_FINAL_REPORT.md)
is the current manuscript material.

## Research overview

The study asks how target-image learning, pretraining and acquisition assumptions
affect a simplified self-supervised reconstruction pipeline. RQ1 compares learning
strategies; RQ2 tests scale dependence; RQ3 tests frequency losses; RQ4 tests
acquisition-model matching; RQ5 compares a same-grid WDSR-inspired block with EDSR.

Eight original participants provide exploratory results. The frozen settings are
independently evaluated on 24 new IXI-T1 participants, with a descriptive combined
sample of 32 and a 12-target source-sensitivity supplement. The acquisition is
simulated; the implementation is a component study rather than full SMORE/ECLARE.

## Results, figures and tables

- [Stage 4 report](../empirical_study/reports/STAGE4_REPORT.md): authoritative estimates,
  intervals, statistical tests, efficiency comparisons and limitations. The central
  findings are positive adaptation/pretraining effects, uncertain scale dependence,
  small mixed spectral-loss effects, stronger matching gains with simulated gaps,
  and a costlier WDSR comparison without consistent accuracy gains.
- [Source-sensitivity report](../empirical_study/reports/SOURCE_SENSITIVITY_REPORT.md):
  the same targets under three fixed pretraining sources.
- [Figure index](../empirical_study/reports/STAGE4_FIGURES.md): links to the existing
  manuscript figures and descriptions of their inputs.
- [Participant measurements](../empirical_study/results/stage4_subject_metrics.csv)
  and [paired statistics](../empirical_study/results/stage4_paired_statistics.csv):
  primary public numeric sources.
- [Experiment index](EXPERIMENTS.md): earlier protocols, pilot records and exploratory results.

## Reproduction and version

[Public statistical reproduction](REPRODUCIBILITY.md#public-reproduction) does not
require raw MRI. [Full experimental reproduction](REPRODUCIBILITY.md#full-experimental-reproduction)
has additional data, checkpoint and historical-workflow requirements.

The curated research snapshot is commit
[`4ebcf52fd6fe7e359b3552320c129dac7d5e9a04`](https://github.com/Aurorageek/mri-sr-research/commit/4ebcf52fd6fe7e359b3552320c129dac7d5e9a04).
Its original research source is identified in [provenance.json](../artifacts/provenance.json).
Stage 5 changes presentation and validation documentation; its local status is
recorded in [VALIDATION.md](VALIDATION.md). When citing the software or data tables,
identify the repository URL and the actual commit used. A formal paper citation
will be added only after the bibliographic details are confirmed.

Method references are collected in the
[literature audit](../empirical_study/reports/STAGE3_LITERATURE.md) and
[frequency-loss audit](../empirical_study/reports/RQ3_literature_and_implementation.md).
Citations acknowledge research ideas; software and data permissions are addressed
separately in the [license audit](LICENSE_AUDIT.md).
