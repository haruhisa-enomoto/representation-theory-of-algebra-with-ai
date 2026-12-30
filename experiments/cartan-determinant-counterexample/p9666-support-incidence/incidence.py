"""GF(2) P9666 grade screen for the characteristic-free incidence bound."""

from __future__ import annotations

from collections import Counter
from typing import Any, Iterable

import fixture

from lib.cartan_rank_two.symbolic_recurrence import (
    GF2_BOOLEAN_ONE,
    gf2_boolean_coordinate_module_omega2_presentation,
    gf2_boolean_coordinate_rank_blocks,
    gf2_boolean_filtered_quotient_chart,
)


MAX_DEGREE = 9
EXPECTED_OMEGA_GRADES = {
    "vertex_0": {2: 2, 4: 3, 6: 2, 8: 3},
    "vertex_1": {3: 3, 5: 3, 7: 2, 9: 3},
}


def _rank(rows: Iterable[int]) -> int:
    pivots: dict[int, int] = {}
    for original in rows:
        value = original
        while value:
            pivot = value.bit_length() - 1
            previous = pivots.get(pivot)
            if previous is None:
                pivots[pivot] = value
                break
            value ^= previous
    return len(pivots)


def _bit(entry: Any) -> int:
    if not entry:
        return 0
    if entry != GF2_BOOLEAN_ONE:
        raise RuntimeError(
            "the homogeneous chart unexpectedly retained a nonconstant entry"
        )
    return 1


def _profile(
    matrix: list[list[Any]],
    row_grades: list[int],
    column_grades: list[int],
) -> dict[str, Any]:
    if len(matrix) != len(row_grades):
        raise RuntimeError("row-grade count does not match the matrix")
    if matrix and len(matrix[0]) != len(column_grades):
        raise RuntimeError("column-grade count does not match the matrix")
    bad_entries = [
        (row, column, row_grades[row], column_grades[column])
        for row, entries in enumerate(matrix)
        for column, entry in enumerate(entries)
        if _bit(entry) and row_grades[row] != column_grades[column]
    ]
    if bad_entries:
        raise RuntimeError(
            f"the homogeneous matrix is not grade zero: {bad_entries[:8]}"
        )
    ranks: dict[int, int] = {}
    for grade in sorted(set(row_grades) | set(column_grades)):
        rows = [index for index, value in enumerate(row_grades) if value == grade]
        columns = [index for index, value in enumerate(column_grades) if value == grade]
        ranks[grade] = _rank(
            sum(
                _bit(matrix[row][column]) << local_column
                for local_column, column in enumerate(columns)
            )
            for row in rows
        )
    kernel = Counter(row_grades)
    cokernel = Counter(column_grades)
    for grade, value in ranks.items():
        kernel[grade] -= value
        cokernel[grade] -= value
    kernel = +kernel
    cokernel = +cokernel
    return {
        "rank": sum(ranks.values()),
        "kernel_profile": dict(sorted(kernel.items())),
        "cokernel_profile": dict(sorted(cokernel.items())),
    }


def _positive_shift_semigroup(
    primitive_shifts: Iterable[int],
    maximum_shift: int,
) -> tuple[int, ...]:
    primitive = tuple(sorted(set(int(value) for value in primitive_shifts)))
    if not primitive or min(primitive) <= 0:
        raise RuntimeError("a positive tail shift was expected")
    reached = {0}
    for current in range(maximum_shift + 1):
        if current not in reached:
            continue
        for shift in primitive:
            if current + shift <= maximum_shift:
                reached.add(current + shift)
    return tuple(sorted(reached - {0}))


def structural_matching(
    adjacency: list[list[int]],
) -> tuple[int, dict[int, int]]:
    """Return a maximum bipartite matching from left adjacency lists."""

    target_match: dict[int, int] = {}

    def augment(source: int, seen: set[int]) -> bool:
        for target in adjacency[source]:
            if target in seen:
                continue
            seen.add(target)
            previous = target_match.get(target)
            if previous is None or augment(previous, seen):
                target_match[target] = source
                return True
        return False

    rank = sum(augment(source, set()) for source in range(len(adjacency)))
    return rank, target_match


def _grade_matching(
    kernel_profile: dict[int, int],
    cokernel_profile: dict[int, int],
    allowed_shifts: tuple[int, ...],
) -> dict[str, Any]:
    left = [
        grade
        for grade, multiplicity in sorted(kernel_profile.items())
        for _copy in range(multiplicity)
    ]
    right = [
        grade
        for grade, multiplicity in sorted(cokernel_profile.items())
        for _copy in range(multiplicity)
    ]
    allowed = set(allowed_shifts)
    adjacency = [
        [
            target
            for target, target_grade in enumerate(right)
            if target_grade - source_grade in allowed
        ]
        for source_grade in left
    ]
    rank_bound, target_match = structural_matching(adjacency)
    matched_grade_pairs = Counter(
        (left[source], right[target]) for target, source in target_match.items()
    )
    return {
        "rank_upper_bound": rank_bound,
        "matched_grade_pairs": [
            {
                "source_grade": source,
                "target_grade": target,
                "multiplicity": multiplicity,
            }
            for (source, target), multiplicity in sorted(matched_grade_pairs.items())
        ],
    }


def grade_incidence(
    *,
    record: dict[str, Any],
    signature,
    minimal,
    slots,
) -> dict[str, Any]:
    """Compute the actual Claim-60 grade-incidence bounds at tail zero."""

    if len(slots) != int(record["tail_slot_count"]):
        raise RuntimeError("tail-slot count changed")
    observed_relation_counts = [[len(layer[0]), len(layer[1])] for layer in minimal]
    if observed_relation_counts != record["minimal_relation_counts"]:
        raise RuntimeError("minimal-relation counts changed")
    chart = gf2_boolean_filtered_quotient_chart(
        arrow_counts=fixture.ARROWS,
        minimal_relations=minimal,
        slots=slots,
        tail_expressions=((),) * len(slots),
        max_degree=MAX_DEGREE,
    )
    if len(chart.basis) != 36:
        raise RuntimeError("the homogeneous P9666 quotient dimension changed")
    coordinate = gf2_boolean_coordinate_module_omega2_presentation(
        chart=chart,
        minimal_relations=minimal,
        forward_arrow_scalars=(0, 1),
        backward_arrow_scalars=(0, 0, 0, 0),
    )
    omega2 = coordinate.omega2_arrow_matrices
    blocks = gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=omega2[(0, coordinate.normalized_forward_arrow_index)],
        kernel_forward_arrows=tuple(
            omega2[(0, index)] for index in coordinate.kernel_forward_arrow_indices
        ),
        backward_arrows=tuple(omega2[(1, index)] for index in range(fixture.ARROWS[1])),
    )

    prefixes = dict(coordinate.generator_prefixes_by_source_start)
    by_endpoint = {
        endpoint: tuple(
            basis_entry
            for basis_entry in chart.basis
            if (basis_entry[0] + basis_entry[1]) % 2 == endpoint
        )
        for endpoint in (0, 1)
    }
    source_grades = {
        endpoint: tuple(
            len(prefixes[start]) + degree
            for start, degree, _word in by_endpoint[endpoint]
        )
        for endpoint in (0, 1)
    }
    omega_grades: dict[int, list[int]] = {}
    for endpoint in (0, 1):
        grades = source_grades[endpoint]
        kernel = coordinate.kernels[endpoint]
        omega_grades[endpoint] = [grades[index] for index in kernel.free_columns]
        for row, free_column in zip(
            kernel.rows,
            kernel.free_columns,
            strict=True,
        ):
            row_grade = grades[free_column]
            if any(
                entry and grades[column] != row_grade
                for column, entry in enumerate(row)
            ):
                raise RuntimeError("a homogeneous Omega^2 basis row mixes grades")

    g0 = omega_grades[0]
    g1 = omega_grades[1]
    omega_profiles = {
        "vertex_0": dict(sorted(Counter(g0).items())),
        "vertex_1": dict(sorted(Counter(g1).items())),
    }
    if omega_profiles != EXPECTED_OMEGA_GRADES:
        raise RuntimeError("the common P9666 Omega^2 grading changed")

    c_rows = list(g0)
    c_columns = [grade - 1 for grade in g1] + [
        grade - 2 for _arrow in range(fixture.ARROWS[1]) for grade in g0
    ]
    d_rows = list(g0) + [
        grade + 1 for _arrow in range(fixture.ARROWS[1]) for grade in g1
    ]
    d_columns = [grade - 1 for grade in g1]
    t_rows = c_rows + d_rows
    t_columns = c_columns + d_columns
    profiles = {
        "C": _profile(blocks.C, c_rows, c_columns),
        "D": _profile(blocks.D, d_rows, d_columns),
        "T": _profile(blocks.T, t_rows, t_columns),
    }
    expected = record["coordinate_rank_formula"]
    for name, key in (
        ("C", "rank_A"),
        ("D", "rank_B"),
        ("T", "rank_block"),
    ):
        if profiles[name]["rank"] != int(expected[key]):
            raise RuntimeError(f"homogeneous {name} rank changed")

    primitive_shifts = tuple(
        sorted({slot.target_degree - slot.degree for slot in slots})
    )
    all_grades = c_rows + c_columns + d_rows + d_columns
    allowed_shifts = _positive_shift_semigroup(
        primitive_shifts,
        max(all_grades) - min(all_grades),
    )
    if primitive_shifts != (2, 4, 6) or allowed_shifts != (2, 4, 6, 8, 10):
        raise RuntimeError("the P9666 positive tail-shift semigroup changed")
    for name in ("C", "D"):
        profiles[name]["incidence_matching"] = _grade_matching(
            profiles[name]["kernel_profile"],
            profiles[name]["cokernel_profile"],
            allowed_shifts,
        )
    homogeneous_excess = (
        profiles["T"]["rank"] - profiles["C"]["rank"] - profiles["D"]["rank"]
    )
    if homogeneous_excess != fixture.homogeneous_excess(record):
        raise RuntimeError("the homogeneous excess changed")
    c_cap = profiles["C"]["incidence_matching"]["rank_upper_bound"]
    d_cap = profiles["D"]["incidence_matching"]["rank_upper_bound"]
    return {
        "quotient_dimension": len(chart.basis),
        "presentation": {
            **coordinate.audit.to_dict(),
            "generator_prefixes": [
                list(prefix)
                for _start, prefix in coordinate.generator_prefixes_by_source_start
            ],
            "quadratic_generator_word": list(
                coordinate.quadratic_complement.complement_word
            ),
        },
        "primitive_tail_shifts": list(primitive_shifts),
        "allowed_positive_shift_semigroup": list(allowed_shifts),
        "omega2_grade_profiles": omega_profiles,
        "blocks": profiles,
        "homogeneous_excess": homogeneous_excess,
        "support_rank_caps": {"C": c_cap, "D": d_cap},
        "support_only_pairing_rank_lower_bound": (homogeneous_excess - c_cap - d_cap),
        "closes_from_support_alone": (homogeneous_excess - c_cap - d_cap >= 1),
    }
