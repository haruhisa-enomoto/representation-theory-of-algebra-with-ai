#!/usr/bin/env python3
"""Verify P9 tail coverage and build a compact residual handoff."""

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
    gf2_canonical_basis,
    gf2_span,
    gf2_standard_basis,
    gf2_tensor_subspace,
)


EXPECTED_HOMOGENEOUS_ORBITS = 35_403
EXPECTED_LABELED_FLAGS = 18_032_931
EXPECTED_LABELED_TAILS = EXPECTED_LABELED_FLAGS * 8


def left_exterior_support(q: int) -> tuple[int, ...]:
    rows = []
    for middle in range(3):
        for right in range(2):
            value = 0
            for left in range(2):
                position = (left * 3 + middle) * 2 + right
                if q >> position & 1:
                    value ^= 1 << left
            rows.append(value)
    return gf2_canonical_basis(rows)


def predicted_gauge_rank(
    q: int,
    ell: int,
    f_space: tuple[int, ...],
) -> int:
    left_support_times_u = gf2_tensor_subspace(
        left_exterior_support(q),
        gf2_standard_basis(3),
        3,
    )
    v_times_ell = gf2_tensor_subspace(
        gf2_standard_basis(2),
        (ell,),
        3,
    )
    return (
        len(
            gf2_canonical_basis(
                (*f_space, *left_support_times_u, *v_times_ell)
            )
        )
        - len(f_space)
    )


def category_priority(categories: set[str]) -> str:
    if "exact_top_test" in categories:
        return "exact_top_test"
    if "path_length_grading" in categories:
        return "path_length_grading"
    if "positive_weight" in categories:
        return "positive_weight"
    return "residual"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--tails", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.monotonic()

    homogeneous = json.loads(args.homogeneous.read_text(encoding="utf-8"))
    tails = json.loads(args.tails.read_text(encoding="utf-8"))
    pair_rows = homogeneous["q_ell_pair_orbit_representatives"]
    families = homogeneous["full_homogeneous_quotient"][
        "pair_family_records"
    ]
    tail_rows = tails["homogeneous_orbits"]
    if len(tail_rows) != EXPECTED_HOMOGENEOUS_ORBITS:
        raise RuntimeError("tail result is not the full homogeneous quotient")

    graded_rows = []
    for pair_index, family in enumerate(families, start=1):
        for local_index, orbit in enumerate(family["orbits"], start=1):
            graded_rows.append((pair_index, local_index, orbit))
    if len(graded_rows) != len(tail_rows):
        raise RuntimeError("homogeneous and tail orbit lists have different sizes")

    gauge_rank_distribution = Counter()
    gauge_rank_labeled_flag_weights = Counter()
    category_counts = Counter()
    category_raw_weights = Counter()
    category_labeled_weights = Counter()
    branch_gauge_distribution = Counter()
    branch_category_counts = Counter()
    residual_rows = []
    total_labeled_tails = 0

    for expected_index, (graded, tail_row) in enumerate(
        zip(graded_rows, tail_rows), start=1
    ):
        pair_index, local_index, homogeneous_orbit = graded
        pair = pair_rows[pair_index - 1]
        if (
            int(tail_row["graded_orbit_index"]) != expected_index
            or int(tail_row["pair_orbit_index"]) != pair_index
            or int(tail_row["pair_local_orbit_index"]) != local_index
        ):
            raise RuntimeError("tail rows are not aligned with homogeneous rows")
        if int(tail_row["homogeneous_full_group_orbit_size"]) != int(
            homogeneous_orbit["full_group_orbit_size"]
        ):
            raise RuntimeError("homogeneous orbit weight changed")
        if int(tail_row["homogeneous_stabilizer_order"]) != len(
            homogeneous_orbit["full_flag_stabilizer_group_indices"]
        ):
            raise RuntimeError("homogeneous stabilizer order changed")

        representative = homogeneous_orbit["representative"]
        f_space = tuple(int(value) for value in representative["f_basis"])
        rank = int(tail_row["arrow_gauge_rank"])
        predicted = predicted_gauge_rank(
            int(pair["q_bits"]),
            int(pair["ell_bits"]),
            f_space,
        )
        if rank != predicted:
            raise RuntimeError("substitution gauge disagrees with tensor formula")
        gauge_basis = tuple(int(value) for value in tail_row["arrow_gauge_basis"])
        translations = gf2_span(gauge_basis)
        if len(translations) != 1 << rank:
            raise RuntimeError("gauge basis has the wrong rank")

        raw_rows = tail_row["raw_tail_assignments"]
        if [int(row["tail_bits"]) for row in raw_rows] != list(range(8)):
            raise RuntimeError("raw tail assignments are not exhaustive")
        raw_by_tail = {
            int(row["tail_bits"]): row for row in raw_rows
        }

        gauge_cosets = tail_row["gauge_cosets"]
        expected_cosets = {
            min(tail ^ translation for translation in translations)
            for tail in range(8)
        }
        if {
            int(row["canonical_tail_bits"]) for row in gauge_cosets
        } != expected_cosets:
            raise RuntimeError("gauge-coset representative set changed")
        coset_categories = {}
        coset_union = set()
        for coset in gauge_cosets:
            canonical = int(coset["canonical_tail_bits"])
            constituents = {
                canonical ^ translation for translation in translations
            }
            if constituents != set(coset["constituent_tail_bits"]):
                raise RuntimeError("gauge-coset constituent list changed")
            if constituents & coset_union:
                raise RuntimeError("gauge cosets overlap")
            coset_union.update(constituents)
            top = any(
                bool(raw_by_tail[tail]["some_top_test_fires"])
                for tail in constituents
            )
            positive = any(
                raw_by_tail[tail]["positive_integral_weight"] is not None
                for tail in constituents
            )
            expected_category = (
                "exact_top_test"
                if top
                else "path_length_grading"
                if 0 in constituents
                else "positive_weight"
                if positive
                else "residual"
            )
            if coset["category"] != expected_category:
                raise RuntimeError("gauge-coset category changed")
            coset_categories[canonical] = expected_category
        if coset_union != set(range(8)):
            raise RuntimeError("gauge cosets do not cover all tails")

        filtered_cosets = set()
        homogeneous_stabilizer_order = int(
            tail_row["homogeneous_stabilizer_order"]
        )
        for filtered in tail_row["filtered_isomorphism_orbits"]:
            constituent_cosets = set(filtered["constituent_gauge_cosets"])
            if constituent_cosets & filtered_cosets:
                raise RuntimeError("filtered gauge-coset orbits overlap")
            filtered_cosets.update(constituent_cosets)
            stabilizer_order = int(
                filtered["graded_stabilizer_order_on_gauge_coset"]
            )
            if len(constituent_cosets) * stabilizer_order != (
                homogeneous_stabilizer_order
            ):
                raise RuntimeError("filtered orbit-stabilizer identity failed")
            expected_category = category_priority(
                {coset_categories[coset] for coset in constituent_cosets}
            )
            if filtered["category"] != expected_category:
                raise RuntimeError("filtered category changed")
            raw_weight = len(constituent_cosets) * len(translations)
            if int(filtered["raw_tail_orbit_size_over_fixed_flag"]) != raw_weight:
                raise RuntimeError("filtered raw-tail weight changed")
            labeled_weight = (
                raw_weight
                * int(homogeneous_orbit["full_group_orbit_size"])
            )
            if (
                int(filtered["expanded_labeled_flag_tail_count"])
                != labeled_weight
            ):
                raise RuntimeError("filtered labeled-tail weight changed")

            category = str(filtered["category"])
            category_counts[category] += 1
            category_raw_weights[category] += raw_weight
            category_labeled_weights[category] += labeled_weight
            total_labeled_tails += labeled_weight
            branch = (
                int(pair["left_rank"]),
                int(pair["right_rank"]),
                int(pair["core_f_dimension"]),
            )
            branch_category_counts[(*branch, category)] += 1
            if category == "residual":
                residual_rows.append(
                    {
                        "graded_orbit_index": expected_index,
                        "pair_orbit_index": pair_index,
                        "pair_local_orbit_index": local_index,
                        "rank_branch": list(branch),
                        "homogeneous_full_group_orbit_size": int(
                            homogeneous_orbit["full_group_orbit_size"]
                        ),
                        "homogeneous_stabilizer_order": (
                            homogeneous_stabilizer_order
                        ),
                        "arrow_gauge_rank": rank,
                        "arrow_gauge_basis": list(gauge_basis),
                        "canonical_tail_bits": int(
                            filtered["canonical_tail_bits"]
                        ),
                        "constituent_gauge_cosets": sorted(
                            constituent_cosets
                        ),
                        "gauge_coset_orbit_size": len(constituent_cosets),
                        "gauge_coset_stabilizer_group_indices": list(
                            filtered[
                                "graded_stabilizer_group_indices_on_gauge_coset"
                            ]
                        ),
                        "raw_tail_orbit_size_over_fixed_flag": raw_weight,
                        "expanded_labeled_flag_tail_count": labeled_weight,
                    }
                )
        if filtered_cosets != expected_cosets:
            raise RuntimeError("filtered orbits do not cover all gauge cosets")

        branch = (
            int(pair["left_rank"]),
            int(pair["right_rank"]),
            int(pair["core_f_dimension"]),
        )
        gauge_rank_distribution[rank] += 1
        gauge_rank_labeled_flag_weights[rank] += int(
            homogeneous_orbit["full_group_orbit_size"]
        )
        branch_gauge_distribution[(*branch, rank)] += 1

    if total_labeled_tails != EXPECTED_LABELED_TAILS:
        raise RuntimeError("labeled tail total changed")
    if dict(sorted(category_counts.items())) != tails[
        "filtered_category_counts"
    ]:
        raise RuntimeError("category count summary changed")
    if dict(sorted(category_raw_weights.items())) != tails[
        "filtered_category_raw_tail_assignment_weights_over_representative_flags"
    ]:
        raise RuntimeError("raw category weight summary changed")
    if dict(sorted(category_labeled_weights.items())) != tails[
        "filtered_category_labeled_flag_tail_weights"
    ]:
        raise RuntimeError("labeled category weight summary changed")

    result = {
        "status": "verified",
        "method": (
            "align all tail records with the independently verified "
            "homogeneous quotient; verify the tensor formula "
            "G=(F+V_L(q) tensor U+V tensor ell)/F for every gauge rank; "
            "rebuild all eight tail assignments, gauge cosets, filtered "
            "stabilizer orbits, category priorities, orbit-stabilizer "
            "identities, and labeled coverage weights"
        ),
        "homogeneous_orbit_count": len(tail_rows),
        "arrow_gauge_rank_distribution": {
            str(rank): count
            for rank, count in sorted(gauge_rank_distribution.items())
        },
        "arrow_gauge_rank_labeled_flag_weights": {
            str(rank): count
            for rank, count in sorted(gauge_rank_labeled_flag_weights.items())
        },
        "filtered_isomorphism_orbit_count": sum(category_counts.values()),
        "filtered_category_counts": dict(sorted(category_counts.items())),
        "filtered_category_raw_tail_assignment_weights_over_representative_flags": (
            dict(sorted(category_raw_weights.items()))
        ),
        "filtered_category_labeled_flag_tail_weights": dict(
            sorted(category_labeled_weights.items())
        ),
        "total_labeled_flag_tail_assignments": total_labeled_tails,
        "rank_branch_gauge_distribution": [
            {
                "left_rank": key[0],
                "right_rank": key[1],
                "core_f_dimension": key[2],
                "arrow_gauge_rank": key[3],
                "homogeneous_orbit_count": count,
            }
            for key, count in sorted(branch_gauge_distribution.items())
        ],
        "rank_branch_filtered_category_counts": [
            {
                "left_rank": key[0],
                "right_rank": key[1],
                "core_f_dimension": key[2],
                "category": key[3],
                "filtered_isomorphism_orbit_count": count,
            }
            for key, count in sorted(branch_category_counts.items())
        ],
        "residual_filtered_isomorphism_class_count": len(residual_rows),
        "residual_filtered_isomorphism_representatives": residual_rows,
        "source_artifacts": {
            "homogeneous": args.homogeneous.name,
            "tails": args.tails.name,
        },
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                key: result[key]
                for key in (
                    "status",
                    "homogeneous_orbit_count",
                    "arrow_gauge_rank_distribution",
                    "arrow_gauge_rank_labeled_flag_weights",
                    "filtered_isomorphism_orbit_count",
                    "filtered_category_counts",
                    "filtered_category_labeled_flag_tail_weights",
                    "total_labeled_flag_tail_assignments",
                    "residual_filtered_isomorphism_class_count",
                    "elapsed_seconds",
                )
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
