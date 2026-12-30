#!/usr/bin/env python3
"""Exact D4/<tau^4> mesh-minor and cluster-tilting screen over GF(2)."""

from __future__ import annotations

import json
from itertools import combinations

import qpa
from sympy import Matrix


RANK = 4
PERIOD = 4
ORIENTED_EDGES = ((0, 1), (2, 1), (3, 1))


def vertex(i: int, p: int) -> str:
    return f"v{i}_{p % PERIOD}"


def index(i: int, p: int) -> int:
    return (p % PERIOD) * RANK + i


def build_mesh_algebra() -> qpa.QuiverAlgebra:
    vertices = [
        vertex(i, p) for p in range(PERIOD) for i in range(RANK)
    ]
    arrows: list[tuple[str, str, str]] = []
    horizontal: dict[tuple[int, int, int], str] = {}
    returning: dict[tuple[int, int, int], str] = {}
    for p in range(PERIOD):
        for i, j in ORIENTED_EDGES:
            h = f"h{i}{j}_{p}"
            r = f"r{j}{i}_{p}"
            arrows.append((vertex(i, p), vertex(j, p), h))
            arrows.append((vertex(j, p), vertex(i, p + 1), r))
            horizontal[(i, j, p)] = h
            returning[(j, i, p)] = r

    parent = qpa.PathAlgebra(
        qpa.Field.prime(2), qpa.Quiver(vertices, arrows)
    )
    generators = {
        name: parent.generator(name) for _, _, name in arrows
    }
    relations = []
    for p in range(PERIOD):
        centre_relation = None
        for leaf in (0, 2, 3):
            term = generators[
                returning[(1, leaf, (p - 1) % PERIOD)]
            ] * generators[horizontal[(leaf, 1, p)]]
            centre_relation = (
                term
                if centre_relation is None
                else centre_relation + term
            )
        relations.append(centre_relation)
        for leaf in (0, 2, 3):
            relations.append(
                generators[horizontal[(leaf, 1, (p - 1) % PERIOD)]]
                * generators[returning[(1, leaf, (p - 1) % PERIOD)]]
            )
    return qpa.QuiverAlgebra.from_quotient_algebra(
        parent.quotient(relations)
    )


def mesh_matrix() -> Matrix:
    size = RANK * PERIOD
    rows = [[0] * size for _ in range(size)]
    for p in range(PERIOD):
        for i in range(RANK):
            x = index(i, p)
            rows[x][x] += 1
            rows[index(i, p - 1)][x] += 1
        for i, j in ORIENTED_EDGES:
            rows[index(i, p)][index(j, p)] -= 1
            rows[index(j, p)][index(i, p + 1)] -= 1
    return Matrix(rows)


def complementary_minor(matrix: Matrix, subset: tuple[int, ...]) -> int:
    complement = [i for i in range(matrix.rows) if i not in subset]
    return int(
        matrix.extract(complement, complement).det(method="domain-ge")
    )


def tau(i: int) -> int:
    return index(i % RANK, i // RANK - 1)


def main() -> None:
    algebra = build_mesh_algebra()
    hom = Matrix(
        [[int(entry) for entry in row] for row in algebra.cartan_matrix()]
    )
    mesh = mesh_matrix()

    def compatible(i: int, j: int) -> bool:
        # Here [1]=tau on ZD4/<tau^4>.  Impose both Hom conventions so the
        # check is insensitive to whether QPA prints the Hom matrix transposed.
        return hom[i, tau(j)] == 0 and hom[j, tau(i)] == 0

    distribution: dict[int, int] = {}
    cluster_distribution: dict[int, int] = {}
    cluster_count = 0
    for subset in combinations(range(mesh.rows), RANK):
        determinant = complementary_minor(mesh, subset)
        distribution[determinant] = distribution.get(determinant, 0) + 1
        if all(compatible(i, j) for i in subset for j in subset):
            cluster_count += 1
            cluster_distribution[determinant] = (
                cluster_distribution.get(determinant, 0) + 1
            )

    result = {
        "schema": "d4-tau4-mesh-minor-screen-v1",
        "field": "GF(2)",
        "module_side": "mesh-category Hom spaces; determinant is convention-transpose invariant",
        "vertex_index": "4*p+i for i=0,1,2,3 and p mod 4",
        "mesh_algebra_dimension": int(sum(hom)),
        "mesh_determinant": int(mesh.det(method="domain-ge")),
        "all_four_subset_distribution": sorted(distribution.items()),
        "cluster_tilting_count": cluster_count,
        "cluster_tilting_minor_distribution": sorted(
            cluster_distribution.items()
        ),
        "canonical_slice": {
            "subset": [0, 1, 2, 3],
            "minor": complementary_minor(mesh, (0, 1, 2, 3)),
        },
        "negative_atoms": [
            {
                "subset": [0, 1, 2, 9],
                "minor": complementary_minor(mesh, (0, 1, 2, 9)),
            },
            {
                "subset": [0, 2, 3, 5],
                "minor": complementary_minor(mesh, (0, 2, 3, 5)),
            },
        ],
    }

    assert result["mesh_algebra_dimension"] == 112
    assert result["mesh_determinant"] == 0
    assert result["all_four_subset_distribution"] == [
        (-2, 8),
        (-1, 258),
        (0, 1396),
        (1, 158),
    ]
    assert result["cluster_tilting_count"] == 50
    assert result["cluster_tilting_minor_distribution"] == [(1, 50)]
    assert result["canonical_slice"]["minor"] == 1
    assert result["negative_atoms"] == [
        {"subset": [0, 1, 2, 9], "minor": -1},
        {"subset": [0, 2, 3, 5], "minor": -2},
    ]
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
