#!/usr/bin/env python3
"""Full filtered stabilizer quotient for the PBW-flat D31 profile-C box.

The essential point is that a homogeneous arrow change can move the chosen
minimal cubic complement by products of quadratic relations.  Those products
carry quintic terms coming from the quadratic-to-quartic tails.  Consequently
the filtered action is not the block-diagonal action on the chosen quadratic
and cubic relation complements.

This verifier transports the filtered quadratic relations, forms all
one-arrow products together with the filtered cubic relations, and solves for
the fixed minimal leading bases.  The resulting action contains the required
quadratic-tail-to-cubic-tail cross term.
"""

from __future__ import annotations

import argparse
import collections
import json
import resource
import sys
import time
from pathlib import Path
from typing import Sequence


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
    and (candidate / "lib/cartan_rank_two").is_dir()
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    bipartite_words,
    gf2_apply_linear_map,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_dual_action_to_primal_columns,
    gf2_filtered_ideal_basis,
    gf2_filtered_tail_targets,
    gf2_image_basis,
    gf2_minimal_bipartite_relation_layers,
)


ARROWS = (2, 4)
CONTEXT = GF2BipartiteCubicLineContext(ARROWS)
MAX_DEGREE = 5

Basis = tuple[int, ...]
Layer = tuple[Basis, Basis]
Signature = tuple[Layer, ...]
Columns = tuple[int, ...]


def peak_rss_mib() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def deserialize_signature(row: dict) -> Signature:
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in row["signature"]
    )


def coordinate_solver(columns: Sequence[int]):
    """Return coordinates in an independent binary column basis."""

    pivots: dict[int, tuple[int, int]] = {}
    for index, original in enumerate(columns):
        value = int(original)
        coordinates = 1 << index
        for pivot in sorted(pivots, reverse=True):
            if value >> pivot & 1:
                pivot_value, pivot_coordinates = pivots[pivot]
                value ^= pivot_value
                coordinates ^= pivot_coordinates
        if not value:
            raise ValueError("coordinate columns are linearly dependent")
        pivots[value.bit_length() - 1] = (value, coordinates)

    def solve(original: int) -> int:
        value = int(original)
        coordinates = 0
        for pivot in sorted(pivots, reverse=True):
            if value >> pivot & 1:
                pivot_value, pivot_coordinates = pivots[pivot]
                value ^= pivot_value
                coordinates ^= pivot_coordinates
        if value:
            raise ValueError("vector is outside the declared column span")
        return coordinates

    return solve


def spanning_solver(columns: Sequence[int]):
    """Solve in a possibly dependent binary spanning family."""

    pivots: dict[int, tuple[int, int]] = {}
    for index, original in enumerate(columns):
        value = int(original)
        coordinates = 1 << index
        for pivot in sorted(pivots, reverse=True):
            if value >> pivot & 1:
                pivot_value, pivot_coordinates = pivots[pivot]
                value ^= pivot_value
                coordinates ^= pivot_coordinates
        if value:
            pivots[value.bit_length() - 1] = (value, coordinates)

    def solve(original: int) -> int:
        value = int(original)
        coordinates = 0
        for pivot in sorted(pivots, reverse=True):
            if value >> pivot & 1:
                pivot_value, pivot_coordinates = pivots[pivot]
                value ^= pivot_value
                coordinates ^= pivot_coordinates
        if value:
            raise ValueError("vector is outside the declared span")
        return coordinates

    return solve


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


def tail_coordinate_lookup(slots) -> dict[tuple[int, int, int, int], int]:
    return {
        (
            slot.degree,
            slot.start,
            slot.relation_index,
            slot.target_index,
        ): slot_index
        for slot_index, slot in enumerate(slots)
    }


def transformed_filtered_tail(
    *,
    signature: Signature,
    minimal: Sequence[Layer],
    slots,
    tail_bits: int,
    dual_x: Columns,
    dual_y: Columns,
) -> int:
    """Transport one tail, including forced-cubic quintic corrections."""

    primal_x = gf2_dual_action_to_primal_columns(dual_x)
    primal_y = gf2_dual_action_to_primal_columns(dual_y)
    targets = gf2_filtered_tail_targets(slots, tail_bits)
    slot_index = tail_coordinate_lookup(slots)

    # First transform every filtered quadratic relation.
    transformed_quadratics: dict[tuple[int, int], tuple[int, int]] = {}
    for start in (0, 1):
        leading_action = CONTEXT.action_columns(
            primal_x,
            primal_y,
            start,
            2,
        )
        target_action = CONTEXT.action_columns(
            primal_x,
            primal_y,
            start,
            4,
        )
        for relation_index, relation in enumerate(minimal[1][start]):
            leading = gf2_apply_linear_map(leading_action, relation)
            target = targets.get((2, start, relation_index), 0)
            transformed_target = gf2_apply_linear_map(target_action, target)
            transformed_quadratics[(start, relation_index)] = (
                leading,
                transformed_target,
            )

    answer = 0

    # Normalize the quadratic leading basis and record its quartic quotient
    # coordinates.
    for start in (0, 1):
        transformed = tuple(
            transformed_quadratics[(start, relation_index)]
            for relation_index in range(len(minimal[1][start]))
        )
        leading_columns = tuple(leading for leading, _tail in transformed)
        solve = coordinate_solver(leading_columns)
        quotient_dual = signature[3][start]
        for output_relation_index, output_relation in enumerate(
            minimal[1][start]
        ):
            coefficients = solve(output_relation)
            output_target = 0
            for input_relation_index, (_leading, target) in enumerate(
                transformed
            ):
                if coefficients >> input_relation_index & 1:
                    output_target ^= target
            for target_index, covector in enumerate(quotient_dual):
                if dot(covector, output_target):
                    answer |= 1 << slot_index[
                        (
                            2,
                            start,
                            output_relation_index,
                            target_index,
                        )
                    ]

    # At degree three, include all one-arrow products of the transformed
    # filtered quadratics.  Their quintic components are exactly the cross
    # terms missed by a block-diagonal relation-complement action.
    for target_start in (0, 1):
        leading_columns = []
        quintic_columns = []

        source_start = target_start
        for relation_index in range(len(minimal[1][source_start])):
            leading, quartic = transformed_quadratics[
                (source_start, relation_index)
            ]
            for arrow in range(ARROWS[source_start]):
                leading_columns.append(
                    multiply_right(leading, source_start, 2, arrow)
                )
                quintic_columns.append(
                    multiply_right(quartic, source_start, 4, arrow)
                )

        source_start = 1 - target_start
        for relation_index in range(len(minimal[1][source_start])):
            leading, quartic = transformed_quadratics[
                (source_start, relation_index)
            ]
            for arrow in range(ARROWS[target_start]):
                leading_columns.append(
                    multiply_left(leading, source_start, 2, arrow)
                )
                quintic_columns.append(
                    multiply_left(quartic, source_start, 4, arrow)
                )

        cubic_leading_action = CONTEXT.action_columns(
            primal_x,
            primal_y,
            target_start,
            3,
        )
        quintic_target_action = CONTEXT.action_columns(
            primal_x,
            primal_y,
            target_start,
            5,
        )
        for relation_index, relation in enumerate(minimal[2][target_start]):
            leading_columns.append(
                gf2_apply_linear_map(cubic_leading_action, relation)
            )
            target = targets.get((3, target_start, relation_index), 0)
            quintic_columns.append(
                gf2_apply_linear_map(quintic_target_action, target)
            )

        if len(gf2_canonical_basis(leading_columns)) != (
            len(bipartite_words(ARROWS, target_start, 3))
            - len(signature[2][target_start])
        ):
            raise RuntimeError("transformed cubic ideal has the wrong rank")
        solve = spanning_solver(leading_columns)
        quotient_dual = signature[4][target_start]
        for output_relation_index, output_relation in enumerate(
            minimal[2][target_start]
        ):
            coefficients = solve(output_relation)
            output_target = 0
            for input_index, target in enumerate(quintic_columns):
                if coefficients >> input_index & 1:
                    output_target ^= target
            for target_index, covector in enumerate(quotient_dual):
                if dot(covector, output_target):
                    answer |= 1 << slot_index[
                        (
                            3,
                            target_start,
                            output_relation_index,
                            target_index,
                        )
                    ]
    return answer


def transform_signature(
    signature: Signature,
    dual_x: Columns,
    dual_y: Columns,
) -> Signature:
    return tuple(
        (
            gf2_image_basis(
                CONTEXT.action_columns(dual_x, dual_y, 0, degree),
                layer[0],
            ),
            gf2_image_basis(
                CONTEXT.action_columns(dual_x, dual_y, 1, degree),
                layer[1],
            ),
        )
        for degree, layer in enumerate(signature, start=1)
    )


def compose_columns(left: Sequence[int], right: Sequence[int]) -> Columns:
    """Columns for ``left`` after ``right``."""

    return tuple(gf2_apply_linear_map(left, column) for column in right)


def check_action_group(actions: Sequence[Columns], dimension: int) -> dict:
    distinct = set(actions)
    identity = tuple(1 << index for index in range(dimension))
    if identity not in distinct:
        raise RuntimeError("quotient action does not contain the identity")
    for left in distinct:
        for right in distinct:
            if compose_columns(left, right) not in distinct:
                raise RuntimeError("distinct quotient actions are not a group")
    return {
        "element_count_with_kernel": len(actions),
        "distinct_action_count": len(distinct),
        "action_kernel_order": len(actions) // len(distinct),
    }


def ideal_basis(
    minimal: Sequence[Layer],
    slots,
    tail_bits: int,
) -> Basis:
    return gf2_filtered_ideal_basis(
        minimal,
        slots,
        tail_bits,
        ARROWS,
        max_degree=MAX_DEGREE,
    )


def truncated_block_offsets() -> dict[tuple[int, int], tuple[int, int]]:
    offsets = {}
    cursor = 0
    for degree in range(2, MAX_DEGREE + 1):
        for start in (0, 1):
            width = len(bipartite_words(ARROWS, start, degree))
            offsets[(degree, start)] = (cursor, width)
            cursor += width
    return offsets


def transform_truncated_polynomial(
    polynomial: int,
    dual_x: Columns,
    dual_y: Columns,
) -> int:
    """Apply the homogeneous primal arrow change through path degree five."""

    primal_x = gf2_dual_action_to_primal_columns(dual_x)
    primal_y = gf2_dual_action_to_primal_columns(dual_y)
    answer = 0
    for (degree, start), (offset, width) in truncated_block_offsets().items():
        bits = (polynomial >> offset) & ((1 << width) - 1)
        if not bits:
            continue
        action = CONTEXT.action_columns(
            primal_x,
            primal_y,
            start,
            degree,
        )
        answer ^= gf2_apply_linear_map(action, bits) << offset
    return answer


def analyze_flag(flag: dict, validity: dict, *, ideal_audit: bool) -> dict:
    started = time.monotonic()
    signature = deserialize_signature(flag)
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = gf2_bipartite_tail_slots(
        signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    gauge = tuple(validity["gauge_basis"])
    quotient = tuple(validity["admissible_mod_gauge_basis"])
    admissible = tuple(validity["admissible_basis"])
    if gf2_bipartite_arrow_lift_gauge_basis(
        signature,
        ARROWS,
        slots,
    ) != gauge:
        raise RuntimeError("reconstructed arrow gauge changed")
    combined = (*gauge, *quotient)
    if (
        len(gf2_canonical_basis(combined)) != len(admissible)
        or gf2_canonical_basis(combined) != gf2_canonical_basis(admissible)
    ):
        raise RuntimeError("gauge and quotient do not split PBW-flat tails")
    solve_admissible = coordinate_solver(combined)
    gauge_rank = len(gauge)
    quotient_dimension = len(quotient)

    quotient_actions = []
    cross_term_ranks = collections.Counter()
    identity_dual = (
        tuple(1 << index for index in range(ARROWS[0])),
        tuple(1 << index for index in range(ARROWS[1])),
    )
    identity_images = None
    for element in flag["graded_stabilizer_elements"]:
        dual_x = tuple(element["x_columns"])
        dual_y = tuple(element["y_columns"])
        if transform_signature(signature, dual_x, dual_y) != signature:
            raise RuntimeError("declared graded stabilizer moves the signature")

        images = tuple(
            transformed_filtered_tail(
                signature=signature,
                minimal=minimal,
                slots=slots,
                tail_bits=basis_vector,
                dual_x=dual_x,
                dual_y=dual_y,
            )
            for basis_vector in combined
        )
        coordinates = tuple(solve_admissible(image) for image in images)
        if any(coordinate >> gauge_rank for coordinate in coordinates[:gauge_rank]):
            raise RuntimeError("filtered stabilizer does not normalize arrow gauge")
        quotient_action = tuple(
            coordinate >> gauge_rank
            for coordinate in coordinates[gauge_rank:]
        )
        if len(gf2_canonical_basis(quotient_action)) != quotient_dimension:
            raise RuntimeError("PBW tail quotient action is singular")
        quotient_actions.append(quotient_action)

        # The cross term is the cubic-tail part of images of tail vectors
        # supported only in the fourteen quadratic slots.
        quadratic_basis = tuple(
            vector & ((1 << 14) - 1)
            for vector in combined
            if vector & ~((1 << 14) - 1) == 0
        )
        cross_images = tuple(
            transformed_filtered_tail(
                signature=signature,
                minimal=minimal,
                slots=slots,
                tail_bits=vector,
                dual_x=dual_x,
                dual_y=dual_y,
            )
            >> 14
            for vector in quadratic_basis
        )
        cross_term_ranks[len(gf2_canonical_basis(cross_images))] += 1

        if (dual_x, dual_y) == identity_dual:
            identity_images = images

    if identity_images != combined:
        raise RuntimeError("identity filtered action is not the identity")
    action_group = check_action_group(quotient_actions, quotient_dimension)

    remaining = set(range(1 << quotient_dimension))
    orbit_rows = []
    orbit_sizes = collections.Counter()
    fixing_orders = collections.Counter()
    while remaining:
        seed = min(remaining)
        orbit = {
            gf2_apply_linear_map(action, seed)
            for action in quotient_actions
        }
        fixing = sum(
            gf2_apply_linear_map(action, seed) == seed
            for action in quotient_actions
        )
        if len(orbit) * fixing != len(quotient_actions):
            raise RuntimeError("PBW tail orbit-stabilizer check failed")
        orbit_sizes[len(orbit)] += 1
        fixing_orders[fixing] += 1
        orbit_rows.append(
            {
                "tail_orbit_index": len(orbit_rows) + 1,
                "canonical_quotient_coordinates": seed,
                "canonical_tail_bits": gf2_apply_linear_map(quotient, seed),
                "gauge_coset_orbit_size": len(orbit),
                "tail_coset_stabilizer_order": fixing,
                "constituent_quotient_coordinates": sorted(orbit),
            }
        )
        remaining.difference_update(orbit)
    if sum(size * count for size, count in orbit_sizes.items()) != (
        1 << quotient_dimension
    ):
        raise RuntimeError("PBW tail quotient orbit coverage failed")

    ideal_audit_rows = []
    if ideal_audit:
        audit_elements = [
            flag["graded_stabilizer_elements"][0],
            flag["graded_stabilizer_elements"][-1],
        ]
        audit_tails = tuple(
            dict.fromkeys(
                (
                    0,
                    *quotient,
                    gf2_apply_linear_map(
                        quotient,
                        (1 << quotient_dimension) - 1,
                    ),
                )
            )
        )
        for element in audit_elements:
            dual_x = tuple(element["x_columns"])
            dual_y = tuple(element["y_columns"])
            for tail_bits in audit_tails:
                transformed = transformed_filtered_tail(
                    signature=signature,
                    minimal=minimal,
                    slots=slots,
                    tail_bits=tail_bits,
                    dual_x=dual_x,
                    dual_y=dual_y,
                )
                source_ideal = ideal_basis(minimal, slots, tail_bits)
                transported_ideal = gf2_canonical_basis(
                    transform_truncated_polynomial(
                        polynomial,
                        dual_x,
                        dual_y,
                    )
                    for polynomial in source_ideal
                )
                target_ideal = ideal_basis(minimal, slots, transformed)
                source_rank = len(source_ideal)
                target_rank = len(target_ideal)
                if source_rank != target_rank or source_rank != 553:
                    raise RuntimeError("ideal audit lost the D31 PBW rank")
                if transported_ideal != target_ideal:
                    raise RuntimeError(
                        "normalized tail action disagrees with exact ideal transport"
                    )
                ideal_audit_rows.append(
                    {
                        "source_tail_bits": tail_bits,
                        "transformed_tail_bits": transformed,
                        "ideal_rank": source_rank,
                        "transported_ideal_equal": True,
                    }
                )

    return {
        "flag_index": flag["flag_index"],
        "graded_stabilizer_order": len(quotient_actions),
        "pbw_admissible_dimension": len(admissible),
        "arrow_gauge_rank": gauge_rank,
        "pbw_mod_gauge_dimension": quotient_dimension,
        "pbw_gauge_class_count_before_stabilizer": 1 << quotient_dimension,
        "filtered_action": {
            **action_group,
            "cross_term_rank_distribution": dict(
                sorted(cross_term_ranks.items())
            ),
        },
        "true_filtered_tail_orbit_count": len(orbit_rows),
        "gauge_coset_orbit_size_distribution": dict(sorted(orbit_sizes.items())),
        "tail_coset_stabilizer_order_distribution": dict(
            sorted(fixing_orders.items())
        ),
        "tail_orbits": orbit_rows,
        "ideal_rank_audit": ideal_audit_rows,
        "elapsed_seconds": time.monotonic() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--validity", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--ideal-audit", action="store_true")
    args = parser.parse_args()
    started = time.monotonic()

    homogeneous = json.loads(args.homogeneous.read_text(encoding="utf-8"))
    validity = json.loads(args.validity.read_text(encoding="utf-8"))
    validity_by_flag = {
        row["flag_index"]: row for row in validity["rows"]
    }
    rows = []
    for ordinal, flag in enumerate(homogeneous["homogeneous_flags"], start=1):
        print(
            f"filtered stabilizer {ordinal}/"
            f"{len(homogeneous['homogeneous_flags'])}...",
            file=sys.stderr,
            flush=True,
        )
        rows.append(
            analyze_flag(
                flag,
                validity_by_flag[flag["flag_index"]],
                ideal_audit=args.ideal_audit,
            )
        )

    aggregate = {
        "homogeneous_flag_orbit_count": len(rows),
        "pbw_gauge_class_count_before_stabilizers": sum(
            row["pbw_gauge_class_count_before_stabilizer"] for row in rows
        ),
        "true_filtered_presentation_orbit_count": sum(
            row["true_filtered_tail_orbit_count"] for row in rows
        ),
        "true_filtered_orbits_by_pbw_quotient_dimension": dict(
            sorted(
                (
                    str(dimension),
                    sum(
                        row["true_filtered_tail_orbit_count"]
                        for row in rows
                        if row["pbw_mod_gauge_dimension"] == dimension
                    ),
                )
                for dimension in {row["pbw_mod_gauge_dimension"] for row in rows}
            )
        ),
        "filtered_action_kernel_order_distribution": dict(
            sorted(
                collections.Counter(
                    row["filtered_action"]["action_kernel_order"]
                    for row in rows
                ).items()
            )
        ),
        "gauge_coset_orbit_size_distribution": dict(
            sorted(
                collections.Counter(
                    orbit["gauge_coset_orbit_size"]
                    for row in rows
                    for orbit in row["tail_orbits"]
                ).items()
            )
        ),
        "exact_ideal_transport_checks": sum(
            len(row["ideal_rank_audit"]) for row in rows
        ),
    }
    if (
        aggregate["homogeneous_flag_orbit_count"] != 19
        or aggregate["pbw_gauge_class_count_before_stabilizers"] != 132
        or aggregate["true_filtered_presentation_orbit_count"] != 104
        or aggregate["gauge_coset_orbit_size_distribution"]
        != {1: 80, 2: 22, 4: 2}
    ):
        raise RuntimeError("the exact filtered-stabilizer census changed")
    if args.ideal_audit and aggregate["exact_ideal_transport_checks"] != 164:
        raise RuntimeError("the exact ideal-transport audit count changed")
    result = {
        "schema": "rank2-d31-profile-c-independent-pbw-stabilizer-v1",
        "status": "exact_full_filtered_stabilizer_quotient",
        "field": "GF(2)",
        "direct_arrow_counts": list(ARROWS),
        "scope": (
            "all PBW-flat tails over the 19 independent-outer profile-C "
            "homogeneous flag orbits"
        ),
        "action_convention": (
            "dual arrow changes act on quotient-dual flags; inverse-transpose "
            "primal actions transport relations. Cubic normalization includes "
            "quintic tails of one-arrow products of filtered quadratics."
        ),
        "source_homogeneous": str(args.homogeneous),
        "source_validity": str(args.validity),
        "aggregate": aggregate,
        "rows": rows,
        "elapsed_seconds": time.monotonic() - started,
        "peak_rss_mib": peak_rss_mib(),
        "program": str(Path(__file__).resolve().relative_to(ROOT)),
    }
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "aggregate": aggregate,
                "elapsed_seconds": result["elapsed_seconds"],
                "peak_rss_mib": result["peak_rss_mib"],
            },
            indent=2,
            sort_keys=True,
        )
    )
    print(f"output: {args.output}")


if __name__ == "__main__":
    main()
