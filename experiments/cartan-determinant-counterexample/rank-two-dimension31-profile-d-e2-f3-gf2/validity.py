#!/usr/bin/env python3
"""Exact PBW-flatness filter for a profile-D e2/f3 tail box."""

from __future__ import annotations

import argparse
import collections
import json
import random
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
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
    gf2_standard_basis,
    gf2_tensor,
    gf2_tensor_subspace,
)


CONTEXT = GF2BipartiteCubicLineContext((2, 4))
ARROWS = (2, 4)
EXPECTED_DIMENSION = 31
X = gf2_standard_basis(2)
A = (1,)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--flags",
        type=Path,
        required=True,
    )
    parser.add_argument(
        "--top-socle",
        type=Path,
        required=True,
    )
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
    )
    return parser.parse_args()


def signature(q: int, row: dict[str, object]):
    e_space = tuple(int(value) for value in row["e_space"])
    f_space = tuple(int(value) for value in row["f_space"])
    p_space = tuple(int(value) for value in row["p_space"])
    w0 = gf2_tensor_subspace(A, (q,), 32)
    return (
        CONTEXT.h1,
        (e_space, f_space),
        (p_space, (q,)),
        (w0, gf2_tensor_subspace((q,), X, 2)),
        (gf2_tensor_subspace(w0, X, 2), ()),
    )


def relation_generator_data(
    minimal,
    slots,
    *,
    result_start: int,
) -> tuple[tuple[int, ...], tuple[tuple[int, ...], ...]]:
    leaders = []
    slot_tails = [[] for _slot in slots]

    relation_start = result_start
    right_dimension = ARROWS[result_start]
    for relation_index, relation in enumerate(minimal[1][relation_start]):
        for arrow_index in range(right_dimension):
            arrow = 1 << arrow_index
            leaders.append(gf2_tensor(relation, arrow, right_dimension))
            for slot_index, slot in enumerate(slots):
                tail = 0
                if (
                    slot.degree == 2
                    and slot.start == relation_start
                    and slot.relation_index == relation_index
                ):
                    tail = gf2_tensor(
                        slot.target_representative,
                        arrow,
                        right_dimension,
                    )
                slot_tails[slot_index].append(tail)

    relation_start = 1 - result_start
    left_dimension = ARROWS[result_start]
    degree_two_width = len(bipartite_words(ARROWS, relation_start, 2))
    degree_four_width = len(bipartite_words(ARROWS, relation_start, 4))
    for arrow_index in range(left_dimension):
        arrow = 1 << arrow_index
        for relation_index, relation in enumerate(
            minimal[1][relation_start]
        ):
            leaders.append(gf2_tensor(arrow, relation, degree_two_width))
            for slot_index, slot in enumerate(slots):
                tail = 0
                if (
                    slot.degree == 2
                    and slot.start == relation_start
                    and slot.relation_index == relation_index
                ):
                    tail = gf2_tensor(
                        arrow,
                        slot.target_representative,
                        degree_four_width,
                    )
                slot_tails[slot_index].append(tail)
    return tuple(leaders), tuple(tuple(row) for row in slot_tails)


def obstruction_equations(signature_value, minimal, slots):
    equations = []
    dependency_dimensions = []
    for start in (0, 1):
        leaders, slot_tails = relation_generator_data(
            minimal,
            slots,
            result_start=start,
        )
        width = len(bipartite_words(ARROWS, start, 3))
        coefficient_rows = tuple(
            sum(
                ((leader >> coordinate) & 1) << index
                for index, leader in enumerate(leaders)
            )
            for coordinate in range(width)
        )
        dependencies = gf2_nullspace(coefficient_rows, len(leaders))
        dependency_dimensions.append(len(dependencies))
        for dependency in dependencies:
            for quotient_covector in signature_value[4][start]:
                equation = 0
                for slot_index, tails in enumerate(slot_tails):
                    obstruction = 0
                    for generator_index, tail in enumerate(tails):
                        if dependency >> generator_index & 1:
                            obstruction ^= tail
                    if (quotient_covector & obstruction).bit_count() & 1:
                        equation |= 1 << slot_index
                equations.append(equation)
    return gf2_canonical_basis(equations), tuple(dependency_dimensions)


def direct_validity(minimal, slots, tail_bits: int) -> bool:
    ideal = gf2_filtered_ideal_basis(
        minimal,
        slots,
        tail_bits,
        ARROWS,
        max_degree=5,
    )
    return (
        gf2_filtered_quotient_dimension(
            ideal,
            ARROWS,
            max_degree=5,
        )
        == EXPECTED_DIMENSION
    )


def main() -> None:
    args = parse_args()
    started = time.perf_counter()
    source = json.loads(args.flags.read_text())
    top = json.loads(args.top_socle.read_text())
    top_by_flag = {
        int(row["flag_index"]): row for row in top["rows"]
    }
    rows = []
    rank_distribution: collections.Counter[int] = collections.Counter()
    valid_count_distribution: collections.Counter[int] = collections.Counter()
    total_classes = 0
    valid_classes = 0
    valid_top_classes = 0
    valid_residual_classes = 0
    direct_checks = 0

    flag_index = 0
    for cubic_row in source["rows"]:
        q = int(cubic_row["q"])
        for flag_row in cubic_row["representatives"]:
            flag_index += 1
            sig = signature(q, flag_row)
            minimal = gf2_minimal_bipartite_relation_layers(
                sig[:3],
                ARROWS,
            )
            slots = gf2_bipartite_tail_slots(sig, minimal, ARROWS)
            gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
                sig,
                ARROWS,
                slots,
            )
            equations, dependencies = obstruction_equations(
                sig,
                minimal,
                slots,
            )
            if any(
                (equation & gauge).bit_count() & 1
                for equation in equations
                for gauge in gauge_basis
            ):
                raise RuntimeError("arrow gauge does not preserve flatness")
            complement = gf2_complement_basis(
                gf2_standard_basis(len(slots)),
                gauge_basis,
            )
            classes = tuple(sorted(gf2_span(complement)))
            valid = tuple(
                tail
                for tail in classes
                if not any(
                    (equation & tail).bit_count() & 1
                    for equation in equations
                )
            )
            expected = 1 << (
                len(slots) - len(gauge_basis) - len(equations)
            )
            if len(valid) != expected:
                raise RuntimeError("flatness-kernel count changed")

            rng = random.Random(31_600 + flag_index)
            checks = {
                0,
                *complement,
                *(rng.choice(classes) for _ in range(4)),
            }
            for tail in checks:
                equation_valid = not any(
                    (equation & tail).bit_count() & 1
                    for equation in equations
                )
                if equation_valid != direct_validity(minimal, slots, tail):
                    raise RuntimeError(
                        "PBW equations disagree with exact truncated ideal"
                    )
            direct_checks += len(checks)

            residual = set(
                int(value)
                for value in top_by_flag[flag_index][
                    "residual_class_representatives"
                ]
            )
            local_valid_residual = tuple(
                tail for tail in valid if tail in residual
            )
            total_classes += len(classes)
            valid_classes += len(valid)
            valid_residual_classes += len(local_valid_residual)
            valid_top_classes += len(valid) - len(local_valid_residual)
            rank_distribution[len(equations)] += 1
            valid_count_distribution[len(valid)] += 1
            rows.append(
                {
                    "flag_index": flag_index,
                    "q": q,
                    "tail_slots": len(slots),
                    "arrow_lift_gauge_rank": len(gauge_basis),
                    "tail_gauge_classes": len(classes),
                    "degree_three_product_dependency_dimensions": list(
                        dependencies
                    ),
                    "flatness_equation_rank": len(equations),
                    "valid_tail_gauge_classes": len(valid),
                    "valid_top_socle_classes": (
                        len(valid) - len(local_valid_residual)
                    ),
                    "valid_residual_classes": len(local_valid_residual),
                    "valid_class_representatives": list(valid),
                    "valid_residual_class_representatives": list(
                        local_valid_residual
                    ),
                    "direct_ideal_spot_checks": len(checks),
                }
            )

    result = {
        "schema": "rank2-d31-profile-d-e2-f3-validity-v1",
        "status": "verified-computationally",
        "invariant_stratum": source["invariant_stratum"],
        "inputs": [args.flags.name, args.top_socle.name],
        "counts": {
            "homogeneous_flag_orbits": flag_index,
            "tail_gauge_classes_before_validity": total_classes,
            "valid_tail_gauge_classes": valid_classes,
            "valid_top_socle_classes": valid_top_classes,
            "valid_residual_classes": valid_residual_classes,
            "flatness_equation_rank_distribution": {
                str(rank): count
                for rank, count in sorted(rank_distribution.items())
            },
            "valid_class_count_distribution": {
                str(count): multiplicity
                for count, multiplicity in sorted(
                    valid_count_distribution.items()
                )
            },
            "direct_ideal_spot_checks": direct_checks,
        },
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
    }
    if flag_index != source["scope"]["homogeneous_flag_orbits"]:
        raise RuntimeError("homogeneous flag count changed")
    if total_classes != source["scope"]["tail_gauge_classes_upper"]:
        raise RuntimeError("tail gauge class count changed")
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["counts"], indent=2))
    print(json.dumps({"runtime_seconds": result["runtime_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
