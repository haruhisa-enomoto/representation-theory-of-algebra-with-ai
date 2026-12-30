"""Exact U=0 verdicts for singular realizable components (affine layer).

For the pincer survivors of realizable_component_atlas.py (singular
quotients where Fredholm and folded-integrality both pass), the question
"does K delta = e_y have an INTEGRAL NONNEGATIVE solution with
delta(y) >= 1?" is decided here exactly:

1. Hermite normal form of K (column ops, K U = H lower-triangular-ish)
   gives (a) an integral particular solution delta_int or a proof none
   exists, and (b) a basis of the SATURATED integer kernel lattice
   ker_Z(K) = ker_Q(K) cap Z^N (the trailing columns of U).
2. delta = delta_int + sum t_i z_i, t in Z^d (d = dim ker <= 3 here).
   The nonnegativity polytope is bounded (orbit sums are fixed by the
   nonsingular folded system), so Fourier-Motzkin projection gives exact
   per-variable ranges; all integer points in the box are enumerated and
   checked against delta >= 0 and delta(y) >= 1.

Verdict per (case, y): NO_INTEGRAL_SOLUTION / NO_NONNEG_POINT /
FEASIBLE (with witnesses).  A case where every pincer-surviving source
gets a negative verdict is DEAD at U = 0.

Artifacts:
  data/op-invariance/singular_affine_exactness.json
  results/op-invariance/singular_affine_exactness.md
"""

from __future__ import annotations

import itertools
import json
import math
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)

from folded_cartan_mobius_verification import Quotient  # noqa: E402
from realizable_component_atlas import QuotientT, install_triality  # noqa: E402,F401

DATA = os.path.join(ROOT, "data", "op-invariance",
                    "singular_affine_exactness.json")
RESULTS = os.path.join(ROOT, "results", "op-invariance",
                       "singular_affine_exactness.md")


def hnf_column(K):
    """Column-style HNF: returns (H, U) with K @ U = H, U unimodular,
    H in column echelon (integer).  Pure Python, exact."""
    n = len(K)
    m = len(K[0])
    H = [row[:] for row in K]
    U = [[1 if i == j else 0 for j in range(m)] for i in range(m)]

    def col_op(j, k, a, b, c, d):
        # (col_j, col_k) <- (a*col_j + b*col_k, c*col_j + d*col_k)
        for M, rows in ((H, n), (U, m)):
            for i in range(rows):
                x, y = M[i][j], M[i][k]
                M[i][j], M[i][k] = a * x + b * y, c * x + d * y

    r = 0
    for i in range(n):
        piv = None
        for j in range(r, m):
            if H[i][j] != 0:
                piv = j
                break
        if piv is None:
            continue
        if piv != r:
            col_op(r, piv, 0, 1, 1, 0)
        for j in range(r + 1, m):
            # gcd process on (H[i][r], H[i][j]): (a, b) -> (b, a mod b)
            while H[i][j] != 0:
                qq = H[i][r] // H[i][j]
                col_op(r, j, 1, -qq, 0, 1)   # col_r -= qq * col_j
                col_op(r, j, 0, 1, 1, 0)     # swap col_r, col_j
        if H[i][r] < 0:
            col_op(r, r, -1, 0, 0, 1)
        r += 1
        if r == m:
            break
    return H, U


def solve_integral(K, rhs):
    """Solve K x = rhs over Z.  Returns (x or None, integer kernel basis)."""
    n, m = len(K), len(K[0])
    H, U = hnf_column(K)
    # verify K U = H
    for i in range(n):
        for j in range(m):
            s = sum(K[i][k] * U[k][j] for k in range(m))
            if s != H[i][j]:
                raise SystemExit("HNF verification failed")
    # forward solve H y = rhs (H column echelon: columns have staircase)
    y = [0] * m
    res = rhs[:]
    col = 0
    for i in range(n):
        if col < m and H[i][col] != 0:
            if res[i] % H[i][col] != 0:
                y = None
                break
            y[col] = res[i] // H[i][col]
            for r2 in range(n):
                res[r2] -= H[r2][col] * y[col]
            col += 1
        else:
            if res[i] != 0 and all(H[i][j] == 0 for j in range(col, m)):
                y = None
                break
            if res[i] != 0:
                raise SystemExit("echelon assumption violated")
    if y is not None and any(r != 0 for r in res):
        y = None
    kernel_cols = [j for j in range(m)
                   if all(H[i][j] == 0 for i in range(n))]
    kernel = [[U[i][j] for i in range(m)] for j in kernel_cols]
    if y is None:
        return None, kernel
    x = [sum(U[i][j] * y[j] for j in range(m)) for i in range(m)]
    # verify
    for i in range(n):
        if sum(K[i][k] * x[k] for k in range(m)) != rhs[i]:
            raise SystemExit("integral solve verification failed")
    return x, kernel


def fm_box(constraints, d):
    """constraints: list of (coeffs[d], const) meaning sum c_i t_i >= const.
    Returns per-variable [lo, hi] Fraction bounds via FM projection onto
    each axis, or None if infeasible over Q."""
    def eliminate(cons, var):
        pos = [c for c in cons if c[0][var] > 0]
        neg = [c for c in cons if c[0][var] < 0]
        zero = [c for c in cons if c[0][var] == 0]
        out = list(zero)
        for p in pos:
            for q in neg:
                a, b = p[0][var], -q[0][var]
                coeffs = [b * p[0][i] + a * q[0][i] for i in range(d)]
                out.append((coeffs, b * p[1] + a * q[1]))
        return out

    box = []
    for keep in range(d):
        cons = [(list(map(Fraction, c)), Fraction(b))
                for c, b in constraints]
        for var in range(d):
            if var != keep:
                cons = eliminate(cons, var)
                if len(cons) > 200000:
                    raise SystemExit("FM blowup")
        lo, hi = None, None
        for c, b in cons:
            a = c[keep]
            if a > 0:
                v = b / a
                lo = v if lo is None or v > lo else lo
            elif a < 0:
                v = b / a
                hi = v if hi is None or v < hi else hi
            else:
                if b > 0:
                    return None
        if lo is not None and hi is not None and lo > hi:
            return None
        box.append((lo, hi))
    return box


def analyze_source(K, j):
    n = len(K)
    rhs = [1 if i == j else 0 for i in range(n)]
    x0, kernel = solve_integral(K, rhs)
    if x0 is None:
        return {"verdict": "NO_INTEGRAL_SOLUTION"}
    d = len(kernel)
    if d == 0:
        ok = all(v >= 0 for v in x0) and x0[j] >= 1
        return {"verdict": "FEASIBLE" if ok else "NO_NONNEG_POINT",
                "witness": x0 if ok else None}
    cons = []
    for v in range(n):
        coeffs = [kernel[i][v] for i in range(d)]
        cons.append((coeffs, -x0[v]))
    cons.append(([kernel[i][j] for i in range(d)], 1 - x0[j]))
    box = fm_box(cons, d)
    if box is None:
        return {"verdict": "NO_NONNEG_POINT", "detail": "Q-infeasible"}
    ranges = []
    for lo, hi in box:
        if lo is None or hi is None:
            raise SystemExit("unbounded polytope — orbit-bound argument "
                             "violated; investigate")
        ranges.append(range(math.ceil(lo), math.floor(hi) + 1))
    for point in itertools.product(*ranges):
        delta = [x0[v] + sum(point[i] * kernel[i][v] for i in range(d))
                 for v in range(n)]
        if all(val >= 0 for val in delta) and delta[j] >= 1:
            return {"verdict": "FEASIBLE", "witness": delta,
                    "t": list(point)}
    return {"verdict": "NO_NONNEG_POINT",
            "detail": f"no integer point (box {[(str(l), str(h)) for l, h in box]})"}


def main():
    atlas = json.load(open(os.path.join(
        ROOT, "data", "op-invariance", "realizable_component_atlas.json")))
    tri = install_triality()
    out = []
    for e in atlas["results"]:
        if "pincer_survivors" not in e or not e["pincer_survivors"]:
            continue
        dn, n, pn = e["case"]
        q = QuotientT(dn, n, pn, tri if pn == "tri" else None)
        K = q.mesh_matrix()
        verdicts = []
        for y in e["pincer_survivors"]:
            j = q.index[tuple(y)]
            v = analyze_source(K, j)
            v["y"] = y
            verdicts.append(v)
        dead = all(v["verdict"] != "FEASIBLE" for v in verdicts)
        out.append({"case": e["case"], "family": e["family"],
                    "dead_at_U0": dead, "verdicts": verdicts})
        print(e["case"], "DEAD" if dead else
              "FEASIBLE sources remain", flush=True)

    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with open(DATA, "w") as fh:
        json.dump({"results": out}, fh, indent=1)
    lines = ["# Singular-case exact affine verdicts (U = 0)", ""]
    for e in out:
        lines.append(f"- {e['case']} [{e['family']}]: "
                     f"{'DEAD at U=0' if e['dead_at_U0'] else 'SURVIVORS'}")
        for v in e["verdicts"]:
            w = ""
            if v["verdict"] == "FEASIBLE":
                w = f" witness delta={v['witness']}"
            lines.append(f"    - y={v['y']}: {v['verdict']}"
                         f"{v.get('detail', '')}{w}")
    with open(RESULTS, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
