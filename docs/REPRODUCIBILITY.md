# Reproducibility

[Project home](../README.md) · [Experiment index](EXPERIMENTS.md) · [Validation record](VALIDATION.md)

## Environment

The recorded research environment is Python 3.11.18, PyTorch 2.7.1+cu118 and an
RTX 2080 Ti. Other package versions are preserved in
[requirements.txt](../requirements.txt) and
[environment.json](../empirical_study/results/environment.json).
Those records are unchanged; they are not a claim that every operating system or
CUDA combination has been tested.

Use a dedicated Python 3.11 environment. If you already have the historical
`mri` environment, it can run the public checks. For a separate CPU installation
on Linux or Windows, use the CPU index documented in
[PyTorch's previous-version instructions](https://pytorch.org/get-started/previous-versions/):

```bash
python -m venv .venv
# Linux: source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1

python -m pip install torch==2.7.1 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
python -m pip check
```

The historical requirements intentionally omit PyTorch; install it separately.
The statistical check has no GPU requirement, although imports from the existing
research modules still require PyTorch and TensorBoard. Torchvision is not needed.
No original environment is upgraded by these instructions when a separate
environment is used.

## Public reproduction

Run from the repository root. The first command uses only the Python standard
library; the other commands use the environment above.

```bash
python scripts/verify_release.py
python tests/test_dataset.py
python tests/test_degradation.py
python tests/test_losses.py
python -m unittest discover -s empirical_study/tests -v
python scripts/reproduce_statistics.py
```

- **Integrity:** verify 187 migrated files, 684 archived records and 38 frozen
  files against their recorded hashes; check local Markdown file/image links.
  `.gitattributes` disables newline conversion, preserving the measured bytes on
  different checkout platforms. The script does not validate remote URLs or
  Markdown heading anchors.
- **Core tests:** dataset, degradation and loss scripts execute 27 checks.
  They are custom executable suites; merely running unittest discovery over
  `tests/` would not execute them.
- **Study tests:** 35 cases cover leakage guards, models, losses, interpolation,
  pairing and interruption recovery using tiny synthetic inputs. On CPU without
  MRI, the existing CUDA agreement and real-MRI integration cases explicitly
  skip; the other 33 execute. These numerical checks do not rerun research fits.
- **Statistics:** the existing function recalculates six public tables from 576
  main-cohort measurements and the public source-sensitivity measurements.
  It compares row counts, columns and every field with the recorded results.
  The private mapping is not required; the temporary source-target list contains
  only the published aliases. No tracked table is overwritten.

This verifies public measurements and their statistical analysis. It does not
validate the raw MRI, retrain networks or reproduce the complete run lineage.
Synthetic test inputs are never substituted for experimental measurements.

## Continuous integration

[validate.yml](../.github/workflows/validate.yml) runs these checks on
`ubuntu-24.04` and Python 3.11 after push or pull request, with a manual trigger
also available. It installs the CPU-only PyTorch wheel and the unchanged pinned
requirements, checks the installed packages, and actually runs all six-table
statistical reproduction. It then repeats integrity verification and requires a
clean tracked working tree.

The workflow has a 20-minute timeout, pip caching, two-thread numerical-library
limits and only `contents: read` permission. Checkout does not persist credentials.
It downloads neither MRI nor checkpoints, and uses no GPU or injected secret.
Integrity verification runs before dependency installation as well, so source
problems are visible separately from install failures. Actions are pinned to the
v6 commit references inspected during Stage 5.

The dependencies' published Python 3.11 Linux wheels and the official CPU PyTorch
wheel were checked. **Hosted Actions had not run at the Stage 5 local sign-off**.
Local CPU checks and YAML inspection do not constitute a hosted Ubuntu run. See
[GitHub Actions](https://github.com/Aurorageek/mri-sr-research/actions/workflows/validate.yml)
for results after publication. No passing badge is shown; add one only after an
authorized push/PR has a successful run for the published workflow.
[Current evidence](VALIDATION.md)

## Historical training records

```bash
python scripts/restore_run_records.py
```

The archive restores 684 previously tracked Stage 1–3 CSV/JSON files to their
original `empirical_study/logs/` paths. It validates the ZIP and each member,
skips identical files and refuses to overwrite different local content. Restored
files are ignored by Git. Training-curve PNGs can be rebuilt from CSVs; historical
images remain available through the [original repository links](HISTORY.md).

## Full experimental reproduction

The curated repository starts a new Git history. Some original workflow steps
inspect the old history to exclude previously seen subjects, or use an earlier
commit to regenerate a historical report. Stage 4 also reads local subject
mappings, checkpoints and per-run evaluation JSON. A clean public clone therefore
cannot execute every historical command without additional inputs.

For the exact historical workflow, use a separate checkout:

```bash
git clone --branch research/empirical-study https://github.com/Aurorageek/mri-sr.git mri-sr-experiment-workspace
cd mri-sr-experiment-workspace
git checkout d22b947e470da548b6009f8155e8ebc44cbf3d32
```

Follow the
[historical workflow instructions](https://github.com/Aurorageek/mri-sr/blob/d22b947e470da548b6009f8155e8ebc44cbf3d32/empirical_study/README.md)
and the frozen stage protocols. Stage 4 needs two frozen source checkpoints, their
fit metadata, historical acquisition manifests and the local cohort mapping, in
addition to the IXI scans. Those inputs are not distributed by this public
snapshot. The original local research workspace retains them.

If newly trained weights do not match the frozen hashes, record them as a new
experiment. Do not alter historical hashes or results to make the lineage checks
pass. [Data and software terms](LICENSE_AUDIT.md) apply separately.

## Regenerating the homepage figure

```bash
python docs/assets/render_rq4.py
```

The small renderer uses only the two existing RQ4 validation PSNR rows in
`stage4_paired_statistics.csv`. It plots their stored means and confidence
intervals; it performs no fitting, bootstrap or new significance test. The overview
schematic is reused unchanged from the existing research figures.
