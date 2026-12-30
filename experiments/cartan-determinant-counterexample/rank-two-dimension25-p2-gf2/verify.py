#!/usr/bin/env python3
"""Verify the compact complete D25 P2 GF(2) artifact."""

from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path


LABEL = "D25-S12-(2,2)-P2"
REPOSITORY = Path(__file__).resolve().parents[3]
DEFAULT_INPUT = (
    REPOSITORY
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension25-p2-gf2-closure.json"
)
TARGET_LAYERS = [
    [2, 2],
    [2, 2],
    [3, 1],
    [2, 2],
    [4, 1],
    [0, 2],
]
EXPECTED_STRUCTURAL = {
    "positive_weight": 17,
    "qpa_residual": 154,
    "quadratic_top_socle": 80,
    "saorin_guard_only": 5,
}


def action_components(actions, size):
    adjacency = [set() for _index in range(size)]
    for action in actions:
        permutation = list(map(int, action["ideal_class_action"]))
        assert sorted(permutation) == list(range(size))
        assert action["qpa_audit_target_class"] == permutation[
            action["qpa_audit_source_class"]
        ]
        for source, target in enumerate(permutation):
            adjacency[source].add(target)
            adjacency[target].add(source)
    seen = set()
    answer = []
    for seed in range(size):
        if seed in seen:
            continue
        seen.add(seed)
        pending = [seed]
        component = []
        while pending:
            current = pending.pop()
            component.append(current)
            for target in adjacency[current]:
                if target not in seen:
                    seen.add(target)
                    pending.append(target)
        answer.append(tuple(sorted(component)))
    return tuple(answer)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    args = parser.parse_args()
    payload = json.loads(args.input.read_text())

    assert payload["schema"] == "rank-two-dimension25-p2-gf2-complete-v1"
    assert payload["label"] == LABEL
    assert payload["complete"]
    assert payload["outcome"] == (
        "full_box_closed_for_global_dimension_at_most_5"
    )
    assert payload["candidate"] is None

    counts = payload["counts"]
    assert counts == {
        "raw_tail_assignments": 131_072,
        "exact_target_raw_tails": 256,
        "equal_ideal_classes": 256,
        "homogeneous_stabilizer_generators": 2,
        "filtered_arrow_lift_generators": 18,
        "total_filtered_action_generators": 20,
        "filtered_isomorphism_orbits": 12,
        "structural_categories_on_exact_raw_tails": EXPECTED_STRUCTURAL,
        "structurally_closed_filtered_orbits": 11,
        "qpa_residual_filtered_orbits": 1,
        "bounded_qpa_checked_orbits": 1,
        "bounded_qpa_closure_distribution": {
            "global_dimension_greater_than_5": 1
        },
        "candidate_count_before_immediate_stop": 0,
        "terminal_flat_raw_tails": 256,
    }

    stages = payload["staged_validity"]["stages"]
    assert [
        (
            row["degree"],
            row["new_tail_bit_count"],
            row["input_branch_count"],
            row["truncated_dimension_distribution"],
            row["survivor_count"],
        )
        for row in stages
    ] == [
        (4, 8, 256, {"18": 256}, 256),
        (
            5,
            5,
            8_192,
            {"19": 2_816, "20": 2_304, "21": 3_008, "23": 64},
            64,
        ),
        (6, 4, 1_024, {"24": 768, "25": 256}, 256),
        (7, 0, 256, {"25": 256}, 256),
    ]
    terminal = set(payload["staged_validity"]["terminal_flat_tails"])
    assert len(terminal) == 256

    checked = payload["qpa_checked_terminal_flat_presentations"]
    assert len(checked) == 256
    assert {int(row["tail"]) for row in checked} == terminal
    assert all(row["exact_target"] for row in checked)
    for row in checked:
        structure = row["structure"]
        assert structure["dimension"] == 25
        assert structure["is_admissible"]
        assert structure["loewy_length"] == 7
        assert structure["repository_cartan"] == [[5, 4], [9, 7]]
        assert structure["radical_layers_by_path_start"] == TARGET_LAYERS
        assert "host_truncated_ideal_signature" in row
        assert "qpa_canonical_groebner_signature" in row
    assert set(payload["exact_target_raw_tails"]) == terminal

    classes = payload["equality_classes"]
    assert len(classes) == 256
    assert all(len(row["raw_tails"]) == 1 for row in classes)
    assert {
        int(row["raw_tails"][0]) for row in classes
    } == terminal

    structural = collections.Counter(
        row["category"] for row in payload["structural_rows"]
    )
    assert dict(sorted(structural.items())) == EXPECTED_STRUCTURAL

    actions = payload["filtered_action_generators"]
    assert len(actions) == 20
    computed_components = action_components(actions, len(classes))
    assert len(computed_components) == 12
    recorded_components = tuple(
        sorted(
            tuple(sorted(map(int, row["ideal_class_indices"])))
            for row in payload["filtered_isomorphism_orbits"]
        )
    )
    assert tuple(sorted(computed_components)) == recorded_components

    orbits = payload["filtered_isomorphism_orbits"]
    assert sum(int(row["raw_tail_weight"]) for row in orbits) == 256
    residual = [row for row in orbits if row["requires_qpa"]]
    assert len(residual) == 1
    assert residual[0]["filtered_orbit"] == 12
    assert residual[0]["representative_tail"] == 9_984
    assert residual[0]["raw_tail_weight"] == 16

    bounded = payload["bounded_qpa_rows"]
    assert len(bounded) == 1
    row = bounded[0]
    assert row["filtered_orbit"] == 12
    assert row["closure"] == "global_dimension_greater_than_5"
    decision = row["bounded_right_global_dimension"]
    assert decision["status"] == "exceeds_bound"
    assert decision["bound"] == 5
    assert decision["module_side"] == "right"
    assert decision["witness"] == {
        "simple_index": 0,
        "omega_degree": 6,
        "omega_dimension_vector": [94, 165],
        "omega_is_projective": False,
        "projective_dimension_lower_bound": 6,
    }

    result = {
        "status": "passed",
        "raw_tail_assignments": 131_072,
        "terminal_flat_and_qpa_exact": 256,
        "filtered_isomorphism_orbits": 12,
        "structurally_closed_orbits": 11,
        "qpa_residual_orbits": 1,
        "residual_witness": {
            "representative_tail": 9_984,
            "omega_degree": 6,
            "omega_dimension_vector": [94, 165],
        },
        "candidate": None,
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
