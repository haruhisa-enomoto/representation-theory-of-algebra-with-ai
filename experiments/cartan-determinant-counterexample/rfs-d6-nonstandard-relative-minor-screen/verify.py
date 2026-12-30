#!/usr/bin/env python3
"""Exact relative-minor screen for the nonstandard RFS algebra (D6,1/3,1)."""

from __future__ import annotations

import json
from argparse import ArgumentParser
from itertools import combinations
from pathlib import Path

import qpa
from sympy import Matrix


RANK = 6
PERIOD = 3
FORK = (4, 5)
ORIENTED_EDGES = ((0, 1), (2, 1), (2, 3), (4, 3), (5, 3))


def build_host():
    """Build Asashiba's nonstandard type-(D6,1/3,1) algebra over GF(2)."""

    quiver = qpa.Quiver(
        ["v1", "v2"],
        [
            ("v2", "v1", "a1"),
            ("v1", "v2", "a2"),
            ("v1", "v1", "b"),
        ],
    )
    parent = qpa.PathAlgebra(qpa.Field.prime(2), quiver)
    a1 = parent.generator("a1")
    a2 = parent.generator("a2")
    b = parent.generator("b")
    relations = [
        a2 * a1 - b * b,
        a1 * a2 * a1,
        a2 * a1 * a2,
        a1 * a2 - a1 * b * a2,
    ]
    quotient = parent.quotient(relations)
    return quotient, qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def class_index(modules, candidate) -> int:
    for index, module in enumerate(modules):
        if (
            module.dimension_vector == candidate.dimension_vector
            and module.isomorphic_to(candidate)
        ):
            return index
    raise RuntimeError(f"module class not found: {candidate.dimension_vector}")


def mesh_index(i: int, p: int) -> int:
    return (p % PERIOD) * RANK + i


def mesh_matrix() -> Matrix:
    rows = [[0] * (RANK * PERIOD) for _ in range(RANK * PERIOD)]
    for p in range(PERIOD):
        for i in range(RANK):
            rows[mesh_index(i, p)][mesh_index(i, p)] += 1
            rows[mesh_index(i, p - 1)][mesh_index(i, p)] += 1
        for i, j in ORIENTED_EDGES:
            rows[mesh_index(i, p)][mesh_index(j, p)] -= 1
            rows[mesh_index(j, p)][mesh_index(i, p + 1)] -= 1
    return Matrix(rows)


def complementary_minor(matrix: Matrix, selected: tuple[int, ...]) -> int:
    omitted = [i for i in range(matrix.rows) if i not in selected]
    return int(matrix.extract(omitted, omitted).det(method="domain-ge"))


def principal_minor(matrix: Matrix, omitted: tuple[int, ...]) -> int:
    return int(matrix.extract(omitted, omitted).det(method="domain-ge"))


def symmetry_orbit(selected: tuple[int, ...]) -> set[tuple[int, ...]]:
    result = set()
    for shift in range(PERIOD):
        for swap in (False, True):
            image = []
            for value in selected:
                p, i = divmod(value, RANK)
                if swap and i in FORK:
                    i = sum(FORK) - i
                image.append(mesh_index(i, p + shift))
            result.add(tuple(sorted(image)))
    return result


def negative_minor_orbits(matrix: Matrix, size: int) -> list[dict[str, object]]:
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
        determinant = values.pop()
        if determinant < 0:
            records.append(
                {
                    "representative": list(min(orbit)),
                    "orbit_size": len(orbit),
                    "determinant": determinant,
                }
            )
    return sorted(records, key=lambda row: tuple(row["representative"]))


def negative_principal_minor_orbits(
    matrix: Matrix, size: int
) -> list[dict[str, object]]:
    universe = set(combinations(range(matrix.rows), size))
    unseen = set(universe)
    records = []
    while unseen:
        representative = min(unseen)
        orbit = symmetry_orbit(representative)
        assert orbit <= universe
        values = {principal_minor(matrix, subset) for subset in orbit}
        assert len(values) == 1
        unseen.difference_update(orbit)
        determinant = values.pop()
        if determinant < 0:
            records.append(
                {
                    "representative": list(min(orbit)),
                    "orbit_size": len(orbit),
                    "determinant": determinant,
                }
            )
    return sorted(records, key=lambda row: tuple(row["representative"]))


def hom_matrix(modules) -> list[list[int]]:
    return [
        [len(source.hom_basis_to(target) or []) for target in modules]
        for source in modules
    ]


def multiplicity_vector(modules, module) -> list[int]:
    counts = [0] * len(modules)
    if module.is_zero:
        return counts
    parts = [module] if module.is_indecomposable else module.decompose()
    for part in parts:
        counts[class_index(modules, part)] += 1
    return counts


def support_edges(matrix: Matrix) -> list[list[int]]:
    return [
        [int(source), int(target)]
        for target in range(matrix.cols)
        for source in range(matrix.rows)
        if matrix[source, target] > 0
    ]


def omitted_transition_factorization(
    modules,
    projective_indices: list[int],
    stable_indices: list[int],
    mesh_to_stable: dict[int, int],
    all_hom: Matrix,
    all_hom_inverse: Matrix,
    omitted_mesh: tuple[int, ...],
) -> dict[str, object]:
    omitted_stable_catalog = [mesh_to_stable[i] for i in omitted_mesh]
    omitted_indices = [stable_indices[i] for i in omitted_stable_catalog]
    selected_indices = [i for i in range(len(modules)) if i not in omitted_indices]
    assert set(projective_indices) <= set(selected_indices)
    base = [modules[i] for i in selected_indices]
    mesh_minor = all_hom_inverse.extract(omitted_indices, omitted_indices)

    transition_columns = []
    defect_columns = []
    for target_index in omitted_indices:
        target = modules[target_index]
        approximation = qpa.MatrixModule.right_approximation_by_add_list(base, target)
        assert approximation.is_surjective
        kernel_vector = Matrix(multiplicity_vector(modules, approximation.kernel()))
        source_vector = Matrix(multiplicity_vector(modules, approximation.source))
        relation = kernel_vector - source_vector
        relation[target_index] += 1
        transition_columns.append(
            Matrix([kernel_vector[index] for index in omitted_indices])
        )
        defect_columns.append(all_hom * relation)

    transition = Matrix.hstack(*transition_columns)
    defect_full = Matrix.hstack(*defect_columns)
    defect = defect_full.extract(omitted_indices, range(len(omitted_indices)))
    identity = Matrix.eye(len(omitted_indices))
    assert defect_full.extract(
        selected_indices, range(len(omitted_indices))
    ).is_zero_matrix
    assert identity + transition == mesh_minor * defect

    power = Matrix.eye(transition.rows)
    nilpotence_index = None
    for exponent in range(1, transition.rows + 1):
        power *= transition
        if power.is_zero_matrix:
            nilpotence_index = exponent
            break

    return {
        "omitted_mesh_indices": list(omitted_mesh),
        "omitted_stable_catalog_indices": omitted_stable_catalog,
        "omitted_dimension_vectors": [
            list(modules[index].dimension_vector) for index in omitted_indices
        ],
        "mesh_minor_determinant": int(mesh_minor.det(method="domain-ge")),
        "relative_transition_matrix": [
            [int(value) for value in transition.row(i)] for i in range(transition.rows)
        ],
        "relative_transition_support_edges": support_edges(transition),
        "relative_transition_nilpotence_index": nilpotence_index,
        "determinant_I_plus_transition": int(
            (identity + transition).det(method="domain-ge")
        ),
        "quotient_hom_matrix": [
            [int(value) for value in defect.row(i)] for i in range(defect.rows)
        ],
        "quotient_hom_determinant": int(defect.det(method="domain-ge")),
        "factorization": "I + F = M[J,J] D",
    }


def recurrence_certificate(
    base, simple: int, expected: tuple[int, int]
) -> dict[str, object]:
    _, later = expected
    resolution = qpa.MatrixModule.projective_resolution_of_simple_module_over_endo(
        base, simple, max(4, later + 3)
    )
    syzygies = resolution.syzygies
    earlier, later = expected
    assert len(syzygies) > later
    assert syzygies[earlier].is_direct_summand_of(syzygies[later])
    return {
        "simple": simple,
        "recurrence": f"K{earlier} is a direct summand of K{later}",
        "kernel_dimension_vectors": [
            list(module.dimension_vector) for module in syzygies
        ],
    }


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    quotient, algebra = build_host()
    host_dimension = int(quotient.dimension())
    host_cartan = algebra.cartan_matrix()
    projectives = list(quotient.indecomposable_projectives())
    catalog = algebra.all_indec_modules_of_length_at_most(7)
    stable = [module for module in catalog if not module.is_projective]
    projective_indices = [class_index(catalog, module) for module in projectives]
    stable_indices = [
        index for index, module in enumerate(catalog) if not module.is_projective
    ]

    assert host_dimension == 10
    assert host_cartan == [[4, 2], [2, 2]]
    assert len(projectives) == 2
    assert all(module.is_injective for module in projectives)
    assert len(catalog) == 20
    assert len(stable) == 18

    mesh_to_stable = {
        0: 6,
        1: 2,
        2: 5,
        3: 11,
        4: 4,
        5: 14,
        6: 8,
        7: 12,
        8: 7,
        9: 15,
        10: 3,
        11: 13,
        12: 1,
        13: 9,
        14: 17,
        15: 16,
        16: 10,
        17: 0,
    }
    assert sorted(mesh_to_stable.values()) == list(range(18))

    outgoing: list[list[int]] = []
    tau_map: list[int] = []
    for module in stable:
        outgoing.append(
            sorted(
                class_index(stable, morphism.range)
                for morphism in module.irreducible_morphisms_starting_in()
                if not morphism.range.is_projective
            )
        )
        sequence = module.almost_split_sequence()
        assert sequence is not None
        tau_map.append(class_index(stable, sequence[0].source))

    expected_outgoing = {value: [] for value in range(RANK * PERIOD)}
    for p in range(PERIOD):
        for i, j in ORIENTED_EDGES:
            expected_outgoing[mesh_index(i, p)].append(mesh_index(j, p))
            expected_outgoing[mesh_index(j, p)].append(mesh_index(i, p + 1))
    for value, stable_index in mesh_to_stable.items():
        p, i = divmod(value, RANK)
        assert tau_map[stable_index] == mesh_to_stable[mesh_index(i, p - 1)]
        assert outgoing[stable_index] == sorted(
            mesh_to_stable[target] for target in expected_outgoing[value]
        )

    mesh = mesh_matrix()
    negative_pairs = negative_minor_orbits(mesh, 2)
    negative_triples = negative_minor_orbits(mesh, 3)
    negative_omitted_sixes = negative_principal_minor_orbits(mesh, 6)
    assert negative_pairs == [
        {"representative": [0, 4], "orbit_size": 6, "determinant": -1},
        {"representative": [0, 7], "orbit_size": 3, "determinant": -4},
        {"representative": [1, 3], "orbit_size": 3, "determinant": -4},
        {"representative": [1, 14], "orbit_size": 3, "determinant": -4},
        {"representative": [3, 9], "orbit_size": 3, "determinant": -4},
        {"representative": [3, 16], "orbit_size": 6, "determinant": -2},
    ]
    assert negative_triples == [
        {"representative": [0, 2, 4], "orbit_size": 6, "determinant": -1},
        {"representative": [0, 2, 7], "orbit_size": 3, "determinant": -4},
        {"representative": [0, 4, 5], "orbit_size": 3, "determinant": -1},
        {"representative": [0, 4, 7], "orbit_size": 6, "determinant": -2},
        {"representative": [0, 4, 9], "orbit_size": 6, "determinant": -1},
        {"representative": [0, 7, 9], "orbit_size": 3, "determinant": -4},
        {"representative": [1, 3, 16], "orbit_size": 6, "determinant": -2},
        {"representative": [1, 14, 16], "orbit_size": 6, "determinant": -2},
        {"representative": [2, 3, 16], "orbit_size": 6, "determinant": -1},
        {"representative": [2, 4, 9], "orbit_size": 6, "determinant": -1},
        {"representative": [2, 10, 15], "orbit_size": 6, "determinant": -1},
        {"representative": [3, 16, 17], "orbit_size": 3, "determinant": -3},
    ]
    assert negative_omitted_sixes == [
        {
            "representative": [0, 1, 2, 7, 12, 14],
            "orbit_size": 3,
            "determinant": -1,
        },
        {
            "representative": [1, 2, 3, 7, 9, 14],
            "orbit_size": 3,
            "determinant": -1,
        },
        {
            "representative": [2, 3, 4, 5, 9, 15],
            "orbit_size": 3,
            "determinant": -1,
        },
        {
            "representative": [2, 3, 4, 9, 14, 16],
            "orbit_size": 6,
            "determinant": -1,
        },
        {
            "representative": [3, 4, 5, 9, 16, 17],
            "orbit_size": 3,
            "determinant": -1,
        },
    ]

    candidate_data = [
        ((0, 4), -1, 1, (0, 3)),
        ((0, 7), -4, 1, (0, 1)),
        ((1, 3), -4, 1, (0, 1)),
        ((1, 14), -4, 1, (0, 1)),
        ((3, 9), -4, 1, (0, 4)),
        ((3, 16), -2, 1, (0, 2)),
        ((0, 2, 4), -1, 1, (0, 1)),
        ((0, 2, 7), -4, 1, (0, 1)),
        ((0, 4, 5), -1, 4, (0, 1)),
        ((0, 4, 7), -2, 1, (0, 1)),
        ((0, 4, 9), -1, 1, (0, 1)),
        ((0, 7, 9), -4, 1, (0, 1)),
        ((1, 3, 16), -2, 3, (0, 1)),
        ((1, 14, 16), -2, 1, (0, 1)),
        ((2, 3, 16), -1, 3, (0, 1)),
        ((2, 4, 9), -1, 1, (0, 4)),
        ((2, 10, 15), -1, 1, (0, 2)),
        ((3, 16, 17), -3, 1, (0, 2)),
    ]
    candidates = []
    for mesh_indices, expected_determinant, simple, recurrence in candidate_data:
        selected_stable_indices = tuple(mesh_to_stable[index] for index in mesh_indices)
        selected = [stable[index] for index in selected_stable_indices]
        base = [*projectives, *selected]
        matrix = hom_matrix(base)
        determinant = int(Matrix(matrix).det(method="domain-ge"))
        assert determinant == expected_determinant
        candidates.append(
            {
                "mesh_indices": list(mesh_indices),
                "stable_catalog_indices": list(selected_stable_indices),
                "selected_dimension_vectors": [
                    list(module.dimension_vector) for module in selected
                ],
                "endomorphism_cartan_matrix": matrix,
                "determinant": determinant,
                "infinite_relative_resolution_certificate": recurrence_certificate(
                    base, simple, recurrence
                ),
            }
        )

    all_hom = Matrix(hom_matrix(catalog))
    assert int(all_hom.det(method="domain-ge")) == 1
    all_hom_inverse = all_hom.inv()
    negative_omitted_six_factorizations = [
        omitted_transition_factorization(
            catalog,
            projective_indices,
            stable_indices,
            mesh_to_stable,
            all_hom,
            all_hom_inverse,
            tuple(row["representative"]),
        )
        for row in negative_omitted_sixes
    ]
    assert all(
        row["mesh_minor_determinant"] == -1
        and row["quotient_hom_determinant"] == 1
        and row["determinant_I_plus_transition"] == -1
        and row["relative_transition_nilpotence_index"] is None
        for row in negative_omitted_six_factorizations
    )

    result = {
        "schema": "nonstandard-rfs-d6-relative-minor-screen-v2",
        "qpa_port_commit": qpa.PORT_GIT_COMMIT,
        "field": "GF(2)",
        "module_side": "right modules",
        "presentation": "Asashiba nonstandard RFS type (D6,1/3,1)",
        "stable_ar_quiver": "Z D6 / <tau^3>",
        "algebra_dimension": host_dimension,
        "algebra_cartan_matrix": host_cartan,
        "projective_injectives": len(projectives),
        "indecomposable_modules": len(catalog),
        "stable_indecomposable_modules": len(stable),
        "mesh_determinant": int(mesh.det(method="domain-ge")),
        "negative_pair_orbits_under_C3_x_C2": negative_pairs,
        "negative_triple_orbits_under_C3_x_C2": negative_triples,
        "negative_omitted_six_orbits_under_C3_x_C2": negative_omitted_sixes,
        "negative_pair_count": sum(row["orbit_size"] for row in negative_pairs),
        "negative_triple_count": sum(row["orbit_size"] for row in negative_triples),
        "negative_omitted_six_count": sum(
            row["orbit_size"] for row in negative_omitted_sixes
        ),
        "tested_orbit_representatives": candidates,
        "negative_omitted_six_factorizations": (negative_omitted_six_factorizations),
    }
    assert result["mesh_determinant"] == 4
    assert result["negative_pair_count"] == 24
    assert result["negative_triple_count"] == 60
    assert result["negative_omitted_six_count"] == 18
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
