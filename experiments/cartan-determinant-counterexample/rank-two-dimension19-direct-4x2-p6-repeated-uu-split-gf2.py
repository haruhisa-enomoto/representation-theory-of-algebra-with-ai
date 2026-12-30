#!/usr/bin/env python3
"""Verify the coupled T-split on the all-equal repeated-pure P6 anchor."""

from __future__ import annotations

import argparse
import json
import resource
import sys
import time
from collections import Counter
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
    and (candidate / "lib/cartan_rank_two").is_dir()
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_actual_relation_kernel,
    gf2_apply_linear_map,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_complement_basis,
    gf2_filtered_tail_targets,
    gf2_full_left_factor_space,
    gf2_intersection_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_span,
    gf2_standard_basis,
    gf2_tensor_subspace,
)


ARROWS = (4, 2)
H1 = ((1, 2, 4, 8), (1, 2))
ZERO = ((), ())


def peak_rss_mib() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def deserialize_signature(serialized):
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in serialized
    )


def raw_t_split(minimal, slots, tail_bits: int) -> tuple[bool, int, int]:
    """Test the actual-tail-free relation T=k1 intersect (V tensor Z)."""

    k0 = gf2_actual_relation_kernel(
        minimal,
        slots,
        tail_bits,
        degree=2,
        start=0,
    )
    z_space = gf2_full_left_factor_space(
        gf2_span(k0),
        4,
        2,
    )
    k1 = gf2_actual_relation_kernel(
        minimal,
        slots,
        tail_bits,
        degree=2,
        start=1,
    )
    v_tensor_z = gf2_tensor_subspace(
        gf2_standard_basis(2),
        z_space,
        4,
    )
    t_actual = gf2_intersection_basis(k1, v_tensor_z)
    return bool(t_actual), len(z_space), len(t_actual)


def screen_row(p_row: dict, orbit_index: int) -> dict:
    started = time.monotonic()
    signature = deserialize_signature(p_row["tail"]["signature"])
    full_signature = (H1, *signature, ZERO)
    minimal = gf2_minimal_bipartite_relation_layers(full_signature, ARROWS)
    slots = gf2_bipartite_tail_slots(
        full_signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    if len(slots) != 11:
        raise RuntimeError("all-equal P6 raw tail dimension changed")
    gauge = gf2_bipartite_arrow_lift_gauge_basis(
        full_signature,
        ARROWS,
        slots,
    )
    quotient = gf2_complement_basis(
        gf2_standard_basis(len(slots)),
        gauge,
    )
    predicted_gauge = p_row["tail"]["gauge_rank"]
    if len(gauge) != predicted_gauge:
        raise RuntimeError(
            f"tensor gauge rank {predicted_gauge} != replay {len(gauge)}"
        )
    gauge_vectors = tuple(
        gf2_apply_linear_map(gauge, coordinates)
        for coordinates in range(1 << len(gauge))
    )

    # The cosets partition the complete 11-dimensional raw tail space, so
    # evaluate every raw assignment once and then saturate by gauge lookup.
    raw_tests = tuple(
        raw_t_split(minimal, slots, tail_bits)
        for tail_bits in range(1 << len(slots))
    )
    raw_distribution = Counter(
        (z_dimension, t_dimension, hit)
        for hit, z_dimension, t_dimension in raw_tests
    )
    canonical_hit_count = 0
    split_cosets = 0
    residuals = []
    split_witness_gauge_indices = Counter()
    for quotient_coordinates in range(1 << len(quotient)):
        canonical = gf2_apply_linear_map(quotient, quotient_coordinates)
        canonical_hit = raw_tests[canonical][0]
        canonical_hit_count += int(canonical_hit)
        witness_gauge = next(
            (
                gauge_index
                for gauge_index, gauge_vector in enumerate(gauge_vectors)
                if raw_tests[canonical ^ gauge_vector][0]
            ),
            None,
        )
        if witness_gauge is None:
            residuals.append(
                {
                    "gauge_coset_index": quotient_coordinates,
                    "canonical_tail_bits": canonical,
                }
            )
        else:
            split_cosets += 1
            split_witness_gauge_indices[witness_gauge] += 1
    if split_cosets + len(residuals) != 1 << len(quotient):
        raise RuntimeError("T split did not partition tail-gauge cosets")

    full_group_orbit_size = p_row["full_group_orbit_size"]
    raw_weight_per_coset = full_group_orbit_size * (1 << len(gauge))
    return {
        "homogeneous_orbit_index": orbit_index,
        "signature": p_row["tail"]["signature"],
        "full_group_orbit_size": full_group_orbit_size,
        "homogeneous_stabilizer_order": p_row["homogeneous_stabilizer_order"],
        "raw_tail_dimension": len(slots),
        "arrow_gauge_basis": list(gauge),
        "arrow_gauge_rank": len(gauge),
        "tail_quotient_basis": list(quotient),
        "tail_quotient_dimension": len(quotient),
        "tail_gauge_coset_count": 1 << len(quotient),
        "canonical_T_split_coset_count": canonical_hit_count,
        "gauge_saturated_T_split_coset_count": split_cosets,
        "gauge_saturated_T_residual_coset_count": len(residuals),
        "raw_weight_per_gauge_coset": raw_weight_per_coset,
        "gauge_saturated_T_split_raw_weight": (
            split_cosets * raw_weight_per_coset
        ),
        "gauge_saturated_T_residual_raw_weight": (
            len(residuals) * raw_weight_per_coset
        ),
        "raw_tail_T_distribution": {
            f"Z={key[0]},T_actual={key[1]},split={str(key[2]).lower()}": count
            for key, count in sorted(raw_distribution.items())
        },
        "split_witness_gauge_index_distribution": {
            str(key): count
            for key, count in sorted(split_witness_gauge_indices.items())
        },
        "residual_gauge_cosets": residuals,
        "elapsed_seconds": time.monotonic() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--homogeneous", type=Path, required=True)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    source_path = (
        args.homogeneous
        if args.homogeneous.is_absolute()
        else ROOT / args.homogeneous
    )
    source = json.loads(source_path.read_text(encoding="utf-8"))
    anchor = source["anchors"]
    if len(anchor) != 1 or anchor[0]["anchor_name"] != "uu":
        raise RuntimeError("input is not the exact all-equal anchor quotient")
    p_rows = [
        p_row
        for pair_row in anchor[0]["quadratic_pair_orbits"]
        for p_row in pair_row["p_orbits"]
    ]
    if len(p_rows) != 198:
        raise RuntimeError("expected 198 all-equal homogeneous representatives")
    if args.limit is not None:
        p_rows = p_rows[: args.limit]

    started = time.monotonic()
    rows = [
        screen_row(p_row, orbit_index)
        for orbit_index, p_row in enumerate(p_rows, start=1)
    ]
    category_by_dimensions = Counter()
    for row in rows:
        key = (
            row["arrow_gauge_rank"],
            row["tail_quotient_dimension"],
        )
        category_by_dimensions[
            (*key, "split")
        ] += row["gauge_saturated_T_split_coset_count"]
        category_by_dimensions[
            (*key, "residual")
        ] += row["gauge_saturated_T_residual_coset_count"]
    split_cosets = sum(
        row["gauge_saturated_T_split_coset_count"] for row in rows
    )
    residual_cosets = sum(
        row["gauge_saturated_T_residual_coset_count"] for row in rows
    )
    split_weight = sum(
        row["gauge_saturated_T_split_raw_weight"] for row in rows
    )
    residual_weight = sum(
        row["gauge_saturated_T_residual_raw_weight"] for row in rows
    )
    result = {
        "artifact": "direct-(4,2)-P6-repeated-pure-all-equal-coupled-T-split",
        "field": "GF(2)",
        "scope": (
            "all tail-gauge cosets on the exact all-equal a=u=ell "
            "homogeneous quotient"
        ),
        "module_side": "direct right modules",
        "homogeneous_source": str(source_path.relative_to(ROOT)),
        "homogeneous_orbit_count": len(rows),
        "complete": args.limit is None,
        "tail_gauge_coset_count": split_cosets + residual_cosets,
        "gauge_saturated_T_split_coset_count": split_cosets,
        "gauge_saturated_T_residual_coset_count": residual_cosets,
        "gauge_saturated_T_split_raw_weight": split_weight,
        "gauge_saturated_T_residual_raw_weight": residual_weight,
        "category_by_gauge_rank_tail_quotient_dimension": {
            f"gauge={key[0]},quotient={key[1]},{key[2]}": count
            for key, count in sorted(category_by_dimensions.items())
        },
        "rows": rows,
        "elapsed_seconds": time.monotonic() - started,
        "peak_rss_mib": peak_rss_mib(),
        "program": str(Path(__file__).relative_to(ROOT)),
    }
    output = args.output if args.output.is_absolute() else ROOT / args.output
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                key: result[key]
                for key in (
                    "homogeneous_orbit_count",
                    "complete",
                    "tail_gauge_coset_count",
                    "gauge_saturated_T_split_coset_count",
                    "gauge_saturated_T_residual_coset_count",
                    "gauge_saturated_T_split_raw_weight",
                    "gauge_saturated_T_residual_raw_weight",
                    "category_by_gauge_rank_tail_quotient_dimension",
                    "elapsed_seconds",
                    "peak_rss_mib",
                )
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
