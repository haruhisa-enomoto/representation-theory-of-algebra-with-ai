#!/usr/bin/env python3
"""Verify the GF(2) trivial-Kronecker Auslander-completion obstruction.

The fixed negative core is

    T(kK_2) plus the inflated H-projective P1 plus a regular brick X.

It has endomorphism Cartan determinant -1.  The experiment checks every
subset of the canonical H, DH, first-syzygy, and first-cosyzygy completion
pool, then computes bounded simple resolutions for every subset that retains
determinant -1.  It separately verifies the Coelho--Platzeck generator and
the same generator enlarged by X.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.bounded_global_dimension_qpa import bounded_right_global_dimension  # noqa: E402


def determinant(matrix: list[list[int]]) -> int:
    """Return the exact determinant using fraction-free elimination."""

    work = [row[:] for row in matrix]
    size = len(work)
    sign = 1
    previous = 1
    for pivot_index in range(size - 1):
        if work[pivot_index][pivot_index] == 0:
            swap = next(
                (
                    row
                    for row in range(pivot_index + 1, size)
                    if work[row][pivot_index] != 0
                ),
                None,
            )
            if swap is None:
                return 0
            work[pivot_index], work[swap] = work[swap], work[pivot_index]
            sign *= -1
        pivot = work[pivot_index][pivot_index]
        for row in range(pivot_index + 1, size):
            for column in range(pivot_index + 1, size):
                work[row][column] = (
                    work[row][column] * pivot
                    - work[row][pivot_index] * work[pivot_index][column]
                ) // previous
        previous = pivot
    return sign * work[-1][-1]


def build_trivial_kronecker():
    """Build T(kK_2) with right-module path convention."""

    field = qpa.Field.prime(2)
    arrows = []
    for index in range(2):
        arrows.extend(
            [
                ("v1", "v2", f"a{index}"),
                ("v2", "v1", f"c{index}"),
            ]
        )
    parent = qpa.PathAlgebra(field, qpa.Quiver(["v1", "v2"], arrows))
    forward = [parent.generator(f"a{index}") for index in range(2)]
    reverse = [parent.generator(f"c{index}") for index in range(2)]
    relations = [
        forward[0] * reverse[1],
        forward[1] * reverse[0],
        reverse[0] * forward[1],
        reverse[1] * forward[0],
        forward[1] * reverse[1] - forward[0] * reverse[0],
        reverse[1] * forward[1] - reverse[0] * forward[0],
    ]
    quotient = parent.quotient(relations)
    if quotient.dimension() != "8":
        raise RuntimeError(f"unexpected host dimension {quotient.dimension()}")
    return quotient, qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def module_data(quotient, algebra):
    """Return the negative core and its canonical one-step completion pool."""

    field = qpa.Field.prime(2)
    zero = field.element(0, 1)
    one = field.element(1, 1)

    def zero_matrix(rows: int, columns: int):
        return [[zero for _ in range(columns)] for _ in range(rows)]

    def inflated(dimensions: list[int], forward_matrices):
        actions = []
        if dimensions[0] and dimensions[1]:
            for index in range(2):
                actions.append((f"a{index}", forward_matrices[index]))
                actions.append(
                    (f"c{index}", zero_matrix(dimensions[1], dimensions[0]))
                )
        return algebra.right_module_over_path_algebra_with_dimensions(
            dimensions, actions
        )

    p1 = inflated(
        [1, 2],
        [[[one if column == arrow else zero for column in range(2)]] for arrow in range(2)],
    )
    p2 = inflated([0, 1], [zero_matrix(0, 1) for _ in range(2)])
    i1 = inflated([1, 0], [zero_matrix(1, 0) for _ in range(2)])
    i2 = inflated(
        [2, 1],
        [[[one if row == arrow else zero] for row in range(2)] for arrow in range(2)],
    )
    brick = inflated([1, 1], [[[one]], [[zero]]])
    projectives = list(quotient.indecomposable_projectives())
    core = [("T1", projectives[0]), ("T2", projectives[1]), ("P1", p1), ("X", brick)]
    extras = []

    def isomorphic(left, right) -> bool:
        return left.dimension_vector == right.dimension_vector and left.isomorphic_to(right)

    def append(label: str, module) -> None:
        if module.is_zero:
            return
        if any(isomorphic(module, existing) for _, existing in [*core, *extras]):
            return
        if not module.is_indecomposable:
            for index, summand in enumerate(module.decompose()):
                append(f"{label}[{index}]", summand)
            return
        extras.append((label, module))

    for label, module in [("P2", p2), ("I1", i1), ("I2", i2)]:
        append(label, module)
    for label, module in [("P1", p1), ("P2", p2), ("I1", i1), ("I2", i2), ("X", brick)]:
        append(f"Omega({label})", module.first_syzygy())
        append(f"coOmega({label})", module.injective_envelope().cokernel())
    return core, extras


def hom_matrix(modules) -> list[list[int]]:
    return [
        [len(source.hom_basis_to(target) or []) for target in modules]
        for source in modules
    ]


def endomorphism_check(modules, *, bound: int) -> dict[str, object]:
    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(modules, 16)
    result: dict[str, object] = {
        "relations_may_be_incomplete": converted.relations_may_be_incomplete,
        "endomorphism_dimension": int(converted.quotient_algebra.dimension()),
    }
    if converted.relations_may_be_incomplete:
        return result
    decision = bounded_right_global_dimension(converted.quotient_algebra, bound=bound)
    result.update(
        {
            "global_dimension_status": decision.status,
            "global_dimension": decision.global_dimension,
            "checked_simple_count": decision.checked_simple_count,
            "witness_simple_index": (
                None if decision.witness is None else decision.witness.simple_index
            ),
            "witness_omega_degree": (
                None if decision.witness is None else decision.witness.omega_degree
            ),
            "witness_omega_dimension_vector": (
                None
                if decision.witness is None
                else list(decision.witness.omega_dimension_vector)
            ),
        }
    )
    if decision.status == "exceeds_bound" and decision.witness is not None:
        simple = converted.quotient_algebra.simple_modules()[decision.witness.simple_index]
        omega5 = simple.nth_syzygy(5)
        omega9 = simple.nth_syzygy(9)
        four_copies = qpa.MatrixModule.direct_sum([omega5, omega5, omega5, omega5])
        recurrence = (
            omega9.dimension_vector == four_copies.dimension_vector
            and omega9.isomorphic_to(four_copies)
        )
        result.update(
            {
                "omega5_dimension_vector": list(omega5.dimension_vector),
                "omega9_dimension_vector": list(omega9.dimension_vector),
                "omega9_is_four_copies_of_omega5": recurrence,
                "infinite_projective_dimension_certified": recurrence,
            }
        )
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--resolution-bound", type=int, default=8)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    quotient, algebra = build_trivial_kronecker()
    core, extras = module_data(quotient, algebra)
    combined = [*core, *extras]
    all_modules = [module for _, module in combined]
    all_hom = hom_matrix(all_modules)
    core_size = len(core)
    distribution: dict[str, int] = {}
    negative_hits = []

    for subset_size in range(len(extras) + 1):
        for selection in itertools.combinations(range(len(extras)), subset_size):
            indices = [*range(core_size), *(core_size + index for index in selection)]
            matrix = [[all_hom[row][column] for column in indices] for row in indices]
            det = determinant(matrix)
            distribution[str(det)] = distribution.get(str(det), 0) + 1
            if det != -1:
                continue
            labels = [label for label, _ in core] + [extras[index][0] for index in selection]
            modules = [module for _, module in core] + [extras[index][1] for index in selection]
            row = {
                "labels": labels,
                "hom_matrix": matrix,
                "determinant": det,
                **endomorphism_check(modules, bound=args.resolution_bound),
            }
            negative_hits.append(row)
            print("NEGATIVE " + json.dumps(row, sort_keys=True), flush=True)

    named = {label: module for label, module in combined}
    canonical_rows = []
    for label, labels in [
        (
            "coelho_platzeck_generator",
            ["T1", "T2", "P1", "P2", "I1", "I2", "coOmega(P1)", "coOmega(P2)"],
        ),
        (
            "coelho_platzeck_generator_plus_X",
            ["T1", "T2", "P1", "P2", "I1", "I2", "coOmega(P1)", "coOmega(P2)", "X"],
        ),
    ]:
        modules = [named[name] for name in labels]
        matrix = hom_matrix(modules)
        row = {
            "label": label,
            "labels": labels,
            "hom_matrix": matrix,
            "determinant": determinant(matrix),
            **endomorphism_check(modules, bound=args.resolution_bound),
        }
        canonical_rows.append(row)
        print("CANONICAL " + json.dumps(row, sort_keys=True), flush=True)

    result = {
        "backend": "qpa Python binding (source-faithful Rust QPA port; package version not exposed)",
        "field": "GF(2)",
        "module_side": "right",
        "host": "trivial extension of the two-arrow Kronecker path algebra",
        "host_dimension": 8,
        "presentation": {
            "arrows": ["a0:1->2", "a1:1->2", "c0:2->1", "c1:2->1"],
            "relations": [
                "a0*c1=0",
                "a1*c0=0",
                "c0*a1=0",
                "c1*a0=0",
                "a1*c1=a0*c0",
                "c1*a1=c0*a0",
            ],
        },
        "negative_core": [(label, list(module.dimension_vector)) for label, module in core],
        "completion_pool": [(label, list(module.dimension_vector)) for label, module in extras],
        "subset_count": 2 ** len(extras),
        "determinant_distribution": distribution,
        "negative_hits": negative_hits,
        "canonical_checks": canonical_rows,
        "resolution_bound": args.resolution_bound,
    }
    print("RESULT " + json.dumps(result, sort_keys=True), flush=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
