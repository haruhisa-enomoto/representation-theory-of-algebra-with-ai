"""Probe two adjacency hypotheses on descended AR quivers.

For each representation-finite descent case (Q, I, rho) recorded in a search
output file, rebuild ind B_0 by knitting, the rho-orbits, the descended
lengths, and the AR adjacency of A: orbits [N], [N'] are adjacent when some
irreducible map N -> gN' or gN' -> N exists in mod B_0 (Kasjan: AR sequences
are compatible with separable base change), and tau_A[N] = [DTr N].

H1: every orbit of length n >= 2 is adjacent (irreducible map or tau^{+-1})
    to an orbit of length n-1.
Hw: for every realised length n >= 2, some orbit of length n is adjacent to
    an orbit of length n-1.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import qpa  # noqa: E402
from ar_knitting_qpa import knit_indecomposables, isomorphism_class_index, _irreducible_maps, _nonzero_indecomposable_summands  # noqa: E402
from descent_candidates import Candidate, cyclic_group  # noqa: E402
from descent_gap_search import build_algebra, twist  # noqa: E402
from descent_recheck import to_candidate  # noqa: E402


def probe(field, cand):
    quiver, algebra, names = build_algebra(field, cand)
    res = knit_indecomposables(algebra)
    assert res.exhausted
    mods = list(res.modules)
    order = len(cyclic_group(cand.rho))
    stab_v = []
    for v in range(cand.n):
        orb, x = set(), v
        while x not in orb:
            orb.add(x)
            x = cand.rho[x]
        stab_v.append(order // len(orb))
    orbit_of = [None] * len(mods)
    orbits = []
    for i, N in enumerate(mods):
        if orbit_of[i] is not None:
            continue
        members = [i]
        orbit_of[i] = len(orbits)
        cur = N
        for _ in range(order - 1):
            cur = twist(cur, algebra, quiver, cand, names)
            j = isomorphism_class_index(mods, cur)
            if j is None or orbit_of[j] is not None:
                break
            orbit_of[j] = len(orbits)
            members.append(j)
        orbits.append(members)
    length = []
    for members in orbits:
        N = mods[members[0]]
        w = sum(stab_v[v] * N.dimension_vector[v] for v in range(cand.n))
        length.append(w // (order // len(members)))
    adj = [set() for _ in orbits]
    for i, N in enumerate(mods):
        o = orbit_of[i]
        for morphism in _irreducible_maps(N, "irreducible_morphisms_ending_in"):
            for s in _nonzero_indecomposable_summands(morphism.source):
                j = isomorphism_class_index(mods, s)
                adj[o].add(orbit_of[j]); adj[orbit_of[j]].add(o)
        for morphism in _irreducible_maps(N, "irreducible_morphisms_starting_in"):
            for s in _nonzero_indecomposable_summands(morphism.range):
                j = isomorphism_class_index(mods, s)
                adj[o].add(orbit_of[j]); adj[orbit_of[j]].add(o)
        if not N.is_projective if hasattr(N, "is_projective") else True:
            pass
        try:
            t = N.d_tr()
        except Exception:
            t = None
        if t is not None and not t.is_zero:
            for s in _nonzero_indecomposable_summands(t):
                j = isomorphism_class_index(mods, s)
                if j is not None:
                    adj[o].add(orbit_of[j]); adj[orbit_of[j]].add(o)
    h1_fail = []
    for o in range(len(orbits)):
        n = length[o]
        if n >= 2 and not any(length[p] == n - 1 for p in adj[o]):
            h1_fail.append((n, list(mods[orbits[o][0]].dimension_vector), sorted(length[p] for p in adj[o])))
    realised = sorted(set(length))
    hw_fail = [n for n in realised if n >= 2 and not any(length[o] == n and any(length[p] == n - 1 for p in adj[o]) for o in range(len(orbits)))]
    return {"lengths": realised, "h1_fail": h1_fail, "hw_fail": hw_fail, "orbits": len(orbits)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--prime", type=int, default=2)
    args = ap.parse_args()
    field = qpa.Field.prime(args.prime)
    counts = {"cases": 0, "h1_fail": 0, "hw_fail": 0}
    with open(args.out, "w") as fh:
        for inp in args.inputs:
            for line in open(inp):
                rec = json.loads(line)
                if not rec.get("exhausted"):
                    continue
                cand = to_candidate(rec)
                r = probe(field, cand)
                r["candidate"] = {k: rec[k] for k in ("arrows", "rho", "relations", "level")}
                r["commutations"] = rec.get("commutations", [])
                counts["cases"] += 1
                if r["h1_fail"]:
                    counts["h1_fail"] += 1
                if r["hw_fail"]:
                    counts["hw_fail"] += 1
                    print("Hw FAIL:", json.dumps(r), flush=True)
                fh.write(json.dumps(r) + "\n")
                fh.flush()
    print("DONE", json.dumps(counts), flush=True)


if __name__ == "__main__":
    main()
