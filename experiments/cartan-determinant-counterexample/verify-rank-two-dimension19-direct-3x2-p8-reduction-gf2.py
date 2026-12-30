#!/usr/bin/env python3
"""Independent reconstruction checks for the exact P8 reduction."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_nullspace,
    gf2_primal_representatives_dual_to,
    gf2_span,
    gf2_standard_basis,
    gf2_tensor_subspace,
    positive_integral_weight,
    saorin_guard_sequence,
)


ARROWS = (3, 2)
ARROW_COUNT = 5
CATEGORY_CODE = {
    "positive_weight": "P",
    "saorin_guard_only": "S",
    "neither": "N",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def tensor_pair(left: int, right: int, right_dimension: int) -> int:
    answer = 0
    for left_index in range(left.bit_length()):
        if left >> left_index & 1:
            answer ^= right << (left_index * right_dimension)
    return answer


def coordinates_in_basis(value: int, basis: tuple[int, ...]) -> int:
    for coordinates in range(1 << len(basis)):
        if gf2_apply_linear_map(basis, coordinates) == value:
            return coordinates
    raise RuntimeError("value lies outside an asserted subspace")


def arrow_count_vector(start: int, word: tuple[int, ...]) -> tuple[int, ...]:
    counts = [0] * ARROW_COUNT
    vertex = start
    for arrow_index in word:
        coordinate = arrow_index if vertex == 0 else ARROWS[0] + arrow_index
        counts[coordinate] += 1
        vertex = 1 - vertex
    return tuple(counts)


@lru_cache(maxsize=None)
def relation_support(start: int, degree: int, bits: int) -> tuple:
    return tuple(
        sorted(
            arrow_count_vector(start, word)
            for word_index, word in enumerate(
                bipartite_words(ARROWS, start, degree)
            )
            if bits >> word_index & 1
        )
    )


@lru_cache(maxsize=None)
def support_category(pattern: tuple) -> str:
    rref = equation_rref(pattern, ARROW_COUNT)
    if positive_integral_weight(rref, ARROW_COUNT) is not None:
        return "positive_weight"
    if saorin_guard_sequence(pattern, ARROW_COUNT) is not None:
        return "saorin_guard_only"
    return "neither"


def tail_slots(signature: tuple, minimal: tuple) -> tuple[dict, ...]:
    slots = []
    for start in (0, 1):
        target_basis = gf2_primal_representatives_dual_to(
            signature[3][start],
            len(bipartite_words(ARROWS, start, 4)),
        )
        for relation_index, _relation in enumerate(minimal[1][start]):
            for target in target_basis:
                slots.append(
                    {
                        "degree": 2,
                        "start": start,
                        "relation_index": relation_index,
                        "target_degree": 4,
                        "target_bits": target,
                    }
                )
    require(
        len(slots) == 8 and {slot["start"] for slot in slots} == {1},
        "independent P8 tail slots changed",
    )
    return tuple(slots)


def independently_classify_tail(
    tail_bits: int,
    signature: tuple,
    minimal: tuple,
    slots: tuple[dict, ...],
) -> str:
    additions: dict[tuple[int, int, int], list[tuple[int, int]]] = {}
    for slot_index, slot in enumerate(slots):
        if tail_bits >> slot_index & 1:
            additions.setdefault(
                (
                    int(slot["degree"]),
                    int(slot["start"]),
                    int(slot["relation_index"]),
                ),
                [],
            ).append((int(slot["target_degree"]), int(slot["target_bits"])))
    pattern = []
    for degree in range(2, len(signature) + 1):
        for start in (0, 1):
            for relation_index, leading_bits in enumerate(
                minimal[degree - 1][start]
            ):
                support = list(relation_support(start, degree, leading_bits))
                for target_degree, target_bits in additions.get(
                    (degree, start, relation_index),
                    (),
                ):
                    support.extend(
                        relation_support(start, target_degree, target_bits)
                    )
                if len(support) >= 2:
                    pattern.append(tuple(sorted(support)))
    return support_category(tuple(sorted(pattern)))


def canonical_gauge_representative(
    tail_bits: int,
    translations: frozenset[int],
) -> int:
    return min(tail_bits ^ translation for translation in translations)


def theory_data(signature: tuple, minimal: tuple) -> dict[str, int]:
    full_u = gf2_standard_basis(3)
    f_space = signature[1][1]
    b_candidates = [
        b_vector
        for b_vector in range(1, 4)
        if gf2_canonical_basis(
            (
                *gf2_tensor_subspace((b_vector,), full_u, 3),
                *f_space,
            )
        )
        == gf2_tensor_subspace((b_vector,), full_u, 3)
    ]
    require(len(b_candidates) == 1, "independent b-line recovery failed")
    b_vector = b_candidates[0]
    b_tensor_u = tuple(tensor_pair(b_vector, unit, 3) for unit in full_u)
    l_space = gf2_canonical_basis(
        coordinates_in_basis(vector, b_tensor_u) for vector in f_space
    )
    require(len(l_space) == 2, "independent L-plane recovery failed")

    e_space = signature[1][0]
    e_span = gf2_span(e_space)
    e0_space = gf2_canonical_basis(
        e_vector
        for e_vector in range(8)
        if tensor_pair(e_vector, b_vector, 2) in e_span
    )
    left_slices = []
    for tensor in e_space:
        for v_index in range(2):
            left_slices.append(
                sum(
                    ((tensor >> (2 * u_index + v_index)) & 1) << u_index
                    for u_index in range(3)
                )
            )
    left_support = gf2_canonical_basis(left_slices)
    z0_space = gf2_nullspace(l_space, 3)
    y0_space = gf2_nullspace((b_vector,), 2)
    require(
        len(z0_space) == len(y0_space) == 1,
        "independent annihilator recovery failed",
    )
    z0 = z0_space[0]
    y0 = y0_space[0]
    contractions = []
    for tensor in e_space:
        contraction = 0
        for u_index in range(3):
            if z0 >> u_index & 1:
                contraction ^= (tensor >> (2 * u_index)) & 3
        contractions.append(contraction)
    g_relation = tensor_pair(y0, z0, 3)
    return {
        "e0_dimension": len(e0_space),
        "left_support_dimension": len(left_support),
        "c_z0_dimension": len(gf2_canonical_basis(contractions)),
        "g_relation_coordinates": coordinates_in_basis(
            g_relation,
            minimal[1][1],
        ),
    }


def g_z0_is_zero(tail_bits: int, data: dict[str, int]) -> bool:
    output = 0
    relation_coordinates = data["g_relation_coordinates"]
    for relation_index in range(4):
        if relation_coordinates >> relation_index & 1:
            output ^= (tail_bits >> (2 * relation_index)) & 3
    return output == 0


def theory_category(
    gauge_representative: int,
    data: dict[str, int],
) -> str:
    if gauge_representative == 0:
        return "graded_same_simple_split"
    if data["e0_dimension"] == 3:
        return "e0_full_opposite_same_simple_split"
    if data["e0_dimension"] == 2 and data["left_support_dimension"] < 3:
        return "proper_left_support_same_simple_split"
    if (
        data["e0_dimension"] == 2
        and data["c_z0_dimension"] <= 1
        and g_z0_is_zero(gauge_representative, data)
    ):
        return "c_z0_and_g_z0_opposite_same_simple_split"
    return "theory_residual"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--orbits", required=True, type=Path)
    parser.add_argument("--result", required=True, type=Path)
    args = parser.parse_args()
    orbit_source = json.loads(args.orbits.read_text(encoding="utf-8"))
    result = json.loads(args.result.read_text(encoding="utf-8"))
    representatives = orbit_source["profiles"][0][
        "terminal_orbit_representatives"
    ]
    rows = result["orbits"]
    require(len(representatives) == len(rows) == 25, "P8 orbit count changed")
    require(
        sum(orbit["orbit_size"] for orbit in representatives) == 4851,
        "P8 homogeneous orbit weights do not total 4851",
    )

    raw_categories = Counter()
    initial_categories = Counter()
    filtered_categories = Counter()
    filtered_coset_weights = Counter()
    filtered_raw_weights = Counter()
    post_theory_counts = Counter()
    post_theory_cosets = Counter()
    post_theory_raw = Counter()
    uncovered = []
    for orbit_index, (orbit, row) in enumerate(
        zip(representatives, rows, strict=True),
        start=1,
    ):
        require(row["graded_orbit_index"] == orbit_index, "orbit indices changed")
        signature = tuple(
            (tuple(layer["h0_basis"]), tuple(layer["h1_basis"]))
            for layer in orbit["signature"]
        )
        signature = (*signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = tail_slots(signature, minimal)
        recorded_codes = row["raw_assignment_category_codes"]
        require(len(recorded_codes) == 256, "raw category code length changed")
        independent_codes = "".join(
            CATEGORY_CODE[
                independently_classify_tail(
                    tail_bits,
                    signature,
                    minimal,
                    slots,
                )
            ]
            for tail_bits in range(256)
        )
        require(
            independent_codes == recorded_codes,
            "independent support/guard classification disagrees",
        )
        code_counts = Counter(recorded_codes)
        per_orbit_raw = Counter(
            {
                "positive_weight": code_counts["P"],
                "saorin_guard_only": code_counts["S"],
                "neither": code_counts["N"],
            }
        )
        per_orbit_raw += Counter()
        require(
            dict(sorted(per_orbit_raw.items()))
            == row["raw_support_category_counts"],
            "per-orbit raw category counts disagree",
        )
        raw_categories.update(per_orbit_raw)

        gauge_basis = tuple(row["arrow_gauge_basis"])
        translations = gf2_span(gauge_basis)
        require(
            len(gauge_basis) == 3 and len(translations) == 8,
            "P8 gauge rank/order changed",
        )
        gauge_cosets = {
            canonical_gauge_representative(tail_bits, translations)
            for tail_bits in range(256)
        }
        require(len(gauge_cosets) == 32, "P8 gauge coset count changed")
        category_by_tail = {
            tail_bits: {
                "P": "positive_weight",
                "S": "saorin_guard_only",
                "N": "neither",
            }[recorded_codes[tail_bits]]
            for tail_bits in range(256)
        }
        coset_category = {}
        for representative in gauge_cosets:
            categories = {
                category_by_tail[representative ^ translation]
                for translation in translations
            }
            coset_category[representative] = (
                "positive_weight"
                if "positive_weight" in categories
                else "saorin_guard_only"
                if "saorin_guard_only" in categories
                else "uncovered"
            )
        recorded_cosets = {
            item["canonical_tail_bits"]: item["category"]
            for item in row["initial_gauge_cosets"]
        }
        require(
            coset_category == recorded_cosets,
            "independent gauge-coset categories disagree",
        )
        initial_categories.update(coset_category.values())

        data = theory_data(signature, minimal)
        remaining = set(gauge_cosets)
        for filtered in row["filtered_isomorphism_orbits"]:
            constituents = set(
                filtered["constituent_gauge_coset_representatives"]
            )
            require(
                constituents
                and constituents <= remaining
                and filtered["canonical_tail_bits"] == min(constituents),
                "filtered orbits do not partition canonical gauge cosets",
            )
            size = len(constituents)
            require(
                size
                == filtered["graded_stabilizer_orbit_size_on_gauge_cosets"],
                "filtered orbit size changed",
            )
            require(
                size
                * filtered["graded_stabilizer_order_on_gauge_coset"]
                == orbit["stabilizer_order"],
                "filtered orbit-stabilizer arithmetic failed",
            )
            require(
                filtered["semidirect_raw_tail_orbit_size"] == 8 * size,
                "semidirect raw weight changed",
            )
            categories = {coset_category[value] for value in constituents}
            coverage = (
                "positive_weight"
                if "positive_weight" in categories
                else "saorin_guard_only"
                if "saorin_guard_only" in categories
                else "uncovered"
            )
            require(
                coverage == filtered["coverage_category"],
                "filtered coverage category changed",
            )
            theories = {theory_category(value, data) for value in constituents}
            require(
                len(theories) == 1
                and next(iter(theories)) == filtered["theory_category"],
                "independent P8 theory category disagrees",
            )
            invariants = filtered["theory_invariants"]
            require(
                invariants["e0_dimension"] == data["e0_dimension"]
                and invariants["left_support_dimension"]
                == data["left_support_dimension"]
                and invariants["c_z0_dimension"] == data["c_z0_dimension"]
                and invariants["g_z0_is_zero"]
                == g_z0_is_zero(filtered["canonical_tail_bits"], data),
                "recorded P8 theory invariants disagree",
            )
            post_theory = (
                "covered_by_support_or_guard"
                if coverage != "uncovered"
                else "excluded_by_p8_same_simple_split"
                if next(iter(theories)) != "theory_residual"
                else "live_bounded_residual"
            )
            require(
                post_theory == filtered["post_theory_status"],
                "post-theory status changed",
            )
            filtered_categories[coverage] += 1
            filtered_coset_weights[coverage] += size
            filtered_raw_weights[coverage] += 8 * size
            if coverage == "uncovered":
                uncovered.append(filtered)
                post_theory_counts[post_theory] += 1
                post_theory_cosets[post_theory] += size
                post_theory_raw[post_theory] += 8 * size
            remaining.difference_update(constituents)
        require(not remaining, "filtered orbits omit gauge cosets")

    require(
        raw_categories
        == Counter(
            {"positive_weight": 2421, "saorin_guard_only": 235, "neither": 3744}
        ),
        "global P8 raw support counts changed",
    )
    require(
        initial_categories
        == Counter({"positive_weight": 718, "saorin_guard_only": 15, "uncovered": 67}),
        "global P8 gauge-coset counts changed",
    )
    require(
        filtered_categories
        == Counter({"positive_weight": 365, "saorin_guard_only": 8, "uncovered": 13}),
        "global P8 filtered class counts changed",
    )
    require(
        filtered_coset_weights
        == Counter({"positive_weight": 762, "saorin_guard_only": 10, "uncovered": 28}),
        "global P8 filtered coset weights changed",
    )
    require(
        filtered_raw_weights
        == Counter(
            {"positive_weight": 6096, "saorin_guard_only": 80, "uncovered": 224}
        ),
        "global P8 filtered raw weights changed",
    )
    require(len(uncovered) == 13, "P8 uncovered class count changed")
    excluded = {
        (row["graded_orbit_index"], row["canonical_tail_bits"])
        for row in uncovered
        if row["post_theory_status"] == "excluded_by_p8_same_simple_split"
    }
    require(
        excluded == {(22, 12), (22, 28)},
        "exact P8 theory exclusions changed",
    )
    require(
        post_theory_counts
        == Counter(
            {
                "excluded_by_p8_same_simple_split": 2,
                "live_bounded_residual": 11,
            }
        )
        and post_theory_cosets
        == Counter(
            {
                "excluded_by_p8_same_simple_split": 2,
                "live_bounded_residual": 26,
            }
        )
        and post_theory_raw
        == Counter(
            {
                "excluded_by_p8_same_simple_split": 16,
                "live_bounded_residual": 208,
            }
        ),
        "post-theory P8 weights changed",
    )

    print("verified P8: 25 homogeneous orbits and 6,400 raw tails")
    print("verified gauge cosets: 718 positive, 15 guard, 67 uncovered")
    print("verified stabilizer residual: 13 classes on 28 cosets")
    print("verified theory exclusions (22,12),(22,28); 11 classes remain")


if __name__ == "__main__":
    main()
