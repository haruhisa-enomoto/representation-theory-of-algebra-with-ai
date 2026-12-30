#!/usr/bin/env python3
"""Derive the dimension-16 GF(2) gldim>5 certificate from stored QPA rows."""

from __future__ import annotations

import argparse
import json
import platform
from collections import Counter
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension16-gldim4-gf2-certificate.json"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def resolution_map(groups: list[dict]) -> dict[int, tuple[tuple, ...]]:
    answer: dict[int, tuple[tuple, ...]] = {}
    for group in groups:
        rows = tuple(tuple(row) for row in group["rows"])
        require(
            any(
                degree == 5 and not is_zero and not is_projective
                for (
                    _simple,
                    degree,
                    _dim_zero,
                    _dim_one,
                    is_zero,
                    is_projective,
                ) in rows
            ),
            "a direct resolution group lacks a nonprojective fifth syzygy",
        )
        for representative in group["representative_ids"]:
            require(
                representative not in answer,
                "a representative occurs in two resolution groups",
            )
            answer[representative] = rows
    return answer


def grouped_ids(groups: list[dict]) -> set[int]:
    ids = [
        representative
        for group in groups
        for representative in group["representative_ids"]
    ]
    require(len(ids) == len(set(ids)), "a grouped representative is repeated")
    return set(ids)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    certificate = json.loads(SOURCE.read_text())
    require(certificate["schema_version"] == 1, "source schema changed")
    metadata = certificate["metadata"]
    require(metadata["field"] == "GF(2)", "source field changed")
    require(metadata["dimension"] == 16, "source dimension changed")
    require(
        metadata["cartan_matrix"] == [[3, 4], [4, 5]],
        "source Cartan matrix changed",
    )
    require(
        metadata["module_side"] == "right modules",
        "source module side changed",
    )
    require(
        metadata["engine"] == "qpa-rust Python binding 0.1.0",
        "source QPA identity changed",
    )
    require(
        metadata["conclusion"] == "global_dimension_greater_than_4",
        "source conclusion changed",
    )

    zero = certificate["aker_7_6_zero_large_tail"]
    zero_rows = resolution_map(zero["resolution_witness_groups"])
    zero_representatives = zero["representatives"]
    zero_statuses = Counter(row[6] for row in zero_representatives)
    require(len(zero_representatives) == 223, "zero-tail QPA count changed")
    require(set(zero_rows) == set(range(223)), "zero-tail row coverage changed")
    require(zero_statuses == {0: 205, 1: 18}, "zero-tail status counts changed")
    zero_recurrence_ids = grouped_ids(
        zero["legacy_recurrence_summary_groups"]
    )
    require(
        zero_recurrence_ids
        == {row[0] for row in zero_representatives if row[6] == 1},
        "zero-tail recurrence coverage changed",
    )
    for row in zero_representatives:
        if row[6] == 0:
            require(
                row[0] in zero_rows,
                "a zero-tail bounded record lacks a resolution group",
            )

    both = certificate["aker_7_5_nonzero_large_tail"]
    both_rows = resolution_map(both["resolution_witness_groups"])
    both_representatives = both["representatives"]
    require(len(both_representatives) == 7_561, "both-tail orbit count changed")
    filter_counts = Counter(row[8] for row in both_representatives)
    outcome_counts = Counter(
        row[9] for row in both_representatives if row[8] == 0
    )
    require(
        filter_counts == {0: 5_826, 1: 1_575, 2: 112, 3: 46, 4: 2},
        "both-tail structural partition changed",
    )
    require(
        outcome_counts == {0: 4_585, 1: 856, 2: 372, 3: 13},
        "both-tail QPA outcome partition changed",
    )
    require(len(both_rows) == 4_955, "both-tail resolution coverage changed")
    bounded_ids = {
        row[0]
        for row in both_representatives
        if row[8] == 0 and row[9] == 0
    }
    recurrence_outcome_ids = {
        row[0]
        for row in both_representatives
        if row[8] == 0 and row[9] == 2
    }
    chain_recurrence_ids = grouped_ids(both["legacy_chain_recurrence_groups"])
    require(
        len(chain_recurrence_ids) == 370
        and chain_recurrence_ids <= recurrence_outcome_ids,
        "both-tail chain-recurrence coverage changed",
    )
    require(
        len(recurrence_outcome_ids - chain_recurrence_ids) == 2,
        "both-tail direct-cycle remainder changed",
    )
    require(
        set(both_rows) == bounded_ids | chain_recurrence_ids,
        "both-tail resolution groups no longer cover exactly the bounded "
        "and same-chain recurrence records",
    )

    output = {
        "schema": "rank-two-dimension16-gldim5-gf2-v1",
        "generated_at": datetime.now()
        .astimezone()
        .isoformat(timespec="seconds"),
        "source_certificate": str(SOURCE.relative_to(ROOT)),
        "scope": {
            "field": "GF(2)",
            "dimension": 16,
            "cartan_matrix": [[3, 4], [4, 5]],
            "exactly_two_simples": True,
            "split_basic": True,
            "module_side": "right",
            "path_convention": (
                "paths and right actions multiply left-to-right"
            ),
        },
        "criterion": (
            "a nonzero nonprojective fifth syzygy in a minimal simple "
            "resolution implies projective dimension greater than five"
        ),
        "zero_large_tail": {
            "all_components": zero["counts"]["all_simultaneous_components"],
            "theory_closed_components": zero["counts"][
                "theory_closed_components"
            ],
            "direct_resolution_components": len(zero_rows),
            "legacy_bounded_components": zero_statuses[0],
            "legacy_recurrence_components": zero_statuses[1],
            "bounded_components_with_nonprojective_omega5": zero_statuses[0],
        },
        "nonzero_large_tail": {
            "all_orbits": len(both_representatives),
            "structural_or_routed_orbits": sum(
                count for code, count in filter_counts.items() if code != 0
            ),
            "direct_resolution_orbits": len(both_rows),
            "legacy_bounded_orbits": outcome_counts[0],
            "positive_grading_orbits": outcome_counts[1],
            "recurrence_orbits": outcome_counts[2],
            "saorin_guard_orbits": outcome_counts[3],
            "bounded_orbits_with_nonprojective_omega5": len(bounded_ids),
        },
        "engine": metadata["engine"],
        "python": platform.python_version(),
        "conclusion": (
            "every split-basic two-simple GF(2)-algebra of dimension 16 "
            "with determinant -1 has global dimension greater than five"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
