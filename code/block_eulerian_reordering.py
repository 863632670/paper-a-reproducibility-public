"""
Causal test of whether block order (as opposed to block content)
matters for the target variable: splits the true trajectory into
non-overlapping blocks, then reconstructs alternative orderings via a
randomized graph-based chaining procedure that respects each block's
own entry/exit context, computing the target variable on each
reordered variant.
"""
import numpy as np
import core_simulation as c

GRAMMAR_ORDER = 5


def block_eulerian_chain(source, w, rng_seed):
    """Same algorithm as block_eulerian_reorder, but returns (blocks, chain)
    instead of the concatenated array, so callers (e.g. AB3-C2's simulated
    annealing) can continue optimizing the block ORDER directly."""
    n = len(source)
    n_blocks = n // w
    s_bin = (source[:n_blocks * w] > 0).astype(int)
    blocks = [s_bin[i * w:(i + 1) * w] for i in range(n_blocks)]

    entry_ctx = []
    for i in range(n_blocks):
        start = i * w
        if start >= GRAMMAR_ORDER:
            entry_ctx.append(tuple(s_bin[start - GRAMMAR_ORDER:start]))
        else:
            entry_ctx.append(None)
    exit_ctx = [tuple(b[-GRAMMAR_ORDER:]) for b in blocks]

    rng = np.random.RandomState(rng_seed)
    used = [False] * n_blocks
    chain = [0]
    used[0] = True
    current_exit = exit_ctx[0]

    for _ in range(n_blocks - 1):
        candidates = [i for i in range(n_blocks) if not used[i] and entry_ctx[i] == current_exit]
        if candidates:
            nxt = candidates[rng.randint(len(candidates))]
        else:
            remaining = [i for i in range(n_blocks) if not used[i]]
            nxt = remaining[rng.randint(len(remaining))]
        chain.append(nxt)
        used[nxt] = True
        current_exit = exit_ctx[nxt]

    return blocks, chain, rng


def block_eulerian_reorder(source, w, rng_seed):
    n = len(source)
    n_blocks = n // w
    s_bin = (source[:n_blocks * w] > 0).astype(int)
    blocks = [s_bin[i * w:(i + 1) * w] for i in range(n_blocks)]

    # entry context = 5 symbols immediately preceding block i in the ORIGINAL sequence
    # (for block 0, there is no preceding context; treat as None / always-matchable only by itself)
    entry_ctx = []
    for i in range(n_blocks):
        start = i * w
        if start >= GRAMMAR_ORDER:
            entry_ctx.append(tuple(s_bin[start - GRAMMAR_ORDER:start]))
        else:
            entry_ctx.append(None)
    exit_ctx = [tuple(b[-GRAMMAR_ORDER:]) for b in blocks]

    rng = np.random.RandomState(rng_seed)
    used = [False] * n_blocks
    chain = [0]
    used[0] = True
    current_exit = exit_ctx[0]

    for _ in range(n_blocks - 1):
        candidates = [i for i in range(n_blocks) if not used[i] and entry_ctx[i] == current_exit]
        if candidates:
            nxt = candidates[rng.randint(len(candidates))]
        else:
            remaining = [i for i in range(n_blocks) if not used[i]]
            nxt = remaining[rng.randint(len(remaining))]
        chain.append(nxt)
        used[nxt] = True
        current_exit = exit_ctx[nxt]

    new_bin = np.concatenate([blocks[i] for i in chain])
    return np.where(new_bin == 1, 1.0, -1.0)


data = np.load("cache/s13_m13.npz")
source13 = data["source13"]
macro13 = data["macro13"]

baseline = c.O_of_B(source13, macro13, B=500, rng_seed=0)
print("baseline O500:", baseline, "(paper: 1.993)")
print()

paper_vals = {
    50: [0.261, 3.090, 0.767],
    100: [0.583, 0.454, -0.251],
}

for w in [50, 100]:
    print(f"w={w}")
    n_blocks = len(source13) // w
    macro_trunc = macro13[:n_blocks * w]
    for i, seed in enumerate([1, 2, 3]):
        reordered = block_eulerian_reorder(source13, w, rng_seed=seed)
        o = c.O_of_B(reordered, macro_trunc, B=500, rng_seed=0)
        change = o - baseline
        print(f"  seed={seed}: O500={o:.3f} (change {change:+.3f})   paper: {paper_vals[w][i]:.3f}")
    print()
