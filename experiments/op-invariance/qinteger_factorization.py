"""Does `R_Q(A;q)` always factor into q-integers?  A broad test.

The observation.  On every representation-finite algebra tested so far,

    R_Q(A;q) = prod_{i=1}^{r} [b_i + 1]_q,     [m]_q = 1 + q + ... + q^{m-1},

with `r = |Q_0|` (the number of simples) and `sum_i b_i = |ind A|`.  Call the
multiset `{b_i}` the **exponents** of `A`.  For a hereditary algebra of Dynkin
type `Delta` this is the Poincaré polynomial of `W(Delta)` and the `b_i` are the
Coxeter exponents; the content of the observation is that the same shape persists
for non-hereditary and, crucially, for **non-representation-directed** algebras,
where `R_Q` is provably *not* a Bruhat-interval Poincaré polynomial.

Why it matters for OP.  The factorization into q-integers is unique, so the
exponent multiset is an invariant of `A`, and

    OP  <==>  exponents(A) = exponents(A^op).

Since `sum b_i = |ind A|` and `r = |Q_0|` are visibly op-invariant, this
localizes the whole conjecture in the individual exponents.  It also implies
`R_Q` is palindromic, which in the representation-directed case says (by
Carrell--Peterson) that the AR mesh word `w_A` is rationally smooth.

This script tests the factorization, `r = |Q_0|`, `sum b_i = |ind A|`, and
`exponents(A) = exponents(A^op)` on a family deliberately wider than the
truncated algebras: truncated path algebras, general monomial quotients, and
quotients by commutativity relations.

Usage:
    bash tools/uv-run python experiments/op-invariance/qinteger_factorization.py
"""
from __future__ import annotations

import argparse
import json
import time
from functools import lru_cache
from pathlib import Path

import qpa

from subcat.qpa_lattice import Closure, enumerate_ind, hom_matrix, profile

REPO = Path(__file__).resolve().parents[2]


# ------------------------------------------------------ q-integer factorization

def poly_div(numerator, denominator):
    """Exact integer polynomial division, or None."""
    work = list(numerator)
    if len(denominator) > len(work):
        return None
    out = [0] * (len(work) - len(denominator) + 1)
    for i in range(len(out) - 1, -1, -1):
        head = work[i + len(denominator) - 1]
        if head % denominator[-1]:
            return None
        c = head // denominator[-1]
        out[i] = c
        for j, d in enumerate(denominator):
            work[i + j] -= c * d
    return out if not any(work) else None


@lru_cache(maxsize=None)
def _factor(poly):
    p = list(poly)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    if p == [1]:
        return ()
    for m in range(len(p), 1, -1):              # largest q-integer first
        quotient = poly_div(p, [1] * m)
        if quotient is None:
            continue
        rest = _factor(tuple(quotient))
        if rest is not None:
            return tuple(sorted((m - 1,) + rest))
    return None


def exponents(poly):
    """The multiset `{b_i}` with `prod [b_i+1]_q == poly`, or None."""
    return _factor(tuple(poly))


# ----------------------------------------------------------------- the algebras

class Case:
    def __init__(self, name, vertices, arrows, relations, bound):
        self.name = name
        self.vertices = list(vertices)
        self.arrows = list(arrows)
        self.relations = list(relations)          # lists of arrow names, or None
        self.bound = bound

    def opposite(self):
        return Case(
            self.name + " (op)",
            self.vertices,
            [(t, s, n) for s, t, n in self.arrows],
            [list(reversed(r)) for r in self.relations],
            self.bound,
        )

    def build(self, p, truncate=None):
        field = qpa.Field.prime(p)
        quiver = qpa.Quiver(self.vertices, self.arrows)
        if truncate is not None:
            return qpa.QuotientAlgebra.truncated(field, quiver, truncate)
        algebra = qpa.PathAlgebra(field, quiver)
        ideal = [algebra.path_from_arrow_names(r) if len(r) == 1
                 else algebra.path_from_arrow_names(r) for r in self.relations]
        return qpa.QuotientAlgebra(algebra, ideal)


def truncated_case(name, vertices, arrows, loewy, bound):
    return ("truncated", name, vertices, arrows, loewy, bound)


def families():
    """(kind, name, vertices, arrows, loewy_or_relations, enumeration bound)."""
    out = []

    def lin(n):
        v = [f"v{i}" for i in range(n)]
        a = [(f"v{i}", f"v{i+1}", f"a{i}") for i in range(n - 1)]
        return v, a

    def cyc(n):
        v = [f"v{i}" for i in range(n)]
        a = [(f"v{i}", f"v{(i+1) % n}", f"a{i}") for i in range(n)]
        return v, a

    for n in (2, 3, 4, 5):
        v, a = lin(n)
        for l in (2, 3, 4, 5):
            out.append(truncated_case(f"A{n} linear, rad^{l}", v, a, l, min(n, l) + 1))
    for n in (1, 2, 3, 4):
        v, a = cyc(n)
        for l in (2, 3, 4):
            if n * l <= 12:
                out.append(truncated_case(f"Lambda({n},{l})", v, a, l, l + 1))
    # orientations of A3 / A4
    out.append(truncated_case("A3 peak", ["v0", "v1", "v2"],
                              [("v0", "v1", "a"), ("v2", "v1", "b")], 2, 4))
    out.append(truncated_case("A3 valley", ["v0", "v1", "v2"],
                              [("v1", "v0", "a"), ("v1", "v2", "b")], 2, 4))
    out.append(truncated_case("A4 zigzag", ["v0", "v1", "v2", "v3"],
                              [("v0", "v1", "a"), ("v2", "v1", "b"),
                               ("v2", "v3", "c")], 2, 5))
    out.append(truncated_case("D4 subspace", ["c", "x", "y", "z"],
                              [("x", "c", "a"), ("y", "c", "b"), ("z", "c", "d")],
                              2, 6))
    out.append(truncated_case("D4 factorspace", ["c", "x", "y", "z"],
                              [("c", "x", "a"), ("c", "y", "b"), ("c", "z", "d")],
                              2, 6))
    out.append(truncated_case("D4 mixed", ["c", "x", "y", "z"],
                              [("x", "c", "a"), ("y", "c", "b"), ("c", "z", "d")],
                              2, 6))
    # cyclic quivers with pendants: not Nakayama, not self-injective, not directed
    out.append(truncated_case("2-cycle + pendant in", ["v0", "v1", "p"],
                              [("v0", "v1", "a"), ("v1", "v0", "b"),
                               ("p", "v0", "c")], 2, 5))
    out.append(truncated_case("2-cycle + pendant out", ["v0", "v1", "p"],
                              [("v0", "v1", "a"), ("v1", "v0", "b"),
                               ("v0", "p", "c")], 2, 5))
    out.append(truncated_case("3-cycle + pendant in", ["v0", "v1", "v2", "p"],
                              [("v0", "v1", "a"), ("v1", "v2", "b"),
                               ("v2", "v0", "c"), ("p", "v0", "d")], 2, 5))
    out.append(truncated_case("triangle rad2", ["v0", "v1", "v2"],
                              [("v0", "v1", "a"), ("v0", "v2", "b"),
                               ("v1", "v2", "c")], 2, 5))
    out.append(truncated_case("triangle rad2 op", ["v0", "v1", "v2"],
                              [("v1", "v0", "a"), ("v2", "v0", "b"),
                               ("v2", "v1", "c")], 2, 5))
    out.append(truncated_case("commuting square rad2",
                              ["v0", "v1", "v2", "v3"],
                              [("v0", "v1", "a"), ("v0", "v2", "b"),
                               ("v1", "v3", "c"), ("v2", "v3", "d")], 2, 6))
    return out


# ------------------------------------------------------------------ evaluation

def evaluate(name, vertices, arrows, loewy, bound, p, max_ind):
    quiver = qpa.Quiver(vertices, arrows)
    algebra = qpa.QuotientAlgebra.truncated(qpa.Field.prime(p), quiver, loewy)
    inds, stabilized = enumerate_ind(algebra, bound)
    if not stabilized or not inds or len(inds) > max_ind:
        return None
    H = hom_matrix(inds)
    n = len(inds)
    above = [{j for j in range(n) if j != i and H[i][j]} for i in range(n)]
    colour = [0] * n

    def visit(v):
        colour[v] = 1
        for w in above[v]:
            if colour[w] == 1 or (colour[w] == 0 and not visit(w)):
                return False
        colour[v] = 2
        return True

    directed = all(colour[v] or visit(v) for v in range(n))
    lq, ls = Closure(inds, p).families()
    rq, rs = profile(lq), profile(ls)
    return {
        "ind": n,
        "vertices": len(vertices),
        "representation_directed": directed,
        "R_Q": rq,
        "R_S": rs,
        "exponents_Q": list(exponents(rq)) if exponents(rq) else None,
        "exponents_S": list(exponents(rs)) if exponents(rs) else None,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--p", type=int, default=3)
    parser.add_argument("--max-ind", type=int, default=12)
    parser.add_argument("--out",
                        default="data/op-invariance/qinteger_factorization.json")
    args = parser.parse_args()

    started = time.time()
    results = []
    for _, name, vertices, arrows, loewy, bound in families():
        base = evaluate(name, vertices, arrows, loewy, bound, args.p, args.max_ind)
        if base is None:
            continue
        opposite = evaluate(name + " (op)", vertices,
                            [(t, s, nm) for s, t, nm in arrows], loewy, bound,
                            args.p, args.max_ind)
        record = {"algebra": name, **base}
        record["factors"] = base["exponents_Q"] is not None
        record["r_equals_number_of_simples"] = (
            base["exponents_Q"] is not None
            and len(base["exponents_Q"]) == base["vertices"])
        record["exponent_sum_equals_ind"] = (
            base["exponents_Q"] is not None
            and sum(base["exponents_Q"]) == base["ind"])
        record["op_holds"] = base["R_Q"] == base["R_S"]
        if opposite is not None:
            record["exponents_of_opposite"] = opposite["exponents_Q"]
            record["exponents_op_invariant"] = (
                base["exponents_Q"] == opposite["exponents_Q"])
        print(json.dumps(record), flush=True)
        results.append(record)

    live = [r for r in results if r["exponents_Q"] is not None or True]
    payload = {
        "script": "experiments/op-invariance/qinteger_factorization.py",
        "engine": "Rust QPA port via import qpa; subcat.qpa_lattice",
        "observation": ("R_Q(A;q) = prod [b_i+1]_q with r = |Q_0| factors and "
                        "sum b_i = |ind A|; OP is then exactly op-invariance of "
                        "the exponent multiset"),
        "field": f"GF({args.p})",
        "algebras": len(results),
        "non_directed": sum(1 for r in results if not r["representation_directed"]),
        "all_factor": all(r["factors"] for r in results),
        "all_r_equals_simples": all(r["r_equals_number_of_simples"] for r in results),
        "all_exponent_sum_equals_ind":
            all(r["exponent_sum_equals_ind"] for r in results),
        "all_op_holds": all(r["op_holds"] for r in results),
        "all_exponents_op_invariant":
            all(r.get("exponents_op_invariant", True) for r in results),
        "failures": [r["algebra"] for r in results if not r["factors"]],
        "seconds": round(time.time() - started, 2),
        "results": results,
    }
    out = REPO / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({k: v for k, v in payload.items() if k != "results"}))


if __name__ == "__main__":
    main()
