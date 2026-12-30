#!/usr/bin/env python3
"""Screen all filtered tails for the five nonrepeated direct-(4,2) P6 cubics."""

from __future__ import annotations

import argparse
import json
import resource
import sys
import time
from collections import Counter
from fractions import Fraction
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
    and (candidate / "lib/cartan_rank_two").is_dir()
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_apply_linear_map,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_complement_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_quadratic_top_test_dimensions,
    positive_integral_weight,
)


ARROWS = (4, 2)
ARROW_COUNT = sum(ARROWS)
H1 = ((1, 2, 4, 8), (1, 2))
ZERO = ((), ())
PROFILE_DIMENSIONS = (
    (4, 2),
    (2, 3),
    (3, 1),
    (1, 1),
    (0, 0),
)
EXPECTED_Q_REPRESENTATIVES = (2, 6, 258, 259, 515)
EXPECTED_HOMOGENEOUS_ORBITS = 47
EXPECTED_TAIL_COSETS = 1752


def resolve(path: Path) -> Path:
    return (path if path.is_absolute() else ROOT / path).resolve()


def peak_rss_mib() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def deserialize_signature(serialized):
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in serialized
    )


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
    return tuple(tuple(row) for row in matrix[:pivot_row])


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
        tuple(
            vector[index] - base[index]
            for index in range(ARROW_COUNT)
        )
        for vector in support[1:]
    )


class WeightAutomaton:
    """Cache the row spaces obtained while adding one relation tail at a time."""

    def __init__(self, full_signature, minimal, slots):
        base_rows = []
        for degree in range(2, len(full_signature) + 1):
            for start in (0, 1):
                for relation in minimal[degree - 1][start]:
                    base_rows.extend(
                        equality_rows(path_support(start, degree, relation))
                    )
        self.base = rational_rref(base_rows)
        groups = {}
        for slot_index, slot in enumerate(slots):
            key = (slot.degree, slot.start, slot.relation_index)
            groups.setdefault(key, []).append((slot_index, slot))
        self.groups = []
        for key in sorted(groups):
            degree, start, relation_index = key
            local = tuple(
                sorted(groups[key], key=lambda pair: pair[1].target_index)
            )
            leading_support = path_support(
                start,
                degree,
                minimal[degree - 1][start][relation_index],
            )
            choices = {}
            for choice in range(1 << len(local)):
                target = 0
                for local_index, (_slot_index, slot) in enumerate(local):
                    if choice >> local_index & 1:
                        target ^= slot.target_representative
                target_support = (
                    path_support(start, degree + 2, target)
                    if target
                    else ()
                )
                base = leading_support[0]
                choices[choice] = tuple(
                    tuple(
                        vector[index] - base[index]
                        for index in range(ARROW_COUNT)
                    )
                    for vector in target_support
                )
            self.groups.append(
                (
                    tuple(index for index, _slot in local),
                    choices,
                )
            )
        self.transitions = {}
        self.weights = {}

    def weight(self, bits: int):
        state = self.base
        for group_index, (positions, choices) in enumerate(self.groups):
            choice = sum(
                ((bits >> position) & 1) << index
                for index, position in enumerate(positions)
            )
            key = (state, group_index, choice)
            next_state = self.transitions.get(key)
            if next_state is None:
                next_state = rational_rref((*state, *choices[choice]))
                self.transitions[key] = next_state
            state = next_state
        if state not in self.weights:
            self.weights[state] = positive_integral_weight(
                state,
                ARROW_COUNT,
            )
        return self.weights[state]


def serialize_slot(slot):
    return {
        "degree": slot.degree,
        "start": slot.start,
        "relation_index": slot.relation_index,
        "relation": slot.relation,
        "target_degree": slot.target_degree,
        "target_index": slot.target_index,
        "target_representative": slot.target_representative,
    }


def analyze_orbit(row: dict, homogeneous_orbit_index: int):
    started = time.monotonic()
    signature = deserialize_signature(row["signature"])
    full_signature = (H1, *signature, ZERO)
    dimensions = tuple(
        (len(layer[0]), len(layer[1]))
        for layer in full_signature
    )
    if dimensions != PROFILE_DIMENSIONS:
        raise RuntimeError("input is not a direct-(4,2) P6 signature")

    minimal = gf2_minimal_bipartite_relation_layers(
        full_signature,
        ARROWS,
    )
    minimal_dimensions = tuple(
        (len(layer[0]), len(layer[1]))
        for layer in minimal
    )
    if minimal_dimensions[1] != (6, 5):
        raise RuntimeError("P6 quadratic relation dimensions changed")
    if [list(pair) for pair in minimal_dimensions] != row["tail"][
        "minimal_relation_dimensions"
    ]:
        raise RuntimeError("reconstructed minimal relation dimensions changed")

    slots = gf2_bipartite_tail_slots(
        full_signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    if len(slots) != 11 or any(
        slot.degree != 2 or slot.target_degree != 4
        for slot in slots
    ):
        raise RuntimeError("P6 should have eleven quadratic-to-quartic slots")
    slot_distribution = Counter(
        (slot.degree, slot.start, slot.target_degree)
        for slot in slots
    )
    if slot_distribution != Counter({(2, 0, 4): 6, (2, 1, 4): 5}):
        raise RuntimeError("P6 tail-slot block structure changed")

    gauge = gf2_bipartite_arrow_lift_gauge_basis(
        full_signature,
        ARROWS,
        slots,
    )
    quotient = gf2_complement_basis(
        tuple(1 << index for index in range(len(slots))),
        gauge,
    )
    if len(gauge) != row["tail"]["gauge_rank"]:
        raise RuntimeError("reconstructed arrow-gauge rank changed")
    if len(quotient) != row["tail"][
        "tail_quotient_dimension_before_stabilizer"
    ]:
        raise RuntimeError("reconstructed tail-quotient dimension changed")
    if len(gf2_canonical_basis((*gauge, *quotient))) != len(slots):
        raise RuntimeError("gauge and quotient bases do not split the tail box")

    automaton = WeightAutomaton(full_signature, minimal, slots)
    gauge_vectors = tuple(
        gf2_apply_linear_map(gauge, coordinates)
        for coordinates in range(1 << len(gauge))
    )
    categories = Counter()
    top_side_masks = Counter()
    coset_rows = []
    residual_rows = []
    raw_lifts_checked = 0
    for quotient_coordinates in range(1 << len(quotient)):
        canonical_tail = gf2_apply_linear_map(
            quotient,
            quotient_coordinates,
        )
        if quotient_coordinates == 0:
            record = {
                "gauge_coset_index": quotient_coordinates,
                "canonical_tail_bits": canonical_tail,
                "category": "path_length_graded",
                "witness_tail_bits": 0,
                "positive_integral_weight": [1] * ARROW_COUNT,
                "top_side_mask": 0,
            }
            categories[record["category"]] += 1
            top_side_masks["0"] += 1
            coset_rows.append(record)
            continue

        positive_witness = None
        positive_weight = None
        top_witness = None
        top_witness_dimensions = None
        side_mask = 0
        for gauge_vector in gauge_vectors:
            raw_lifts_checked += 1
            tail_bits = canonical_tail ^ gauge_vector
            weight = automaton.weight(tail_bits)
            if weight is not None:
                positive_witness = tail_bits
                positive_weight = weight
                break
            tests = gf2_quadratic_top_test_dimensions(
                minimal,
                slots,
                tail_bits,
                ARROWS,
            )
            mask = sum(
                (dimension != 0) << index
                for index, dimension in enumerate(tests)
            )
            side_mask |= mask
            if mask and top_witness is None:
                top_witness = tail_bits
                top_witness_dimensions = tests

        if positive_witness is not None:
            category = "positive_weight"
            record = {
                "gauge_coset_index": quotient_coordinates,
                "canonical_tail_bits": canonical_tail,
                "category": category,
                "witness_tail_bits": positive_witness,
                "positive_integral_weight": list(positive_weight),
                "top_side_mask": side_mask,
            }
        elif side_mask:
            category = "quadratic_top_socle"
            record = {
                "gauge_coset_index": quotient_coordinates,
                "canonical_tail_bits": canonical_tail,
                "category": category,
                "witness_tail_bits": top_witness,
                "positive_integral_weight": None,
                "top_witness_dimensions": list(top_witness_dimensions),
                "top_side_mask": side_mask,
            }
        else:
            category = "residual"
            record = {
                "gauge_coset_index": quotient_coordinates,
                "canonical_tail_bits": canonical_tail,
                "category": category,
                "witness_tail_bits": None,
                "positive_integral_weight": None,
                "top_side_mask": 0,
            }
            residual_rows.append(
                {
                    "gauge_coset_index": quotient_coordinates,
                    "canonical_tail_bits": canonical_tail,
                }
            )
        categories[category] += 1
        top_side_masks[str(side_mask)] += 1
        coset_rows.append(record)

    if sum(categories.values()) != 1 << len(quotient):
        raise RuntimeError("tail screen did not partition the quotient")
    return {
        "homogeneous_orbit_index": homogeneous_orbit_index,
        "q_representative": row["q_representative"],
        "q_orbit_size": row["q_orbit_size"],
        "factor_type": row["factor_type"],
        "fixed_q_orbit_index": row["fixed_q_orbit_index"],
        "fixed_q_orbit_size": row["fixed_q_orbit_size"],
        "full_group_homogeneous_orbit_size": row["full_group_orbit_size"],
        "homogeneous_stabilizer_order": row[
            "homogeneous_stabilizer_order"
        ],
        "signature": row["signature"],
        "minimal_relation_dimensions": [
            list(pair) for pair in minimal_dimensions
        ],
        "tail_slots": [serialize_slot(slot) for slot in slots],
        "raw_tail_dimension": len(slots),
        "raw_tail_assignment_count": 1 << len(slots),
        "admissibility_equation_rank": 0,
        "admissibility_reason": (
            "all tail slots are quadratic-to-quartic and every critical "
            "tail product has degree five, where H5 is zero"
        ),
        "arrow_gauge_rank": len(gauge),
        "arrow_gauge_basis": list(gauge),
        "tail_quotient_dimension": len(quotient),
        "tail_quotient_basis": list(quotient),
        "tail_gauge_coset_count": 1 << len(quotient),
        "screen_category_gauge_cosets": dict(categories),
        "top_side_mask_distribution": dict(top_side_masks),
        "tail_gauge_cosets": coset_rows,
        "residual_gauge_cosets": residual_rows,
        "weight_row_space_count": len(automaton.weights),
        "raw_lifts_checked_until_first_witness": raw_lifts_checked,
        "elapsed_seconds": time.monotonic() - started,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    input_path = resolve(args.input)
    output_path = resolve(args.output)
    source = json.loads(input_path.read_text(encoding="utf-8"))
    rows = source["exact_nonrepeated"]["orbit_representatives"]
    if len(rows) != EXPECTED_HOMOGENEOUS_ORBITS:
        raise RuntimeError("nonrepeated homogeneous orbit count changed")
    if tuple(sorted({row["q_representative"] for row in rows})) != (
        EXPECTED_Q_REPRESENTATIVES
    ):
        raise RuntimeError("nonrepeated cubic representatives changed")

    started = time.monotonic()
    results = [
        analyze_orbit(row, index)
        for index, row in enumerate(rows, start=1)
    ]
    total_cosets = sum(row["tail_gauge_coset_count"] for row in results)
    if total_cosets != EXPECTED_TAIL_COSETS:
        raise RuntimeError("nonrepeated tail-gauge workload changed")
    category = Counter()
    for row in results:
        category.update(row["screen_category_gauge_cosets"])
    by_q = []
    for q in EXPECTED_Q_REPRESENTATIVES:
        selected = [row for row in results if row["q_representative"] == q]
        q_categories = Counter()
        for row in selected:
            q_categories.update(row["screen_category_gauge_cosets"])
        by_q.append(
            {
                "q_representative": q,
                "factor_type": selected[0]["factor_type"],
                "homogeneous_orbit_count": len(selected),
                "tail_gauge_coset_count": sum(
                    row["tail_gauge_coset_count"] for row in selected
                ),
                "screen_category_gauge_cosets": dict(q_categories),
            }
        )

    artifact = {
        "artifact": (
            "dimension19-direct4x2-p6-five-nonrepeated-tail-screen-gf2"
        ),
        "status": "exact_before_homogeneous_stabilizer",
        "field": "GF(2)",
        "direct_arrows": list(ARROWS),
        "profile_index": 6,
        "layers": [list(pair) for pair in PROFILE_DIMENSIONS],
        "source_homogeneous_artifact": str(input_path.relative_to(ROOT)),
        "homogeneous_orbit_count": len(results),
        "raw_tail_assignment_count": sum(
            row["raw_tail_assignment_count"] for row in results
        ),
        "tail_gauge_coset_count": total_cosets,
        "screen_category_gauge_cosets": dict(category),
        "residual_gauge_coset_count": category["residual"],
        "by_q_representative": by_q,
        "rows": results,
        "elapsed_seconds": time.monotonic() - started,
        "peak_rss_mib": peak_rss_mib(),
        "program": str(Path(__file__).resolve().relative_to(ROOT)),
    }
    output_path.write_text(
        json.dumps(artifact, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                key: artifact[key]
                for key in (
                    "output" if False else "artifact",
                    "homogeneous_orbit_count",
                    "raw_tail_assignment_count",
                    "tail_gauge_coset_count",
                    "screen_category_gauge_cosets",
                    "residual_gauge_coset_count",
                    "by_q_representative",
                    "elapsed_seconds",
                    "peak_rss_mib",
                )
            },
            indent=2,
            sort_keys=True,
        )
    )
    print(f"output: {output_path}")


if __name__ == "__main__":
    main()
