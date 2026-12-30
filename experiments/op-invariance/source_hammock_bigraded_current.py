#!/usr/bin/env python3
"""Exact source-hammock bidegree current on three hereditary controls.

The two variables record old indecomposables (x) and indecomposables in the
deleted simple-composition hammock (z).  Closure is checked by the proved
Hom--Schur criterion, using exact rational arithmetic throughout.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data/op-invariance/source_hammock_bigraded_current.json"
RESULT_PATH = ROOT / "results/op-invariance/source_hammock_bigraded_current.md"
MESH_PATH = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"


def inverse(matrix: list[list[Fraction]]) -> list[list[Fraction]] | None:
    n = len(matrix)
    if not n:
        return []
    aug = [
        list(matrix[i]) + [Fraction(i == j) for j in range(n)]
        for i in range(n)
    ]
    for column in range(n):
        pivot = next(
            (row for row in range(column, n) if aug[row][column]), None
        )
        if pivot is None:
            return None
        aug[column], aug[pivot] = aug[pivot], aug[column]
        value = aug[column][column]
        aug[column] = [entry / value for entry in aug[column]]
        for row in range(n):
            if row == column or not aug[row][column]:
                continue
            value = aug[row][column]
            aug[row] = [
                entry - value * pivot_entry
                for entry, pivot_entry in zip(aug[row], aug[column])
            ]
    return [row[n:] for row in aug]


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


def subtract(
    left: list[list[Fraction]], right: list[list[Fraction]]
) -> list[list[Fraction]]:
    return [
        [x - y for x, y in zip(left_row, right_row)]
        for left_row, right_row in zip(left, right)
    ]


def closure_family(matrix: list[list[Fraction]], side: str) -> set[int]:
    """Return kept masks passing the exact Q or S Hom--Schur criterion."""

    n = len(matrix)
    family: set[int] = set()
    for mask in range(1 << n):
        kept = [i for i in range(n) if mask >> i & 1]
        deleted = [i for i in range(n) if not (mask >> i & 1)]
        kept_inverse = inverse(block(matrix, kept, kept))
        if kept_inverse is None or any(
            entry.denominator != 1 for row in kept_inverse for entry in row
        ):
            continue
        upper = multiply(kept_inverse, block(matrix, kept, deleted))
        lower = multiply(block(matrix, deleted, kept), kept_inverse)
        schur = subtract(
            block(matrix, deleted, deleted),
            multiply(lower, block(matrix, kept, deleted)),
        )
        interface = upper if side == "Q" else lower
        if all(entry >= 0 for row in interface for entry in row) and all(
            entry >= 0 for row in schur for entry in row
        ):
            family.add(mask)
    return family


def matrix_rank(matrix: list[list[Fraction]]) -> int:
    work = [list(row) for row in matrix]
    rows = len(work)
    columns = len(work[0]) if rows else 0
    pivot_row = 0
    for column in range(columns):
        pivot = next(
            (row for row in range(pivot_row, rows) if work[row][column]), None
        )
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        value = work[pivot_row][column]
        work[pivot_row] = [entry / value for entry in work[pivot_row]]
        for row in range(rows):
            if row == pivot_row or not work[row][column]:
                continue
            value = work[row][column]
            work[row] = [
                entry - value * pivot_entry
                for entry, pivot_entry in zip(work[row], work[pivot_row])
            ]
        pivot_row += 1
    return pivot_row


def thin_hom_matrix(
    supports: list[set[int]], arrows: list[tuple[int, int]]
) -> list[list[Fraction]]:
    """Hom matrix for thin connected representations with identity maps."""

    result: list[list[Fraction]] = []
    for source in supports:
        row: list[Fraction] = []
        for target in supports:
            common = sorted(source & target)
            index = {vertex: i for i, vertex in enumerate(common)}
            equations: list[list[Fraction]] = []
            for tail, head in arrows:
                equation = [Fraction(0) for _ in common]
                if tail in source and tail in target and head in target:
                    equation[index[tail]] += 1
                if head in source and head in target and tail in source:
                    equation[index[head]] -= 1
                if any(equation):
                    equations.append(equation)
            row.append(Fraction(len(common) - matrix_rank(equations)))
        result.append(row)
    return result


def inward_d4_hom_matrix() -> list[list[Fraction]]:
    mesh = json.loads(MESH_PATH.read_text())["mesh_data"]["D4_star"]
    n = mesh["n"]
    tau = {int(target): source for target, source in mesh["tau"].items()}
    mesh_matrix = [
        [Fraction(row == column) for column in range(n)] for row in range(n)
    ]
    for target in range(n):
        incoming = (
            mesh["radp"][str(target)]
            if mesh["proj"][str(target)]
            else mesh["mid"][str(target)]
        )
        for source in incoming:
            mesh_matrix[source][target] -= 1
        if target in tau:
            mesh_matrix[tau[target]][target] += 1
    outward_hom = inverse(mesh_matrix)
    assert outward_hom is not None
    return [list(row) for row in zip(*outward_hom)]


def polynomial(
    family: set[int], old: list[int], hammock: list[int]
) -> sp.Expr:
    x, z = sp.symbols("x z")
    result = 0
    old_mask = sum(1 << vertex for vertex in old)
    hammock_mask = sum(1 << vertex for vertex in hammock)
    for mask in family:
        result += x ** ((mask & old_mask).bit_count()) * z ** (
            (mask & hammock_mask).bit_count()
        )
    return sp.expand(result)


def tail_differences(
    q_family: set[int], s_family: set[int], old: list[int], hammock: list[int]
) -> dict[str, int]:
    hammock_mask = sum(1 << vertex for vertex in hammock)
    maximum_total = len(old) + len(hammock)
    tails: dict[str, int] = {}
    for total in range(maximum_total + 1):
        for threshold in range(1, min(total, len(hammock)) + 1):
            q_count = sum(
                mask.bit_count() == total
                and (mask & hammock_mask).bit_count() >= threshold
                for mask in q_family
            )
            s_count = sum(
                mask.bit_count() == total
                and (mask & hammock_mask).bit_count() >= threshold
                for mask in s_family
            )
            tails[f"{total}:{threshold}"] = q_count - s_count
    return tails


def one_swap_matching(
    q_family: set[int], s_family: set[int], old: list[int], hammock: list[int]
) -> dict[str, int | bool]:
    q_masks = sorted(q_family)
    s_masks = sorted(s_family)
    old_set = set(old)
    hammock_set = set(hammock)

    def adjacent(q_mask: int, s_mask: int) -> bool:
        if q_mask == s_mask:
            return True
        q_only = q_mask & ~s_mask
        s_only = s_mask & ~q_mask
        if q_only.bit_count() != 1 or s_only.bit_count() != 1:
            return False
        q_vertex = q_only.bit_length() - 1
        s_vertex = s_only.bit_length() - 1
        return q_vertex in hammock_set and s_vertex in old_set

    adjacency = [
        [index for index, s_mask in enumerate(s_masks) if adjacent(q_mask, s_mask)]
        for q_mask in q_masks
    ]
    matched_q = [-1] * len(s_masks)

    def augment(q_index: int, seen: set[int]) -> bool:
        for s_index in adjacency[q_index]:
            if s_index in seen:
                continue
            seen.add(s_index)
            if matched_q[s_index] < 0 or augment(matched_q[s_index], seen):
                matched_q[s_index] = q_index
                return True
        return False

    matching_size = sum(augment(index, set()) for index in range(len(q_masks)))
    used_s = {index for row in adjacency for index in row}
    return {
        "q_vertices": len(q_masks),
        "s_vertices": len(s_masks),
        "edges": sum(len(row) for row in adjacency),
        "common_states": len(q_family & s_family),
        "isolated_q": sum(not row for row in adjacency),
        "isolated_s": len(s_masks) - len(used_s),
        "maximum_matching": matching_size,
        "perfect": matching_size == len(q_masks) == len(s_masks),
    }


def colored_polynomial(
    family: set[int], vertices: list[int], old: set[int], hammock: set[int]
) -> sp.Expr:
    """Enumerator for masks on a current principal submatrix.

    ``vertices`` remembers the original source-deletion color after a sequence
    of unit-row eliminations.
    """

    x, z = sp.symbols("x z")
    return sp.expand(
        sum(
            x
            ** sum(
                bool(mask >> local & 1)
                for local, vertex in enumerate(vertices)
                if vertex in old
            )
            * z
            ** sum(
                bool(mask >> local & 1)
                for local, vertex in enumerate(vertices)
                if vertex in hammock
            )
            for mask in family
        )
    )


def peeling_frame(
    mesh_matrix: list[list[Fraction]], sink: int
) -> tuple[
    list[list[Fraction]],
    list[int],
    set[int],
    set[int],
    set[int],
    set[int],
]:
    """Return the exact C1/C2 frame for one unit-row elimination.

    The four returned families on the smaller matrix are ``Q'``, ``S'``,
    ``S'_C1``, and ``Q'_(C1,C2)`` in the K-side peeling notation.
    """

    n = len(mesh_matrix)
    keep = [vertex for vertex in range(n) if vertex != sink]
    smaller = block(mesh_matrix, keep, keep)
    smaller_hom = inverse(smaller)
    assert smaller_hom is not None
    q_smaller = closure_family(smaller_hom, "Q")
    s_smaller = closure_family(smaller_hom, "S")
    s_c1: set[int] = set()
    q_c1c2: set[int] = set()

    for mask in range(1 << (n - 1)):
        kept_positions = [
            keep[local] for local in range(n - 1) if mask >> local & 1
        ]
        factor_positions = [vertex for vertex in keep if vertex not in kept_positions]
        factor_block = block(mesh_matrix, factor_positions, factor_positions)
        factor_hom = inverse(factor_block)
        if factor_hom is None or any(
            entry.denominator != 1 for row in factor_hom for entry in row
        ):
            c1 = c2 = False
        elif not factor_positions:
            c1 = True
            c2 = all(-mesh_matrix[vertex][sink] >= 0 for vertex in kept_positions)
        else:
            boundary = [
                -sum(
                    factor_hom[row][column]
                    * mesh_matrix[factor_positions[column]][sink]
                    for column in range(len(factor_positions))
                )
                for row in range(len(factor_positions))
            ]
            c1 = all(entry >= 0 for entry in boundary)
            c2 = all(
                -sum(
                    mesh_matrix[vertex][factor_positions[column]]
                    * boundary[column]
                    for column in range(len(factor_positions))
                )
                - mesh_matrix[vertex][sink]
                >= 0
                for vertex in kept_positions
            )
        if mask in s_smaller and c1:
            s_c1.add(mask)
        if mask in q_smaller and c1 and c2:
            q_c1c2.add(mask)

    return smaller, keep, q_smaller, s_smaller, s_c1, q_c1c2


def negative_terms(polynomial: sp.Expr) -> list[dict[str, int]]:
    x, z = sp.symbols("x z")
    if polynomial == 0:
        return []
    return [
        {"old_degree": monomial[0], "hammock_degree": monomial[1], "coefficient": int(coefficient)}
        for monomial, coefficient in sp.Poly(polynomial, x, z).terms()
        if coefficient < 0
    ]


def coefficient_parts(polynomial: sp.Expr) -> tuple[sp.Expr, sp.Expr]:
    """Return the positive part and the magnitude of the negative part."""

    x, z = sp.symbols("x z")
    positive = sp.Integer(0)
    negative = sp.Integer(0)
    if polynomial:
        for monomial, coefficient in sp.Poly(polynomial, x, z).terms():
            term = x ** monomial[0] * z ** monomial[1]
            if coefficient > 0:
                positive += coefficient * term
            elif coefficient < 0:
                negative += -coefficient * term
    return sp.expand(positive), sp.expand(negative)


def parallel_unit_layers(
    mesh_matrix: list[list[Fraction]],
) -> list[list[int]]:
    """Canonical simultaneous unit-row layers of a directed mesh matrix."""

    vertices = list(range(len(mesh_matrix)))
    layers: list[list[int]] = []
    while vertices:
        layer = [
            vertex
            for vertex in vertices
            if all(
                mesh_matrix[vertex][column]
                == Fraction(1 if column == vertex else 0)
                for column in vertices
            )
        ]
        assert layer
        layers.append(layer)
        vertices = [vertex for vertex in vertices if vertex not in layer]
    return layers


def block_layer_frame(
    mesh_matrix: list[list[Fraction]],
    vertices: list[int],
    unit_vertices: list[int],
    q_stage: set[int],
    s_stage: set[int],
    old: set[int],
    hammock: set[int],
) -> tuple[
    list[list[Fraction]],
    list[int],
    set[int],
    set[int],
    sp.Expr,
    sp.Expr,
    dict[str, sp.Expr],
]:
    """Peel a whole unit-row layer without choosing an internal order.

    The quotient side is split by the omitted subset ``B`` of the layer;
    the submodule side has the same all-C1 residual family for every choice
    in the layer.  Literal family equalities are checked before returning.
    """

    x, z = sp.symbols("x z")
    unit_local = [vertices.index(vertex) for vertex in unit_vertices]
    keep = [local for local in range(len(vertices)) if local not in unit_local]
    smaller = block(mesh_matrix, keep, keep)
    smaller_vertices = [vertices[local] for local in keep]
    smaller_hom = inverse(smaller)
    assert smaller_hom is not None
    q_smaller = closure_family(smaller_hom, "Q")
    s_smaller = closure_family(smaller_hom, "S")
    s_all_c1: set[int] = set()
    q_by_omitted: dict[tuple[int, ...], set[int]] = {
        omitted: set()
        for size in range(len(unit_local) + 1)
        for omitted in combinations(unit_local, size)
    }

    for mask in range(1 << len(keep)):
        selected = [keep[local] for local in range(len(keep)) if mask >> local & 1]
        omitted = [local for local in keep if local not in selected]
        factor_inverse = inverse(block(mesh_matrix, omitted, omitted))
        if factor_inverse is None or any(
            entry.denominator != 1 for row in factor_inverse for entry in row
        ):
            c1 = {unit: False for unit in unit_local}
            c2 = {unit: False for unit in unit_local}
        else:
            boundary = {
                unit: [
                    -sum(
                        factor_inverse[row][column]
                        * mesh_matrix[omitted[column]][unit]
                        for column in range(len(omitted))
                    )
                    for row in range(len(omitted))
                ]
                for unit in unit_local
            }
            c1 = {
                unit: all(value >= 0 for value in boundary[unit])
                for unit in unit_local
            }
            c2 = {
                unit: all(
                    -sum(
                        mesh_matrix[vertex][omitted[column]]
                        * boundary[unit][column]
                        for column in range(len(omitted))
                    )
                    - mesh_matrix[vertex][unit]
                    >= 0
                    for vertex in selected
                )
                for unit in unit_local
            }
        if mask in s_smaller and all(c1.values()):
            s_all_c1.add(mask)
        if mask in q_smaller:
            for omitted_units, family in q_by_omitted.items():
                if all(c1[unit] and c2[unit] for unit in omitted_units):
                    family.add(mask)

    def lift(mask: int) -> int:
        return sum(
            1 << keep[local]
            for local in range(len(keep))
            if mask >> local & 1
        )

    predicted_q: set[int] = set()
    for omitted_units, family in q_by_omitted.items():
        selected_units = set(unit_local) - set(omitted_units)
        selected_bits = sum(1 << unit for unit in selected_units)
        predicted_q.update(lift(mask) | selected_bits for mask in family)
    predicted_s = {
        lift(mask) | sum(1 << unit for unit in selected_units)
        for mask in s_all_c1
        for size in range(len(unit_local) + 1)
        for selected_units in combinations(unit_local, size)
    }
    assert predicted_q == q_stage
    assert predicted_s == s_stage

    def weight(original_vertex: int) -> sp.Expr:
        return z if original_vertex in hammock else x

    all_choices_weight = sp.prod(1 + weight(vertex) for vertex in unit_vertices)
    q_polynomial = sp.Integer(0)
    q_components: dict[str, sp.Expr] = {}
    for omitted_units, family in q_by_omitted.items():
        selected_weight = sp.prod(
            weight(vertices[unit])
            for unit in unit_local
            if unit not in omitted_units
        )
        term = sp.expand(
            selected_weight
            * colored_polynomial(family, smaller_vertices, old, hammock)
        )
        key = "omitted:" + ",".join(
            str(vertices[unit]) for unit in omitted_units
        )
        q_components[key] = term
        q_polynomial += term
    s_polynomial = sp.expand(
        all_choices_weight
        * colored_polynomial(s_all_c1, smaller_vertices, old, hammock)
    )
    assert q_polynomial == colored_polynomial(q_stage, vertices, old, hammock)
    assert s_polynomial == colored_polynomial(s_stage, vertices, old, hammock)
    return (
        smaller,
        smaller_vertices,
        q_smaller,
        s_smaller,
        sp.expand(q_polynomial),
        s_polynomial,
        q_components,
    )


def canonical_layer_wave_audit(
    hom_matrix: list[list[Fraction]], old: list[int], hammock: list[int]
) -> dict[str, object]:
    """Telescope order-free unit layers and pair consecutive AR layers."""

    x, z = sp.symbols("x z")
    old_set = set(old)
    hammock_set = set(hammock)
    mesh_matrix = inverse(hom_matrix)
    assert mesh_matrix is not None
    layers = parallel_unit_layers(mesh_matrix)
    vertices = list(range(len(mesh_matrix)))
    q_stage = closure_family(hom_matrix, "Q")
    s_stage = closure_family(hom_matrix, "S")
    full_difference = sp.expand(
        colored_polynomial(q_stage, vertices, old_set, hammock_set)
        - colored_polynomial(s_stage, vertices, old_set, hammock_set)
    )
    prefix_weight = sp.Integer(1)
    weighted_layer_anomalies: list[sp.Expr] = []
    layer_rows: list[dict[str, object]] = []
    telescoped = sp.Integer(0)

    for layer in layers:
        stage_difference = sp.expand(
            colored_polynomial(q_stage, vertices, old_set, hammock_set)
            - colored_polynomial(s_stage, vertices, old_set, hammock_set)
        )
        (
            smaller,
            smaller_vertices,
            q_smaller,
            s_smaller,
            q_polynomial,
            s_polynomial,
            q_components,
        ) = block_layer_frame(
            mesh_matrix,
            vertices,
            layer,
            q_stage,
            s_stage,
            old_set,
            hammock_set,
        )
        assert stage_difference == sp.expand(q_polynomial - s_polynomial)
        smaller_difference = sp.expand(
            colored_polynomial(
                q_smaller, smaller_vertices, old_set, hammock_set
            )
            - colored_polynomial(
                s_smaller, smaller_vertices, old_set, hammock_set
            )
        )
        layer_weight = sp.prod(
            z if vertex in hammock_set else x for vertex in layer
        )
        layer_anomaly = sp.expand(stage_difference - layer_weight * smaller_difference)
        weighted_anomaly = sp.expand(prefix_weight * layer_anomaly)
        weighted_layer_anomalies.append(weighted_anomaly)
        telescoped = sp.expand(telescoped + weighted_anomaly)
        layer_rows.append(
            {
                "vertices": layer,
                "colors": [
                    "hammock" if vertex in hammock_set else "old"
                    for vertex in layer
                ],
                "stage_size": len(vertices),
                "omitted_subset_terms": len(q_components),
                "anomaly": str(sp.factor(layer_anomaly)),
                "diagonal_zero": sp.expand(layer_anomaly.subs(z, x)) == 0,
            }
        )
        prefix_weight = sp.expand(prefix_weight * layer_weight)
        mesh_matrix = smaller
        vertices = smaller_vertices
        q_stage = q_smaller
        s_stage = s_smaller

    assert sp.expand(telescoped - full_difference) == 0
    waves: list[dict[str, object]] = []
    for start in range(0, len(layers), 2):
        end = min(start + 1, len(layers) - 1)
        wave_anomaly = sp.expand(
            sum(weighted_layer_anomalies[start : end + 1], sp.Integer(0))
        )
        divisible = wave_anomaly == 0 or sp.rem(
            sp.Poly(wave_anomaly, x, z), sp.Poly(z - x, x, z)
        ) == 0
        wave_current = (
            sp.expand(sp.cancel(wave_anomaly / (z - x)))
            if divisible
            else sp.Integer(0)
        )
        coefficients = sp.Poly(wave_current, x, z).coeffs() if wave_current else [0]
        positive, negative = coefficient_parts(wave_current)
        waves.append(
            {
                "layers": [start, end],
                "vertices": [
                    vertex for layer in layers[start : end + 1] for vertex in layer
                ],
                "anomaly_divisible_by_z_minus_x": divisible,
                "current": str(sp.factor(wave_current)) if divisible else None,
                "minimum_coefficient": int(min(coefficients)) if divisible else None,
                "negative_terms": negative_terms(wave_current) if divisible else None,
                "positive_part": str(sp.factor(positive)) if divisible else None,
                "negative_magnitude": str(sp.factor(negative)) if divisible else None,
            }
        )
    return {
        "definition": "simultaneous unit-row layers, paired consecutively",
        "layers": layers,
        "layer_rows": layer_rows,
        "waves": waves,
        "all_wave_anomalies_divisible": all(
            wave["anomaly_divisible_by_z_minus_x"] for wave in waves
        ),
    }


def d4_first_wave_arm_action_audit(
    hom_matrix: list[list[Fraction]], old: list[int], hammock: list[int]
) -> dict[str, object]:
    """Resolve the four negative first-wave tails under the D4 arm swap.

    The first paired-layer anomaly is the full Q-minus-S virtual family minus
    the residual virtual family with the four peeled vertices forced selected.
    We retain masks, rather than only their bidegrees, and split each negative
    tail into arm-fixed and moving-orbit contributions.
    """

    x, z = sp.symbols("x z")
    old_mask = sum(1 << vertex for vertex in old)
    hammock_mask = sum(1 << vertex for vertex in hammock)
    removed = [0, 1, 2, 3]
    removed_mask = sum(1 << vertex for vertex in removed)
    remaining = [vertex for vertex in range(len(hom_matrix)) if vertex not in removed]
    mesh_matrix = inverse(hom_matrix)
    assert mesh_matrix is not None
    residual_hom = inverse(block(mesh_matrix, remaining, remaining))
    assert residual_hom is not None

    full_q = closure_family(hom_matrix, "Q")
    full_s = closure_family(hom_matrix, "S")
    residual_q = closure_family(residual_hom, "Q")
    residual_s = closure_family(residual_hom, "S")

    def lift(mask: int) -> int:
        return removed_mask | sum(
            1 << vertex
            for local, vertex in enumerate(remaining)
            if mask >> local & 1
        )

    virtual: dict[int, int] = {}

    def add(mask: int, coefficient: int) -> None:
        virtual[mask] = virtual.get(mask, 0) + coefficient
        if virtual[mask] == 0:
            del virtual[mask]

    for mask in full_q:
        add(mask, 1)
    for mask in full_s:
        add(mask, -1)
    for mask in residual_q:
        add(lift(mask), -1)
    for mask in residual_s:
        add(lift(mask), 1)

    anomaly = sp.expand(
        sum(
            coefficient
            * x ** ((mask & old_mask).bit_count())
            * z ** ((mask & hammock_mask).bit_count())
            for mask, coefficient in virtual.items()
        )
    )
    quotient = sp.expand(sp.cancel(anomaly / (z - x)))
    assert sp.expand(anomaly - (z - x) * quotient) == 0
    _, negative = coefficient_parts(quotient)
    assert sp.expand(negative - x**4 * z**4 * (x + 1) * (z + 1)) == 0

    def swap_arms(mask: int) -> int:
        result = mask
        for left, right in ((2, 3), (6, 7), (10, 11)):
            bit_left = bool(mask >> left & 1)
            bit_right = bool(mask >> right & 1)
            if bit_left != bit_right:
                result ^= (1 << left) ^ (1 << right)
        return result

    assert all(virtual.get(swap_arms(mask), 0) == coefficient for mask, coefficient in virtual.items())

    negative_tails: list[dict[str, object]] = []
    for monomial, coefficient in sp.Poly(quotient, x, z).terms():
        if coefficient >= 0:
            continue
        old_degree, hammock_degree = monomial
        total = old_degree + hammock_degree + 1
        threshold = hammock_degree + 1
        entries = [
            (mask, value)
            for mask, value in sorted(virtual.items())
            if mask.bit_count() == total
            and (mask & hammock_mask).bit_count() >= threshold
        ]
        fixed = [(mask, value) for mask, value in entries if swap_arms(mask) == mask]
        moving = [(mask, value) for mask, value in entries if swap_arms(mask) != mask]
        assert sum(value for _, value in entries) == coefficient
        assert sum(value for _, value in moving) % 2 == 0
        fixed_net = sum(value for _, value in fixed)
        moving_net = sum(value for _, value in moving)
        if fixed_net == -1 and moving_net == 0:
            debt_action = "trivial"
        elif fixed_net == 1 and moving_net == -2:
            debt_action = "sign"
        else:
            raise AssertionError("negative tail is not a single trivial/sign debt lattice")
        negative_tails.append(
            {
                "current_bidegree": [old_degree, hammock_degree],
                "coefficient": int(coefficient),
                "total_rank": total,
                "hammock_threshold": threshold,
                "arm_fixed_net": fixed_net,
                "moving_orbit_net": moving_net,
                "debt_action": debt_action,
                "arm_fixed_masks": [
                    {
                        "mask": mask,
                        "selected": [
                            vertex
                            for vertex in range(len(hom_matrix))
                            if mask >> vertex & 1
                        ],
                        "coefficient": value,
                    }
                    for mask, value in fixed
                ],
                "moving_orbits": [
                    {
                        "masks": [mask, swap_arms(mask)],
                        "selected": [
                            [
                                vertex
                                for vertex in range(len(hom_matrix))
                                if orbit_mask >> vertex & 1
                            ]
                            for orbit_mask in (mask, swap_arms(mask))
                        ],
                        "coefficient_per_mask": value,
                    }
                    for mask, value in moving
                    if mask < swap_arms(mask)
                ],
            }
        )

    second_virtual: dict[int, int] = {}

    def add_second(mask: int, coefficient: int) -> None:
        second_virtual[mask] = second_virtual.get(mask, 0) + coefficient
        if second_virtual[mask] == 0:
            del second_virtual[mask]

    for mask in residual_q:
        add_second(lift(mask), 1)
    for mask in residual_s:
        add_second(lift(mask), -1)
    assert all(
        second_virtual.get(swap_arms(mask), 0) == coefficient
        for mask, coefficient in second_virtual.items()
    )
    second_anomaly = sp.expand(
        sum(
            coefficient
            * x ** ((mask & old_mask).bit_count())
            * z ** ((mask & hammock_mask).bit_count())
            for mask, coefficient in second_virtual.items()
        )
    )
    second_current = sp.expand(sp.cancel(second_anomaly / (z - x)))
    assert sp.expand(second_anomaly - (z - x) * second_current) == 0
    assert sp.expand(
        second_current
        - x**3
        * z**3
        * (x + 1)
        * (z + 1)
        * (2 * x * z + x + z + 2)
    ) == 0
    second_targets: list[dict[str, object]] = []
    for debt_tail in negative_tails:
        old_degree, hammock_degree = debt_tail["current_bidegree"]
        total = old_degree + hammock_degree + 1
        threshold = hammock_degree + 1
        entries = [
            (mask, value)
            for mask, value in sorted(second_virtual.items())
            if mask.bit_count() == total
            and (mask & hammock_mask).bit_count() >= threshold
        ]
        fixed_net = sum(
            value for mask, value in entries if swap_arms(mask) == mask
        )
        moving_net = sum(
            value for mask, value in entries if swap_arms(mask) != mask
        )
        assert moving_net % 2 == 0
        permutation_multiplicity = moving_net // 2
        trivial_multiplicity = fixed_net + permutation_multiplicity
        sign_multiplicity = permutation_multiplicity
        coefficient = int(sp.Poly(second_current, x, z).coeff_monomial(
            x**old_degree * z**hammock_degree
        ))
        assert trivial_multiplicity + sign_multiplicity == coefficient
        second_targets.append(
            {
                "current_bidegree": [old_degree, hammock_degree],
                "coefficient": coefficient,
                "arm_fixed_net": fixed_net,
                "moving_orbit_net": moving_net,
                "grothendieck_trivial_multiplicity": trivial_multiplicity,
                "grothendieck_sign_multiplicity": sign_multiplicity,
                "arm_fixed_masks": [
                    {
                        "mask": mask,
                        "selected": [
                            vertex
                            for vertex in range(len(hom_matrix))
                            if mask >> vertex & 1
                        ],
                        "coefficient": value,
                    }
                    for mask, value in entries
                    if swap_arms(mask) == mask
                ],
                "moving_orbits": [
                    {
                        "masks": [mask, swap_arms(mask)],
                        "selected": [
                            [
                                vertex
                                for vertex in range(len(hom_matrix))
                                if orbit_mask >> vertex & 1
                            ]
                            for orbit_mask in (mask, swap_arms(mask))
                        ],
                        "coefficient_per_mask": value,
                    }
                    for mask, value in entries
                    if mask < swap_arms(mask)
                ],
            }
        )

    all_mask = (1 << len(hom_matrix)) - 1
    reserved_square: list[dict[str, object]] = []
    for old_toggle in (0, 1):
        for hammock_toggle in (0, 1):
            channel_masks = []
            for selected_arm, omitted_arm, wall_label in (
                (6, 7, "I0"),
                (7, 6, "I2"),
            ):
                mask = all_mask ^ (1 << omitted_arm)
                if not old_toggle:
                    mask ^= 1 << 4
                if not hammock_toggle:
                    mask ^= 1 << 5
                assert mask >> selected_arm & 1
                assert second_virtual.get(mask) == 1
                channel_masks.append(
                    {
                        "wall_channel": wall_label,
                        "selected_arm": selected_arm,
                        "omitted_opposite_arm": omitted_arm,
                        "mask": mask,
                        "selected": [
                            vertex
                            for vertex in range(len(hom_matrix))
                            if mask >> vertex & 1
                        ],
                    }
                )
            reserved_square.append(
                {
                    "current_bidegree": [4 + old_toggle, 4 + hammock_toggle],
                    "old_toggle_P1_4": bool(old_toggle),
                    "hammock_toggle_anchor_5": bool(hammock_toggle),
                    "channels": channel_masks,
                }
            )

    target_vertices = remaining
    target_mesh = block(mesh_matrix, target_vertices, target_vertices)
    wall_layer = [9, 10, 11]
    wall_local = [target_vertices.index(vertex) for vertex in wall_layer]
    base_local = [
        local
        for local in range(len(target_vertices))
        if local not in wall_local
    ]
    base_vertices = [target_vertices[local] for local in base_local]
    base_mesh = block(target_mesh, base_local, base_local)
    base_hom = inverse(base_mesh)
    assert base_hom is not None
    base_q = closure_family(base_hom, "Q")
    base_s = closure_family(base_hom, "S")
    target_gate_rows: list[dict[str, object]] = []
    for cell in reserved_square:
        for channel in cell["channels"]:
            mask = channel["mask"]
            residual_mask = sum(
                1 << local
                for local, vertex in enumerate(target_vertices)
                if mask >> vertex & 1
            )
            base_mask = sum(
                1 << base_position
                for base_position, vertex in enumerate(base_vertices)
                if mask >> vertex & 1
            )
            selected_base_local = [
                local for local in base_local if mask >> target_vertices[local] & 1
            ]
            omitted_base_local = [
                local for local in base_local if local not in selected_base_local
            ]
            factor_inverse = inverse(
                block(target_mesh, omitted_base_local, omitted_base_local)
            )
            assert factor_inverse is not None
            boundary = {
                target_vertices[unit]: [
                    -sum(
                        factor_inverse[row][column]
                        * target_mesh[omitted_base_local[column]][unit]
                        for column in range(len(omitted_base_local))
                    )
                    for row in range(len(omitted_base_local))
                ]
                for unit in wall_local
            }
            c1 = {
                unit: all(value >= 0 for value in values)
                for unit, values in boundary.items()
            }
            failures = [unit for unit in wall_layer if not c1[unit]]
            selected_arm = channel["selected_arm"]
            compulsory_failure = 11 if selected_arm == 6 else 10
            expected_failures = [compulsory_failure]
            if not cell["hammock_toggle_anchor_5"]:
                expected_failures.insert(0, 9)
            assert failures == expected_failures
            assert residual_mask in residual_q and residual_mask not in residual_s
            assert base_mask in base_q and base_mask in base_s
            target_gate_rows.append(
                {
                    "current_bidegree": cell["current_bidegree"],
                    "old_toggle_P1_4": cell["old_toggle_P1_4"],
                    "hammock_toggle_anchor_5": cell[
                        "hammock_toggle_anchor_5"
                    ],
                    "wall_channel": channel["wall_channel"],
                    "selected_arm": selected_arm,
                    "mask": mask,
                    "residual_Q": True,
                    "residual_S": False,
                    "base_after_wall_layer_Q_and_S": True,
                    "C1_failures_in_wall_layer": failures,
                    "C1_boundary_rows": {
                        str(unit): {
                            str(target_vertices[omitted_base_local[index]]): int(value)
                            for index, value in enumerate(values)
                        }
                        for unit, values in boundary.items()
                    },
                }
            )

    target_cells = {
        (
            cell["channels"][0]["selected_arm"],
            int(cell["old_toggle_P1_4"]),
            int(cell["hammock_toggle_anchor_5"]),
        ): cell["channels"][0]["mask"]
        for cell in reserved_square
    }
    target_cells.update(
        {
            (
                cell["channels"][1]["selected_arm"],
                int(cell["old_toggle_P1_4"]),
                int(cell["hammock_toggle_anchor_5"]),
            ): cell["channels"][1]["mask"]
            for cell in reserved_square
        }
    )
    target_incidence_edges: list[dict[str, object]] = []
    for arm in (6, 7):
        for old_toggle, hammock_toggle, added_vertex in (
            (0, 0, 4),
            (0, 1, 4),
            (0, 0, 5),
            (1, 0, 5),
        ):
            next_old = old_toggle + int(added_vertex == 4)
            next_hammock = hammock_toggle + int(added_vertex == 5)
            source = target_cells[(arm, old_toggle, hammock_toggle)]
            target = target_cells[(arm, next_old, next_hammock)]
            assert target == source | (1 << added_vertex)
            target_incidence_edges.append(
                {
                    "selected_arm": arm,
                    "added_vertex": added_vertex,
                    "source_mask": source,
                    "target_mask": target,
                }
            )

    return {
        "virtual_family": "(Q_full-S_full) minus the residual (Q-S) with vertices 0,1,2,3 forced selected",
        "arm_swap": "translation chains (6,10,2)<->(7,11,3)",
        "nonzero_virtual_masks": len(virtual),
        "arm_invariant": True,
        "representation_rule": "a fixed orbit is the trivial lattice T and a moving two-orbit is the permutation lattice P=T+Sign in the Grothendieck group; debt is the negative of the virtual tail",
        "negative_tails": negative_tails,
        "second_wave_target_tails_at_debt_degrees": second_targets,
        "reserved_second_wave_wall_square": {
            "common_rule": "select one of old arms 6=P0 or 7=P2 and omit the opposite arm; coordinates 4=P1 and 5=hammock anchor are the two Boolean toggles",
            "hilbert_series": "2*x^4*z^4*(1+x)*(1+z)",
            "cells": reserved_square,
        },
        "target_relative_gate_square": {
            "wall_layer": wall_layer,
            "base_vertices": base_vertices,
            "gate_rows": target_gate_rows,
            "incidence_edges": target_incidence_edges,
            "gate_pattern": "the omitted opposite arm forces failure at wall 11 or 10; omitting anchor 5 adds the common wall-9 failure; toggling vertex 4 changes no C1 gate",
            "incidence_complex": "two arm channels tensored with the ordinary signed Boolean square on toggles 4 and 5",
        },
    }


def colored_peeling_audit(
    hom_matrix: list[list[Fraction]],
    old: list[int],
    hammock: list[int],
    waves: list[tuple[int, int]],
) -> dict[str, object]:
    """Telescope the exact unit-row recurrence in old/hammock colors.

    At each stage a hammock sink is preferred; ties use the original vertex
    order.  This is a diagnostic characteristic order, not a universal
    canonical-order assertion.
    """

    x, z = sp.symbols("x z")
    old_set = set(old)
    hammock_set = set(hammock)
    mesh_matrix = inverse(hom_matrix)
    assert mesh_matrix is not None and all(
        entry.denominator == 1 for row in mesh_matrix for entry in row
    )
    vertices = list(range(len(mesh_matrix)))
    q_stage = closure_family(hom_matrix, "Q")
    s_stage = closure_family(hom_matrix, "S")
    full_difference = sp.expand(
        colored_polynomial(q_stage, vertices, old_set, hammock_set)
        - colored_polynomial(s_stage, vertices, old_set, hammock_set)
    )
    prefix_weight = sp.Integer(1)
    telescoped = sp.Integer(0)
    rows: list[dict[str, object]] = []
    weighted_anomalies: list[sp.Expr] = []

    while vertices:
        unit_rows = [
            local
            for local in range(len(vertices))
            if all(
                mesh_matrix[local][column]
                == Fraction(1 if column == local else 0)
                for column in range(len(vertices))
            )
        ]
        assert unit_rows
        sink = next(
            (local for local in unit_rows if vertices[local] in hammock_set),
            unit_rows[0],
        )
        original_sink = vertices[sink]
        weight = z if original_sink in hammock_set else x
        (
            smaller,
            keep,
            q_smaller,
            s_smaller,
            s_c1,
            q_c1c2,
        ) = peeling_frame(mesh_matrix, sink)
        smaller_vertices = [vertices[position] for position in keep]

        def lift(mask: int) -> int:
            return sum(
                1 << keep[local]
                for local in range(len(keep))
                if mask >> local & 1
            )

        assert {
            lift(mask) | (1 << sink) for mask in q_smaller
        } == {mask for mask in q_stage if mask >> sink & 1}
        assert {lift(mask) for mask in q_c1c2} == {
            mask for mask in q_stage if not (mask >> sink & 1)
        }
        assert {
            lift(mask) | (1 << sink) for mask in s_c1
        } == {mask for mask in s_stage if mask >> sink & 1}
        assert {lift(mask) for mask in s_c1} == {
            mask for mask in s_stage if not (mask >> sink & 1)
        }

        stage_difference = sp.expand(
            colored_polynomial(q_stage, vertices, old_set, hammock_set)
            - colored_polynomial(s_stage, vertices, old_set, hammock_set)
        )
        smaller_difference = sp.expand(
            colored_polynomial(q_smaller, smaller_vertices, old_set, hammock_set)
            - colored_polynomial(s_smaller, smaller_vertices, old_set, hammock_set)
        )
        c1_failure = colored_polynomial(
            s_smaller - s_c1, smaller_vertices, old_set, hammock_set
        )
        boundary_difference = sp.expand(
            colored_polynomial(s_c1, smaller_vertices, old_set, hammock_set)
            - colored_polynomial(q_c1c2, smaller_vertices, old_set, hammock_set)
        )
        local_anomaly = sp.expand(weight * c1_failure - boundary_difference)
        assert stage_difference == sp.expand(weight * smaller_difference + local_anomaly)
        weighted_anomaly = sp.expand(prefix_weight * local_anomaly)
        weighted_anomalies.append(weighted_anomaly)
        telescoped = sp.expand(telescoped + weighted_anomaly)

        diagonal_equal = sp.expand(stage_difference.subs(z, x)) == 0
        local_divisible = local_anomaly == 0 or sp.rem(
            sp.Poly(local_anomaly, x, z), sp.Poly(z - x, x, z)
        ) == 0
        local_current = (
            sp.expand(sp.cancel(local_anomaly / (z - x)))
            if local_anomaly
            else sp.Integer(0)
        )
        coefficients = (
            sp.Poly(local_current, x, z).coeffs() if local_current else [0]
        )
        rows.append(
            {
                "vertex": original_sink,
                "color": "hammock" if original_sink in hammock_set else "old",
                "stage_size": len(vertices),
                "available_unit_rows": [vertices[local] for local in unit_rows],
                "stage_diagonal_equal": diagonal_equal,
                "c1_failure_count": len(s_smaller - s_c1),
                "boundary_difference_at_one": int(
                    boundary_difference.subs({x: 1, z: 1})
                ),
                "local_anomaly": str(sp.factor(local_anomaly)),
                "local_divisible_by_z_minus_x": local_divisible,
                "local_current_minimum_coefficient": int(min(coefficients)),
                "local_current_negative_terms": negative_terms(local_current),
            }
        )

        prefix_weight = sp.expand(prefix_weight * weight)
        mesh_matrix = smaller
        vertices = smaller_vertices
        q_stage = q_smaller
        s_stage = s_smaller

    assert sp.expand(telescoped - full_difference) == 0
    wave_rows: list[dict[str, object]] = []
    for start, end in waves:
        wave_anomaly = sp.expand(sum(weighted_anomalies[start : end + 1]))
        wave_current = sp.expand(sp.cancel(wave_anomaly / (z - x)))
        wave_coefficients = (
            sp.Poly(wave_current, x, z).coeffs() if wave_current else [0]
        )
        wave_positive, wave_negative = coefficient_parts(wave_current)
        wave_rows.append(
            {
                "steps": [start, end],
                "vertices": [row["vertex"] for row in rows[start : end + 1]],
                "current": str(sp.factor(wave_current)),
                "minimum_coefficient": int(min(wave_coefficients)),
                "negative_terms": negative_terms(wave_current),
                "positive_part": str(sp.factor(wave_positive)),
                "negative_magnitude": str(sp.factor(wave_negative)),
            }
        )

    total_current = sp.expand(sp.cancel(full_difference / (z - x)))
    return {
        "sink_priority": "hammock unit rows first, then original vertex order",
        "sequence": [row["vertex"] for row in rows],
        "all_stage_diagonals_equal": all(row["stage_diagonal_equal"] for row in rows),
        "all_local_anomalies_divisible": all(
            row["local_divisible_by_z_minus_x"] for row in rows
        ),
        "all_local_currents_nonnegative": all(
            not row["local_current_negative_terms"] for row in rows
        ),
        "local_rows": rows,
        "waves": wave_rows,
        "total_current": str(sp.factor(total_current)),
        "total_current_negative_terms": negative_terms(total_current),
    }


def analyze_control(
    name: str,
    matrix: list[list[Fraction]],
    old: list[int],
    hammock: list[int],
    labels: list[str],
) -> tuple[dict[str, object], set[int], set[int]]:
    old_matrix = block(matrix, old, old)
    q_family = closure_family(matrix, "Q")
    s_family = closure_family(matrix, "S")
    old_q_family = closure_family(old_matrix, "Q")
    old_s_family = closure_family(old_matrix, "S")
    q_polynomial = polynomial(q_family, old, hammock)
    s_polynomial = polynomial(s_family, old, hammock)
    x, z = sp.symbols("x z")
    difference = sp.expand(q_polynomial - s_polynomial)
    quotient = sp.Poly(sp.cancel(difference / (z - x)), x, z)
    tails = tail_differences(q_family, s_family, old, hammock)
    toggle_free = {
        side: [
            vertex
            for vertex in range(len(matrix))
            if all((mask ^ (1 << vertex)) in family for mask in family)
        ]
        for side, family in (("Q", q_family), ("S", s_family))
    }
    total_grade_equal = all(
        sum(mask.bit_count() == grade for mask in q_family)
        == sum(mask.bit_count() == grade for mask in s_family)
        for grade in range(len(matrix) + 1)
    )
    entry = {
        "name": name,
        "labels": labels,
        "old_indices": old,
        "hammock_indices": hammock,
        "full_q_count": len(q_family),
        "full_s_count": len(s_family),
        "old_q_count": len(old_q_family),
        "old_s_count": len(old_s_family),
        "q_polynomial": str(sp.factor(q_polynomial)),
        "s_polynomial": str(sp.factor(s_polynomial)),
        "difference": str(sp.factor(difference)),
        "current": str(sp.factor(quotient.as_expr())),
        "current_term_count": len(quotient.terms()),
        "current_minimum_coefficient": int(min(quotient.coeffs())),
        "total_grade_equal": total_grade_equal,
        "minimum_tail_difference": min(tails.values(), default=0),
        "maximum_tail_difference": max(tails.values(), default=0),
        "tail_differences": tails,
        "toggle_free_coordinates": toggle_free,
        "diagonal_polynomial": str(sp.factor(q_polynomial.subs(z, x))),
    }
    assert difference == sp.expand((z - x) * quotient.as_expr())
    assert total_grade_equal
    assert min(quotient.coeffs()) >= 0
    assert min(tails.values(), default=0) >= 0
    return entry, q_family, s_family


def main() -> None:
    # Inward A3, 0 -> 1 <- 2.  The order is
    # S0,S1,S2,P0,P2,M012; deleting source 0 leaves S1,S2,P2.
    a3_supports = [
        {0},
        {1},
        {2},
        {0, 1},
        {1, 2},
        {0, 1, 2},
    ]
    a3_labels = ["S0", "S1", "S2", "P0", "P2", "M012"]
    a3_matrix = thin_hom_matrix(a3_supports, [(0, 1), (2, 1)])

    # Equioriented A4, 0 -> 1 -> 2 -> 3.  Intervals are lexicographically
    # ordered; deleting source 0 removes exactly the four intervals [0,j].
    intervals = [(left, right) for left in range(4) for right in range(left, 4)]
    a4_supports = [set(range(left, right + 1)) for left, right in intervals]
    a4_labels = [f"[{left},{right}]" for left, right in intervals]
    a4_matrix = thin_hom_matrix(a4_supports, [(0, 1), (1, 2), (2, 3)])
    a4_old = [index for index, (left, _) in enumerate(intervals) if left > 0]
    a4_hammock = [index for index, (left, _) in enumerate(intervals) if left == 0]

    controls: list[dict[str, object]] = []
    a3_entry, _, _ = analyze_control(
        "inward_A3_source_deletion",
        a3_matrix,
        [1, 2, 4],
        [0, 3, 5],
        a3_labels,
    )
    a3_entry["colored_peeling"] = colored_peeling_audit(
        a3_matrix,
        [1, 2, 4],
        [0, 3, 5],
        [(0, 2)],
    )
    assert a3_entry["colored_peeling"]["sequence"] == [0, 2, 5, 3, 4, 1]
    a3_entry["canonical_layer_peeling"] = canonical_layer_wave_audit(
        a3_matrix, [1, 2, 4], [0, 3, 5]
    )
    assert a3_entry["canonical_layer_peeling"]["layers"] == [
        [0, 2],
        [5],
        [3, 4],
        [1],
    ]
    controls.append(a3_entry)

    d4_matrix = inward_d4_hom_matrix()
    d4_entry, d4_q, d4_s = analyze_control(
        "inward_D4_source_deletion",
        d4_matrix,
        [2, 3, 4, 6, 7, 9],
        [0, 1, 5, 8, 10, 11],
        [str(index) for index in range(12)],
    )
    d4_entry["literal_one_swap_graph"] = one_swap_matching(
        d4_q, d4_s, [2, 3, 4, 6, 7, 9], [0, 1, 5, 8, 10, 11]
    )
    d4_entry["colored_peeling"] = colored_peeling_audit(
        d4_matrix,
        [2, 3, 4, 6, 7, 9],
        [0, 1, 5, 8, 10, 11],
        [(0, 3), (4, 7), (8, 11)],
    )
    assert d4_entry["colored_peeling"]["sequence"] == [
        1,
        2,
        3,
        0,
        10,
        11,
        9,
        8,
        5,
        6,
        7,
        4,
    ]
    d4_waves = d4_entry["colored_peeling"]["waves"]
    d4_debt = sp.sympify(d4_waves[0]["negative_magnitude"])
    d4_credit = sp.sympify(d4_waves[1]["positive_part"])
    d4_remainder = sp.expand(d4_credit - d4_debt)
    x, z = sp.symbols("x z")
    assert sp.expand(d4_debt - x**4 * z**4 * (x + 1) * (z + 1)) == 0
    assert all(
        coefficient >= 0
        for coefficient in sp.Poly(d4_remainder, x, z).coeffs()
    )
    d4_entry["colored_peeling"]["wave_compensation"] = {
        "first_wave_negative_magnitude": str(sp.factor(d4_debt)),
        "second_wave_positive_credit": str(sp.factor(d4_credit)),
        "credit_minus_debt": str(sp.factor(d4_remainder)),
        "coefficientwise_absorption": True,
    }
    d4_entry["canonical_layer_peeling"] = canonical_layer_wave_audit(
        d4_matrix,
        [2, 3, 4, 6, 7, 9],
        [0, 1, 5, 8, 10, 11],
    )
    assert d4_entry["canonical_layer_peeling"]["layers"] == [
        [1, 2, 3],
        [0],
        [9, 10, 11],
        [8],
        [5, 6, 7],
        [4],
    ]
    canonical_d4_waves = d4_entry["canonical_layer_peeling"]["waves"]
    canonical_debt = sp.sympify(canonical_d4_waves[0]["negative_magnitude"])
    canonical_credit = sp.sympify(canonical_d4_waves[1]["positive_part"])
    assert sp.expand(canonical_debt - d4_debt) == 0
    assert sp.expand(canonical_credit - d4_credit) == 0
    two_copy_remainder = sp.expand(canonical_credit - 2 * canonical_debt)
    assert all(
        coefficient >= 0
        for coefficient in sp.Poly(two_copy_remainder, x, z).coeffs()
    )
    d4_entry["canonical_layer_peeling"]["two_copy_capacity"] = {
        "debt": str(sp.factor(canonical_debt)),
        "second_wave_credit": str(sp.factor(canonical_credit)),
        "credit_minus_twice_debt": str(sp.factor(two_copy_remainder)),
        "coefficientwise": True,
        "interpretation": "the coefficient two matches the two tau-crossing end-wall arms, but a chain-level labeling remains open",
    }
    d4_entry["first_wave_arm_action"] = d4_first_wave_arm_action_audit(
        d4_matrix,
        [2, 3, 4, 6, 7, 9],
        [0, 1, 5, 8, 10, 11],
    )
    assert all(
        tail["coefficient"] == -1
        for tail in d4_entry["first_wave_arm_action"]["negative_tails"]
    )
    controls.append(d4_entry)

    a4_entry, _, _ = analyze_control(
        "equioriented_A4_source_deletion",
        a4_matrix,
        a4_old,
        a4_hammock,
        a4_labels,
    )
    a4_entry["colored_peeling"] = colored_peeling_audit(
        a4_matrix,
        a4_old,
        a4_hammock,
        [(0, 3)],
    )
    assert a4_entry["colored_peeling"]["sequence"] == list(range(10))
    a4_entry["canonical_layer_peeling"] = canonical_layer_wave_audit(
        a4_matrix, a4_old, a4_hammock
    )
    assert a4_entry["canonical_layer_peeling"]["layers"] == [
        [0],
        [1],
        [2, 4],
        [3, 5],
        [6, 7],
        [8],
        [9],
    ]
    controls.append(a4_entry)

    output = {
        "conventions": {
            "x": "number of selected old indecomposables",
            "z": "number of selected indecomposables in the deleted simple-composition hammock",
            "difference": "F_Q(x,z)-F_S(x,z)=(z-x)C(x,z)",
            "tail": "Q count minus S count at fixed total size and hammock count at least the threshold",
            "closure_test": "exact Hom--Schur principal-pivot criterion",
            "colored_peeling": "for a unit-row sink s, D_K=w_s D_K' + w_s(S'-S'_C1) - (S'_C1-Q'_(C1,C2))",
            "canonical_layer_peeling": "for a full unit-row layer U, Q is the sum over omitted subsets B of U satisfying their C1/C2 gates, while S is prod_(u in U)(1+w_u) times the residual family satisfying every C1 gate",
            "field": "algebraically closed; all three controls are split hereditary",
        },
        "controls": controls,
    }
    DATA_PATH.write_text(json.dumps(output, indent=2) + "\n")

    lines = [
        "# Source-hammock bigraded packet current",
        "",
        "Script: `experiments/op-invariance/source_hammock_bigraded_current.py`",
        "",
        "Command: `uv run python experiments/op-invariance/source_hammock_bigraded_current.py`",
        "",
        "Conventions: `x` counts selected old indecomposables and `z` counts selected indecomposables in the deleted simple-composition hammock. Closure is checked by the exact Hom--Schur criterion over the rationals.",
        "",
    ]
    for entry in controls:
        lines.extend(
            [
                f"## {entry['name']}",
                "",
                f"- old/hammock indices: `{entry['old_indices']}` / `{entry['hammock_indices']}`",
                f"- full Q/S counts: `{entry['full_q_count']}` / `{entry['full_s_count']}`; old Q/S counts: `{entry['old_q_count']}` / `{entry['old_s_count']}`",
                f"- `F_Q-F_S = {entry['difference']}`",
                f"- nonnegative current `C=(F_Q-F_S)/(z-x) = {entry['current']}`",
                f"- current terms/minimum coefficient: `{entry['current_term_count']}` / `{entry['current_minimum_coefficient']}`",
                f"- tail-dominance range: `{entry['minimum_tail_difference']}..{entry['maximum_tail_difference']}`",
                f"- freely toggleable Q/S coordinates: `{entry['toggle_free_coordinates']['Q']}` / `{entry['toggle_free_coordinates']['S']}`",
                f"- diagonal OP polynomial: `{entry['diagonal_polynomial']}`",
                "",
            ]
        )
        if "literal_one_swap_graph" in entry:
            graph = entry["literal_one_swap_graph"]
            lines.extend(
                [
                    "The literal state graph joining identical states or states obtained by replacing one old coordinate by one hammock coordinate does not realize the current:",
                    "",
                    f"- vertices/edges: `{graph['q_vertices']}+{graph['s_vertices']}` / `{graph['edges']}`",
                    f"- isolated Q/S vertices: `{graph['isolated_q']}` / `{graph['isolated_s']}`",
                    f"- maximum matching: `{graph['maximum_matching']}` (perfect: `{graph['perfect']}`)",
                    "",
                ]
            )
        peeling = entry["colored_peeling"]
        negative_steps = [
            index
            for index, row in enumerate(peeling["local_rows"])
            if row["local_current_negative_terms"]
        ]
        lines.extend(
            [
                "The exact K-side unit-row recurrence was also telescoped in old/hammock colors:",
                "",
                f"- hammock-priority sink sequence: `{peeling['sequence']}`",
                f"- all stage diagonals equal / all local anomalies divisible by `z-x`: `{peeling['all_stage_diagonals_equal']}` / `{peeling['all_local_anomalies_divisible']}`",
                f"- steps with a signed (not nonnegative) local current: `{negative_steps}`",
                "- characteristic-wave currents:",
                "",
            ]
        )
        for wave in peeling["waves"]:
            lines.append(
                f"  - steps `{wave['steps']}`, vertices `{wave['vertices']}`: minimum coefficient `{wave['minimum_coefficient']}`, negative terms `{wave['negative_terms']}`"
            )
        if "wave_compensation" in peeling:
            compensation = peeling["wave_compensation"]
            lines.extend(
                [
                    "",
                    "The second characteristic wave absorbs the entire negative part of the first wave coefficientwise:",
                    "",
                    f"- first-wave debt: `{compensation['first_wave_negative_magnitude']}`",
                    f"- second-wave positive credit: `{compensation['second_wave_positive_credit']}`",
                    f"- credit minus debt: `{compensation['credit_minus_debt']}`",
                ]
            )
        lines.append("")
        canonical = entry["canonical_layer_peeling"]
        lines.extend(
            [
                "The same telescope was recomputed by peeling each full unit-row layer at once. This is order-free and retains the Boolean family indexed by the omitted subset of the layer:",
                "",
                f"- canonical simultaneous layers: `{canonical['layers']}`",
                f"- all paired-layer anomalies divisible by `z-x`: `{canonical['all_wave_anomalies_divisible']}`",
                "- canonical paired-layer currents:",
                "",
            ]
        )
        for wave in canonical["waves"]:
            lines.append(
                f"  - layers `{wave['layers']}`, vertices `{wave['vertices']}`: current `{wave['current']}`, minimum coefficient `{wave['minimum_coefficient']}`, negative terms `{wave['negative_terms']}`"
            )
        if "two_copy_capacity" in canonical:
            capacity = canonical["two_copy_capacity"]
            lines.extend(
                [
                    "",
                    "On D4 the canonical second wave contains two full copies of the first-wave debt:",
                    "",
                    f"- debt: `{capacity['debt']}`",
                    f"- second-wave credit: `{capacity['second_wave_credit']}`",
                    f"- credit minus twice the debt: `{capacity['credit_minus_twice_debt']}`",
                    "- the multiplicity two is realized below by the two tau-crossing wall channels at closure-state incidence level; a categorical functorial realization remains open.",
                ]
            )
        if "first_wave_arm_action" in entry:
            arm_action = entry["first_wave_arm_action"]
            lines.extend(
                [
                    "",
                    "Retaining the virtual closure-state masks resolves the first-wave debt under the swap of the two old end walls:",
                    "",
                    f"- the virtual family is arm-invariant: `{arm_action['arm_invariant']}`",
                    "- negative tails `(bidegree: arm-fixed net / moving-orbit net -> debt action)`:",
                    "",
                ]
            )
            for tail in arm_action["negative_tails"]:
                lines.append(
                    f"  - `{tail['current_bidegree']}: {tail['arm_fixed_net']} / {tail['moving_orbit_net']} -> {tail['debt_action']}`"
                )
            reserved = arm_action["reserved_second_wave_wall_square"]
            lines.extend(
                [
                    "",
                    "The two reserved second-wave wall slots are an explicit mask-level Boolean square (both masks have virtual coefficient `+1`):",
                    "",
                ]
            )
            for cell in reserved["cells"]:
                lines.append(
                    f"  - degree `{cell['current_bidegree']}`: masks `{[channel['mask'] for channel in cell['channels']]}`"
                )
            target_gate = arm_action["target_relative_gate_square"]
            lines.extend(
                [
                    "",
                    "Resolving those masks through the wall layer gives the exact relative gate pattern:",
                    "",
                    "- every target mask is Q-only, while its base after deleting wall layer `[9,10,11]` is both Q- and S-admissible;",
                    "- selecting arm `6` forces the opposite-wall `C1` failure at `11`, while selecting arm `7` forces the failure at `10`;",
                    "- omitting anchor `5` adds the common failure at `9`, and toggling `4` changes no `C1` gate;",
                    f"- the two channel squares have `{len(target_gate['incidence_edges'])}` literal inclusion edges under toggles `4,5`.",
                ]
            )
        lines.append("")
    lines.extend(
        [
            "## Scope",
            "",
            "This verifies a packet-current mechanism on two mandatory source-deletion controls and one equioriented A4 regression control. It is not a census and does not prove the universal current, stochastic dominance, or OP. The D4 matching failure rules out interpreting the positive quotient as a literal one-coordinate exchange of closure states. The colored peeling telescope further shows that its first endpoint wave is signed and becomes nonnegative only after the next characteristic wave, so even the first length-two row cannot be isolated from the complete packet totalization. The simultaneous-layer calculation removes the arbitrary internal sink order and exposes an order-free Boolean layer package. On D4 its reserved target channels now have an exact mask-incidence and C1-gate description; realizing the comparison functorially on arbitrary complete tau ladders remains open.",
            "",
        ]
    )
    RESULT_PATH.write_text("\n".join(lines))
    print(f"wrote {DATA_PATH.relative_to(ROOT)}")
    print(f"wrote {RESULT_PATH.relative_to(ROOT)}")
    for entry in controls:
        print(
            entry["name"],
            entry["full_q_count"],
            entry["full_s_count"],
            entry["current_minimum_coefficient"],
        )


if __name__ == "__main__":
    main()
