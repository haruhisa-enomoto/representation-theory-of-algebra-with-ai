"""Strongly-Sperner refutation for abstract convex geometries: distributive
lattices J(P) already fail (even plain Sperner, k = 1).

Recorded witnesses (posets given by strict relations, transitively closed):
  W1: p=6, rel [(0,3),(0,4),(0,5),(1,3),(1,4),(1,5),(4,5)]         k=2
  W2: p=7, rel [(0,1),(0,3),(0,4),(0,5),(0,6),(1,4),(1,5),(1,6),
                (3,4),(3,5),(3,6),(4,5),(4,6)]                      k=1
  W3: p=8, rel [(0,3),(0,5),(0,7),(1,4),(1,5),(1,7),(2,3),(2,5),
                (2,7),(3,5),(3,7),(4,5),(4,7)]                      k=5

This script (a) re-verifies the witnesses — dk_flow for all three, plus an
independent brute-force max-antichain check for W2's k=1 failure; then (b)
re-runs the deterministic seeded hunt (seed 20260712) over random posets.

Ideal lattices are convex geometries, so any failure settles the abstract
question of bh-campaign ledger row 3.

Run from repo root:
    uv run python experiments/bh-campaign/jp_sperner_hunt.py [trials]
"""
from __future__ import annotations

import random
import sys
from itertools import combinations
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "lib" / "python"))

from subcat.sperner import dk_flow  # noqa: E402

WITNESSES = [
    # minimal ground set: J(bowtie + isolated point) on 5 elements —
    # 14 ideals, whitney [1,3,3,3,3,1], plain Sperner (k=1) fails
    (5, [(1, 0), (2, 0), (1, 4), (2, 4)], 1),
    (6, [(0, 3), (0, 4), (0, 5), (1, 3), (1, 4), (1, 5), (4, 5)], 2),
    (7, [(0, 1), (0, 3), (0, 4), (0, 5), (0, 6), (1, 4), (1, 5), (1, 6),
         (3, 4), (3, 5), (3, 6), (4, 5), (4, 6)], 1),
    (8, [(0, 3), (0, 5), (0, 7), (1, 4), (1, 5), (1, 7), (2, 3), (2, 5),
         (2, 7), (3, 5), (3, 7), (4, 5), (4, 7)], 5),
]


def transitive_close(rel):
    rel = set(rel)
    changed = True
    while changed:
        changed = False
        for (a, b) in list(rel):
            for (c, d) in list(rel):
                if b == c and (a, d) not in rel:
                    rel.add((a, d))
                    changed = True
    return rel


def ideals(p, rel):
    below = [0] * p
    for (a, b) in rel:
        below[b] |= 1 << a
    fam, seen, stack = [0], {0}, [0]
    while stack:
        cur = stack.pop()
        for x in range(p):
            if not cur & (1 << x) and (below[x] & ~cur) == 0:
                nxt = cur | (1 << x)
                if nxt not in seen:
                    seen.add(nxt)
                    fam.append(nxt)
                    stack.append(nxt)
    return fam


def sperner_fail_k(fam, p):
    n = len(fam)
    whitney = [0] * (p + 1)
    for c in fam:
        whitney[bin(c).count("1")] += 1
    rels = [(i, j) for i in range(n) for j in range(n)
            if i != j and fam[i] & fam[j] == fam[i]]
    desc = sorted(whitney, reverse=True)
    for k in range(1, p + 1):
        if dk_flow(n, rels, k) != sum(desc[:k]):
            return k, whitney
    return None, whitney


def brute_max_antichain_at_least(fam, size):
    n = len(fam)
    for combo in combinations(range(n), size):
        if all(not (fam[i] & fam[j] == fam[i] or fam[i] & fam[j] == fam[j])
               for i in combo for j in combo if i < j):
            return [fam[i] for i in combo]
    return None


# non-distributive 13-element convex geometry on 5 points failing k=1
# (whitney [1,3,3,3,2,1]; found by random closure sampling, seed 12)
FAMILY_WITNESS = ([0, 4, 8, 12, 16, 20, 21, 22, 24, 28, 29, 30, 31], 5, 1)


def verify_family_witness():
    fam, m, k_expect = FAMILY_WITNESS
    famset = set(fam)
    assert 0 in famset and (1 << m) - 1 in famset
    assert all((a & b) in famset for a in fam for b in fam), "not meet-closed"
    assert all(c == (1 << m) - 1 or any((c | (1 << x)) in famset
               for x in range(m) if not c & (1 << x))
               for c in fam), "not accessible"
    assert any((a | b) not in famset for a in fam for b in fam), \
        "unexpectedly distributive"
    k, whitney = sperner_fail_k(sorted(fam), m)
    ac = brute_max_antichain_at_least(sorted(fam), max(whitney) + 1)
    print(f"W-abstract m=5 (non-distributive, 13 elements): "
          f"whitney={whitney} fail at k={k} "
          f"(expected {k_expect}); antichain {ac}")
    return k == k_expect and ac is not None


def main():
    ok = verify_family_witness()
    for p, rel, k_expect in WITNESSES:
        fam = ideals(p, transitive_close(rel))
        k, whitney = sperner_fail_k(fam, p)
        status = "confirmed" if k == k_expect else f"MISMATCH (got {k})"
        print(f"W p={p}: |J(P)|={len(fam)} whitney={whitney} "
              f"fail at k={k_expect}: {status}")
        ok &= k == k_expect
        if k_expect == 1:
            ac = brute_max_antichain_at_least(fam, max(whitney) + 1)
            print(f"   independent brute-force antichain of size "
                  f"{max(whitney)+1}: {['0b'+format(x,'b') for x in ac]}"
                  if ac else "   BRUTE-FORCE CHECK FAILED")
            ok &= ac is not None
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    rng = random.Random(20260712)
    tested = fails = 0
    for _ in range(trials):
        p = rng.choice([5, 6, 7, 8])
        density = rng.choice([0.15, 0.25, 0.4, 0.6])
        rel = set()
        for a in range(p):
            for b in range(a + 1, p):
                if rng.random() < density:
                    rel.add((a, b))
        fam = ideals(p, transitive_close(rel))
        if len(fam) > 220:
            continue
        tested += 1
        k, _ = sperner_fail_k(fam, p)
        fails += k is not None
    print(f"seeded hunt: {tested} ideal lattices tested, {fails} "
          f"strongly-Sperner failures")
    print("witness verification:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
