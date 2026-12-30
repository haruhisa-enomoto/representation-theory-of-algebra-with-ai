#!/usr/bin/env python3
"""Exact relative-minor obstruction screen for the RFS algebra (D4,1,1)."""

from __future__ import annotations

import json
from itertools import combinations, permutations

import qpa
from sympy import Matrix


PRIME = 3
RANK = 4
PERIOD = 5
LEAVES = (0, 2, 3)
ORIENTED_EDGES = ((0, 1), (2, 1), (3, 1))


def build_host():
    """Build Asashiba's standard type-(D4,1,1) algebra."""

    quiver = qpa.Quiver(
        ["c", "a", "b", "g"],
        [
            ("c", "a", "a2"),
            ("a", "c", "a1"),
            ("c", "b", "b0"),
            ("b", "c", "b1"),
            ("c", "g", "g0"),
            ("g", "c", "g1"),
        ],
    )
    parent = qpa.PathAlgebra(qpa.Field.prime(PRIME), quiver)
    x = {name: parent.generator(name) for _, _, name in quiver.arrows}
    cycles = [x["a2"] * x["a1"], x["b0"] * x["b1"], x["g0"] * x["g1"]]
    relations = [cycles[0] - cycles[1], cycles[1] - cycles[2]]
    relations.extend(
        [
            x["a1"] * x["b0"],
            x["a1"] * x["g0"],
            x["b1"] * x["a2"],
            x["b1"] * x["g0"],
            x["g1"] * x["a2"],
            x["g1"] * x["b0"],
        ]
    )
    # These source-faithful length-three relations are redundant after the
    # preceding relations, but keeping them makes the presentation explicit.
    relations.extend(
        [
            x["a2"] * x["a1"] * x["a2"],
            x["a1"] * x["a2"] * x["a1"],
            x["b0"] * x["b1"] * x["b0"],
            x["b1"] * x["b0"] * x["b1"],
            x["g0"] * x["g1"] * x["g0"],
            x["g1"] * x["g0"] * x["g1"],
        ]
    )
    quotient = parent.quotient(relations)
    return quotient, qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def hom_matrix(modules) -> list[list[int]]:
    return [
        [len(source.hom_basis_to(target) or []) for target in modules]
        for source in modules
    ]


def class_index(modules, candidate) -> int:
    for index, module in enumerate(modules):
        if (
            module.dimension_vector == candidate.dimension_vector
            and module.isomorphic_to(candidate)
        ):
            return index
    raise RuntimeError(f"module class not found: {candidate.dimension_vector}")


def stable_ar_graph(stable) -> tuple[list[list[int]], list[list[int]]]:
    outgoing: list[list[int]] = []
    incoming: list[list[int]] = []
    for module in stable:
        outgoing.append(
            sorted(
                class_index(stable, morphism.range)
                for morphism in module.irreducible_morphisms_starting_in()
                if not morphism.range.is_projective
            )
        )
        incoming.append(
            sorted(
                class_index(stable, morphism.source)
                for morphism in module.irreducible_morphisms_ending_in()
                if not morphism.source.is_projective
            )
        )
    return incoming, outgoing


def stable_tau_map(stable) -> list[int]:
    result = []
    for module in stable:
        sequence = module.almost_split_sequence()
        assert sequence is not None
        result.append(class_index(stable, sequence[0].source))
    return result


def mesh_index(i: int, p: int) -> int:
    return (p % PERIOD) * RANK + i


def mesh_matrix() -> Matrix:
    size = RANK * PERIOD
    rows = [[0] * size for _ in range(size)]
    for p in range(PERIOD):
        for i in range(RANK):
            x = mesh_index(i, p)
            rows[x][x] += 1
            rows[mesh_index(i, p - 1)][x] += 1
        for i, j in ORIENTED_EDGES:
            rows[mesh_index(i, p)][mesh_index(j, p)] -= 1
            rows[mesh_index(j, p)][mesh_index(i, p + 1)] -= 1
    return Matrix(rows)


def complementary_minor(matrix: Matrix, selected: tuple[int, ...]) -> int:
    omitted = [i for i in range(matrix.rows) if i not in selected]
    return int(matrix.extract(omitted, omitted).det(method="domain-ge"))


def symmetry_orbit(selected: tuple[int, ...]) -> set[tuple[int, ...]]:
    result: set[tuple[int, ...]] = set()
    for shift in range(PERIOD):
        for leaf_permutation in permutations(LEAVES):
            leaf_map = dict(zip(LEAVES, leaf_permutation, strict=True))
            image = []
            for value in selected:
                p, i = divmod(value, RANK)
                image.append(mesh_index(leaf_map.get(i, i), p + shift))
            result.add(tuple(sorted(image)))
    return result


def minor_orbits(matrix: Matrix, size: int) -> list[dict[str, object]]:
    universe = set(combinations(range(matrix.rows), size))
    unseen = set(universe)
    records = []
    while unseen:
        representative = min(unseen)
        orbit = symmetry_orbit(representative)
        assert orbit <= universe
        values = {complementary_minor(matrix, subset) for subset in orbit}
        assert len(values) == 1
        unseen.difference_update(orbit)
        records.append(
            {
                "representative": list(min(orbit)),
                "orbit_size": len(orbit),
                "determinant": values.pop(),
            }
        )
    return sorted(records, key=lambda row: tuple(row["representative"]))


def relative_recurrence(
    base, simple: int, expected: tuple[int, int]
) -> dict[str, object]:
    resolution = qpa.MatrixModule.projective_resolution_of_simple_module_over_endo(
        base, simple, 9
    )
    syzygies = resolution.syzygies
    earlier, later = expected
    assert len(syzygies) > later
    assert syzygies[earlier].is_direct_summand_of(syzygies[later])
    assert not syzygies[earlier].is_projective
    return {
        "simple": simple,
        "recurrence": f"K{earlier} is a direct summand of K{later}",
        "kernel_dimension_vectors": [
            list(module.dimension_vector) for module in syzygies
        ],
    }


def main() -> None:
    quotient, algebra = build_host()
    host_dimension = int(quotient.dimension())
    host_cartan = algebra.cartan_matrix()
    projectives = list(quotient.indecomposable_projectives())
    catalog = algebra.all_indec_modules_of_length_at_most(6)
    stable = [module for module in catalog if not module.is_projective]

    assert host_dimension == 14
    assert host_cartan == [
        [2, 1, 1, 1],
        [1, 2, 0, 0],
        [1, 0, 2, 0],
        [1, 0, 0, 2],
    ]
    assert len(projectives) == 4
    assert all(module.is_injective for module in projectives)
    assert len(catalog) == 24
    assert len(stable) == 20

    incoming, outgoing = stable_ar_graph(stable)
    tau_map = stable_tau_map(stable)

    # These graph checks identify the catalog entries geometrically, rather
    # than relying only on enumeration order.  The five trivalent entries are
    # the centre tau-orbit; the triples between them are the leaf orbits.
    assert [i for i in range(20) if len(incoming[i]) == len(outgoing[i]) == 3] == [
        0,
        16,
        17,
        18,
        19,
    ]
    assert incoming[0] == [4, 5, 6] and outgoing[0] == [7, 8, 9]
    assert incoming[19] == [7, 8, 9] and outgoing[19] == [12, 13, 14]
    assert incoming[16] == [12, 13, 14] and outgoing[16] == [1, 2, 3]
    expected_vectors = {
        0: [1, 0, 0, 0],
        4: [1, 1, 0, 0],
        5: [1, 0, 1, 0],
        6: [1, 0, 0, 1],
        12: [1, 1, 1, 0],
        16: [1, 1, 1, 1],
    }
    for index, vector in expected_vectors.items():
        assert list(stable[index].dimension_vector) == vector

    # This isomorphism identifies the abstract mesh coordinates with the QPA
    # catalog and intertwines the mesh translation with the computed AR
    # translation.
    mesh_to_stable = {
        0: 4,
        1: 0,
        2: 5,
        3: 6,
        4: 7,
        5: 19,
        6: 8,
        7: 9,
        8: 14,
        9: 16,
        10: 13,
        11: 12,
        12: 1,
        13: 17,
        14: 2,
        15: 3,
        16: 11,
        17: 18,
        18: 10,
        19: 15,
    }
    assert sorted(mesh_to_stable.values()) == list(range(20))
    for value, stable_index in mesh_to_stable.items():
        p, i = divmod(value, RANK)
        assert tau_map[stable_index] == mesh_to_stable[mesh_index(i, p - 1)]

    mesh = mesh_matrix()
    singleton_orbits = minor_orbits(mesh, 1)
    pair_orbits = minor_orbits(mesh, 2)
    triple_orbits = minor_orbits(mesh, 3)
    negative_singletons = [row for row in singleton_orbits if row["determinant"] < 0]
    negative_pairs = [row for row in pair_orbits if row["determinant"] < 0]
    negative_triples = [row for row in triple_orbits if row["determinant"] < 0]
    assert negative_singletons == [
        {"representative": [1], "orbit_size": 5, "determinant": -4}
    ]
    assert negative_pairs == [
        {"representative": [0, 2], "orbit_size": 15, "determinant": -1},
        {"representative": [0, 9], "orbit_size": 15, "determinant": -4},
        {"representative": [0, 10], "orbit_size": 30, "determinant": -1},
        {"representative": [1, 9], "orbit_size": 5, "determinant": -4},
    ]
    assert negative_triples == [
        {"representative": [0, 1, 14], "orbit_size": 30, "determinant": -1},
        {"representative": [0, 2, 3], "orbit_size": 5, "determinant": -1},
        {"representative": [0, 2, 8], "orbit_size": 30, "determinant": -1},
        {"representative": [0, 2, 9], "orbit_size": 15, "determinant": -3},
        {"representative": [0, 2, 11], "orbit_size": 15, "determinant": -1},
        {"representative": [0, 2, 12], "orbit_size": 30, "determinant": -1},
        {"representative": [0, 2, 15], "orbit_size": 15, "determinant": -1},
        {"representative": [0, 9, 14], "orbit_size": 30, "determinant": -1},
    ]

    candidates = [
        ("centre", (1,), -4, 1, (0, 2)),
        ("two same-slice leaves", (0, 2), -1, 1, (0, 2)),
        ("leaf and centre two steps away", (0, 9), -4, 3, (0, 4)),
        ("distinct leaves two steps apart", (0, 10), -1, 6, (0, 2)),
        ("two centres two steps apart", (1, 9), -4, 6, (0, 2)),
        ("triple orbit [0,1,14]", (0, 1, 14), -1, 1, (0, 2)),
        ("all three same-slice leaves", (0, 2, 3), -1, 1, (0, 2)),
        ("triple orbit [0,2,8]", (0, 2, 8), -1, 7, (0, 2)),
        ("triple orbit [0,2,9]", (0, 2, 9), -3, 4, (0, 4)),
        ("triple orbit [0,2,11]", (0, 2, 11), -1, 5, (1, 3)),
        ("triple orbit [0,2,12]", (0, 2, 12), -1, 1, (0, 2)),
        ("triple orbit [0,2,15]", (0, 2, 15), -1, 1, (0, 2)),
        ("triple orbit [0,9,14]", (0, 9, 14), -1, 4, (0, 4)),
    ]
    candidate_records = []
    for label, mesh_indices, expected_determinant, simple, recurrence in candidates:
        stable_indices = tuple(mesh_to_stable[index] for index in mesh_indices)
        selected = [stable[index] for index in stable_indices]
        base = [*projectives, *selected]
        matrix = hom_matrix(base)
        determinant = int(Matrix(matrix).det(method="domain-ge"))
        assert determinant == expected_determinant
        candidate_records.append(
            {
                "label": label,
                "mesh_indices": list(mesh_indices),
                "stable_catalog_indices": list(stable_indices),
                "selected_dimension_vectors": [
                    list(module.dimension_vector) for module in selected
                ],
                "endomorphism_cartan_matrix": matrix,
                "determinant": determinant,
                "infinite_relative_resolution_certificate": relative_recurrence(
                    base, simple, recurrence
                ),
            }
        )

    result = {
        "schema": "rfs-d4-s1-relative-minor-screen-v2",
        "qpa_port_commit": qpa.PORT_GIT_COMMIT,
        "field": f"GF({PRIME})",
        "module_side": "right modules",
        "presentation": "Asashiba standard RFS type (D4,1,1)",
        "stable_ar_quiver": "Z D4 / <tau^5>",
        "algebra_dimension": host_dimension,
        "algebra_cartan_matrix": host_cartan,
        "projective_injectives": len(projectives),
        "indecomposable_modules": len(catalog),
        "stable_indecomposable_modules": len(stable),
        "mesh_determinant": int(mesh.det(method="domain-ge")),
        "negative_singleton_orbits_under_C5_x_S3": negative_singletons,
        "negative_pair_orbits_under_C5_x_S3": negative_pairs,
        "negative_triple_orbits_under_C5_x_S3": negative_triples,
        "negative_singleton_count": sum(
            row["orbit_size"] for row in negative_singletons
        ),
        "negative_pair_count": sum(row["orbit_size"] for row in negative_pairs),
        "negative_triple_count": sum(row["orbit_size"] for row in negative_triples),
        "tested_orbit_representatives": candidate_records,
    }
    assert result["mesh_determinant"] == 4
    assert result["negative_singleton_count"] == 5
    assert result["negative_pair_count"] == 65
    assert result["negative_triple_count"] == 170
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
