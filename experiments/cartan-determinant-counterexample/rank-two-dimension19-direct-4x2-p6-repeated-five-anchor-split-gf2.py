#!/usr/bin/env python3
"""Verify the corrected P6 split over five independent anchor types."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_actual_relation_kernel,
    gf2_apply_linear_map,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_complement_basis,
    gf2_full_left_factor_space,
    gf2_intersection_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_span,
    gf2_standard_basis,
    gf2_tensor_subspace,
)


ARROWS = (4, 2)
H1 = (gf2_standard_basis(4), gf2_standard_basis(2))
V_BASIS = gf2_standard_basis(2)
ZERO = ((), ())


def deserialize_signature(serialized):
    return tuple((tuple(layer[0]), tuple(layer[1])) for layer in serialized)


def split_data(minimal, slots, tail_bits: int) -> tuple[int, int]:
    actual_start0 = gf2_actual_relation_kernel(
        minimal,
        slots,
        tail_bits,
        degree=2,
        start=0,
    )
    z_space = gf2_full_left_factor_space(
        gf2_span(actual_start0),
        4,
        2,
    )
    t_space = gf2_intersection_basis(
        minimal[1][1],
        gf2_tensor_subspace(V_BASIS, z_space, 4),
    )
    return len(z_space), len(t_space)


def screen_signature(serialized, orbit_index: int) -> dict:
    signature = deserialize_signature(serialized)
    full_signature = (H1, *signature, ZERO)
    minimal = gf2_minimal_bipartite_relation_layers(full_signature, ARROWS)
    slots = gf2_bipartite_tail_slots(
        full_signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    gauge = gf2_bipartite_arrow_lift_gauge_basis(
        full_signature,
        ARROWS,
        slots,
    )
    quotient = gf2_complement_basis(gf2_standard_basis(len(slots)), gauge)
    gauge_vectors = tuple(
        gf2_apply_linear_map(gauge, coordinates)
        for coordinates in range(1 << len(gauge))
    )
    start0_tail_mask = sum(
        1 << index
        for index, slot in enumerate(slots)
        if slot.degree == 2 and slot.start == 0
    )
    start0_tail_values = {
        tail_bits & start0_tail_mask
        for tail_bits in range(1 << len(slots))
    }
    raw_cache = {
        tail_bits: split_data(minimal, slots, tail_bits)
        for tail_bits in start0_tail_values
    }
    split_count = 0
    canonical_split_count = 0
    distribution: Counter[str] = Counter()
    residuals = []
    for quotient_coordinates in range(1 << len(quotient)):
        canonical = gf2_apply_linear_map(quotient, quotient_coordinates)
        canonical_z, canonical_t = raw_cache[canonical & start0_tail_mask]
        canonical_split_count += int(canonical_t != 0)
        hit = None
        for gauge_index, gauge_vector in enumerate(gauge_vectors):
            z_dimension, t_dimension = raw_cache[
                (canonical ^ gauge_vector) & start0_tail_mask
            ]
            if t_dimension:
                hit = (gauge_index, z_dimension, t_dimension)
                break
        if hit is None:
            residuals.append(
                {
                    "gauge_coset_index": quotient_coordinates,
                    "canonical_tail_bits": canonical,
                    "canonical_Z_dimension": canonical_z,
                    "canonical_T_dimension": canonical_t,
                }
            )
            continue
        split_count += 1
        gauge_index, z_dimension, t_dimension = hit
        distribution[
            f"first_gauge={gauge_index},Z={z_dimension},T={t_dimension}"
        ] += 1
    return {
        "homogeneous_orbit_index": orbit_index,
        "signature": serialized,
        "gauge_rank": len(gauge),
        "tail_quotient_dimension": len(quotient),
        "tail_gauge_coset_count": 1 << len(quotient),
        "canonical_representative_split_count": canonical_split_count,
        "theory_split_coset_count": split_count,
        "theory_residual_coset_count": len(residuals),
        "first_split_distribution": dict(sorted(distribution.items())),
        "residual_gauge_cosets": residuals,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    source_path = (
        args.homogeneous
        if args.homogeneous.is_absolute()
        else ROOT / args.homogeneous
    ).resolve()
    output = (
        args.output
        if args.output.is_absolute()
        else ROOT / args.output
    )
    source = json.loads(source_path.read_text(encoding="utf-8"))
    anchor_results = []
    for anchor in source["anchors"]:
        representatives = [
            p_row["tail"]["signature"]
            for pair_row in anchor["quadratic_pair_orbits"]
            for p_row in pair_row["p_orbits"]
        ]
        rows = [
            screen_signature(signature, index)
            for index, signature in enumerate(representatives, start=1)
        ]
        anchor_results.append(
            {
                "anchor_name": anchor["anchor_name"],
                "description": anchor["description"],
                "homogeneous_orbit_count": len(rows),
                "tail_gauge_coset_count": sum(
                    row["tail_gauge_coset_count"] for row in rows
                ),
                "canonical_representative_split_count": sum(
                    row["canonical_representative_split_count"]
                    for row in rows
                ),
                "theory_split_coset_count": sum(
                    row["theory_split_coset_count"] for row in rows
                ),
                "theory_residual_coset_count": sum(
                    row["theory_residual_coset_count"] for row in rows
                ),
                "rows": rows,
            }
        )
    result = {
        "artifact": "direct-(4,2) P6 five-anchor corrected-split saturation",
        "field": "GF(2)",
        "scope": (
            "all 387 normalized-anchor homogeneous representatives and every "
            "one of their 28,480 tail-gauge cosets"
        ),
        "anchors": anchor_results,
        "aggregate": {
            "homogeneous_orbit_count": sum(
                row["homogeneous_orbit_count"] for row in anchor_results
            ),
            "tail_gauge_coset_count": sum(
                row["tail_gauge_coset_count"] for row in anchor_results
            ),
            "canonical_representative_split_count": sum(
                row["canonical_representative_split_count"]
                for row in anchor_results
            ),
            "theory_split_coset_count": sum(
                row["theory_split_coset_count"] for row in anchor_results
            ),
            "theory_residual_coset_count": sum(
                row["theory_residual_coset_count"] for row in anchor_results
            ),
        },
        "homogeneous_source": str(source_path.relative_to(ROOT)),
        "program": str(Path(__file__).relative_to(ROOT)),
    }
    if result["aggregate"]["homogeneous_orbit_count"] != 387:
        raise RuntimeError("five-anchor homogeneous scope changed")
    if result["aggregate"]["tail_gauge_coset_count"] != 28_480:
        raise RuntimeError("five-anchor tail-gauge scope changed")
    for closed_anchor in ("NNsame", "span2"):
        row = next(
            item for item in anchor_results if item["anchor_name"] == closed_anchor
        )
        if row["theory_residual_coset_count"]:
            raise RuntimeError(f"{closed_anchor} theory split was not complete")
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "anchors": [
                    {
                        key: row[key]
                        for key in (
                            "anchor_name",
                            "tail_gauge_coset_count",
                            "canonical_representative_split_count",
                            "theory_split_coset_count",
                            "theory_residual_coset_count",
                        )
                    }
                    for row in anchor_results
                ],
                "aggregate": result["aggregate"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
