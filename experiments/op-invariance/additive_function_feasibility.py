"""Check positive-additive-function feasibility for a translation-quiver
certificate.

An additive function on a translation quiver is l: V -> R with
    l(w) + l(tau w) = sum_{u in N^-(w)} l(u)   for every nonprojective w.
AR quivers of representation-finite artin algebras carry the module length,
which is a POSITIVE additive function with strict defect at projectives
(l(P) > sum_{u in N^-(P)} l(u)); general mesh translation quivers need not
(Igusa-Todorov / Brenner / Iyama characterizations; see
threads/op-invariance/notes/2026-07-12-1352-claude-tau-mesh-calculus-program.md
section 1 for exact pointers).

Usage:
    uv run python experiments/op-invariance/additive_function_feasibility.py \
        data/op-invariance/sigma_orbit_b4_counterexample_v1.json

Certificate JSON format: n, projective, injective, tau (dict), arrows
([tail, head] pairs), as in the sigma_orbit_b4 counterexample.

Result on that certificate (recorded 2026-07-12): the additive equality
system has a 2-dimensional solution space containing NO positive vector, so
the quiver admits no positive additive function whatsoever — it is not an
AR quiver, and 'positive additive function' separates it from every AR
quiver in one axiom.
"""
from __future__ import annotations

import json
import sys

import numpy as np


def main():
    path = sys.argv[1]
    d = json.loads(open(path).read())
    n = d["n"]
    proj = set(d["projective"])
    tau = {int(k): v for k, v in d["tau"].items()}
    in_nb = {v: [] for v in range(n)}
    for (u, w) in d["arrows"]:
        in_nb[w].append(u)

    rows = []
    for w in range(n):
        if w in proj:
            continue
        row = [0.0] * n
        row[w] += 1
        row[tau[w]] += 1
        for u in in_nb[w]:
            row[u] -= 1
        rows.append(row)
    A = np.array(rows)
    _, s, vt = np.linalg.svd(A)
    rank = int((s > 1e-9).sum())
    ns = vt[rank:].T
    dim = ns.shape[1]
    print(f"n={n}, equality rank={rank}, nullspace dim={dim}")

    rng = np.random.default_rng(0)
    found = found_defect = None
    for _ in range(500_000):
        c = rng.normal(size=dim)
        for sign in (1, -1):
            v = ns @ (sign * c)
            if (v > 1e-6).all():
                found = v
                ok = all(v[P] - sum(v[u] for u in in_nb[P]) > 1e-9
                         for P in proj)
                if ok:
                    found_defect = v
        if found_defect is not None:
            break
    print("positive additive function exists:", found is not None)
    print("with strict projective defects:", found_defect is not None)
    if found is not None:
        v = found / found.min()
        print("example (normalized):", np.round(v, 4))


if __name__ == "__main__":
    main()
