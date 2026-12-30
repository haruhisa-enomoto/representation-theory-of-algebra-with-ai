"""Base-case kill test on the (D6, 1/3, 1) standard algebra (m=2, s=1).

The realizable atlas (notes 143722, 145233) reduced the U = 0 periodic
corner to the family (D_{3m}, s/3, 1); at m=2, s=1 three synthetic
survivors sit on the trivalent orbit of ZD6/tau^3.  This experiment
tests whether they (or ANY base-case violation, any trace distribution
— not just U = 0) can materialize on the actual standard algebra of
that type.

Construction of the standard Hom matrix WITHOUT relation-guessing: the
algebra is STANDARD, so ind(mod A) is the mesh category of its AR
quiver, and H = K_full^{-1} where K_full is the mesh matrix of the full
AR quiver = ZD6/tau^3 (18 stable vertices) + 2 projective-injective
vertices inserted at a Riedtmann configuration:

  - a projective P with radical vertex w contributes column
    [P] - [w] (no tau term), arrows w -> P -> tau^{-1}(w), and joins
    the mesh ending at tau^{-1}(w) as an extra middle;
  - configurations are found by SEARCH: all pairs {w1, w2} of stable
    vertices such that det K_full = +-1 and K_full^{-1} >= 0 entrywise
    with positive diagonal (necessary properties of a genuine Hom
    matrix).  Every candidate passing the filter is tested (testing
    spurious candidates only strengthens a kill).

Base-case kill test, for each candidate H and every nonprojective Y:
enumerate ALL trace vectors u >= 0 integral with u_Y = 0 and
sum_X u_X dvec(X) = dvec(Y) (dvec from the projective rows of H; this
dimension equality is the DEFINING property of the base case, and the
trace multiplicity vector of any violation must satisfy it).  For each
such u check the package residue: delta = H(e_Y - u~) >= 0 everywhere,
delta = 0 on supp(u), delta(Y) >= 1.  If NO (Y, u) passes, the base
case is EMPTY on this algebra — all three synthetic survivors and every
U > 0 configuration die at once.

(The char-2 nonstandard sibling Lambda(2) is NOT standard, so its H is
not a mesh inverse; it needs the QPA oracle and is left to a paired
run — recorded in the results as out of scope here.)

Artifacts:
  data/op-invariance/d3m_survivor_base_case_kill.json
  results/op-invariance/d3m_survivor_base_case_kill.md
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
    Quotient, det_bareiss, matinv)

DATA = os.path.join(ROOT, "data", "op-invariance",
                    "d3m_survivor_base_case_kill.json")
RESULTS = os.path.join(ROOT, "results", "op-invariance",
                       "d3m_survivor_base_case_kill.md")


def build_extended(q, configs):
    """Mesh matrix of the full AR quiver: stable quotient + one
    projective per config vertex w (column [P]-[w]; extra middle of the
    mesh at tau^{-1}(w))."""
    stable = list(q.vertices)
    n_s = len(stable)
    labels = [("s",) + v for v in stable] + [("P", i)
                                             for i in range(len(configs))]
    N = len(labels)
    idx = {lab: k for k, lab in enumerate(labels)}
    K = [[0] * N for _ in range(N)]
    for z in stable:
        col = idx[("s",) + z]
        K[idx[("s",) + z]][col] += 1
        K[idx[("s",) + q.tau(z)]][col] += 1
        for mdl in q.middles(z):
            K[idx[("s",) + mdl]][col] -= 1
    for i, w in enumerate(configs):
        # projective column [P] - [rad P]
        K[idx[("P", i)]][idx[("P", i)]] += 1
        K[idx[("s",) + w]][idx[("P", i)]] -= 1
        # P is an extra middle of the mesh ending at tau^{-1}(w)
        z0 = q.normalize(w[0] + 1, w[1])
        K[idx[("P", i)]][idx[("s",) + z0]] -= 1
    return labels, K


def candidate_configurations(q):
    """All 2-subsets {w1, w2} of stable vertices giving det = +-1 and
    an entrywise-nonneg inverse with positive diagonal."""
    out = []
    verts = list(q.vertices)
    for w1, w2 in itertools.combinations(verts, 2):
        labels, K = build_extended(q, [w1, w2])
        det = det_bareiss(K)
        if det not in (1, -1):
            continue
        H = matinv(K)
        ok = all(H[i][j] >= 0 for i in range(len(K))
                 for j in range(len(K)))
        ok = ok and all(H[i][i] >= 1 for i in range(len(K)))
        if ok:
            out.append({"config": [list(w1), list(w2)],
                        "labels": labels,
                        "H": [[int(x) for x in row] for row in H]})
    return out


def base_case_search(labels, H):
    """Enumerate (Y, u) with dvec equality; return list of passing
    configurations (violation candidates surviving the package residue)."""
    N = len(labels)
    proj = [k for k, lab in enumerate(labels) if lab[0] == "P"]
    dvec = {j: tuple(H[p][j] for p in proj) for j in range(N)}
    passing = []
    checked = 0
    for jY in range(N):
        if labels[jY][0] == "P":
            continue
        target = dvec[jY]
        # knapsack: all u >= 0, u_Y = 0, sum u_X dvec X = target
        elig = [j for j in range(N)
                if j != jY and all(dvec[j][t] <= target[t]
                                   for t in range(len(proj)))
                and any(dvec[j][t] > 0 for t in range(len(proj)))]

        sols = []

        def rec(pos, remaining, current):
            if all(r == 0 for r in remaining):
                sols.append(dict(current))
                return
            if pos == len(elig):
                return
            j = elig[pos]
            dv = dvec[j]
            cap = min((remaining[t] // dv[t]) if dv[t] else 10 ** 9
                      for t in range(len(proj)))
            for c in range(cap, -1, -1):
                nxt = tuple(remaining[t] - c * dv[t]
                            for t in range(len(proj)))
                if any(x < 0 for x in nxt):
                    continue
                if c:
                    current[j] = c
                rec(pos + 1, nxt, current)
                current.pop(j, None)

        rec(0, list(target), {})
        for u in sols:
            checked += 1
            rhs = [(1 if j == jY else 0) - u.get(j, 0) for j in range(N)]
            delta = [sum(H[i][j] * rhs[j] for j in range(N))
                     for i in range(N)]
            if any(d < 0 for d in delta):
                continue
            if delta[jY] < 1:
                continue
            if any(delta[j] != 0 for j in u):
                continue
            passing.append({"Y": list(labels[jY]),
                            "u": {str(labels[j]): c for j, c in u.items()},
                            "delta": delta})
    return passing, checked


def full_criterion(H, E):
    """Pivot criterion for quotient-closure candidacy of E:
    det H_EE = +-1, H_EE^{-1} H_{E,Ec} >= 0, Schur H/H_EE >= 0.
    Returns (passes, H_EE_inv) with exact arithmetic."""
    N = len(H)
    E = sorted(E)
    Ec = [j for j in range(N) if j not in E]
    HEE = [[H[i][j] for j in E] for i in E]
    det = det_bareiss([row[:] for row in HEE])
    if det not in (1, -1):
        return False, None
    inv = matinv(HEE)
    # gate 1: H_EE^{-1} H_{E,Ec} >= 0
    for c in Ec:
        for r in range(len(E)):
            val = sum(inv[r][k] * H[E[k]][c] for k in range(len(E)))
            if val < 0:
                return False, None
    # gate 2: Schur complement >= 0
    for r in Ec:
        for c in Ec:
            corr = Fraction(0)
            for a in range(len(E)):
                for b in range(len(E)):
                    corr += H[r][E[a]] * inv[a][b] * H[E[b]][c]
            if H[r][c] - corr < 0:
                return False, None
    return True, inv


def e_layer_search(labels, H, passing):
    """For each residue-passing (Y, u): does ANY E with
    supp(u) <= E <= zero-locus(delta) pass the full criterion with
    numerical trace u?  Complete enumeration."""
    N = len(labels)
    out = []
    for p in passing:
        jY = labels.index(tuple(p["Y"]))
        u = {labels.index(eval(k)): v for k, v in p["u"].items()}
        delta = p["delta"]
        zero = [j for j in range(N) if delta[j] == 0 and j != jY]
        supp = sorted(u)
        free = [j for j in zero if j not in supp]
        found = []
        for rmask in range(1 << len(free)):
            E = sorted(supp + [free[t] for t in range(len(free))
                               if (rmask >> t) & 1])
            ok, inv = full_criterion(H, E)
            if not ok:
                continue
            # numerical trace of Y through E must reproduce u
            tr = [sum(inv[r][k] * H[E[k]][jY] for k in range(len(E)))
                  for r in range(len(E))]
            if all(tr[r] == u.get(E[r], 0) for r in range(len(E))):
                found.append([list(labels[j]) for j in E])
        out.append({"Y": p["Y"], "u": p["u"],
                    "zero_locus_size": len(zero),
                    "criterion_E_count": len(found),
                    "examples": found[:5]})
    return out


def main():
    q = Quotient("D6", 3, "id")
    candidates = candidate_configurations(q)
    print(f"valid configuration candidates: {len(candidates)}")
    report = {"candidates": len(candidates), "cases": []}
    for cand in candidates:
        passing, checked = base_case_search(cand["labels"], cand["H"])
        labels = [tuple(lab) for lab in cand["labels"]]
        elayer = e_layer_search(labels, cand["H"], passing)
        report["cases"].append(
            {"config": cand["config"], "u_vectors_checked": checked,
             "passing": passing, "e_layer": elayer})
        n_real = sum(1 for e in elayer if e["criterion_E_count"])
        print(f"config {cand['config']}: {checked} trace vectors, "
              f"{len(passing)} residue-passing, "
              f"{n_real} with a criterion-passing E")

    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with open(DATA, "w") as fh:
        json.dump(report, fh, indent=1)
    lines = ["# Base-case kill test on (D6, 1/3, 1) standard (m=2, s=1)",
             ""]
    lines.append(f"Configuration candidates (det +-1, H >= 0, diag >= 1): "
                 f"{report['candidates']}")
    any_full = False
    for c in report["cases"]:
        lines.append(f"- config {c['config']}: "
                     f"{c['u_vectors_checked']} dvec-matching trace "
                     f"vectors enumerated; "
                     f"{len(c['passing'])} pass the package residue")
        for e in c["e_layer"]:
            tag = (f"{e['criterion_E_count']} criterion-passing E"
                   if e["criterion_E_count"] else "NO criterion-passing E")
            lines.append(f"    - Y={e['Y']} u={e['u']} "
                         f"(zero locus {e['zero_locus_size']}): {tag}")
            if e["criterion_E_count"]:
                any_full = True
                for ex in e["examples"]:
                    lines.append(f"        E = {ex}")
    lines.append("")
    if not any_full:
        lines.append("VERDICT: E-LAYER KILL — no residue-passing (Y, u) "
                     "extends to a set E passing the full pivot "
                     "criterion with matching numerical trace, on any "
                     "configuration candidate.  The base case is EMPTY "
                     "on the standard (D6, 1/3, 1) algebra at m=2, s=1; "
                     "the three synthetic survivors die at the E-layer.")
    else:
        lines.append("VERDICT: residue configurations extend to full "
                     "criterion-passing E — the corner is NOT closed by "
                     "the numerical package on this algebra; the "
                     "remaining kill must be module-theoretic (actual "
                     "closure check / Zwara tower).")
    with open(RESULTS, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
