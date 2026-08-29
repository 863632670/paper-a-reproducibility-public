[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22047164.svg)](https://doi.org/10.5281/zenodo.22047164)

# Code and data repository for: "Representation Transitions Reveal Predictive Structure in Complex Systems: A Trajectory-Level Reconstruction in a Critical System"

**Author**: Jiaqi Pan (Independent Researcher)
**This is the public-release-cleaned repository**
(`863632670/paper-a-reproducibility-public`), released from the
internal `863632670/paper-a-reproducibility` repository's `v1.0.1`
state with internal project-numbering jargon (paper-number
filenames/comments, bare "ISRC" mentions) removed from code and
documentation — no scientific content, statistic, or figure differs;
see `PUBLIC_RELEASE_NOTES.md` for the exact diff and verification
record. Tagged `v1.0-public` / `v1.01-public`, archived on Zenodo.
**Associated publication**: submitted to *PLOS Complex Systems*,
Manuscript Number PCSY-D-26-00116 (status: under editorial review as of
2026-08-21). Full citation to be updated here once a decision is
reached. A public, independently-timestamped preprint version of the
same manuscript is also being prepared (arXiv, `cond-mat.stat-mech`).

---

Code and data underlying the paper's reported results. Every figure and
statistic in the manuscript traces to one of the scripts and cache
files below.

## Two deliberate deviations from a typical package layout — read before running

1. **`code/` is flat, not split into `simulation/`/`analysis/`/`figures/`
   subfolders.** These scripts import each other directly (e.g.
   `from block_eulerian_reordering import block_eulerian_chain`),
   assuming they all sit in the same directory. Splitting them into
   subfolders would break these imports unless every script were
   edited — which risks introducing bugs into an already-verified
   pipeline. Keeping the directory flat preserves exact, tested
   behavior.
2. **The data directory is named `code/cache/`, not a top-level
   `data/raw/` + `data/processed/`.** Every script reads paths like
   `cache/s13_m13.npz` literally, relative to its own working
   directory. Nesting `cache/` directly inside `code/` means every
   script runs correctly with no manual setup, immediately after
   cloning — verified by actually re-running `generate_paperA_figures.py`
   from this exact layout before finalizing the repository, not
   assumed. `cache/` contains both raw trajectory data
   (`s*_traj.npz`, `s*_corrected.npz`, `s13_m13.npz`) and processed/
   derived results (`*_results.npz`) together, as the original
   pipeline produced them.

**To run any script: `cd code/` then run it directly** (e.g.
`python generate_paperA_figures.py`). No path setup, symlinking, or
copying required — `code/cache/` and `code/../figures/` already
resolve correctly from there.

## Structure

```
Paper_A_Repository/
├── README.md                    (this file)
├── EXTENSION_MAP.md              start here to reproduce, extend, or
│                               attack this result -- not a walkthrough,
│                               a map of what's checkable, what's a
│                               natural next step, and where this claim
│                               is most vulnerable
├── LICENSE                      (MIT)
├── environment/
│   └── requirements.txt         (numpy, scipy, scikit-learn, matplotlib)
├── parameters/
│   └── simulation_config.json   (all simulation parameters, machine-readable)
├── code/                        (33 scripts, flat -- see note above)
│   └── cache/                   (63 files, ~28MB -- raw trajectories + processed results)
└── figures/
    ├── figure1_timeline.png ... figure5_mechanism_layer.png
    └── submission/*.tiff        (300dpi, PLOS-ready)
```

## Reproducing each result

| Manuscript item | Script(s) | Reads from `cache/` |
|---|---|---|
| §2.1: six scalar candidates | `scalar_candidate_tau_relaxation.py`, `scalar_candidate_transition_matrix_case_study.py`, `scalar_candidate_transition_persistence.py`, `scalar_candidate_higher_order_memory.py`, `scalar_candidate_source_coupling.py`, `scalar_candidate_population_upgrade.py` | `s*_corrected.npz` |
| §2.2, attempt 1 (4-feature clustering) | `clustering_attempt1_target_only.py`, `clustering_attempt1_four_feature.py` | `s*_corrected.npz` → produces `G2_1A_results.npz`, `G2_1B2_results.npz` |
| §2.2, attempt 2 (6-feature clustering) | `clustering_attempt2_six_feature.py` | → `G2_2_results.npz` |
| §2.2, attempt 3 (full structural matrix) | `structural_matrix_50feature_loo.py` | |
| §2.2, attempt 4 (surrogate diagnostic) | `surrogate_diagnostic_test.py` | |
| §2.3 (continuous compression) | `block_size_grid_sweep.py`, `continuous_compression_pc1.py`, `leave_one_scale_out_robustness.py` | → `G2_3_results.npz` |
| §2.4, S13 interaction | `interaction_full_grid_test.py`, `interaction_block_breaking_test.py`, `interaction_grammar_null_test.py`, `interaction_repeat_check_A.py`, `interaction_mixed_mode_test.py`, `interaction_repeat_check_B.py` | `s13_m13.npz`, `s*_traj.npz` |
| §2.4, S19 exclusion map | `transition_grammar_mechanism_test.py`, `bias_corrected_entropy_test.py`, `source_organization_audit.py`, `ensemble_percentile_test.py` | |
| §2.4, S13 generalization test | `generalization_audit_n24.py` | `s*_corrected.npz` (n=24) |
| All figures | `generate_paperA_figures.py` | reads the `*_results.npz` files above, writes to `figures/` |
| Trajectory population itself | `core_simulation.py` (core simulation), `checkerboard_metropolis_kernel.py` (checkerboard Metropolis kernel), `gen_pop24_corrected.py`, `gen_s13_m13.py` | generates `cache/s*.npz` from scratch, given only random seeds — the true starting point if reproducing from zero rather than from cached data |

`metrics_tau_hs.py` and `goldenpair_transfer_entropy.py` are shared utility
modules imported by several scripts above, not run directly.

## Parameters

All simulation parameters (lattice size, temperature, thermalization,
the exact 24-seed trajectory population, the target variable's formal
definition) are in `parameters/simulation_config.json`, matching the
paper's own Supplementary Material Tables S1–S2 exactly.

## Environment

```bash
pip install -r environment/requirements.txt
```

Tested against the package versions listed; no GPU or special hardware
required. Each script completes in seconds to a few minutes on a
standard machine, except the trajectory-generation scripts
(`core_simulation.py`-based simulation), which are the computationally
heaviest step if regenerating `cache/` from scratch rather than using
the provided cached files.

## Citation

If you use this code or data, please cite:

- **The paper**: Pan J. Representation Transitions Reveal Predictive
  Structure in Complex Systems: A Trajectory-Level Reconstruction in a
  Critical System. Submitted to PLOS Complex Systems, 2026 (Manuscript
  Number PCSY-D-26-00116; full citation to be updated once a decision
  is reached).
- **This repository** (code and data), via its archived DOI:

  > Pan J. (2026). 863632670/paper-a-reproducibility-public. Zenodo.
  > https://doi.org/10.5281/zenodo.22047164

  This is the concept DOI and always resolves to the latest archived
  version. To cite the exact version archived alongside this README,
  use `v1.01-public`: https://doi.org/10.5281/zenodo.22047165.

  A fuller archived version, `v2.0-full`
  (https://doi.org/10.5281/zenodo.22153244), also exists under this
  same concept DOI — it adds the manuscript (PDF/LaTeX + Supplementary
  Material) alongside this repository's own code and data. The concept
  DOI above already resolves to it. This repository's own code state
  continues to match `v1.01-public` exactly.

- **Companion internal-history repository**: this repository is a
  jargon-cleaned public release of `863632670/paper-a-reproducibility`
  (concept DOI `10.5281/zenodo.22032639`, version `v1.0.0` DOI
  `10.5281/zenodo.22032640`) — the exact code state that produced the
  paper's reported results, kept as the citation of record for
  reproducibility purposes even though it predates this cleanup; see
  `PUBLIC_RELEASE_NOTES.md` for why both exist and what changed between
  them.

**Zenodo metadata verified correct, 2026-08-21** (checked live against
the record page, not just the DOI string): title "Paper A Code and
Data (Public Release)", license MIT, author "Jiaqi Pan (Independent
Researcher)", description filled in. An earlier version of this note
flagged these as wrong (defaulted to CC BY 4.0, a generic auto-title)
— that was true at the time and has since been fixed on Zenodo's own
edit page.
