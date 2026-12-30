"""Calibrate the transfer-matrix program for equivariant OP on `Z A_l`.

First discriminator for the program in
`threads/op-invariance/notes/2026-07-25-104720-transfer-matrix-route-to-equivariant-op.md`.

Setting.  `A = Lambda(n,l)` is the self-injective Nakayama algebra: cyclic quiver
on `n` vertices, `rad^l = 0`.  Its universal cover is
`R = A_infinity^infinity / rad^l`, the linear quiver on `Z` with `rad^l = 0`, and
`G = <shift by n>`.  `Gamma_R = Z A_l`: the indecomposables are the interval
modules `M[i,d]` (support `i, ..., i+d-1`, `1 <= d <= l`), `tau` shifts `i`, so
the `tau`-orbits are indexed by `d` and the slice coordinate is `i`.

The program predicts:

  * quotient closure is a *within-slice* condition (submodules of an interval are
    its suffixes, quotients its prefixes; a direct sum surjects onto `M[i,d]`
    only if one summand already does), so `X_Q` is the full shift on the alphabet
    of down-closed subsets of `{1,...,l}`, i.e. on heights `0..l`;
  * the transfer matrix weighted at the target is `M_Q(q)[s][t] = q^t`;
  * `sum_{C~ in L_Q(R)^G} q^{|C~/G|} = tr(M_Q(q)^n)`;
  * `M_S(q)` is `M_Q(q)^T` after reindexing intervals by right endpoint instead
    of left, so the two traces agree -- which is (EQ).

By claim 131 that trace must equal `R_Q(Lambda(n,l); q)`, which QPA computes
directly.  This script checks the whole chain against QPA for a grid of `(n,l)`.

Usage:
    bash tools/uv-run python experiments/op-invariance/transfer_matrix_nakayama_calibration.py
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import qpa

from subcat.qpa_lattice import Closure, enumerate_ind, profile

REPO = Path(__file__).resolve().parents[2]
P = 3


# ------------------------------------------------------------ polynomial glue

def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return out


def matrix_mul(A, B):
    n = len(A)
    return [[trim(sum_polys([poly_mul(A[i][k], B[k][j]) for k in range(n)]))
             for j in range(n)] for i in range(n)]


def sum_polys(polys):
    width = max((len(p) for p in polys), default=1)
    out = [0] * width
    for p in polys:
        for i, x in enumerate(p):
            out[i] += x
    return out


def trim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


# --------------------------------------------------------- the two computations

def transfer_trace(l: int, n: int) -> list[int]:
    """`tr(M_Q(q)^n)` for the full shift on heights `0..l`, weighted at the target."""
    size = l + 1
    M = [[[0] * t + [1] for t in range(size)] for _ in range(size)]   # q^t
    power = M
    for _ in range(n - 1):
        power = matrix_mul(power, M)
    return trim(sum_polys([power[i][i] for i in range(size)]))


def qpa_profile(n: int, l: int) -> list[int]:
    """`R_Q(Lambda(n,l); q)` straight from QPA."""
    field = qpa.Field.prime(P)
    quiver = qpa.Quiver([f"v{i}" for i in range(n)],
                        [(f"v{i}", f"v{(i + 1) % n}", f"a{i}") for i in range(n)])
    algebra = qpa.QuotientAlgebra.truncated(field, quiver, l)
    inds, stabilized = enumerate_ind(algebra, l)
    assert stabilized and len(inds) == n * l, (len(inds), n * l)
    lq, ls = Closure(inds, P).families()
    return profile(lq), profile(ls)


def closed_form(l: int, n: int) -> list[int]:
    """`(1 + q + ... + q^l)^n`, the prediction the trace should collapse to."""
    out = [1]
    for _ in range(n):
        out = poly_mul(out, [1] * (l + 1))
    return trim(out)


def main() -> None:
    started = time.time()
    results = []
    for n in (1, 2, 3, 4):
        for l in (2, 3, 4):
            if n * l > 12:                       # keep the 2^|ind| lattice cheap
                continue
            rq, rs = qpa_profile(n, l)
            trace = transfer_trace(l, n)
            form = closed_form(l, n)
            record = {
                "algebra": f"Lambda({n},{l})",
                "ind": n * l,
                "R_Q_from_qpa": rq,
                "R_S_from_qpa": rs,
                "transfer_trace": trace,
                "closed_form_(1+..+q^l)^n": form,
                "trace_matches_qpa": trace == rq,
                "closed_form_matches_qpa": form == rq,
                "op_holds": rq == rs,
            }
            print(json.dumps(record), flush=True)
            results.append(record)

    ok = all(r["trace_matches_qpa"] and r["closed_form_matches_qpa"]
             and r["op_holds"] for r in results)
    payload = {
        "script": "experiments/op-invariance/transfer_matrix_nakayama_calibration.py",
        "engine": "Rust QPA port via import qpa; subcat.qpa_lattice",
        "claim": ("on Z A_l the quotient-closure shift is the full shift on "
                  "heights 0..l, and tr(M_Q(q)^n) = R_Q(Lambda(n,l);q) = "
                  "(1+q+...+q^l)^n"),
        "field": f"GF({P})",
        "all_checks_pass": ok,
        "seconds": round(time.time() - started, 2),
        "results": results,
    }
    out = REPO / "data/op-invariance/transfer_matrix_nakayama_calibration.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print("ALL CHECKS PASS" if ok else "FAILURE")


if __name__ == "__main__":
    main()
