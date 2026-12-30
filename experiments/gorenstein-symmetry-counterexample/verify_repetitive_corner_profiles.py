"""Check the possible adjacent layers in periodic corners of two rational repetitive algebras."""

import argparse
import json
from itertools import combinations, product
from math import comb
from pathlib import Path

from sympy import Matrix, Symbol, cancel, degree, denom

CORE = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")
QUOTIENT = Path("data/gorenstein-symmetry-counterexample/edge-corestriction.json")


def permissible_vertices(base, ideal, vertices):
    """Columns of A[T,T]^{-1}A[T,*] which are polynomials in the return degree."""
    constant = base.extract(vertices, vertices)
    linear = ideal.extract(vertices, vertices)
    columns = range(base.cols)
    inverse = constant.inv()
    first = inverse * (
        ideal.extract(vertices, columns)
        - linear * inverse * base.extract(vertices, columns)
    )
    tail = (inverse * linear) ** len(vertices) * first
    return {i for i in columns if tail[:, i].is_zero_matrix}


def components(vertices, edges):
    reachable = {v: {v} for v in vertices}
    for a, b in edges:
        reachable[a].add(b)
    for v in vertices:
        for a in vertices:
            if v in reachable[a]:
                reachable[a].update(reachable[v])
    return sorted(
        {
            tuple(b for b in vertices if b in reachable[a] and a in reachable[b])
            for a in vertices
        }
    )


def polynomial(matrix, q):
    return all(degree(denom(cancel(f)), q) == 0 for f in matrix)


def profile(cartan):
    base = Matrix(5, 5, lambda i, j: comb(5, i - j) if i >= j else 0)
    ideal = cartan - base
    vertices = range(5)
    masks = [s for n in range(1, 6) for s in combinations(vertices, n)]
    left = {s: permissible_vertices(base, ideal, s) for s in masks}
    right = {s: permissible_vertices(base.T, ideal.T, s) for s in masks}
    possible = [
        (s, t)
        for s, t in product(masks, repeat=2)
        if set(s) <= left[t] and set(t) <= right[s]
    ]
    classes = components(masks, possible)
    q = Symbol("q")
    old = base + q * ideal
    dual = q * base.T + ideal.T
    allowed = {(s, s) for s in masks}
    for group in classes:
        for s, t in product(group, repeat=2):
            if s == t or (s, t) not in possible:
                continue
            cs = old.extract(s, s).inv()
            ct = old.extract(t, t).inv()
            bridge = old.extract(t, s)
            backward = dual.extract(s, t)
            first = cs * (dual.extract(s, s) - backward * ct * bridge)
            second = (dual.extract(t, t) - bridge * cs * backward) * ct
            if polynomial(first, q) and polynomial(second, q):
                allowed.add((s, t))
    empty_neighbors = []
    for s in masks:
        mask_inverse = old.extract(s, s).inv()
        mask_dual = dual.extract(s, s)
        if polynomial(mask_inverse * mask_dual, q):
            empty_neighbors.append(s)
    assert all(len(group) == 1 for group in components(masks, allowed))
    return {
        "nonempty_pairs_after_first_test": len(possible),
        "nontrivial_first_components": [group for group in classes if len(group) > 1],
        "distinct_edges_left_inside_components": sorted(
            (s, t) for s, t in allowed if s != t
        ),
        "possible_neighbors_of_empty_layer": empty_neighbors,
        "possible_successors_of_full_layer": [t for s, t in possible if len(s) == 5],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    core = profile(Matrix(json.loads(CORE.read_text())["cartan_matrix"]))
    quotient = profile(
        Matrix(
            json.loads(QUOTIENT.read_text())["result"]["faithful_quotient"]["cartan"]
        )
    )
    assert (
        core["nonempty_pairs_after_first_test"] == 130
        and quotient["nonempty_pairs_after_first_test"] == 83
    )
    assert (
        core["possible_neighbors_of_empty_layer"] == [tuple(range(5))]
        and core["possible_successors_of_full_layer"] == [tuple(range(5))]
        and not quotient["possible_neighbors_of_empty_layer"]
    )
    record = json.loads(
        json.dumps({"field": "Q", "profiles": {"336": core, "260": quotient}})
    )
    if args.verify:
        if json.loads(args.verify.read_text()) != record:
            raise ValueError("The adjacent-layer tests differ from the stored result.")
    else:
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    print("Checked 961 nonempty directed pairs and 31 boundary masks for each core.")


if __name__ == "__main__":
    main()
