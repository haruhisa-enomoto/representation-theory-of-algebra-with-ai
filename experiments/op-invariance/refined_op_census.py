"""How much finer than OP is the Q/S coincidence?  A census over small algebras.

OP says `R_Q(A;q) = R_S(A;q)`, i.e. `L_Q(A)` and `L_S(A)` have the same
kept-size distribution.  This script asks whether the coincidence survives
finer statistics, on representation-finite algebras that are **not**
representation-directed as well as on directed ones:

  * `(size, total dimension)`   -- refine `q^|C|` by `t^{sum_{X in C} dim X}`
  * `(size, dimension vector)`  -- refine by the class of `sum_{X in C} [X]` in
                                   `K_0`, the strongest additive refinement
  * `(size, Loewy length multiset)` -- a non-additive control

A refinement that holds is a constraint every proof of OP must respect, and a
refinement that fails is a boundary: it says no bijection can be that natural.
The repo already records that no pointwise or fixed functorial Q/S bijection
exists and that `tau`/Nakayama/syzygy matchings are chiral, so the interesting
question is which *aggregate* statistics still coincide.

Algebras: truncated path algebras `kQ/rad^l` over `GF(3)` for all connected
quivers on up to four vertices with at most one arrow per ordered pair, filtered
to those whose indecomposable enumeration stabilizes (so `ind` is complete) and
that stay small enough to enumerate `2^|ind|` subsets.

Usage:
    bash tools/uv-run python experiments/op-invariance/refined_op_census.py
"""
from __future__ import annotations

import argparse
import itertools
import json
import time
from collections import Counter
from pathlib import Path

import qpa

from subcat.qpa_lattice import Closure, enumerate_ind, hom_matrix

REPO = Path(__file__).resolve().parents[2]


# ------------------------------------------------------------- quiver census

def connected(vertices, arrows) -> bool:
    if not arrows and len(vertices) > 1:
        return False
    adjacency = {v: set() for v in vertices}
    for s, t, _ in arrows:
        adjacency[s].add(t)
        adjacency[t].add(s)
    seen, stack = {vertices[0]}, [vertices[0]]
    while stack:
        v = stack.pop()
        for w in adjacency[v]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen) == len(vertices)


def has_oriented_cycle(vertices, arrows) -> bool:
    out = {v: set() for v in vertices}
    for s, t, _ in arrows:
        out[s].add(t)
    colour = {v: 0 for v in vertices}

    def visit(v):
        colour[v] = 1
        for w in out[v]:
            if colour[w] == 1 or (colour[w] == 0 and visit(w)):
                return True
        colour[v] = 2
        return False

    return any(colour[v] == 0 and visit(v) for v in vertices)


def quivers(max_vertices: int):
    """Connected quivers with at most one arrow per ordered pair, up to relabelling."""
    seen = set()
    for n in range(1, max_vertices + 1):
        vertices = [f"v{i}" for i in range(n)]
        pairs = [(a, b) for a in vertices for b in vertices if a != b]
        for size in range(max(0, n - 1), min(len(pairs), n + 2) + 1):
            for chosen in itertools.combinations(pairs, size):
                arrows = [(a, b, f"a{k}") for k, (a, b) in enumerate(chosen)]
                if not connected(vertices, arrows):
                    continue
                key = canonical_key(vertices, chosen)
                if key in seen:
                    continue
                seen.add(key)
                yield vertices, arrows, has_oriented_cycle(vertices, arrows)


def canonical_key(vertices, chosen):
    """Least edge set over all vertex relabellings, so isomorphic quivers collapse."""
    index = {v: i for i, v in enumerate(vertices)}
    best = None
    for perm in itertools.permutations(range(len(vertices))):
        mapped = tuple(sorted((perm[index[a]], perm[index[b]]) for a, b in chosen))
        if best is None or mapped < best:
            best = mapped
    return (len(vertices), best)


# ------------------------------------------------------------------ statistics

def stats(family, inds) -> dict:
    dims = [m.dimension for m in inds]
    dimvecs = [tuple(m.dimension_vector) for m in inds]
    loewy = [m.loewy_length for m in inds]
    by_size, by_dim, by_dimvec, by_loewy = Counter(), Counter(), Counter(), Counter()
    for C in family:
        size = len(C)
        by_size[size] += 1
        by_dim[(size, sum(dims[i] for i in C))] += 1
        vector = tuple(sum(dimvecs[i][k] for i in C) for k in range(len(dimvecs[0])))
        by_dimvec[(size, vector)] += 1
        by_loewy[(size, tuple(sorted(loewy[i] for i in C)))] += 1
    return {"size": by_size, "dim": by_dim, "dimvec": by_dimvec, "loewy": by_loewy}


def as_list(counter) -> list:
    return sorted((list(k) if isinstance(k, tuple) else k, v)
                  for k, v in counter.items())


# -------------------------------------------------------------------- one run

def run(vertices, arrows, cyclic_quiver, loewy, p, max_ind) -> dict | None:
    quiver = qpa.Quiver(vertices, arrows)
    try:
        algebra = qpa.QuotientAlgebra.truncated(qpa.Field.prime(p), quiver, loewy)
    except Exception:
        return None
    bound = min(loewy * len(vertices), 6)
    try:
        inds, stabilized = enumerate_ind(algebra, bound)
    except Exception:
        return None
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

    closure = Closure(inds, p)
    lq, ls = closure.families()
    sq, ss = stats(lq, inds), stats(ls, inds)

    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    self_injective = all(any(P.isomorphic_to(I) for I in injectives)
                         for P in projectives)

    return {
        "quiver": [(a, b) for a, b, _ in arrows],
        "vertices": len(vertices),
        "loewy": loewy,
        "quiver_has_oriented_cycle": cyclic_quiver,
        "ind": n,
        "representation_directed": directed,
        "self_injective": self_injective,
        "L_Q": len(lq),
        "L_S": len(ls),
        "R_Q": as_list(sq["size"]),
        "op_size": sq["size"] == ss["size"],
        "op_refined_by_total_dimension": sq["dim"] == ss["dim"],
        "op_refined_by_dimension_vector": sq["dimvec"] == ss["dimvec"],
        "op_refined_by_loewy_multiset": sq["loewy"] == ss["loewy"],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--p", type=int, default=3)
    parser.add_argument("--max-vertices", type=int, default=4)
    parser.add_argument("--max-ind", type=int, default=12)
    parser.add_argument("--out",
                        default="data/op-invariance/refined_op_census.json")
    args = parser.parse_args()

    started = time.time()
    results = []
    for vertices, arrows, cyclic in quivers(args.max_vertices):
        for loewy in (2, 3, 4):
            record = run(vertices, arrows, cyclic, loewy, args.p, args.max_ind)
            if record is None:
                continue
            print(json.dumps(record), flush=True)
            results.append(record)

    nondirected = [r for r in results if not r["representation_directed"]]
    payload = {
        "script": "experiments/op-invariance/refined_op_census.py",
        "engine": "Rust QPA port via import qpa; subcat.qpa_lattice",
        "field": f"GF({args.p})",
        "scope": (f"connected quivers on up to {args.max_vertices} vertices, at most "
                  f"one arrow per ordered pair, rad^l = 0 for l in 2,3,4, kept when "
                  f"the indecomposable enumeration stabilizes and |ind| <= {args.max_ind}"),
        "algebras": len(results),
        "non_directed": len(nondirected),
        "self_injective": sum(1 for r in results if r["self_injective"]),
        "op_holds_everywhere": all(r["op_size"] for r in results),
        "refined_by_total_dimension_everywhere":
            all(r["op_refined_by_total_dimension"] for r in results),
        "refined_by_dimension_vector_everywhere":
            all(r["op_refined_by_dimension_vector"] for r in results),
        "refined_by_loewy_multiset_everywhere":
            all(r["op_refined_by_loewy_multiset"] for r in results),
        "dimension_refinement_failures":
            [r["quiver"] for r in results if not r["op_refined_by_total_dimension"]][:10],
        "dimvec_refinement_failures":
            [r["quiver"] for r in results if not r["op_refined_by_dimension_vector"]][:10],
        "seconds": round(time.time() - started, 2),
        "results": results,
    }
    out = REPO / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({k: v for k, v in payload.items() if k != "results"}))


if __name__ == "__main__":
    main()
