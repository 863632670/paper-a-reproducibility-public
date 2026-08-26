# Extension Map — An Entry Point for Reproducing, Extending, or Attacking This Work

**Purpose**: not a reproduction walkthrough (that's `README.md`'s
"Reproducing each result" table) — this is the map for someone deciding
*what to do next* with this result: what's directly checkable, what's a
natural next step, and what's a real vulnerability worth trying to
break. Written so a reader doesn't have to reconstruct that map from
the paper's prose alone.

## What's directly reproducible with the code and data in this repository

- **The 2D Ising trajectory ensemble itself** — `core_simulation.py` +
  `checkerboard_metropolis_kernel.py` regenerate the full 24-seed
  population from random seeds alone (see `parameters/simulation_config.json`
  for the exact lattice size, temperature, and thermalization schedule).
- **The representation-transition comparison** — every scalar candidate
  (`scalar_candidate_*.py`), both discrete clustering attempts
  (`clustering_attempt1_*.py`, `clustering_attempt2_*.py`), and the
  continuous compression (`continuous_compression_pc1.py`) run directly
  against the cached trajectory data, reproducing the exact $r$/$p$
  values in the manuscript.
- **The prediction task** — recovering a known special-case trajectory
  pair from the population, via either path, is the actual claim under
  test; `generate_paperA_figures.py` reproduces every figure from the
  cached results.

## Natural extensions (not attempted here, no claim either way)

- **3D Ising, or a different critical system entirely** — the
  representation-transition question (does a continuous compression
  recover structure a discrete/scalar representation misses) was only
  tested in this one 2D system. A 3D lattice, or a different
  universality class, is a direct, structurally similar next test.
- **A different encoder for the continuous representation** — PC1 was
  used here; a learned nonlinear compression (autoencoder, VAE) is an
  open substitution nobody has run against this exact trajectory
  dataset.
- **A different prediction target** — the manuscript's target is one
  specific known special-case pair; other structural properties of the
  same trajectory ensemble may or may not show the same
  representation-dependence.

(These three connect directly to the broader representation-accessibility
question this result feeds into — see the companion framework repository
this work anchors, linked from `README.md`'s Citation section, for how
they're currently being approached at a more general level.)

## Where this result is most vulnerable to attack — try these first

Anyone trying to break this claim, rather than extend it, should start
here:

- **Random-representation control**: does a representation with no
  structural relationship to the target ever produce the same
  separation by chance, across many random seeds/projections? The
  manuscript's own robustness check (8-fold leave-one-scale-out) is the
  existing defense against this; a systematic random-baseline sweep
  beyond that fold structure has not been run.
- **Over-strong / leaking representation check**: does the continuous
  compression (PC1) implicitly encode the target itself, rather than
  general structure that happens to correlate with it? The manuscript's
  own leave-one-scale-out design is built to guard against this
  (excluding each scale in turn and re-testing), but a reader
  specifically trying to find leakage should check
  `leave_one_scale_out_robustness.py` first — that is the one script
  most directly built to answer this exact challenge.
- **Information-leakage in the discrete path's failure**: is it certain
  the six scalar candidates and two clustering attempts genuinely
  lacked the relevant structure, rather than a bug or a suboptimal
  clustering hyperparameter hiding it? `surrogate_diagnostic_test.py`
  is the manuscript's own answer to this — a reader unconvinced by it
  should look there first, not assume the negative result is
  unexamined.

## What this document is not

Not a claim that any of the above extensions or attacks have been
tried and survived — only the ones explicitly named in the manuscript
(the robustness/surrogate checks above) have actually been run. This
document exists so a reader deciding where to spend effort next doesn't
have to guess.

## Source documents

`README.md` (the reproduction table this document doesn't duplicate),
`PUBLIC_RELEASE_NOTES.md`, `parameters/simulation_config.json`.
