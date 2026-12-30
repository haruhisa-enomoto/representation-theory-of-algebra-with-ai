#!/usr/bin/env python3
"""Cheap arithmetic and certificate verifier for the D24 P4/P14 closure."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


TARGET_CARTAN = [[5, 6], [6, 7]]


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def check_structure(structure, loewy):
    require(structure["dimension"] == 24, "QPA dimension changed")
    require(structure["is_admissible"], "QPA quotient is inadmissible")
    require(structure["loewy_length"] == loewy, "Loewy length changed")
    require(
        structure["repository_cartan"] == TARGET_CARTAN,
        "repository Cartan matrix changed",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--p14-census", required=True, type=Path)
    parser.add_argument("--p14-qpa", required=True, type=Path)
    parser.add_argument("--p4-census", required=True, type=Path)
    parser.add_argument("--p4-orbits", required=True, type=Path)
    parser.add_argument("--p4-qpa", required=True, type=Path)
    args = parser.parse_args()

    p14 = json.loads(args.p14_census.read_text())
    p14_qpa = json.loads(args.p14_qpa.read_text())
    require(p14["complete"], "P14 census is incomplete")
    require(
        p14["homogeneous"]
        == {
            "raw_flag_count": 9,
            "orbit_count": 1,
            "stabilizer_order": 4,
            "orbit_size": 9,
        },
        "P14 homogeneous orbit arithmetic changed",
    )
    p14_cover = p14["full_tail_cover"]
    require(
        p14_cover["tail_slot_count"] == 12
        and p14_cover["raw_tail_assignment_count"] == 4096,
        "P14 full tail capacity changed",
    )
    require(
        sum(
            p14_cover["truncated_quotient_dimension_distribution"].values()
        )
        == 4096,
        "P14 dimension distribution does not cover all tails",
    )
    require(
        p14_cover["truncated_quotient_dimension_distribution"]
        == {"21": 3328, "22": 512, "24": 256},
        "P14 dimension distribution changed",
    )
    require(
        len(set(p14["flat_tails"]))
        == p14_cover["target_dimension_raw_tail_count"]
        == 256,
        "P14 flat tails are not a 256-element set",
    )
    require(
        sum(p14_cover["exclusive_target_categories"].values()) == 256
        and p14_cover["qpa_residual_raw_tail_count"] == 223,
        "P14 structural category partition changed",
    )
    require(
        p14_qpa["complete"]
        and p14_qpa["outcome"]
        == "exact_complete_exclusion_for_global_dimension_at_most_5",
        "P14 QPA closure is incomplete",
    )
    require(
        p14_qpa["counts"]["qpa_structurally_validated"] == 256
        and p14_qpa["counts"][
            "checked_structural_residual_raw_tails"
        ]
        == 223,
        "P14 QPA scope changed",
    )
    for structure in p14_qpa["structures_by_tail"].values():
        check_structure(structure, 9)
    require(
        {int(row["tail"]) for row in p14_qpa["rows"]}
        == {int(row["tail"]) for row in p14["residual_rows"]},
        "P14 QPA rows do not equal the structural residual set",
    )
    for row in p14_qpa["rows"]:
        if row["root_simple_syzygy_cycle"] is not None:
            require(
                row["root_simple_syzygy_cycle"]["status"]
                == "cycle_certified",
                "P14 cycle row is not certified",
            )
            continue
        bounded = row["bounded_right_global_dimension"]
        require(
            bounded["status"] == "exceeds_bound"
            and bounded["bound"] == 5
            and bounded["witness"]["omega_degree"] == 6,
            "P14 bounded witness changed",
        )

    p4 = json.loads(args.p4_census.read_text())
    p4_orbits = json.loads(args.p4_orbits.read_text())
    p4_qpa = json.loads(args.p4_qpa.read_text())
    require(
        p4["complete"]
        and p4["profile"] == "P4"
        and p4["homogeneous"]["raw_flag_count"] == 9
        and p4["homogeneous"]["stabilizer_order"] == 4,
        "P4 homogeneous scope changed",
    )
    p4_cover = p4["full_tail_cover"]
    require(
        p4_cover["tail_slot_count"] == 18
        and p4_cover["raw_tail_assignment_count"] == 262_144,
        "P4 full tail capacity changed",
    )
    previous = 1
    for stage in p4_cover["stages"]:
        require(
            stage["input_branch_count"]
            == previous * (1 << stage["new_tail_bit_count"]),
            "a P4 staged input count changed",
        )
        require(
            sum(stage["truncated_dimension_distribution"].values())
            == stage["input_branch_count"],
            "a P4 stage distribution is incomplete",
        )
        require(
            stage["survivor_count"]
            == stage["truncated_dimension_distribution"].get(
                str(stage["expected_prefix_dimension"]),
                0,
            ),
            "a P4 stage survivor count changed",
        )
        previous = stage["survivor_count"]
    require(
        previous == p4_cover["prefix_flat_tail_count"] == 2048,
        "P4 prefix-flat count changed",
    )
    exact_tails = {int(tail) for tail in p4["exact_target_tails"]}
    require(
        len(exact_tails)
        == p4_cover["exact_target_raw_tail_count"]
        == 1024,
        "P4 exact target count changed",
    )
    require(
        {
            int(row["tail"])
            for row in p4["qpa_rows"]
            if row["is_exact_target"]
        }
        == exact_tails,
        "P4 target QPA rows do not match exact tails",
    )
    for row in p4["qpa_rows"]:
        if row["is_exact_target"]:
            check_structure(row["structure"], 10)
            require(
                row["canonical_groebner_signature"],
                "P4 target lacks a canonical Gröbner signature",
            )
    require(
        sum(p4_cover["exclusive_target_categories"].values()) == 1024
        and p4_cover["qpa_residual_raw_tail_count"] == 890,
        "P4 structural category partition changed",
    )

    orbit_counts = p4_orbits["counts"]
    equality_tails = [
        int(tail)
        for row in p4_orbits["equality_classes"]
        for tail in row["raw_tails"]
    ]
    require(
        len(equality_tails) == len(set(equality_tails)) == 1024
        and set(equality_tails) == exact_tails,
        "P4 equal-ideal classes do not partition exact tails",
    )
    equality_class_count = len(p4_orbits["equality_classes"])
    for generator in p4_orbits["generator_actions"]:
        permutation = generator["ideal_class_permutation"]
        require(
            len(permutation) == equality_class_count
            and set(permutation) == set(range(equality_class_count)),
            "a P4 filtered generator is not a class permutation",
        )
    orbit_classes = [
        int(class_index)
        for row in p4_orbits["filtered_orbits"]
        for class_index in row["ideal_class_indices"]
    ]
    require(
        len(orbit_classes) == len(set(orbit_classes)) == equality_class_count,
        "P4 filtered orbits do not partition ideal classes",
    )
    residual_tails = {int(row["tail"]) for row in p4["residual_rows"]}
    require(
        len(residual_tails)
        == orbit_counts["input_structural_residual_raw_tails"]
        == 890,
        "P4 input residual set changed",
    )
    post_residual_orbits = p4_orbits[
        "qpa_residual_filtered_orbits"
    ]
    post_weight = sum(
        int(row["raw_tail_weight"]) for row in post_residual_orbits
    )
    require(
        post_weight == orbit_counts["qpa_residual_raw_tail_weight"]
        and orbit_counts["residuals_closed_by_orbit_saturation"]
        + post_weight
        == 890,
        "P4 orbit-saturation residual arithmetic changed",
    )
    require(
        p4_qpa["complete"]
        and p4_qpa["outcome"]
        == "exact_complete_exclusion_for_global_dimension_at_most_5",
        "P4 QPA closure is incomplete",
    )
    require(
        {
            int(row["filtered_orbit"])
            for row in p4_qpa["rows"]
        }
        == {
            int(row["filtered_orbit"])
            for row in post_residual_orbits
        },
        "P4 QPA rows do not match post-orbit residuals",
    )
    require(
        sum(int(row["raw_tail_weight"]) for row in p4_qpa["rows"])
        == post_weight,
        "P4 QPA raw-tail weights changed",
    )
    for row in p4_qpa["rows"]:
        check_structure(row["structure"], 10)
        bounded = row["bounded_right_global_dimension"]
        require(
            bounded["status"] == "exceeds_bound"
            and bounded["bound"] == 5
            and bounded["witness"]["omega_degree"] == 6,
            "P4 bounded witness changed",
        )

    print(
        "verified: complete P14 4,096-tail and P4 262,144-tail covers; "
        "all exact target presentations have global dimension greater than 5"
    )


if __name__ == "__main__":
    main()
