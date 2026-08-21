"""
Case-study (not population-level) check of the golden pair's own
first-order transition-matrix structure: tests specific claimed
differences in self-transition probability between the two most
target-divergent trajectories.
"""
import numpy as np
import core_simulation as c

np.set_printoptions(precision=4, suppress=True)


def transition_matrix(macro, n_bins=5):
    m_bin, edges = c.discretize(macro, n_bins=n_bins)
    counts = np.zeros((n_bins, n_bins))
    for a, b in zip(m_bin[:-1], m_bin[1:]):
        counts[a, b] += 1
    row_sums = counts.sum(axis=1, keepdims=True)
    P = np.divide(counts, row_sums, out=np.zeros_like(counts), where=row_sums > 0)
    return P, counts


def overall_self_transition_rate(counts):
    return float(np.trace(counts) / counts.sum())


for seed in [180013, 180009]:
    suffix = seed - 180000
    d = np.load(f"cache/s{suffix:02d}_corrected.npz")
    macro = d["macro"]
    P, counts = transition_matrix(macro)
    persistence = overall_self_transition_rate(counts)
    print(f"\n=== seed {seed} ===")
    print("Transition matrix P(bin_t+1 | bin_t):")
    print(P)
    print("Diagonal (self-transition probs per bin):", np.diag(P))
    print(f"Overall self-transition persistence (trace(counts)/total): {persistence:.4f}")

print("\n=== the original analysis claims check ===")
print("180013 most-extreme bin self-transition -- paper: 1.000")
print("180009 second-most-extreme bin leak -- paper: 0.108, no counterpart in 180013")
print("Overall persistence -- paper: 180013=0.9965, 180009=0.9927")
