#!/usr/bin/env python3
"""Exact GF(2) tail gauge and cheap filtered screens for compressed P9."""

from __future__ import annotations

import argparse
import json
import multiprocessing
import sys
import time
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Sequence

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_apply_linear_map,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_quadratic_top_test_dimensions,
    gf2_span,
    gf2_standard_basis,
    gf2_tensor,
    gf2_tensor_endomorphism_columns,
    positive_integral_weight,
)


ARROWS = (3, 2)
ARROW_COUNT = 5
GROUP_ORDER = 1008
TAIL_DIMENSION = 3
EXPECTED_HOMOGENEOUS_ORBITS = 35_403
EXPECTED_COMPRESSED_FLAGS = 252_020
EXPECTED_LABELED_FLAGS = 18_032_931


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def inverse_columns(columns: Sequence[int]) -> tuple[int, ...]:
    dimension = len(columns)
    inverse = []
    for target in gf2_standard_basis(dimension):
        preimages = [
            source
            for source in range(1 << dimension)
            if gf2_apply_linear_map(columns, source) == target
        ]
        if len(preimages) != 1:
            raise ValueError("columns do not define an invertible map")
        inverse.append(preimages[0])
    return tuple(inverse)


def transpose_columns(columns: Sequence[int]) -> tuple[int, ...]:
    dimension = len(columns)
    return tuple(
        sum(
            ((columns[source] >> target) & 1) << source
            for source in range(dimension)
        )
        for target in range(dimension)
    )


def inverse_transpose_columns(columns: Sequence[int]) -> tuple[int, ...]:
    return transpose_columns(inverse_columns(columns))


def tensor_columns(*factors: Sequence[int]) -> tuple[int, ...]:
    answer = tuple(factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


def alternating_tensor_action(
    u_columns: Sequence[int],
    v_columns: Sequence[int],
    start: int,
    degree: int,
) -> tuple[int, ...]:
    factors = []
    vertex = start
    for _ in range(degree):
        factors.append(u_columns if vertex == 0 else v_columns)
        vertex = 1 - vertex
    return tensor_columns(*factors)


@dataclass(frozen=True)
class GroupElement:
    u_columns: tuple[int, ...]
    v_columns: tuple[int, ...]
    dual_actions: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]
    primal_actions: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]


def deserialize_group(table: Sequence[dict[str, object]]) -> tuple[GroupElement, ...]:
    answer = []
    for expected_index, row in enumerate(table):
        if int(row["group_index"]) != expected_index:
            raise ValueError("group table is not in index order")
        u_columns = tuple(int(value) for value in row["u_columns"])
        v_columns = tuple(int(value) for value in row["v_columns"])
        primal_u = inverse_transpose_columns(u_columns)
        primal_v = inverse_transpose_columns(v_columns)
        answer.append(
            GroupElement(
                u_columns=u_columns,
                v_columns=v_columns,
                dual_actions=tuple(
                    (
                        alternating_tensor_action(
                            u_columns, v_columns, 0, degree
                        ),
                        alternating_tensor_action(
                            u_columns, v_columns, 1, degree
                        ),
                    )
                    for degree in range(1, 5)
                ),
                primal_actions=tuple(
                    (
                        alternating_tensor_action(
                            primal_u, primal_v, 0, degree
                        ),
                        alternating_tensor_action(
                            primal_u, primal_v, 1, degree
                        ),
                    )
                    for degree in range(1, 5)
                ),
            )
        )
    if len(answer) != GROUP_ORDER:
        raise ValueError("wrong product-group order")
    return tuple(answer)


def coordinates_in_basis(value: int, basis: Sequence[int]) -> int:
    for coordinates in range(1 << len(basis)):
        if gf2_apply_linear_map(basis, coordinates) == value:
            return coordinates
    raise ValueError("value does not lie in the supplied basis")


def restricted_action(
    ambient_columns: Sequence[int],
    basis: Sequence[int],
) -> tuple[int, ...]:
    return tuple(
        coordinates_in_basis(
            gf2_apply_linear_map(ambient_columns, vector),
            basis,
        )
        for vector in basis
    )


def transform_tail(
    tail_bits: int,
    element: GroupElement,
    signature: tuple,
    minimal: tuple,
) -> int:
    """Transport a tail as a bilinear map R2(start 1) -> H4(start 1)."""

    relations = minimal[1][1]
    target_dual = signature[3][1]
    relation_action = restricted_action(
        element.primal_actions[1][1],
        relations,
    )
    target_action = restricted_action(
        element.dual_actions[3][1],
        target_dual,
    )
    relation_inverse = inverse_columns(relation_action)
    target_inverse = inverse_columns(target_action)
    target_dimension = len(target_dual)
    transformed = 0
    for relation_index in range(len(relations)):
        relation_preimage = relation_inverse[relation_index]
        for target_index in range(target_dimension):
            target_preimage = target_inverse[target_index]
            value = 0
            for old_relation_index in range(len(relations)):
                if not relation_preimage >> old_relation_index & 1:
                    continue
                row = (
                    tail_bits >> (target_dimension * old_relation_index)
                ) & ((1 << target_dimension) - 1)
                value ^= dot(row, target_preimage)
            if value:
                transformed |= 1 << (
                    target_dimension * relation_index + target_index
                )
    return transformed


def canonical_gauge_representative(
    tail_bits: int,
    translations: frozenset[int],
) -> int:
    return min(tail_bits ^ translation for translation in translations)


def arrow_count_vector(start: int, word: tuple[int, ...]) -> tuple[int, ...]:
    counts = [0] * ARROW_COUNT
    vertex = start
    for local_arrow in word:
        coordinate = local_arrow if vertex == 0 else ARROWS[0] + local_arrow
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
def positive_weight_for_support(support_pattern: tuple) -> tuple[int, ...] | None:
    return positive_integral_weight(
        equation_rref(support_pattern, ARROW_COUNT),
        ARROW_COUNT,
    )


def support_pattern(
    minimal: tuple,
    slots: tuple,
    tail_bits: int,
) -> tuple:
    targets: dict[tuple[int, int, int], int] = {}
    for slot_index, slot in enumerate(slots):
        if tail_bits >> slot_index & 1:
            key = (slot.degree, slot.start, slot.relation_index)
            targets[key] = (
                targets.get(key, 0) ^ slot.target_representative
            )
    supports = []
    # Degree five is the zero quotient layer.  Once the generators through
    # degree four are homogeneous, the whole degree-five path space is an
    # invariant monomial truncation, so it adds no weight equation.
    for degree in range(2, min(len(minimal), 4) + 1):
        for start in (0, 1):
            for relation_index, leading in enumerate(
                minimal[degree - 1][start]
            ):
                support = list(relation_support(start, degree, leading))
                target = targets.get((degree, start, relation_index), 0)
                if target:
                    support.extend(
                        relation_support(start, degree + 2, target)
                    )
                if len(support) >= 2:
                    supports.append(tuple(sorted(support)))
    return tuple(sorted(supports))


def make_signature(
    pair: dict[str, object],
    orbit: dict[str, object],
) -> tuple:
    representative = orbit["representative"]
    q = int(pair["q_bits"])
    ell = int(pair["ell_bits"])
    w1 = gf2_tensor(q, ell, 3)
    return (
        (gf2_standard_basis(3), gf2_standard_basis(2)),
        (
            tuple(int(value) for value in representative["e_basis"]),
            tuple(int(value) for value in representative["f_basis"]),
        ),
        (
            tuple(int(value) for value in representative["p_basis"]),
            (q,),
        ),
        ((), (w1,)),
    )


def classify_homogeneous_orbit(
    *,
    graded_orbit_index: int,
    pair_orbit_index: int,
    pair_local_orbit_index: int,
    pair: dict[str, object],
    orbit: dict[str, object],
    group: Sequence[GroupElement],
) -> dict[str, object]:
    started = time.monotonic()
    signature = make_signature(pair, orbit)
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = gf2_bipartite_tail_slots(
        signature,
        minimal,
        ARROWS,
        relation_degrees=(2,),
        degree_jump=2,
    )
    if len(slots) != TAIL_DIMENSION:
        raise RuntimeError("P9 tail space is not three-dimensional")
    if any(slot.start != 1 or slot.target_degree != 4 for slot in slots):
        raise RuntimeError("P9 has an unexpected tail slot")

    gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
        signature,
        ARROWS,
        slots,
        lift_degree=3,
    )
    translations = gf2_span(gauge_basis)
    gauge_cosets = tuple(
        sorted(
            {
                canonical_gauge_representative(tail, translations)
                for tail in range(1 << TAIL_DIMENSION)
            }
        )
    )

    raw_rows = []
    category_by_coset = {}
    for tail in range(1 << TAIL_DIMENSION):
        top_dimensions = gf2_quadratic_top_test_dimensions(
            minimal,
            slots,
            tail,
            ARROWS,
        )
        weight = positive_weight_for_support(
            support_pattern(minimal, slots, tail)
        )
        raw_rows.append(
            {
                "tail_bits": tail,
                "top_test_dimensions": list(top_dimensions),
                "some_top_test_fires": any(top_dimensions),
                "positive_integral_weight": (
                    list(weight) if weight is not None else None
                ),
            }
        )
    raw_by_tail = {int(row["tail_bits"]): row for row in raw_rows}
    for coset in gauge_cosets:
        constituents = tuple(
            sorted(coset ^ translation for translation in translations)
        )
        top = any(raw_by_tail[tail]["some_top_test_fires"] for tail in constituents)
        positive = any(
            raw_by_tail[tail]["positive_integral_weight"] is not None
            for tail in constituents
        )
        category = (
            "exact_top_test"
            if top
            else "path_length_grading"
            if 0 in constituents
            else "positive_weight"
            if positive
            else "residual"
        )
        category_by_coset[coset] = {
            "category": category,
            "constituent_tail_bits": list(constituents),
            "some_top_test_fires": top,
            "some_positive_weight": positive,
        }

    stabilizer_indices = tuple(
        int(value)
        for value in orbit["full_flag_stabilizer_group_indices"]
    )
    for group_index in stabilizer_indices:
        transformed_gauge = gf2_canonical_basis(
            transform_tail(vector, group[group_index], signature, minimal)
            for vector in gauge_basis
        )
        if transformed_gauge != gauge_basis:
            raise RuntimeError("flag stabilizer does not normalize tail gauge")

    image = {
        (group_index, coset): canonical_gauge_representative(
            transform_tail(coset, group[group_index], signature, minimal),
            translations,
        )
        for group_index in stabilizer_indices
        for coset in gauge_cosets
    }
    remaining = set(gauge_cosets)
    filtered_rows = []
    while remaining:
        seed = min(remaining)
        images = {
            image[group_index, seed] for group_index in stabilizer_indices
        }
        if not images <= set(gauge_cosets):
            raise RuntimeError("stabilizer moved a gauge coset outside its space")
        categories = {
            category_by_coset[coset]["category"] for coset in images
        }
        category = (
            "exact_top_test"
            if "exact_top_test" in categories
            else "path_length_grading"
            if "path_length_grading" in categories
            else "positive_weight"
            if "positive_weight" in categories
            else "residual"
        )
        coset_stabilizer = [
            group_index
            for group_index in stabilizer_indices
            if image[group_index, seed] == seed
        ]
        if len(images) * len(coset_stabilizer) != len(stabilizer_indices):
            raise RuntimeError("filtered orbit-stabilizer identity failed")
        raw_tail_orbit_size = len(images) * len(translations)
        filtered_rows.append(
            {
                "canonical_tail_bits": seed,
                "constituent_gauge_cosets": sorted(images),
                "category": category,
                "graded_stabilizer_orbit_size_on_gauge_cosets": len(images),
                "graded_stabilizer_order_on_gauge_coset": len(
                    coset_stabilizer
                ),
                "graded_stabilizer_group_indices_on_gauge_coset": (
                    coset_stabilizer
                ),
                "raw_tail_orbit_size_over_fixed_flag": raw_tail_orbit_size,
                "expanded_labeled_flag_tail_count": (
                    int(orbit["full_group_orbit_size"])
                    * raw_tail_orbit_size
                ),
            }
        )
        remaining.difference_update(images)

    if (
        sum(
            int(row["raw_tail_orbit_size_over_fixed_flag"])
            for row in filtered_rows
        )
        != 1 << TAIL_DIMENSION
    ):
        raise RuntimeError("filtered tail orbits do not cover all assignments")

    return {
        "graded_orbit_index": graded_orbit_index,
        "pair_orbit_index": pair_orbit_index,
        "pair_local_orbit_index": pair_local_orbit_index,
        "homogeneous_full_group_orbit_size": int(
            orbit["full_group_orbit_size"]
        ),
        "homogeneous_stabilizer_order": len(stabilizer_indices),
        "tail_coordinate_count": len(slots),
        "arrow_gauge_rank": len(gauge_basis),
        "arrow_gauge_basis": list(gauge_basis),
        "arrow_gauge_translation_count": len(translations),
        "gauge_coset_count": len(gauge_cosets),
        "raw_tail_assignments": raw_rows,
        "gauge_cosets": [
            {
                "canonical_tail_bits": coset,
                **category_by_coset[coset],
            }
            for coset in gauge_cosets
        ],
        "filtered_isomorphism_orbit_count": len(filtered_rows),
        "filtered_isomorphism_orbits": filtered_rows,
        "elapsed_seconds": time.monotonic() - started,
    }


_WORKER_GROUP: tuple[GroupElement, ...] = ()
_WORKER_PAIR_RECORDS: Sequence[dict[str, object]] = ()
_WORKER_FAMILY_RECORDS: Sequence[dict[str, object]] = ()


def classify_task(
    task: tuple[int, int, int],
) -> dict[str, object]:
    graded_orbit_index, pair_orbit_index, pair_local_orbit_index = task
    pair = _WORKER_PAIR_RECORDS[pair_orbit_index - 1]
    family = _WORKER_FAMILY_RECORDS[pair_orbit_index - 1]
    orbit = family["orbits"][pair_local_orbit_index - 1]
    return classify_homogeneous_orbit(
        graded_orbit_index=graded_orbit_index,
        pair_orbit_index=pair_orbit_index,
        pair_local_orbit_index=pair_local_orbit_index,
        pair=pair,
        orbit=orbit,
        group=_WORKER_GROUP,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()
    if args.limit is not None and args.limit <= 0:
        parser.error("--limit must be positive")
    if args.workers <= 0:
        parser.error("--workers must be positive")

    started = time.monotonic()
    source = json.loads(args.homogeneous.read_text(encoding="utf-8"))
    quotient = source["full_homogeneous_quotient"]
    if (
        int(quotient["homogeneous_orbit_count"])
        != EXPECTED_HOMOGENEOUS_ORBITS
        or int(quotient["compressed_local_flag_count"])
        != EXPECTED_COMPRESSED_FLAGS
        or int(quotient["orbit_weighted_labeled_flag_count"])
        != EXPECTED_LABELED_FLAGS
    ):
        raise ValueError("homogeneous input is not the verified P9 quotient")
    group = deserialize_group(source["group_element_table"])
    pair_records = source["q_ell_pair_orbit_representatives"]
    family_records = quotient["pair_family_records"]

    tasks = []
    graded_orbit_index = 0
    stop = False
    for pair_orbit_index, (pair, family) in enumerate(
        zip(pair_records, family_records), start=1
    ):
        for pair_local_orbit_index, orbit in enumerate(
            family["orbits"], start=1
        ):
            graded_orbit_index += 1
            tasks.append(
                (
                    graded_orbit_index,
                    pair_orbit_index,
                    pair_local_orbit_index,
                )
            )
            if args.limit is not None and len(tasks) >= args.limit:
                stop = True
                break
        if stop:
            break

    global _WORKER_GROUP
    global _WORKER_PAIR_RECORDS
    global _WORKER_FAMILY_RECORDS
    _WORKER_GROUP = group
    _WORKER_PAIR_RECORDS = pair_records
    _WORKER_FAMILY_RECORDS = family_records
    if args.workers == 1:
        rows = [classify_task(task) for task in tasks]
    else:
        context = multiprocessing.get_context("fork")
        with context.Pool(processes=args.workers) as pool:
            rows = list(pool.imap(classify_task, tasks, chunksize=20))

    gauge_rank_distribution = Counter(
        int(row["arrow_gauge_rank"]) for row in rows
    )
    filtered_categories = Counter()
    filtered_category_raw_assignments = Counter()
    filtered_category_labeled_tails = Counter()
    filtered_orbit_count = 0
    for row in rows:
        for filtered in row["filtered_isomorphism_orbits"]:
            category = str(filtered["category"])
            filtered_categories[category] += 1
            filtered_category_raw_assignments[category] += int(
                filtered["raw_tail_orbit_size_over_fixed_flag"]
            )
            filtered_category_labeled_tails[category] += int(
                filtered["expanded_labeled_flag_tail_count"]
            )
            filtered_orbit_count += 1

    complete = len(rows) == EXPECTED_HOMOGENEOUS_ORBITS
    total_labeled_tail_assignments = sum(
        filtered_category_labeled_tails.values()
    )
    if complete and total_labeled_tail_assignments != (
        EXPECTED_LABELED_FLAGS * (1 << TAIL_DIMENSION)
    ):
        raise RuntimeError("filtered screen does not recover all labeled tails")

    result = {
        "status": "complete" if complete else "bounded_pilot",
        "field": "GF(2)",
        "profile": "direct-(3,2) P9",
        "tail_coordinate_count": TAIL_DIMENSION,
        "processed_homogeneous_orbit_count": len(rows),
        "expected_homogeneous_orbit_count": EXPECTED_HOMOGENEOUS_ORBITS,
        "arrow_gauge_rank_distribution": {
            str(rank): count
            for rank, count in sorted(gauge_rank_distribution.items())
        },
        "filtered_isomorphism_orbit_count": filtered_orbit_count,
        "filtered_category_counts": dict(sorted(filtered_categories.items())),
        "filtered_category_raw_tail_assignment_weights_over_representative_flags": (
            dict(sorted(filtered_category_raw_assignments.items()))
        ),
        "filtered_category_labeled_flag_tail_weights": dict(
            sorted(filtered_category_labeled_tails.items())
        ),
        "total_labeled_flag_tail_assignments": total_labeled_tail_assignments,
        "homogeneous_orbits": rows,
        "cache_sizes": {
            "relation_support": relation_support.cache_info().currsize,
            "positive_weight_supports": (
                positive_weight_for_support.cache_info().currsize
            ),
        },
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    if not args.quiet:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(
            json.dumps(
                {
                    key: result[key]
                    for key in (
                        "status",
                        "processed_homogeneous_orbit_count",
                        "arrow_gauge_rank_distribution",
                        "filtered_isomorphism_orbit_count",
                        "filtered_category_counts",
                        "filtered_category_labeled_flag_tail_weights",
                        "total_labeled_flag_tail_assignments",
                        "cache_sizes",
                        "elapsed_seconds",
                    )
                },
                indent=2,
                sort_keys=True,
            )
        )


if __name__ == "__main__":
    main()
