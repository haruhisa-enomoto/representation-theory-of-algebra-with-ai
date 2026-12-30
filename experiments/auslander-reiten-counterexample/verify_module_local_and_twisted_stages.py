"""Exact checks for the note

    threads/auslander-reiten-counterexample/notes/
    2026-12-10-121629-module-local-stages-attach-a-free-cell-and-twisted-stages-replace-integers-by-q-integers.md

Two groups of finite strata, all with the QPA engine (exact arithmetic over
Q and over prime fields).

FREE.  Stages with coefficients End_k(X) (Theorem 1, Proposition 2, Theorem 3).
  F1  degree 2, sphere:      k(a,b)/(aba, bab)            predicted (1+t^3)/(1-t^4)
  F2  degree 2, polynomial:  k(a,b)/(ba)                  predicted 1
  F3  degree 3, sphere:      12-dimensional one-vertex realization, (1+t^5)/(1-t^7)
  F4  degree 3, polynomial:  11-dimensional one-vertex realization, 1
  F5  degree 3, zero class, a 2-dimensional module: 23-dimensional algebra,
      predicted from the measured series P of the base by 1/P' = 1/P - t^2
  F6  degree 3, nonzero class, the same module: predicted (1+t^2)/(1-t^4)
      (computed from the cohomology ring k[c]xLambda(d); see the note)

TWISTED.  Square-zero extensions by a twisted regular bimodule in degree 2
(Theorem 5, Proposition 6).  Two families with a parameter nu:
  T1  10-dimensional, over the 5-dimensional k(a,b)/(ab)
  T2  24-dimensional, over the 12-dimensional three-cycle algebra k(a,b,c)/(abc)
Stratum: every nu in F_p^* for p in PRIMES, and nu in Q_NUS over Q.
Predicted: with r the least i >= 2 with 1 + (-nu) + ... + (-nu)^(i-1) = 0
(no such i: r = infinity), Ext^n(S,S) has dimension 1 for n = 0, for r | n,
and for n > r with n = 1 mod r, and 0 otherwise.  Also Ext^n(S,Gamma) has the
dimensions of Ext^n_A(S,A).  In the cases with r = infinity (they occur over Q)
the third syzygy M of S is not projective and has Ext^n(M,Gamma) = 0 for
1 <= n <= 8, Ext^1(M,M) of dimension 1 and Ext^n(M,M) = 0 for 2 <= n <= 8.

The script exits nonzero on any mismatch.  Paths are in traversal order.
"""

from __future__ import annotations

import hashlib
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "auslander-reiten-counterexample" / "module-local-and-twisted-stages.json"

FREE_FIELDS = [("Q", None), ("F2", 2), ("F3", 3), ("F5", 5)]
PRIMES = [2, 3, 5, 7, 11, 13]
Q_NUS = [Fraction(1), Fraction(-1), Fraction(2), Fraction(-2), Fraction(3), Fraction(-3),
         Fraction(1, 2), Fraction(-1, 2)]
FREE_DEG = 30
NONSIMPLE_DEG = 14
Q_DEG = 24
DUAL_DEG = 8


def field(p):
    return qpa.Field.rational() if p is None else qpa.Field.prime(p)


def scalar(F, p, x):
    """The element x (an integer or a Fraction) of the field F of characteristic p (None for Q)."""
    x = Fraction(x)
    if p is None:
        return F.element(x.numerator, x.denominator)
    return F.element((x.numerator * pow(x.denominator, -1, p)) % p)


def ext_dims(s, t, top):
    """dim Ext^n(s,t), n = 0..top, by Ext^n = Ext^1(Omega^(n-1) s, t)."""
    out = [s.hom_dimension_to(t)]
    cur = s
    for _ in range(top):
        out.append(cur.ext1_dimension(t))
        cur = cur.first_syzygy()
    return out


def series(num, den, top):
    """Coefficients of num/den up to degree top (integer lists, den[0] = 1)."""
    out = []
    for n in range(top + 1):
        v = num[n] if n < len(num) else 0
        for j in range(1, min(n, len(den) - 1) + 1):
            v -= den[j] * out[n - j]
        out.append(v)
    return out


def poly(d):
    top = max(d)
    return [d.get(i, 0) for i in range(top + 1)]


def dim(alg):
    """Dimension of a quotient algebra (the engine returns it as a string)."""
    return int(alg.dimension())


def regular(alg):
    return qpa.MatrixModule.direct_sum(alg.indecomposable_projectives())


def cyc2(F):
    pa = qpa.PathAlgebra(F, qpa.Quiver(["1", "2"], [("1", "2", "a"), ("2", "1", "b")]))
    return pa, pa.generator("a"), pa.generator("b")


def cyc3(F, extra=()):
    arrows = [("1", "2", "a"), ("2", "3", "b"), ("3", "1", "c")] + list(extra)
    verts = ["1", "2", "3"] + sorted({v for s, t, _ in extra for v in (s, t)} - {"1", "2", "3"})
    pa = qpa.PathAlgebra(F, qpa.Quiver(verts, arrows))
    return pa, {name: pa.generator(name) for _, _, name in arrows}


def free_stratum(label, p):
    F = field(p)
    rows = []

    def record(name, got_dim, want_dim, got, want):
        ok = got_dim == want_dim and got == want
        rows.append({"field": label, "case": name, "dimension": got_dim, "ext": got, "predicted": want, "ok": ok})
        return ok

    # F1, F2: degree 2.
    pa, a, b = cyc2(F)
    base = pa.quotient([a * b])
    sb = base.simple_modules()
    assert ext_dims(sb[0], sb[0], 6) == [1, 0, 1, 0, 0, 0, 0], "base of F1 is not a two-sphere"
    g = pa.quotient([a * b * a, b * a * b])
    s = g.simple_modules()
    record("F1", dim(g), 6, ext_dims(s[0], s[0], FREE_DEG), series(poly({0: 1, 3: 1}), poly({0: 1, 4: -1}), FREE_DEG))
    base = pa.quotient([a * b, b * a])
    sb = base.simple_modules()
    assert ext_dims(sb[0], sb[0], 6) == [1, 0, 1, 0, 1, 0, 1], "base of F2 is not polynomial"
    g = pa.quotient([b * a])
    s = g.simple_modules()
    record("F2", dim(g), 5, ext_dims(s[0], s[0], FREE_DEG), [1] + [0] * FREE_DEG)

    # F3, F4: degree 3, X = S_1, I = injective hull (3,1), one new vertex w.
    pa, x = cyc3(F)
    base = pa.quotient([x["a"] * x["b"], x["b"] * x["c"]])
    sb = base.simple_modules()
    assert dim(base) == 7 and ext_dims(sb[0], sb[0], 8) == [1, 0, 0, 1, 0, 0, 0, 0, 0], "base of F3"
    base = pa.quotient([x["a"] * x["b"], x["b"] * x["c"], x["c"] * x["a"]])
    sb = base.simple_modules()
    assert dim(base) == 6 and ext_dims(sb[0], sb[0], 8) == [1, 0, 0, 1, 0, 0, 1, 0, 0], "base of F4"
    pa, x = cyc3(F, [("1", "w", "r"), ("w", "3", "p")])
    a, b, c, r, pp = (x[n] for n in "abcrp")
    g = pa.quotient([b * c, c * r, pp * c * a, r * pp - a * b])
    s = g.simple_modules()
    record("F3", dim(g), 12, ext_dims(s[0], s[0], FREE_DEG), series(poly({0: 1, 5: 1}), poly({0: 1, 7: -1}), FREE_DEG))
    g = pa.quotient([b * c, c * a, c * r, r * pp - a * b])
    s = g.simple_modules()
    record("F4", dim(g), 11, ext_dims(s[0], s[0], FREE_DEG), [1] + [0] * FREE_DEG)

    # F5, F6: degree 3, X = (1,2) of dimension 2 over the self-injective algebra with rad^4 = 0.
    one = [[scalar(F, p, 1)]]
    pa, x = cyc3(F)
    a, b, c = (x[n] for n in "abc")
    base = pa.quotient([a * b * c * a, b * c * a * b, c * a * b * c])
    xb = base.module_from_matrices([1, 1, 0], [("a", one)])
    pe = ext_dims(xb, xb, NONSIMPLE_DEG)
    assert dim(base) == 12 and pe == series(poly({0: 1, 2: 1}), poly({0: 1, 3: -1}), NONSIMPLE_DEG), "base of F5"
    inv = series([1], pe, NONSIMPLE_DEG)          # 1/P
    inv[2] -= 1                                   # 1/P - t^2
    split_pred = series([1], inv, NONSIMPLE_DEG)  # its inverse
    pa, x = cyc3(F, [("2", "w", "r"), ("w", "2", "p")])
    a, b, c, r, pp = (x[n] for n in "abcrp")
    common = [c * a * b * c, c * a * r, pp * r, r * pp * b * c]
    g = pa.quotient([a * b * c * a, b * c * a * b] + common)
    xg = g.module_from_matrices([1, 1, 0, 0], [("a", one)])
    record("F5", dim(g), 23, ext_dims(xg, xg, NONSIMPLE_DEG), split_pred)
    g = pa.quotient([a * b * c * a - a * r * pp, b * c * a * b - r * pp * b] + common)
    xg = g.module_from_matrices([1, 1, 0, 0], [("a", one)])
    record("F6", dim(g), 23, ext_dims(xg, xg, NONSIMPLE_DEG), series(poly({0: 1, 2: 1}), poly({0: 1, 4: -1}), NONSIMPLE_DEG))
    return rows


def twisted_order(nu, p):
    """Least i >= 2 with 1 + (-nu) + ... + (-nu)^(i-1) = 0; None if there is none."""
    if p is None:
        return 2 if nu == 1 else None
    x = (-nu) % p
    total, power = 1, 1
    for i in range(2, p + 1):
        power = power * x % p
        total = (total + power) % p
        if total == 0:
            return i
    raise AssertionError("no vanishing q-integer over a finite field")


def twisted_prediction(r, top):
    out = [1]
    for n in range(1, top + 1):
        out.append(1 if r is not None and (n % r == 0 or (n > r and n % r == 1)) else 0)
    return out


def t1(F, p, nu):
    pa = qpa.PathAlgebra(F, qpa.Quiver(["1", "2"], [("1", "2", "a"), ("2", "1", "b"), ("2", "2", "c")]))
    a, b, c = (pa.generator(n) for n in "abc")
    return pa.quotient([a * b * a * b, c * c, a * b * a - a * c, b * a * b - (c * b).scale_left(scalar(F, p, nu))])


def t1_base(F):
    pa, a, b = cyc2(F)
    return pa.quotient([a * b])


def t2(F, p, nu):
    quiver = qpa.Quiver(["1", "2", "3"], [("1", "2", "a"), ("2", "3", "b"), ("3", "1", "c"), ("2", "2", "l"), ("3", "3", "m")])
    pa = qpa.PathAlgebra(F, quiver)
    a, b, c, l, m = (pa.generator(n) for n in "abclm")
    e1 = a * b * c
    return pa.quotient([e1 * e1, l * l, m * m, e1 * a - a * l, l * b - b * m, m * c - (c * e1).scale_left(scalar(F, p, nu))])


def t2_base(F):
    pa, x = cyc3(F)
    return pa.quotient([x["a"] * x["b"] * x["c"]])


def twisted_stratum(label, p, nus):
    F = field(p)
    rows = []
    for name, build, build_base, want_dim in (("T1", t1, t1_base, 10), ("T2", t2, t2_base, 24)):
        base = build_base(F)
        sb = base.simple_modules()
        assert ext_dims(sb[0], sb[0], 6) == [1, 0, 1, 0, 0, 0, 0], f"base of {name} is not a two-sphere"
        base_dual = ext_dims(sb[0], regular(base), DUAL_DEG)
        for nu in nus:
            r = twisted_order(nu, p)
            top = Q_DEG if p is None else 2 * p + 3
            g = build(F, p, nu)
            s = g.simple_modules()
            got = ext_dims(s[0], s[0], top)
            want = twisted_prediction(r, top)
            dual = ext_dims(s[0], regular(g), DUAL_DEG)
            ok = dim(g) == want_dim and got == want and dual == base_dual
            syzygy = None
            if r is None:
                m = s[0]
                for _ in range(3):
                    m = m.first_syzygy()
                syzygy = {"dimension": m.dimension, "projective": bool(m.is_projective),
                          "self": ext_dims(m, m, DUAL_DEG)[1:], "regular": ext_dims(m, regular(g), DUAL_DEG)[1:]}
                ok = ok and not syzygy["projective"] and syzygy["self"] == [1] + [0] * (DUAL_DEG - 1) \
                    and syzygy["regular"] == [0] * DUAL_DEG
            rows.append({"field": label, "case": name, "nu": str(nu), "r": r, "dimension": dim(g),
                         "top": top, "ext": got, "predicted": want, "dual": dual, "base_dual": base_dual,
                         "third_syzygy": syzygy, "ok": ok})
    return rows


def main():
    start = time.time()
    free_rows = []
    for label, p in FREE_FIELDS:
        free_rows += free_stratum(label, p)
    twisted_rows = twisted_stratum("Q", None, Q_NUS)
    for p in PRIMES:
        twisted_rows += twisted_stratum(f"F{p}", p, list(range(1, p)))
    bad = [r for r in free_rows + twisted_rows if not r["ok"]]

    def digest(rows):
        return hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest()

    summary = {
        "free": {"fields": [l for l, _ in FREE_FIELDS], "cases": len(free_rows),
                 "mismatches": sum(not r["ok"] for r in free_rows), "table_sha256": digest(free_rows)},
        "twisted": {"fields": ["Q"] + [f"F{p}" for p in PRIMES], "cases": len(twisted_rows),
                    "mismatches": sum(not r["ok"] for r in twisted_rows), "table_sha256": digest(twisted_rows),
                    "contractible_cases": sum(r["r"] is None for r in twisted_rows),
                    "orders_seen": sorted({r["r"] for r in twisted_rows if r["r"] is not None})},
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"summary": summary, "free": free_rows, "twisted": twisted_rows}, indent=1) + "\n")
    print(json.dumps(summary, indent=1))
    print("seconds", round(time.time() - start, 1))
    for r in free_rows:
        print(r["field"], r["case"], "dim", r["dimension"], "ok" if r["ok"] else "MISMATCH", r["ext"][:15])
    for r in bad:
        print("MISMATCH", r)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
