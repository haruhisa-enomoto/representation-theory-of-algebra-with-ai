#!/usr/bin/env python3
"""Verify the linked direct-(4,2) P8 closure certificate over GF(2).

The broad homogeneous, tail-screen, and stabilizer computations are retained
as separate reproducible experiment programs.  This verifier checks their
stored linkage, reconstructs the 55 surviving filtered presentations, and
replays one opposite-algebra simple-syzygy self-loop for every presentation
with QPA.
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_tail_slots,
    gf2_filtered_bipartite_qpa_quotient,
    gf2_minimal_bipartite_relation_layers,
)


DATA = ROOT / "data" / "cartan-determinant-counterexample"
DEFAULT_HOMOGENEOUS = (
    DATA / "rank-two-dimension19-direct-4x2-p8-homogeneous-gf2.json"
)
DEFAULT_TAIL_SCREEN = (
    DATA / "rank-two-dimension19-direct-4x2-p8-tail-screen-gf2.json"
)
DEFAULT_STABILIZER = (
    DATA / "rank-two-dimension19-direct-4x2-p8-stabilizer-gf2.json"
)
DEFAULT_CERTIFICATE = (
    DATA / "rank-two-dimension19-direct-4x2-p8-cycle-certificate-gf2.json"
)

ARROWS = (4, 2)
NAMES = (("a", "b", "c", "d"), ("x", "y"))
H1 = ((1, 2, 4, 8), (1, 2))
EXPECTED_SCREEN_COUNTS = {
    "path_length_graded": 9,
    "positive_weight": 379,
    "quadratic_top_socle": 266,
    "residual": 498,
}
EXPECTED_STABILIZER_AGGREGATE = {
    "input_residual_gauge_coset_count_before_stabilizer": 498,
    "input_residual_cosets_in_mixed_excluded_orbits": 296,
    "input_residual_cosets_in_wholly_residual_orbits": 202,
    "mixed_orbit_count_excluded_by_saturation": 42,
    "wholly_residual_stabilizer_orbit_count": 55,
    "surviving_full_filtered_gauge_coset_pair_orbit_size_sum": 6_350_400,
    "surviving_full_raw_flag_tail_weight_sum": 203_212_800,
}


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def deserialize_signature(serialized):
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in serialized
    )


def check_homogeneous(homogeneous: dict) -> dict[int, dict]:
    if homogeneous["field"] != "GF(2)" or homogeneous["profile_index"] != 8:
        raise RuntimeError("wrong homogeneous field or profile")
    rows = homogeneous["homogeneous_orbits"]
    if len(rows) != 49:
        raise RuntimeError("homogeneous certificate does not have 49 orbits")
    if sum(row["full_group_orbit_size"] for row in rows) != 429_975:
        raise RuntimeError("homogeneous orbit weights do not sum to 429,975")
    support_distribution = Counter(
        row["structural_invariants"]["e_left_support_rank"]
        for row in rows
    )
    if support_distribution != Counter({2: 9, 3: 31, 4: 9}):
        raise RuntimeError(
            f"left-support distribution changed: {support_distribution}"
        )
    if any(
        row["tail"]["raw_tail_dimension"] != 12
        or row["tail"]["arrow_gauge_rank"] != 5
        or row["tail"][
            "tail_quotient_dimension_before_admissibility"
        ] != 7
        for row in rows
    ):
        raise RuntimeError("P8 tail/gauge dimensions changed")
    by_index = {row["homogeneous_orbit_index"]: row for row in rows}
    full_support = tuple(
        index
        for index, row in sorted(by_index.items())
        if row["structural_invariants"]["e_left_support_rank"] == 4
    )
    if full_support != tuple(range(41, 50)):
        raise RuntimeError(f"unexpected full-support orbit indices: {full_support}")
    return by_index


def check_tail_screen(screen: dict) -> dict[int, dict]:
    rows = {}
    category_counts: Counter[str] = Counter()
    for row in screen["rows"]:
        label = row["label"]
        if not label.startswith("homogeneous_orbit_"):
            continue
        index = int(label.rsplit("_", 1)[1])
        rows[index] = row
        if row["tail_quotient_dimension"] != 7:
            raise RuntimeError(f"tail quotient changed on orbit {index}")
        if row["tail_gauge_coset_count"] != 128:
            raise RuntimeError(f"tail coset count changed on orbit {index}")
        category_counts.update(row["screen_category_gauge_cosets"])
        if (
            len(row["residual_gauge_cosets"])
            != row["screen_category_gauge_cosets"]["residual"]
        ):
            raise RuntimeError(f"residual list/count mismatch on orbit {index}")
    if tuple(sorted(rows)) != tuple(range(41, 50)):
        raise RuntimeError("tail screen does not cover full-support orbits 41--49")
    if dict(category_counts) != EXPECTED_SCREEN_COUNTS:
        raise RuntimeError(f"tail-screen counts changed: {dict(category_counts)}")
    return rows


def check_stabilizer(
    stabilizer: dict,
    screen_by_index: dict[int, dict],
) -> tuple[list[tuple[int, dict]], dict]:
    aggregate = stabilizer["aggregate"]
    for key, expected in EXPECTED_STABILIZER_AGGREGATE.items():
        if aggregate.get(key) != expected:
            raise RuntimeError(
                f"stabilizer aggregate {key}={aggregate.get(key)!r}, "
                f"expected {expected!r}"
            )

    survivors = []
    mixed_count = 0
    survivor_input_count = 0
    survivor_pair_weight = 0
    survivor_raw_weight = 0
    rows_by_index = {
        row["homogeneous_orbit_index"]: row
        for row in stabilizer["rows"]
    }
    if tuple(sorted(rows_by_index)) != tuple(range(41, 50)):
        raise RuntimeError("stabilizer rows do not cover orbits 41--49")

    for index, row in sorted(rows_by_index.items()):
        quotient_basis = row["tail_quotient_basis"]

        def tail_bits(coset_index: int) -> int:
            answer = 0
            for coordinate, basis_vector in enumerate(quotient_basis):
                if coset_index >> coordinate & 1:
                    answer ^= basis_vector
            return answer

        expected_residual = {
            item["gauge_coset_index"]
            for item in screen_by_index[index]["residual_gauge_cosets"]
        }
        seen_residual: set[int] = set()
        for orbit in row["residual_orbit_intersections"]:
            constituent_full = set(
                orbit["constituent_full_orbit_gauge_coset_indices"]
            )
            constituent_residual = set(
                orbit["constituent_input_residual_gauge_coset_indices"]
            )
            constituent_screened = set(
                orbit["constituent_screened_nonresidual_gauge_coset_indices"]
            )
            if constituent_residual & constituent_screened:
                raise RuntimeError("residual and screened constituents overlap")
            if constituent_full != constituent_residual | constituent_screened:
                raise RuntimeError("full stabilizer orbit is not its stated union")
            canonical_full = min(constituent_full)
            canonical_residual = min(constituent_residual)
            if (
                orbit["canonical_full_orbit_gauge_coset_index"]
                != canonical_full
                or orbit["canonical_residual_gauge_coset_index"]
                != canonical_residual
                or orbit["canonical_full_orbit_tail_bits"]
                != tail_bits(canonical_full)
                or orbit["canonical_residual_tail_bits"]
                != tail_bits(canonical_residual)
            ):
                raise RuntimeError("canonical stabilizer coset/tail linkage failed")
            if seen_residual & constituent_residual:
                raise RuntimeError(
                    f"stabilizer residual intersections overlap on orbit {index}"
                )
            seen_residual |= constituent_residual
            status = orbit["saturation_status"]
            if status == "mixed_orbit_excluded_by_screened_representative":
                if not constituent_screened:
                    raise RuntimeError("mixed stabilizer orbit lacks screened point")
                mixed_count += 1
            elif status == "wholly_residual_stabilizer_orbit":
                if constituent_screened:
                    raise RuntimeError("wholly residual orbit has screened point")
                survivors.append((index, orbit))
                survivor_input_count += len(constituent_residual)
                survivor_pair_weight += orbit[
                    "full_filtered_gauge_coset_pair_orbit_size"
                ]
                survivor_raw_weight += orbit["full_raw_flag_tail_weight"]
            else:
                raise RuntimeError(f"unknown saturation status {status!r}")
        if seen_residual != expected_residual:
            raise RuntimeError(
                f"stabilizer residual coverage mismatch on orbit {index}"
            )

    if (
        len(survivors),
        mixed_count,
        survivor_input_count,
        survivor_pair_weight,
        survivor_raw_weight,
    ) != (55, 42, 202, 6_350_400, 203_212_800):
        raise RuntimeError("recomputed stabilizer survivor totals changed")
    return survivors, aggregate


def survivor_key(index: int, orbit: dict) -> tuple[int, int, int]:
    return (
        index,
        orbit["canonical_full_orbit_gauge_coset_index"],
        orbit["canonical_full_orbit_tail_bits"],
    )


def check_cycle_certificate(
    certificate: dict,
    survivors: list[tuple[int, dict]],
) -> dict[tuple[int, int, int], int]:
    if certificate["field"] != "GF(2)":
        raise RuntimeError("cycle certificate has wrong field")
    if certificate["scope"]["selected_representative_count"] != 55:
        raise RuntimeError("cycle certificate does not claim 55 representatives")
    if certificate["scope"]["generic_searches_invoked"] != 0:
        raise RuntimeError("stored closure unexpectedly used generic search")
    conventions = certificate["conventions"]
    if (
        conventions["path_multiplication"] != "left-to-right"
        or conventions["qpa_module_side"] != "right"
        or conventions["witness_algebra"] != "opposite"
        or conventions["witness_simple_index"] != 0
    ):
        raise RuntimeError("cycle-certificate conventions changed")

    expected = {survivor_key(index, orbit) for index, orbit in survivors}
    records = {}
    depth_counts: Counter[int] = Counter()
    for row in certificate["records"]:
        key = (
            row["homogeneous_orbit_index"],
            row["canonical_full_orbit_gauge_coset_index"],
            row["canonical_tail_bits"],
        )
        if key in records:
            raise RuntimeError(f"duplicate QPA record key {key}")
        depth = row["opposite_simple_self_loop_syzygy_depth"]
        if depth not in (2, 3):
            raise RuntimeError(f"record {key} has unexpected depth {depth}")
        depth_counts[depth] += 1
        records[key] = depth
    if set(records) != expected:
        missing = sorted(expected - set(records))
        extra = sorted(set(records) - expected)
        raise RuntimeError(
            f"cycle/stabilizer linkage mismatch; missing={missing}, extra={extra}"
        )
    if depth_counts != Counter({2: 17, 3: 38}):
        raise RuntimeError(f"stored QPA depth distribution changed: {depth_counts}")
    return records


def build_quotient(homogeneous_row: dict, tail_bits: int):
    signature = deserialize_signature(homogeneous_row["signature"])
    full_signature = (H1, *signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(
        full_signature,
        ARROWS,
    )
    slots = gf2_bipartite_tail_slots(
        full_signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    return gf2_filtered_bipartite_qpa_quotient(
        minimal,
        slots,
        tail_bits,
        ARROWS,
        names_by_start=NAMES,
    )


def check_structure(quotient) -> dict:
    qpa_cartan = qpa.QuiverAlgebra.from_quotient_algebra(
        quotient
    ).cartan_matrix()
    structure = {
        "admissible": bool(quotient.is_admissible),
        "dimension": int(quotient.dimension()),
        "loewy_length": int(quotient.loewy_length),
        "qpa_cartan": qpa_cartan,
        "repository_cartan": [
            list(row) for row in zip(*qpa_cartan, strict=True)
        ],
    }
    expected = {
        "admissible": True,
        "dimension": 19,
        "loewy_length": 5,
        "qpa_cartan": [[4, 7], [3, 5]],
        "repository_cartan": [[4, 3], [7, 5]],
    }
    if structure != expected:
        raise RuntimeError(f"QPA structural check failed: {structure}")
    return structure


def replay_opposite_self_loop(quotient, depth: int) -> list[dict]:
    opposite = quotient.opposite()
    simple = opposite.simple_modules()[0]
    current = simple
    trace = []
    for step in range(1, depth + 1):
        current = current.first_syzygy()
        trace.append(
            {
                "depth": step,
                "dimension_vector": [
                    int(value) for value in current.dimension_vector
                ],
                "is_zero": bool(current.is_zero),
                "is_projective": bool(current.is_projective),
            }
        )
    if current.is_zero or current.is_projective:
        raise RuntimeError("stored opposite self-loop terminates projectively")
    if not simple.is_direct_summand_of(current):
        raise RuntimeError(
            f"S0 is not a direct summand of its opposite syzygy at depth {depth}"
        )
    return trace


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--homogeneous", type=Path, default=DEFAULT_HOMOGENEOUS)
    parser.add_argument("--tail-screen", type=Path, default=DEFAULT_TAIL_SCREEN)
    parser.add_argument("--stabilizer", type=Path, default=DEFAULT_STABILIZER)
    parser.add_argument("--certificate", type=Path, default=DEFAULT_CERTIFICATE)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    homogeneous = load_json(args.homogeneous)
    screen = load_json(args.tail_screen)
    stabilizer = load_json(args.stabilizer)
    certificate = load_json(args.certificate)

    homogeneous_by_index = check_homogeneous(homogeneous)
    screen_by_index = check_tail_screen(screen)
    survivors, aggregate = check_stabilizer(stabilizer, screen_by_index)
    records = check_cycle_certificate(certificate, survivors)

    started = time.monotonic()
    traces = []
    for ordinal, (index, orbit) in enumerate(survivors, start=1):
        key = survivor_key(index, orbit)
        expected_depth = records[key]
        print(
            f"P8 linked QPA replay {ordinal}/55: orbit {index}, "
            f"coset {key[1]}",
            file=sys.stderr,
            flush=True,
        )
        quotient = build_quotient(
            homogeneous_by_index[index],
            orbit["canonical_full_orbit_tail_bits"],
        )
        check_structure(quotient)
        trace = replay_opposite_self_loop(quotient, expected_depth)
        traces.append(
            {
                "homogeneous_orbit_index": index,
                "gauge_coset_index": key[1],
                "canonical_tail_bits": key[2],
                "opposite_simple_index": 0,
                "self_loop_syzygy_depth": expected_depth,
                "trace": trace,
            }
        )

    elapsed = time.monotonic() - started
    result = {
        "artifact": "dimension19-direct4x2-p8-linked-verification-gf2",
        "status": "verified",
        "field": "GF(2)",
        "module_side": "right modules over the opposite algebra",
        "engine": {
            "interface": "qpa Python binding",
            "package": f"qpa-rust {version('qpa-rust')}",
            "python": platform.python_version(),
        },
        "coverage": {
            "homogeneous_orbits": 49,
            "proper_left_support_orbits_closed_by_theory": 40,
            "full_left_support_orbits": 9,
            "full_support_tail_gauge_cosets": 1_152,
            "screen_counts": EXPECTED_SCREEN_COUNTS,
            "residual_cosets_before_stabilizer": 498,
            "residual_cosets_in_mixed_closed_orbits": 296,
            "wholly_residual_cosets": 202,
            "wholly_residual_stabilizer_orbits": 55,
            "surviving_full_raw_flag_tail_weight": aggregate[
                "surviving_full_raw_flag_tail_weight_sum"
            ],
        },
        "opposite_self_loop_depth_distribution": {
            str(depth): count
            for depth, count in sorted(
                Counter(row["self_loop_syzygy_depth"] for row in traces).items()
            )
        },
        "records": traces,
        "elapsed_seconds": elapsed,
    }
    encoded = json.dumps(result, indent=2, sort_keys=True)
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded + "\n", encoding="utf-8")
        print(
            json.dumps(
                {
                    "output": str(args.output),
                    "status": result["status"],
                    "coverage": result["coverage"],
                    "opposite_self_loop_depth_distribution": result[
                        "opposite_self_loop_depth_distribution"
                    ],
                    "elapsed_seconds": elapsed,
                },
                indent=2,
                sort_keys=True,
            )
        )
    else:
        print(encoded)


if __name__ == "__main__":
    main()
