#!/usr/bin/env python3
"""Record the complete same-parity multi-jump cover for D24 P30 over GF(2)."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import shlex
import sys
import time
from dataclasses import asdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
)
from lib.cartan_rank_two.d24_multitail import (  # noqa: E402
    ARROWS,
    GROUP_ORDER,
    all_same_parity_tail_slots,
    deserialize_signature,
    row_templates,
    serialize_signature,
    transform_signature,
)


LABEL = "D24-S04-(2,2)-P30"
LAYERS = (
    (2, 2),
    (2, 2),
    (2, 2),
    (2, 2),
    (2, 2),
    (0, 2),
)
EXPECTED_RAW_FLAGS = 349
EXPECTED_ORBITS = 29
EXPECTED_FULL_COVER = 978_944
EXPECTED_SLOT_DISTRIBUTION = {12: 15, 16: 14}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.perf_counter()
    source = json.loads(args.homogeneous.read_text())
    if len(source["profiles"]) != 1:
        raise RuntimeError("expected exactly one homogeneous profile")
    profile = source["profiles"][0]
    if (
        profile["label"] != LABEL
        or tuple(tuple(layer) for layer in profile["source_layers"]) != LAYERS
        or not profile["completed"]
        or int(profile["raw_homogeneous_flag_count"]) != EXPECTED_RAW_FLAGS
        or int(profile["arrow_change_orbit_count"]) != EXPECTED_ORBITS
    ):
        raise RuntimeError("homogeneous artifact has incompatible P30 scope")

    group = tuple(
        (tuple(g0), tuple(g1))
        for g0 in gf2_invertible_column_matrices(ARROWS[0])
        for g1 in gf2_invertible_column_matrices(ARROWS[1])
    )
    if len(group) != GROUP_ORDER:
        raise RuntimeError("GL(2,2)^2 order changed")

    rows = []
    for orbit_index, source_row in enumerate(
        profile["orbit_representatives"],
        start=1,
    ):
        nonzero_signature = deserialize_signature(source_row["signature"])
        stabilizer = tuple(
            (g0, g1)
            for g0, g1 in group
            if transform_signature(nonzero_signature, g0, g1)
            == nonzero_signature
        )
        orbit_size = GROUP_ORDER // len(stabilizer)
        if orbit_size * len(stabilizer) != GROUP_ORDER:
            raise RuntimeError("homogeneous orbit-stabilizer failed")

        signature = (*nonzero_signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        dimensions = [
            [len(layer[0]), len(layer[1])] for layer in minimal
        ]
        if dimensions != source_row["minimal_relation_dimensions"]:
            raise RuntimeError("stored minimal relation dimensions changed")
        slots = all_same_parity_tail_slots(signature, minimal)
        target_counts = collections.Counter(
            slot.target_degree for slot in slots
        )
        rows.append(
            {
                "homogeneous_orbit": orbit_index,
                "raw_flag_weight": orbit_size,
                "homogeneous_stabilizer_order": len(stabilizer),
                "signature": serialize_signature(nonzero_signature),
                "minimal_relation_dimensions": dimensions,
                "full_multi_jump": {
                    "tail_slot_count": len(slots),
                    "raw_tail_assignment_count": 1 << len(slots),
                    "tail_slot_count_by_target_degree": {
                        str(degree): count
                        for degree, count in sorted(target_counts.items())
                    },
                    "row_template_count_by_target_degree": {
                        str(degree): len(
                            row_templates(minimal, slots, degree)
                        )
                        for degree in range(4, 8)
                    },
                    "tail_slots": [asdict(slot) for slot in slots],
                },
            }
        )

    if len(rows) != EXPECTED_ORBITS:
        raise RuntimeError("homogeneous orbit count changed")
    if sum(row["raw_flag_weight"] for row in rows) != EXPECTED_RAW_FLAGS:
        raise RuntimeError("homogeneous orbit weights do not exhaust flags")
    slot_distribution = collections.Counter(
        row["full_multi_jump"]["tail_slot_count"] for row in rows
    )
    if dict(slot_distribution) != EXPECTED_SLOT_DISTRIBUTION:
        raise RuntimeError("complete tail-slot distribution changed")
    full_cover = sum(
        row["full_multi_jump"]["raw_tail_assignment_count"] for row in rows
    )
    if full_cover != EXPECTED_FULL_COVER:
        raise RuntimeError("complete P30 multi-jump cover changed")

    output = {
        "schema": "rank-two-dimension24-p30-gf2-capacity-v1",
        "status": "verified-computationally",
        "scope": (
            "all exact homogeneous arrow-change orbits of P30 and every "
            "same-parity multi-jump tail capacity"
        ),
        "label": LABEL,
        "field": "GF(2)",
        "layers": [list(layer) for layer in LAYERS],
        "source": str(args.homogeneous),
        "homogeneous": {
            "raw_flag_count": EXPECTED_RAW_FLAGS,
            "arrow_change_group_order": GROUP_ORDER,
            "orbit_count": len(rows),
            "orbit_size_distribution": dict(
                sorted(
                    collections.Counter(
                        row["raw_flag_weight"] for row in rows
                    ).items()
                )
            ),
        },
        "complete_same_parity_cover_count": full_cover,
        "orbits": rows,
        "software": {"python": platform.python_version()},
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "homogeneous": output["homogeneous"],
                "complete_same_parity_cover_count": full_cover,
                "full_slot_distribution": dict(
                    sorted(slot_distribution.items())
                ),
                "seconds": output["seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
