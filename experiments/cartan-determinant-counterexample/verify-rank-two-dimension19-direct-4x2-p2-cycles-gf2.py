#!/usr/bin/env python3
"""Replay the compact QPA cycle certificate for direct-(4,2) P2."""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CERTIFICATE = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-direct-4x2-p2-cycle-certificate-gf2.json"
)
DEFAULT_ENUMERATION = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-direct-4x2-p2-enumeration-gf2.json"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteTailSlot,
    gf2_bipartite_qpa_quotient,
    gf2_filtered_relation_components,
)


ARROWS = (4, 2)
ARROW_NAMES = ("a", "b", "c", "d", "x", "y")
NAMES_BY_START = (ARROW_NAMES[:4], ARROW_NAMES[4:])


def build_module(quotient, record):
    return quotient.module_from_integer_matrices(
        record["dimension_vector"],
        list(zip(ARROW_NAMES, record["arrow_matrices"], strict=True)),
    )


def verify_enumeration_linkage(records, enumeration):
    """Reconstruct every residual relation list from the tail certificate."""

    orbit_by_index = {
        row["homogeneous_orbit_index"]: row
        for row in enumeration["homogeneous_orbits"]
    }
    residual_by_key = {
        (
            row["homogeneous_orbit_index"],
            row["gauge_coset_index"],
            row["canonical_tail_bits"],
        ): row
        for row in enumeration["residual_gauge_cosets"]
    }
    if len(residual_by_key) != 12:
        raise RuntimeError("enumeration certificate does not have 12 residuals")
    seen = set()
    for record in records:
        key = (
            record["homogeneous_orbit_index"],
            record["gauge_coset_index"],
            record["canonical_tail_bits"],
        )
        if key not in residual_by_key or key in seen:
            raise RuntimeError("cycle record has an invalid residual key")
        seen.add(key)
        residual = residual_by_key[key]
        if record["full_raw_flag_tail_weight"] != residual[
            "full_raw_flag_tail_weight"
        ]:
            raise RuntimeError("cycle record has the wrong residual weight")
        orbit = orbit_by_index[record["homogeneous_orbit_index"]]
        minimal = tuple(
            (tuple(layer[0]), tuple(layer[1]))
            for layer in orbit["minimal_relation_bases"]
        )
        slots = tuple(
            GF2BipartiteTailSlot(**slot)
            for slot in orbit["tail_slots"]
        )
        reconstructed = gf2_filtered_relation_components(
            minimal,
            slots,
            record["canonical_tail_bits"],
        )
        if json.loads(json.dumps(reconstructed)) != record[
            "relation_components"
        ]:
            raise RuntimeError(
                "cycle presentation does not match the enumeration residual"
            )
    if seen != set(residual_by_key):
        raise RuntimeError("cycle certificate does not cover every residual")


def verify_structure(quotient, expected):
    qpa_cartan = qpa.QuiverAlgebra.from_quotient_algebra(
        quotient
    ).cartan_matrix()
    actual = {
        "dimension": int(quotient.dimension()),
        "admissible": bool(quotient.is_admissible),
        "loewy_length": int(quotient.loewy_length),
        "qpa_row_projective_cartan": qpa_cartan,
        "repository_cartan": [
            list(row) for row in zip(*qpa_cartan, strict=True)
        ],
    }
    if actual != expected:
        raise RuntimeError(
            f"residual structural certificate failed: {actual}"
        )


def verify_record(record, expected_structure, fixed_m):
    started = time.monotonic()
    quotient = gf2_bipartite_qpa_quotient(
        record["relation_components"],
        ARROWS,
        names_by_start=NAMES_BY_START,
    )
    verify_structure(quotient, expected_structure)
    witness = record["witness"]
    if record["witness_side"] != "direct":
        raise RuntimeError("compact P2 certificate expects direct witnesses")
    if witness["kind"] == "simple_syzygy_cycle":
        simple_index = int(witness["simple_index"])
        depth = int(witness["syzygy_depth"])
        simple = quotient.simple_modules()[simple_index]
        syzygy = simple
        for _step in range(depth):
            syzygy = syzygy.first_syzygy()
        if not simple.is_direct_summand_of(syzygy):
            raise RuntimeError(
                f"residual {record['residual_index']}: "
                "simple recurrence failed"
            )
        verified_witness = f"S{simple_index} | Omega^{depth}(S{simple_index})"
    elif witness["kind"] == "indecomposable_syzygy_summand_cycle":
        if witness["M_reference"] != "fixed_generic_cycle_module_M":
            raise RuntimeError("generic witness has an unknown M reference")
        module_m = build_module(quotient, fixed_m)
        module_n = build_module(quotient, witness["N"])
        if (
            module_m.is_indecomposable is not True
            or module_n.is_indecomposable is not True
            or module_m.is_projective
            or module_n.is_projective
        ):
            raise RuntimeError("generic witness modules have wrong structure")
        omega_m = module_m.first_syzygy()
        omega_n = module_n.first_syzygy()
        if not module_n.is_direct_summand_of(omega_m):
            raise RuntimeError(
                f"residual {record['residual_index']}: N !| Omega(M)"
            )
        if not module_m.is_direct_summand_of(omega_n):
            raise RuntimeError(
                f"residual {record['residual_index']}: M !| Omega(N)"
            )
        verified_witness = "N | Omega(M), M | Omega(N)"
    else:
        raise RuntimeError("unknown compact witness kind")
    return {
        "residual_index": record["residual_index"],
        "homogeneous_orbit_index": record[
            "homogeneous_orbit_index"
        ],
        "witness_kind": witness["kind"],
        "verified_witness": verified_witness,
        "elapsed_seconds": time.monotonic() - started,
    }


def run(certificate_path: Path, enumeration_path: Path):
    source = json.loads(certificate_path.read_text(encoding="utf-8"))
    enumeration = json.loads(enumeration_path.read_text(encoding="utf-8"))
    if source["status"] != "verified-computationally":
        raise RuntimeError("certificate has the wrong status")
    if source["scope"] != {
        "all_witnesses_on_direct_algebra": True,
        "arrow_order": ["a", "b", "c", "d", "x", "y"],
        "direct_arrows": [4, 2],
        "field": "GF(2)",
        "module_side": "right",
        "path_product": "left-to-right traversal",
        "profile_index": 2,
        "residual_count": 12,
    }:
        raise RuntimeError("certificate scope or conventions changed")
    records = source["records"]
    if [row["residual_index"] for row in records] != list(range(1, 13)):
        raise RuntimeError("certificate does not cover residuals 1..12")
    verify_enumeration_linkage(records, enumeration)
    started = time.monotonic()
    rows = [
        verify_record(
            record,
            source["expected_structure"],
            source["fixed_generic_cycle_module_M"],
        )
        for record in records
    ]
    distribution = Counter(row["witness_kind"] for row in rows)
    if dict(distribution) != source["witness_distribution"]:
        raise RuntimeError("verified witness distribution changed")
    return {
        "artifact": (
            "rank-two-dimension19-direct-4x2-p2-cycle-verification-gf2"
        ),
        "status": "all_twelve_cycle_witnesses_replayed",
        "field": "GF(2)",
        "record_count": len(rows),
        "witness_distribution": dict(distribution),
        "homogeneous_orbit_distribution": dict(
            Counter(row["homogeneous_orbit_index"] for row in rows)
        ),
        "records": rows,
        "elapsed_seconds": time.monotonic() - started,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--certificate",
        type=Path,
        default=DEFAULT_CERTIFICATE,
    )
    parser.add_argument(
        "--enumeration",
        type=Path,
        default=DEFAULT_ENUMERATION,
    )
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run(args.certificate, args.enumeration)
    encoded = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.write_text(encoded + "\n", encoding="utf-8")
        print(
            json.dumps(
                {
                    "output": str(args.output),
                    "status": result["status"],
                    "record_count": result["record_count"],
                    "witness_distribution": result[
                        "witness_distribution"
                    ],
                    "elapsed_seconds": result["elapsed_seconds"],
                },
                indent=2,
                sort_keys=True,
            )
        )
    else:
        print(encoded)


if __name__ == "__main__":
    main()
