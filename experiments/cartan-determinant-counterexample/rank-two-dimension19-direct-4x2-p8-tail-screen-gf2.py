#!/usr/bin/env python3
"""Exact tail/gauge screen for selected direct-(4,2) P8 flags over GF(2)."""

from __future__ import annotations

import argparse
import json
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
    gf2_span,
    gf2_tensor,
    gf2_universal_bipartite_next,
    positive_integral_weight,
)


ARROWS = (4, 2)
ARROW_COUNT = sum(ARROWS)
H1 = ((1, 2, 4, 8), (1, 2))
ZERO = ((), ())


def is_subspace(left, right) -> bool:
    return gf2_canonical_basis((*right, *left)) == right


def synthetic_signature():
    """Return one exact P8 quotient-dual flag in transparent tensor form."""

    u0, u1, u2 = 1, 2, 4
    b = 1
    q = gf2_tensor(gf2_tensor(b, u0, 4), b, 2)
    plane_l = (u0, u1)
    e_space = gf2_canonical_basis(
        gf2_tensor(value, b, 2) for value in (u0, u1, u2)
    )
    f_space = gf2_canonical_basis(
        gf2_tensor(b, value, 4) for value in plane_l
    )
    p_space = gf2_canonical_basis(
        (
            *(
                gf2_tensor(
                    gf2_tensor(u0, b, 2),
                    value,
                    4,
                )
                for value in plane_l
            ),
            gf2_tensor(gf2_tensor(u1, b, 2), u0, 4),
        )
    )
    q_space = (q,)
    w1_space = gf2_canonical_basis(
        gf2_tensor(q, value, 4) for value in plane_l
    )
    signature = (
        (e_space, f_space),
        (p_space, q_space),
        ((), w1_space),
    )
    universal3 = gf2_universal_bipartite_next(
        signature[0],
        ARROWS,
        2,
    )
    universal4 = gf2_universal_bipartite_next(
        signature[1],
        ARROWS,
        3,
    )
    if (
        not is_subspace(p_space, universal3[0])
        or not is_subspace(q_space, universal3[1])
        or not is_subspace(w1_space, universal4[1])
    ):
        raise RuntimeError("synthetic P8 flag violates quotient-dual incidence")
    return signature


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
                    tuple(vector[index] - base[index] for index in range(6))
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
            self.weights[state] = positive_integral_weight(state, 6)
        return self.weights[state]


def deserialize_signature(serialized):
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in serialized
    )


def homogeneous_invariants(signature):
    e_space = signature[0][0]
    e_values = gf2_span(e_space)
    e0 = gf2_canonical_basis(
        value
        for value in range(1, 1 << 4)
        if gf2_tensor(value, 1, 2) in e_values
    )
    left_slices = []
    for tensor in e_space:
        for right in range(2):
            left_slices.append(
                sum(
                    ((tensor >> (2 * left + right)) & 1) << left
                    for left in range(4)
                )
            )
    return {
        "e0_dimension": len(e0),
        "e_left_support_rank": len(gf2_canonical_basis(left_slices)),
    }


def analyze_signature(signature, label: str):
    started = time.monotonic()
    full_signature = (H1, *signature, ZERO)
    if [list(map(len, layer)) for layer in full_signature] != [
        [4, 2],
        [3, 2],
        [3, 1],
        [0, 2],
        [0, 0],
    ]:
        raise RuntimeError("input is not the canonical P8 layer profile")
    minimal = gf2_minimal_bipartite_relation_layers(
        full_signature,
        ARROWS,
    )
    if tuple(map(len, minimal[1])) != (5, 6):
        raise RuntimeError("P8 quadratic relation dimensions changed")
    slots = gf2_bipartite_tail_slots(
        full_signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    if (
        len(slots) != 12
        or any(slot.degree != 2 or slot.start != 1 for slot in slots)
    ):
        raise RuntimeError("P8 should have twelve start-one quadratic tails")
    gauge = gf2_bipartite_arrow_lift_gauge_basis(
        full_signature,
        ARROWS,
        slots,
    )
    quotient = gf2_complement_basis(
        tuple(1 << index for index in range(len(slots))),
        gauge,
    )

    automaton = WeightAutomaton(full_signature, minimal, slots)
    gauge_vectors = tuple(
        gf2_apply_linear_map(gauge, coordinates)
        for coordinates in range(1 << len(gauge))
    )
    category = Counter()
    side_masks = Counter()
    residuals = []
    for quotient_coordinates in range(1 << len(quotient)):
        representative = gf2_apply_linear_map(
            quotient,
            quotient_coordinates,
        )
        if quotient_coordinates == 0:
            category["path_length_graded"] += 1
            side_masks["0"] += 1
            continue
        has_weight = False
        side_mask = 0
        for gauge_vector in gauge_vectors:
            tail_bits = representative ^ gauge_vector
            if automaton.weight(tail_bits) is not None:
                has_weight = True
                break
            tests = gf2_quadratic_top_test_dimensions(
                minimal,
                slots,
                tail_bits,
                ARROWS,
            )
            side_mask |= sum(
                (dimension != 0) << index
                for index, dimension in enumerate(tests)
            )
        if has_weight:
            name = "positive_weight"
        elif side_mask:
            name = "quadratic_top_socle"
        else:
            name = "residual"
            residuals.append(
                {
                    "gauge_coset_index": quotient_coordinates,
                    "canonical_tail_bits": representative,
                    "top_side_mask": side_mask,
                }
            )
        category[name] += 1
        side_masks[str(side_mask)] += 1
    return {
        "label": label,
        "homogeneous_invariants": homogeneous_invariants(signature),
        "minimal_relation_dimensions": [
            list(map(len, layer)) for layer in minimal
        ],
        "raw_tail_dimension": len(slots),
        "tail_slot_degrees_and_starts": sorted(
            Counter((slot.degree, slot.start) for slot in slots).items()
        ),
        "admissibility_equation_rank": 0,
        "admissibility_reason": (
            "all visible tails are quadratic-to-quartic; multiplying a tail "
            "into a critical overlap lands in H5=0"
        ),
        "arrow_gauge_rank": len(gauge),
        "arrow_gauge_basis": list(gauge),
        "tail_quotient_dimension": len(quotient),
        "tail_quotient_basis": list(quotient),
        "tail_gauge_coset_count": 1 << len(quotient),
        "raw_tail_count": 1 << len(slots),
        "screen_category_gauge_cosets": dict(category),
        "residual_gauge_cosets": residuals,
        "top_side_mask_distribution": dict(side_masks),
        "positive_row_space_count": len(automaton.weights),
        "elapsed_seconds": time.monotonic() - started,
    }


def load_signatures(path: Path, indices):
    source = json.loads(path.read_text(encoding="utf-8"))
    rows = source["homogeneous_orbits"]
    if indices is None:
        selected = rows[:3]
    else:
        by_index = {
            row["homogeneous_orbit_index"]: row for row in rows
        }
        selected = [by_index[index] for index in indices]
    return [
        (
            deserialize_signature(row["signature"]),
            f"homogeneous_orbit_{row['homogeneous_orbit_index']}",
        )
        for row in selected
    ]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--homogeneous", type=Path)
    parser.add_argument("--indices")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    indices = (
        [int(value) for value in args.indices.split(",")]
        if args.indices
        else None
    )
    inputs = [(synthetic_signature(), "synthetic")]
    if args.homogeneous:
        inputs.extend(load_signatures(args.homogeneous, indices))
    started = time.monotonic()
    rows = [
        analyze_signature(signature, label)
        for signature, label in inputs
    ]
    result = {
        "artifact": "dimension19-direct4x2-p8-tail-screen-gf2",
        "status": "exact_for_selected_homogeneous_representatives",
        "field": "GF(2)",
        "direct_arrows": [4, 2],
        "profile_index": 8,
        "layers": [[4, 2], [3, 2], [3, 1], [0, 2], [0, 0]],
        "selected_count": len(rows),
        "rows": rows,
        "elapsed_seconds": time.monotonic() - started,
    }
    encoded = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.write_text(encoded + "\n", encoding="utf-8")
        print(
            json.dumps(
                {
                    "output": str(args.output),
                    "selected_count": len(rows),
                    "rows": [
                        {
                            "label": row["label"],
                            "gauge_rank": row["arrow_gauge_rank"],
                            "quotient_dimension": row[
                                "tail_quotient_dimension"
                            ],
                            "screen_categories": row[
                                "screen_category_gauge_cosets"
                            ],
                            "elapsed_seconds": row["elapsed_seconds"],
                        }
                        for row in rows
                    ],
                    "elapsed_seconds": result["elapsed_seconds"],
                },
                indent=2,
                sort_keys=True,
            )
        )
    else:
        print(encoded)


if __name__ == "__main__":
    main()
