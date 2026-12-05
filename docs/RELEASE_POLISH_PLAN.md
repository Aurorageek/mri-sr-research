# Stage 5 release polish plan

Baseline inspected: `main`, clean working tree, commit
`4ebcf52fd6fe7e359b3552320c129dac7d5e9a04` (2026-12-05).

The repository already has frozen protocols, quantitative figures, provenance
verification, public statistical reproduction, tests and a recoverable log
archive. Keep these scientific materials and the directory layout intact.

| File | Planned change and reason |
|---|---|
| `README.md` | English research landing page, exact validation-cohort findings, two figures, public/full reproduction distinction and concise navigation. |
| `docs/assets/rq4_matching.png` and its small plotting script | Present the two RQ4 validation contrasts at readable homepage size, using the existing estimates and confidence intervals without recomputing them. Reuse the existing learning-strategy diagram as the other image. |
| `docs/LICENSE_AUDIT.md` | Inventory local source lineage, algorithm references, upstream licenses, dependencies and IXI conditions; retain unresolved ownership questions. |
| `.github/workflows/validate.yml` | CPU-only integrity, existing tests and actual statistical reproduction, with minimal permissions and timeouts. |
| `docs/REPRODUCIBILITY.md` | English public-install/check instructions, CPU-only expectations and honest distinction from the historical training workflow. |
| `docs/PAPER.md` | Short draft-manuscript entry linking the existing report, figures, tables and version; no invented authors, publication or DOI. |
| `docs/VALIDATION.md` | Append Stage 5 evidence and the requested outcome table; retain the previous migration record. Include copy-ready GitHub metadata if API authorization is unavailable. |

Do not modify models, training, metrics, research CSV/JSON, frozen hashes,
provenance records or archives. Do not run GPU training. Do not push, merge,
rewrite commits or add a software license without confirmed rights. A hosted
Actions run cannot be claimed until the workflow is explicitly published and run.
