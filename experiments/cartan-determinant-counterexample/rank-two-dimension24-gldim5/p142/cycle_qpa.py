#!/usr/bin/env python3
"""Syzygy-summand-cycle gate for the D24 P142 residuals."""

from __future__ import annotations

import argparse
import collections
import json
import shlex
import sys
import time
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_tail_slots,
    gf2_filtered_bipartite_qpa_quotient,
    gf2_minimal_bipartite_relation_layers,
)
from lib.syzygy_cycles_qpa import find_syzygy_summand_cycle  # noqa: E402


ARROWS = (2, 2)
TARGET_CARTAN = [[5, 6], [6, 7]]


def deserialize_signature(serialized):
    return tuple(
        (
            tuple(int(value) for value in layer["h0_basis"]),
            tuple(int(value) for value in layer["h1_basis"]),
        )
        for layer in serialized
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.perf_counter()
    source = json.loads(args.homogeneous.read_text())
    census = json.loads(args.census.read_text())
    profile = source["profiles"][0]
    representatives = profile["orbit_representatives"]
    residuals = census["residual_rows"]
    if len(residuals) != 3:
        raise RuntimeError("the P142 residual count changed")

    statuses = collections.Counter()
    rows = []
    for residual_index, residual in enumerate(residuals, start=1):
        orbit_index = int(residual["homogeneous_orbit"])
        tail = int(residual["canonical_tail"])
        source_orbit = representatives[orbit_index - 1]
        signature = (
            *deserialize_signature(source_orbit["signature"]),
            ((), ()),
        )
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = gf2_bipartite_tail_slots(
            signature,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        quotient = gf2_filtered_bipartite_qpa_quotient(
            minimal,
            slots,
            tail,
            ARROWS,
            names_by_start=(("a", "b"), ("c", "d")),
        )
        algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
        cartan = [
            list(row)
            for row in zip(*algebra.cartan_matrix(), strict=True)
        ]
        dimension = int(quotient.dimension())
        admissible = bool(quotient.is_admissible)
        loewy_length = int(quotient.loewy_length)
        if (
            dimension != 24
            or not admissible
            or loewy_length != 5
            or cartan != TARGET_CARTAN
        ):
            raise RuntimeError("a P142 residual failed the target gate")

        certificate = find_syzygy_summand_cycle(
            algebra,
            max_nodes=128,
            max_expansions=128,
        ).to_dict()
        statuses[certificate["status"]] += 1
        rows.append(
            {
                "residual_index": residual_index,
                "homogeneous_orbit": orbit_index,
                "canonical_tail": tail,
                "dimension": dimension,
                "admissible": admissible,
                "loewy_length": loewy_length,
                "repository_cartan": cartan,
                "certificate": certificate,
            }
        )
        print(
            json.dumps(
                {
                    "residual_index": residual_index,
                    "status": certificate["status"],
                    "cycle_length": certificate["cycle_length"],
                    "statistics": certificate["statistics"],
                }
            ),
            flush=True,
        )

    output = {
        "schema": "rank-two-dimension24-p142-gf2-qpa-audit-v1",
        "status": "verified-computationally",
        "scope": "all three structural residual gauge classes in D24 P142",
        "engine": {
            "boundary": "Python qpa bindings",
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "coefficient_field": "GF(2)",
            "module_side": "right",
            "presentation_convention": (
                "repository left-to-right alternating paths translated by "
                "lib.cartan_rank_two.gf2_filtered_bipartite_qpa_quotient"
            ),
        },
        "inputs": [args.homogeneous.name, args.census.name],
        "search_bounds": {"max_nodes": 128, "max_expansions": 128},
        "counts": {
            "residual_classes": len(rows),
            "status_distribution": dict(sorted(statuses.items())),
        },
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
