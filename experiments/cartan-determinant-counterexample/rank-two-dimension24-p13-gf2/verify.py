#!/usr/bin/env python3
"""Verify the complete P13 cover, filtered action, and bounded-QPA audit."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPOSITORY = Path(__file__).resolve().parents[3]
DATA = REPOSITORY / "data/cartan-determinant-counterexample"
PREFIX = "rank-two-dimension24-p13-gf2"
ACTION_ORBITS = (1, 2, 3, 4)
TARGET_CARTAN = [[5, 6], [6, 7]]
EXPECTED_ACTION_COUNTS = {
    1: (512, 512, 4, 18, 6, 453, 453, 0, 0),
    2: (512, 512, 4, 18, 6, 453, 453, 0, 0),
    3: (512, 512, 4, 18, 6, 481, 417, 1, 64),
    4: (512, 512, 1, 16, 3, 464, 464, 0, 0),
}


def load(name):
    return json.loads((DATA / f"{PREFIX}-{name}").read_text())


def load_action_module():
    path = HERE / "filtered_orbits.py"
    spec = importlib.util.spec_from_file_location("p13_filtered_action", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load filtered-action implementation")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def connected_components(actions, size):
    adjacency = [set() for _index in range(size)]
    for action in actions:
        images = list(map(int, action["ideal_class_action"]))
        assert len(images) == size
        assert len(set(images)) == size
        assert all(0 <= target < size for target in images)
        for source, target in enumerate(images):
            adjacency[source].add(target)
            adjacency[target].add(source)
    seen = set()
    answer = set()
    for seed in range(size):
        if seed in seen:
            continue
        stack = [seed]
        seen.add(seed)
        component = set()
        while stack:
            current = stack.pop()
            component.add(current)
            for target in adjacency[current]:
                if target not in seen:
                    seen.add(target)
                    stack.append(target)
        answer.add(frozenset(component))
    return answer


def deserialize_images(serialized):
    return tuple(
        tuple(
            tuple(tuple(word) for word in arrow_image)
            for arrow_image in side
        )
        for side in serialized
    )


def direct_action_samples(action_code, census_row, action):
    """Check three source classes per generator by direct ideal transport."""

    minimal = action_code.deserialize_minimal(
        census_row["minimal_relation_layers"]
    )
    slots = tuple(
        action_code.MultiTailSlot(**row) for row in census_row["tail_slots"]
    )
    equality_classes = action["equality_classes"]
    samples = tuple(
        sorted({0, len(equality_classes) // 2, len(equality_classes) - 1})
    )
    target_cache = {}
    checked = 0
    for generator in action["generator_actions"]:
        images = deserialize_images(generator["arrow_images"])
        permutation = list(map(int, generator["ideal_class_action"]))
        for source_index in samples:
            source_tail = int(
                equality_classes[source_index]["representative_tail"]
            )
            target_index = permutation[source_index]
            target_tail = int(
                equality_classes[target_index]["representative_tail"]
            )
            transformed = action_code.truncated_ideal_signature(
                action_code.transform_relations(
                    action_code.filtered_relation_components(
                        minimal,
                        slots,
                        source_tail,
                    ),
                    images,
                )
            )
            target = target_cache.get(target_tail)
            if target is None:
                target = action_code.truncated_ideal_signature(
                    action_code.filtered_relation_components(
                        minimal,
                        slots,
                        target_tail,
                    )
                )
                target_cache[target_tail] = target
            assert transformed == target
            checked += 1
    return checked


def main():
    action_code = load_action_module()
    capacity = load("capacity.json")
    census = load("census.json")
    qpa = load("qpa-audit.json")

    assert capacity["label"] == "D24-S04-(2,2)-P13"
    assert capacity["field"] == "GF(2)"
    assert capacity["layers"] == [
        [2, 2],
        [1, 3],
        [2, 2],
        [1, 2],
        [1, 1],
        [1, 1],
        [1, 1],
        [1, 0],
    ]
    assert capacity["homogeneous"] == {
        "raw_flag_count": 63,
        "arrow_change_group_order": 36,
        "orbit_count": 4,
        "orbit_size_distribution": {"9": 3, "36": 1},
    }
    assert capacity["complete_same_parity_cover_count"] == 98_304
    assert [
        (
            row["full_multi_jump"]["tail_slot_count"],
            row["full_multi_jump"]["raw_tail_assignment_count"],
        )
        for row in capacity["orbits"]
    ] == [
        (15, 32_768),
        (15, 32_768),
        (14, 16_384),
        (14, 16_384),
    ]

    assert census["complete"]
    assert census["label"] == capacity["label"]
    assert Path(census["source"]).resolve() == (
        DATA / f"{PREFIX}-capacity.json"
    ).resolve()
    assert census["terminal_degree"] == 9
    assert census["counts"] == {
        "homogeneous_orbits": 4,
        "covered_raw_homogeneous_flags": 63,
        "representative_raw_multi_jump_tails": 98_304,
        "terminal_flat_raw_tails": 2_048,
        "exclusive_structural_categories": {
            "positive_weight": 120,
            "qpa_residual": 1_851,
            "quadratic_top_socle": 60,
            "saorin_guard_only": 17,
        },
        "qpa_residual_raw_tails": 1_851,
    }
    census_by_orbit = {
        int(row["homogeneous_orbit"]): row for row in census["orbits"]
    }
    assert set(census_by_orbit) == set(ACTION_ORBITS)
    for row in census_by_orbit.values():
        assert [int(stage["degree"]) for stage in row["stages"]] == [
            4,
            5,
            6,
            7,
            8,
            9,
        ]
        terminal = list(map(int, row["terminal_flat_tails"]))
        assert len(terminal) == len(set(terminal)) == 512
        assert sum(row["exclusive_structural_categories"].values()) == 512
        residual = [
            int(residual_row["tail"])
            for residual_row in row["residual_rows"]
        ]
        assert len(residual) == len(set(residual))
        assert set(residual).issubset(terminal)
        assert len(residual) == int(row["qpa_residual_raw_tail_count"])

    action_qpa_keys = set()
    action_input_residuals = 0
    action_closed_residuals = 0
    action_qpa_weight = 0
    action_qpa_classes = 0
    sampled_equalities = 0
    for orbit in ACTION_ORBITS:
        action = load(f"filtered-orbit{orbit}.json")
        assert action["complete"]
        assert int(action["homogeneous_orbit"]) == orbit
        assert Path(action["sources"]["census"]).resolve() == (
            DATA / f"{PREFIX}-census.json"
        ).resolve()
        counts = action["counts"]
        assert (
            counts["exact_target_raw_tails"],
            counts["equal_ideal_classes"],
            counts["homogeneous_stabilizer_order"],
            counts["available_action_generators"],
            counts["filtered_isomorphism_orbits"],
            counts["input_structural_residual_raw_tails"],
            counts["residuals_closed_by_orbit_saturation"],
            counts["qpa_residual_filtered_orbits"],
            counts["qpa_residual_raw_tail_weight"],
        ) == EXPECTED_ACTION_COUNTS[orbit]

        exact_tails = set(
            map(int, census_by_orbit[orbit]["terminal_flat_tails"])
        )
        equality_classes = action["equality_classes"]
        equality_tails = [
            int(tail)
            for row in equality_classes
            for tail in row["raw_tails"]
        ]
        assert len(equality_tails) == len(set(equality_tails))
        assert set(equality_tails) == exact_tails

        computed_components = connected_components(
            action["generator_actions"],
            len(equality_classes),
        )
        recorded_components = {
            frozenset(map(int, row["ideal_class_indices"]))
            for row in action["filtered_orbits"]
        }
        assert computed_components == recorded_components
        source_residuals = {
            int(row["tail"])
            for row in census_by_orbit[orbit]["residual_rows"]
        }
        recorded_residuals = {
            int(tail)
            for row in action["filtered_orbits"]
            for tail in row["structural_residual_raw_tails"]
        }
        assert recorded_residuals == source_residuals

        sampled_equalities += direct_action_samples(
            action_code,
            census_by_orbit[orbit],
            action,
        )
        for row in action["qpa_residual_filtered_orbits"]:
            assert row["requires_qpa"]
            assert row["structural_residual_raw_tails"]
            assert not row["structurally_closed_raw_tails"]
            action_qpa_keys.add(
                (
                    orbit,
                    int(row["filtered_orbit"]),
                    int(row["representative_tail"]),
                )
            )
        action_input_residuals += counts[
            "input_structural_residual_raw_tails"
        ]
        action_closed_residuals += counts[
            "residuals_closed_by_orbit_saturation"
        ]
        action_qpa_weight += counts["qpa_residual_raw_tail_weight"]
        action_qpa_classes += counts["qpa_residual_filtered_orbits"]

    assert sampled_equalities == 210
    assert (
        action_input_residuals,
        action_closed_residuals,
        action_qpa_classes,
        action_qpa_weight,
    ) == (1_851, 1_787, 1, 64)
    assert action_closed_residuals + action_qpa_weight == 1_851

    assert qpa["complete"]
    assert qpa["outcome"] == (
        "exact_exclusion_for_global_dimension_at_most_5"
    )
    assert qpa["software"]["qpa_engine"] == "qpa-rust 0.1.0"
    assert qpa["conventions"]["field"] == "GF(2)"
    assert qpa["conventions"]["qpa_module_side"] == "right"
    assert qpa["counts"] == {
        "action_homogeneous_orbits": 4,
        "input_qpa_residual_filtered_orbits": 1,
        "input_qpa_residual_raw_tail_weight": 64,
        "checked_qpa_residual_filtered_orbits": 1,
        "checked_qpa_residual_raw_tail_weight": 64,
        "closure_orbit_distribution": {
            "global_dimension_greater_than_5": 1
        },
        "closure_raw_tail_weight_distribution": {
            "global_dimension_greater_than_5": 64
        },
        "unresolved_orbit_distribution": {},
    }
    assert len(qpa["rows"]) == 1
    qpa_row = qpa["rows"][0]
    assert {
        (
            int(qpa_row["homogeneous_orbit"]),
            int(qpa_row["filtered_orbit"]),
            int(qpa_row["representative_tail"]),
        )
    } == action_qpa_keys
    structure = qpa_row["structure"]
    assert structure["dimension"] == 24
    assert structure["is_admissible"]
    assert structure["loewy_length"] == 9
    assert structure["repository_cartan"] == TARGET_CARTAN
    bounded = qpa_row["bounded_right_global_dimension"]
    witness = bounded["witness"]
    assert bounded["status"] == "exceeds_bound"
    assert bounded["bound"] == 5
    assert bounded["module_side"] == "right"
    assert witness["omega_degree"] == 6
    assert witness["projective_dimension_lower_bound"] == 6
    assert witness["omega_is_projective"] is False
    assert any(int(value) > 0 for value in witness["omega_dimension_vector"])

    direct_structural = 120 + 60 + 17
    assert direct_structural + action_closed_residuals + action_qpa_weight == (
        2_048
    )
    print(
        "verified P13: 98,304 complete same-parity tails, 2,048 exact "
        "targets, 197 direct structural closures, 1,787 further tails "
        "closed by exact filtered isomorphism, and the one QPA class "
        "covering the last 64 tails has right global dimension > 5"
    )


if __name__ == "__main__":
    main()
