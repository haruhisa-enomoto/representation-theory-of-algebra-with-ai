#!/usr/bin/env python3
"""Verify the serialized invariants of the complete D25 P5 GF(2) run."""

from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path


REPOSITORY = Path(__file__).resolve().parents[3]
DEFAULT_INPUT = (
    REPOSITORY
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension25-p5-gf2-closure.json"
)
LABEL = "D25-S14-(3,1)-P5"
TARGET_LAYERS = [
    [3, 1],
    [1, 2],
    [2, 1],
    [1, 2],
    [2, 1],
    [1, 2],
    [2, 1],
    [1, 0],
]
EXPECTED_STRUCTURAL = {
    "positive_weight": 28,
    "qpa_residual": 218,
    "quadratic_top_socle": 8,
    "saorin_guard_only": 2,
}


def connected_component_count(actions, size):
    adjacency = [set() for _index in range(size)]
    for action in actions:
        permutation = list(map(int, action["ideal_class_action"]))
        if sorted(permutation) != list(range(size)):
            raise RuntimeError("an action row is not a permutation")
        if (
            action["qpa_audit_target_class"]
            != permutation[action["qpa_audit_source_class"]]
        ):
            raise RuntimeError("a serialized QPA action audit changed")
        for source, target in enumerate(permutation):
            adjacency[source].add(target)
            adjacency[target].add(source)

    seen = set()
    components = 0
    for seed in range(size):
        if seed in seen:
            continue
        components += 1
        seen.add(seed)
        pending = [seed]
        while pending:
            current = pending.pop()
            for target in adjacency[current]:
                if target not in seen:
                    seen.add(target)
                    pending.append(target)
    return components


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    args = parser.parse_args()
    payload = json.loads(args.input.read_text())

    assert payload["schema"] == "rank-two-dimension25-p5-gf2-complete-v1"
    assert payload["label"] == LABEL
    assert payload["complete"]
    assert payload["outcome"] == (
        "full_box_closed_for_global_dimension_at_most_5"
    )
    assert payload["candidate"] is None

    counts = payload["counts"]
    assert counts == {
        "raw_tail_assignments": 1_024,
        "exact_target_raw_tails": 256,
        "equal_ideal_classes": 256,
        "homogeneous_stabilizer_generators": 3,
        "filtered_arrow_lift_generators": 21,
        "total_filtered_action_generators": 24,
        "filtered_isomorphism_orbits": 1,
        "structural_categories_on_exact_raw_tails": EXPECTED_STRUCTURAL,
        "structurally_closed_filtered_orbits": 1,
        "qpa_residual_filtered_orbits": 0,
        "bounded_qpa_checked_orbits": 0,
        "bounded_qpa_closure_distribution": {},
        "candidate_count_before_immediate_stop": 0,
    }
    assert payload["raw_structure_distributions"]["dimension"] == {
        "17": 512,
        "23": 256,
        "25": 256,
    }
    assert payload["raw_structure_distributions"]["loewy_length"] == {
        "6": 512,
        "8": 256,
        "9": 256,
    }

    raw = payload["raw_presentations"]
    assert [row["tail"] for row in raw] == list(range(1_024))
    valid = [
        int(row["tail"]) for row in raw if row["exact_target"]
    ]
    assert valid == payload["exact_target_raw_tails"]
    assert len(valid) == 256
    for row in raw:
        structure = row["structure"]
        if row["exact_target"]:
            assert structure["dimension"] == 25
            assert structure["is_admissible"]
            assert structure["loewy_length"] == 9
            assert structure["repository_cartan"] == [[5, 4], [9, 7]]
            assert (
                structure["radical_layers_by_path_start"]
                == TARGET_LAYERS
            )
            assert "host_truncated_ideal_signature" in row
            assert "qpa_canonical_groebner_signature" in row

    classes = payload["equality_classes"]
    assert len(classes) == 256
    assert all(len(row["raw_tails"]) == 1 for row in classes)
    assert sorted(
        int(row["raw_tails"][0]) for row in classes
    ) == valid

    structural = collections.Counter(
        row["category"] for row in payload["structural_rows"]
    )
    assert dict(sorted(structural.items())) == EXPECTED_STRUCTURAL

    actions = payload["filtered_action_generators"]
    assert len(actions) == 24
    assert connected_component_count(actions, len(classes)) == 1

    orbits = payload["filtered_isomorphism_orbits"]
    assert len(orbits) == 1
    orbit = orbits[0]
    assert orbit["raw_tail_weight"] == 256
    assert orbit["raw_tails"] == valid
    assert orbit["structural_category_distribution"] == EXPECTED_STRUCTURAL
    assert orbit["structural_witness_tail"] == 0
    witness = orbit["structural_witness"]
    assert witness["category"] == "quadratic_top_socle"
    assert witness["witness"]["top_test_dimensions"] == [0, 1, 1, 0]
    assert not orbit["requires_qpa"]
    assert payload["bounded_qpa_rows"] == []

    result = {
        "status": "passed",
        "raw_tail_assignments": 1_024,
        "exact_target_raw_tails": 256,
        "filtered_isomorphism_orbits": 1,
        "action_generators": 24,
        "structural_witness": {
            "tail": 0,
            "category": "quadratic_top_socle",
            "top_test_dimensions": [0, 1, 1, 0],
        },
        "candidate": None,
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
