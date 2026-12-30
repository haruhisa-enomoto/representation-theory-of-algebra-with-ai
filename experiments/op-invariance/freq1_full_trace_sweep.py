"""Full-trace (U >= 0) base-case sweep over realizable components.

THEOREM P (note 2026-07-16-150319) says a base-case fake trace over a
self-injective algebra carries NO projective mass: supp(u) lies in the
single stable component C.  Hence the synthetic component equations

    K_q (delta|_C) = (e_Y - u~)|_C,   delta >= 0 integral,
    delta(Y) >= 1,  delta|supp(u~) = 0,  u~ >= 0 integral on C, u~_Y = 0

are a COMPLETE necessary-condition system for the base case on any
standard self-injective algebra with stable quiver ZDelta/<tau^n phi> —
for EVERY trace distribution, not only U = 0.  This experiment decides
that system exactly on the realizable representatives:

1. Orbit layer (n-independent!): folded system C-bar d = chi_(v_Y) - U-bar
   with C-bar the (valued) Cartan matrix of the folded graph; C-bar^{-1}
   is entrywise positive, so {U-bar >= 0 : d >= 0 integral, d(v_Y) >= 1}
   is a finite explicitly-enumerable set.
2. Vertex layer: every distribution u~ of each surviving U-bar over the
   orbits (Y excluded) is checked exactly: nonsingular K_q -> direct
   delta = K_q^{-1}(e_Y - u~) checks; singular K_q -> integral
   solvability (HNF) + bounded Fourier-Motzkin + complete lattice
   enumeration (machinery of singular_affine_exactness).

Any case with ZERO passing (Y, u~) has an EMPTY base case (both U = 0
and U > 0) on that component.  Caps: distributions per (case, source)
capped at 500000 — overflow reported as TRUNCATED, never silently.

Artifacts:
  data/op-invariance/freq1_full_trace_sweep.json
  results/op-invariance/freq1_full_trace_sweep.md
"""

from __future__ import annotations

import itertools
import json
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)

from folded_cartan_mobius_verification import (  # noqa: E402
    det_bareiss, matinv, folded_matrix)
from realizable_component_atlas import QuotientT, install_triality  # noqa: E402
from singular_affine_exactness import solve_integral, fm_box  # noqa: E402
import math  # noqa: E402

DATA = os.path.join(ROOT, "data", "op-invariance",
                    "freq1_full_trace_sweep.json")
RESULTS = os.path.join(ROOT, "results", "op-invariance",
                       "freq1_full_trace_sweep.md")

CAP = 500000

CASES = [
    ("D4", 5, "id"), ("D4", 5, "tri"), ("D4", 10, "tri"),
    ("D5", 7, "id"), ("D6", 9, "id"),
    ("E6", 11, "id"), ("E7", 17, "id"), ("E8", 29, "id"),
    # singular realizable
    ("D4", 10, "id"), ("D4", 5, "swap"), ("D4", 10, "swap"),
    ("D5", 14, "id"), ("D5", 7, "swap"), ("D6", 6, "id"),
    ("E6", 11, "flip"),
    ("A3", 3, "flip"), ("A3", 6, "flip"), ("A3", 9, "flip"),
    ("A5", 5, "flip"), ("A5", 10, "flip"), ("A7", 7, "flip"),
    # the D_{3m} core rep for cross-checking against the E-layer kill
    ("D6", 3, "id"),
]


def enumerate_ubar(Cbar_inv, vY, n_orb):
    """All U-bar >= 0 integral with d = Cbar_inv (chi_vY - U-bar) >= 0
    integral and d[vY] >= 1.  Cbar_inv > 0 makes the region finite."""
    base = [Cbar_inv[i][vY] for i in range(n_orb)]  # d for U-bar = 0
    out = []

    def rec2(w, d, prefix):
        if w == n_orb:
            if all(x >= 0 and x.denominator == 1 for x in d) and d[vY] >= 1:
                out.append(tuple(prefix))
            return
        c = 0
        cur = list(d)
        while True:
            rec2(w + 1, cur, prefix + [c])
            c += 1
            nxt = [cur[i] - Cbar_inv[i][w] for i in range(n_orb)]
            if any(x < 0 for x in nxt):
                break
            cur = nxt

    rec2(0, base, [])
    return out


def distributions(orbit_vertices, mass, banned):
    """All ways to put `mass` units on orbit_vertices (multisets),
    excluding `banned` vertex."""
    verts = [v for v in orbit_vertices if v != banned]
    if mass == 0:
        yield {}
        return
    for combo in itertools.combinations_with_replacement(verts, mass):
        d = {}
        for v in combo:
            d[v] = d.get(v, 0) + 1
        yield d


def check_nonsingular(Kinv, N, jY, u, idx):
    rhs = [(1 if j == jY else 0) - u.get(j, 0) for j in range(N)]
    delta = [sum(Kinv[i][j] * rhs[j] for j in range(N) if rhs[j])
             for i in range(N)]
    if any(x < 0 or x.denominator != 1 for x in delta):
        return None
    if delta[jY] < 1:
        return None
    if any(delta[j] != 0 for j in u):
        return None
    return [int(x) for x in delta]


def check_singular(K, N, jY, u):
    rhs = [(1 if j == jY else 0) - u.get(j, 0) for j in range(N)]
    x0, kernel = solve_integral(K, rhs)
    if x0 is None:
        return None
    d = len(kernel)
    if d == 0:
        ok = (all(v >= 0 for v in x0) and x0[jY] >= 1
              and all(x0[j] == 0 for j in u))
        return x0 if ok else None
    cons = []
    for v in range(N):
        cons.append(([kernel[i][v] for i in range(d)], -x0[v]))
    cons.append(([kernel[i][jY] for i in range(d)], 1 - x0[jY]))
    # complementarity: delta = 0 on supp u -> both >= and <=
    for j in u:
        cons.append(([kernel[i][j] for i in range(d)], -x0[j]))
        cons.append(([-kernel[i][j] for i in range(d)], x0[j]))
    box = fm_box(cons, d)
    if box is None:
        return None
    ranges = []
    for lo, hi in box:
        if lo is None or hi is None:
            raise SystemExit("unbounded affine box")
        ranges.append(range(math.ceil(lo), math.floor(hi) + 1))
    for point in itertools.product(*ranges):
        delta = [x0[v] + sum(point[i] * kernel[i][v] for i in range(d))
                 for v in range(N)]
        if (all(val >= 0 for val in delta) and delta[jY] >= 1
                and all(delta[j] == 0 for j in u)):
            return delta
    return None


def run_case(dn, n, pn):
    tri = install_triality() if pn == "tri" else None
    q = QuotientT(dn, n, pn, tri)
    K = q.mesh_matrix()
    N = len(q.vertices)
    det = det_bareiss([r[:] for r in K])
    orbits = q.tau_orbits()
    _, Kbar = folded_matrix(q, K)
    Cbar_inv = matinv(Kbar)
    owner = {}
    for oi, orb in enumerate(orbits):
        for v in orb:
            owner[v] = oi
    Kinv = matinv(K) if det != 0 else None

    survivors, truncated = [], False
    total_checked = 0
    for vY in range(len(orbits)):
        Y = orbits[vY][0]
        jY = q.index[Y]
        ubars = enumerate_ubar(Cbar_inv, vY, len(orbits))
        for ubar in ubars:
            # vertexwise distributions per orbit
            per_orbit = []
            for w, mass in enumerate(ubar):
                per_orbit.append(list(distributions(
                    [q.index[v] for v in orbits[w]], mass, jY)))
            count = 1
            for p in per_orbit:
                count *= len(p)
            if total_checked + count > CAP:
                truncated = True
                continue
            for parts in itertools.product(*per_orbit):
                u = {}
                for part in parts:
                    for j, c in part.items():
                        u[j] = u.get(j, 0) + c
                total_checked += 1
                if det != 0:
                    res = check_nonsingular(Kinv, N, jY, u, q.index)
                else:
                    res = check_singular(K, N, jY, u)
                if res is not None:
                    survivors.append(
                        {"Y": list(Y),
                         "u": {str(q.vertices[j] if False else
                                   list(q.vertices[j])): c
                               for j, c in u.items()},
                         "ubar": list(ubar)})
    return {"case": [dn, n, pn], "vertices": N, "detK": det,
            "orbit_count": len(orbits),
            "checked": total_checked, "truncated": truncated,
            "survivors": survivors}


def main():
    results = []
    for dn, n, pn in CASES:
        r = run_case(dn, n, pn)
        results.append(r)
        print(f"{r['case']}: {r['checked']} trace distributions checked"
              f"{' (TRUNCATED)' if r['truncated'] else ''}; "
              f"survivors: {len(r['survivors'])}", flush=True)

    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with open(DATA, "w") as fh:
        json.dump({"results": results}, fh, indent=1)
    lines = ["# Full-trace base-case sweep (Theorem P scope)", ""]
    lines.append("Complete enumeration of ALL trace distributions on the "
                 "stable component (Theorem P: no projective mass), per "
                 "realizable representative.  Verdicts exact.")
    lines.append("")
    for r in results:
        tag = " TRUNCATED" if r["truncated"] else ""
        lines.append(f"- {r['case']} ({r['vertices']} verts, det {r['detK']}"
                     f"): {r['checked']} distributions{tag}; "
                     f"survivors: {len(r['survivors'])}")
        for s in r["survivors"][:8]:
            lines.append(f"    - Y={s['Y']} u={s['u']} ubar={s['ubar']}")
        if len(r["survivors"]) > 8:
            lines.append(f"    ... {len(r['survivors']) - 8} more")
    with open(RESULTS, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
