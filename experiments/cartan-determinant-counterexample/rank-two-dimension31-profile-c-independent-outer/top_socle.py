#!/usr/bin/env python3
"""Exact top-socle audit of the D31 independent-outer box."""

from __future__ import annotations

import argparse
import collections
import json
import sys
import time
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
    and (candidate / "lib/cartan_rank_two").is_dir()
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_apply_linear_map,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_minimal_bipartite_relation_layers,
    gf2_quadratic_top_test_dimensions,
    gf2_span,
)


ARROWS = (2, 4)


def deserialize_signature(row: dict):
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in row["signature"]
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--validity", required=True, type=Path)
    parser.add_argument("--stabilizer", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.monotonic()

    homogeneous = json.loads(args.homogeneous.read_text(encoding="utf-8"))
    validity = json.loads(args.validity.read_text(encoding="utf-8"))
    stabilizer = json.loads(args.stabilizer.read_text(encoding="utf-8"))
    flags = {
        row["flag_index"]: row for row in homogeneous["homogeneous_flags"]
    }
    validity_rows = {
        row["flag_index"]: row for row in validity["rows"]
    }
    stabilizer_rows = {
        row["flag_index"]: row for row in stabilizer["rows"]
    }

    rows = []
    total_classes = 0
    total_witnessed = 0
    total_orbits = 0
    total_witnessed_orbits = 0
    global_masks = collections.Counter()
    for flag_index in sorted(flags):
        signature = deserialize_signature(flags[flag_index])
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = gf2_bipartite_tail_slots(
            signature,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        gauge = gf2_bipartite_arrow_lift_gauge_basis(
            signature,
            ARROWS,
            slots,
        )
        validity_row = validity_rows[flag_index]
        quotient = tuple(validity_row["admissible_mod_gauge_basis"])
        if gauge != tuple(validity_row["gauge_basis"]):
            raise RuntimeError("reconstructed gauge basis changed")
        gauge_vectors = tuple(gf2_span(gauge))

        class_rows = []
        witness_by_coordinates = {}
        mask_distribution = collections.Counter()
        class_count = 1 << len(quotient)
        for coordinates in range(class_count):
            canonical_tail = gf2_apply_linear_map(quotient, coordinates)
            saturated_mask = 0
            witness = None
            for gauge_vector in gauge_vectors:
                tail_bits = canonical_tail ^ gauge_vector
                dimensions = gf2_quadratic_top_test_dimensions(
                    minimal,
                    slots,
                    tail_bits,
                    ARROWS,
                )
                mask = sum(
                    (dimension != 0) << index
                    for index, dimension in enumerate(dimensions)
                )
                saturated_mask |= mask
                if mask and witness is None:
                    witness = {
                        "tail_bits": tail_bits,
                        "test_dimensions": list(dimensions),
                        "side_mask": mask,
                    }
            if witness is None:
                raise RuntimeError(
                    f"flag {flag_index}, class {coordinates} has no top-socle witness"
                )
            witness_by_coordinates[coordinates] = witness
            mask_distribution[saturated_mask] += 1
            global_masks[saturated_mask] += 1
            class_rows.append(
                {
                    "quotient_coordinates": coordinates,
                    "canonical_tail_bits": canonical_tail,
                    "saturated_side_mask": saturated_mask,
                    "witness": witness,
                }
            )

        filtered_orbits = stabilizer_rows[flag_index]["tail_orbits"]
        orbit_rows = []
        for orbit in filtered_orbits:
            missing = [
                coordinates
                for coordinates in orbit["constituent_quotient_coordinates"]
                if coordinates not in witness_by_coordinates
            ]
            if missing:
                raise RuntimeError("a true filtered orbit contains an unwitnessed class")
            orbit_rows.append(
                {
                    "tail_orbit_index": orbit["tail_orbit_index"],
                    "gauge_coset_orbit_size": orbit[
                        "gauge_coset_orbit_size"
                    ],
                    "all_constituents_witnessed": True,
                }
            )

        total_classes += class_count
        total_witnessed += len(class_rows)
        total_orbits += len(filtered_orbits)
        total_witnessed_orbits += len(orbit_rows)
        rows.append(
            {
                "flag_index": flag_index,
                "pbw_mod_gauge_dimension": len(quotient),
                "pbw_gauge_class_count": class_count,
                "witnessed_gauge_class_count": len(class_rows),
                "saturated_side_mask_distribution": dict(
                    sorted(mask_distribution.items())
                ),
                "true_filtered_orbit_count": len(filtered_orbits),
                "witnessed_true_filtered_orbit_count": len(orbit_rows),
                "classes": class_rows,
                "filtered_orbits": orbit_rows,
            }
        )

    if (
        total_classes,
        total_witnessed,
        total_orbits,
        total_witnessed_orbits,
    ) != (132, 132, 104, 104):
        raise RuntimeError("top-socle audit coverage counts changed")
    result = {
        "schema": "rank2-d31-profile-c-independent-top-socle-audit-v1",
        "status": "exact_complete_top_socle_closure",
        "field": "GF(2)",
        "scope": (
            "all 132 PBW-flat arrow-gauge classes over the 19 homogeneous "
            "flags, and all 104 true filtered stabilizer orbits"
        ),
        "criterion": (
            "a nonzero exact quadratic full-factor intersection gives a "
            "same-simple top-socle direct summand in a second syzygy over "
            "A or A^op, hence infinite projective dimension"
        ),
        "pbw_gauge_class_count": total_classes,
        "witnessed_pbw_gauge_class_count": total_witnessed,
        "true_filtered_orbit_count": total_orbits,
        "witnessed_true_filtered_orbit_count": total_witnessed_orbits,
        "saturated_side_mask_distribution": dict(sorted(global_masks.items())),
        "rows": rows,
        "elapsed_seconds": time.monotonic() - started,
        "program": str(Path(__file__).resolve().relative_to(ROOT)),
    }
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                key: result[key]
                for key in (
                    "status",
                    "pbw_gauge_class_count",
                    "witnessed_pbw_gauge_class_count",
                    "true_filtered_orbit_count",
                    "witnessed_true_filtered_orbit_count",
                    "saturated_side_mask_distribution",
                    "elapsed_seconds",
                )
            },
            indent=2,
            sort_keys=True,
        )
    )
    print(f"output: {args.output}")


if __name__ == "__main__":
    main()
