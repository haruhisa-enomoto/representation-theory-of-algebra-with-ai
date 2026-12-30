#!/usr/bin/env python3
"""QPA syzygy-summand-cycle screen for the 150 residual P5/P6 records."""

from __future__ import annotations

import argparse
import importlib.util
import json
import platform
import sys
import time
from collections import Counter
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import relation_support_pattern  # noqa: E402
from lib.syzygy_cycles_qpa import find_syzygy_summand_cycle  # noqa: E402


HERE = Path(__file__).resolve().parent
DATA = ROOT / "data" / "cartan-determinant-counterexample"
SPEC = importlib.util.spec_from_file_location(
    "compressed_census",
    HERE / "rank-two-dimension19-direct-3x2-p5-p6-compressed-gf2.py",
)
CENSUS = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(CENSUS)

SLICES = (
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
QPA_CARTAN = [[4, 7], [3, 5]]
NAMES = ("x0", "x1", "x2", "y0", "y1")


def serialize_support(pattern):
    return [
        [list(vector) for vector in relation_support]
        for relation_support in pattern
    ]


def structural_data(quotient, profile: str):
    cartan = qpa.QuiverAlgebra.from_quotient_algebra(
        quotient
    ).cartan_matrix()
    expected_loewy_length = 6 if profile == "P5" else 5
    checks = {
        "dimension_19": quotient.dimension() == "19",
        "admissible": bool(quotient.is_admissible),
        "qpa_row_projective_cartan": cartan == QPA_CARTAN,
        "loewy_length": int(quotient.loewy_length) == expected_loewy_length,
    }
    if not all(checks.values()):
        raise RuntimeError(f"presentation failed structural checks: {checks}")
    return {
        "dimension": 19,
        "is_admissible": True,
        "qpa_row_projective_cartan": cartan,
        "repository_cartan": [list(row) for row in zip(*cartan, strict=True)],
        "loewy_length": expected_loewy_length,
    }


def cycle_root_simple(certificate):
    if certificate.cycle is None:
        return None
    cycle_node = certificate.cycle[0]
    return certificate.nodes[cycle_node].root_simple_index


def screen_record(
    *,
    profile: str,
    exterior: str,
    homogeneous_index: int,
    tail_vector: int,
    signature,
    max_nodes: int,
    max_expansions: int,
):
    started = time.monotonic()
    complex_data = CENSUS.tail_complex(profile, exterior, signature)
    relation_data = CENSUS.minimal_relation_data(
        profile,
        signature,
        complex_data,
    )
    quotient_started = time.monotonic()
    quotient = CENSUS.qpa_filtered_quotient(
        profile,
        signature,
        complex_data,
        tail_vector,
        relation_data,
    )
    quotient_seconds = time.monotonic() - quotient_started
    structure = structural_data(quotient, profile)
    reduced = quotient.groebner_basis.completely_reduced_basis()
    support = relation_support_pattern(reduced.as_list, NAMES)

    direct_started = time.monotonic()
    direct = find_syzygy_summand_cycle(
        quotient,
        max_nodes=max_nodes,
        max_expansions=max_expansions,
    )
    direct_seconds = time.monotonic() - direct_started
    opposite = None
    opposite_seconds = 0.0
    if direct.status != "cycle_certified":
        opposite_started = time.monotonic()
        opposite = find_syzygy_summand_cycle(
            quotient.opposite(),
            max_nodes=max_nodes,
            max_expansions=max_expansions,
        )
        opposite_seconds = time.monotonic() - opposite_started

    if direct.status == "cycle_certified":
        status = "closed_by_direct_syzygy_summand_cycle"
        witness_side = "direct"
        witness = direct
    elif opposite is not None and opposite.status == "cycle_certified":
        status = "closed_by_opposite_syzygy_summand_cycle"
        witness_side = "opposite"
        witness = opposite
    elif direct.status == "acyclic_exhausted":
        status = "direct_simple_syzygy_graph_acyclic_exhausted"
        witness_side = None
        witness = None
    else:
        status = "bounded_cycle_search_residual"
        witness_side = None
        witness = None

    if witness is not None and not (
        witness.witness_edges_reverified_as_direct_summands
    ):
        raise RuntimeError("cycle witness edges were not reverified")
    return {
        "profile": profile,
        "pure_q_exterior": exterior,
        "homogeneous_representative_index": homogeneous_index,
        "tail_gauge_representative": tail_vector,
        "support_pattern": support,
        "structural_data": structure,
        "status": status,
        "witness_side": witness_side,
        "cycle_root_simple_index": (
            cycle_root_simple(witness) if witness is not None else None
        ),
        "direct_cycle_search": direct.to_dict(),
        "opposite_cycle_search": (
            opposite.to_dict() if opposite is not None else None
        ),
        "timings_seconds": {
            "quotient_construction": quotient_seconds,
            "direct_cycle_search": direct_seconds,
            "opposite_cycle_search": opposite_seconds,
            "total": time.monotonic() - started,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-nodes", type=int, default=64)
    parser.add_argument("--max-expansions", type=int, default=64)
    parser.add_argument("--max-records", type=int)
    parser.add_argument("--data-directory", type=Path, default=DATA)
    args = parser.parse_args()
    if min(args.max_nodes, args.max_expansions) < 1:
        parser.error("cycle-search bounds must be positive")
    if args.max_records is not None and args.max_records < 1:
        parser.error("--max-records must be positive")

    started = time.monotonic()
    rows = []
    source_record_count = 0
    for filename, profile, exterior in SLICES:
        source = json.loads(
            (args.data_directory / filename).read_text(encoding="utf-8")
        )
        residual_records = source["qpa_uncovered_records"]
        source_record_count += len(residual_records)
        flags, _stage, _elapsed = CENSUS.enumerate_homogeneous(
            profile,
            exterior,
        )
        representatives, *_orbit_data = CENSUS.homogeneous_orbits(
            flags,
            exterior,
        )
        for residual in residual_records:
            if args.max_records is not None and len(rows) >= args.max_records:
                break
            homogeneous_index = residual["homogeneous_representative_index"]
            rows.append(
                screen_record(
                    profile=profile,
                    exterior=exterior,
                    homogeneous_index=homogeneous_index,
                    tail_vector=residual["tail_gauge_representative"],
                    signature=representatives[homogeneous_index],
                    max_nodes=args.max_nodes,
                    max_expansions=args.max_expansions,
                )
            )
        if args.max_records is not None and len(rows) >= args.max_records:
            break

    support_ids = {}
    support_types = []
    joint_types = set()
    homogeneous_types = set()
    for row in rows:
        support_key = (
            row["profile"],
            row["pure_q_exterior"],
            row.pop("support_pattern"),
        )
        if support_key not in support_ids:
            support_ids[support_key] = len(support_types)
            support_types.append(
                {
                    "support_type_id": len(support_types),
                    "profile": row["profile"],
                    "pure_q_exterior": row["pure_q_exterior"],
                    "support_pattern": serialize_support(support_key[2]),
                    "record_count": 0,
                }
            )
        support_type_id = support_ids[support_key]
        support_types[support_type_id]["record_count"] += 1
        row["support_type_id"] = support_type_id
        homogeneous_type = (
            row["profile"],
            row["pure_q_exterior"],
            row["homogeneous_representative_index"],
        )
        homogeneous_types.add(homogeneous_type)
        joint_types.add((*homogeneous_type, support_type_id))

    statuses = Counter(row["status"] for row in rows)
    direct_witnesses = [
        row["direct_cycle_search"]
        for row in rows
        if row["status"] == "closed_by_direct_syzygy_summand_cycle"
    ]
    cycle_lengths = Counter(
        witness["cycle_length"] for witness in direct_witnesses
    )
    root_simples = Counter(
        row["cycle_root_simple_index"]
        for row in rows
        if row["cycle_root_simple_index"] is not None
    )
    result = {
        "run": {
            "date": datetime.now().astimezone().isoformat(),
            "python": platform.python_version(),
            "qpa_package": f"qpa-rust {version('qpa-rust')}",
            "engine": "qpa Python binding to the source-faithful Rust port",
        },
        "scope": {
            "field": "GF(2)",
            "direct_arrows": [3, 2],
            "source_post_screen_record_count": source_record_count,
            "selected_record_count": len(rows),
            "max_records": args.max_records,
            "max_nodes_per_side": args.max_nodes,
            "max_expansions_per_side": args.max_expansions,
            "canonical_tail_gauge_representative_only": True,
            "remaining_homogeneous_stabilizer_quotiented": False,
        },
        "type_counts": {
            "homogeneous_structural_type_count": len(homogeneous_types),
            "actual_reduced_support_type_count": len(support_types),
            "joint_structural_support_type_count": len(joint_types),
        },
        "status_counts": dict(sorted(statuses.items())),
        "direct_cycle_length_distribution": {
            str(length): count for length, count in sorted(cycle_lengths.items())
        },
        "cycle_root_simple_index_distribution": {
            str(index): count for index, count in sorted(root_simples.items())
        },
        "maximum_cycle_graph_nodes": max(
            (
                row["direct_cycle_search"]["statistics"]["node_count"]
                for row in rows
            ),
            default=0,
        ),
        "maximum_cycle_graph_expansions": max(
            (
                row["direct_cycle_search"]["statistics"]["expansions"]
                for row in rows
            ),
            default=0,
        ),
        "support_types": support_types,
        "records": rows,
        "elapsed_seconds": time.monotonic() - started,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
