#!/usr/bin/env python3
"""Extract the stored dimension-16 GF(2), gldim>4 evidence.

This program performs no algebra or module computation.  It checks and
compresses the already completed finite censuses and QPA resolution records
into a grouped certificate suitable for a small durable package.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable


ZERO_CATEGORY_CODES = (
    "m0_functional",
    "m1_invertible_reopened",
    "m1_invertible_simultaneous_grading",
    "m1_rank1_common_radical",
    "m2_regular_both_raw_rank_two_reopened",
    "m2_regular_kappa_recurrence",
    "m2_singular_common_radical",
)
ZERO_STATUS_CODES = (
    "bounded_unresolved_growth",
    "infinite_global_dimension_certified",
)
BOTH_CATEGORY_CODES = (
    "m1_rank1",
    "m1_rank2",
    "m2_regular",
    "m2_singular",
)
BOTH_FILTER_CODES = (
    "none",
    "coupled_gauge_zero_tail_reachable",
    "equivalent_exact_top_test_hit",
    "graph_free_singular_nonzero_tail_recurrence",
    "graph_free_singular_zero_tail_common_radical_recurrence",
)
BOTH_OUTCOME_CODES = (
    "bounded_unresolved",
    "infinite_gldim_positive_grading_certificate",
    "infinite_gldim_recurrence_certified",
    "infinite_gldim_saorin_guard_certificate",
)
WITNESS_KIND_CODES = ("zero_tail", "top_test_hit", "graph_free_singular")
ORIENTATION_CODES = ("common_left", "common_right")
CERTIFICATE_GENERATED_AT = "2026-07-24T14:25:45+09:00"

TARGET_VALIDATION = {
    "dimension": 16,
    "cartan_matrix": [[3, 4], [4, 5]],
    "loewy_length": 5,
    "is_admissible": True,
}

LEGACY_PATHS = {
    "zero_tail_simultaneous_audit": Path(
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-23-191233-g86-fully-regular-residual/"
        "simultaneous-tail-gauge-audit-gf2.json"
    ),
    "zero_tail_qpa": Path(
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-23-210740-g86-simultaneous-gf2-census/"
        "simultaneous-residual-depth5-qpa-gf2.json"
    ),
    "both_tail_census": Path(
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-23-g86-both-tails-corrected/"
        "tight-rank2-both-tail-exact-census-gf2.json"
    ),
    "both_tail_qpa_merged": Path(
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-23-g86-both-tails-corrected/"
        "tight-rank2-both-tail-staged-merged-gf2.json"
    ),
    "both_tail_independent_audit": Path(
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-23-213856-both-tail-census-audit/"
        "independent-audit.json"
    ),
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def code_index(codes: tuple[str, ...], value: str) -> int:
    try:
        return codes.index(value)
    except ValueError as error:
        raise RuntimeError(f"unknown code value {value!r}") from error


def normalized_validation(record: dict[str, Any]) -> dict[str, Any]:
    return {
        "dimension": record["dimension"],
        "cartan_matrix": record["cartan_matrix"],
        "loewy_length": record["loewy_length"],
        "is_admissible": record["is_admissible"],
    }


def resolution_rows(
    traces: Iterable[dict[str, Any]],
    *,
    rows_key: str,
) -> tuple[tuple[object, ...], ...]:
    """Retain the exact depth-four and depth-five QPA booleans."""

    rows = []
    for trace in traces:
        simple_index = int(trace["simple_index"])
        for row in trace[rows_key]:
            depth = int(row["depth"])
            if depth not in (4, 5):
                continue
            dimension = row["dimension_vector"]
            require(len(dimension) == 2, "expected a two-entry dimension vector")
            rows.append(
                (
                    simple_index,
                    depth,
                    int(dimension[0]),
                    int(dimension[1]),
                    bool(row["is_zero"]),
                    bool(row["is_projective"]),
                )
            )
    return tuple(sorted(rows))


def grouped_rows(
    groups: dict[tuple[tuple[object, ...], ...], list[int]],
) -> list[dict[str, Any]]:
    return [
        {
            "rows": [list(row) for row in rows],
            "representative_ids": sorted(ids),
        }
        for rows, ids in sorted(
            groups.items(),
            key=lambda item: (item[0], min(item[1])),
        )
    ]


def compact_zero_recurrence(record: dict[str, Any]) -> tuple[object, ...] | None:
    certificates = [
        (
            int(trace["simple_index"]),
            trace["recurrence_certificate"],
        )
        for trace in record["simple_resolutions"]
        if trace["recurrence_certificate"] is not None
    ]
    if not certificates:
        return None
    require(len(certificates) == 1, "expected one zero-tail recurrence")
    simple_index, certificate = certificates[0]
    return (
        simple_index,
        int(certificate["source_syzygy_depth"]),
        int(certificate["target_syzygy_depth"]),
        int(certificate["period"]),
        tuple(certificate["source_module"]["dimension_vector"]),
        tuple(certificate["target_dimension_vector"]),
        bool(certificate["qpa_direct_summand_check"]),
    )


def compact_chain_recurrences(
    screen: dict[str, Any],
) -> tuple[tuple[object, ...], ...]:
    return tuple(
        sorted(
            (
                int(certificate["simple_index"]),
                int(certificate["source_depth"]),
                int(certificate["target_depth"]),
                tuple(certificate["source_dimension_vector"]),
                tuple(certificate["target_dimension_vector"]),
                bool(certificate["qpa_direct_summand_test"]),
            )
            for certificate in screen["same_chain_recurrence_certificates"]
        )
    )


def grouped_compact_records(
    groups: dict[tuple[tuple[object, ...], ...], list[int]],
    *,
    record_name: str,
) -> list[dict[str, Any]]:
    return [
        {
            record_name: [
                [
                    *row[:3],
                    list(row[3]),
                    list(row[4]),
                    row[5],
                ]
                for row in records
            ],
            "representative_ids": sorted(ids),
        }
        for records, ids in sorted(
            groups.items(),
            key=lambda item: (item[0], min(item[1])),
        )
    ]


def compact_structural_witness(
    orbit_index: int,
    kind: str,
    witness: dict[str, Any],
) -> list[object]:
    target = witness["target"]
    q_basis = target["Q_basis"]
    x_change = witness["x_change_columns"]
    y_change = witness["y_change_columns"]
    require(
        len(q_basis) == len(x_change) == len(y_change) == 3,
        "expected three-entry bases and change matrices",
    )
    return [
        orbit_index,
        code_index(WITNESS_KIND_CODES, kind),
        int(witness["group_index"]),
        *map(int, x_change),
        *map(int, y_change),
        *map(int, q_basis),
        int(target["tail_representative"]),
        code_index(BOTH_CATEGORY_CODES, target["category"]),
        bool(target["top_safe"]),
        int(target["q_index"]),
        int(target["tail_index"]),
        int(target["state"]),
    ]


def expected_source_commands(
    zero_qpa: dict[str, Any],
    both_census: dict[str, Any],
    both_qpa: dict[str, Any],
) -> dict[str, Any]:
    return {
        "zero_tail_qpa": zero_qpa["metadata"]["command"],
        "both_tail_census": both_census["metadata"]["command"],
        "both_tail_qpa_merge": both_qpa["metadata"]["merge_command"],
        "both_tail_qpa_shards": both_qpa["metadata"]["shards"],
    }


def build_certificate(
    root: Path,
    *,
    generated_at: str | None = None,
) -> dict[str, Any]:
    root = root.resolve()
    sources = {
        name: read_json(root / relative_path)
        for name, relative_path in LEGACY_PATHS.items()
    }
    zero_audit = sources["zero_tail_simultaneous_audit"]
    zero_qpa = sources["zero_tail_qpa"]
    both_census = sources["both_tail_census"]
    both_qpa = sources["both_tail_qpa_merged"]
    independent = sources["both_tail_independent_audit"]

    require(
        zero_qpa["metadata"]["field"]
        == both_census["metadata"]["field"]
        == both_qpa["metadata"]["field"]
        == "GF(2)",
        "source fields disagree",
    )
    require(
        zero_qpa["metadata"]["engine"]
        == both_census["metadata"]["engine"]
        == both_qpa["metadata"]["engine"]
        == "qpa-rust Python binding 0.1.0",
        "source engine versions disagree",
    )

    zero_slice = zero_audit["simultaneous_slice_orbits"]
    zero_reopened = zero_slice["reopened_records"]
    zero_qpa_records = zero_qpa["records"]
    require(
        len(zero_reopened) == len(zero_qpa_records) == 223,
        "zero-tail reopened/QPA count is not 223",
    )
    require(
        [
            (record["Q_basis"], record["valid_category"])
            for record in zero_reopened
        ]
        == [
            (record["Q_basis"], record["valid_category"])
            for record in zero_qpa_records
        ],
        "zero-tail QPA records do not match reopened component order",
    )

    zero_rows_groups: dict[
        tuple[tuple[object, ...], ...], list[int]
    ] = defaultdict(list)
    zero_recurrence_groups: dict[tuple[object, ...], list[int]] = defaultdict(
        list
    )
    zero_representatives = []
    for component_index, (orbit, qpa_record) in enumerate(
        zip(zero_reopened, zero_qpa_records, strict=True)
    ):
        require(
            qpa_record["component_index"] == component_index,
            "zero-tail component indices are not consecutive",
        )
        require(
            normalized_validation(qpa_record) == TARGET_VALIDATION,
            f"zero-tail validation failed at component {component_index}",
        )
        q_basis = qpa_record["Q_basis"]
        require(len(q_basis) == 3, "zero-tail Q basis does not have length 3")
        zero_representatives.append(
            [
                component_index,
                *map(int, q_basis),
                int(orbit["orbit_size"]),
                code_index(
                    ZERO_CATEGORY_CODES,
                    qpa_record["valid_category"],
                ),
                code_index(ZERO_STATUS_CODES, qpa_record["status"]),
            ]
        )
        rows = resolution_rows(
            qpa_record["simple_resolutions"],
            rows_key="syzygies",
        )
        omega4_simples = {
            row[0]
            for row in rows
            if row[1] == 4 and row[4] is False and row[5] is False
        }
        omega5_simples = {
            row[0] for row in rows if row[1] == 5 and row[4] is False
        }
        require(
            bool(omega4_simples & omega5_simples),
            f"component {component_index} lacks one simple with both a "
            "direct nonprojective Omega4 and a nonzero Omega5",
        )
        zero_rows_groups[rows].append(component_index)
        recurrence = compact_zero_recurrence(qpa_record)
        if recurrence is not None:
            zero_recurrence_groups[recurrence].append(component_index)

    zero_labeled_counts = zero_audit["all_tight_points"][
        "valid_category_counts"
    ]
    zero_component_counts = zero_slice["valid_category_counts"]
    require(
        set(zero_labeled_counts) == set(ZERO_CATEGORY_CODES),
        "zero-tail labeled categories changed",
    )
    require(
        set(zero_component_counts) == set(ZERO_CATEGORY_CODES),
        "zero-tail component categories changed",
    )
    require(
        sum(zero_labeled_counts.values())
        == zero_audit["all_tight_points"]["count"]
        == 9464,
        "zero-tail labeled-point partition is not 9,464",
    )
    require(
        sum(zero_component_counts.values()) == zero_slice["count"] == 1578,
        "zero-tail component partition is not 1,578",
    )
    require(
        sum(record["orbit_size"] for record in zero_reopened)
        == zero_audit["all_tight_points"]["reopened_count"]
        == 1380,
        "zero-tail reopened labeled-point count is not 1,380",
    )

    both_orbits = both_census["orbits"]
    both_qpa_records = both_qpa["qpa_records"]
    require(len(both_orbits) == 7561, "both-tail orbit count is not 7,561")
    require(len(both_qpa_records) == 5826, "both-tail QPA count is not 5,826")
    require(
        both_census["counts"]
        == both_qpa["counts"]
        == independent["reproduced_counts"],
        "both-tail census, merge, and independent audit counts disagree",
    )
    qpa_by_index = {
        int(record["orbit_index"]): record for record in both_qpa_records
    }
    require(
        len(qpa_by_index) == len(both_qpa_records),
        "duplicate both-tail QPA orbit index",
    )
    expected_qpa_indices = {
        int(orbit["orbit_index"])
        for orbit in both_orbits
        if orbit["structural_filter"] == "none"
    }
    require(
        set(qpa_by_index) == expected_qpa_indices,
        "both-tail QPA indices are not exactly structural_filter=none",
    )

    both_rows_groups: dict[
        tuple[tuple[object, ...], ...], list[int]
    ] = defaultdict(list)
    both_chain_groups: dict[
        tuple[tuple[object, ...], ...], list[int]
    ] = defaultdict(list)
    weight_records: list[list[int]] = []
    guard_records: list[list[object]] = []
    cycle_records: list[list[object]] = []
    structural_witnesses: list[list[object]] = []
    orientation_records: list[list[int]] = []
    both_representatives = []

    witness_fields = (
        ("zero_tail_witness", "zero_tail"),
        ("top_test_hit_witness", "top_test_hit"),
        ("graph_free_singular_witness", "graph_free_singular"),
    )

    for expected_index, orbit in enumerate(both_orbits):
        orbit_index = int(orbit["orbit_index"])
        require(
            orbit_index == expected_index,
            "both-tail orbit indices are not consecutive",
        )
        representative = orbit["representative"]
        q_basis = representative["Q_basis"]
        require(len(q_basis) == 3, "both-tail Q basis does not have length 3")
        filter_name = orbit["structural_filter"]
        qpa_record = qpa_by_index.get(orbit_index)
        outcome_code = -1
        if qpa_record is not None:
            validation = qpa_record["validation"]
            require(
                validation == TARGET_VALIDATION,
                f"both-tail validation failed at orbit {orbit_index}",
            )
            outcome = qpa_record["outcome"]
            outcome_code = code_index(BOTH_OUTCOME_CODES, outcome)

            screen = qpa_record.get("cheap_simple_screen")
            if screen is not None:
                rows = resolution_rows(screen["traces"], rows_key="rows")
                omega4_simples = {
                    row[0]
                    for row in rows
                    if row[1] == 4
                    and row[4] is False
                    and row[5] is False
                }
                omega5_simples = {
                    row[0]
                    for row in rows
                    if row[1] == 5 and row[4] is False
                }
                require(
                    bool(omega4_simples & omega5_simples),
                    f"orbit {orbit_index} lacks one simple with both a "
                    "direct nonprojective Omega4 and a nonzero Omega5",
                )
                both_rows_groups[rows].append(orbit_index)
                recurrence = compact_chain_recurrences(screen)
                if recurrence:
                    both_chain_groups[recurrence].append(orbit_index)
            elif outcome == "infinite_gldim_positive_grading_certificate":
                weight = qpa_record["grading"]["positive_integral_weight"]
                require(
                    len(weight) == 6 and all(int(value) > 0 for value in weight),
                    f"orbit {orbit_index} has an invalid positive weight",
                )
                weight_records.append([orbit_index, *map(int, weight)])
            elif outcome == "infinite_gldim_saorin_guard_certificate":
                sequence = qpa_record["grading"]["saorin_guard_sequence"]
                require(sequence, f"orbit {orbit_index} has an empty guard")
                guard_records.append([orbit_index, sequence])
            elif outcome == "infinite_gldim_recurrence_certified":
                side = (
                    "direct"
                    if qpa_record.get("direct_cycle_search") is not None
                    else "opposite"
                )
                cycle = qpa_record.get("direct_cycle_search") or qpa_record.get(
                    "opposite_cycle_search"
                )
                require(cycle is not None, f"orbit {orbit_index} lacks a cycle")
                cycle_records.append([orbit_index, side, cycle])
            else:
                raise RuntimeError(
                    f"orbit {orbit_index} has no retained proof payload"
                )

        both_representatives.append(
            [
                orbit_index,
                *map(int, q_basis),
                int(representative["tail_representative"]),
                code_index(BOTH_CATEGORY_CODES, representative["category"]),
                int(orbit["full_coupled_orbit_size"]),
                int(orbit["scoped_top_safe_nonzero_tail_points"]),
                code_index(BOTH_FILTER_CODES, filter_name),
                outcome_code,
            ]
        )

        for field, kind in witness_fields:
            witness = orbit.get(field)
            if witness is not None:
                structural_witnesses.append(
                    compact_structural_witness(orbit_index, kind, witness)
                )
        if orbit.get("graph_free_singular_orientation") is not None:
            orientation_records.append(
                [
                    orbit_index,
                    code_index(
                        ORIENTATION_CODES,
                        orbit["graph_free_singular_orientation"],
                    ),
                ]
            )

    counts = both_census["counts"]
    require(
        sum(row[6] for row in both_representatives)
        == 10040 * 64
        == 642560,
        "both-tail full orbit weights do not cover the full affine state",
    )
    require(
        sum(row[7] for row in both_representatives)
        == counts["top_safe_nonzero_tail_presentations"]
        == 628338,
        "both-tail scoped orbit weights do not cover top-safe states",
    )

    legacy_sources = []
    for name, relative_path in LEGACY_PATHS.items():
        source_path = root / relative_path
        legacy_sources.append(
            {
                "role": name,
                "path": relative_path.as_posix(),
                "stored_bytes": source_path.stat().st_size,
            }
        )

    generated_at = generated_at or datetime.now().astimezone().isoformat(
        timespec="seconds"
    )
    return {
        "schema_version": 1,
        "metadata": {
            "generated_at": generated_at,
            "scope": (
                "split-basic two-simple GF(2) algebras of dimension 16 "
                "with determinant -1 and Cartan representative "
                "[[3,4],[4,5]], after the canonical normal-form reductions"
            ),
            "conclusion": "global_dimension_greater_than_4",
            "field": "GF(2)",
            "dimension": 16,
            "cartan_matrix": [[3, 4], [4, 5]],
            "module_side": "right modules",
            "path_convention": "paths and right actions multiply left-to-right",
            "engine": "qpa-rust Python binding 0.1.0",
            "extraction_policy": (
                "no QPA rerun; exact grouped extraction from stored legacy "
                "census and resolution artifacts"
            ),
            "legacy_sources": legacy_sources,
            "source_commands": expected_source_commands(
                zero_qpa,
                both_census,
                both_qpa,
            ),
        },
        "schema": {
            "zero_representative": [
                "component_index",
                "q0",
                "q1",
                "q2",
                "simultaneous_component_size",
                "category_code",
                "legacy_qpa_status_code",
            ],
            "both_representative": [
                "orbit_index",
                "q0",
                "q1",
                "q2",
                "tail_representative",
                "category_code",
                "full_orbit_size",
                "scoped_top_safe_orbit_size",
                "structural_filter_code",
                "legacy_qpa_outcome_code_or_minus_one",
            ],
            "resolution_row": [
                "simple_index",
                "omega_degree",
                "dimension_at_vertex_0",
                "dimension_at_vertex_1",
                "is_zero",
                "is_projective",
            ],
            "structural_witness": [
                "orbit_index",
                "witness_kind_code",
                "group_index",
                "x_change_column_0",
                "x_change_column_1",
                "x_change_column_2",
                "y_change_column_0",
                "y_change_column_1",
                "y_change_column_2",
                "target_q0",
                "target_q1",
                "target_q2",
                "target_tail_representative",
                "target_category_code",
                "target_top_safe",
                "target_q_index",
                "target_tail_index",
                "target_state",
            ],
        },
        "aker_7_6_zero_large_tail": {
            "category_codes": list(ZERO_CATEGORY_CODES),
            "legacy_qpa_status_codes": list(ZERO_STATUS_CODES),
            "labeled_category_counts": [
                zero_labeled_counts[category]
                for category in ZERO_CATEGORY_CODES
            ],
            "component_category_counts": [
                zero_component_counts[category]
                for category in ZERO_CATEGORY_CODES
            ],
            "counts": {
                "all_tight_labeled_points": 9464,
                "all_simultaneous_components": 1578,
                "theory_closed_components": 1355,
                "qpa_residual_labeled_points": 1380,
                "qpa_residual_components": 223,
                "qpa_bounded_legacy_status": 205,
                "qpa_recurrence_legacy_status": 18,
            },
            "common_qpa_validation": TARGET_VALIDATION,
            "representatives": zero_representatives,
            "resolution_witness_groups": grouped_rows(zero_rows_groups),
            "legacy_recurrence_summary_groups": [
                {
                    "summary": [
                        recurrence[0],
                        recurrence[1],
                        recurrence[2],
                        recurrence[3],
                        list(recurrence[4]),
                        list(recurrence[5]),
                        recurrence[6],
                    ],
                    "representative_ids": sorted(ids),
                }
                for recurrence, ids in sorted(
                    zero_recurrence_groups.items(),
                    key=lambda item: (item[0], min(item[1])),
                )
            ],
        },
        "aker_7_5_nonzero_large_tail": {
            "category_codes": list(BOTH_CATEGORY_CODES),
            "structural_filter_codes": list(BOTH_FILTER_CODES),
            "legacy_qpa_outcome_codes": list(BOTH_OUTCOME_CODES),
            "structural_witness_kind_codes": list(WITNESS_KIND_CODES),
            "graph_free_orientation_codes": list(ORIENTATION_CODES),
            "counts": counts,
            "common_qpa_validation": TARGET_VALIDATION,
            "representatives": both_representatives,
            "resolution_witness_groups": grouped_rows(both_rows_groups),
            "legacy_chain_recurrence_groups": grouped_compact_records(
                both_chain_groups,
                record_name="recurrences",
            ),
            "positive_weight_records": sorted(weight_records),
            "saorin_guard_records": sorted(
                guard_records,
                key=lambda row: int(row[0]),
            ),
            "cycle_records": sorted(
                cycle_records,
                key=lambda row: int(row[0]),
            ),
            "structural_witnesses": sorted(
                structural_witnesses,
                key=lambda row: (int(row[0]), int(row[1])),
            ),
            "graph_free_orientation_records": sorted(orientation_records),
            "independent_audit": independent,
        },
        "interpretation": {
            "omega4": (
                "A directly recorded nonzero nonprojective fourth right "
                "syzygy in the stored minimal resolution proves that the "
                "corresponding simple has projective dimension greater "
                "than four."
            ),
            "omega5": (
                "The same stored minimal resolutions directly record a "
                "nonzero fifth right syzygy; no inference from dimension "
                "vectors is used."
            ),
            "scope_guard": (
                "The conclusion is GF(2)-specific and depends on the "
                "canonical arbitrary-field normal-form reductions for the "
                "other dimension-16 cells and strata.  Bounded rows are "
                "only proved to have global dimension greater than four, "
                "not infinite global dimension."
            ),
        },
    }


def main() -> None:
    default_root = Path(__file__).resolve().parents[2]
    default_output = default_root / (
        "data/cartan-determinant-counterexample/"
        "rank-two-dimension16-gldim4-gf2-certificate.json"
    )
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=default_root)
    parser.add_argument("--output", type=Path, default=default_output)
    parser.add_argument(
        "--generated-at",
        default=CERTIFICATE_GENERATED_AT,
        help="certificate metadata timestamp; the default reproduces the tracked file",
    )
    args = parser.parse_args()

    certificate = build_certificate(
        args.root,
        generated_at=args.generated_at,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(certificate, indent=2, sort_keys=False) + "\n",
        encoding="utf-8",
    )
    print(f"wrote {args.output}")
    print(
        "zero-tail residual:",
        certificate["aker_7_6_zero_large_tail"]["counts"][
            "qpa_residual_components"
        ],
        "components",
    )
    print(
        "both-tail census:",
        len(certificate["aker_7_5_nonzero_large_tail"]["representatives"]),
        "orbits",
    )


if __name__ == "__main__":
    main()
