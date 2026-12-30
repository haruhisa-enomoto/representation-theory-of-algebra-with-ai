#!/usr/bin/env python3
"""Reproduce the 2026-07-30 P9666 support-incidence obstruction.

The program first reconstructs the homogeneous Claim-60 presentation and
Claim-57 ranks for all 75 literal input signatures.  This independently
selects the 43 positive-budget records left after the twelve recurrence
closures certified at the audit checkpoint.  It then propagates raw tails
through those 43 presentations, without solving flatness, and computes the
sharp structural-rank bounds of the residual C and D zero patterns.
"""

from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime
import json
from pathlib import Path
import platform
import sys
import time
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT_DIR = (
    ROOT / "data" / "cartan-determinant-counterexample" / "p9666-support-incidence"
)
sys.path.insert(0, str(ROOT))

import fixture  # noqa: E402
from formal_support import formal_support_incidence  # noqa: E402
from incidence import grade_incidence  # noqa: E402
from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    gf2_same_parity_tail_slots,
)


EXPECTED_GRADE_CAP_DISTRIBUTION = {
    "1,1": 20,
    "1,2": 4,
    "2,1": 12,
    "2,2": 7,
}
EXPECTED_FORMAL_CAP_DISTRIBUTION = {
    "1,1": 20,
    "1,2": 4,
    "2,1": 16,
    "2,2": 3,
}
EXPECTED_GRADE_LOWER_BOUND_DISTRIBUTION = {-1: 23, 0: 20}
EXPECTED_FORMAL_LOWER_BOUND_DISTRIBUTION = {-1: 19, 0: 24}
EXPECTED_ALL_EXCESS_DISTRIBUTION = {1: 25, 2: 40, 3: 10}
EXPECTED_AUDIT_EXCESS_DISTRIBUTION = {2: 36, 3: 7}


def _grade_task(
    payload: tuple[dict[str, Any], Any],
) -> dict[str, Any]:
    record, signature = payload
    started = time.perf_counter()
    minimal = fixture.fast_minimal_relations(signature)
    slots = gf2_same_parity_tail_slots(
        signature,
        minimal,
        fixture.ARROWS,
    )
    return {
        "orbit_index": int(record["orbit_index"]),
        "grade_incidence": grade_incidence(
            record=record,
            signature=signature,
            minimal=minimal,
            slots=slots,
        ),
        "seconds": time.perf_counter() - started,
    }


def _formal_task(
    payload: tuple[dict[str, Any], Any],
) -> dict[str, Any]:
    record, signature = payload
    started = time.perf_counter()
    minimal = fixture.fast_minimal_relations(signature)
    slots = gf2_same_parity_tail_slots(
        signature,
        minimal,
        fixture.ARROWS,
    )
    return {
        "orbit_index": int(record["orbit_index"]),
        "formal_support": formal_support_incidence(
            record=record,
            minimal=minimal,
            slots=slots,
        ),
        "seconds": time.perf_counter() - started,
    }


def _parallel_stage(
    *,
    name: str,
    payloads: list[tuple[dict[str, Any], Any]],
    worker,
    workers: int,
) -> tuple[list[dict[str, Any]], float]:
    started = time.perf_counter()
    rows = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futures = {
            pool.submit(worker, payload): int(payload[0]["orbit_index"])
            for payload in payloads
        }
        for future in as_completed(futures):
            row = future.result()
            rows.append(row)
            if name == "homogeneous":
                detail = row["grade_incidence"]
                print(
                    f"homogeneous orbit {row['orbit_index']}: "
                    f"excess {detail['homogeneous_excess']}, "
                    f"caps {detail['support_rank_caps']}",
                    flush=True,
                )
            else:
                detail = row["formal_support"]
                print(
                    f"formal orbit {row['orbit_index']}: "
                    f"caps {detail['support_rank_caps']}, "
                    "lower "
                    f"{detail['support_only_pairing_rank_lower_bound']}",
                    flush=True,
                )
    rows.sort(key=lambda row: row["orbit_index"])
    return rows, time.perf_counter() - started


def _cap_distribution(rows, key: str) -> dict[str, int]:
    counts = Counter(
        (
            row[key]["support_rank_caps"]["C"],
            row[key]["support_rank_caps"]["D"],
        )
        for row in rows
    )
    return {f"{left},{right}": count for (left, right), count in sorted(counts.items())}


def _lower_distribution(rows, key: str) -> dict[int, int]:
    return dict(
        sorted(
            Counter(
                row[key]["support_only_pairing_rank_lower_bound"] for row in rows
            ).items()
        )
    )


def _assert_exact_record(record: dict[str, Any]) -> None:
    source = record["source"]
    summary = record["summary"]
    rows = record["records"]
    if (
        source["input_record_count"] != 75
        or source["audit_checkpoint_recurrence_closure_count"] != 12
        or source["audit_checkpoint_residual_record_count"] != 63
        or source["audit_checkpoint_positive_budget_record_count"] != 43
        or tuple(source["audit_checkpoint_positive_budget_orbits"])
        != fixture.EXPECTED_AUDIT_ORBITS
    ):
        raise RuntimeError("the exact checkpoint P9666 scope changed")
    if summary["homogeneous_excess_distribution_all_75"] != {
        str(key): value for key, value in EXPECTED_ALL_EXCESS_DISTRIBUTION.items()
    }:
        raise RuntimeError("the all-orbit homogeneous excess census changed")
    if summary["homogeneous_excess_distribution_audit_43"] != {
        str(key): value for key, value in EXPECTED_AUDIT_EXCESS_DISTRIBUTION.items()
    }:
        raise RuntimeError("the checkpoint homogeneous excess census changed")
    if summary["grade_cap_pair_distribution"] != (EXPECTED_GRADE_CAP_DISTRIBUTION):
        raise RuntimeError("the grade-incidence cap distribution changed")
    if summary["formal_cap_pair_distribution"] != (EXPECTED_FORMAL_CAP_DISTRIBUTION):
        raise RuntimeError("the formal-support cap distribution changed")
    if summary["grade_lower_bound_distribution"] != {
        str(key): value
        for key, value in EXPECTED_GRADE_LOWER_BOUND_DISTRIBUTION.items()
    }:
        raise RuntimeError("the grade-incidence lower bounds changed")
    if summary["formal_lower_bound_distribution"] != {
        str(key): value
        for key, value in EXPECTED_FORMAL_LOWER_BOUND_DISTRIBUTION.items()
    }:
        raise RuntimeError("the formal-support lower bounds changed")
    if (
        summary["grade_support_only_closures"] != 0
        or summary["formal_support_only_closures"] != 0
        or summary["records_eliminated_by_support_incidence"] != 0
        or summary["formal_T_residual_structural_rank_distribution"]
        != {"0": 24, "1": 19}
    ):
        raise RuntimeError("the support-only obstruction conclusion changed")
    if (
        len(rows) != 43
        or tuple(row["orbit_index"] for row in rows) != fixture.EXPECTED_AUDIT_ORBITS
    ):
        raise RuntimeError("the certificate record scope changed")
    for row in rows:
        grade = row["grade_incidence"]
        formal = row["formal_support"]
        if (
            grade["closes_from_support_alone"]
            or formal["closes_from_formal_support_alone"]
            or formal["presentation_residual_equation_counts"] != [0, 0]
            or formal["support_rank_caps"]["C"] > grade["support_rank_caps"]["C"]
            or formal["support_rank_caps"]["D"] > grade["support_rank_caps"]["D"]
        ):
            raise RuntimeError(f"orbit {row['orbit_index']} violates the support audit")
        tail_count = int(row["input"]["tail_slot_count"])
        for block in formal["blocks"].values():
            for residual_row in block["residual_rows"]:
                for monomials in residual_row["entries"].values():
                    if any(
                        not isinstance(monomial, int)
                        or isinstance(monomial, bool)
                        or monomial <= 0
                        or monomial >= 1 << tail_count
                        for monomial in monomials
                    ):
                        raise RuntimeError(
                            f"orbit {row['orbit_index']} has a residual "
                            "constant term or an undeclared tail variable"
                        )


def produce_record(*, workers: int) -> dict[str, Any]:
    """Recompute the complete 2026-07-30 checkpoint certificate."""

    if workers <= 0:
        raise ValueError("--workers must be positive")
    started = time.perf_counter()
    manifest = fixture.load_manifest()
    records = manifest["records"]
    signatures = {
        int(row["orbit_index"]): fixture.signature(manifest, row) for row in records
    }
    grade_payloads = [(row, signatures[int(row["orbit_index"])]) for row in records]
    print(
        "recomputing homogeneous Claim-60 data for all 75 input records",
        flush=True,
    )
    grade_rows, grade_seconds = _parallel_stage(
        name="homogeneous",
        payloads=grade_payloads,
        worker=_grade_task,
        workers=workers,
    )
    grade_by_orbit = {row["orbit_index"]: row for row in grade_rows}
    selected_records = [
        row
        for row in records
        if int(row["orbit_index"]) not in fixture.AUDIT_CHECKPOINT_RECURRENCE_CLOSURES
        and grade_by_orbit[int(row["orbit_index"])]["grade_incidence"][
            "homogeneous_excess"
        ]
        >= 2
    ]
    selected_orbits = tuple(int(row["orbit_index"]) for row in selected_records)
    if selected_orbits != fixture.EXPECTED_AUDIT_ORBITS:
        raise RuntimeError(
            "recomputed homogeneous ranks did not select the exact checkpoint "
            "43-orbit support scope"
        )
    formal_payloads = [
        (row, signatures[int(row["orbit_index"])]) for row in selected_records
    ]
    print(
        "propagating formal raw-tail support on the selected 43 records",
        flush=True,
    )
    formal_rows, formal_seconds = _parallel_stage(
        name="formal",
        payloads=formal_payloads,
        worker=_formal_task,
        workers=workers,
    )
    formal_by_orbit = {row["orbit_index"]: row for row in formal_rows}
    merged_rows = []
    for input_record in selected_records:
        orbit = int(input_record["orbit_index"])
        merged_rows.append(
            {
                "orbit_index": orbit,
                "input": {
                    "signature_layer_ids": input_record["signature_layer_ids"],
                    "minimal_relation_counts": input_record["minimal_relation_counts"],
                    "tail_slot_count": input_record["tail_slot_count"],
                    "homogeneous_coordinate_rank_formula": input_record[
                        "coordinate_rank_formula"
                    ],
                },
                "grade_incidence": grade_by_orbit[orbit]["grade_incidence"],
                "formal_support": formal_by_orbit[orbit]["formal_support"],
            }
        )

    all_excess = Counter(
        row["grade_incidence"]["homogeneous_excess"] for row in grade_rows
    )
    audit_excess = Counter(
        row["grade_incidence"]["homogeneous_excess"] for row in merged_rows
    )
    residual_count = 75 - len(fixture.AUDIT_CHECKPOINT_RECURRENCE_CLOSURES)
    summary = {
        "homogeneous_excess_distribution_all_75": {
            str(key): value for key, value in sorted(all_excess.items())
        },
        "homogeneous_excess_distribution_audit_43": {
            str(key): value for key, value in sorted(audit_excess.items())
        },
        "grade_cap_pair_distribution": _cap_distribution(
            merged_rows,
            "grade_incidence",
        ),
        "formal_cap_pair_distribution": _cap_distribution(
            merged_rows,
            "formal_support",
        ),
        "grade_lower_bound_distribution": {
            str(key): value
            for key, value in _lower_distribution(
                merged_rows,
                "grade_incidence",
            ).items()
        },
        "formal_lower_bound_distribution": {
            str(key): value
            for key, value in _lower_distribution(
                merged_rows,
                "formal_support",
            ).items()
        },
        "formal_T_residual_structural_rank_distribution": {
            str(key): value
            for key, value in sorted(
                Counter(
                    row["formal_support"]["blocks"]["T"][
                        "residual_structural_rank_upper_bound"
                    ]
                    for row in merged_rows
                ).items()
            )
        },
        "grade_support_only_closures": sum(
            row["grade_incidence"]["closes_from_support_alone"] for row in merged_rows
        ),
        "formal_support_only_closures": sum(
            row["formal_support"]["closes_from_formal_support_alone"]
            for row in merged_rows
        ),
        "records_eliminated_by_support_incidence": 0,
        "conclusion": (
            "Every checkpoint positive-budget record has "
            "nu_C+nu_D>=e_h, and tail zero is a flat fiber with "
            "rank(S_T)=0; separate support bounds close none."
        ),
    }
    record = {
        "schema": "p9666-2026-07-30-support-incidence-obstruction-v1",
        "status": "verified-computationally",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "audit_checkpoint_date": fixture.AUDIT_CHECKPOINT_DATE,
        "agent": "Codex",
        "question": (
            "Do filtration grades or the exact pre-flatness raw-tail zero "
            "patterns force positive Claim-57 recurrence on any checkpoint "
            "positive-budget P9666 record?"
        ),
        "source": {
            "input_manifest": str(fixture.INPUT.relative_to(ROOT)),
            "input_schema": manifest["schema"],
            "input_provenance": manifest["provenance"],
            "input_record_count": len(records),
            "input_is_authoritative_literal_census": True,
            "homogeneous_census_regeneration_is_outside_this_verifier": True,
            "audit_checkpoint_date": fixture.AUDIT_CHECKPOINT_DATE,
            "audit_checkpoint_recurrence_closures": sorted(
                fixture.AUDIT_CHECKPOINT_RECURRENCE_CLOSURES
            ),
            "audit_checkpoint_recurrence_closure_count": len(
                fixture.AUDIT_CHECKPOINT_RECURRENCE_CLOSURES
            ),
            "audit_checkpoint_residual_record_count": residual_count,
            "audit_checkpoint_positive_budget_record_count": len(merged_rows),
            "audit_checkpoint_positive_budget_orbits": list(selected_orbits),
            "selection_rule": (
                "recompute Claim-60 homogeneous blocks for all 75 literal "
                "signatures; exclude the twelve recurrence closures certified "
                "at the 2026-07-30 checkpoint; retain exactly e_h>=2"
            ),
        },
        "conventions": {
            "profile": fixture.PROFILE,
            "cartan_matrix_repository_orientation": [[8, 9], [9, 10]],
            "radical_layers_by_start_vertex": [list(layer) for layer in fixture.LAYERS],
            "field_of_computation": "GF(2)",
            "arrow_counts": list(fixture.ARROWS),
            "quiver": "two vertices; 2 arrows 0->1 and 4 arrows 1->0",
            "module": "M_x1",
            "module_side": "right",
            "path_multiplication": "left-to-right",
            "maximum_path_degree": 9,
            "tail_model": "same-parity relation tails",
        },
        "mathematical_scope": {
            "theorem_evidence_status": "proved/agent",
            "filtered_schur_complement_theorem": (
                "Over any field, rank(f)-rank(f_0)=rank(S_f), and rank(S_f) "
                "is at most the maximum matching number of its positive-shift "
                "kernel-to-cokernel incidence graph."
            ),
            "claim58_consequence": ("multiplicity >= e_h-nu_C-nu_D"),
            "T_lower_bound": "rank(T_x)>=rank(T_0)",
            "T_lower_bound_is_sharp": (
                "tail zero is the homogeneous flat fiber and has S_T=0"
            ),
            "computation_evidence_status": "verified-computationally",
            "field_transfer_caveat": (
                "The theorem is characteristic-free. The 43-record computed "
                "profiles are over GF(2) and transfer only where the same "
                "graded presentation ranks and supports persist."
            ),
        },
        "records": merged_rows,
        "summary": summary,
        "software": {
            "python": platform.python_version(),
            "python_implementation": platform.python_implementation(),
            "exact_arithmetic": ("repository GF(2) bit-linear algebra and Boolean ANF"),
            "qpa_used": False,
            "shared_library_changes_for_this_experiment": False,
        },
        "work": {
            "deterministic": True,
            "random_seed": None,
            "coverage_caps": None,
            "optimization_caps": None,
            "workers": workers,
            "homogeneous_stage_seconds": grade_seconds,
            "formal_support_stage_seconds": formal_seconds,
            "verification_seconds": time.perf_counter() - started,
        },
        "verification_program": str(Path(__file__).resolve().relative_to(ROOT)),
        "exact_command": (
            "uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-support-incidence/verify.py "
            f"--workers {workers}"
        ),
    }
    _assert_exact_record(record)
    return record


def verify(output_dir: Path, *, workers: int) -> Path:
    """Recompute the certificate and write it to ``output_dir``."""

    record = produce_record(workers=workers)
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "certificate.json"
    path.write_text(
        json.dumps(record, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
    )
    args = parser.parse_args()
    path = verify(args.output_dir, workers=args.workers)
    print(path)


if __name__ == "__main__":
    main()
