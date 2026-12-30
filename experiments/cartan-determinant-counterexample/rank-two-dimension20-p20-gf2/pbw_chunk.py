#!/usr/bin/env python3
"""Exact PBW-flat gauge-coset census for a chunk of P20 homogeneous orbits."""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_apply_linear_map,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_complement_basis,
    gf2_filtered_ideal_basis,
    gf2_filtered_quotient_dimension,
    gf2_minimal_bipartite_relation_layers,
)


ARROWS = (3, 2)
DATA = ROOT / "data/cartan-determinant-counterexample"
SOURCE = DATA / "rank-two-dimension20-p20-gf2-homogeneous.json"


def deserialize_signature(serialized):
    return tuple(
        (
            tuple(int(value) for value in layer["h0_basis"]),
            tuple(int(value) for value in layer["h1_basis"]),
        )
        for layer in serialized
    )


def quotient_dimension(minimal, slots, tail):
    ideal = gf2_filtered_ideal_basis(
        minimal,
        slots,
        tail,
        ARROWS,
        max_degree=5,
    )
    return gf2_filtered_quotient_dimension(
        ideal,
        ARROWS,
        max_degree=5,
    )


def scan_one(payload):
    orbit_index, representative = payload
    started = time.monotonic()
    signature = deserialize_signature(representative["signature"])
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = gf2_bipartite_tail_slots(
        signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
        signature,
        ARROWS,
        slots,
    )
    full = tuple(1 << index for index in range(len(slots)))
    complement = gf2_complement_basis(full, gauge_basis)
    representatives = tuple(
        gf2_apply_linear_map(complement, coordinates)
        for coordinates in range(1 << len(complement))
    )
    if len(representatives) != 1 << (len(slots) - len(gauge_basis)):
        raise RuntimeError("gauge complement has the wrong size")

    dimensions = Counter()
    flat = []
    for tail in representatives:
        dimension = quotient_dimension(minimal, slots, tail)
        dimensions[dimension] += 1
        if dimension == 20:
            flat.append(tail)

    if gauge_basis:
        sanity_tails = (representatives[0], representatives[-1])
        for tail in sanity_tails:
            if quotient_dimension(minimal, slots, tail) != quotient_dimension(
                minimal,
                slots,
                tail ^ gauge_basis[0],
            ):
                raise RuntimeError("flatness changed under a cubic arrow lift")
    return {
        "homogeneous_orbit": orbit_index,
        "homogeneous_stabilizer_order": representative["stabilizer_order"],
        "homogeneous_orbit_size": representative["orbit_size"],
        "tail_dimension": len(slots),
        "gauge_basis": list(gauge_basis),
        "gauge_rank": len(gauge_basis),
        "gauge_complement_basis": list(complement),
        "gauge_coset_count": len(representatives),
        "truncated_quotient_dimension_distribution": {
            str(key): value for key, value in sorted(dimensions.items())
        },
        "flat_gauge_coset_count": len(flat),
        "flat_gauge_representatives": flat,
        "flat_raw_tail_count": len(flat) * (1 << len(gauge_basis)),
        "seconds": time.monotonic() - started,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--orbit-start", type=int, required=True)
    parser.add_argument("--orbit-count", type=int, required=True)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    source = json.loads(SOURCE.read_text())
    all_representatives = source["terminal_representatives"]
    selected = all_representatives[
        args.orbit_start - 1 :
        args.orbit_start - 1 + args.orbit_count
    ]
    if len(selected) != args.orbit_count:
        raise ValueError("requested orbit chunk lies outside 1..680")
    payloads = [
        (args.orbit_start + offset, representative)
        for offset, representative in enumerate(selected)
    ]

    started = time.monotonic()
    if args.jobs == 1:
        rows = [scan_one(payload) for payload in payloads]
    else:
        with ProcessPoolExecutor(max_workers=args.jobs) as executor:
            rows = list(executor.map(scan_one, payloads))
    rows.sort(key=lambda row: row["homogeneous_orbit"])

    dimension_distribution = Counter()
    for row in rows:
        dimension_distribution.update(
            {
                int(key): value
                for key, value in row[
                    "truncated_quotient_dimension_distribution"
                ].items()
            }
        )
    output = {
        "schema": "rank2-d20-p20-gf2-pbw-chunk-v1",
        "status": "verified-computationally",
        "scope": (
            "every cubic-arrow-gauge coset in the selected consecutive "
            "homogeneous P20 orbits"
        ),
        "source": str(SOURCE.relative_to(ROOT)),
        "selection": {
            "orbit_start": args.orbit_start,
            "orbit_count": args.orbit_count,
            "orbit_end": args.orbit_start + args.orbit_count - 1,
        },
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": list(ARROWS),
            "path_multiplication": "left-to-right",
            "flatness_test": (
                "exact filtered two-sided ideal through degree 5 after "
                "imposing J^6=0; quotient dimension 20 is PBW-flat"
            ),
            "gauge": "all cubic arrow lifts modulo the graded quotient",
        },
        "counts": {
            "homogeneous_orbits": len(rows),
            "gauge_cosets_checked": sum(
                row["gauge_coset_count"] for row in rows
            ),
            "truncated_quotient_dimension_distribution": {
                str(key): value
                for key, value in sorted(dimension_distribution.items())
            },
            "flat_gauge_cosets": sum(
                row["flat_gauge_coset_count"] for row in rows
            ),
            "flat_representative_raw_tails": sum(
                row["flat_raw_tail_count"] for row in rows
            ),
            "flat_full_raw_flag_tails": sum(
                row["flat_raw_tail_count"] * row["homogeneous_orbit_size"]
                for row in rows
            ),
        },
        "rows": rows,
        "jobs": args.jobs,
        "seconds": time.monotonic() - started,
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension20-p20-gf2/pbw_chunk.py "
            f"--orbit-start {args.orbit_start} --orbit-count {args.orbit_count} "
            f"--jobs {args.jobs} --output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print(f"seconds: {output['seconds']:.3f}")
    print(f"wrote {args.output.resolve().relative_to(ROOT)}")


if __name__ == "__main__":
    main()
