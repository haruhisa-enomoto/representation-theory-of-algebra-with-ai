#!/usr/bin/env python3
"""Linear profile-flatness gate for the D31 independent-outer tail box.

This verifier treats quadratic relations with quartic tails and minimal
cubic relations with quintic tails.  Every linear
dependency among the degree-three leading generators must therefore have
zero induced quintic class.  Pairing with H_5 gives the complete linear
obstruction system for retaining the prescribed layers through H_5.
Admissibility of the untruncated path-algebra quotient is a separate check.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from dataclasses import asdict
from pathlib import Path
from typing import Sequence


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteTailSlot,
    bipartite_words,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_complement_basis,
    gf2_filtered_ideal_basis,
    gf2_filtered_quotient_dimension,
    gf2_minimal_bipartite_relation_layers,
    gf2_nullspace,
    gf2_span,
)


ARROWS = (2, 4)
EXPECTED_DIMENSION = 31
MAX_DEGREE = 5


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def multiply_right(bits: int, start: int, degree: int, arrow: int) -> int:
    old_words = bipartite_words(ARROWS, start, degree)
    new_words = bipartite_words(ARROWS, start, degree + 1)
    lookup = {word: index for index, word in enumerate(new_words)}
    answer = 0
    for index, word in enumerate(old_words):
        if bits >> index & 1:
            answer ^= 1 << lookup[(*word, arrow)]
    return answer


def multiply_left(bits: int, start: int, degree: int, arrow: int) -> int:
    new_start = 1 - start
    old_words = bipartite_words(ARROWS, start, degree)
    new_words = bipartite_words(ARROWS, new_start, degree + 1)
    lookup = {word: index for index, word in enumerate(new_words)}
    answer = 0
    for index, word in enumerate(old_words):
        if bits >> index & 1:
            answer ^= 1 << lookup[(arrow, *word)]
    return answer


def dependency_basis(
    columns: Sequence[int],
    ambient_dimension: int,
) -> tuple[int, ...]:
    """Kernel of the map whose listed vectors are its columns."""

    equations = tuple(
        sum(
            ((column >> coordinate) & 1) << index
            for index, column in enumerate(columns)
        )
        for coordinate in range(ambient_dimension)
    )
    return gf2_nullspace(equations, len(columns))


def quadratic_product_tail_forms(
    slots: Sequence[GF2BipartiteTailSlot],
    *,
    relation_start: int,
    relation_index: int,
    side: str,
    arrow: int,
    quotient_dual: Sequence[int],
) -> tuple[int, ...]:
    """Linear forms for the H5 coordinates of one quadratic-tail product."""

    forms = [0] * len(quotient_dual)
    for slot_index, slot in enumerate(slots):
        if (
            slot.degree != 2
            or slot.start != relation_start
            or slot.relation_index != relation_index
        ):
            continue
        if side == "right":
            product = multiply_right(
                slot.target_representative,
                relation_start,
                4,
                arrow,
            )
        elif side == "left":
            product = multiply_left(
                slot.target_representative,
                relation_start,
                4,
                arrow,
            )
        else:
            raise ValueError("side must be left or right")
        for coordinate, covector in enumerate(quotient_dual):
            if dot(covector, product):
                forms[coordinate] ^= 1 << slot_index
    return tuple(forms)


def cubic_tail_forms(
    slots: Sequence[GF2BipartiteTailSlot],
    *,
    relation_start: int,
    relation_index: int,
    quotient_dual: Sequence[int],
) -> tuple[int, ...]:
    """Linear forms for the H5 coordinates of one cubic tail."""

    forms = [0] * len(quotient_dual)
    for slot_index, slot in enumerate(slots):
        if (
            slot.degree != 3
            or slot.start != relation_start
            or slot.relation_index != relation_index
        ):
            continue
        for coordinate, covector in enumerate(quotient_dual):
            if dot(covector, slot.target_representative):
                forms[coordinate] ^= 1 << slot_index
    return tuple(forms)


def obstruction_equations(
    signature: tuple,
    minimal: tuple,
    slots: tuple[GF2BipartiteTailSlot, ...],
) -> tuple[int, ...]:
    """Return the complete degree-3-to-degree-5 PBW obstruction rows."""

    equations = []
    for target_start in (0, 1):
        quotient_dual = signature[4][target_start]
        leading_columns = []
        tail_forms = []

        source_start = target_start
        for relation_index, relation in enumerate(minimal[1][source_start]):
            for arrow in range(ARROWS[source_start]):
                leading_columns.append(
                    multiply_right(relation, source_start, 2, arrow)
                )
                tail_forms.append(
                    quadratic_product_tail_forms(
                        slots,
                        relation_start=source_start,
                        relation_index=relation_index,
                        side="right",
                        arrow=arrow,
                        quotient_dual=quotient_dual,
                    )
                )

        source_start = 1 - target_start
        for relation_index, relation in enumerate(minimal[1][source_start]):
            for arrow in range(ARROWS[target_start]):
                leading_columns.append(
                    multiply_left(relation, source_start, 2, arrow)
                )
                tail_forms.append(
                    quadratic_product_tail_forms(
                        slots,
                        relation_start=source_start,
                        relation_index=relation_index,
                        side="left",
                        arrow=arrow,
                        quotient_dual=quotient_dual,
                    )
                )

        for relation_index, relation in enumerate(minimal[2][target_start]):
            leading_columns.append(relation)
            tail_forms.append(
                cubic_tail_forms(
                    slots,
                    relation_start=target_start,
                    relation_index=relation_index,
                    quotient_dual=quotient_dual,
                )
            )

        ambient_dimension = len(bipartite_words(ARROWS, target_start, 3))
        expected_ideal_dimension = ambient_dimension - len(
            signature[2][target_start]
        )
        if len(gf2_canonical_basis(leading_columns)) != expected_ideal_dimension:
            raise RuntimeError("degree-three leading span disagrees with H3")
        dependencies = dependency_basis(leading_columns, ambient_dimension)
        for dependency in dependencies:
            for quotient_coordinate in range(len(quotient_dual)):
                equation = 0
                for index, forms in enumerate(tail_forms):
                    if dependency >> index & 1:
                        equation ^= forms[quotient_coordinate]
                if equation:
                    equations.append(equation)
    return gf2_canonical_basis(equations)


def deserialize_signature(row: dict) -> tuple:
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in row["signature"]
    )


def exact_profile_dimension(
    minimal: tuple,
    slots: tuple[GF2BipartiteTailSlot, ...],
    tail_bits: int,
) -> int:
    ideal = gf2_filtered_ideal_basis(
        minimal,
        slots,
        tail_bits,
        ARROWS,
        max_degree=MAX_DEGREE,
    )
    return gf2_filtered_quotient_dimension(
        ideal,
        ARROWS,
        max_degree=MAX_DEGREE,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument(
        "--verify-basis-vectors",
        action="store_true",
        help="cross-check the maintained filtered ideal on a spanning sample",
    )
    parser.add_argument(
        "--verify-all-gauge-classes",
        action="store_true",
        help="cross-check every admissible representative modulo arrow gauge",
    )
    args = parser.parse_args()
    started = time.perf_counter()
    source = json.loads(args.homogeneous.read_text(encoding="utf-8"))

    rows = []
    equation_rank_distribution = Counter()
    quotient_dimension_distribution = Counter()
    total_classes = 0
    total_raw_admissible = 0
    verification_distribution = Counter()
    for flag in source["homogeneous_flags"]:
        signature = deserialize_signature(flag)
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = gf2_bipartite_tail_slots(
            signature,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        if len(slots) != 18:
            raise RuntimeError("the independent box did not have 18 tail bits")
        equations = obstruction_equations(signature, minimal, slots)
        admissible_basis = gf2_nullspace(equations, len(slots))
        gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
            signature,
            ARROWS,
            slots,
        )
        if len(gauge_basis) != 6:
            raise RuntimeError("the independent box gauge rank changed")
        if any(
            dot(equation, gauge)
            for equation in equations
            for gauge in gauge_basis
        ):
            raise RuntimeError("the arrow-lift gauge violates PBW admissibility")
        quotient_basis = gf2_complement_basis(admissible_basis, gauge_basis)
        equation_rank_distribution[len(equations)] += 1
        quotient_dimension_distribution[len(quotient_basis)] += 1
        class_count = 1 << len(quotient_basis)
        raw_admissible_count = 1 << len(admissible_basis)
        total_classes += class_count
        total_raw_admissible += raw_admissible_count

        verification_tails: tuple[int, ...] = ()
        if args.verify_all_gauge_classes:
            verification_tails = tuple(sorted(gf2_span(quotient_basis)))
            for tail_bits in verification_tails:
                dimension = exact_profile_dimension(minimal, slots, tail_bits)
                verification_distribution[dimension] += 1
                if dimension != EXPECTED_DIMENSION:
                    raise RuntimeError(
                        "an admissible gauge class lost the target profile"
                    )
        elif args.verify_basis_vectors:
            admissible_span = sorted(gf2_span(admissible_basis))
            verification_tails = tuple(
                dict.fromkeys(
                    (
                        0,
                        *admissible_basis,
                        admissible_span[-1],
                    )
                )
            )
            for tail_bits in verification_tails:
                dimension = exact_profile_dimension(minimal, slots, tail_bits)
                verification_distribution[dimension] += 1
                if dimension != EXPECTED_DIMENSION:
                    raise RuntimeError(
                        "an admissible spanning sample lost the target profile"
                    )
        should_verify = (
            args.verify_basis_vectors or args.verify_all_gauge_classes
        )
        if should_verify and equations:
            invalid_tail = 1 << (equations[0].bit_length() - 1)
            if not dot(equations[0], invalid_tail):
                raise RuntimeError("failed to construct an invalid witness")
            dimension = exact_profile_dimension(
                minimal,
                slots,
                invalid_tail,
            )
            verification_distribution[dimension] += 1
            if dimension >= EXPECTED_DIMENSION:
                raise RuntimeError(
                    "a PBW-obstructed sample did not collapse the profile"
                )

        rows.append(
            {
                "flag_index": flag["flag_index"],
                "tail_slots": [asdict(slot) for slot in slots],
                "minimal_relation_dimensions": [
                    [len(layer[0]), len(layer[1])] for layer in minimal
                ],
                "obstruction_equations": list(equations),
                "obstruction_rank": len(equations),
                "admissible_basis": list(admissible_basis),
                "admissible_dimension": len(admissible_basis),
                "raw_admissible_tail_count": raw_admissible_count,
                "gauge_basis": list(gauge_basis),
                "gauge_rank": len(gauge_basis),
                "admissible_mod_gauge_basis": list(quotient_basis),
                "admissible_mod_gauge_dimension": len(quotient_basis),
                "admissible_gauge_class_count": class_count,
                "maintained_ideal_verification_tail_count": len(
                    verification_tails
                ),
            }
        )

    result = {
        "schema": "rank2-d31-profile-c-independent-tail-validity-v1",
        "status": "verified-computationally",
        "scope": (
            "D31 profile-C independent-outer homogeneous GF(2) flags; "
            "quadratic-to-quartic and cubic-to-quintic tails"
        ),
        "criterion": (
            "all dependencies among degree-three leading generators have "
            "zero induced H5 class; this is the complete triangular PBW "
            "condition for the prescribed profile through its terminal H5"
        ),
        "qualification": (
            "this linear condition alone does not prove that the untruncated "
            "path-algebra quotient is admissible; use the separate QPA "
            "structural check on the surviving finite set"
        ),
        "homogeneous_flag_count": len(rows),
        "equation_rank_distribution": {
            str(key): value
            for key, value in sorted(equation_rank_distribution.items())
        },
        "admissible_mod_gauge_dimension_distribution": {
            str(key): value
            for key, value in sorted(quotient_dimension_distribution.items())
        },
        "total_admissible_gauge_class_count_before_stabilizers": total_classes,
        "total_raw_admissible_tail_count_over_flag_representatives": (
            total_raw_admissible
        ),
        "maintained_ideal_verification_dimension_distribution": {
            str(key): value
            for key, value in sorted(verification_distribution.items())
        },
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
    }
    expected_summary = {
        "homogeneous_flag_count": 19,
        "equation_rank_distribution": {"7": 2, "10": 17},
        "admissible_mod_gauge_dimension_distribution": {"2": 17, "5": 2},
        "total_admissible_gauge_class_count_before_stabilizers": 132,
        "total_raw_admissible_tail_count_over_flag_representatives": 8_448,
    }
    if any(result[key] != value for key, value in expected_summary.items()):
        raise RuntimeError("the exact independent-outer tail census changed")
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                key: result[key]
                for key in (
                    "homogeneous_flag_count",
                    "equation_rank_distribution",
                    "admissible_mod_gauge_dimension_distribution",
                    "total_admissible_gauge_class_count_before_stabilizers",
                    "total_raw_admissible_tail_count_over_flag_representatives",
                    "maintained_ideal_verification_dimension_distribution",
                    "runtime_seconds",
                )
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
