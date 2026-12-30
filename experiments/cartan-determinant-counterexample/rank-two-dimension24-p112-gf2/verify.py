#!/usr/bin/env python3
"""Verify the complete P112 census, action, and bounded-QPA cover."""

from __future__ import annotations

import json
from pathlib import Path


REPOSITORY = Path(__file__).resolve().parents[3]
DATA = REPOSITORY / "data/cartan-determinant-counterexample"
PREFIX = "rank-two-dimension24-p112-gf2"
TARGET_CARTAN = [[5, 6], [6, 7]]


def load(name):
    return json.loads((DATA / f"{PREFIX}-{name}").read_text())


def connected_components(actions, size):
    adjacency = [set() for _index in range(size)]
    for action in actions:
        images = action["ideal_class_action"]
        assert len(images) == size
        assert None not in images
        assert len(set(images)) == size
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


def main():
    census = load("census.json")
    structures = load("qpa-structures.json")
    assert census["complete"]
    assert census["counts"] == {
        "homogeneous_orbits": 4,
        "covered_raw_homogeneous_flags": 63,
        "representative_raw_multi_jump_tails": 17408,
        "terminal_flat_raw_tails": 3072,
        "exclusive_structural_categories": {
            "path_length_graded": 2,
            "positive_weight": 173,
            "qpa_residual": 2825,
            "quadratic_top_socle": 32,
            "saorin_guard_only": 40,
        },
        "qpa_residual_raw_tails": 2825,
    }
    assert structures["complete"]
    assert len(structures["rows"]) == 3072
    for row in structures["rows"]:
        structure = row["structure"]
        assert structure["dimension"] == 24
        assert structure["is_admissible"]
        assert structure["loewy_length"] == 7
        assert structure["repository_cartan"] == TARGET_CARTAN

    action_names = {
        1: "filtered-orbit1.json",
        2: "filtered-orbit2-host.json",
        3: "filtered-orbit3-host.json",
        4: "filtered-orbit4-host.json",
    }
    qpa_names = {
        1: "qpa-filtered-orbit1.json",
        2: "qpa-filtered-orbit2.json",
        3: "qpa-filtered-orbit3.json",
        4: "qpa-filtered-orbit4.json",
    }
    expected_tail_counts = {1: 2048, 2: 512, 3: 256, 4: 256}
    expected_action_components = {1: 60, 2: 36, 3: 14, 4: 14}
    expected_qpa_components = {1: 31, 2: 16, 3: 2, 4: 13}
    expected_qpa_weights = {1: 1248, 2: 256, 3: 48, 4: 248}

    total_action_closed = 0
    total_qpa_weight = 0
    total_qpa_components = 0
    for orbit in range(1, 5):
        action = load(action_names[orbit])
        assert action["complete"]
        counts = action["counts"]
        size = expected_tail_counts[orbit]
        assert counts["exact_target_raw_tails"] == size
        assert counts["equal_ideal_classes"] == size
        assert (
            counts["fully_slice_preserving_action_generators"]
            == counts["available_action_generators"]
        )
        assert counts["outside_slice_generator_images"] == 0
        computed_components = connected_components(
            action["generator_actions"], size
        )
        recorded_components = {
            frozenset(row["ideal_class_indices"])
            for row in action["filtered_orbits"]
        }
        assert computed_components == recorded_components
        assert len(recorded_components) == expected_action_components[orbit]
        assert (
            counts["qpa_residual_filtered_orbits"]
            == expected_qpa_components[orbit]
        )
        assert (
            counts["qpa_residual_raw_tail_weight"]
            == expected_qpa_weights[orbit]
        )
        expected_qpa_representatives = {
            int(row["representative_tail"])
            for row in action["qpa_residual_filtered_orbits"]
        }

        audit = load(qpa_names[orbit])
        assert audit["complete"]
        audit_counts = audit["counts"]
        assert (
            audit_counts["checked_qpa_residual_filtered_orbits"]
            == expected_qpa_components[orbit]
        )
        assert (
            audit_counts["checked_qpa_residual_raw_tail_weight"]
            == expected_qpa_weights[orbit]
        )
        assert audit_counts["unresolved_orbit_distribution"] == {}
        assert audit_counts["closure_orbit_distribution"] == {
            "global_dimension_greater_than_5": (
                expected_qpa_components[orbit]
            )
        }
        assert {
            int(row["representative_tail"]) for row in audit["rows"]
        } == expected_qpa_representatives
        for row in audit["rows"]:
            bounded = row["bounded_right_global_dimension"]
            assert bounded["status"] == "exceeds_bound"
            assert bounded["bound"] == 5
            assert bounded["witness"]["omega_degree"] == 6
            assert (
                bounded["witness"]["projective_dimension_lower_bound"]
                == 6
            )
        total_action_closed += counts[
            "residuals_closed_by_orbit_saturation"
        ]
        total_qpa_weight += expected_qpa_weights[orbit]
        total_qpa_components += expected_qpa_components[orbit]

    assert total_action_closed == 1025
    assert total_qpa_weight == 1800
    assert total_action_closed + total_qpa_weight == 2825
    assert total_qpa_components == 62
    print(
        "verified P112: 3072 target tails, 2825 structural residuals, "
        "1025 closed by exact filtered isomorphism, 62 QPA classes "
        "covering 1800 tails all have right global dimension > 5"
    )


if __name__ == "__main__":
    main()
