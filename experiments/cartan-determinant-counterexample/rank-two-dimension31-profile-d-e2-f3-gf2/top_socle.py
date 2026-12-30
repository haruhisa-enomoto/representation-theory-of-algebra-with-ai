#!/usr/bin/env python3
"""Gauge-saturated quadratic top-socle screen on a profile-D e2/f3 box."""

from __future__ import annotations

import argparse
import collections
import json
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_complement_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_quadratic_top_test_dimensions,
    gf2_span,
    gf2_standard_basis,
    gf2_tensor_subspace,
)


CONTEXT = GF2BipartiteCubicLineContext((2, 4))
ARROWS = (2, 4)
X = gf2_standard_basis(2)
A = (1,)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--flags",
        type=Path,
        required=True,
    )
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
    )
    return parser.parse_args()


def signature(q: int, row: dict[str, object]):
    e_space = tuple(int(value) for value in row["e_space"])
    f_space = tuple(int(value) for value in row["f_space"])
    p_space = tuple(int(value) for value in row["p_space"])
    w0 = gf2_tensor_subspace(A, (q,), 32)
    return (
        CONTEXT.h1,
        (e_space, f_space),
        (p_space, (q,)),
        (w0, gf2_tensor_subspace((q,), X, 2)),
        (gf2_tensor_subspace(w0, X, 2), ()),
    )


def side_mask(dimensions: tuple[int, int, int, int]) -> int:
    return sum(
        (dimension != 0) << index
        for index, dimension in enumerate(dimensions)
    )


def main() -> None:
    args = parse_args()
    started = time.perf_counter()
    source = json.loads(args.flags.read_text())
    rows = []
    total_classes = 0
    top_classes = 0
    residual_classes = 0
    total_representatives = 0
    top_representatives = 0
    side_masks: collections.Counter[int] = collections.Counter()
    maximum_dimensions = [0, 0, 0, 0]

    flag_index = 0
    for cubic_row in source["rows"]:
        q = int(cubic_row["q"])
        for flag_row in cubic_row["representatives"]:
            flag_index += 1
            sig = signature(q, flag_row)
            minimal = gf2_minimal_bipartite_relation_layers(
                sig[:3],
                ARROWS,
            )
            slots = gf2_bipartite_tail_slots(sig, minimal, ARROWS)
            gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
                sig,
                ARROWS,
                slots,
            )
            complement = gf2_complement_basis(
                gf2_standard_basis(len(slots)),
                gauge_basis,
            )
            classes = tuple(sorted(gf2_span(complement)))
            gauge = tuple(sorted(gf2_span(gauge_basis)))
            class_masks: collections.Counter[int] = collections.Counter()
            class_top = 0
            raw_top = 0
            residual_witnesses = []
            for representative in classes:
                union_mask = 0
                found = False
                for arrow_lift in gauge:
                    tail = representative ^ arrow_lift
                    dimensions = gf2_quadratic_top_test_dimensions(
                        minimal,
                        slots,
                        tail,
                        ARROWS,
                    )
                    total_representatives += 1
                    if any(dimensions):
                        found = True
                        raw_top += 1
                        top_representatives += 1
                        union_mask |= side_mask(dimensions)
                        for index, dimension in enumerate(dimensions):
                            maximum_dimensions[index] = max(
                                maximum_dimensions[index],
                                dimension,
                            )
                if found:
                    class_top += 1
                    top_classes += 1
                    side_masks[union_mask] += 1
                    class_masks[union_mask] += 1
                else:
                    residual_classes += 1
                    residual_witnesses.append(representative)
            total_classes += len(classes)
            rows.append(
                {
                    "flag_index": flag_index,
                    "q": q,
                    "tail_slots": len(slots),
                    "arrow_lift_gauge_rank": len(gauge_basis),
                    "tail_gauge_classes": len(classes),
                    "top_socle_classes": class_top,
                    "residual_classes": len(residual_witnesses),
                    "top_socle_arrow_lift_representatives": raw_top,
                    "top_side_mask_distribution": {
                        str(mask): count
                        for mask, count in sorted(class_masks.items())
                    },
                    "residual_class_representatives": residual_witnesses,
                }
            )

    if flag_index != source["scope"]["homogeneous_flag_orbits"]:
        raise RuntimeError("homogeneous flag count changed")
    if total_classes != source["scope"]["tail_gauge_classes_upper"]:
        raise RuntimeError("tail gauge class count changed")
    source_schema = str(source["schema"])
    if not source_schema.endswith("-homogeneous-v1"):
        raise RuntimeError("homogeneous input has an incompatible schema")
    result = {
        "schema": (
            source_schema.removesuffix("-homogeneous-v1") + "-top-socle-v1"
        ),
        "status": "verified-computationally",
        "invariant_stratum": source["invariant_stratum"],
        "input": args.flags.name,
        "scope": source["scope"],
        "counts": {
            "homogeneous_flag_orbits": flag_index,
            "tail_gauge_classes": total_classes,
            "top_socle_classes": top_classes,
            "residual_classes": residual_classes,
            "arrow_lift_representatives": total_representatives,
            "top_socle_arrow_lift_representatives": top_representatives,
            "top_side_mask_distribution": {
                str(mask): count
                for mask, count in sorted(side_masks.items())
            },
            "maximum_top_test_dimensions": maximum_dimensions,
        },
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["counts"], indent=2))
    print(json.dumps({"runtime_seconds": result["runtime_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
