#!/usr/bin/env python3
"""Audit the two-boundary Schur window and its one-vertex pivot law.

For a unit-column projective endpoint ``omega`` and a unit-row injective
endpoint ``z``, write the remaining vertices as a selected set ``E`` and a
free set ``F``.  With ``G=K_FF^{-1}``, put

    u = -G K_Fz,                 v = -K_omega,F G,
    rho = -K_omega,z + K_omega,F G K_Fz.

The principal window on ``omega,F,z`` has inverse

    [1  v  rho]
    [0  G   u ] .
    [0  0   1 ]

Thus ``C1``, ``D1``, and ``rho>=0`` are exactly its nonnegative-Hom
conditions.  If ``x`` is removed from ``F``, its Schur pivot scalar is
``lambda`` and the two new wall entries are ``lambda*u_x`` and
``lambda*v_x``, while ``rho`` changes by ``lambda*u_x*v_x``.  In the
directed unitriangular controls every ``lambda`` is one.

The script verifies these identities on every residual state for the actual
hereditary inward A3, subspace D4, and equioriented A4 AR meshes.  It also
recomputes the exact two-boundary cross-identity and records which failure
states are genuine nonnegative Hom windows.  On the same-negative D4 states it
records the augmented factorization-bar term dimensions realizing the signed
boundary entries as Euler characteristics.  These are mechanism controls, not
an indecomposable-count census or an OP proof.
"""

from __future__ import annotations

from collections import Counter
from datetime import datetime
from fractions import Fraction
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
DATA = ROOT / "data/op-invariance/double_boundary_schur_pivot.json"
RESULTS = ROOT / "results/op-invariance/double_boundary_schur_pivot.md"
CONTROLS = (
    ("A3_fork", "hereditary inward A3"),
    ("D4_star", "hereditary subspace D4"),
    ("A4_line", "hereditary equioriented A4"),
)


def inverse(matrix: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(matrix)
    if not n:
        return []
    work = [
        list(row) + [Fraction(i == j) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for column in range(n):
        pivot = next(
            (row for row in range(column, n) if work[row][column]), None
        )
        assert pivot is not None, "singular principal mesh block"
        work[column], work[pivot] = work[pivot], work[column]
        value = work[column][column]
        work[column] = [entry / value for entry in work[column]]
        for row in range(n):
            if row == column or not work[row][column]:
                continue
            value = work[row][column]
            work[row] = [
                entry - value * pivot_entry
                for entry, pivot_entry in zip(work[row], work[column])
            ]
    return [row[n:] for row in work]


def block(
    matrix: list[list[Fraction]], rows: list[int], columns: list[int]
) -> list[list[Fraction]]:
    return [[matrix[row][column] for column in columns] for row in rows]


def multiply(
    left: list[list[Fraction]], right: list[list[Fraction]]
) -> list[list[Fraction]]:
    if not left:
        return []
    if not right:
        return [[] for _ in left]
    return [
        [sum(x * y for x, y in zip(row, column)) for column in zip(*right)]
        for row in left
    ]


def nonnegative(matrix: list[list[Fraction]]) -> bool:
    return all(entry >= 0 for row in matrix for entry in row)


def mesh_matrix(mesh: dict) -> list[list[Fraction]]:
    n = mesh["n"]
    matrix = [
        [Fraction(row == column) for column in range(n)] for row in range(n)
    ]
    for target in range(n):
        if mesh["proj"][str(target)]:
            for source in mesh["radp"][str(target)]:
                matrix[source][target] -= 1
        else:
            matrix[int(mesh["tau"][str(target)])][target] += 1
            for source in mesh["mid"][str(target)]:
                matrix[source][target] -= 1
    return matrix


def scalar_product(
    matrix: list[list[Fraction]],
    left: int,
    middle: list[int],
    green: list[list[Fraction]],
    right: int,
) -> Fraction:
    return sum(
        matrix[left][middle[i]]
        * green[i][j]
        * matrix[middle[j]][right]
        for i in range(len(middle))
        for j in range(len(middle))
    )


def boundary_data(
    matrix: list[list[Fraction]], omega: int, z: int, free: list[int]
) -> tuple[list[list[Fraction]], dict[int, Fraction], dict[int, Fraction], Fraction]:
    green = inverse(block(matrix, free, free))
    u = {
        free[i]: -sum(
            green[i][j] * matrix[free[j]][z] for j in range(len(free))
        )
        for i in range(len(free))
    }
    v = {
        free[j]: -sum(
            matrix[omega][free[i]] * green[i][j]
            for i in range(len(free))
        )
        for j in range(len(free))
    }
    rho = -matrix[omega][z] + scalar_product(
        matrix, omega, free, green, z
    )
    return green, u, v, rho


def bar_term_dimensions(
    hom: list[list[Fraction]],
    selected: list[int],
    source: int,
    target: int,
) -> list[Fraction]:
    """Dimensions of the augmented normalized factorization-bar terms.

    Degree zero is ``Hom(source,target)``.  Degree ``r+1`` consists of
    factorizations through ``r+1`` selected objects with radical morphisms
    between consecutive selected objects.  Directedness makes the radical
    matrix nilpotent, so ``len(selected)+1`` terms suffice.
    """

    if not selected:
        return [hom[source][target]]
    radical = [
        [hom[x][y] - Fraction(x == y) for y in selected]
        for x in selected
    ]
    vector = [hom[source][x] for x in selected]
    target_column = [hom[x][target] for x in selected]
    terms = [hom[source][target]]
    for _ in range(len(selected)):
        terms.append(sum(x * y for x, y in zip(vector, target_column)))
        vector = [
            sum(vector[i] * radical[i][j] for i in range(len(selected)))
            for j in range(len(selected))
        ]
    assert not any(vector)
    return terms


def euler(terms: list[Fraction]) -> Fraction:
    return sum((-1) ** degree * value for degree, value in enumerate(terms))


def package_predicates(
    matrix: list[list[Fraction]], selected: list[int], free: list[int]
) -> tuple[bool, bool, list[list[Fraction]]]:
    green = inverse(block(matrix, free, free))
    q_interface = [
        [
            -sum(
                matrix[e][free[i]] * green[i][j]
                for i in range(len(free))
            )
            for j in range(len(free))
        ]
        for e in selected
    ]
    s_interface = [
        [
            -sum(
                green[i][j] * matrix[free[j]][e]
                for j in range(len(free))
            )
            for e in selected
        ]
        for i in range(len(free))
    ]
    return (
        nonnegative(green) and nonnegative(q_interface),
        nonnegative(green) and nonnegative(s_interface),
        green,
    )


def dense(counter: Counter[int]) -> list[int]:
    maximum = max(counter, default=-1)
    return [counter[i] for i in range(maximum + 1)]


def one_support_edge_matching(
    lhs_states: list[frozenset[int]],
    shift_states: list[frozenset[int]],
    same_states: list[frozenset[int]],
) -> dict:
    """Match only literal same-state and one-added-selection incidences.

    The shifted RHS term is assigned its displayed one-unit grade shift, so
    its only literal support-pivot edge to a LHS state adds one selected
    vertex.  The same-grade RHS term can meet a LHS state only at identical
    support.  This is the smallest support-incidence model compatible with
    the cross-identity grading; failure of perfect matching forces longer
    characteristic transport.
    """

    right = [
        ("shift", index, state)
        for index, state in enumerate(shift_states)
    ] + [
        ("same", index, state)
        for index, state in enumerate(same_states)
    ]
    adjacency: list[list[int]] = []
    for lhs in lhs_states:
        neighbours = []
        for index, (kind, _, rhs) in enumerate(right):
            if kind == "shift":
                incident = len(lhs) == len(rhs) + 1 and rhs < lhs
            else:
                incident = lhs == rhs
            if incident:
                neighbours.append(index)
        adjacency.append(neighbours)

    matched_right: dict[int, int] = {}

    def augment(left: int, seen: set[int]) -> bool:
        for target in adjacency[left]:
            if target in seen:
                continue
            seen.add(target)
            if target not in matched_right or augment(
                matched_right[target], seen
            ):
                matched_right[target] = left
                return True
        return False

    matching_size = sum(
        augment(left, set()) for left in range(len(lhs_states))
    )
    right_degrees = [0] * len(right)
    for neighbours in adjacency:
        for target in neighbours:
            right_degrees[target] += 1
    left_degree_histogram = Counter(len(row) for row in adjacency)
    right_degree_histogram = Counter(right_degrees)
    isolated_left = [
        lhs_states[index]
        for index, neighbours in enumerate(adjacency)
        if not neighbours
    ]
    return {
        "model": (
            "lhs E -- rhs_same E, or lhs E -- rhs_shift (E-{x}); "
            "no longer characteristic or nonlocal state edge"
        ),
        "lhs_states": len(lhs_states),
        "rhs_shift_states": len(shift_states),
        "rhs_same_states": len(same_states),
        "rhs_total_states": len(right),
        "maximum_matching_size": matching_size,
        "unmatched_lhs": len(lhs_states) - matching_size,
        "unmatched_rhs": len(right) - matching_size,
        "isolated_lhs": sum(not row for row in adjacency),
        "isolated_rhs": sum(degree == 0 for degree in right_degrees),
        "left_degree_histogram": {
            str(degree): count
            for degree, count in sorted(left_degree_histogram.items())
        },
        "right_degree_histogram": {
            str(degree): count
            for degree, count in sorted(right_degree_histogram.items())
        },
        "perfect": (
            matching_size == len(lhs_states) == len(right)
        ),
        "minimal_isolated_lhs_witness": sorted(
            min(isolated_left, key=lambda state: (len(state), sorted(state)))
        ) if isolated_left else None,
    }


def a3_bicartesian_characteristic_matching(
    omega: int,
    z: int,
    lhs_states: list[frozenset[int]],
    shift_states: list[frozenset[int]],
    same_states: list[frozenset[int]],
) -> dict:
    """Complete the inward-A3 gate transport through its AR square.

    In the fixed labels, the hereditary bicartesian square is

        1=P_1 -> 0=P_0
          |          |
          v          v
        2=P_2 -> 4=I_1,

    with horizontal cokernel 3=I_0 and vertical cokernel 5=I_2.
    If z=I_i, the paired projective P_i replaces either object on the
    opposite arm.  Together with identity and shifted-pivot edges this is
    the smallest full-characteristic edge set suggested by the exact square.
    """

    exchange_data = {
        (1, 3): (0, {2, 5}),
        (1, 5): (2, {0, 3}),
    }
    paired_projective, exchange_sources = exchange_data[(omega, z)]
    right = [
        ("shift", state) for state in shift_states
    ] + [
        ("same", state) for state in same_states
    ]
    adjacency: list[list[tuple[int, str]]] = []
    for lhs in lhs_states:
        neighbours = []
        for index, (kind, rhs) in enumerate(right):
            edge_type = None
            if kind == "same" and lhs == rhs:
                edge_type = "identity"
            elif kind == "shift" and rhs < lhs and len(lhs - rhs) == 1:
                edge_type = "shifted_pivot"
            elif (
                kind == "same"
                and len(lhs - rhs) == 1
                and len(rhs - lhs) == 1
                and paired_projective in rhs - lhs
                and next(iter(lhs - rhs)) in exchange_sources
            ):
                edge_type = "bicartesian_exchange"
            if edge_type is not None:
                neighbours.append((index, edge_type))
        adjacency.append(neighbours)

    matched_right: dict[int, int] = {}
    matched_type: dict[int, str] = {}

    def augment(left: int, seen: set[int]) -> bool:
        for target, edge_type in adjacency[left]:
            if target in seen:
                continue
            seen.add(target)
            if target not in matched_right or augment(
                matched_right[target], seen
            ):
                matched_right[target] = left
                matched_type[target] = edge_type
                return True
        return False

    matching_size = sum(
        augment(left, set()) for left in range(len(lhs_states))
    )

    # Count perfect matchings exactly; the A3 characteristic decomposition is
    # forced once these three categorical edge types are admitted.
    memo: dict[tuple[int, int], int] = {}

    def count_matchings(left: int, used: int) -> int:
        key = (left, used)
        if key in memo:
            return memo[key]
        if left == len(lhs_states):
            return int(used == (1 << len(right)) - 1)
        total = 0
        for target, _ in adjacency[left]:
            if not (used >> target) & 1:
                total += count_matchings(left + 1, used | (1 << target))
        memo[key] = total
        return total

    perfect_matchings = count_matchings(0, 0)
    pairs = []
    for target, left in sorted(
        matched_right.items(),
        key=lambda item: (
            len(lhs_states[item[1]]), sorted(lhs_states[item[1]])
        ),
    ):
        kind, rhs = right[target]
        pairs.append(
            {
                "lhs": sorted(lhs_states[left]),
                "rhs_kind": kind,
                "rhs": sorted(rhs),
                "edge_type": matched_type[target],
                "symmetric_difference": sorted(lhs_states[left] ^ rhs),
            }
        )
    edge_types = Counter(pair["edge_type"] for pair in pairs)
    return {
        "ar_bicartesian_square": {
            "vertices": {"top_left": 1, "top_right": 0,
                         "bottom_left": 2, "bottom_right": 4},
            "horizontal_cokernel": 3,
            "vertical_cokernel": 5,
            "mesh_sequences": [
                [1, [0], 3],
                [1, [2], 5],
                [2, [4], 3],
                [0, [4], 5],
                [1, [0, 2], 4],
            ],
        },
        "endpoint_frame": [omega, z],
        "paired_projective": paired_projective,
        "exchange_sources": sorted(exchange_sources),
        "matching_size": matching_size,
        "states_per_side": len(lhs_states),
        "perfect": matching_size == len(lhs_states) == len(right),
        "number_of_perfect_matchings": perfect_matchings,
        "edge_type_counts": dict(edge_types),
        "pairs": pairs,
    }


def analyze_pair(
    tag: str,
    label: str,
    matrix: list[list[Fraction]],
    hom: list[list[Fraction]],
    omega: int,
    z: int,
) -> dict:
    n = len(matrix)
    remaining = [vertex for vertex in range(n) if vertex not in (omega, z)]
    lhs_profile: Counter[int] = Counter()
    rhs_shift_profile: Counter[int] = Counter()
    rhs_same_profile: Counter[int] = Counter()
    hom_window_eligible = Counter()
    pivot_strata = Counter()
    same_negative_states = []
    lhs_states: list[frozenset[int]] = []
    rhs_shift_states: list[frozenset[int]] = []
    rhs_same_states: list[frozenset[int]] = []
    pivot_checks = 0
    window_checks = 0

    for mask in range(1 << len(remaining)):
        selected = [
            remaining[i]
            for i in range(len(remaining))
            if mask >> i & 1
        ]
        free = [vertex for vertex in remaining if vertex not in selected]
        q_package, s_package, green = package_predicates(
            matrix, selected, free
        )
        _, u, v, rho = boundary_data(matrix, omega, z, free)

        c2_values = {
            e: -matrix[e][z]
            + scalar_product(matrix, e, free, green, z)
            for e in selected
        }
        d2_values = {
            e: -matrix[omega][e]
            + scalar_product(matrix, omega, free, green, e)
            for e in selected
        }
        c1 = all(value >= 0 for value in u.values())
        d1 = all(value >= 0 for value in v.values())
        c2 = all(value >= 0 for value in c2_values.values())
        d2 = all(value >= 0 for value in d2_values.values())
        window_hom = nonnegative(green) and c1 and d1 and rho >= 0

        # Check the displayed inverse of the omega--F--z window directly.
        window = [omega] + free + [z]
        actual_inverse = inverse(block(matrix, window, window))
        expected_inverse = []
        expected_inverse.append(
            [Fraction(1)] + [v[x] for x in free] + [rho]
        )
        for i, x in enumerate(free):
            expected_inverse.append(
                [Fraction(0)] + list(green[i]) + [u[x]]
            )
        expected_inverse.append(
            [Fraction(0)] + [Fraction(0)] * len(free) + [Fraction(1)]
        )
        assert actual_inverse == expected_inverse
        window_checks += 1

        # Check the one-vertex Schur diamond for every possible pivot x in F.
        for x in free:
            free0 = [vertex for vertex in free if vertex != x]
            green0 = inverse(block(matrix, free0, free0))
            pivot = matrix[x][x] - scalar_product(
                matrix, x, free0, green0, x
            )
            c2_x = -matrix[x][z] + scalar_product(
                matrix, x, free0, green0, z
            )
            d2_x = -matrix[omega][x] + scalar_product(
                matrix, omega, free0, green0, x
            )
            rho0 = -matrix[omega][z] + scalar_product(
                matrix, omega, free0, green0, z
            )
            assert pivot == 1
            assert c2_x == pivot * u[x]
            assert d2_x == pivot * v[x]
            assert rho == rho0 + pivot * u[x] * v[x]
            free0_positions = [free.index(vertex) for vertex in free0]
            x_position = free.index(x)
            p = [green[position][x_position] for position in free0_positions]
            q = [green[x_position][position] for position in free0_positions]
            for i, y in enumerate(free0):
                assert u[y] - pivot * p[i] * u[x] == boundary_data(
                    matrix, omega, z, free0
                )[1][y]
                assert v[y] - pivot * v[x] * q[i] == boundary_data(
                    matrix, omega, z, free0
                )[2][y]
                for j in range(len(free0)):
                    assert (
                        green[free0_positions[i]][free0_positions[j]]
                        - pivot * p[i] * q[j]
                        == green0[i][j]
                    )
            pivot_checks += 1

        lhs = q_package and d1 and not (c1 and rho >= 0 and c2)
        rhs_shift = s_package and not c1
        rhs_same = (
            s_package and d1 and d2 and not (c1 and rho >= 0)
        )
        grade = len(selected)
        if lhs:
            lhs_profile[grade] += 1
            lhs_states.append(frozenset(selected))
            hom_window_eligible["lhs"] += window_hom
        if rhs_shift:
            rhs_shift_profile[grade] += 1
            rhs_shift_states.append(frozenset(selected))
            hom_window_eligible["rhs_shift"] += window_hom
            negative = [x for x, value in u.items() if value < 0]
            if any(v[x] > 0 for x in negative):
                stratum = "has_positive_partner"
            elif any(v[x] == 0 for x in negative):
                stratum = "zero_partner_only"
            else:
                stratum = "all_partners_negative"
            pivot_strata[stratum] += 1
            if stratum == "all_partners_negative":
                negative_bar_terms = {}
                for x in negative:
                    u_terms = bar_term_dimensions(hom, selected, x, z)
                    v_terms = bar_term_dimensions(hom, selected, omega, x)
                    assert euler(u_terms) == u[x]
                    assert euler(v_terms) == v[x]
                    negative_bar_terms[str(x)] = {
                        "u_source_to_z": [int(value) for value in u_terms],
                        "v_omega_to_target": [int(value) for value in v_terms],
                    }
                rho_terms = bar_term_dimensions(hom, selected, omega, z)
                assert euler(rho_terms) == rho
                same_negative_states.append(
                    {
                        "selected": selected,
                        "negative_pairs": [
                            [x, int(u[x]), int(v[x])] for x in negative
                        ],
                        "rho": int(rho),
                        "negative_bar_terms": negative_bar_terms,
                        "rho_bar_terms": [int(value) for value in rho_terms],
                    }
                )
        if rhs_same:
            rhs_same_profile[grade] += 1
            rhs_same_states.append(frozenset(selected))
            hom_window_eligible["rhs_same"] += window_hom

    rhs_total = Counter(
        {grade + 1: count for grade, count in rhs_shift_profile.items()}
    )
    rhs_total.update(rhs_same_profile)
    assert lhs_profile == rhs_total
    assert hom_window_eligible["rhs_shift"] == 0
    assert hom_window_eligible["rhs_same"] == 0
    one_edge = one_support_edge_matching(
        lhs_states, rhs_shift_states, rhs_same_states
    )
    assert not one_edge["perfect"]
    a3_characteristic = None
    if tag == "A3_fork":
        a3_characteristic = a3_bicartesian_characteristic_matching(
            omega, z, lhs_states, rhs_shift_states, rhs_same_states
        )
        assert a3_characteristic["perfect"]
        assert a3_characteristic["number_of_perfect_matchings"] == 1
        assert a3_characteristic["edge_type_counts"] == {
            "identity": 2,
            "bicartesian_exchange": 2,
            "shifted_pivot": 2,
        }
        witness_data = {
            3: {"selected": [4, 5], "kernel": 2,
                "approximation_term": 4, "paired_projective": 0,
                "opposite_injective": 5},
            5: {"selected": [3, 4], "kernel": 0,
                "approximation_term": 4, "paired_projective": 2,
                "opposite_injective": 3},
        }[z]
        selected_witness = witness_data["selected"]
        kernel = witness_data["kernel"]
        assert all(hom[e][kernel] == 0 for e in selected_witness)
        kernel_bar = bar_term_dimensions(
            hom, selected_witness, kernel, z
        )
        endpoint_bar = bar_term_dimensions(
            hom, selected_witness, omega, z
        )
        assert kernel_bar[:2] == [0, 1]
        assert endpoint_bar[:2] == [0, 1]
        witness_data.update(
            {
                "Hom_selected_to_kernel": [
                    int(hom[e][kernel]) for e in selected_witness
                ],
                "kernel_to_boundary_bar_terms": [
                    int(value) for value in kernel_bar
                ],
                "omega_to_boundary_bar_terms": [
                    int(value) for value in endpoint_bar
                ],
                "interpretation": (
                    "the minimal right selected approximation has an "
                    "E-orthogonal kernel; its Hom classes are the complete "
                    "degree-one augmented-bar deficits"
                ),
            }
        )
        a3_characteristic["eorthogonal_boundary_witness"] = witness_data

    return {
        "tag": tag,
        "label": label,
        "omega": omega,
        "z": z,
        "remaining_vertices": remaining,
        "states": 1 << len(remaining),
        "window_inverse_checks": window_checks,
        "pivot_diamond_checks": pivot_checks,
        "lhs_profile": dense(lhs_profile),
        "rhs_shift_profile_before_grade_shift": dense(rhs_shift_profile),
        "rhs_same_profile": dense(rhs_same_profile),
        "rhs_total_profile": dense(rhs_total),
        "cross_identity_verified": True,
        "hom_window_eligible": dict(hom_window_eligible),
        "rhs_shift_pivot_strata": dict(pivot_strata),
        "one_support_edge_model": one_edge,
        "a3_bicartesian_characteristic_exchange": a3_characteristic,
        "same_negative_states": same_negative_states,
    }


def main() -> None:
    source = json.loads(INPUT.read_text())["mesh_data"]
    rows = []
    for tag, label in CONTROLS:
        matrix = mesh_matrix(source[tag])
        hom = inverse(matrix)
        n = len(matrix)
        unit_columns = [
            column
            for column in range(n)
            if [matrix[row][column] for row in range(n)]
            == [Fraction(row == column) for row in range(n)]
        ]
        unit_rows = [
            row
            for row in range(n)
            if matrix[row]
            == [Fraction(row == column) for column in range(n)]
        ]
        for omega in unit_columns:
            for z in unit_rows:
                assert omega != z
                rows.append(analyze_pair(tag, label, matrix, hom, omega, z))

    by_tag = Counter(row["tag"] for row in rows)
    assert by_tag == Counter({"A3_fork": 2, "D4_star": 3, "A4_line": 1})
    expected = {
        "A3_fork": {
            "lhs": 6,
            "shift": 2,
            "same": 4,
            "eligible": 2,
            "strata": {"has_positive_partner": 2},
        },
        "D4_star": {
            "lhs": 88,
            "shift": 60,
            "same": 28,
            "eligible": 52,
            "strata": {
                "has_positive_partner": 36,
                "zero_partner_only": 19,
                "all_partners_negative": 5,
            },
        },
        "A4_line": {
            "lhs": 36,
            "shift": 30,
            "same": 6,
            "eligible": 27,
            "strata": {
                "has_positive_partner": 4,
                "zero_partner_only": 26,
            },
        },
    }
    for row in rows:
        exp = expected[row["tag"]]
        assert sum(row["lhs_profile"]) == exp["lhs"]
        assert sum(row["rhs_shift_profile_before_grade_shift"]) == exp["shift"]
        assert sum(row["rhs_same_profile"]) == exp["same"]
        assert row["hom_window_eligible"].get("lhs", 0) == exp["eligible"]
        assert row["rhs_shift_pivot_strata"] == exp["strata"]
    expected_one_edge = {
        "A3_fork": (4, 2),
        "D4_star": (55, 26),
        "A4_line": (19, 15),
    }
    for row in rows:
        matching, isolated = expected_one_edge[row["tag"]]
        one_edge = row["one_support_edge_model"]
        assert one_edge["maximum_matching_size"] == matching
        assert one_edge["isolated_lhs"] == isolated

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    document = {
        "schema": "op_invariance_double_boundary_schur_pivot_v4",
        "generated_at": now,
        "command": "uv run python experiments/op-invariance/double_boundary_schur_pivot.py",
        "conventions": {
            "modules": "right modules",
            "mesh_matrix": "K=H^{-1} in the stored AR-vertex order",
            "selected_set": "E",
            "free_set": "F, the complement after deleting omega and z",
            "Q_package": "K_FF^{-1}>=0 and -K_EF K_FF^{-1}>=0",
            "S_package": "K_FF^{-1}>=0 and -K_FF^{-1} K_FE>=0",
        },
        "scope": "all residual states for every unit-column/unit-row endpoint pair on the three fixed AR controls",
        "cases": rows,
    }
    DATA.write_text(json.dumps(document, indent=2) + "\n")

    lines = [
        "# Double-boundary Schur pivot",
        "",
        f"Run: `{now}`",
        "",
        "Command: `uv run python experiments/op-invariance/double_boundary_schur_pivot.py`",
        "",
        "Conventions: right modules; `K=H^{-1}`; `E` is selected and `F` is the residual complement after deleting the unit-column endpoint `omega` and unit-row endpoint `z`.",
        "",
        "| control | endpoints `(omega,z)` | states | pivot diamonds | cross identity | nonnegative-Hom LHS / RHS-shift / RHS-same | C1-failure partner strata |",
        "|---|---:|---:|---:|---|---|---|",
    ]
    for row in rows:
        eligible = row["hom_window_eligible"]
        lines.append(
            "| "
            + row["label"]
            + f" | `({row['omega']},{row['z']})`"
            + f" | {row['states']} | {row['pivot_diamond_checks']} | yes"
            + " | "
            + f"{eligible.get('lhs', 0)} / {eligible.get('rhs_shift', 0)} / {eligible.get('rhs_same', 0)}"
            + " | `"
            + json.dumps(row["rhs_shift_pivot_strata"], sort_keys=True)
            + "` |"
        )
    lines.extend(
        [
            "",
            "For every state the inverse on `omega,F,z` is exactly `[[1,v,rho],[0,G,u],[0,0,1]]`. For every `x in F`, removing `x` gives the exact Schur-diamond identities `C2_x=u_x`, `D2_x=v_x`, and `rho_F=rho_(F-x)+u_x v_x`; all pivot scalars are one. The run also checks the full rank-one inverse downdate on `G,u,v,rho`, not only its scalar corner.",
            "",
            "Every RHS term of the two-boundary cross-identity has zero nonnegative-Hom-window eligibility: the shifted term fails `C1`, and the same-grade term fails `C1 and rho>=0`. Thus Iyama invertible-pair transport cannot start on the unchanged target state. A Schur pivot/toppling step is necessary before a wall-avoiding ladder can be used.",
            "",
            "The D4 branch control has five shifted RHS states for which every negative `C1` coordinate has a negative paired `D1` coordinate. The JSON records them explicitly; the other controls have no such same-negative residue. This is a mechanism diagnostic, not a census or a proof of OP.",
            "",
            "For each same-negative D4 state, the JSON also records the term dimensions of the augmented factorization bars whose Euler characteristics are the negative `u`, negative `v`, and positive `rho` entries. At the characteristic cap, the `u_8` terms are `[2,3,0,...]`: the differential is the already certified three-arm mesh quotient `k^3 -> k^2` with diagonal kernel.",
            "",
            "The smallest literal support-incidence model also fails on every endpoint frame. It permits only identical-support edges to the same-grade RHS term and one-added-selection edges to the shifted RHS term. Maximum matchings cover `4/6` LHS states on inward A3, `55/88` on each D4 frame, and `19/36` on A4; respectively `2`, `26`, and `15` LHS states are isolated. Thus the reversed rank-one pivot exact sequence supplies the grading shift but cannot by itself realize the cross-identity state complex. Complete multi-rung AR characteristics are necessary already in inward A3.",
            "",
            "On inward A3 the complete characteristic can be identified exactly. The bicartesian AR square `P_1 -> P_0`, `P_2 -> I_1`, with horizontal cokernel `I_0` and vertical cokernel `I_2`, adds precisely the two missing same-grade exchange edges. In each endpoint frame the resulting perfect matching is unique and consists of two identities, two shifted pivots, and two bicartesian exchanges. This is a fixed mechanism control, not a proposed pointwise matching theorem for arbitrary AR quivers.",
        ]
    )
    RESULTS.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
