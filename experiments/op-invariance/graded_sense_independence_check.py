"""Graded sense-independence of direct-arm fibers (verification).

Claim (extends 1815 finding 4 to the GRADED level, needed to lift the
equioriented-arm restriction of the two-sided graded nerve theorem,
note 2026-07-13-1510): over an all-L overlap, the full graded fiber
table f_d(E; q) of a direct arm depends only on the arm LENGTH, not its
internal orientations.  Verified here for all 2^(k-1) sense patterns at
k = 2, 3 and e = 2, 3 (fiber tables identical state-by-state,
size-multiset-by-size-multiset).  Status: verified-computationally; the
proof (mixed-sense rule systems aggregate to the same beta-universal
eigenstructure) is the standing obligation.

Run: uv run python experiments/op-invariance/graded_sense_independence_check.py
"""

import sys
from itertools import product
sys.path.insert(0, "<local-path>")
from s2iprime_fiber_sweep import enumerate_line

def graded_fibers(k, ext_senses, e):
    nv = k + e
    senses = list(ext_senses) + [True] + [False]*(e-1)
    LQ_W, supp_W, _ = enumerate_line(nv, senses)
    fib = {}
    for C in LQ_W:
        E = frozenset((supp_W[m][0]-k, supp_W[m][1]-k) for m in C if supp_W[m][0] >= k)
        ysize = sum(1 for m in C if supp_W[m][0] < k)
        fib.setdefault(E, []).append(ysize)
    return {E: tuple(sorted(v)) for E, v in fib.items()}

for k in (2, 3):
    for e in (2, 3):
        tables = {}
        for ext in product([True, False], repeat=k-1):
            tables[ext] = graded_fibers(k, list(ext), e)
        vals = list(tables.values())
        same = all(v == vals[0] for v in vals)
        print(f"k={k} e={e}: graded fibers identical across {len(vals)} sense patterns: {same}")
        if not same:
            for ext, tab in tables.items():
                print("  ", ext, sorted(tab.items())[:2])
