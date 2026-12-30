#!/usr/bin/env python3
"""Compare the antichain relative-cohomology formula with QPA Ext groups."""

from __future__ import annotations

import argparse
import importlib.metadata
import importlib.util
import itertools
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CENSUS_SOURCE = ROOT / (
    "experiments/pure-injective-lattice-distributivity/poset-purity-census.py"
)
SPEC = importlib.util.spec_from_file_location("poset_purity_census", CENSUS_SOURCE)
assert SPEC is not None and SPEC.loader is not None
census = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(census)


def rank_mod_prime(rows, prime):
    if not rows:
        return 0
    matrix = [[entry % prime for entry in row] for row in rows]
    nrows = len(matrix)
    ncols = len(matrix[0])
    rank = 0
    for column in range(ncols):
        pivot = next(
            (row for row in range(rank, nrows) if matrix[row][column]),
            None,
        )
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][column], -1, prime)
        matrix[rank] = [(inverse * value) % prime for value in matrix[rank]]
        for row in range(nrows):
            if row == rank or not matrix[row][column]:
                continue
            factor = matrix[row][column]
            matrix[row] = [
                (left - factor * right) % prime
                for left, right in zip(matrix[row], matrix[rank], strict=True)
            ]
        rank += 1
        if rank == nrows:
            break
    return rank


def nonzero_antichains(leq):
    n = len(leq)
    for size in range(1, n + 1):
        for subset in itertools.combinations(range(n), size):
            if subset == (0,):
                continue
            if all(
                not leq[a][b] and not leq[b][a]
                for a, b in itertools.combinations(subset, 2)
            ):
                yield subset


def join_subset(join, subset):
    value = 0
    for vertex in subset:
        value = join[value][vertex]
    return value


def relative_simplex_ext_dimensions(leq, join, antichain, y, prime):
    """Cohomology dimensions of the relative simplex Hom complex."""
    cochains = {}
    for degree in range(len(antichain) + 1):
        cochains[degree] = [
            subset
            for subset in itertools.combinations(antichain, degree)
            if leq[y][join_subset(join, subset)]
        ]

    differential_ranks = {}
    for degree in range(len(antichain)):
        source = cochains[degree]
        target = cochains[degree + 1]
        target_index = {subset: index for index, subset in enumerate(target)}
        matrix = [[0] * len(source) for _ in target]
        for column, subset in enumerate(source):
            for vertex in antichain:
                if vertex in subset:
                    continue
                enlarged = tuple(sorted(subset + (vertex,)))
                row = target_index.get(enlarged)
                if row is None:
                    continue
                position = enlarged.index(vertex)
                matrix[row][column] = -1 if position % 2 else 1
        differential_ranks[degree] = rank_mod_prime(matrix, prime)

    return [
        len(cochains[degree])
        - differential_ranks.get(degree - 1, 0)
        - differential_ranks.get(degree, 0)
        for degree in range(len(antichain) + 1)
    ]


def qpa_ext_dimensions(module, projective, bound):
    dimensions = [len(module.hom_basis_to(projective))]
    for degree in range(1, bound + 1):
        syzygy = module.nth_syzygy(degree - 1)
        dimensions.append(syzygy.ext1(projective).dimension)
    return dimensions


def verify(nmax, prime):
    lattice_count = 0
    module_count = 0
    pair_count = 0
    for n in range(2, nmax + 1):
        for index, up in enumerate(census.bounded_posets(n)[n]):
            leq = census.leq_matrix(up)
            if not census.is_lattice(leq):
                continue
            lattice_count += 1
            _, join = census.lattice_ops(leq)
            algebra = census.build_algebra(leq, p=prime)
            projectives = algebra.indecomposable_projectives()
            submodules = projectives[0].all_submodules().flattened
            for antichain in nonzero_antichains(leq):
                support = tuple(
                    int(any(leq[c][vertex] for c in antichain))
                    for vertex in range(n)
                )
                inclusions = [
                    inclusion
                    for inclusion in submodules
                    if tuple(inclusion.source.dimension_vector) == support
                ]
                if len(inclusions) != 1:
                    raise RuntimeError(
                        f"expected one N_C at {(n, index, antichain)}, "
                        f"found {len(inclusions)}"
                    )
                module = inclusions[0].cokernel()
                for y, projective in enumerate(projectives):
                    actual = qpa_ext_dimensions(
                        module, projective, len(antichain)
                    )
                    predicted = relative_simplex_ext_dimensions(
                        leq, join, antichain, y, prime
                    )
                    if actual != predicted:
                        raise AssertionError(
                            {
                                "n": n,
                                "index_within_size": index,
                                "antichain": antichain,
                                "y": y,
                                "qpa": actual,
                                "relative_simplex": predicted,
                            }
                        )
                    pair_count += 1
                module_count += 1
    return {
        "engine": {
            "name": "qpa-rust Python binding",
            "version": importlib.metadata.version("qpa-rust"),
        },
        "field": f"GF({prime})",
        "module_side": "right",
        "maximum_lattice_size": nmax,
        "lattices": lattice_count,
        "nonzero_antichain_modules": module_count,
        "module_projective_pairs": pair_count,
        "mismatches": 0,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--nmax", type=int, default=6)
    parser.add_argument("--prime", type=int, default=2)
    args = parser.parse_args()
    print(json.dumps(verify(args.nmax, args.prime), sort_keys=True))


if __name__ == "__main__":
    main()
