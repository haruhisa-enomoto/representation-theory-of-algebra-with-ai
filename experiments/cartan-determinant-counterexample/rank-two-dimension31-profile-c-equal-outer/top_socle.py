#!/usr/bin/env python3
"""Exact arrow-gauge-saturated top-socle audit for the equal-outer box."""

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


def deserialize_signature(row):
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in row["signature"]
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--flatness", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()
    homogeneous = json.loads(args.homogeneous.read_text(encoding="utf-8"))
    flatness = json.loads(args.flatness.read_text(encoding="utf-8"))
    flags = {
        int(row["flag_index"]): row
        for row in homogeneous["homogeneous_flags"]
    }

    rows = []
    total_classes = 0
    total_witnessed = 0
    global_masks = collections.Counter()
    global_raw_masks = collections.Counter()
    for flat_row in flatness["rows"]:
        flag_index = int(flat_row["flag_index"])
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
        if gauge != tuple(flat_row["gauge_basis"]):
            raise RuntimeError("reconstructed arrow gauge changed")
        quotient = tuple(flat_row["admissible_mod_gauge_basis"])
        gauge_vectors = tuple(gf2_span(gauge))
        class_count = 1 << len(quotient)
        class_rows = []
        mask_distribution = collections.Counter()
        raw_mask_distribution = collections.Counter()
        residual_coordinates = []
        for coordinates in range(class_count):
            canonical_tail = gf2_apply_linear_map(quotient, coordinates)
            saturated_mask = 0
            witness = None
            raw_witness_count = 0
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
                raw_mask_distribution[mask] += 1
                global_raw_masks[mask] += 1
                saturated_mask |= mask
                if mask:
                    raw_witness_count += 1
                    if witness is None:
                        witness = {
                            "tail_bits": tail_bits,
                            "test_dimensions": list(dimensions),
                            "side_mask": mask,
                        }
            mask_distribution[saturated_mask] += 1
            global_masks[saturated_mask] += 1
            if witness is None:
                residual_coordinates.append(coordinates)
            else:
                total_witnessed += 1
            class_rows.append(
                {
                    "quotient_coordinates": coordinates,
                    "canonical_tail_bits": canonical_tail,
                    "saturated_side_mask": saturated_mask,
                    "gauge_lifts_with_witness": raw_witness_count,
                    "witness": witness,
                }
            )
        total_classes += class_count
        rows.append(
            {
                "flag_index": flag_index,
                "flat_mod_gauge_dimension": len(quotient),
                "flat_gauge_class_count": class_count,
                "witnessed_gauge_class_count": class_count
                - len(residual_coordinates),
                "residual_gauge_class_count": len(residual_coordinates),
                "residual_quotient_coordinates": residual_coordinates,
                "saturated_side_mask_distribution": dict(
                    sorted(mask_distribution.items())
                ),
                "raw_arrow_lift_side_mask_distribution": dict(
                    sorted(raw_mask_distribution.items())
                ),
                "classes": class_rows,
            }
        )

    result = {
        "schema": "rank2-d31-profile-c-equal-top-socle-v1",
        "status": (
            "exact_complete_top_socle_closure"
            if total_witnessed == total_classes
            else "exact_residual"
        ),
        "scope": (
            "all PBW-flat arrow-gauge classes over all true homogeneous "
            "flags in the D31 profile-C equal-outer GF(2) box"
        ),
        "criterion": (
            "a nonzero exact quadratic full-factor intersection gives a "
            "same-simple top-socle direct summand in a second syzygy over "
            "A or A^op"
        ),
        "homogeneous_flag_count": len(rows),
        "flat_gauge_class_count": total_classes,
        "witnessed_flat_gauge_class_count": total_witnessed,
        "residual_flat_gauge_class_count": total_classes - total_witnessed,
        "saturated_side_mask_distribution": dict(sorted(global_masks.items())),
        "raw_arrow_lift_side_mask_distribution": dict(
            sorted(global_raw_masks.items())
        ),
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
    }
    if (
        result["homogeneous_flag_count"] != 174
        or result["flat_gauge_class_count"] != 4_487
        or result["witnessed_flat_gauge_class_count"] != 4_466
        or result["residual_flat_gauge_class_count"] != 21
        or result["saturated_side_mask_distribution"]
        != {0: 21, 8: 2_226, 9: 2_240}
    ):
        raise RuntimeError("the exact equal-outer top-socle census changed")
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                key: result[key]
                for key in (
                    "status",
                    "homogeneous_flag_count",
                    "flat_gauge_class_count",
                    "witnessed_flat_gauge_class_count",
                    "residual_flat_gauge_class_count",
                    "saturated_side_mask_distribution",
                    "raw_arrow_lift_side_mask_distribution",
                    "runtime_seconds",
                )
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
