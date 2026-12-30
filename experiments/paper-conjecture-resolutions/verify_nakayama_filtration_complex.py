"""Check the uniserial cut formula, complexes, and periodic filtration types.

QPA computes all submodules and cross-cut Hom spaces. Finite flag enumeration
uses those Hom spaces and the separately proved homogeneous-factor criterion.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from importlib.metadata import version
from itertools import combinations
import json
from pathlib import Path
import sys

import qpa


def uniserial(algebra, rank: int, length: int):
    positions = [[p for p in range(length) if p % rank == v] for v in range(rank)]
    matrices = []
    for v in range(rank):
        target = (v + 1) % rank
        if positions[v] and positions[target]:
            matrices.append((f"a{v}", [
                [int(q == p + 1) for q in positions[target]] for p in positions[v]
            ]))
    return algebra.module_from_integer_matrices([len(p) for p in positions], matrices)


def predicted_count(n: int, m: int) -> int:
    if m <= n:
        return 2 ** (m - 1)
    r = m % n
    if m < 2 * n:
        result = (r + 2) * 2 ** (n - 2) - (r + 1) * Fraction(2) ** (r - 2)
    else:
        c = 1 if r == 0 else (r + 3) * Fraction(2) ** (r - 2)
        result = c + (n - r - 1) * (r + 2) * Fraction(2) ** (n - 3)
    if isinstance(result, Fraction):
        assert result.denominator == 1
    return int(result)


def d_facets(size: int, left, right):
    return [frozenset([*(left(i) for i in range(1, a + 1)),
                       *(right(i) for i in range(1, size - a + 1))])
            for a in range(size + 1)]


def predicted_facets(n: int, m: int):
    if m <= n:
        return {frozenset(range(1, m))}
    r = m % n
    left, right = lambda i: i, lambda i: m - i
    if m < 2 * n:
        middle = frozenset(range(r + 1, n))
        return {middle | f for f in d_facets(r, left, right)}
    if r == n - 1:
        return set(d_facets(n - 1, left, right))
    middle = frozenset([r + 1, m - r - 1])
    low = d_facets(r, left, right)
    high = d_facets(n - r - 2, lambda i: r + 1 + i, lambda i: m - r - 1 - i)
    return {middle | f | g for f in low for g in high}


def analyze(algebra, n: int, m: int):
    module = uniserial(algebra, n, m)
    inclusions = module.all_submodules().flattened
    by_length = {inc.source.dimension: inc for inc in inclusions}
    assert len(inclusions) == len(by_length) == m + 1
    assert sorted(by_length) == list(range(m + 1))
    quotients = {i: inc.cokernel() for i, inc in by_length.items()}
    hom = {}
    for i in range(1, m):
        for j in range(i, m):
            actual = len(by_length[i].source.hom_basis_to(quotients[j]))
            predicted = sum(t % n == (i - j) % n for t in range(1, min(i, m - j) + 1))
            assert actual == predicted, (n, m, i, j, actual, predicted)
            hom[i, j] = actual
    vertices = [i for i in range(1, m) if hom[i, i] == 0]
    assert vertices == [i for i in range(1, m) if min(i, m - i) < n]
    faces = []
    filtration_types = set()
    length_distribution = {}
    for mask in range(1 << len(vertices)):
        cuts = tuple(v for a, v in enumerate(vertices) if mask >> a & 1)
        if any(hom[i, j] for i, j in combinations(cuts, 2)):
            continue
        faces.append(frozenset(cuts))
        full = (0, *cuts, m)
        gaps = [b - a for a, b in zip(full, full[1:])]
        if not all(d <= n or d % n == 0 for d in gaps):
            continue
        # A brick is specified by its top vertex and its length (at most n).
        beta = tuple(((m - b) % n, min(d, n)) for b, d in zip(full[1:], gaps))
        assert beta not in filtration_types
        filtration_types.add(beta)
        size = len(gaps)
        length_distribution[size] = length_distribution.get(size, 0) + 1
    face_set = set(faces)
    facets = {f for f in faces if not any(f | {v} in face_set for v in vertices if v not in f)}
    assert facets == predicted_facets(n, m), (n, m, facets, predicted_facets(n, m))
    assert len(filtration_types) == predicted_count(n, m)
    assert len({len(f) for f in facets}) == 1
    return {
        "rank": n, "length": m, "submodule_count": len(inclusions),
        "cross_hom_checks": len(hom), "solid_cut_lengths": vertices,
        "facets": sorted([sorted(f) for f in facets]),
        "filtration_count": len(filtration_types),
        "filtration_lengths": length_distribution,
        "types": sorted([list(beta) for beta in filtration_types]),
    }, filtration_types


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = []
    periodicity_checks = []
    for prime in (2, 3):
        field = qpa.Field.prime(prime)
        for n in range(2, 6):
            cap = 4 * n - 1
            quiver = qpa.Quiver([str(i) for i in range(n)],
                               [(str(i), str((i + 1) % n), f"a{i}") for i in range(n)])
            algebra = qpa.QuotientAlgebra.truncated(field, quiver, cap)
            assert algebra.dimension() == str(n * cap)
            all_types = {}
            for m in range(1, cap + 1):
                row, all_types[m] = analyze(algebra, n, m)
                row["field"] = f"GF({prime})"
                rows.append(row)
            for m in range(2 * n - 1, 3 * n):
                assert all_types[m] == all_types[m + n], (prime, n, m)
                periodicity_checks.append([prime, n, m, m + n])
            assert all_types[2 * n - 2] != all_types[3 * n - 2]
            print(f"GF({prime}), rank {n}, lengths 1..{cap}: passed", file=sys.stderr, flush=True)
    payload = {
        "engine": "QPA Rust Python binding", "version": version("qpa-rust"),
        "conventions": "right modules; cyclic arrows i->i+1; traversal-order paths; top at vertex 0",
        "scope": "GF(2), GF(3); cycle ranks 2..5; lengths 1..4n-1 over kQ/J^(4n-1)",
        "homogeneity_input": "proved uniserial criterion: factor length <= n or divisible by n",
        "cases": rows, "periodicity_checks": periodicity_checks,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n")


if __name__ == "__main__":
    main()
