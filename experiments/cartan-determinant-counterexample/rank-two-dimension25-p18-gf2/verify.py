#!/usr/bin/env python3
"""Verify the complete Claim-171 D25 P18 closure over GF(2)."""

from __future__ import annotations

import collections
import json
from pathlib import Path


REPOSITORY = Path(__file__).resolve().parents[3]
DATA = REPOSITORY / "data/cartan-determinant-counterexample"
COST = DATA / "rank-two-dimension25-p5-p18-gf2-cover-cost.json"
CLOSURE = DATA / "rank-two-dimension25-p18-gf2-closure.json"
LABEL = "D25-S14-(3,1)-P18"
LAYERS = [
    [3, 1],
    [1, 3],
    [3, 1],
    [1, 2],
    [2, 1],
    [1, 1],
    [1, 1],
    [1, 0],
]
CARTAN = [[5, 4], [9, 7]]


def load(path: Path):
    return json.loads(path.read_text())


def connected_components(permutations, size):
    adjacency = [set() for _index in range(size)]
    for permutation in permutations:
        assert sorted(permutation) == list(range(size))
        for source, target in enumerate(permutation):
            adjacency[source].add(target)
            adjacency[target].add(source)
    components = []
    seen = set()
    for seed in range(size):
        if seed in seen:
            continue
        stack = [seed]
        seen.add(seed)
        component = []
        while stack:
            current = stack.pop()
            component.append(current)
            for target in adjacency[current]:
                if target not in seen:
                    seen.add(target)
                    stack.append(target)
        components.append(tuple(sorted(component)))
    return components


def main() -> None:
    cost = load(COST)
    assert cost["status"] == "verified-computationally"
    profiles = {row["label"]: row for row in cost["profiles"]}
    assert set(profiles) == {
        "D25-S14-(3,1)-P5",
        "D25-S14-(3,1)-P18",
    }
    profile = profiles[LABEL]
    assert profile["completed"]
    assert profile["raw_homogeneous_flag_count"] == 21
    assert profile["arrow_change_orbit_count"] == 1
    assert profile["complete_same_parity_cover_count"] == 128
    assert profile["tail_slot_count_distribution"] == {"7": 1}

    closure = load(CLOSURE)
    assert closure["complete"]
    assert closure["status"] == "verified-computationally"
    assert closure["outcome"] == (
        "full_box_closed_for_global_dimension_at_most_5"
    )
    assert closure["label"] == LABEL
    assert closure["profile"]["cartan"] == CARTAN
    assert closure["profile"]["arrow_counts"] == [3, 1]
    assert closure["profile"]["radical_layers_by_path_start"] == LAYERS
    assert closure["conventions"]["field"] == "GF(2)"
    assert closure["conventions"]["global_dimension_bound"] == 5

    expected_targets = [
        tail
        for tail in range(128)
        if (tail & 1) == ((tail >> 6) & 1)
    ]
    assert closure["exact_target_raw_tails"] == expected_targets
    presentations = closure["raw_presentations"]
    assert [row["tail"] for row in presentations] == list(range(128))
    assert [
        row["tail"] for row in presentations if row["exact_target"]
    ] == expected_targets
    assert collections.Counter(
        int(row["structure"]["dimension"]) for row in presentations
    ) == {23: 64, 25: 64}
    for row in presentations:
        structure = row["structure"]
        assert structure["is_admissible"]
        if row["exact_target"]:
            assert structure["dimension"] == 25
            assert structure["loewy_length"] == 9
            assert structure["repository_cartan"] == CARTAN
            assert structure["radical_layers_by_path_start"] == LAYERS
        else:
            assert structure["dimension"] == 23
            assert structure["loewy_length"] == 8

    equality_classes = closure["equality_classes"]
    assert len(equality_classes) == 64
    assert [row["ideal_class"] for row in equality_classes] == list(
        range(64)
    )
    assert [row["representative_tail"] for row in equality_classes] == (
        expected_targets
    )
    assert all(
        row["raw_tails"] == [row["representative_tail"]]
        for row in equality_classes
    )

    generators = closure["filtered_action_generators"]
    assert len(generators) == 24
    assert collections.Counter(row["kind"] for row in generators) == {
        "homogeneous_stabilizer": 3,
        "filtered_arrow_lift": 21,
    }
    permutations = []
    for row in generators:
        permutation = list(map(int, row["ideal_class_action"]))
        assert len(permutation) == 64
        source = int(row["qpa_audit_source_class"])
        assert int(row["qpa_audit_target_class"]) == permutation[source]
        permutations.append(permutation)
    assert connected_components(permutations, 64) == [tuple(range(64))]

    filtered = closure["filtered_isomorphism_orbits"]
    assert len(filtered) == 1
    orbit = filtered[0]
    assert orbit["ideal_class_indices"] == list(range(64))
    assert orbit["raw_tails"] == expected_targets
    assert orbit["raw_tail_weight"] == 64
    assert orbit["structural_category_distribution"] == {
        "path_length_graded": 1,
        "positive_weight": 15,
        "qpa_residual": 48,
    }
    assert orbit["structural_witness_tail"] == 0
    assert orbit["structural_witness"]["category"] == "path_length_graded"
    assert orbit["structural_witness"]["witness"][
        "positive_integral_weight"
    ] == [1, 1, 1, 1]
    assert not orbit["requires_qpa"]
    assert closure["bounded_qpa_rows"] == []
    assert closure["candidate"] is None
    assert closure["counts"]["qpa_residual_filtered_orbits"] == 0
    assert closure["counts"]["candidate_count_before_immediate_stop"] == 0
    print(
        "verified D25 P18: 128 complete tails, 64 exact targets, "
        "one filtered-isomorphism orbit with a path-length-graded witness, "
        "and no global-dimension-at-most-five candidate"
    )


if __name__ == "__main__":
    main()
