#!/usr/bin/env python3
"""Exact negative-pair screen for nonstandard RFS type (D9,1/3,1)."""

from __future__ import annotations

import json
import math
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from pathlib import Path

import qpa
from sympy import Matrix


RANK = 9
PERIOD = 5
FORK = (7, 8)
ENDOMORPHISM_RELATION_BOUND = 32
GORENSTEIN_SYZYGY_BOUND = 12
ORIENTED_EDGES = (
    (0, 1),
    (2, 1),
    (2, 3),
    (4, 3),
    (4, 5),
    (6, 5),
    (7, 6),
    (8, 6),
)


def build_host():
    """Build Asashiba's nonstandard type-(D9,1/3,1) algebra over GF(2)."""

    quiver = qpa.Quiver(
        ["v0", "v1", "v2"],
        [
            ("v1", "v0", "a1"),
            ("v2", "v1", "a2"),
            ("v0", "v2", "a3"),
            ("v0", "v0", "b"),
        ],
    )
    parent = qpa.PathAlgebra(qpa.Field.prime(2), quiver)
    a1 = parent.generator("a1")
    a2 = parent.generator("a2")
    a3 = parent.generator("a3")
    b = parent.generator("b")
    relations = [
        a3 * a2 * a1 - b * b,
        a1 * a3 * a2 * a1,
        a2 * a1 * a3 * a2,
        a3 * a2 * a1 * a3,
        a1 * a3 - a1 * b * a3,
    ]
    quotient = parent.quotient(relations)
    return quotient, qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def class_index(modules, candidate) -> int | None:
    for number, module in enumerate(modules):
        if (
            module.dimension_vector == candidate.dimension_vector
            and module.isomorphic_to(candidate)
        ):
            return number
    return None


def stable_catalog(quotient):
    """Traverse the connected stable AR component from the simple modules."""

    modules = [
        module for module in quotient.simple_modules() if not module.is_projective
    ]
    cursor = 0
    while cursor < len(modules):
        for morphism in modules[cursor].irreducible_morphisms_starting_in():
            target = morphism.range
            if target.is_projective:
                continue
            if class_index(modules, target) is None:
                modules.append(target)
        cursor += 1
    assert len(modules) == RANK * PERIOD
    return modules


def mesh_index(i: int, p: int) -> int:
    return (p % PERIOD) * RANK + i


def mesh_ar_data():
    outgoing = [set() for _ in range(RANK * PERIOD)]
    tau = [0] * (RANK * PERIOD)
    for p in range(PERIOD):
        for i in range(RANK):
            tau[mesh_index(i, p)] = mesh_index(i, p - 1)
        for i, j in ORIENTED_EDGES:
            outgoing[mesh_index(i, p)].add(mesh_index(j, p))
            outgoing[mesh_index(j, p)].add(mesh_index(i, p + 1))
    return outgoing, tau


def module_ar_data(modules):
    outgoing = []
    tau = []
    for module in modules:
        targets = {
            class_index(modules, morphism.range)
            for morphism in module.irreducible_morphisms_starting_in()
            if not morphism.range.is_projective
        }
        assert None not in targets
        outgoing.append(targets)
        sequence = module.almost_split_sequence()
        assert sequence is not None
        translated = class_index(modules, sequence[0].source)
        assert translated is not None
        tau.append(translated)
    return outgoing, tau


def find_mesh_to_module(actual_outgoing, actual_tau):
    """Find a translation-quiver isomorphism by tau-orbit backtracking."""

    expected_outgoing, expected_tau = mesh_ar_data()
    size = RANK * PERIOD

    def compatible(mapping) -> bool:
        for expected, actual in mapping.items():
            if len(expected_outgoing[expected]) != len(actual_outgoing[actual]):
                return False
            for other_expected, other_actual in mapping.items():
                if (other_expected in expected_outgoing[expected]) != (
                    other_actual in actual_outgoing[actual]
                ):
                    return False
        return True

    def add_tau_orbit(mapping, reverse, expected, actual):
        new_mapping = dict(mapping)
        new_reverse = dict(reverse)
        for _ in range(PERIOD):
            if (
                expected in new_mapping
                and new_mapping[expected] != actual
                or actual in new_reverse
                and new_reverse[actual] != expected
            ):
                return None
            new_mapping[expected] = actual
            new_reverse[actual] = expected
            expected = expected_tau[expected]
            actual = actual_tau[actual]
        if not compatible(new_mapping):
            return None
        return new_mapping, new_reverse

    def search(mapping, reverse):
        if len(mapping) == size:
            return mapping
        expected = next(value for value in range(size) if value not in mapping)
        expected_degree = len(expected_outgoing[expected])
        for actual in range(size):
            if actual in reverse or len(actual_outgoing[actual]) != expected_degree:
                continue
            extended = add_tau_orbit(mapping, reverse, expected, actual)
            if extended is None:
                continue
            result = search(*extended)
            if result is not None:
                return result
        return None

    result = search({}, {})
    assert result is not None
    assert len(set(result.values())) == size
    return result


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


def negative_pair_orbits(negative_pairs) -> list[dict[str, object]]:
    unseen = set(negative_pairs)
    records = []
    while unseen:
        representative = min(unseen)
        orbit = symmetry_orbit(representative)
        assert orbit <= set(negative_pairs)
        unseen.difference_update(orbit)
        records.append(
            {"representative": list(representative), "orbit_size": len(orbit)}
        )
    return records


def hom_matrix(modules) -> Matrix:
    return Matrix(
        [
            [len(source.hom_basis_to(target) or []) for target in modules]
            for source in modules
        ]
    )


def integer_matrix_rows(matrix: Matrix) -> list[list[int]]:
    return [
        [int(value) for value in matrix.row(row)]
        for row in range(matrix.rows)
    ]


def determinant_bareiss(matrix: list[list[int]]) -> int:
    """Exact small integer determinant for the connected-subset screen."""

    size = len(matrix)
    if size == 0:
        return 1
    work = [row[:] for row in matrix]
    sign = 1
    previous = 1
    for pivot_index in range(size - 1):
        pivot_row = next(
            (row for row in range(pivot_index, size) if work[row][pivot_index]),
            None,
        )
        if pivot_row is None:
            return 0
        if pivot_row != pivot_index:
            work[pivot_index], work[pivot_row] = (
                work[pivot_row],
                work[pivot_index],
            )
            sign = -sign
        pivot = work[pivot_index][pivot_index]
        for row in range(pivot_index + 1, size):
            for column in range(pivot_index + 1, size):
                numerator = (
                    work[row][column] * pivot
                    - work[row][pivot_index] * work[pivot_index][column]
                )
                assert numerator % previous == 0
                work[row][column] = numerator // previous
        previous = pivot
    return sign * work[-1][-1]


def connected_principal_minor_screen(mesh: Matrix):
    """Find the first negative connected principal blocks.

    A minimal negative principal block is connected in the undirected support,
    since determinants multiply over disconnected blocks.
    """

    rows = [[int(value) for value in mesh.row(i)] for i in range(mesh.rows)]
    adjacency = [set() for _ in range(mesh.rows)]
    for source in range(mesh.rows):
        for target in range(mesh.rows):
            if source != target and (rows[source][target] or rows[target][source]):
                adjacency[source].add(target)
    connected = {frozenset([vertex]) for vertex in range(mesh.rows)}
    distributions = []
    negative = []
    for size in range(1, 9):
        distribution = Counter()
        for subset in connected:
            indices = tuple(sorted(subset))
            determinant = determinant_bareiss(
                [[rows[i][j] for j in indices] for i in indices]
            )
            distribution[determinant] += 1
            if determinant == -1:
                negative.append(indices)
        distributions.append(
            {
                "size": size,
                "connected_subsets": len(connected),
                "determinant_distribution": sorted(distribution.items()),
            }
        )
        if negative:
            break
        larger = set()
        for subset in connected:
            boundary = set().union(*(adjacency[vertex] for vertex in subset))
            for vertex in boundary - subset:
                larger.add(subset | {vertex})
        connected = larger
    return distributions, sorted(negative)


def scalar_to_gf2(value) -> int:
    assert value.representative is not None
    return value.representative % 2


def gf2_rank(vectors: list[list[int]], width: int) -> int:
    pivots: dict[int, int] = {}
    for vector in vectors:
        bits = sum((value & 1) << index for index, value in enumerate(vector))
        while bits:
            pivot = bits.bit_length() - 1
            if pivot in pivots:
                bits ^= pivots[pivot]
            else:
                pivots[pivot] = bits
                break
    assert len(pivots) <= width
    return len(pivots)


def quotient_hom_dimension(source, target, selected) -> int:
    """Dimension modulo maps factoring through projectives or `selected`."""

    hom = source.hom_basis_with_coefficients_to(target)
    if hom is None:
        return 0
    vectors = []
    for morphism in source.hom_factoring_through_projectives_to(target):
        coordinates = hom.coefficients(morphism)
        assert coordinates is not None
        vectors.append([scalar_to_gf2(value) for value in coordinates])
    for middle in selected:
        left = source.hom_basis_to(middle) or []
        if not left:
            continue
        right = middle.hom_basis_to(target) or []
        for first in left:
            for second in right:
                coordinates = hom.coefficients(first.compose(second))
                assert coordinates is not None
                vectors.append([scalar_to_gf2(value) for value in coordinates])
    return hom.dimension - gf2_rank(vectors, hom.dimension)


def quotient_hom_matrix(stable, mesh_to_module, omitted_mesh) -> Matrix:
    omitted_actual = [mesh_to_module[index] for index in omitted_mesh]
    selected = [
        module for index, module in enumerate(stable) if index not in omitted_actual
    ]
    omitted = [stable[index] for index in omitted_actual]
    return Matrix(
        [
            [
                quotient_hom_dimension(source, target, selected)
                for target in omitted
            ]
            for source in omitted
        ]
    )


def permutation_order(permutation: list[int]) -> int:
    unseen = set(range(len(permutation)))
    result = 1
    while unseen:
        start = next(iter(unseen))
        value = start
        length = 0
        while value in unseen:
            unseen.remove(value)
            value = permutation[value]
            length += 1
        assert value == start
        result = math.lcm(result, length)
    return result


def permutation_orbits(permutation: list[int]) -> list[tuple[int, ...]]:
    unseen = set(range(len(permutation)))
    result = []
    while unseen:
        start = min(unseen)
        orbit = []
        value = start
        while value in unseen:
            orbit.append(value)
            unseen.remove(value)
            value = permutation[value]
        assert value == start
        result.append(tuple(orbit))
    return result


def independent_masks(conflicts: list[int]) -> list[int]:
    result = []

    def visit(available: int, chosen: int) -> None:
        if not available:
            result.append(chosen)
            return
        vertex_bit = available & -available
        vertex = vertex_bit.bit_length() - 1
        visit(available ^ vertex_bit, chosen)
        visit(
            available & ~vertex_bit & ~conflicts[vertex],
            chosen | vertex_bit,
        )

    visit((1 << len(conflicts)) - 1, 0)
    return result


def precluster_screen(projectives, stable, tau, mesh_to_module):
    """Classify all nontrivial n-precluster boundaries for n at least two."""

    omega = []
    for module in stable:
        target = class_index(stable, module.first_syzygy())
        assert target is not None
        omega.append(target)
    omega_order = permutation_order(omega)
    assert omega_order == 10

    stable_hom = [
        [quotient_hom_dimension(source, target, []) for target in stable]
        for source in stable
    ]
    omega_powers = [list(range(len(stable)))]
    for _ in range(omega_order):
        omega_powers.append([omega[value] for value in omega_powers[-1]])

    all_modules = [*projectives, *stable]
    all_hom = hom_matrix(all_modules)
    module_to_mesh = {actual: mesh for mesh, actual in mesh_to_module.items()}
    records = []
    for n in range(2, omega_order + 1):
        tau_n = [tau[omega_powers[n - 1][value]] for value in range(len(stable))]
        raw_orbits = permutation_orbits(tau_n)

        def ext_conflict(first, second) -> bool:
            for degree in range(1, n):
                power = omega_powers[degree]
                if any(
                    stable_hom[power[source]][target]
                    for source in first
                    for target in second
                ):
                    return True
            return False

        valid = [orbit for orbit in raw_orbits if not ext_conflict(orbit, orbit)]
        conflicts = [0] * len(valid)
        for left in range(len(valid)):
            for right in range(left + 1, len(valid)):
                if ext_conflict(valid[left], valid[right]) or ext_conflict(
                    valid[right], valid[left]
                ):
                    conflicts[left] |= 1 << right
                    conflicts[right] |= 1 << left
        masks = independent_masks(conflicts)
        candidates = []
        for mask in masks:
            if not mask:
                continue
            selected = tuple(
                sorted(
                    value
                    for orbit_index, orbit in enumerate(valid)
                    if mask & (1 << orbit_index)
                    for value in orbit
                )
            )
            z_stable = tuple(
                value
                for value in range(len(stable))
                if not ext_conflict(selected, (value,))
                and not ext_conflict((value,), selected)
            )
            selected_all = tuple(range(len(projectives))) + tuple(
                len(projectives) + value for value in selected
            )
            z_all = tuple(range(len(projectives))) + tuple(
                len(projectives) + value for value in z_stable
            )
            candidates.append(
                {
                    "selected_stable_catalog_indices": list(selected),
                    "selected_mesh_indices": [
                        module_to_mesh[value] for value in selected
                    ],
                    "selected_dimension_vectors": [
                        list(stable[value].dimension_vector) for value in selected
                    ],
                    "minimal_auslander_gorenstein_cartan_determinant": int(
                        all_hom.extract(selected_all, selected_all).det(
                            method="domain-ge"
                        )
                    ),
                    "z_category_stable_catalog_indices": list(z_stable),
                    "z_category_indecomposables_including_projectives": len(z_all),
                    "cm_auslander_cartan_determinant": int(
                        all_hom.extract(z_all, z_all).det(method="domain-ge")
                    ),
                }
            )
        records.append(
            {
                "n": n,
                "tau_n_orbit_count": len(raw_orbits),
                "internally_rigid_orbit_count": len(valid),
                "precluster_subset_count_including_empty": len(masks),
                "nontrivial_candidates": candidates,
            }
        )

    assert [
        (
            row["n"],
            row["tau_n_orbit_count"],
            row["internally_rigid_orbit_count"],
            row["precluster_subset_count_including_empty"],
        )
        for row in records
    ] == [
        (2, 8, 0, 1),
        (3, 9, 0, 1),
        (4, 40, 5, 6),
        (5, 9, 0, 1),
        (6, 8, 0, 1),
        (7, 9, 0, 1),
        (8, 8, 0, 1),
        (9, 45, 0, 1),
        (10, 8, 0, 1),
    ]
    nontrivial = [
        candidate
        for row in records
        for candidate in row["nontrivial_candidates"]
    ]
    assert sorted(row["selected_mesh_indices"] for row in nontrivial) == [
        [0],
        [9],
        [18],
        [27],
        [36],
    ]
    assert all(
        row["minimal_auslander_gorenstein_cartan_determinant"] == 0
        and row["z_category_indecomposables_including_projectives"] == 12
        and row["cm_auslander_cartan_determinant"] == 1
        for row in nontrivial
    )
    return {
        "stable_syzygy_order": omega_order,
        "n_at_least_two_classification": records,
        "nontrivial_candidate_count": len(nontrivial),
        "exhaustion_reason_above_syzygy_order": (
            "for n>=11, Ext^10(X,X) contains the identity because Omega^10 X=X"
        ),
    }


def recurrence(syzygies) -> tuple[int, int] | None:
    for later in range(1, len(syzygies)):
        if syzygies[later].is_zero:
            continue
        for earlier in range(later):
            if syzygies[earlier].is_zero:
                continue
            if syzygies[earlier].is_direct_summand_of(syzygies[later]):
                return earlier, later
    return None


def injective_recurrence(algebra) -> dict[str, object] | None:
    """Find a nonzero injective syzygy recurring as a direct summand."""

    for injective_index, injective in enumerate(
        algebra.indecomposable_injectives()
    ):
        syzygies = [injective]
        for degree in range(1, GORENSTEIN_SYZYGY_BOUND + 1):
            syzygies.append(syzygies[-1].first_syzygy())
            current = syzygies[-1]
            if current.is_zero:
                break
            for earlier in range(degree):
                previous = syzygies[earlier]
                if previous.is_zero:
                    continue
                if previous.is_direct_summand_of(current):
                    return {
                        "injective_index_zero_based": injective_index,
                        "injective_dimension_vector": list(
                            injective.dimension_vector
                        ),
                        "earlier_syzygy_degree": earlier,
                        "later_syzygy_degree": degree,
                        "earlier_syzygy_dimension_vector": list(
                            previous.dimension_vector
                        ),
                        "later_syzygy_dimension_vector": list(
                            current.dimension_vector
                        ),
                    }
    return None


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    quotient, algebra = build_host()
    projectives = list(quotient.indecomposable_projectives())
    assert int(quotient.dimension()) == 18
    assert algebra.cartan_matrix() == [[4, 2, 2], [2, 2, 1], [2, 1, 2]]
    assert all(module.is_injective for module in projectives)

    stable = stable_catalog(quotient)
    actual_outgoing, actual_tau = module_ar_data(stable)
    mesh_to_module = find_mesh_to_module(actual_outgoing, actual_tau)

    mesh = mesh_matrix()
    mesh_determinant = int(mesh.det(method="domain-ge"))
    assert mesh_determinant == 4
    inverse = mesh.inv()

    singleton_distribution = Counter()
    for selected in combinations(range(mesh.rows), 1):
        value = int(
            mesh_determinant
            * inverse.extract(selected, selected).det(method="domain-ge")
        )
        singleton_distribution[value] += 1
    assert sorted(singleton_distribution.items()) == [
        (-4, 10),
        (0, 15),
        (1, 10),
        (4, 10),
    ]

    pair_distribution = Counter()
    negative_pairs = []
    for pair in combinations(range(mesh.rows), 2):
        value = int(
            mesh_determinant
            * inverse.extract(pair, pair).det(method="domain-ge")
        )
        pair_distribution[value] += 1
        if value == -1:
            negative_pairs.append(pair)
    assert sorted(pair_distribution.items()) == [
        (-24, 5),
        (-16, 15),
        (-12, 5),
        (-9, 10),
        (-8, 80),
        (-5, 10),
        (-4, 205),
        (-3, 40),
        (-2, 20),
        (-1, 80),
        (0, 380),
        (1, 80),
        (4, 50),
        (8, 10),
    ]
    orbits = negative_pair_orbits(negative_pairs)
    assert orbits == [
        {"representative": [0, 7], "orbit_size": 10},
        {"representative": [0, 16], "orbit_size": 10},
        {"representative": [0, 34], "orbit_size": 10},
        {"representative": [1, 7], "orbit_size": 10},
        {"representative": [1, 25], "orbit_size": 10},
        {"representative": [1, 34], "orbit_size": 10},
        {"representative": [1, 43], "orbit_size": 10},
        {"representative": [7, 25], "orbit_size": 10},
    ]

    certificates = []
    for pair_number, pair in enumerate(negative_pairs, start=1):
        selected_indices = [mesh_to_module[value] for value in pair]
        selected = [stable[value] for value in selected_indices]
        base = [*projectives, *selected]
        determinant = int(hom_matrix(base).det(method="domain-ge"))
        assert determinant == -1
        witness = None
        for simple in range(1, len(base) + 1):
            resolution = qpa.MatrixModule.projective_resolution_of_simple_module_over_endo(
                base, simple, 10
            )
            found = recurrence(resolution.syzygies)
            if found is not None:
                witness = (simple, *found)
                break
        assert witness is not None
        converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
            base, ENDOMORPHISM_RELATION_BOUND
        )
        assert converted.quotient_algebra is not None
        assert converted.relations_may_be_incomplete is False
        endomorphism = converted.quotient_algebra
        gorenstein_witness = injective_recurrence(endomorphism)
        assert gorenstein_witness is not None
        certificates.append(
            {
                "mesh_pair": list(pair),
                "stable_catalog_indices": selected_indices,
                "dimension_vectors": [
                    list(module.dimension_vector) for module in selected
                ],
                "endomorphism_cartan_determinant": determinant,
                "recurrent_simple_one_based": witness[0],
                "earlier_kernel": witness[1],
                "later_kernel": witness[2],
                "endomorphism_dimension": int(endomorphism.dimension()),
                "right_injective_recurrence": gorenstein_witness,
            }
        )
        print(f"certified pair {pair_number}/80", flush=True)
    assert max(row["later_kernel"] for row in certificates) <= 5

    precluster = precluster_screen(
        projectives, stable, actual_tau, mesh_to_module
    )
    print("certified complete precluster screen", flush=True)

    connected_distributions, negative_omitted = connected_principal_minor_screen(
        mesh
    )
    assert connected_distributions == [
        {"size": 1, "connected_subsets": 45, "determinant_distribution": [(1, 45)]},
        {"size": 2, "connected_subsets": 125, "determinant_distribution": [(1, 125)]},
        {"size": 3, "connected_subsets": 445, "determinant_distribution": [(1, 445)]},
        {"size": 4, "connected_subsets": 1725, "determinant_distribution": [(1, 1725)]},
        {
            "size": 5,
            "connected_subsets": 6964,
            "determinant_distribution": [(1, 6955), (2, 9)],
        },
        {
            "size": 6,
            "connected_subsets": 28215,
            "determinant_distribution": [(0, 120), (1, 28095)],
        },
        {
            "size": 7,
            "connected_subsets": 112590,
            "determinant_distribution": [(0, 760), (1, 111670), (2, 160)],
        },
        {
            "size": 8,
            "connected_subsets": 440380,
            "determinant_distribution": [
                (-1, 45),
                (0, 2970),
                (1, 435435),
                (2, 1930),
            ],
        },
    ]
    assert len(negative_omitted) == 45
    omitted_orbits = negative_pair_orbits(negative_omitted)
    assert omitted_orbits == [
        {"representative": [0, 1, 2, 10, 19, 28, 36, 38], "orbit_size": 5},
        {"representative": [1, 2, 3, 10, 12, 20, 29, 38], "orbit_size": 5},
        {"representative": [2, 3, 4, 12, 21, 30, 38, 40], "orbit_size": 5},
        {"representative": [3, 4, 5, 12, 14, 22, 31, 40], "orbit_size": 5},
        {"representative": [4, 5, 6, 14, 23, 32, 40, 42], "orbit_size": 5},
        {"representative": [5, 6, 14, 16, 24, 25, 33, 42], "orbit_size": 10},
        {"representative": [5, 6, 15, 16, 17, 24, 33, 42], "orbit_size": 5},
        {"representative": [6, 7, 8, 15, 24, 33, 43, 44], "orbit_size": 5},
    ]
    omitted_factorizations = []
    for orbit_number, orbit in enumerate(omitted_orbits, start=1):
        omitted = tuple(orbit["representative"])
        quotient_hom = quotient_hom_matrix(stable, mesh_to_module, omitted)
        mesh_block = mesh.extract(omitted, omitted)
        transition = mesh_block * quotient_hom - Matrix.eye(len(omitted))
        assert all(value >= 0 for value in transition)
        power = Matrix.eye(transition.rows)
        nilpotence_index = None
        for exponent in range(1, transition.rows + 1):
            power *= transition
            if power.is_zero_matrix:
                nilpotence_index = exponent
                break
        record = {
            **orbit,
            "mesh_principal_determinant": int(
                mesh_block.det(method="domain-ge")
            ),
            "quotient_hom_matrix": integer_matrix_rows(quotient_hom),
            "quotient_hom_determinant": int(
                quotient_hom.det(method="domain-ge")
            ),
            "relative_transition_matrix": integer_matrix_rows(transition),
            "determinant_I_plus_transition": int(
                (Matrix.eye(8) + transition).det(method="domain-ge")
            ),
            "transition_nilpotence_index": nilpotence_index,
        }
        assert (
            record["mesh_principal_determinant"] == -1
            and record["quotient_hom_determinant"] == 1
            and record["determinant_I_plus_transition"] == -1
            and record["transition_nilpotence_index"] is None
        )
        omitted_factorizations.append(record)
        print(f"certified omitted orbit {orbit_number}/8", flush=True)

    result = {
        "schema": "nonstandard-rfs-d9-negative-screen-v4",
        "qpa_port_commit": qpa.PORT_GIT_COMMIT,
        "field": "GF(2)",
        "module_side": "right modules",
        "presentation": "Asashiba nonstandard RFS type (D9,1/3,1)",
        "stable_ar_quiver": "Z D9 / <tau^5>",
        "algebra_dimension": int(quotient.dimension()),
        "algebra_cartan_matrix": algebra.cartan_matrix(),
        "algebra_cartan_determinant": int(
            Matrix(algebra.cartan_matrix()).det(method="domain-ge")
        ),
        "projective_injectives": len(projectives),
        "stable_indecomposable_modules": len(stable),
        "mesh_determinant": mesh_determinant,
        "selected_singleton_minor_distribution": sorted(
            singleton_distribution.items()
        ),
        "selected_pair_minor_distribution": sorted(pair_distribution.items()),
        "negative_unit_pair_orbits_under_C5_x_C2": orbits,
        "negative_unit_pair_count": len(negative_pairs),
        "negative_unit_pair_recurrence_certificates": certificates,
        "precluster_cm_auslander_screen": precluster,
        "connected_principal_minor_distributions": connected_distributions,
        "minimal_negative_omitted_size": 8,
        "minimal_negative_omitted_count": len(negative_omitted),
        "minimal_negative_omitted_orbits_under_C5_x_C2": omitted_orbits,
        "minimal_negative_omitted_factorizations": omitted_factorizations,
    }
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
