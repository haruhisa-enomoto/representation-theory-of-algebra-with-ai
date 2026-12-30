#!/usr/bin/env python3
"""Quickly audit a saved P9666 support-incidence certificate."""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[3]
DEFAULT_CERTIFICATE = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "p9666-support-incidence"
    / "certificate.json"
)
sys.path.insert(0, str(ROOT))

from incidence import _grade_matching, structural_matching  # noqa: E402
from verify import _assert_exact_record  # noqa: E402


def _formal_pattern_audit(
    block: dict[str, object],
    *,
    tail_count: int,
) -> None:
    rows = block["residual_rows"]
    if not isinstance(rows, list):
        raise RuntimeError("a formal residual block has no row list")
    column_labels = sorted({int(column) for row in rows for column in row["entries"]})
    column_position = {
        column: position for position, column in enumerate(column_labels)
    }
    adjacency = []
    polynomials = []
    for row in rows:
        entries = row["entries"]
        adjacency.append([column_position[int(column)] for column in entries])
        for monomials in entries.values():
            polynomial = tuple(int(value) for value in monomials)
            if not polynomial or any(
                value <= 0 or value >= 1 << tail_count for value in polynomial
            ):
                raise RuntimeError(
                    "a residual polynomial has a constant term, is zero, "
                    "or uses an undeclared tail variable"
                )
            polynomials.append(polynomial)
    structural_rank, matching = structural_matching(adjacency)
    if (
        structural_rank != block["residual_structural_rank_upper_bound"]
        or structural_rank != len(matching)
        or len(rows) != block["residual_nonzero_rows"]
        or len(column_labels) != block["residual_nonzero_columns"]
        or len(polynomials) != block["residual_nonzero_entries"]
        or len(set(polynomials)) != block["distinct_residual_polynomials"]
        or max(
            (
                max(monomial.bit_count() for monomial in polynomial)
                for polynomial in polynomials
            ),
            default=-1,
        )
        != block["maximum_polynomial_anf_degree"]
        or max(map(len, polynomials), default=0)
        != block["maximum_polynomial_monomial_count"]
    ):
        raise RuntimeError("a formal residual summary does not match its rows")


def audit(path: Path) -> dict[str, object]:
    """Audit the saved certificate and return its compact summary."""

    record = json.loads(path.read_text(encoding="utf-8"))
    _assert_exact_record(record)
    for row in record["records"]:
        grade = row["grade_incidence"]
        for name in ("C", "D"):
            block = grade["blocks"][name]
            recomputed = _grade_matching(
                {
                    int(key): int(value)
                    for key, value in block["kernel_profile"].items()
                },
                {
                    int(key): int(value)
                    for key, value in block["cokernel_profile"].items()
                },
                tuple(grade["allowed_positive_shift_semigroup"]),
            )
            if recomputed != block["incidence_matching"]:
                raise RuntimeError(
                    f"orbit {row['orbit_index']} {name} grade matching changed"
                )
        tail_count = int(row["input"]["tail_slot_count"])
        formal = row["formal_support"]
        for name, block in formal["blocks"].items():
            expected_unit_rank = {
                "C": row["input"]["homogeneous_coordinate_rank_formula"]["rank_A"],
                "D": row["input"]["homogeneous_coordinate_rank_formula"]["rank_B"],
                "T": row["input"]["homogeneous_coordinate_rank_formula"]["rank_block"],
            }[name]
            if block["unit_rank"] != expected_unit_rank:
                raise RuntimeError(
                    f"orbit {row['orbit_index']} {name} unit rank changed"
                )
            _formal_pattern_audit(block, tail_count=tail_count)
    if Counter(
        row["formal_support"]["support_only_pairing_rank_lower_bound"]
        for row in record["records"]
    ) != {-1: 19, 0: 24}:
        raise RuntimeError("the audited formal lower-bound census changed")
    return record["summary"]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "certificate",
        nargs="?",
        type=Path,
        default=DEFAULT_CERTIFICATE,
    )
    args = parser.parse_args()
    summary = audit(args.certificate)
    print(
        "audited 75 homogeneous inputs and 43 formal support records; "
        f"support-only closures={summary['formal_support_only_closures']}"
    )


if __name__ == "__main__":
    main()
