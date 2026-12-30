#!/usr/bin/env python3
"""Exact fixed-anchor GF(4) nonsplit-pencil tail probe.

Work in the tight rank-two-small-tail branch of

    G=(8,6), Aker=(7,5),

and fix the large graded quadratic dual

    Qw = <c*a*, d*b*+e*f*, e*b*+w*d*f*+e*f*>,

where w is GAP/QPA's Conway generator of GF(4), w^2+w+1=0.  The transverse
pencil has determinant s^2+s*t+w*t^2, irreducible over GF(4).

The program enumerates all 4^6-1 nonzero filtered tail vectors, computes
their exact fixed-Qw orbits under the corrected normalized affine gauge,
applies existing structural routes, and optionally sends every retained
orbit representative to the source-faithful QPA Python binding.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import grading_certificate  # noqa: E402
from lib.syzygy_cycles_qpa import bounded_simple_syzygy_screen  # noqa: E402

WIDTH = 9
ORDER = 4
X_NAMES = ("a", "b", "f")
Y_NAMES = ("c", "d", "e")
ZERO = (0,) * WIDTH


# GF(4) elements are two-bit polynomial-basis coefficients a+b*w, with
# w^2=w+1 for the Conway polynomial x^2+x+1.
def fadd(left: int, right: int) -> int:
    return left ^ right


def fmul(left: int, right: int) -> int:
    a = left & 1
    b = (left >> 1) & 1
    c = right & 1
    d = (right >> 1) & 1
    constant = (a & c) ^ (b & d)
    linear = (a & d) ^ (b & c) ^ (b & d)
    return constant | (linear << 1)


def finv(value: int) -> int:
    if value == 0:
        raise ZeroDivisionError("zero has no inverse")
    return {1: 1, 2: 3, 3: 2}[value]


def fpow(value: int, exponent: int) -> int:
    if exponent < 0:
        value = finv(value)
        exponent = -exponent
    answer = 1
    while exponent:
        if exponent & 1:
            answer = fmul(answer, value)
        value = fmul(value, value)
        exponent >>= 1
    return answer


assert fmul(2, 2) == 3
assert fmul(2, 3) == 1
assert fadd(fadd(fmul(2, 2), 2), 1) == 0


def unit(index: int) -> tuple[int, ...]:
    return tuple(1 if position == index else 0 for position in range(WIDTH))


def vadd(left, right):
    return tuple(fadd(a, b) for a, b in zip(left, right, strict=True))


def vscale(scalar: int, vector):
    return tuple(fmul(scalar, value) for value in vector)


def dot(left, right) -> int:
    answer = 0
    for a, b in zip(left, right, strict=True):
        answer = fadd(answer, fmul(a, b))
    return answer


def rref(rows, *, width: int = WIDTH):
    matrix = [[value for value in row] for row in rows if any(value for value in row)]
    pivot_row = 0
    for column in range(width):
        pivot = next(
            (row for row in range(pivot_row, len(matrix)) if matrix[row][column]),
            None,
        )
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        inverse = finv(matrix[pivot_row][column])
        matrix[pivot_row] = [fmul(inverse, value) for value in matrix[pivot_row]]
        for row in range(len(matrix)):
            if row == pivot_row:
                continue
            coefficient = matrix[row][column]
            if coefficient:
                matrix[row] = [
                    fadd(left, fmul(coefficient, right))
                    for left, right in zip(matrix[row], matrix[pivot_row], strict=True)
                ]
        pivot_row += 1
        if pivot_row == len(matrix):
            break
    return tuple(tuple(row) for row in matrix[:pivot_row])


def nullspace(rows, *, width: int = WIDTH):
    reduced = rref(rows, width=width)
    pivots = [
        next(index for index, value in enumerate(row) if value) for row in reduced
    ]
    free = [index for index in range(width) if index not in pivots]
    basis = []
    for free_column in free:
        vector = [0] * width
        vector[free_column] = 1
        for row, pivot in reversed(list(zip(reduced, pivots, strict=True))):
            vector[pivot] = row[free_column]
        basis.append(tuple(vector))
    return tuple(basis)


def canonical_coset(vector, subspace):
    answer = list(vector)
    for row in rref(subspace):
        pivot = next(index for index, value in enumerate(row) if value)
        coefficient = answer[pivot]
        if coefficient:
            answer = [
                fadd(left, fmul(coefficient, right))
                for left, right in zip(answer, row, strict=True)
            ]
    return tuple(answer)


B = unit(0)
C_RANK_TWO = tuple(1 if position in (4, 8) else 0 for position in range(WIDTH))
Z = unit(0)
TRANSVERSE_IDENTITY = vadd(unit(4), unit(8))
TRANSVERSE_J = vadd(vadd(unit(7), vscale(2, unit(5))), unit(8))
QW = rref((Z, TRANSVERSE_IDENTITY, TRANSVERSE_J))


def determinant_2(columns) -> int:
    return fadd(
        fmul(columns[0][0], columns[1][1]),
        fmul(columns[1][0], columns[0][1]),
    )


def gl2_columns():
    vectors = tuple(
        vector for vector in itertools.product(range(ORDER), repeat=2) if any(vector)
    )
    return tuple(
        (left, right)
        for left in vectors
        for right in vectors
        if determinant_2((left, right))
    )


GL2 = gl2_columns()
assert len(GL2) == (ORDER**2 - 1) * (ORDER**2 - ORDER) == 180


def inverse_transpose_columns(core):
    a, c = core[0]
    b, d = core[1]
    inverse_determinant = finv(fadd(fmul(a, d), fmul(b, c)))
    return (
        (
            fmul(inverse_determinant, d),
            fmul(inverse_determinant, b),
        ),
        (
            fmul(inverse_determinant, c),
            fmul(inverse_determinant, a),
        ),
    )


def bilinear_value(form, left, right) -> int:
    answer = 0
    for i in range(3):
        for j in range(3):
            answer = fadd(
                answer,
                fmul(fmul(left[i], form[3 * i + j]), right[j]),
            )
    return answer


def transform_form(form, left_columns, right_columns):
    return tuple(
        bilinear_value(form, left_columns[i], right_columns[j])
        for i in range(3)
        for j in range(3)
    )


def induced_large_tail(x_change, y_change):
    transformed_c = transform_form(C_RANK_TWO, x_change, y_change)
    answer = [0] * WIDTH
    # Minus equals plus in characteristic two.
    for small_position, large_position in (
        (3, 1),
        (6, 2),
        (1, 3),
        (2, 6),
    ):
        answer[large_position] = transformed_c[small_position]
    return tuple(answer)


def normalized_change(core, leading_x, x_translation, y_translation):
    y_core = inverse_transpose_columns(core)
    leading_y = finv(leading_x)
    x_change = (
        (leading_x, x_translation[0], x_translation[1]),
        (0, core[0][0], core[0][1]),
        (0, core[1][0], core[1][1]),
    )
    y_change = (
        (leading_y, y_translation[0], y_translation[1]),
        (0, y_core[0][0], y_core[0][1]),
        (0, y_core[1][0], y_core[1][1]),
    )
    assert transform_form(B, x_change, y_change) == B
    transformed_c = transform_form(C_RANK_TWO, x_change, y_change)
    assert (
        tuple(
            transformed_c[position] if position in (4, 5, 7, 8) else 0
            for position in range(WIDTH)
        )
        == C_RANK_TWO
    )
    return x_change, y_change


def fixed_q_stabilizer():
    """Enumerate the exact stabilizer inside the full normalized group.

    Translations do not alter the transverse pencil.  We first retain only
    core changes normalizing that pencil, then inspect all 4^4 translations.
    This is an exact enumeration of the 138,240-element normalized group,
    with the impossible core blocks skipped before the translation loop.
    """

    core_candidates = []
    zero_translation = (0, 0)
    for core in GL2:
        for leading_x in range(1, ORDER):
            x_change, y_change = normalized_change(
                core,
                leading_x,
                zero_translation,
                zero_translation,
            )
            transformed_q = rref(
                transform_form(form, y_change, x_change) for form in QW
            )
            # At zero translation this is equivalent to normalization of the
            # transverse pencil, because QW has no row/column graph blocks.
            if transformed_q == QW:
                core_candidates.append((core, leading_x))

    stabilizer = []
    translations_checked = 0
    for core, leading_x in core_candidates:
        for x_translation in itertools.product(range(ORDER), repeat=2):
            for y_translation in itertools.product(range(ORDER), repeat=2):
                translations_checked += 1
                x_change, y_change = normalized_change(
                    core,
                    leading_x,
                    x_translation,
                    y_translation,
                )
                transformed_q = rref(
                    transform_form(form, y_change, x_change) for form in QW
                )
                if transformed_q != QW:
                    continue
                stabilizer.append(
                    (
                        x_change,
                        y_change,
                        induced_large_tail(x_change, y_change),
                    )
                )

    broad_size = (ORDER - 1) * ORDER**4 * len(GL2)
    assert broad_size == 138240
    return {
        "broad_group_size": broad_size,
        "core_leading_candidates": len(core_candidates),
        "translation_combinations_checked": translations_checked,
        "stabilizer": tuple(stabilizer),
    }


def all_tail_cosets():
    pivot_columns = {
        next(index for index, value in enumerate(row) if value) for row in QW
    }
    free = tuple(index for index in range(WIDTH) if index not in pivot_columns)
    answer = []
    for coefficients in itertools.product(range(ORDER), repeat=len(free)):
        vector = [0] * WIDTH
        for index, value in zip(free, coefficients, strict=True):
            vector[index] = value
        answer.append(tuple(vector))
    return tuple(answer)


def act_tail(tail, group_element):
    x_change, y_change, correction = group_element
    transformed = transform_form(tail, y_change, x_change)
    return canonical_coset(vadd(transformed, correction), QW)


def no_common_factor_radicals(forms) -> bool:
    nonzero_vectors = tuple(
        vector for vector in itertools.product(range(ORDER), repeat=3) if any(vector)
    )
    common_left = any(
        all(
            all(
                sum_field(fmul(left[i], form[3 * i + j]) for i in range(3)) == 0
                for j in range(3)
            )
            for form in forms
        )
        for left in nonzero_vectors
    )
    common_right = any(
        all(
            all(
                sum_field(fmul(form[3 * i + j], right[j]) for j in range(3)) == 0
                for i in range(3)
            )
            for form in forms
        )
        for right in nonzero_vectors
    )
    return not common_left and not common_right


def sum_field(values) -> int:
    answer = 0
    for value in values:
        answer = fadd(answer, value)
    return answer


def enumerate_tail_orbits():
    started = time.monotonic()
    group_data = fixed_q_stabilizer()
    stabilizer = group_data.pop("stabilizer")
    fibers = all_tail_cosets()
    assert len(fibers) == ORDER**6 == 4096
    fiber_set = set(fibers)

    # Validate that every computed affine action is a fiber permutation.
    for element in stabilizer:
        assert {act_tail(tail, element) for tail in fibers} == fiber_set

    full_orbits = []
    remaining = set(fibers)
    while remaining:
        seed = min(remaining)
        orbit = tuple(sorted({act_tail(seed, element) for element in stabilizer}))
        assert len(stabilizer) % len(orbit) == 0
        orbit_set = set(orbit)
        for tail in orbit:
            assert {act_tail(tail, element) for element in stabilizer} == orbit_set
        full_orbits.append(orbit)
        remaining.difference_update(orbit)

    top_safe = {}
    for tail in fibers:
        actual_dual = QW if tail == ZERO else rref((*QW, tail))
        top_safe[tail] = no_common_factor_radicals(actual_dual)

    records = []
    for orbit_index, orbit in enumerate(full_orbits):
        scoped = tuple(tail for tail in orbit if tail != ZERO and top_safe[tail])
        if not scoped:
            continue
        zero_reachable = ZERO in orbit
        top_hit = any(not top_safe[tail] for tail in orbit)
        route = (
            "equivalent_exact_top_test_hit"
            if top_hit
            else ("coupled_gauge_zero_tail_reachable" if zero_reachable else "none")
        )
        records.append(
            {
                "orbit_index": orbit_index,
                "representative": list(min(scoped)),
                "full_orbit_size": len(orbit),
                "top_safe_nonzero_points": len(scoped),
                "zero_tail_reachable": zero_reachable,
                "top_test_hit_reachable": top_hit,
                "structural_route": route,
            }
        )

    return {
        **group_data,
        "fixed_QW_stabilizer_size": len(stabilizer),
        "fixed_QW_distinct_affine_corrections": len(
            {element[2] for element in stabilizer}
        ),
        "fixed_QW_nonzero_correction_elements": sum(
            element[2] != ZERO for element in stabilizer
        ),
        "fiber_size": len(fibers),
        "nonzero_tail_vectors": len(fibers) - 1,
        "top_safe_nonzero_tail_vectors": sum(
            tail != ZERO and top_safe[tail] for tail in fibers
        ),
        "full_affine_fiber_orbits": len(full_orbits),
        "scoped_orbit_count": len(records),
        "unrouted_orbit_count": sum(
            record["structural_route"] == "none" for record in records
        ),
        "structural_route_counts": dict(
            sorted(Counter(r["structural_route"] for r in records).items())
        ),
        "scoped_orbit_records": records,
        "enumeration_seconds": time.monotonic() - started,
    }


FIELD4 = qpa.Field.extension(2, 2)
assert FIELD4.conway_polynomial == [1, 1, 1]
QPA_SCALARS = tuple(
    FIELD4.element_from_coefficients([value & 1, (value >> 1) & 1])
    for value in range(ORDER)
)
assert FIELD4.primitive_element() == QPA_SCALARS[2]


def path_element(generators, word):
    answer = generators[word[0]]
    for arrow in word[1:]:
        answer = answer * generators[arrow]
    return answer


def relation_from_form(generators, form, *, orientation: str):
    answer = None
    for left in range(3):
        for right in range(3):
            coefficient = form[3 * left + right]
            if coefficient == 0:
                continue
            word = (
                (X_NAMES[left], Y_NAMES[right])
                if orientation == "xy"
                else (Y_NAMES[left], X_NAMES[right])
            )
            term = path_element(generators, word).scale_left(QPA_SCALARS[coefficient])
            answer = term if answer is None else answer + term
    if answer is None:
        raise ValueError("zero relation")
    return answer


def normalized_tail_relation(graded_kernel, functional):
    vector = next(
        candidate for candidate in graded_kernel if dot(functional, candidate)
    )
    return vscale(finv(dot(functional, vector)), vector)


def build_quotient(tail):
    if tail == ZERO:
        raise ValueError("the both-tail probe requires a nonzero tail")
    parent = qpa.PathAlgebra(
        FIELD4,
        qpa.Quiver(
            ["v0", "v1"],
            [("v0", "v1", name) for name in X_NAMES]
            + [("v1", "v0", name) for name in Y_NAMES],
        ),
    )
    generators = {name: parent.generator(name) for name in X_NAMES + Y_NAMES}
    a, b, f = (generators[name] for name in X_NAMES)
    c, d, e = (generators[name] for name in Y_NAMES)

    small_graded_kernel = nullspace((B,))
    small_actual_kernel = nullspace((B, C_RANK_TWO))
    large_graded_kernel = nullspace(QW)
    large_actual_kernel = nullspace((*QW, tail))
    assert (
        len(small_graded_kernel),
        len(small_actual_kernel),
        len(large_graded_kernel),
        len(large_actual_kernel),
    ) == (8, 7, 6, 5)

    small_tail_relation = normalized_tail_relation(small_graded_kernel, C_RANK_TWO)
    large_tail_relation = normalized_tail_relation(large_graded_kernel, tail)

    relations = [
        relation_from_form(generators, form, orientation="xy")
        for form in small_actual_kernel
    ]
    relations.append(
        relation_from_form(generators, small_tail_relation, orientation="xy")
        + a * c * a * c
    )
    relations.extend(
        relation_from_form(generators, form, orientation="yx")
        for form in large_actual_kernel
    )
    relations.append(
        relation_from_form(generators, large_tail_relation, orientation="yx")
        + c * a * c * a
    )

    relations.extend(
        x * y * x_prime
        for x_index, x in enumerate((a, b, f))
        for y_index, y in enumerate((c, d, e))
        for next_index, x_prime in enumerate((a, b, f))
        if (x_index, y_index, next_index) != (0, 0, 0)
    )
    relations.extend(
        y * x * y_prime
        for y_index, y in enumerate((c, d, e))
        for x_index, x in enumerate((a, b, f))
        for next_index, y_prime in enumerate((c, d, e))
        if (y_index, x_index, next_index) != (0, 0, 0)
    )
    relations.extend((a * c * a * c * a, c * a * c * a * c))
    return parent.quotient(relations)


def qpa_record(
    orbit_record,
    *,
    max_depth: int,
    source_dimension_cap: int,
    target_dimension_cap: int,
):
    started = time.monotonic()
    tail = tuple(orbit_record["representative"])
    quotient = build_quotient(tail)
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    validation = {
        "dimension": int(quotient.dimension()),
        "loewy_length": int(quotient.loewy_length),
        "is_admissible": bool(quotient.is_admissible),
        "cartan_matrix": algebra.cartan_matrix(),
    }
    assert validation == {
        "dimension": 16,
        "loewy_length": 5,
        "is_admissible": True,
        "cartan_matrix": [[3, 4], [4, 5]],
    }

    reduced = quotient.groebner_basis.completely_reduced_basis()
    grading = grading_certificate(reduced, X_NAMES + Y_NAMES).to_dict()
    screen = bounded_simple_syzygy_screen(
        quotient,
        max_depth=max_depth,
        source_dimension_cap=source_dimension_cap,
        target_dimension_cap=target_dimension_cap,
    )

    if grading["category"] == "positive_weight":
        outcome = "infinite_gldim_positive_grading_certificate"
    elif grading["category"] == "saorin_guard_only":
        outcome = "infinite_gldim_saorin_guard_certificate"
    elif screen["status"] == "recurrence_certified":
        outcome = "infinite_gldim_recurrence_certified"
    elif screen["status"] == "both_simples_terminated":
        outcome = "finite_gldim_candidate_terminating_resolutions"
    else:
        outcome = "bounded_unresolved"

    return {
        "orbit_index": orbit_record["orbit_index"],
        "tail": list(tail),
        "validation": validation,
        "grading": {
            "category": grading["category"],
            "positive_integral_weight": grading["positive_integral_weight"],
            "saorin_guard_sequence": grading["saorin_guard_sequence"],
        },
        "simple_screen": screen,
        "outcome": outcome,
        "elapsed_seconds": time.monotonic() - started,
    }


def select_records(
    enumeration,
    limit: int | None,
    start_orbit: int = 1,
):
    records = [
        record
        for record in enumeration["scoped_orbit_records"]
        if record["structural_route"] == "none" and record["orbit_index"] >= start_orbit
    ]
    return records if limit is None else records[:limit]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument(
        "--limit-orbits",
        type=int,
        help="omit to screen every unrouted orbit; use 0 for enumeration only",
    )
    parser.add_argument(
        "--start-orbit",
        default=1,
        type=int,
        help="first one-based scoped orbit index to screen",
    )
    parser.add_argument("--max-depth", default=4, type=int)
    parser.add_argument("--source-dimension-cap", default=8, type=int)
    parser.add_argument("--target-dimension-cap", default=128, type=int)
    args = parser.parse_args()

    started = time.monotonic()
    enumeration = enumerate_tail_orbits()
    selected = select_records(
        enumeration,
        args.limit_orbits,
        args.start_orbit,
    )
    qpa_records = []
    for index, orbit_record in enumerate(selected):
        record = qpa_record(
            orbit_record,
            max_depth=args.max_depth,
            source_dimension_cap=args.source_dimension_cap,
            target_dimension_cap=args.target_dimension_cap,
        )
        qpa_records.append(record)
        print(
            json.dumps(
                {
                    "completed": index + 1,
                    "selected": len(selected),
                    "orbit_index": record["orbit_index"],
                    "outcome": record["outcome"],
                    "elapsed_seconds": record["elapsed_seconds"],
                },
                sort_keys=True,
            ),
            flush=True,
        )

    records_by_index = {
        record["orbit_index"]: record for record in enumeration["scoped_orbit_records"]
    }
    outcome_counts = Counter(record["outcome"] for record in qpa_records)
    weighted_outcomes = {
        outcome: sum(
            records_by_index[record["orbit_index"]]["top_safe_nonzero_points"]
            for record in qpa_records
            if record["outcome"] == outcome
        )
        for outcome in outcome_counts
    }
    terminated_traces = [
        {
            "orbit_index": record["orbit_index"],
            "simple_index": trace["simple_index"],
            "trace": trace,
        }
        for record in qpa_records
        for trace in record["simple_screen"]["traces"]
        if trace["status"] == "terminated"
    ]
    output = {
        "metadata": {
            "scope": (
                "exact fixed-Qw GF(4) all-tail slice in tight "
                "G=(8,6), Aker=(7,5), with structural routing and "
                "depth-four QPA screens of the selected affine-gauge orbits"
            ),
            "field": "GF(4)",
            "field_model": ("QPA Conway GF(2^2), polynomial basis 1,w with w^2+w+1=0"),
            "engine": f"qpa-rust Python binding {version('qpa-rust')}",
            "module_side": "right modules",
            "path_convention": "paths multiply left-to-right",
            "QW_basis_polynomial_coefficients": [
                [[value & 1, (value >> 1) & 1] for value in row] for row in QW
            ],
            "transverse_pencil": (
                "span(I,J), J=[[0,w],[1,1]], "
                "det(sI+tJ)=s^2+s*t+w*t^2 irreducible over GF(4)"
            ),
            "non_descent": (
                "the pencil determinant is irreducible over GF(4); a "
                "GF(2)-defined binary quadratic splits after base change "
                "to GF(4), so this pencil does not descend to GF(2)"
            ),
            "tail_parameter": (
                "all nonzero vectors d mod QW in a six-dimensional "
                "GF(4) quotient; scalar multiples are not identified "
                "a priori"
            ),
            "gauge": (
                "full normalized 138240-element GF(4) group with "
                "reciprocal distinguished-arrow scalings and the corrected "
                "affine repurification cocycle, restricted to Stab(QW)"
            ),
            "simple_screen_source": (
                "lib.syzygy_cycles_qpa.bounded_simple_syzygy_screen"
            ),
            "max_syzygy_depth": args.max_depth,
            "source_dimension_cap": args.source_dimension_cap,
            "target_dimension_cap": args.target_dimension_cap,
            "command": " ".join(sys.argv),
        },
        "enumeration": enumeration,
        "selected_orbit_count": len(selected),
        "selected_orbit_indices": [record["orbit_index"] for record in selected],
        "qpa_records": qpa_records,
        "qpa_outcome_counts": dict(sorted(outcome_counts.items())),
        "qpa_outcome_tail_vector_counts": dict(sorted(weighted_outcomes.items())),
        "effective_simple_screen_status_counts": dict(
            sorted(
                Counter(
                    record["simple_screen"]["status"] for record in qpa_records
                ).items()
            )
        ),
        "terminated_simple_trace_count": len(terminated_traces),
        "terminated_simple_traces": terminated_traces,
        "finite_global_dimension_candidate_orbits": [
            record["orbit_index"]
            for record in qpa_records
            if record["outcome"] == "finite_gldim_candidate_terminating_resolutions"
        ],
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
