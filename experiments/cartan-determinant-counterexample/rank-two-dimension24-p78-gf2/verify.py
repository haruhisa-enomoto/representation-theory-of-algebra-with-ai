#!/usr/bin/env python3
"""Verify the complete P78 cover, filtered action, and bounded-QPA audit."""

from __future__ import annotations

import collections
import json
from pathlib import Path


REPOSITORY = Path(__file__).resolve().parents[3]
DATA = REPOSITORY / "data/cartan-determinant-counterexample"
PREFIX = "rank-two-dimension24-p78-gf2"
ACTION_ORBITS = (1, 2, 60, 61, 62, 63, 64)
TARGET_CARTAN = [[5, 6], [6, 7]]
EXPECTED_ACTION_COUNTS = {
    1: (256, 30, 178, 118, 8, 60),
    2: (256, 24, 200, 104, 8, 96),
    60: (256, 16, 199, 151, 3, 48),
    61: (256, 32, 193, 105, 11, 88),
    62: (256, 16, 236, 60, 11, 176),
    63: (256, 20, 219, 83, 10, 136),
    64: (256, 12, 231, 103, 6, 128),
}


def load(name):
    return json.loads((DATA / f"{PREFIX}-{name}").read_text())


def connected_components(actions, size):
    adjacency = [set() for _index in range(size)]
    for action in actions:
        images = action["ideal_class_action"]
        assert len(images) == size
        assert len(set(images)) == size
        assert all(0 <= int(target) < size for target in images)
        for source, target in enumerate(images):
            adjacency[source].add(int(target))
            adjacency[int(target)].add(source)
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


def main():
    capacity = load("capacity.json")
    census = load("census.json")
    qpa = load("qpa-audit.json")
    qpa_action = load("qpa-action-audit.json")

    assert capacity["label"] == "D24-S04-(2,2)-P78"
    assert capacity["field"] == "GF(2)"
    assert capacity["layers"] == [
        [2, 2],
        [2, 3],
        [2, 4],
        [2, 3],
        [2, 0],
    ]
    assert capacity["homogeneous"] == {
        "raw_flag_count": 1_107,
        "arrow_change_group_order": 36,
        "orbit_count": 64,
        "orbit_size_distribution": {"9": 11, "18": 50, "36": 3},
    }
    assert capacity["complete_same_parity_cover_count"] == 32_768
    assert len(capacity["orbits"]) == 64
    assert all(
        row["full_multi_jump"]["tail_slot_count"] == 9
        and row["full_multi_jump"]["raw_tail_assignment_count"] == 512
        and row["full_multi_jump"]["tail_slot_count_by_target_degree"]
        == {"4": 7, "5": 2}
        for row in capacity["orbits"]
    )
    assert collections.Counter(
        row["one_jump"]["gauge_quotient_dimension"]
        for row in capacity["orbits"]
    ) == {5: 3, 6: 3, 7: 58}
    assert sum(
        row["one_jump"]["gauge_cover_count"]
        for row in capacity["orbits"]
    ) == 7_712

    assert census["complete"]
    assert census["label"] == capacity["label"]
    assert Path(census["source"]).resolve() == (
        DATA / f"{PREFIX}-capacity.json"
    ).resolve()
    assert census["terminal_degree"] == 6
    assert census["counts"] == {
        "homogeneous_orbits": 64,
        "covered_raw_homogeneous_flags": 1_107,
        "representative_raw_multi_jump_tails": 32_768,
        "terminal_flat_raw_tails": 30_976,
        "exclusive_structural_categories": {
            "positive_weight": 29_189,
            "qpa_residual": 1_456,
            "quadratic_top_socle": 256,
            "saorin_guard_only": 75,
        },
        "qpa_residual_raw_tails": 1_456,
    }
    assert len(census["orbits"]) == 64
    census_by_orbit = {
        int(row["homogeneous_orbit"]): row for row in census["orbits"]
    }
    assert set(census_by_orbit) == set(range(1, 65))
    for orbit, row in census_by_orbit.items():
        assert [int(stage["degree"]) for stage in row["stages"]] == [
            4,
            5,
            6,
        ]
        terminal = list(map(int, row["terminal_flat_tails"]))
        assert len(terminal) == len(set(terminal))
        assert len(terminal) == int(row["terminal_flat_tail_count"])
        assert sum(row["exclusive_structural_categories"].values()) == len(
            terminal
        )
        residual = [
            int(residual_row["tail"])
            for residual_row in row["residual_rows"]
        ]
        assert len(residual) == len(set(residual))
        assert set(residual).issubset(terminal)
        assert len(residual) == int(row["qpa_residual_raw_tail_count"])
        if orbit not in ACTION_ORBITS:
            assert not residual

    action_qpa_keys = set()
    action_input_residuals = 0
    action_closed_residuals = 0
    action_qpa_weight = 0
    action_qpa_classes = 0
    for orbit in ACTION_ORBITS:
        action = load(f"filtered-orbit{orbit}.json")
        assert action["complete"]
        assert int(action["homogeneous_orbit"]) == orbit
        assert Path(action["sources"]["census"]).resolve() == (
            DATA / f"{PREFIX}-census.json"
        ).resolve()
        counts = action["counts"]
        expected = EXPECTED_ACTION_COUNTS[orbit]
        assert (
            counts["exact_target_raw_tails"],
            counts["filtered_isomorphism_orbits"],
            counts["input_structural_residual_raw_tails"],
            counts["residuals_closed_by_orbit_saturation"],
            counts["qpa_residual_filtered_orbits"],
            counts["qpa_residual_raw_tail_weight"],
        ) == expected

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
        assert counts["equal_ideal_classes"] == len(equality_classes)

        computed_components = connected_components(
            action["generator_actions"],
            len(equality_classes),
        )
        recorded_components = {
            frozenset(map(int, row["ideal_class_indices"]))
            for row in action["filtered_orbits"]
        }
        assert computed_components == recorded_components
        filtered_tails = [
            int(tail)
            for row in action["filtered_orbits"]
            for tail in row["raw_tails"]
        ]
        assert len(filtered_tails) == len(set(filtered_tails))
        assert set(filtered_tails) == exact_tails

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

    assert (
        action_input_residuals,
        action_closed_residuals,
        action_qpa_classes,
        action_qpa_weight,
    ) == (1_456, 724, 57, 732)
    assert action_closed_residuals + action_qpa_weight == 1_456

    assert qpa_action["status"] == "verified-computationally"
    assert qpa_action["counts"] == {
        "homogeneous_orbits": 7,
        "action_generators": 90,
        "qpa_ideal_equalities": 270,
    }
    assert len(qpa_action["rows"]) == 270
    assert {
        int(row["homogeneous_orbit"]) for row in qpa_action["rows"]
    } == set(ACTION_ORBITS)

    assert qpa["complete"]
    assert qpa["outcome"] == (
        "exact_exclusion_for_global_dimension_at_most_5"
    )
    assert qpa["software"]["qpa_engine"] == "qpa-rust 0.1.0"
    assert qpa["conventions"]["field"] == "GF(2)"
    assert qpa["conventions"]["qpa_module_side"] == "right"
    assert qpa["counts"] == {
        "action_homogeneous_orbits": 7,
        "input_qpa_residual_filtered_orbits": 57,
        "input_qpa_residual_raw_tail_weight": 732,
        "checked_qpa_residual_filtered_orbits": 57,
        "checked_qpa_residual_raw_tail_weight": 732,
        "closure_orbit_distribution": {
            "global_dimension_greater_than_5": 57
        },
        "closure_raw_tail_weight_distribution": {
            "global_dimension_greater_than_5": 732
        },
        "unresolved_orbit_distribution": {},
    }
    qpa_keys = {
        (
            int(row["homogeneous_orbit"]),
            int(row["filtered_orbit"]),
            int(row["representative_tail"]),
        )
        for row in qpa["rows"]
    }
    assert qpa_keys == action_qpa_keys
    assert len(qpa["rows"]) == 57
    for row in qpa["rows"]:
        structure = row["structure"]
        assert structure["dimension"] == 24
        assert structure["is_admissible"]
        assert structure["loewy_length"] == 6
        assert structure["repository_cartan"] == TARGET_CARTAN
        bounded = row["bounded_right_global_dimension"]
        witness = bounded["witness"]
        assert bounded["status"] == "exceeds_bound"
        assert bounded["bound"] == 5
        assert bounded["module_side"] == "right"
        assert witness["simple_index"] == 0
        assert witness["omega_degree"] == 6
        assert witness["projective_dimension_lower_bound"] == 6
        assert witness["omega_is_projective"] is False
        assert all(
            int(value) >= 0 for value in witness["omega_dimension_vector"]
        )
        assert any(
            int(value) > 0 for value in witness["omega_dimension_vector"]
        )

    direct_structural = 29_189 + 256 + 75
    assert direct_structural + action_closed_residuals + action_qpa_weight == (
        30_976
    )
    print(
        "verified P78: 32,768 complete same-parity tails, 30,976 exact "
        "targets, 29,520 direct structural closures, 724 further tails "
        "closed by exact filtered isomorphism (270 sampled QPA action "
        "equalities), and 57 QPA classes covering 732 tails all have right "
        "global dimension > 5"
    )


if __name__ == "__main__":
    main()
