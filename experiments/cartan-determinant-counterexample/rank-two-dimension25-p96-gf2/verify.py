#!/usr/bin/env python3
"""Verify the complete D25 P96 cover, action, and GSZ shard union."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import filtered_action_components  # noqa: E402
from lib.cartan_rank_two import d25_filtered_cover as cover  # noqa: E402


DEFAULT_DIRECTORY = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension25-p96-gf2"
)
LABEL = "D25-S15-(3,2)-P96"
ARROWS = [3, 2]
LAYERS = [[3, 2], [2, 5], [5, 1], [1, 1], [1, 1], [1, 0]]
EXPECTED_STRUCTURE = {
    "dimension": 25,
    "is_admissible": True,
    "loewy_length": 7,
    "qpa_row_projective_cartan": [[5, 9], [4, 7]],
    "repository_cartan": [[5, 4], [9, 7]],
    "radical_layers_by_path_start": LAYERS,
    "radical_layer_verification": (
        "the associated graded quotient is a degreewise quotient of the "
        "fixed 25-dimensional homogeneous leading quotient from the exact "
        "flag census; equality of total dimensions forces an isomorphism"
    ),
}
EXPECTED_STRUCTURAL = {
    "homogeneous_orbits": 62,
    "terminal_flat_raw_tails": 16_512,
    "equal_ideal_classes": 16_512,
    "exclusive_structural_categories": {
        "path_length_graded": 12,
        "positive_weight": 3_249,
        "qpa_residual": 11_949,
        "quadratic_top_socle": 1_216,
        "saorin_guard_only": 86,
    },
    "qpa_residual_raw_tails": 11_949,
}
EXPECTED_ACTION = {
    "exact_target_raw_tails": 16_512,
    "equal_ideal_classes": 16_512,
    "filtered_isomorphism_orbits": 411,
    "structurally_closed_filtered_orbits": 361,
    "qpa_residual_filtered_orbits": 50,
    "qpa_residual_raw_tail_weight": 1_824,
}


def read_json(path: Path):
    return json.loads(path.read_text())


def freeze_minimal(rows):
    return tuple((tuple(layer[0]), tuple(layer[1])) for layer in rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--directory",
        type=Path,
        default=DEFAULT_DIRECTORY,
    )
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    started = time.perf_counter()
    directory = args.directory.resolve()

    capacity = read_json(directory / "capacity.json")
    if (
        capacity["schema"]
        != "rank-two-dimension25-claim171-stagewise-cost-v1"
        or not capacity["complete"]
        or len(capacity["profiles"]) != 1
    ):
        raise RuntimeError("capacity artifact is incomplete")
    profile = capacity["profiles"][0]
    capacity_orbits = profile["orbits"]
    if (
        profile["label"] != LABEL
        or profile["arrow_pair"] != ARROWS
        or profile["cartan"] != [[5, 4], [9, 7]]
        or profile["source_layers"] != LAYERS
        or not profile["completed"]
        or int(profile["arrow_change_group_order"]) != 1_008
        or int(profile["raw_homogeneous_flag_count"]) != 19_047
        or int(profile["arrow_change_orbit_count"]) != 62
        or len(capacity_orbits) != 62
        or sum(int(row["raw_flag_weight"]) for row in capacity_orbits)
        != 19_047
        or sum(
            int(row["full_multi_jump"]["raw_tail_assignment_count"])
            for row in capacity_orbits
        )
        != 388_096
    ):
        raise RuntimeError("capacity artifact has incompatible P96 scope")
    tail_bit_distribution = collections.Counter()
    for orbit, row in enumerate(capacity_orbits, start=1):
        slot_count = int(row["full_multi_jump"]["tail_slot_count"])
        if (
            int(row["homogeneous_orbit"]) != orbit
            or int(row["raw_flag_weight"])
            * int(row["homogeneous_stabilizer_order"])
            != 1_008
            or len(row["full_multi_jump"]["tail_slots"]) != slot_count
            or int(
                row["full_multi_jump"]["raw_tail_assignment_count"]
            )
            != 1 << slot_count
        ):
            raise RuntimeError(f"invalid capacity orbit {orbit}")
        tail_bit_distribution[slot_count] += 1
    if dict(sorted(tail_bit_distribution.items())) != {
        10: 5,
        11: 7,
        12: 22,
        13: 22,
        14: 6,
    }:
        raise RuntimeError("the P96 tail-bit distribution changed")

    stagewise = read_json(directory / "stagewise.json")
    stage_rows = stagewise["orbits"]
    if (
        stagewise["schema"]
        != "rank-two-dimension25-p96-gf2-stagewise-v1"
        or stagewise["scope"]["label"] != LABEL
        or stagewise["scope"]["field"] != "GF(2)"
        or not stagewise["scope"]["complete_for_profile"]
        or int(stagewise["scope"]["complete_profile_orbit_count"]) != 62
        or len(stage_rows) != 62
    ):
        raise RuntimeError("stagewise artifact is incomplete")
    stage_by_orbit = {}
    terminal_distribution = collections.Counter()
    terminal_total = 0
    for orbit, (source, row) in enumerate(
        zip(capacity_orbits, stage_rows),
        start=1,
    ):
        tails = tuple(map(int, row["terminal_flat_tails"]))
        slot_count = int(source["full_multi_jump"]["tail_slot_count"])
        if (
            int(row["homogeneous_orbit"]) != orbit
            or int(row["tail_slot_count"]) != slot_count
            or int(row["raw_tail_assignments"]) != 1 << slot_count
            or int(row["terminal_flat_tail_count"]) != len(tails)
            or len(tails) != len(set(tails))
            or any(tail < 0 or tail >= 1 << slot_count for tail in tails)
            or int(row["stages"][-1]["survivor_count"]) != len(tails)
        ):
            raise RuntimeError(f"invalid stagewise orbit {orbit}")
        previous_survivors = 1
        introduced_slots = []
        for stage in row["stages"]:
            indices = tuple(map(int, stage["new_tail_slot_indices"]))
            distribution = {
                int(dimension): int(count)
                for dimension, count in stage[
                    "truncated_dimension_distribution"
                ].items()
            }
            expected = int(stage["expected_prefix_dimension"])
            branches = previous_survivors * (1 << len(indices))
            if (
                int(stage["input_branch_count"]) != branches
                or sum(distribution.values()) != branches
                or distribution.get(expected, 0)
                != int(stage["survivor_count"])
            ):
                raise RuntimeError(
                    f"invalid stage recurrence in orbit {orbit}"
                )
            introduced_slots.extend(indices)
            previous_survivors = int(stage["survivor_count"])
        if (
            len(introduced_slots) != len(set(introduced_slots))
            or set(introduced_slots) != set(range(slot_count))
        ):
            raise RuntimeError(
                f"stagewise slots do not partition orbit {orbit}"
            )
        stage_by_orbit[orbit] = row
        terminal_total += len(tails)
        terminal_distribution[len(tails)] += 1
    if terminal_total != 16_512 or dict(
        sorted(terminal_distribution.items())
    ) != {128: 1, 256: 58, 512: 3}:
        raise RuntimeError("the stagewise P96 totals changed")

    structural = read_json(directory / "structural.json")
    structural_rows = structural["orbits"]
    if (
        structural["schema"]
        != "rank-two-dimension25-p96-gf2-structural-v1"
        or not structural["complete"]
        or structural["counts"] != EXPECTED_STRUCTURAL
        or len(structural_rows) != 62
    ):
        raise RuntimeError("structural artifact is incomplete")
    structural_by_orbit = {}
    direct_structural_total = 0
    structural_category_totals = collections.Counter()
    for orbit, row in enumerate(structural_rows, start=1):
        staged_tails = set(
            map(int, stage_by_orbit[orbit]["terminal_flat_tails"])
        )
        equality_classes = tuple(
            tuple(map(int, values)) for values in row["equality_classes"]
        )
        equality_tails = [
            tail for values in equality_classes for tail in values
        ]
        category_by_tail = {
            int(item["tail"]): item["category"]
            for item in row["structural_rows"]
        }
        orbit_categories = collections.Counter(category_by_tail.values())
        residual = {
            tail
            for tail, category in category_by_tail.items()
            if category == "qpa_residual"
        }
        if (
            int(row["homogeneous_orbit"]) != orbit
            or int(row["terminal_flat_tail_count"]) != len(staged_tails)
            or int(row["equal_ideal_class_count"])
            != len(equality_classes)
            or len(equality_tails) != len(set(equality_tails))
            or set(equality_tails) != staged_tails
            or set(category_by_tail) != staged_tails
            or dict(sorted(orbit_categories.items()))
            != row["exclusive_structural_categories"]
            or residual != set(map(int, row["residual_tails"]))
            or int(row["qpa_residual_raw_tails"]) != len(residual)
        ):
            raise RuntimeError(f"invalid structural orbit {orbit}")
        structural_category_totals.update(orbit_categories)
        direct_structural_total += len(staged_tails) - len(residual)
        structural_by_orbit[orbit] = (
            equality_classes,
            category_by_tail,
        )
    if (
        direct_structural_total != 4_563
        or dict(sorted(structural_category_totals.items()))
        != EXPECTED_STRUCTURAL["exclusive_structural_categories"]
    ):
        raise RuntimeError("the direct structural closure total changed")

    summary = read_json(directory / "action-summary.json")
    if not summary["complete"] or summary["counts"] != EXPECTED_ACTION:
        raise RuntimeError("action summary is incomplete")
    action_paths = []
    action_sums = {key: 0 for key in EXPECTED_ACTION}
    work = []
    structurally_closed_raw_weight = 0
    for orbit in range(1, 63):
        path = directory / f"action-orbit-{orbit:03d}.json"
        action_paths.append(path)
        action = read_json(path)
        counts = action["counts"]
        equality_classes, category_by_tail = structural_by_orbit[orbit]
        action_classes = tuple(
            tuple(map(int, row["raw_tails"]))
            for row in action["equality_classes"]
        )
        if (
            action["schema"]
            != "rank-two-dimension25-p96-gf2-action-v1"
            or not action["complete"]
            or int(action["scope"]["homogeneous_orbit"]) != orbit
            or {
                frozenset(values) for values in action_classes
            }
            != {frozenset(values) for values in equality_classes}
        ):
            raise RuntimeError(f"invalid action scope {orbit}")
        permutations = tuple(
            tuple(map(int, row["ideal_class_action"]))
            for row in action["generator_actions"]
        )
        components = filtered_action_components(
            len(action_classes),
            permutations,
        )
        recorded_components = tuple(
            tuple(map(int, row["ideal_class_indices"]))
            for row in action["filtered_orbits"]
        )
        if components != recorded_components:
            raise RuntimeError(f"action components changed in orbit {orbit}")
        residual_rows = []
        for filtered in action["filtered_orbits"]:
            indices = tuple(map(int, filtered["ideal_class_indices"]))
            tails = tuple(
                sorted(
                    tail
                    for class_index in indices
                    for tail in action_classes[class_index]
                )
            )
            structural_witness = next(
                (
                    tail
                    for tail in tails
                    if category_by_tail[tail] != "qpa_residual"
                ),
                None,
            )
            if (
                list(tails) != filtered["raw_tails"]
                or int(filtered["raw_tail_weight"]) != len(tails)
                or filtered["structural_witness_tail"]
                != structural_witness
                or bool(filtered["requires_qpa"])
                != (structural_witness is None)
                or int(filtered["representative_tail"]) != tails[0]
            ):
                raise RuntimeError(
                    f"invalid filtered class in orbit {orbit}"
                )
            if structural_witness is None:
                residual_rows.append(filtered)
            else:
                structurally_closed_raw_weight += len(tails)
        if residual_rows != action["qpa_residual_filtered_orbits"]:
            raise RuntimeError(f"residual list changed in orbit {orbit}")
        for key in action_sums:
            action_sums[key] += int(counts[key])
        work.extend((orbit, row) for row in residual_rows)
    if (
        action_sums != EXPECTED_ACTION
        or len(work) != 50
        or sum(int(row["raw_tail_weight"]) for _orbit, row in work)
        != 1_824
        or structurally_closed_raw_weight != 14_688
    ):
        raise RuntimeError("the complete action partition does not add")

    qpa_paths = [
        directory / "qpa-gsz-shard-a.json",
        directory / "qpa-gsz-shard-b.json",
    ]
    qpa_rows = []
    for path, interval in zip(qpa_paths, ((0, 1), (1, 50))):
        shard = read_json(path)
        shard_work = shard["work"]
        conventions = shard["conventions"]
        if (
            shard["schema"] != "rank-two-dimension25-p96-gf2-gsz-v1"
            or not shard["complete"]
            or shard["candidate_found"]
            or (
                int(shard_work["start_index"]),
                int(shard_work["stop_index"]),
            )
            != interval
            or int(shard_work["checked_classes"])
            != interval[1] - interval[0]
            or conventions["field"] != "GF(2)"
            or conventions["qpa_module_side"] != "right"
            or conventions["path_multiplication"] != "left-to-right"
            or int(conventions["global_dimension_bound"]) != 5
            or int(conventions["terminal_projective_degree"]) != 6
        ):
            raise RuntimeError(f"invalid GSZ shard interval {interval}")
        qpa_rows.extend(shard["rows"])
    if [int(row["work_index"]) for row in qpa_rows] != list(range(50)):
        raise RuntimeError("the GSZ shard union is not exactly work 0..49")

    checked_weight = 0
    terminal_totals = [0, 0]
    for index, ((orbit, filtered), row) in enumerate(zip(work, qpa_rows)):
        source = capacity_orbits[orbit - 1]
        minimal = freeze_minimal(source["minimal_relation_layers"])
        slots = tuple(
            cover.MultiTailSlot(**slot)
            for slot in source["full_multi_jump"]["tail_slots"]
        )
        tail = int(filtered["representative_tail"])
        expected_relations = cover.serialize_relations(
            cover.filtered_relation_components(minimal, slots, tail)
        )
        if (
            int(row["homogeneous_orbit"]) != orbit
            or int(row["filtered_orbit"])
            != int(filtered["filtered_orbit"])
            or int(row["representative_tail"]) != tail
            or int(row["raw_tail_weight"])
            != int(filtered["raw_tail_weight"])
            or row["relation_components"] != expected_relations
            or row["structure"] != EXPECTED_STRUCTURE
            or row["closure"] != "global_dimension_greater_than_5"
            or len(row["simple_resolutions"]) != 1
        ):
            raise RuntimeError(f"GSZ work identity changed at index {index}")
        resolution = row["simple_resolutions"][0]
        vectors = resolution["projective_term_multiplicity_vectors"]
        terminal = resolution["terminal_projective_multiplicity_vector"]
        if (
            int(resolution["simple_index"]) != 1
            or resolution["status"]
            != "projective_dimension_at_least_term"
            or int(resolution["projective_dimension_lower_bound"]) != 6
            or resolution["finite_at_projective"] is not None
            or len(vectors) != 7
            or vectors[0] != [0, 1]
            or vectors[1] != [2, 0]
            or terminal != vectors[-1]
            or sum(terminal) <= 0
        ):
            raise RuntimeError(
                f"invalid degree-six witness at index {index}"
            )
        checked_weight += int(row["raw_tail_weight"])
        terminal_totals[0] += int(terminal[0])
        terminal_totals[1] += int(terminal[1])
    if checked_weight != 1_824 or terminal_totals != [22_333, 19_178]:
        raise RuntimeError("the GSZ witness totals changed")

    output = {
        "schema": "rank-two-dimension25-p96-gf2-verification-v1",
        "status": "verified-computationally",
        "complete": True,
        "candidate_found": False,
        "outcome": (
            "all_P96_presentations_have_global_dimension_greater_than_5"
        ),
        "scope": (
            "exact verification of the complete P96 homogeneous and tail "
            "cover, structural/action partition, and 50-class GSZ union"
        ),
        "sources": {
            "directory": str(directory),
            "filtered_actions": [str(path) for path in action_paths],
            "gsz_shards": [str(path) for path in qpa_paths],
        },
        "counts": {
            "raw_homogeneous_flags": 19_047,
            "homogeneous_arrow_change_orbits": 62,
            "representative_multi_jump_tail_cover": 388_096,
            "exact_prefix_flat_presentations": 16_512,
            "direct_structural_closures": direct_structural_total,
            "initial_structural_residual_presentations": 11_949,
            "filtered_isomorphism_classes": 411,
            "structurally_closed_filtered_classes": 361,
            "structurally_closed_raw_tail_weight": (
                structurally_closed_raw_weight
            ),
            "residuals_closed_by_filtered_transport": (
                structurally_closed_raw_weight - direct_structural_total
            ),
            "gsz_residual_filtered_classes": 50,
            "gsz_residual_raw_tail_weight": checked_weight,
            "gsz_degree_6_nonzero_classes": 50,
            "gsz_degree_6_terminal_multiplicity_totals": terminal_totals,
            "candidate_classes": 0,
        },
        "mathematical_criterion": (
            "A nonzero degree-6 projective term in the minimal projective "
            "resolution of a right simple proves projective dimension at "
            "least 6, hence global dimension greater than 5."
        ),
        "software": {"python": platform.python_version()},
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    if args.output is not None:
        args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print("candidate_found=false")


if __name__ == "__main__":
    main()
