"""Test: `R_Q(A;q)` is the q-integer product read off the length distribution.

The formula.  For a representation-finite algebra `A` let

    lambda_k = #{ X in ind A : composition length of X is k },

a partition of `|ind A|` whose first part is `lambda_1 = |Q_0|`.  Let `lambda'`
be its conjugate, `lambda'_i = #{k : lambda_k >= i}`.  The claim is

    R_Q(A;q)  =  prod_{i=1}^{|Q_0|} [ lambda'_i + 1 ]_q ,      [m]_q = 1+...+q^{m-1}.

Why this would settle OP.  The `k`-duality `D : mod A -> mod A^op` is a
length-preserving bijection `ind A -> ind A^op`, so `lambda` — and hence the
whole right-hand side — is op-invariant.  Since `R_S(A;q) = R_Q(A^op;q)`, the
formula gives `R_Q(A;q) = R_S(A;q)` immediately.

Sanity anchors.  For a hereditary algebra of Dynkin type the length of an
indecomposable is the height of the corresponding positive root, so `lambda` is
the height distribution and `lambda'` is the multiset of Coxeter exponents —
the formula then reduces to the classical factorization of the Poincaré
polynomial of the Weyl group.  For `Lambda(n,l)` it gives `(1+...+q^l)^n`.

Engine: `subcat.qpa_horn` (QPA traces/rejects -> Horn rules -> the Rust
`delete-layer-par` profiler), so `R_Q` and `R_S` are computed independently of
the formula.

Usage:
    bash tools/uv-run python experiments/op-invariance/length_partition_formula.py
"""
from __future__ import annotations

import argparse
import itertools
import json
import time
from collections import Counter
from pathlib import Path

import qpa

from subcat.qpa_horn import profiles
from subcat.qpa_lattice import Closure, enumerate_ind, hom_matrix

REPO = Path(__file__).resolve().parents[2]


def conjugate(partition) -> list[int]:
    if not partition:
        return []
    return [sum(1 for part in partition if part >= i)
            for i in range(1, max(partition) + 1)]


def q_integer_product(exponents) -> list[int]:
    out = [1]
    for b in exponents:
        factor = [1] * (b + 1)
        new = [0] * (len(out) + len(factor) - 1)
        for i, x in enumerate(out):
            if x:
                for j, y in enumerate(factor):
                    new[i + j] += x * y
        out = new
    return out


def predict(inds) -> tuple[list[int], list[int], list[int]]:
    lengths = Counter(m.dimension for m in inds)
    lam = [lengths[k] for k in range(1, max(lengths) + 1)]
    exps = conjugate(lam)
    return lam, exps, q_integer_product(exps)


# ------------------------------------------------------------------- algebras

def connected(vertices, arrows) -> bool:
    if len(vertices) == 1:
        return True
    adjacency = {v: set() for v in vertices}
    for s, t, _ in arrows:
        adjacency[s].add(t)
        adjacency[t].add(s)
    seen, stack = {vertices[0]}, [vertices[0]]
    while stack:
        v = stack.pop()
        for w in adjacency[v] - seen:
            seen.add(w)
            stack.append(w)
    return len(seen) == len(vertices)


def canonical_key(vertices, chosen):
    index = {v: i for i, v in enumerate(vertices)}
    best = None
    for perm in itertools.permutations(range(len(vertices))):
        mapped = tuple(sorted((perm[index[a]], perm[index[b]]) for a, b in chosen))
        if best is None or mapped < best:
            best = mapped
    return (len(vertices), best)


def census(max_vertices: int, loewys):
    seen = set()
    for n in range(1, max_vertices + 1):
        vertices = [f"v{i}" for i in range(n)]
        pairs = [(a, b) for a in vertices for b in vertices if a != b]
        for size in range(max(0, n - 1), min(len(pairs), n + 2) + 1):
            for chosen in itertools.combinations(pairs, size):
                if not connected(vertices, chosen and
                                 [(a, b, "x") for a, b in chosen] or []):
                    continue
                key = canonical_key(vertices, chosen)
                if key in seen:
                    continue
                seen.add(key)
                arrows = [(a, b, f"a{k}") for k, (a, b) in enumerate(chosen)]
                for loewy in loewys:
                    yield (f"Q{sorted(chosen)} rad^{loewy}", vertices, arrows, loewy)


def named_cases():
    def lin(n):
        v = [f"v{i}" for i in range(n)]
        return v, [(f"v{i}", f"v{i+1}", f"a{i}") for i in range(n - 1)]

    def cyc(n):
        v = [f"v{i}" for i in range(n)]
        return v, [(f"v{i}", f"v{(i+1) % n}", f"a{i}") for i in range(n)]

    out = []
    for n in (2, 3, 4, 5, 6):
        v, a = lin(n)
        for l in (2, 3, 4, 5, 6):
            out.append((f"A{n} linear rad^{l}", v, a, l))
    for n in (1, 2, 3, 4, 5, 6):
        v, a = cyc(n)
        for l in (2, 3, 4):
            out.append((f"Lambda({n},{l})", v, a, l))
    out.append(("D4 subspace", ["c", "x", "y", "z"],
                [("x", "c", "a"), ("y", "c", "b"), ("z", "c", "d")], 2))
    out.append(("D4 factorspace", ["c", "x", "y", "z"],
                [("c", "x", "a"), ("c", "y", "b"), ("c", "z", "d")], 2))
    out.append(("D5 subspace-ish", ["c", "x", "y", "z", "w"],
                [("x", "c", "a"), ("y", "c", "b"), ("z", "c", "d"),
                 ("c", "w", "e")], 2))
    out.append(("A4 zigzag", ["v0", "v1", "v2", "v3"],
                [("v0", "v1", "a"), ("v2", "v1", "b"), ("v2", "v3", "c")], 2))
    out.append(("A5 zigzag", ["v0", "v1", "v2", "v3", "v4"],
                [("v0", "v1", "a"), ("v2", "v1", "b"), ("v2", "v3", "c"),
                 ("v4", "v3", "d")], 2))
    out.append(("2-cycle + pendant in", ["v0", "v1", "p"],
                [("v0", "v1", "a"), ("v1", "v0", "b"), ("p", "v0", "c")], 2))
    out.append(("2-cycle + pendant out", ["v0", "v1", "p"],
                [("v0", "v1", "a"), ("v1", "v0", "b"), ("v0", "p", "c")], 2))
    out.append(("3-cycle + pendant in", ["v0", "v1", "v2", "p"],
                [("v0", "v1", "a"), ("v1", "v2", "b"), ("v2", "v0", "c"),
                 ("p", "v0", "d")], 2))
    out.append(("3-cycle + pendant out", ["v0", "v1", "v2", "p"],
                [("v0", "v1", "a"), ("v1", "v2", "b"), ("v2", "v0", "c"),
                 ("v0", "p", "d")], 2))
    out.append(("2-cycle + 2 pendants in", ["v0", "v1", "p", "r"],
                [("v0", "v1", "a"), ("v1", "v0", "b"), ("p", "v0", "c"),
                 ("r", "v1", "d")], 2))
    out.append(("triangle rad2", ["v0", "v1", "v2"],
                [("v0", "v1", "a"), ("v0", "v2", "b"), ("v1", "v2", "c")], 2))
    out.append(("triangle rad2 op", ["v0", "v1", "v2"],
                [("v1", "v0", "a"), ("v2", "v0", "b"), ("v2", "v1", "c")], 2))
    out.append(("commuting square rad2", ["v0", "v1", "v2", "v3"],
                [("v0", "v1", "a"), ("v0", "v2", "b"), ("v1", "v3", "c"),
                 ("v2", "v3", "d")], 2))
    return out


# ------------------------------------------------------------------ evaluation

def evaluate(name, vertices, arrows, loewy, p, max_ind, bound_cap):
    quiver = qpa.Quiver(vertices, arrows)
    try:
        algebra = qpa.QuotientAlgebra.truncated(qpa.Field.prime(p), quiver, loewy)
    except Exception:
        return None
    bound = min(loewy * len(vertices), bound_cap)
    try:
        inds, stabilized = enumerate_ind(algebra, bound)
    except Exception:
        return None
    if not stabilized or not inds or len(inds) > max_ind:
        return None

    closure = Closure(inds, p)
    rq, rs = profiles(closure)
    lam, exps, predicted = predict(inds)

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

    return {
        "algebra": name,
        "vertices": len(vertices),
        "loewy": loewy,
        "ind": n,
        "representation_directed": directed,
        "length_partition": lam,
        "predicted_exponents": exps,
        "R_Q": rq,
        "R_S": rs,
        "predicted": predicted,
        "formula_matches_R_Q": rq == predicted,
        "formula_matches_R_S": rs == predicted,
        "op_holds": rq == rs,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--p", type=int, default=3)
    parser.add_argument("--max-ind", type=int, default=40)
    parser.add_argument("--bound-cap", type=int, default=6)
    parser.add_argument("--max-vertices", type=int, default=4)
    parser.add_argument("--out",
                        default="data/op-invariance/length_partition_formula.json")
    args = parser.parse_args()

    started = time.time()
    results, seen = [], set()
    cases = list(named_cases()) + list(census(args.max_vertices, (2, 3, 4)))
    for name, vertices, arrows, loewy in cases:
        record = evaluate(name, vertices, arrows, loewy, args.p,
                          args.max_ind, args.bound_cap)
        if record is None:
            continue
        signature = (record["ind"], tuple(record["R_Q"]), name)
        if signature in seen:
            continue
        seen.add(signature)
        print(json.dumps(record), flush=True)
        results.append(record)

    failures = [r["algebra"] for r in results if not r["formula_matches_R_Q"]]
    payload = {
        "script": "experiments/op-invariance/length_partition_formula.py",
        "engine": "Rust QPA port via subcat.qpa_horn and lib/rust/op_profile",
        "formula": ("R_Q(A;q) = prod_i [lambda'_i + 1]_q where lambda_k counts "
                    "indecomposables of composition length k and lambda' is the "
                    "conjugate partition"),
        "field": f"GF({args.p})",
        "algebras": len(results),
        "non_directed": sum(1 for r in results if not r["representation_directed"]),
        "max_ind": max((r["ind"] for r in results), default=0),
        "formula_holds_for_R_Q": all(r["formula_matches_R_Q"] for r in results),
        "formula_holds_for_R_S": all(r["formula_matches_R_S"] for r in results),
        "op_holds_everywhere": all(r["op_holds"] for r in results),
        "failures": failures,
        "seconds": round(time.time() - started, 2),
        "results": results,
    }
    out = REPO / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({k: v for k, v in payload.items() if k != "results"}))


if __name__ == "__main__":
    main()
