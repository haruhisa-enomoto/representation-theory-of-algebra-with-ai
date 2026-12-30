#!/usr/bin/env python3
"""Verify the complete D24 P30 GF(2), global-dimension-five closure."""

from __future__ import annotations

import collections
import json
from pathlib import Path


REPOSITORY = Path(__file__).resolve().parents[3]
DATA = REPOSITORY / "data/cartan-determinant-counterexample"
PREFIX = "rank-two-dimension24-p30-gf2"
CAPACITY = DATA / f"{PREFIX}-capacity.json"
CENSUS = DATA / f"{PREFIX}-census.json"
FILTERED_SUMMARY = DATA / f"{PREFIX}-filtered-summary.json"
QPA_AUDIT = DATA / f"{PREFIX}-qpa-audit.json"
EXPECTED_CATEGORIES = {
    "path_length_graded": 5,
    "positive_weight": 723,
    "qpa_residual": 21_769,
    "quadratic_top_socle": 2_838,
    "saorin_guard_only": 265,
}


def load(path):
    return json.loads(path.read_text())


def connected_components(adjacency):
    seen = set()
    answer = []
    for seed in range(len(adjacency)):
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
        answer.append(tuple(sorted(component)))
    return tuple(answer)


def main() -> None:
    capacity = load(CAPACITY)
    assert capacity["label"] == "D24-S04-(2,2)-P30"
    assert capacity["field"] == "GF(2)"
    assert capacity["homogeneous"]["raw_flag_count"] == 349
    assert capacity["homogeneous"]["orbit_count"] == 29
    assert capacity["complete_same_parity_cover_count"] == 978_944
    capacity_rows = capacity["orbits"]
    assert [row["homogeneous_orbit"] for row in capacity_rows] == list(
        range(1, 30)
    )
    assert sum(row["raw_flag_weight"] for row in capacity_rows) == 349
    slot_distribution = collections.Counter(
        row["full_multi_jump"]["tail_slot_count"]
        for row in capacity_rows
    )
    assert slot_distribution == {12: 15, 16: 14}
    assert (
        sum(
            row["full_multi_jump"]["raw_tail_assignment_count"]
            for row in capacity_rows
        )
        == 978_944
    )
    for row in capacity_rows:
        full = row["full_multi_jump"]
        assert len(full["tail_slots"]) == full["tail_slot_count"]
        assert full["raw_tail_assignment_count"] == (
            1 << full["tail_slot_count"]
        )

    census = load(CENSUS)
    assert census["complete"]
    assert census["label"] == capacity["label"]
    assert census["field"] == "GF(2)"
    assert census["counts"] == {
        "homogeneous_orbits": 29,
        "covered_raw_homogeneous_flags": 349,
        "representative_raw_multi_jump_tails": 978_944,
        "terminal_flat_raw_tails": 25_600,
        "exclusive_structural_categories": EXPECTED_CATEGORIES,
        "qpa_residual_raw_tails": 21_769,
    }
    census_rows = {
        int(row["homogeneous_orbit"]): row for row in census["orbits"]
    }
    assert set(census_rows) == set(range(1, 30))
    category_totals = collections.Counter()
    terminal_total = 0
    residual_total = 0
    for source in capacity_rows:
        orbit = int(source["homogeneous_orbit"])
        row = census_rows[orbit]
        assert row["signature"] == source["signature"]
        assert row["raw_flag_weight"] == source["raw_flag_weight"]
        assert (
            row["full_multi_jump"]["tail_slot_count"]
            == source["full_multi_jump"]["tail_slot_count"]
        )
        raw_count = source["full_multi_jump"]["raw_tail_assignment_count"]
        assert (
            row["full_multi_jump"]["raw_tail_assignment_count"] == raw_count
        )
        terminal = tuple(map(int, row["terminal_flat_tails"]))
        assert len(set(terminal)) == len(terminal)
        assert all(0 <= tail < raw_count for tail in terminal)
        assert len(terminal) == row["terminal_flat_tail_count"]
        residual = tuple(
            int(entry["tail"]) for entry in row["residual_rows"]
        )
        assert len(set(residual)) == len(residual)
        assert set(residual) <= set(terminal)
        assert len(residual) == row["qpa_residual_raw_tail_count"]
        categories = row["exclusive_structural_categories"]
        assert sum(categories.values()) == len(terminal)
        assert categories["qpa_residual"] == len(residual)
        previous = 1
        assert [stage["degree"] for stage in row["stages"]] == [4, 5, 6, 7]
        for stage in row["stages"]:
            assert stage["input_branch_count"] == previous * (
                1 << stage["new_tail_bit_count"]
            )
            assert stage["survivor_count"] <= stage["input_branch_count"]
            previous = stage["survivor_count"]
        assert previous == len(terminal)
        terminal_total += len(terminal)
        residual_total += len(residual)
        category_totals.update(categories)
    assert terminal_total == 25_600
    assert residual_total == 21_769
    assert dict(sorted(category_totals.items())) == EXPECTED_CATEGORIES

    filtered_summary = load(FILTERED_SUMMARY)
    assert filtered_summary["complete"]
    assert filtered_summary["counts"] == {
        "exact_target_raw_tails": 25_600,
        "equal_ideal_classes": 25_600,
        "filtered_isomorphism_orbits": 557,
        "input_structural_residual_raw_tails": 21_769,
        "residuals_closed_by_orbit_saturation": 17_705,
        "qpa_residual_filtered_orbits": 136,
        "qpa_residual_raw_tail_weight": 4_064,
    }
    summary_rows = {
        int(row["homogeneous_orbit"]): row
        for row in filtered_summary["rows"]
    }
    assert set(summary_rows) == set(range(1, 30))

    action_rows = []
    direct_check_count = 0
    aggregate = collections.Counter()
    for orbit in range(1, 30):
        action = load(DATA / f"{PREFIX}-filtered-orbit{orbit}.json")
        action_rows.append(action)
        assert action["complete"]
        assert int(action["homogeneous_orbit"]) == orbit
        assert action["counts"] == summary_rows[orbit]["counts"]
        counts = action["counts"]
        aggregate.update(
            {
                key: int(counts[key])
                for key in filtered_summary["counts"]
            }
        )

        census_row = census_rows[orbit]
        exact_tails = set(map(int, census_row["terminal_flat_tails"]))
        residual_tails = {
            int(row["tail"]) for row in census_row["residual_rows"]
        }
        equality_classes = action["equality_classes"]
        assert [
            row["ideal_class"] for row in equality_classes
        ] == list(range(len(equality_classes)))
        equality_tail_lists = [
            tuple(map(int, row["raw_tails"])) for row in equality_classes
        ]
        assert all(row for row in equality_tail_lists)
        assert sum(map(len, equality_tail_lists)) == len(exact_tails)
        assert {
            tail for row in equality_tail_lists for tail in row
        } == exact_tails

        adjacency = [set() for _row in equality_classes]
        for generator in action["generator_actions"]:
            permutation = list(map(int, generator["ideal_class_action"]))
            assert len(permutation) == len(equality_classes)
            assert sorted(permutation) == list(range(len(equality_classes)))
            for source, target in enumerate(permutation):
                adjacency[source].add(target)
                adjacency[target].add(source)
            checks = generator["direct_ideal_checks"]
            assert len(checks) == 3
            direct_check_count += len(checks)
            for check in checks:
                source = int(check["source_ideal_class"])
                assert int(check["target_ideal_class"]) == permutation[source]
                assert int(check["source_tail"]) in equality_tail_lists[source]

        components = connected_components(adjacency)
        stored_components = tuple(
            tuple(map(int, row["ideal_class_indices"]))
            for row in action["filtered_orbits"]
        )
        assert components == stored_components
        filtered_tails = set()
        qpa_rows = []
        closed_by_saturation = 0
        qpa_weight = 0
        for row, component in zip(action["filtered_orbits"], components):
            tails = tuple(
                sorted(
                    tail
                    for class_index in component
                    for tail in equality_tail_lists[class_index]
                )
            )
            assert list(tails) == row["raw_tails"]
            assert len(tails) == row["raw_tail_weight"]
            residual = set(
                map(int, row["structural_residual_raw_tails"])
            )
            closed = set(map(int, row["structurally_closed_raw_tails"]))
            assert not residual & closed
            assert residual | closed == set(tails)
            assert residual == residual_tails & set(tails)
            assert bool(row["requires_qpa"]) == (
                bool(residual) and not closed
            )
            filtered_tails.update(tails)
            if residual and closed:
                closed_by_saturation += len(residual)
            if row["requires_qpa"]:
                qpa_rows.append(row)
                qpa_weight += len(residual)
        assert filtered_tails == exact_tails
        assert action["qpa_residual_filtered_orbits"] == qpa_rows
        assert counts["residuals_closed_by_orbit_saturation"] == (
            closed_by_saturation
        )
        assert counts["qpa_residual_filtered_orbits"] == len(qpa_rows)
        assert counts["qpa_residual_raw_tail_weight"] == qpa_weight

    assert dict(aggregate) == filtered_summary["counts"]
    assert direct_check_count > 1_000

    expected_work = [
        (int(action["homogeneous_orbit"]), row)
        for action in action_rows
        for row in action["qpa_residual_filtered_orbits"]
    ]
    qpa_audit = load(QPA_AUDIT)
    assert qpa_audit["complete"]
    assert not qpa_audit["candidate_found"]
    assert qpa_audit["outcome"] == (
        "exact_exclusion_for_global_dimension_at_most_5"
    )
    assert qpa_audit["counts"] == {
        "action_homogeneous_orbits": 29,
        "input_qpa_residual_filtered_orbits": 136,
        "input_qpa_residual_raw_tail_weight": 4_064,
        "checked_qpa_residual_filtered_orbits": 136,
        "checked_qpa_residual_raw_tail_weight": 4_064,
        "closure_orbit_distribution": {
            "global_dimension_greater_than_5": 136
        },
        "closure_raw_tail_weight_distribution": {
            "global_dimension_greater_than_5": 4_064
        },
        "unresolved_orbit_distribution": {},
    }
    assert len(qpa_audit["rows"]) == len(expected_work) == 136
    for result, (orbit, filtered) in zip(
        qpa_audit["rows"],
        expected_work,
    ):
        assert int(result["homogeneous_orbit"]) == orbit
        assert int(result["filtered_orbit"]) == int(
            filtered["filtered_orbit"]
        )
        assert int(result["representative_tail"]) == int(
            filtered["representative_tail"]
        )
        assert int(result["raw_tail_weight"]) == int(
            filtered["raw_tail_weight"]
        )
        structure = result["structure"]
        assert structure["dimension"] == 24
        assert structure["is_admissible"]
        assert structure["loewy_length"] == 7
        assert structure["repository_cartan"] == [[5, 6], [6, 7]]
        bounded = result["bounded_right_global_dimension"]
        assert bounded["status"] == "exceeds_bound"
        assert bounded["bound"] == 5
        assert bounded["module_side"] == "right"
        assert bounded["witness"]["omega_degree"] == 6
        assert not bounded["witness"]["omega_is_projective"]
        assert (
            bounded["witness"]["projective_dimension_lower_bound"] == 6
        )
        assert result["closure"] == "global_dimension_greater_than_5"

    print(
        "verified P30: 978,944 complete same-parity tails, "
        "25,600 exact target presentations, 3,831 direct structural "
        "closures, 17,705 further residual tails closed by exact filtered "
        f"isomorphism ({direct_check_count} sampled direct ideal actions), "
        "and 136 QPA classes covering 4,064 tails all have right global "
        "dimension > 5"
    )


if __name__ == "__main__":
    main()
