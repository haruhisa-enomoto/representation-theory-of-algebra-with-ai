"""Close the 24 tau-structures skipped by the claim-31 exhaustive census.

The n <= 6 census (claim 31, part A) verified TQ-OP on every valid
translation quiver over every tau-structure with at most 13 psi-orbits
(88,053 quivers, 0 failures) and recorded 24 skipped structures with
14-30 orbits.  This artifact closes ALL of them, by two lemmas plus a
symmetry- and connectivity-reduced enumeration.

LEMMA 1 (tau-empty triviality).  If every vertex is projective (no tau
relations: all chains have length 1), every D is deletable and reverse-
deletable: each w in D is itself a deleted projective (and injective),
reached at ladder layer 0.  Hence LP_k = C(n,k) on both sides and TQ-OP
is trivial.  This closes [5,(1,1,1,1,1)] and [6,(1,1,1,1,1,1)] with no
enumeration.

LEMMA 2 (product decomposition).  Deletability is checked per factor
ladder, and ladder mass never crosses between connected components of
the underlying graph (arrows + tau edges), so a disconnected TQ's
deletable-set counts are the convolution of its components' counts, and
reversal acts componentwise.  TQ-OP for a disconnected quiver follows
from TQ-OP for its components.  Every proper component here has < 6
vertices on a structure covered by the census or by this closure run
(n=5 skipped structures are closed first), so only CONNECTED picks need
enumeration.

SYMMETRY.  Permuting equal-length chains among themselves and
equal-length cycles among themselves is an automorphism of the tau
structure; it permutes psi-orbits and commutes with reversal, so
profiles are constant on symmetry classes of arrow picks.  Only
canonical picks (lexicographically minimal orbit mask in their class)
are enumerated.

Run from repo root:
    uv run python experiments/op-invariance/tq_census_skipped_closure.py
Outputs: data/op-invariance/tq_census_skipped_closure.json
         results/op-invariance/tq_census_skipped_closure.md
"""
from __future__ import annotations

import itertools
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from ladder_profile_translation_quivers import ladder_good

SKIPPED = [
    (5, (1, 1, 1, 1), (1,)),
    (5, (1, 1, 1, 2), ()),
    (6, (), (1, 1, 1, 1, 1, 1)),
    (6, (1,), (1, 1, 1, 1, 1)),
    (6, (1, 1), (1, 1, 1, 1)),
    (6, (1, 1, 1), (1, 1, 1)),
    (6, (1, 1, 1), (1, 2)),
    (6, (1, 1, 1), (3,)),
    (6, (1, 1, 1, 1), (1, 1)),
    (6, (1, 1, 1, 1), (2,)),
    (6, (1, 1, 2), (1, 1)),
    (6, (1, 1, 2), (2,)),
    (6, (1, 1, 1, 1, 1), (1,)),
    (6, (1, 1, 1, 2), (1,)),
    (6, (1, 1, 3), (1,)),
    (6, (1, 2, 2), (1,)),
    (6, (1, 1, 1, 1, 2), ()),
    (6, (1, 1, 1, 3), ()),
    (6, (1, 1, 2, 2), ()),
    (6, (1, 1, 4), ()),
    (6, (1, 2, 3), ()),
    (6, (2, 2, 2), ()),
]
TRIVIAL = [(5, (1, 1, 1, 1, 1), ()), (6, (1, 1, 1, 1, 1, 1), ())]


def build_tau(chains, cycles):
    tau = {}
    v = 0
    blocks = []
    for L in chains:
        ch = list(range(v, v + L))
        for i in range(1, L):
            tau[ch[i]] = ch[i - 1]
        blocks.append(("c", L, ch))
        v += L
    for m in cycles:
        cy = list(range(v, v + m))
        for i in range(m):
            tau[cy[i]] = cy[(i - 1) % m]
        blocks.append(("y", m, cy))
        v += m
    return tau, v, blocks


def psi_orbits(n, tau):
    inv_tau = {w: v for v, w in tau.items()}
    seen = set()
    orbits = []
    for u0 in range(n):
        for v0 in range(n):
            if (u0, v0) in seen:
                continue
            orb = set()
            stack = [(u0, v0)]
            while stack:
                (u, v) = stack.pop()
                if (u, v) in orb:
                    continue
                orb.add((u, v))
                if v in tau:
                    stack.append((tau[v], u))
                if u in inv_tau:
                    stack.append((v, inv_tau[u]))
            seen |= orb
            if all(a != b for (a, b) in orb):
                orbits.append(tuple(sorted(orb)))
    return orbits


def sym_group(blocks):
    """Vertex permutations from permuting equal blocks (same kind, same
    length), each block mapped identically (no internal rotation --
    orbit-mask canonicity only needs SOME subgroup, correctness does not
    require the full automorphism group)."""
    groups = defaultdict(list)
    for kind, L, verts in blocks:
        groups[(kind, L)].append(verts)
    perms = [list(range(sum(len(b[2]) for b in blocks)))]
    for _, blist in groups.items():
        if len(blist) == 1:
            continue
        new = []
        for base in perms:
            for pi in itertools.permutations(range(len(blist))):
                p = list(base)
                for i, j in enumerate(pi):
                    for a, b in zip(blist[i], blist[j]):
                        p[a] = base[b]
                new.append(p)
        perms = new
    return [tuple(p) for p in set(map(tuple, perms))]


def orbit_perm(orbits, orb_index, p):
    out = []
    for orb in orbits:
        img = tuple(sorted((p[a], p[b]) for (a, b) in orb))
        out.append(orb_index[img])
    return out


def profile(n, arrows, tau):
    in_nbrs = defaultdict(list)
    for (s, t) in arrows:
        in_nbrs[t].append(s)
    pm = sum(1 << v for v in range(n) if v not in tau)
    LP = [0] * (n + 1)
    for Dm in range(1 << n):
        good, term = ladder_good(n, in_nbrs, tau, pm, Dm, 6 * n + 12)
        if term and good:
            LP[bin(Dm).count('1')] += 1
    return LP


def connected(n, arrows, tau):
    par = list(range(n))
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    def uni(a, b):
        ra, rb = find(a), find(b)
        if ra != rb: par[ra] = rb
    for v, w in tau.items(): uni(v, w)
    for a, b in arrows: uni(a, b)
    return len(set(find(v) for v in range(n))) == 1


def close_structure(n, chains, cycles):
    t0 = time.time()
    tau, nn, blocks = build_tau(chains, cycles)
    assert nn == n
    orbits = psi_orbits(n, tau)
    k = len(orbits)
    orb_index = {o: i for i, o in enumerate(orbits)}
    perms = sym_group(blocks)
    ops = []
    for p in perms:
        ops.append(orbit_perm(orbits, orb_index, p))
    # vectorized canonical scan over all 2^k picks
    picks = np.arange(1 << k, dtype=np.int64)
    canon = picks.copy()
    for op in ops:
        img = np.zeros(1 << k, dtype=np.int64)
        for i, j in enumerate(op):
            img |= ((picks >> i) & 1) << j
        np.minimum(canon, img, out=canon)
    canonical = np.nonzero(canon == picks)[0]
    rev_tau = {w: v for v, w in tau.items()}
    checked = mism = disc = 0
    bad = []
    for pick in canonical:
        arrows = [a for i in range(k) if pick >> i & 1 for a in orbits[i]]
        if not connected(n, arrows, tau):
            disc += 1
            continue
        lp = profile(n, arrows, tau)
        lpr = profile(n, [(b, a) for (a, b) in arrows], rev_tau)
        checked += 1
        if lp != lpr:
            mism += 1
            bad.append(int(pick))
    return dict(n=n, chains=list(chains), cycles=list(cycles), orbits=k,
                group=len(perms), picks=1 << k, canonical=len(canonical),
                disconnected_skipped=disc, connected_checked=checked,
                mismatches=mism, bad_picks=bad,
                seconds=round(time.time() - t0))


def main():
    rows = []
    for (n, chains, cycles) in SKIPPED:
        r = close_structure(n, chains, cycles)
        rows.append(r)
        print(f"n={n} chains={chains} cycles={cycles}: {r['orbits']} orbits, "
              f"|G|={r['group']}, canonical {r['canonical']}/{r['picks']}, "
              f"connected checked {r['connected_checked']}, "
              f"mismatches {r['mismatches']}  [{r['seconds']}s]", flush=True)
    data = dict(trivial=[list(map(list, t[1:])) for t in TRIVIAL],
                closed=rows)
    (REPO_ROOT / "data/op-invariance/tq_census_skipped_closure.json").write_text(
        json.dumps(data, indent=1))
    ok = all(r["mismatches"] == 0 for r in rows)
    lines = ["# Closure of the 24 skipped tau-structures (n <= 6)", "",
             "Lemma 1 closes the 2 tau-empty structures; Lemma 2 restricts to",
             "connected picks; equal blocks are interchangeable (symmetry).", ""]
    for r in rows:
        lines.append(f"- n={r['n']} chains={r['chains']} cycles={r['cycles']}: "
                     f"{r['orbits']} orbits, {r['connected_checked']} connected "
                     f"canonical quivers, {r['mismatches']} mismatches")
    lines += ["", f"Verdict: {'ALL CLEAN' if ok else 'MISMATCHES FOUND'}"]
    (REPO_ROOT / "results/op-invariance/tq_census_skipped_closure.md").write_text(
        "\n".join(lines) + "\n")
    print("verdict:", "ALL CLEAN" if ok else "MISMATCHES FOUND")


if __name__ == "__main__":
    main()
