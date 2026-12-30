#!/usr/bin/env python3
"""Screen the exact repeated-pure P6 tail cosets left by the proved T-split.

It consumes the five-independent-anchor and all-equal coupled-gauge T-split
artifacts, reconstructs every source gauge
coset, and then applies the cheap screens in the order

    path length, positive arrow weight, quadratic top-socle.

It does not quotient by the homogeneous stabilizer and does not call QPA.
"""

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
    gf2_complement_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_quadratic_top_test_dimensions,
    gf2_standard_basis,
    positive_integral_weight,
)


ARROWS = (4, 2)
ARROW_COUNT = sum(ARROWS)
H1 = (gf2_standard_basis(4), gf2_standard_basis(2))
ZERO = ((), ())
GROUP_ORDER = 120_960
EXPECTED_INPUT_COSETS = 12_744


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
        matrix[pivot_row] = [
            value / pivot for value in matrix[pivot_row]
        ]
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
        for index, word in enumerate(
            bipartite_words(ARROWS, start, degree)
        )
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
    """Cache grading row spaces while varying the eleven tail bits."""

    def __init__(self, full_signature, minimal, slots):
        base_rows = []
        for degree in range(2, len(full_signature) + 1):
            for start in (0, 1):
                for relation in minimal[degree - 1][start]:
                    base_rows.extend(
                        equality_rows(
                            path_support(start, degree, relation)
                        )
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
                sorted(
                    groups[key],
                    key=lambda pair: pair[1].target_index,
                )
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
                next_state = rational_rref(
                    (*state, *choices[choice])
                )
                self.transitions[key] = next_state
            state = next_state
        if state not in self.weights:
            self.weights[state] = positive_integral_weight(
                state,
                ARROW_COUNT,
            )
        return self.weights[state]


def flatten_original_anchor(anchor):
    return [
        p_row
        for pair_row in anchor["quadratic_pair_orbits"]
        for p_row in pair_row["p_orbits"]
    ]


def five_anchor_tasks(split, homogeneous):
    homogeneous_by_anchor = {
        row["anchor_name"]: row
        for row in homogeneous["anchors"]
    }
    tasks = []
    for split_anchor in split["anchors"]:
        anchor_name = split_anchor["anchor_name"]
        source_anchor = homogeneous_by_anchor[anchor_name]
        source_rows = flatten_original_anchor(source_anchor)
        split_rows = split_anchor["rows"]
        if len(source_rows) != len(split_rows):
            raise RuntimeError(
                f"{anchor_name}: homogeneous row count changed"
            )
        for split_row, source_row in zip(
            split_rows,
            source_rows,
            strict=True,
        ):
            residuals = split_row["residual_gauge_cosets"]
            if not residuals:
                continue
            signature = source_row["tail"]["signature"]
            if signature != split_row["signature"]:
                raise RuntimeError(
                    f"{anchor_name}: split signature linkage failed"
                )
            stabilizer_order = source_row[
                "homogeneous_stabilizer_order"
            ]
            if GROUP_ORDER % stabilizer_order:
                raise RuntimeError("homogeneous stabilizer order is invalid")
            full_group_orbit_size = GROUP_ORDER // stabilizer_order
            gauge_rank = split_row["gauge_rank"]
            tasks.append(
                {
                    "source_kind": "five-independent-anchors",
                    "anchor_name": anchor_name,
                    "homogeneous_orbit_index": split_row[
                        "homogeneous_orbit_index"
                    ],
                    "signature": signature,
                    "expected_gauge_rank": gauge_rank,
                    "expected_quotient_dimension": split_row[
                        "tail_quotient_dimension"
                    ],
                    "full_group_homogeneous_orbit_size": (
                        full_group_orbit_size
                    ),
                    "homogeneous_stabilizer_order": stabilizer_order,
                    "raw_weight_per_gauge_coset": (
                        full_group_orbit_size * (1 << gauge_rank)
                    ),
                    "theory_residual_cosets": residuals,
                }
            )
    return tasks


def uu_tasks(split):
    tasks = []
    for row in split["rows"]:
        residuals = row["residual_gauge_cosets"]
        if not residuals:
            continue
        tasks.append(
            {
                "source_kind": "all-equal-coupled-gauge",
                "anchor_name": "uu",
                "homogeneous_orbit_index": row[
                    "homogeneous_orbit_index"
                ],
                "signature": row["signature"],
                "expected_gauge_rank": row["arrow_gauge_rank"],
                "expected_quotient_dimension": row[
                    "tail_quotient_dimension"
                ],
                "expected_gauge_basis": row["arrow_gauge_basis"],
                "expected_quotient_basis": row["tail_quotient_basis"],
                "full_group_homogeneous_orbit_size": row[
                    "full_group_orbit_size"
                ],
                "homogeneous_stabilizer_order": row[
                    "homogeneous_stabilizer_order"
                ],
                "raw_weight_per_gauge_coset": row[
                    "raw_weight_per_gauge_coset"
                ],
                "theory_residual_cosets": residuals,
            }
        )
    return tasks


def screen_task(task):
    started = time.monotonic()
    signature = deserialize_signature(task["signature"])
    full_signature = (H1, *signature, ZERO)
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
    if len(slots) != 11:
        raise RuntimeError("P6 tail dimension changed")
    gauge = gf2_bipartite_arrow_lift_gauge_basis(
        full_signature,
        ARROWS,
        slots,
    )
    quotient = gf2_complement_basis(
        gf2_standard_basis(len(slots)),
        gauge,
    )
    if len(gauge) != task["expected_gauge_rank"]:
        raise RuntimeError("reconstructed gauge rank changed")
    if len(quotient) != task["expected_quotient_dimension"]:
        raise RuntimeError("reconstructed quotient dimension changed")
    if "expected_gauge_basis" in task and list(gauge) != task[
        "expected_gauge_basis"
    ]:
        raise RuntimeError("coupled uu gauge basis changed")
    if "expected_quotient_basis" in task and list(quotient) != task[
        "expected_quotient_basis"
    ]:
        raise RuntimeError("coupled uu quotient basis changed")
    expected_weight = (
        task["full_group_homogeneous_orbit_size"] * (1 << len(gauge))
    )
    if expected_weight != task["raw_weight_per_gauge_coset"]:
        raise RuntimeError("raw coset weight does not match orbit-gauge data")

    gauge_vectors = tuple(
        gf2_apply_linear_map(gauge, coordinates)
        for coordinates in range(1 << len(gauge))
    )
    automaton = WeightAutomaton(full_signature, minimal, slots)
    categories = Counter()
    category_weights = Counter()
    coset_rows = []
    weight_checks = 0
    top_checks = 0
    seen_indices = set()
    for residual in task["theory_residual_cosets"]:
        quotient_index = residual["gauge_coset_index"]
        if quotient_index in seen_indices:
            raise RuntimeError("theory artifact duplicated a gauge coset")
        seen_indices.add(quotient_index)
        canonical = gf2_apply_linear_map(quotient, quotient_index)
        if canonical != residual["canonical_tail_bits"]:
            raise RuntimeError("theory residual canonical tail changed")
        raw_tails = tuple(
            canonical ^ gauge_vector
            for gauge_vector in gauge_vectors
        )

        witness_tail = None
        positive_weight = None
        top_dimensions = None
        if 0 in raw_tails:
            category = "path_length_graded"
            witness_tail = 0
            positive_weight = [1] * ARROW_COUNT
        else:
            for tail_bits in raw_tails:
                weight_checks += 1
                weight = automaton.weight(tail_bits)
                if weight is not None:
                    witness_tail = tail_bits
                    positive_weight = list(weight)
                    break
            if witness_tail is not None:
                category = "positive_weight"
            else:
                for tail_bits in raw_tails:
                    top_checks += 1
                    tests = gf2_quadratic_top_test_dimensions(
                        minimal,
                        slots,
                        tail_bits,
                        ARROWS,
                    )
                    if any(tests):
                        witness_tail = tail_bits
                        top_dimensions = list(tests)
                        break
                category = (
                    "quadratic_top_socle"
                    if witness_tail is not None
                    else "residual"
                )

        categories[category] += 1
        category_weights[category] += task[
            "raw_weight_per_gauge_coset"
        ]
        coset_rows.append(
            {
                "source_kind": task["source_kind"],
                "anchor_name": task["anchor_name"],
                "homogeneous_orbit_index": task[
                    "homogeneous_orbit_index"
                ],
                "theory_source_gauge_coset_index": quotient_index,
                "canonical_tail_bits": canonical,
                "theory_residual_record": residual,
                "raw_weight": task["raw_weight_per_gauge_coset"],
                "category": category,
                "witness_tail_bits": witness_tail,
                "positive_integral_weight": positive_weight,
                "top_test_dimensions": top_dimensions,
            }
        )

    if sum(categories.values()) != len(task["theory_residual_cosets"]):
        raise RuntimeError("downstream screen did not partition its input")
    return {
        "source_kind": task["source_kind"],
        "anchor_name": task["anchor_name"],
        "homogeneous_orbit_index": task["homogeneous_orbit_index"],
        "signature": task["signature"],
        "full_group_homogeneous_orbit_size": task[
            "full_group_homogeneous_orbit_size"
        ],
        "homogeneous_stabilizer_order": task[
            "homogeneous_stabilizer_order"
        ],
        "raw_tail_dimension": len(slots),
        "arrow_gauge_basis": list(gauge),
        "arrow_gauge_rank": len(gauge),
        "tail_quotient_basis": list(quotient),
        "tail_quotient_dimension": len(quotient),
        "theory_residual_coset_count": len(
            task["theory_residual_cosets"]
        ),
        "raw_weight_per_gauge_coset": task[
            "raw_weight_per_gauge_coset"
        ],
        "input_raw_weight": (
            len(task["theory_residual_cosets"])
            * task["raw_weight_per_gauge_coset"]
        ),
        "screen_category_gauge_cosets": dict(categories),
        "screen_category_raw_weights": dict(category_weights),
        "cosets": coset_rows,
        "positive_weight_checks": weight_checks,
        "quadratic_top_checks": top_checks,
        "weight_row_space_count": len(automaton.weights),
        "elapsed_seconds": time.monotonic() - started,
    }


def select_pilot_tasks(tasks, per_anchor_limit):
    if per_anchor_limit is None:
        return tasks
    counts = Counter()
    selected = []
    for task in tasks:
        anchor = task["anchor_name"]
        if counts[anchor] >= per_anchor_limit:
            continue
        selected.append(task)
        counts[anchor] += 1
    return selected


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--five-split", required=True, type=Path)
    parser.add_argument("--five-homogeneous", required=True, type=Path)
    parser.add_argument("--uu-split", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument(
        "--per-anchor-limit",
        type=int,
        default=None,
        help="pilot: screen at most this many active rows per anchor",
    )
    args = parser.parse_args()

    five_split_path = resolve(args.five_split)
    five_homogeneous_path = resolve(args.five_homogeneous)
    uu_split_path = resolve(args.uu_split)
    output_path = resolve(args.output)
    five_split = json.loads(
        five_split_path.read_text(encoding="utf-8")
    )
    five_homogeneous = json.loads(
        five_homogeneous_path.read_text(encoding="utf-8")
    )
    uu_split = json.loads(
        uu_split_path.read_text(encoding="utf-8")
    )

    all_tasks = [
        *five_anchor_tasks(five_split, five_homogeneous),
        *uu_tasks(uu_split),
    ]
    total_cosets = sum(
        len(task["theory_residual_cosets"]) for task in all_tasks
    )
    if total_cosets != EXPECTED_INPUT_COSETS:
        raise RuntimeError(
            f"theory residual scope {total_cosets} "
            f"!= {EXPECTED_INPUT_COSETS}"
        )
    tasks = select_pilot_tasks(all_tasks, args.per_anchor_limit)
    started = time.monotonic()
    rows = [screen_task(task) for task in tasks]
    elapsed = time.monotonic() - started

    categories = Counter()
    category_weights = Counter()
    for row in rows:
        categories.update(row["screen_category_gauge_cosets"])
        category_weights.update(row["screen_category_raw_weights"])
    selected_cosets = sum(
        row["theory_residual_coset_count"] for row in rows
    )
    selected_raw_tail_assignments = sum(
        row["theory_residual_coset_count"]
        * (1 << row["arrow_gauge_rank"])
        for row in rows
    )
    total_raw_tail_assignments = sum(
        len(task["theory_residual_cosets"])
        * (1 << task["expected_gauge_rank"])
        for task in all_tasks
    )
    projected_seconds = (
        elapsed * total_raw_tail_assignments
        / selected_raw_tail_assignments
        if selected_raw_tail_assignments
        else 0.0
    )
    complete = len(tasks) == len(all_tasks)
    result = {
        "artifact": (
            "direct-(4,2)-P6-theory-residual-cheap-tail-screen"
        ),
        "status": (
            "exact-before-homogeneous-stabilizer"
            if complete
            else "bounded-pilot"
        ),
        "complete": complete,
        "field": "GF(2)",
        "module_scope": (
            "presentation-level path/weight/top-socle screens; "
            "no QPA"
        ),
        "screen_order": [
            "characteristic-free T-split (input artifacts)",
            "path_length_graded",
            "positive_weight",
            "quadratic_top_socle",
            "residual",
        ],
        "sources": {
            "five_split": str(five_split_path.relative_to(ROOT)),
            "five_homogeneous": str(
                five_homogeneous_path.relative_to(ROOT)
            ),
            "uu_split": str(uu_split_path.relative_to(ROOT)),
        },
        "full_scope": {
            "active_homogeneous_row_count": len(all_tasks),
            "theory_residual_gauge_coset_count": total_cosets,
            "raw_tail_assignment_count": total_raw_tail_assignments,
        },
        "selected_scope": {
            "per_anchor_limit": args.per_anchor_limit,
            "active_homogeneous_row_count": len(rows),
            "theory_residual_gauge_coset_count": selected_cosets,
            "raw_tail_assignment_count": selected_raw_tail_assignments,
        },
        "screen_category_gauge_cosets": dict(categories),
        "screen_category_raw_weights": dict(category_weights),
        "final_residual_gauge_coset_count": categories["residual"],
        "rows": rows,
        "elapsed_seconds": elapsed,
        "empirical_projected_full_seconds": projected_seconds,
        "passes_10_minute_gate": projected_seconds < 600,
        "peak_rss_mib": peak_rss_mib(),
        "program": str(Path(__file__).resolve().relative_to(ROOT)),
    }
    output_path.write_text(
        json.dumps(result, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                key: result[key]
                for key in (
                    "status",
                    "complete",
                    "full_scope",
                    "selected_scope",
                    "screen_category_gauge_cosets",
                    "screen_category_raw_weights",
                    "final_residual_gauge_coset_count",
                    "elapsed_seconds",
                    "empirical_projected_full_seconds",
                    "passes_10_minute_gate",
                    "peak_rss_mib",
                )
            },
            indent=2,
        )
    )
    print(f"output: {output_path}")


if __name__ == "__main__":
    main()
