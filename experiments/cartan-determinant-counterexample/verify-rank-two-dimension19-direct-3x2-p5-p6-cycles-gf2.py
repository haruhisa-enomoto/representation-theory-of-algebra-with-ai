#!/usr/bin/env python3
"""Check scope and witness structure of the 150-record cycle output."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "cartan-determinant-counterexample"
DEFAULT_CYCLE_OUTPUT = (
    DATA / "rank-two-dimension19-direct-3x2-p5-p6-syzygy-cycles-gf2.json"
)
SOURCES = (
    (
        "rank-two-dimension19-direct-3x2-p5-distinct-gf2-screen.json",
        "P5",
        "distinct",
    ),
    (
        "rank-two-dimension19-direct-3x2-p5-repeated-gf2-screen.json",
        "P5",
        "repeated",
    ),
    (
        "rank-two-dimension19-direct-3x2-p6-repeated-gf2-screen.json",
        "P6",
        "repeated",
    ),
)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-directory", type=Path, default=DATA)
    parser.add_argument("--cycle-output", type=Path, default=DEFAULT_CYCLE_OUTPUT)
    args = parser.parse_args()

    expected_records = set()
    for filename, profile, exterior in SOURCES:
        source = json.loads(
            (args.data_directory / filename).read_text(encoding="utf-8")
        )
        expected_records.update(
            (
                profile,
                exterior,
                record["homogeneous_representative_index"],
                record["tail_gauge_representative"],
            )
            for record in source["qpa_uncovered_records"]
        )
    assert len(expected_records) == 150

    result = json.loads(args.cycle_output.read_text(encoding="utf-8"))
    assert result["scope"]["field"] == "GF(2)"
    assert result["scope"]["source_post_screen_record_count"] == 150
    assert result["scope"]["selected_record_count"] == 150
    assert result["scope"]["canonical_tail_gauge_representative_only"]
    assert not result["scope"]["remaining_homogeneous_stabilizer_quotiented"]
    assert result["type_counts"] == {
        "homogeneous_structural_type_count": 30,
        "actual_reduced_support_type_count": 130,
        "joint_structural_support_type_count": 142,
    }
    assert result["status_counts"] == {
        "closed_by_direct_syzygy_summand_cycle": 150
    }
    assert result["direct_cycle_length_distribution"] == {
        "1": 1,
        "2": 143,
        "3": 2,
        "4": 1,
        "5": 3,
    }
    assert result["cycle_root_simple_index_distribution"] == {
        "0": 31,
        "1": 119,
    }
    assert result["maximum_cycle_graph_nodes"] == 13
    assert result["maximum_cycle_graph_expansions"] == 9
    assert len(result["support_types"]) == 130
    assert sum(row["record_count"] for row in result["support_types"]) == 150

    actual_records = set()
    cycle_lengths = Counter()
    roots = Counter()
    for row in result["records"]:
        key = (
            row["profile"],
            row["pure_q_exterior"],
            row["homogeneous_representative_index"],
            row["tail_gauge_representative"],
        )
        assert key not in actual_records
        actual_records.add(key)
        assert row["status"] == "closed_by_direct_syzygy_summand_cycle"
        assert row["witness_side"] == "direct"
        assert row["opposite_cycle_search"] is None
        structure = row["structural_data"]
        assert structure["dimension"] == 19
        assert structure["is_admissible"]
        assert structure["qpa_row_projective_cartan"] == [[4, 7], [3, 5]]
        assert structure["repository_cartan"] == [[4, 3], [7, 5]]
        assert structure["loewy_length"] == (
            6 if row["profile"] == "P5" else 5
        )

        certificate = row["direct_cycle_search"]
        assert certificate["status"] == "cycle_certified"
        assert certificate["bound_reason"] is None
        assert certificate[
            "access_and_cycle_edges_reverified_as_direct_summands"
        ]
        cycle = certificate["cycle"]
        access = certificate["access_path_from_simple"]
        assert cycle and access
        assert cycle[0] == cycle[-1] == access[-1]
        assert certificate["cycle_length"] == len(cycle) - 1
        edge_set = {
            (edge["source"], edge["target"])
            for edge in certificate["edges"]
        }
        assert all(
            pair in edge_set
            for pair in (
                *zip(access, access[1:]),
                *zip(cycle, cycle[1:]),
            )
        )
        cycle_lengths[certificate["cycle_length"]] += 1
        roots[row["cycle_root_simple_index"]] += 1
        assert certificate["statistics"]["node_count"] <= 13
        assert certificate["statistics"]["expansions"] <= 9
    assert actual_records == expected_records
    assert cycle_lengths == Counter({2: 143, 5: 3, 3: 2, 1: 1, 4: 1})
    assert roots == Counter({1: 119, 0: 31})
    print(
        "verified 150/150 residual records with rechecked direct "
        "syzygy-summand cycles"
    )


if __name__ == "__main__":
    main()
