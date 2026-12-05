# Source and license audit

**Status: Needs Review. No repository-wide software license is added.**
Audit date: 2026-12-05. Research snapshot: `4ebcf52`; original source snapshot:
`d22b947e470da548b6009f8155e8ebc44cbf3d32`. This is an evidence inventory, not a
certification of exclusive authorship or a grant of rights.

## Local source lineage

The review covered the nine `src/*.py` files, all research scripts, release
helpers and tests: 54 Python files before Stage 5, plus the new plotting helper.
It examined imports, notices, recorded method differences and the original Git
history. No vendored upstream package or Git submodule is declared. Neither
SMORE nor ECLARE is imported as a runtime dependency. No direct upstream code
copy is established by this evidence; **unmarked adaptation cannot be ruled out**.
Commit authorship and the absence of a copyright header do not prove ownership.

| Local files | Observed implementation and lineage | Classification / remaining question |
|---|---|---|
| `src/__init__.py`, `src/dataset.py` | Package exports; NiBabel-based NIfTI handling and normalization. First tracked in original commit `30c1159`. | Repository implementation; maintainer must confirm rights to code introduced before this initial history. |
| `src/degradation.py` | Local FFT filtering and interpolation, including the SMORE Rect × Fermi response; first tracked in `30c1159`. | Referenced algorithm; no upstream-file attribution is supplied. Confirm whether any implementation text was adapted. |
| `src/self_supervised_dataset.py` | Internal LR-derived patch construction, train/validation slice separation; first tracked in `30c1159`, with later acquisition controls. | Repository implementation of SMORE-inspired sampling; confirm provenance of any earlier snippets. |
| `src/edsr.py` | Short same-grid residual model, without BN or an upsampler; first tracked in `30c1159`. | EDSR algorithm reference. Structural similarity alone cannot determine whether code was copied. |
| `src/wdsr.py` | Same-grid wide-activation residual block, local EDSR wrapper; introduced in `fcb9ae1`. | WDSR-B-inspired implementation; author source was consulted according to the existing literature audit. Requires explicit confirmation about direct adaptation. |
| `src/acquisition.py` | Known Gaussian profile, center-aligned cubic sampling and mirror-extended Sinc; introduced in `fcb9ae1`. | Existing audit describes a local implementation inspired by Slice Gap/ECLARE. That statement is evidence, not independent proof of ownership. |
| `src/losses.py`, `src/metrics.py` | Local Sobel loss and wrappers/implementations for spatial and spectral evaluation; first tracked in `30c1159`. | Repository implementation using NumPy, SciPy, scikit-image and PyTorch; retain dependency notices when redistributing their code/binaries. |
| `empirical_study/scripts/frequency_losses.py` | Local Haar and Fourier definitions; differences from the 2024 paper are documented. | Referenced algorithms; no exact upstream experiment code was identified in the existing audit. |
| Other `empirical_study/scripts/*.py`, `scripts/*.py`, tests | Study orchestration, reporting, public-table verification and synthetic numerical checks; provenance records identify migrated bytes. | Repository tooling. No embedded upstream package was identified; maintainer confirmation still covers all contributors and imported snippets. |

Evidence: [migration provenance](../artifacts/provenance.json),
[Stage 3 implementation audit](../empirical_study/reports/STAGE3_LITERATURE.md),
[frequency-loss definitions](../empirical_study/reports/RQ3_literature_and_implementation.md),
[original source history](https://github.com/Aurorageek/mri-sr/commits/d22b947e470da548b6009f8155e8ebc44cbf3d32/src).

## Referenced projects and possible adapted code

The following are distinct projects and versions. An algorithm citation is not
a software license, and a related project's license cannot fill a missing one.

| Upstream evidence inspected | License evidence | Consequence for this repository |
|---|---|---|
| [SMORE v4.0.1 package metadata](https://gitlab.com/iacl/smore/-/blob/v4.0.1/setup.py), relevant to the Slice Gap implementation | Declares Apache License 2.0. The tagged root tree has no license file; probes for `LICENSE`, `LICENSE.txt`, `LICENSE.md` and `COPYING` returned 404. | Record the declaration, but obtain the applicable notices and exact file provenance before distributing any adapted code. Do not assume the tag covers every historical SMORE version or its separate resize/degrade dependencies. |
| [ECLARE license](https://github.com/sremedios/ECLARE/blob/516e22d0403301328f67168e273830ccecdf984c/LICENSE), commit `516e22d` | GNU GPL version 3 text; the repository is labeled GPL-3.0. | If protectable ECLARE code was adapted, the resulting obligations must be resolved before choosing a repository license. GPL code cannot simply be relabeled MIT. This review does not establish such copying. |
| [WDSR-B author implementation](https://github.com/JiahuiYu/wdsr_ntire2018/blob/188102dca86757a4bd02df83f9ae4e5014cbcd8e/wdsr_b.py), commit `188102d` | No license/notice file in the recursive repository tree; GitHub reports no detected license. | Priority maintainer review: confirm paper-based reimplementation versus code adaptation. If adapted, obtain permission or another applicable grant before relicensing. No permissive license is inferred from public visibility. |
| [EDSR-PyTorch license](https://github.com/sanghyun-son/EDSR-PyTorch/blob/8dba5581a7502b92de9641eb431130d6c8ca5d7f/LICENSE), commit `8dba558` | MIT, with an upstream copyright notice. | If portions were copied or adapted, retain the applicable notice and license. The local simplified architecture does not itself settle that provenance question. |

SMORE, Slice Gap, the frequency-loss paper, ECLARE, EDSR and WDSR remain method
references. The existing [literature audit](../empirical_study/reports/STAGE3_LITERATURE.md)
explains what the experiments actually implement; it does not establish software
reuse permissions. See also GitHub's [guidance on licensing a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository).

## External dependencies

These packages are installed separately, not copied into this repository. The
installed distribution metadata and bundled license files were inspected. The
entries describe the main package licenses; they do not replace bundled component
notices or a full binary-distribution dependency audit.

| Dependency / recorded version | License evidence | Role |
|---|---|---|
| [PyTorch 2.7.1](https://github.com/pytorch/pytorch/blob/v2.7.1/LICENSE) | BSD-3-Clause core plus bundled third-party notices | Model operations; CPU wheel used by the proposed CI |
| [NumPy 2.4.6](https://pypi.org/project/numpy/2.4.6/) | Core BSD-3-Clause; distribution expression also lists 0BSD, MIT, Zlib and CC0-1.0 | Arrays and FFT |
| [NiBabel 5.5.0](https://pypi.org/project/nibabel/5.5.0/) | MIT | NIfTI I/O |
| [Matplotlib 3.11.2](https://pypi.org/project/matplotlib/3.11.2/) | Matplotlib license, based on the PSF agreement; separate bundled font notices | Research plots |
| [SciPy 1.17.1](https://pypi.org/project/scipy/1.17.1/) | BSD-3-Clause core, with component notices | Numerical operators and inference |
| [scikit-image 0.26.0](https://pypi.org/project/scikit-image/0.26.0/) | BSD-3-Clause main code, with file-specific notices | Image-quality metrics |
| [PyYAML 6.0.4](https://pypi.org/project/PyYAML/6.0.4/) | MIT | Experiment configuration |
| [TensorBoard 2.21.0](https://pypi.org/project/tensorboard/2.21.0/) | Apache-2.0 | Imported by historical training utilities |
| [Pillow 13.0.0](https://github.com/python-pillow/Pillow/blob/main/LICENSE) (transitive, not pinned) | MIT-CMU and bundled component notices | Transitive Matplotlib dependency; imported for historical figure assembly |
| [CPython](https://docs.python.org/3/license.html) | PSF and associated notices | Python runtime |
| [actions/checkout](https://github.com/actions/checkout/blob/d23441a48e516b6c34aea4fa41551a30e30af803/LICENSE), [actions/setup-python](https://github.com/actions/setup-python/blob/ece7cb06caefa5fff74198d8649806c4678c61a1/LICENSE) | MIT | Proposed CI; pinned to inspected v6 commits, not vendored |

Torchvision was present in the historical workstation environment but is not
imported by the reviewed repository and is not installed by the proposed CI.
Other transitive packages remain governed by their own distributions and notices.
No binary dependency bundle or pretrained model is being released in Stage 5.

## Dataset and research artifacts

The official [IXI page](https://brain-development.org/ixi-dataset/) states
[CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Redistribution
requires appropriate credit and a license link; shared adaptations carry the
ShareAlike conditions and changes should be identified. The official license is
not an academic-use-only grant, despite shorthand in some historical materials.
This dataset license does not grant rights to unrelated software or paper figures.

No MRI volume, reconstructed slice panel, model weight or private filename map
is added here. The overview image is the existing locally generated method
schematic. The new RQ4 image plots two rows of the existing public statistics,
using [this small renderer](assets/render_rq4.py); it contains no MRI pixels or
third-party paper artwork. Existing CSVs, reports, logs and images retain their
provenance, but their copyright/database-rights status is not automatically settled
by the dataset license. Do not infer a new blanket artifact license from this audit.

The renderer uses the bundled DejaVu Sans font; Matplotlib distributes its
[font license notice](https://github.com/matplotlib/matplotlib/blob/main/lib/matplotlib/mpl-data/fonts/ttf/LICENSE_DEJAVU).
Future MRI panels or weights would require their own redistribution review and
the relevant dataset/source acknowledgments.

## Decision and maintainer follow-up

**Keep the current unlicensed software status.** The evidence does not establish
that all contributors can authorize a repository-wide permissive license.

1. Confirm ownership/contributor authorization for code predating `30c1159` and
   subsequent additions, including any external snippets.
2. Resolve `src/wdsr.py` provenance against the unlicensed author implementation;
   identify any actual SMORE/ECLARE/EDSR adaptations with exact upstream revisions.
3. For confirmed adaptations, preserve required notices and obtain missing
   permissions; assess the combined obligations before selecting a license.
4. If rights are confirmed for independently authored code and all reused parts
   permit it, MIT is a simple possible choice for that code. Apache-2.0 is another
   possible choice if an explicit patent grant is desired. Neither is a current
   compatibility conclusion, and neither would replace IXI's separate terms.

No `LICENSE`, publication claim or fabricated copyright owner is introduced.
