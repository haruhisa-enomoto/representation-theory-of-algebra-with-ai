#!/usr/bin/env python3
"""Exact cubic-arrow gauge and terminal transgressions for direct-(3,2) P3."""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_nullspace,
    gf2_primal_representatives_dual_to,
    gf2_span,
    gf2_standard_basis,
    gf2_tensor_subspace,
)


ARROWS = (3, 2)
PROFILE_INDEX = 3


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def coordinates_in_basis(value: int, basis: tuple[int, ...]) -> int:
    for coordinates in range(1 << len(basis)):
        if gf2_apply_linear_map(basis, coordinates) == value:
            return coordinates
    raise ValueError("vector does not lie in the supplied basis")


def substitute_arrow(
    relation: int,
    *,
    relation_start: int,
    relation_degree: int,
    arrow_start: int,
    arrow_index: int,
    lift: int,
    lift_degree: int,
) -> int:
    """Substitute one filtered arrow lift into every matching occurrence."""

    old_words = bipartite_words(ARROWS, relation_start, relation_degree)
    lift_words = bipartite_words(ARROWS, arrow_start, lift_degree)
    target_degree = relation_degree + lift_degree - 1
    target_words = bipartite_words(ARROWS, relation_start, target_degree)
    target_index = {word: index for index, word in enumerate(target_words)}
    answer = 0
    for relation_word_index, word in enumerate(old_words):
        if not relation >> relation_word_index & 1:
            continue
        vertex = relation_start
        for position, local_arrow in enumerate(word):
            if vertex == arrow_start and local_arrow == arrow_index:
                for lift_word_index, lift_word in enumerate(lift_words):
                    if lift >> lift_word_index & 1:
                        changed = (
                            word[:position] + lift_word + word[position + 1 :]
                        )
                        answer ^= 1 << target_index[changed]
            vertex = 1 - vertex
    return answer


def deserialize_signature(serialized: list[dict]) -> tuple:
    signature = tuple(
        (
            tuple(layer["h0_basis"]),
            tuple(layer["h1_basis"]),
        )
        for layer in serialized
    )
    if len(signature) != 4:
        raise ValueError("P3 must have four nonzero homogeneous layers")
    return (*signature, ((), ()))


def tail_slots(signature: tuple, minimal: tuple) -> tuple[dict, ...]:
    slots = []
    for start in (0, 1):
        dual = signature[3][start]
        primal = gf2_primal_representatives_dual_to(
            dual,
            len(bipartite_words(ARROWS, start, 4)),
        )
        if len(primal) != (1 if start == 0 else 2):
            raise RuntimeError("unexpected P3 quartic quotient dimension")
        if not all(
            dot(covector, representative) == (i == j)
            for i, covector in enumerate(dual)
            for j, representative in enumerate(primal)
        ):
            raise RuntimeError("quartic primal/dual representatives do not pair")
        for relation_index, relation in enumerate(minimal[1][start]):
            for target_index, representative in enumerate(primal):
                slots.append(
                    {
                        "degree": 2,
                        "start": start,
                        "relation_index": relation_index,
                        "relation": relation,
                        "target_degree": 4,
                        "target_index": target_index,
                        "target_representative": representative,
                    }
                )
    if len(slots) != 12:
        raise RuntimeError("P3 must have twelve projected tail coordinates")
    return tuple(slots)


def recover_b_line(signature: tuple) -> int:
    """Recover the repeated exterior covector b from F=kb tensor L."""

    full_u = gf2_canonical_basis(gf2_standard_basis(3))
    f_space = signature[1][1]
    candidates = []
    for b_vector in range(1, 1 << 2):
        row = gf2_tensor_subspace((b_vector,), full_u, 3)
        if gf2_canonical_basis((*row, *f_space)) == row:
            candidates.append(b_vector)
    if len(candidates) != 1:
        raise RuntimeError("P3 quotient flag does not determine a unique b-line")
    return candidates[0]


def transgression_data(
    tail_bits: int,
    *,
    slots: tuple[dict, ...],
    relation_spaces: tuple[tuple[int, ...], tuple[int, ...]],
    d_spaces: tuple[tuple[int, ...], tuple[int, ...]],
) -> dict[str, object]:
    """Evaluate both terminal transgressions of equations (26)--(28)."""

    slot_lookup = {
        (
            slot["start"],
            slot["relation_index"],
            slot["target_index"],
        ): slot_index
        for slot_index, slot in enumerate(slots)
    }
    output_dimensions = (1, 2)
    signatures = []
    ranks = []
    for start in (0, 1):
        outputs = []
        for vector in d_spaces[start]:
            relation_coordinates = coordinates_in_basis(
                vector,
                relation_spaces[start],
            )
            output = 0
            for relation_index in range(len(relation_spaces[start])):
                if not relation_coordinates >> relation_index & 1:
                    continue
                for target_index in range(output_dimensions[start]):
                    slot_index = slot_lookup[
                        (start, relation_index, target_index)
                    ]
                    if tail_bits >> slot_index & 1:
                        output ^= 1 << target_index
            outputs.append(output)
        ranks.append(len(gf2_canonical_basis(outputs)))
        packed = sum(
            output << (output_dimensions[start] * index)
            for index, output in enumerate(outputs)
        )
        signatures.append(packed)

    tau0_rank, tau1_rank = ranks
    a_survives = tau0_rank == 0
    aop_survives = tau1_rank <= 1
    conditional_category = (
        "both_conditional_summands"
        if a_survives and aop_survives
        else "a_conditional_summand_only"
        if a_survives
        else "aop_conditional_summand_only"
        if aop_survives
        else "both_terminal_defects_filled"
    )
    return {
        "tau0_restriction_signature": signatures[0],
        "tau1_restriction_signature": signatures[1],
        "tau0_restriction_rank": tau0_rank,
        "tau1_restriction_rank": tau1_rank,
        "a_terminal_cokernel_transgression_rank": 2 * tau0_rank,
        "aop_terminal_cokernel_transgression_rank": tau1_rank,
        "a_terminal_residual_dimension": 2 - 2 * tau0_rank,
        "aop_terminal_residual_dimension": 2 - tau1_rank,
        "conditional_category": conditional_category,
    }


def gauge_for_orbit(
    orbit_index: int,
    serialized: list[dict],
    grading_assignments: list[dict],
) -> dict[str, object]:
    signature = deserialize_signature(serialized)
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = tail_slots(signature, minimal)
    relation_spaces = (minimal[1][0], minimal[1][1])

    b_vector = recover_b_line(signature)
    y0 = gf2_nullspace((b_vector,), 2)
    full_x = gf2_canonical_basis(gf2_standard_basis(3))
    d0 = gf2_tensor_subspace(full_x, y0, 2)
    d1 = gf2_tensor_subspace(y0, full_x, 3)
    d_spaces = (d0, d1)
    if [len(space) for space in d_spaces] != [3, 3]:
        raise RuntimeError("both terminal cancellation spaces must have dimension 3")
    if any(
        vector not in gf2_span(relation_spaces[start])
        for start in (0, 1)
        for vector in d_spaces[start]
    ):
        raise RuntimeError("terminal cancellation space is not quadratic-relational")

    columns = []
    parameters = []
    lift_degree = 3
    for arrow_start in (0, 1):
        quotient_lifts = gf2_primal_representatives_dual_to(
            signature[lift_degree - 1][arrow_start],
            len(bipartite_words(ARROWS, arrow_start, lift_degree)),
        )
        for arrow_index in range(ARROWS[arrow_start]):
            for lift_index, lift in enumerate(quotient_lifts):
                column = 0
                for slot_index, slot in enumerate(slots):
                    variation = substitute_arrow(
                        slot["relation"],
                        relation_start=slot["start"],
                        relation_degree=slot["degree"],
                        arrow_start=arrow_start,
                        arrow_index=arrow_index,
                        lift=lift,
                        lift_degree=lift_degree,
                    )
                    dual = signature[3][slot["start"]]
                    if dot(dual[slot["target_index"]], variation):
                        column |= 1 << slot_index
                columns.append(column)
                parameters.append(
                    {
                        "lift_degree": lift_degree,
                        "arrow_start": arrow_start,
                        "arrow_index": arrow_index,
                        "lift_index": lift_index,
                        "lift_representative": lift,
                        "tail_delta": column,
                    }
                )
    if len(parameters) != 14:
        raise RuntimeError("P3 must have fourteen cubic arrow-lift parameters")

    gauge_basis = gf2_canonical_basis(columns)
    translations = gf2_span(gauge_basis)
    by_tail = {row["tail_bits"]: row["category"] for row in grading_assignments}
    if len(by_tail) != 1 << len(slots):
        raise RuntimeError("grading rows do not cover the P3 tail box")

    transgression_by_tail = {
        tail_bits: transgression_data(
            tail_bits,
            slots=slots,
            relation_spaces=relation_spaces,
            d_spaces=d_spaces,
        )
        for tail_bits in by_tail
    }
    gauge_transgression_vectors = []
    for translation in gauge_basis:
        data = transgression_by_tail[translation]
        gauge_transgression_vectors.append(
            data["tau0_restriction_signature"]
            | (data["tau1_restriction_signature"] << 3)
        )
    gauge_transgression_basis = gf2_canonical_basis(
        gauge_transgression_vectors
    )

    cosets: dict[int, list[tuple[int, str]]] = {}
    for tail_bits, category in by_tail.items():
        representative = min(tail_bits ^ translation for translation in translations)
        cosets.setdefault(representative, []).append((tail_bits, category))

    support_gauge_exclusive_assignment_counts = Counter()
    support_gauge_coset_category_counts = Counter()
    assignment_transgression_rank_counts = Counter()
    assignment_conditional_counts = Counter()
    support_by_transgression_rank = Counter()
    coset_transgression_rank_set_counts = Counter()
    coset_conditional_set_counts = Counter()
    coset_terminal_availability_counts = Counter()
    residual_coset_terminal_availability_counts = Counter()
    residual_assignment_terminal_availability_counts = Counter()
    support_gauge_residual_representatives = []
    constant_rank_residual_representatives = []
    transgression_constant_on_cosets = True
    for tail_bits, category in by_tail.items():
        transgression = transgression_by_tail[tail_bits]
        rank_key = (
            f"{transgression['tau0_restriction_rank']},"
            f"{transgression['tau1_restriction_rank']}"
        )
        assignment_transgression_rank_counts[rank_key] += 1
        assignment_conditional_counts[transgression["conditional_category"]] += 1
        support_by_transgression_rank[f"{category}|{rank_key}"] += 1

    for representative, members in sorted(cosets.items()):
        categories = {category for _tail_bits, category in members}
        covered = bool(categories & {"positive_weight", "saorin_guard_only"})
        coset_category = (
            "positive_weight"
            if "positive_weight" in categories
            else "saorin_guard_only"
            if "saorin_guard_only" in categories
            else "residual"
        )
        support_gauge_coset_category_counts[coset_category] += 1
        for _tail_bits, category in members:
            support_gauge_exclusive_assignment_counts[
                category
                if category != "neither"
                else "arrow_gauge_only"
                if covered
                else "residual"
            ] += 1

        transgressions = [
            transgression_by_tail[tail_bits] for tail_bits, _category in members
        ]
        signatures = {
            (
                data["tau0_restriction_signature"],
                data["tau1_restriction_signature"],
            )
            for data in transgressions
        }
        if len(signatures) != 1:
            transgression_constant_on_cosets = False
        rank_keys = {
            (
                f"{data['tau0_restriction_rank']},"
                f"{data['tau1_restriction_rank']}"
            )
            for data in transgressions
        }
        rank_set_key = ";".join(sorted(rank_keys))
        conditional_set = {
            data["conditional_category"] for data in transgressions
        }
        conditional_set_key = ";".join(sorted(conditional_set))
        coset_transgression_rank_set_counts[rank_set_key] += 1
        coset_conditional_set_counts[conditional_set_key] += 1

        a_available = any(
            data["tau0_restriction_rank"] == 0 for data in transgressions
        )
        aop_available = any(
            data["tau1_restriction_rank"] <= 1 for data in transgressions
        )
        terminal_availability = (
            "both_orientations"
            if a_available and aop_available
            else "a_only"
            if a_available
            else "aop_only"
            if aop_available
            else "constant_rank_filled"
        )
        coset_terminal_availability_counts[terminal_availability] += 1
        if not covered:
            representative_data = transgression_by_tail[representative]
            record = {
                "canonical_tail_bits": representative,
                "terminal_availability": terminal_availability,
                "transgression_rank_set": sorted(rank_keys),
                "conditional_category_set": sorted(conditional_set),
                **representative_data,
            }
            support_gauge_residual_representatives.append(record)
            residual_coset_terminal_availability_counts[
                terminal_availability
            ] += 1
            residual_assignment_terminal_availability_counts[
                terminal_availability
            ] += len(members)
            if terminal_availability == "constant_rank_filled":
                constant_rank_residual_representatives.append(record)

    return {
        "profile_index": PROFILE_INDEX,
        "graded_orbit_index": orbit_index,
        "tail_coordinate_count": len(slots),
        "arrow_lift_parameter_count": len(parameters),
        "nonzero_arrow_lift_parameters": [
            parameter for parameter in parameters if parameter["tail_delta"]
        ],
        "gauge_basis": list(gauge_basis),
        "gauge_rank": len(gauge_basis),
        "tail_coset_count": len(cosets),
        "repeated_exterior_covector_b": b_vector,
        "y0_basis": list(y0),
        "d0_basis": list(d0),
        "d1_basis": list(d1),
        "gauge_transgression_basis": list(gauge_transgression_basis),
        "gauge_transgression_rank": len(gauge_transgression_basis),
        "transgression_constant_on_gauge_cosets": (
            transgression_constant_on_cosets
        ),
        "support_gauge_exclusive_assignment_counts": dict(
            sorted(support_gauge_exclusive_assignment_counts.items())
        ),
        "support_gauge_coset_category_counts": dict(
            sorted(support_gauge_coset_category_counts.items())
        ),
        "assignment_transgression_rank_counts": dict(
            sorted(assignment_transgression_rank_counts.items())
        ),
        "assignment_conditional_counts": dict(
            sorted(assignment_conditional_counts.items())
        ),
        "support_by_transgression_rank": dict(
            sorted(support_by_transgression_rank.items())
        ),
        "coset_transgression_rank_set_counts": dict(
            sorted(coset_transgression_rank_set_counts.items())
        ),
        "coset_conditional_set_counts": dict(
            sorted(coset_conditional_set_counts.items())
        ),
        "coset_terminal_availability_counts": dict(
            sorted(coset_terminal_availability_counts.items())
        ),
        "residual_coset_terminal_availability_counts": dict(
            sorted(residual_coset_terminal_availability_counts.items())
        ),
        "residual_assignment_terminal_availability_counts": dict(
            sorted(residual_assignment_terminal_availability_counts.items())
        ),
        "support_gauge_residual_coset_representatives": (
            support_gauge_residual_representatives
        ),
        "constant_rank_residual_coset_representatives": (
            constant_rank_residual_representatives
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--orbits", required=True, type=Path)
    parser.add_argument("--gradings", required=True, type=Path)
    parser.add_argument("--limit-orbits", type=int)
    args = parser.parse_args()
    started = time.monotonic()
    orbit_source = json.loads(args.orbits.read_text(encoding="utf-8"))
    grading_source = json.loads(args.gradings.read_text(encoding="utf-8"))
    profile = orbit_source["profiles"][0]
    if profile["profile_index"] != PROFILE_INDEX:
        raise ValueError("orbit input is not direct-(3,2) P3")
    representatives = profile["terminal_orbit_representatives"]
    if args.limit_orbits is not None:
        if not 1 <= args.limit_orbits <= len(representatives):
            raise ValueError("--limit-orbits lies outside the orbit list")
        representatives = representatives[: args.limit_orbits]
    grading_lookup = {
        row["graded_orbit_index"]: row["assignments"]
        for row in grading_source["orbits"]
    }
    rows = [
        gauge_for_orbit(
            orbit_index,
            orbit["signature"],
            grading_lookup[orbit_index],
        )
        for orbit_index, orbit in enumerate(representatives, start=1)
    ]

    def total(field: str) -> Counter:
        return sum((Counter(row[field]) for row in rows), Counter())

    support_gauge_exclusive = total(
        "support_gauge_exclusive_assignment_counts"
    )
    support_gauge_cosets = total("support_gauge_coset_category_counts")
    assignment_transgression = total("assignment_transgression_rank_counts")
    assignment_conditional = total("assignment_conditional_counts")
    coset_transgression_sets = total("coset_transgression_rank_set_counts")
    coset_conditional_sets = total("coset_conditional_set_counts")
    coset_terminal_availability = total(
        "coset_terminal_availability_counts"
    )
    residual_terminal_availability = total(
        "residual_coset_terminal_availability_counts"
    )
    residual_assignment_availability = total(
        "residual_assignment_terminal_availability_counts"
    )
    residual_labels = [
        {
            "graded_orbit_index": row["graded_orbit_index"],
            **representative,
        }
        for row in rows
        for representative in row[
            "support_gauge_residual_coset_representatives"
        ]
    ]
    constant_rank_residual_labels = [
        {
            "graded_orbit_index": row["graded_orbit_index"],
            **representative,
        }
        for row in rows
        for representative in row[
            "constant_rank_residual_coset_representatives"
        ]
    ]
    assignment_count = sum(support_gauge_exclusive.values())
    coset_count = sum(support_gauge_cosets.values())
    residual_coset_count = support_gauge_cosets["residual"]
    if sum(residual_terminal_availability.values()) != residual_coset_count:
        raise RuntimeError("terminal annotations do not cover residual cosets")
    if len(residual_labels) != residual_coset_count:
        raise RuntimeError("residual labels do not cover residual cosets")
    print(
        json.dumps(
            {
                "field": "GF(2)",
                "direct_arrows": list(ARROWS),
                "profile_index": PROFILE_INDEX,
                "scope_reason": (
                    "P3 has first zero quotient layer degree five; cubic arrow "
                    "lifts give the complete linear action on quadratic-to-"
                    "quartic tails, while double-lift and quartic-tail "
                    "substitutions land in zero degree at least five"
                ),
                "terminal_transgression_source": (
                    "equations (25)--(28) of the direct-(3,2) theory scratch "
                    "handoff"
                ),
                "graded_orbit_count": len(rows),
                "complete_four_orbit_scope": len(rows) == 4,
                "tail_assignment_count": assignment_count,
                "tail_coset_count": coset_count,
                "support_gauge_exclusive_assignment_counts": dict(
                    sorted(support_gauge_exclusive.items())
                ),
                "support_gauge_coset_category_counts": dict(
                    sorted(support_gauge_cosets.items())
                ),
                "assignment_transgression_rank_counts": dict(
                    sorted(assignment_transgression.items())
                ),
                "assignment_conditional_counts": dict(
                    sorted(assignment_conditional.items())
                ),
                "coset_transgression_rank_set_counts": dict(
                    sorted(coset_transgression_sets.items())
                ),
                "coset_conditional_set_counts": dict(
                    sorted(coset_conditional_sets.items())
                ),
                "coset_terminal_availability_counts": dict(
                    sorted(coset_terminal_availability.items())
                ),
                "residual_coset_count": residual_coset_count,
                "residual_coset_terminal_availability_counts": dict(
                    sorted(residual_terminal_availability.items())
                ),
                "residual_assignment_terminal_availability_counts": dict(
                    sorted(residual_assignment_availability.items())
                ),
                "constant_rank_residual_coset_count": len(
                    constant_rank_residual_labels
                ),
                "transgression_constant_on_every_gauge_coset": all(
                    row["transgression_constant_on_gauge_cosets"] for row in rows
                ),
                "terminal_annotation_warning": (
                    "A/Aop terminal defect availability records conditional "
                    "mixed-simple summands only; it is not a same-algebra "
                    "recurrence and does not exclude finite global dimension"
                ),
                "residual_labels": residual_labels,
                "constant_rank_residual_labels": constant_rank_residual_labels,
                "rows": rows,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
