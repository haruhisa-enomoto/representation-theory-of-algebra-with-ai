#!/usr/bin/env python3
"""Bounded exact tail reduction for direct-(4,2) P3 over GF(2)."""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_apply_linear_map,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_image_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
    gf2_quadratic_top_test_dimensions,
    positive_integral_weight,
)
from lib.cartan_rank_two.cubic_lines import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    gf2_coordinates_in_basis,
    gf2_direct_sum_coordinate_lookup,
    gf2_dual_action_to_primal_columns,
    gf2_inverse_columns,
)


ARROWS = (4, 2)
ARROW_COUNT = 6
TAIL_DIMENSION = 18
CONTEXT = GF2BipartiteCubicLineContext(ARROWS)


def deserialize_signature(serialized):
    return tuple((tuple(layer[0]), tuple(layer[1])) for layer in serialized)


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def tail_context(signature):
    full_signature = (CONTEXT.h1, *signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(
        full_signature,
        ARROWS,
    )
    slots = gf2_bipartite_tail_slots(
        full_signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
        full_signature,
        ARROWS,
        slots,
    )
    if len(slots) != TAIL_DIMENSION:
        raise RuntimeError("P3 tail dimension changed")
    return full_signature, minimal, slots, gauge_basis


def tail_blocks(full_signature, minimal):
    blocks = []
    offset = 0
    for start in (0, 1):
        relations = minimal[1][start]
        quotient_dual = full_signature[3][start]
        quotient_primal = gf2_primal_representatives_dual_to(
            quotient_dual,
            len(bipartite_words(ARROWS, start, 4)),
        )
        blocks.append(
            {
                "start": start,
                "offset": offset,
                "relations": relations,
                "quotient_dual": quotient_dual,
                "quotient_primal": quotient_primal,
                "source_dimension": len(relations),
                "target_dimension": len(quotient_primal),
            }
        )
        offset += len(relations) * len(quotient_primal)
    if offset != TAIL_DIMENSION:
        raise RuntimeError("tail blocks do not cover eighteen coordinates")
    return tuple(blocks)


def evaluate_tail_block(
    tail_bits: int,
    block,
    relation_coordinates: int,
) -> int:
    offset = block["offset"]
    source_dimension = block["source_dimension"]
    target_dimension = block["target_dimension"]
    output = 0
    for relation_index in range(source_dimension):
        if not relation_coordinates >> relation_index & 1:
            continue
        for target_index in range(target_dimension):
            coordinate = (
                offset + relation_index * target_dimension + target_index
            )
            if tail_bits >> coordinate & 1:
                output ^= 1 << target_index
    return output


def induced_tail_action_columns(gu, gv, blocks):
    primal_u = gf2_dual_action_to_primal_columns(gu)
    primal_v = gf2_dual_action_to_primal_columns(gv)
    action_data = []
    for block in blocks:
        start = block["start"]
        relations = block["relations"]
        quotient_dual = block["quotient_dual"]
        quotient_primal = block["quotient_primal"]
        degree2_action = CONTEXT.action_columns(
            primal_u,
            primal_v,
            start,
            2,
        )
        degree4_action = CONTEXT.action_columns(
            primal_u,
            primal_v,
            start,
            4,
        )
        relation_action = tuple(
            gf2_coordinates_in_basis(
                gf2_apply_linear_map(degree2_action, relation),
                relations,
            )
            for relation in relations
        )
        relation_inverse = gf2_inverse_columns(relation_action)
        target_action = tuple(
            sum(
                dot(
                    covector,
                    gf2_apply_linear_map(
                        degree4_action,
                        representative,
                    ),
                )
                << index
                for index, covector in enumerate(quotient_dual)
            )
            for representative in quotient_primal
        )
        if len(gf2_canonical_basis(target_action)) != len(quotient_primal):
            raise RuntimeError("quartic quotient action is singular")
        action_data.append((block, relation_inverse, target_action))

    columns = []
    for coordinate in range(TAIL_DIMENSION):
        source_tail = 1 << coordinate
        transformed_tail = 0
        for block, relation_inverse, target_action in action_data:
            offset = block["offset"]
            source_dimension = block["source_dimension"]
            target_dimension = block["target_dimension"]
            for new_relation_index in range(source_dimension):
                old_coordinates = relation_inverse[new_relation_index]
                old_output = evaluate_tail_block(
                    source_tail,
                    block,
                    old_coordinates,
                )
                new_output = gf2_apply_linear_map(
                    target_action,
                    old_output,
                )
                for target_index in range(target_dimension):
                    if new_output >> target_index & 1:
                        transformed_tail |= 1 << (
                            offset
                            + new_relation_index * target_dimension
                            + target_index
                        )
        columns.append(transformed_tail)
    answer = tuple(columns)
    if len(gf2_canonical_basis(answer)) != TAIL_DIMENSION:
        raise RuntimeError("tail action is not invertible")
    return answer


def quotient_action_data(signature, orbit_row, q_stabilizer):
    started = time.monotonic()
    full_signature, minimal, slots, gauge_basis = tail_context(signature)
    quotient_basis = tuple(orbit_row["tail_quotient_basis"])
    gauge_rank = len(gauge_basis)
    quotient_dimension = len(quotient_basis)
    combined = (*gauge_basis, *quotient_basis)
    if len(gf2_canonical_basis(combined)) != TAIL_DIMENSION:
        raise RuntimeError("gauge and quotient bases do not split tail space")
    coordinate_lookup = gf2_direct_sum_coordinate_lookup(combined)
    blocks = tail_blocks(full_signature, minimal)

    flag_stabilizer = tuple(
        (gu, gv, actions)
        for gu, gv, actions in q_stabilizer
        if CONTEXT.transform_signature(signature, actions) == signature
    )
    if len(flag_stabilizer) != orbit_row["homogeneous_stabilizer_order"]:
        raise RuntimeError("reconstructed flag stabilizer has wrong order")

    tail_actions = []
    quotient_actions = []
    for gu, gv, _actions in flag_stabilizer:
        tail_action = induced_tail_action_columns(gu, gv, blocks)
        if gf2_image_basis(tail_action, gauge_basis) != gauge_basis:
            raise RuntimeError("homogeneous stabilizer does not normalize gauge")
        quotient_action = tuple(
            coordinate_lookup[
                gf2_apply_linear_map(tail_action, basis_vector)
            ]
            >> gauge_rank
            for basis_vector in quotient_basis
        )
        if len(gf2_canonical_basis(quotient_action)) != quotient_dimension:
            raise RuntimeError("induced quotient action is singular")
        tail_actions.append(tail_action)
        quotient_actions.append(quotient_action)
    return {
        "full_signature": full_signature,
        "minimal": minimal,
        "slots": slots,
        "gauge_basis": gauge_basis,
        "gauge_rank": gauge_rank,
        "quotient_basis": quotient_basis,
        "quotient_dimension": quotient_dimension,
        "coordinate_lookup": coordinate_lookup,
        "flag_stabilizer": flag_stabilizer,
        "tail_actions": tuple(tail_actions),
        "quotient_actions": tuple(quotient_actions),
        "distinct_tail_actions": len(set(tail_actions)),
        "distinct_quotient_actions": len(set(quotient_actions)),
        "elapsed_seconds": time.monotonic() - started,
    }


def rational_rref(rows):
    matrix = [
        [Fraction(value) for value in row]
        for row in rows
        if any(value != 0 for value in row)
    ]
    pivot_row = 0
    for column in range(ARROW_COUNT):
        hit = next(
            (
                index
                for index in range(pivot_row, len(matrix))
                if matrix[index][column] != 0
            ),
            None,
        )
        if hit is None:
            continue
        matrix[pivot_row], matrix[hit] = matrix[hit], matrix[pivot_row]
        pivot = matrix[pivot_row][column]
        matrix[pivot_row] = [value / pivot for value in matrix[pivot_row]]
        for index in range(len(matrix)):
            if index == pivot_row:
                continue
            coefficient = matrix[index][column]
            if coefficient:
                matrix[index] = [
                    value - coefficient * pivot_value
                    for value, pivot_value in zip(
                        matrix[index],
                        matrix[pivot_row],
                        strict=True,
                    )
                ]
        pivot_row += 1
        if pivot_row == len(matrix):
            break
    return tuple(
        tuple(row)
        for row in matrix[:pivot_row]
        if any(value != 0 for value in row)
    )


def arrow_count_vector(start: int, word):
    counts = [0] * ARROW_COUNT
    vertex = start
    for arrow in word:
        coordinate = arrow if vertex == 0 else ARROWS[0] + arrow
        counts[coordinate] += 1
        vertex = 1 - vertex
    return tuple(counts)


def path_support(start: int, degree: int, bits: int):
    return tuple(
        arrow_count_vector(start, word)
        for index, word in enumerate(bipartite_words(ARROWS, start, degree))
        if bits >> index & 1
    )


def equality_rows(support):
    if len(support) < 2:
        return ()
    base = support[0]
    return tuple(
        tuple(vector[index] - base[index] for index in range(ARROW_COUNT))
        for vector in support[1:]
    )


class PositiveWeightAutomaton:
    """Memoized rational row-space automaton for all 2^18 tails."""

    def __init__(self, full_signature, minimal, slots):
        base_rows = []
        for degree in range(2, len(full_signature) + 1):
            for start in (0, 1):
                for relation in minimal[degree - 1][start]:
                    base_rows.extend(
                        equality_rows(path_support(start, degree, relation))
                    )
        self.base_state = rational_rref(base_rows)
        groups = {}
        for slot_index, slot in enumerate(slots):
            key = (slot.degree, slot.start, slot.relation_index)
            groups.setdefault(key, []).append((slot_index, slot))
        self.groups = []
        for key in sorted(groups):
            degree, start, relation_index = key
            local_slots = tuple(
                sorted(groups[key], key=lambda pair: pair[1].target_index)
            )
            leading = minimal[degree - 1][start][relation_index]
            leading_support = path_support(start, degree, leading)
            if not leading_support:
                raise RuntimeError("minimal relation has empty support")
            choices = {}
            for choice in range(1 << len(local_slots)):
                target = 0
                for local_index, (_slot_index, slot) in enumerate(local_slots):
                    if choice >> local_index & 1:
                        target ^= slot.target_representative
                target_support = (
                    path_support(start, degree + 2, target) if target else ()
                )
                base_vector = leading_support[0]
                choices[choice] = tuple(
                    tuple(
                        vector[index] - base_vector[index]
                        for index in range(ARROW_COUNT)
                    )
                    for vector in target_support
                )
            self.groups.append(
                (
                    tuple(slot_index for slot_index, _slot in local_slots),
                    choices,
                )
            )
        self.transition_cache = {}
        self.weight_cache = {}

    def state(self, tail_bits: int):
        state = self.base_state
        for group_index, (positions, choices) in enumerate(self.groups):
            choice = sum(
                ((tail_bits >> position) & 1) << local_index
                for local_index, position in enumerate(positions)
            )
            key = (state, group_index, choice)
            next_state = self.transition_cache.get(key)
            if next_state is None:
                next_state = rational_rref((*state, *choices[choice]))
                self.transition_cache[key] = next_state
            state = next_state
        return state

    def weight(self, tail_bits: int):
        state = self.state(tail_bits)
        if state not in self.weight_cache:
            self.weight_cache[state] = positive_integral_weight(
                state,
                ARROW_COUNT,
            )
        return self.weight_cache[state]


def scan_gauge_cosets(action_data):
    started = time.monotonic()
    quotient_count = 1 << action_data["quotient_dimension"]
    has_positive_weight = bytearray(quotient_count)
    top_side_masks = bytearray(quotient_count)
    positive_witnesses = {}
    raw_positive = 0
    raw_top = 0
    weight_automaton = PositiveWeightAutomaton(
        action_data["full_signature"],
        action_data["minimal"],
        action_data["slots"],
    )
    coordinate_lookup = action_data["coordinate_lookup"]
    gauge_rank = action_data["gauge_rank"]

    for tail_bits in range(1 << TAIL_DIMENSION):
        quotient_coordinates = coordinate_lookup[tail_bits] >> gauge_rank
        weight = weight_automaton.weight(tail_bits)
        if weight is not None:
            raw_positive += 1
            has_positive_weight[quotient_coordinates] = 1
            positive_witnesses.setdefault(
                quotient_coordinates,
                list(weight),
            )
        tests = gf2_quadratic_top_test_dimensions(
            action_data["minimal"],
            action_data["slots"],
            tail_bits,
            ARROWS,
        )
        side_mask = sum(
            (dimension != 0) << index
            for index, dimension in enumerate(tests)
        )
        if side_mask:
            raw_top += 1
            top_side_masks[quotient_coordinates] |= side_mask
    return {
        "has_positive_weight": has_positive_weight,
        "top_side_masks": top_side_masks,
        "positive_witnesses": positive_witnesses,
        "raw_positive_weight_tail_count": raw_positive,
        "raw_quadratic_top_tail_count": raw_top,
        "positive_row_space_count": len(weight_automaton.weight_cache),
        "positive_transition_count": len(weight_automaton.transition_cache),
        "elapsed_seconds": time.monotonic() - started,
    }


def classify_quotient_orbits(orbit_row, action_data, screens):
    started = time.monotonic()
    quotient_count = 1 << action_data["quotient_dimension"]
    remaining = set(range(quotient_count))
    rows = []
    category_orbits = Counter()
    category_cosets = Counter()
    category_raw_tails = Counter()
    category_full_raw_flag_tails = Counter()
    nonexclusive_cosets = Counter()
    side_cosets = Counter()
    gauge_size = 1 << action_data["gauge_rank"]
    side_labels = ("A:S0", "A:S1", "Aop:S0", "Aop:S1")

    while remaining:
        seed = min(remaining)
        orbit = {
            gf2_apply_linear_map(action, seed)
            for action in action_data["quotient_actions"]
        }
        fixing_elements = sum(
            gf2_apply_linear_map(action, seed) == seed
            for action in action_data["quotient_actions"]
        )
        if len(orbit) * fixing_elements != len(action_data["flag_stabilizer"]):
            raise RuntimeError("tail quotient orbit-stabilizer check failed")
        has_weight = any(screens["has_positive_weight"][value] for value in orbit)
        side_mask = 0
        for value in orbit:
            side_mask |= screens["top_side_masks"][value]
        if 0 in orbit:
            category = "path_length_graded"
        elif has_weight:
            category = "positive_weight_beyond_path_length"
        elif side_mask:
            category = "quadratic_top_socle"
        else:
            category = "residual_after_top_and_positive_weight"
        if has_weight:
            nonexclusive_cosets["some_gauge_positive_weight"] += len(orbit)
        if side_mask:
            nonexclusive_cosets["some_gauge_quadratic_top_socle"] += len(orbit)
            for side_index, label in enumerate(side_labels):
                if side_mask >> side_index & 1:
                    side_cosets[label] += len(orbit)
        raw_tail_weight = len(orbit) * gauge_size
        full_weight = raw_tail_weight * orbit_row["full_group_orbit_size"]
        category_orbits[category] += 1
        category_cosets[category] += len(orbit)
        category_raw_tails[category] += raw_tail_weight
        category_full_raw_flag_tails[category] += full_weight
        witness = next(
            (
                {
                    "quotient_coordinates": value,
                    "weight": screens["positive_witnesses"][value],
                }
                for value in sorted(orbit)
                if value in screens["positive_witnesses"]
            ),
            None,
        )
        rows.append(
            {
                "tail_orbit_index": len(rows) + 1,
                "canonical_quotient_coordinates": seed,
                "quotient_orbit_size": len(orbit),
                "tail_coset_stabilizer_order": fixing_elements,
                "semidirect_raw_tail_weight": raw_tail_weight,
                "full_raw_flag_tail_weight": full_weight,
                "category": category,
                "top_side_mask": side_mask,
                "positive_weight_witness": witness,
                "constituent_quotient_coordinates": sorted(orbit),
            }
        )
        remaining.difference_update(orbit)

    if sum(row["quotient_orbit_size"] for row in rows) != quotient_count:
        raise RuntimeError("tail quotient orbits do not cover all gauge cosets")
    if sum(row["semidirect_raw_tail_weight"] for row in rows) != (
        1 << TAIL_DIMENSION
    ):
        raise RuntimeError("tail orbit weights do not cover the raw tail box")
    return rows, {
        "filtered_tail_orbit_count": len(rows),
        "quotient_gauge_coset_count": quotient_count,
        "raw_tail_assignment_count": 1 << TAIL_DIMENSION,
        "category_filtered_orbit_counts": dict(category_orbits),
        "category_gauge_coset_counts": dict(category_cosets),
        "category_raw_tail_assignment_counts": dict(category_raw_tails),
        "category_full_raw_flag_tail_counts": dict(
            category_full_raw_flag_tails
        ),
        "nonexclusive_gauge_coset_counts": dict(nonexclusive_cosets),
        "top_side_gauge_coset_counts_nonexclusive": dict(side_cosets),
        "quotient_orbit_size_distribution": {
            str(key): value
            for key, value in sorted(
                Counter(row["quotient_orbit_size"] for row in rows).items()
            )
        },
        "elapsed_seconds": time.monotonic() - started,
    }


def run(selected_indices, homogeneous_certificate: Path):
    started = time.monotonic()
    source = json.loads(homogeneous_certificate.read_text(encoding="utf-8"))
    orbit_by_index = {
        row["homogeneous_orbit_index"]: row
        for row in source["homogeneous_orbits"]
    }
    if not selected_indices <= set(orbit_by_index):
        raise ValueError("unknown homogeneous orbit index")

    q_stabilizer_started = time.monotonic()
    q_stabilizer = CONTEXT.q_stabilizer(1, (2, 3, 4))
    q_stabilizer_summary = {
        "full_group_elements_checked": CONTEXT.group_order,
        "stabilizer_elements": len(q_stabilizer),
    }
    q_stabilizer_seconds = time.monotonic() - q_stabilizer_started
    if len(q_stabilizer) != 2688:
        raise RuntimeError("realized q-stabilizer order changed")

    output_rows = []
    for orbit_index in sorted(selected_indices):
        print(
            f"P3 homogeneous orbit {orbit_index}: tail action and screens...",
            file=sys.stderr,
            flush=True,
        )
        orbit_started = time.monotonic()
        orbit_row = orbit_by_index[orbit_index]
        signature = deserialize_signature(orbit_row["signature"])
        action_data = quotient_action_data(
            signature,
            orbit_row,
            q_stabilizer,
        )
        screens = scan_gauge_cosets(action_data)
        tail_orbits, summary = classify_quotient_orbits(
            orbit_row,
            action_data,
            screens,
        )
        output_rows.append(
            {
                "homogeneous_orbit_index": orbit_index,
                "homogeneous_signature": orbit_row["signature"],
                "full_group_homogeneous_orbit_size": orbit_row[
                    "full_group_orbit_size"
                ],
                "homogeneous_stabilizer_order": orbit_row[
                    "homogeneous_stabilizer_order"
                ],
                "raw_tail_dimension": TAIL_DIMENSION,
                "arrow_gauge_rank": action_data["gauge_rank"],
                "tail_quotient_dimension": action_data["quotient_dimension"],
                "tail_action": {
                    "stabilizer_elements": len(
                        action_data["flag_stabilizer"]
                    ),
                    "distinct_tail_actions": action_data[
                        "distinct_tail_actions"
                    ],
                    "distinct_quotient_actions": action_data[
                        "distinct_quotient_actions"
                    ],
                    "construction_seconds": action_data["elapsed_seconds"],
                },
                "screen": {
                    "raw_positive_weight_tail_count_nonexclusive": screens[
                        "raw_positive_weight_tail_count"
                    ],
                    "raw_quadratic_top_tail_count_nonexclusive": screens[
                        "raw_quadratic_top_tail_count"
                    ],
                    "positive_row_space_count": screens[
                        "positive_row_space_count"
                    ],
                    "positive_transition_count": screens[
                        "positive_transition_count"
                    ],
                    "raw_scan_seconds": screens["elapsed_seconds"],
                    **summary,
                },
                "tail_orbits": tail_orbits,
                "elapsed_seconds": time.monotonic() - orbit_started,
            }
        )

    aggregate = {
        "selected_homogeneous_orbit_count": len(output_rows),
        "filtered_tail_orbit_count": sum(
            row["screen"]["filtered_tail_orbit_count"] for row in output_rows
        ),
        "gauge_coset_count": sum(
            row["screen"]["quotient_gauge_coset_count"] for row in output_rows
        ),
        "raw_tail_assignment_count_on_representatives": sum(
            row["screen"]["raw_tail_assignment_count"] for row in output_rows
        ),
        "full_raw_flag_tail_count": sum(
            row["full_group_homogeneous_orbit_size"]
            * row["screen"]["raw_tail_assignment_count"]
            for row in output_rows
        ),
    }
    for count_key in (
        "category_filtered_orbit_counts",
        "category_gauge_coset_counts",
        "category_raw_tail_assignment_counts",
        "category_full_raw_flag_tail_counts",
    ):
        counter = Counter()
        for row in output_rows:
            counter.update(row["screen"][count_key])
        aggregate[count_key] = dict(counter)

    return {
        "artifact": "dimension-19-direct-4x2-p3-tail-stabilizer-screens-gf2",
        "status": "exact_for_selected_homogeneous_orbits",
        "field": "GF(2)",
        "direct_arrows": [4, 2],
        "profile_index": 3,
        "source_homogeneous_certificate": str(
            homogeneous_certificate.relative_to(ROOT)
        ),
        "selected_homogeneous_orbit_indices": sorted(selected_indices),
        "screen_scope": (
            "exact homogeneous-stabilizer orbits on cubic-arrow gauge "
            "quotients; each gauge coset checks every arrow section"
        ),
        "category_priority": [
            "path_length_graded",
            "positive_weight_beyond_path_length",
            "quadratic_top_socle",
            "residual_after_top_and_positive_weight",
        ],
        "positive_weight_scope": (
            "strictly positive integral arrow weights on the complete "
            "filtered defining relation support"
        ),
        "top_scope": (
            "four exact quadratic same-simple top-socle intersections over "
            "A and A^op"
        ),
        "q_stabilizer": {
            **q_stabilizer_summary,
            "wall_seconds_in_this_run": q_stabilizer_seconds,
        },
        "aggregate": aggregate,
        "homogeneous_orbits": output_rows,
        "elapsed_seconds": time.monotonic() - started,
        "program": str(Path(__file__).relative_to(ROOT)),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--orbits",
        default="1,2,3,4,5,6",
        help="comma-separated homogeneous orbit indices",
    )
    parser.add_argument("--homogeneous", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    selected = {int(value) for value in args.orbits.split(",")}
    result = run(selected, args.homogeneous)
    encoded = json.dumps(result, indent=2, sort_keys=True)
    args.output.write_text(encoded + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "output": str(args.output),
                "selected_homogeneous_orbit_indices": sorted(selected),
                "aggregate": result["aggregate"],
                "elapsed_seconds": result["elapsed_seconds"],
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
