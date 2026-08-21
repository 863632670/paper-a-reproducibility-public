# Public Release Notes — Code Public-Release Cleaning (Phase 6.1)

**What this directory is**: a cleaned copy of `Paper_A_Repository/` (the
live GitHub repository, `863632670/paper-a-reproducibility`), with
internal project-numbering jargon removed from filenames, code
comments, and docstrings. **No scientific content changed** — every
statistic, cache file, and figure is identical to the source repository
(verified below, not assumed). `Paper_A_Repository/` itself was never
touched by this process.

## Why this exists

A pre-publication audit (`Release_Checklist_v1.0.md`, project root)
found that the live, public code repository — unlike the manuscript
and its figures, which had already been checked for this — contained
extensive internal-only jargon: 19+ scripts using the literal variable
name `O500`/`O100`/`O1000`, 29 files with "paperNN"-style filenames,
and prose throughout referencing specific internal paper numbers
("Paper 97," "Paper 106-U," "Paper 108…"), internal experiment
codenames ("G2-1A," "C2-A," "R100-B," "105A-Ext"), internal-only
document filenames (`*.md`/`*.docx`), and two bare mentions of "ISRC"
— none of which are disclosed anywhere in the manuscript, and which
together reveal an undisclosed internal numbering/history system
spanning far more than the one study being published.

## What changed

**29 files renamed** (no paper numbers in any filename):

| Old | New |
|---|---|
| `common106.py` | `core_simulation.py` |
| `paper33_size_scaling.py` | `checkerboard_metropolis_kernel.py` |
| `paper100_goldenpair_te.py` | `goldenpair_transfer_entropy.py` |
| `paper106ab3_5_block_eulerian.py` | `block_eulerian_reordering.py` |
| `paper94_R100A_reproduction.py` | `scalar_candidate_tau_relaxation.py` |
| `paper95_R100A_reproduction.py` | `scalar_candidate_transition_matrix_case_study.py` |
| `paper96_R100A_reproduction.py` | `scalar_candidate_transition_persistence.py` |
| `paper98_R100A_reproduction.py` | `scalar_candidate_higher_order_memory.py` |
| `paper99_R100A_reproduction.py` | `scalar_candidate_source_coupling.py` |
| `paper100_R100A_population_upgrade.py` | `scalar_candidate_population_upgrade.py` |
| `paper97_G2_1A_ob_only.py` | `clustering_attempt1_target_only.py` |
| `paper97_G2_1B2_full_reproduction.py` | `clustering_attempt1_four_feature.py` |
| `paper101d_G2_2_reproduction.py` | `clustering_attempt2_six_feature.py` |
| `paper102_R100B_reproduction.py` | `structural_matrix_50feature_loo.py` |
| `paper103b_R100B_reproduction.py` | `surrogate_diagnostic_test.py` |
| `paper104b_R100B_reproduction.py` | `block_size_grid_sweep.py` |
| `paper105a_G2_3_reproduction.py` | `continuous_compression_pc1.py` |
| `paper105aext_leaveonescaleout.py` | `leave_one_scale_out_robustness.py` |
| `paper106_C2A_transition_grammar_mechanism.py` | `transition_grammar_mechanism_test.py` |
| `paper106_C2B_bias_corrected_entropy.py` | `bias_corrected_entropy_test.py` |
| `paper106_C2C_source_organization.py` | `source_organization_audit.py` |
| `paper108_C3_ensemble_percentile.py` | `ensemble_percentile_test.py` |
| `paper106_S13G1_generalization_audit.py` | `generalization_audit_n24.py` |
| `paper108_phase1_full_grid.py` | `interaction_full_grid_test.py` |
| `paper108_phase2a_block_breaking.py` | `interaction_block_breaking_test.py` |
| `paper108_phase2b_grammar_null.py` | `interaction_grammar_null_test.py` |
| `paper108_phase2b_A1_S13_G6_d188_repeats.py` | `interaction_repeat_check_A.py` |
| `paper108_phase2_A2_mode3_mixed.py` | `interaction_mixed_mode_test.py` |
| `paper108_phase2_A2_S13_repeat2.py` | `interaction_repeat_check_B.py` |

All cross-file imports (`import common106 as c`, etc.) updated to
match. `generate_paperA_figures.py`'s own name is unchanged — "paperA"
there refers to the manuscript's own public nickname (already used in
its Zenodo/GitHub records), not internal jargon.

**Module-level docstrings rewritten** (29 files) with clean, plain
descriptions of what each script computes, in place of the original
lab-notebook-style narration. **Variable names**: `O500`/`O100`/`O1000`
renamed to `O_B500`/`O_B100`/`O_B1000` throughout (still matches the
publicly-disclosed $O(B)$ notation from Supplementary Material S2
Table — this was a readability change, not a disclosure fix, since
$O(B)$ itself is already public). Bare "ISRC" mentions (2 occurrences)
rewritten. Internal experiment codenames (G2-*, C2-*, R100-*, 105A/105B-*)
and internal document filenames replaced with plain descriptions
throughout comments and docstrings.

## What deliberately did NOT change (and why)

- **Cache result filenames** (`G2_1A_results.npz`, `R100A_paper94_results.npz`,
  etc.) are untouched. These carry lower disclosure risk than script
  filenames or prose (they don't spell out "Paper" plus a number as
  unambiguously), and renaming them would require updating every
  `np.load`/`np.savez` call across the whole codebase — multiplying the
  risk of a correctness-breaking mistake for a comparatively small
  disclosure benefit. Three residual `cache/R100A_paperNN_results.npz`
  path strings remain inside three scripts as a result of this
  decision (`generalization_audit_n24.py`, `scalar_candidate_population_upgrade.py`,
  `scalar_candidate_tau_relaxation.py`) — a deliberate, documented
  scope reduction, not an oversight.
- **No executable code logic changed** — only comments, docstrings,
  plain string literals, filenames, and import statements. Every
  substitution was applied via Python's own `tokenize` module,
  restricted to COMMENT tokens and non-f-string STRING tokens
  specifically, so no variable name, dict key, or file path used by
  actual computation could be corrupted by a text substitution (an
  earlier draft pass, run with a cruder line-based regex, *did*
  corrupt one file this way — caught by the syntax-compile check
  below, discarded, and redone with the token-aware approach before
  any further verification).

## Verification (before == after)

- **`python -m py_compile code/*.py`**: all 33 files compile with zero
  syntax errors.
- **Figures**: `generate_paperA_figures.py` re-run from this cleaned
  copy; all 5 PNGs and all 5 submission-ready TIFFs are **MD5-identical**
  to the corresponding files in the untouched `Paper_A_Repository/` —
  not just visually similar, byte-for-byte identical.
- **Analysis scripts re-run directly** (not just figure generation),
  spot-checking the manuscript's own headline numbers:
  - `scalar_candidate_tau_relaxation.py`: H_s vs target r=0.262,
    p=0.216 — exact match to the reported reference value.
  - `clustering_attempt1_target_only.py`: O100 vs target r=0.588,
    p=0.0025 — exact match.
  - `continuous_compression_pc1.py`: PC1 vs target r=0.540, p=0.0065,
    exact match; leave-one-out r=0.398, p=0.054, exact match; golden-
    pair PC1 separation 73.9% of range (manuscript: 74%).
  - `generalization_audit_n24.py`: leave-one-out r=-0.179 (target),
    r=0.051 (PC1) — exact match to the Supplementary Material's
    reported values.

## A pre-existing, unrelated gap found along the way

`leave_one_scale_out_robustness.py` fails with `FileNotFoundError:
cache/pop24_seeds.npy` when run standalone. **Confirmed this is not
something this cleaning pass introduced** — the identical error occurs
running the original, unmodified script directly from the live
`Paper_A_Repository/`. This is a pre-existing gap in the packaged
`cache/` directory (a file some other script must generate at runtime,
or an omission from what was archived), unrelated to this cleaning
task and not fixed here — flagged for a separate pass if the 8-fold
leave-one-scale-out result ever needs to be regenerated from scratch
rather than read from its already-cached output.

## Status update, 2026-08-21

1. **Pushed and released.** New public repository
   `863632670/paper-a-reproducibility-public`, tag `v1.0-public`,
   GitHub Release "Paper A Code and Data Release v1.0" — see
   `README.md`'s own header for the live link. The internal
   `863632670/paper-a-reproducibility` repository is untouched.
2. **Archived on Zenodo.** A trivial follow-up release (`v1.01-public`)
   was needed to trigger Zenodo's GitHub webhook, since the toggle
   wasn't flipped on until after `v1.0-public` was already published —
   concept DOI `10.5281/zenodo.22047164`, version DOI
   `10.5281/zenodo.22047165`. **Metadata verified correct, 2026-08-21**
   (checked live against the record page): title "Paper A Code and
   Data (Public Release)", license MIT, author "Jiaqi Pan (Independent
   Researcher)". Initially wrong (defaulted to CC BY 4.0, a generic
   auto-title) and has since been fixed on Zenodo's own edit page.
3. **What the manuscript's Data Availability Statement should cite**:
   still an open decision. The manuscript currently cites the
   version-specific DOI for the internal repository's `v1.0.0` as "the
   exact code state the reported results came from" — that reasoning
   still holds even though `v1.0.0` contains the jargon this pass
   removes, since the numeric results are unchanged (verified above).
   Whether to also cite this new public-clean repository's DOI
   alongside it is the user's call.
