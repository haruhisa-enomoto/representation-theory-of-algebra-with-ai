#!/usr/bin/env python3
"""Exact homogeneous stabilizer and filtered-capacity audit for D21 P9."""

from __future__ import annotations

import json
import sys
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_tensor_endomorphism_columns,
)


ARROWS = (2, 2)
SOURCE = (
    ROOT
    / "data/cartan-determinant-counterexample"
    / "rank-two-dimension21-gldim5-gf2-homogeneous-flags.json"
)
HERE = Path(__file__).resolve().parent
OUTPUT = (
    ROOT
    / "data/cartan-determinant-counterexample"
    / "rank-two-dimension21-p9-gf2-capacity.json"
)
TARGET_LABEL = "D21-direct-(2,2)-P9"


def deserialize_signature(serialized):
    return tuple(
        (
            tuple(int(value) for value in layer["h0_basis"]),
            tuple(int(value) for value in layer["h1_basis"]),
        )
        for layer in serialized
    )


def tensor_columns(*factors):
    answer = tuple(factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


@lru_cache(maxsize=None)
def action_columns(g0, g1, start, degree):
    factors = []
    vertex = start
    for _ in range(degree):
        factors.append(g0 if vertex == 0 else g1)
        vertex = 1 - vertex
    return tensor_columns(*factors)


def transform_signature(signature, g0, g1):
    return tuple(
        (
            gf2_image_basis(
                action_columns(g0, g1, 0, degree),
                layer[0],
            ),
            gf2_image_basis(
                action_columns(g0, g1, 1, degree),
                layer[1],
            ),
        )
        for degree, layer in enumerate(signature, start=1)
    )


def main():
    started = time.monotonic()
    source = json.loads(SOURCE.read_text())
    profile = next(
        row for row in source["profiles"] if row["label"] == TARGET_LABEL
    )
    if (
        profile["raw_homogeneous_flag_count"] != 3_321
        or profile["arrow_change_orbit_count"] != 123
        or profile["layers"]
        != [[2, 2], [2, 3], [3, 3], [0, 4], [0, 0], [0, 0], [0, 0]]
    ):
        raise RuntimeError("upstream D21 P9 homogeneous source changed")

    group = tuple(
        (g0, g1)
        for g0 in gf2_invertible_column_matrices(2)
        for g1 in gf2_invertible_column_matrices(2)
    )
    if len(group) != 36:
        raise RuntimeError("GL(2,2)^2 order changed")

    rows = []
    stabilizers = Counter()
    orbit_sizes = Counter()
    tail_dimensions = Counter()
    gauge_pairs = Counter()
    quotient_dimensions = Counter()
    relation_types = Counter()
    for orbit_index, serialized in enumerate(
        profile["orbit_representatives"],
        start=1,
    ):
        nonzero_signature = deserialize_signature(serialized)
        stabilizer = tuple(
            (g0, g1)
            for g0, g1 in group
            if transform_signature(nonzero_signature, g0, g1)
            == nonzero_signature
        )
        orbit_size = len(group) // len(stabilizer)
        if orbit_size * len(stabilizer) != 36:
            raise RuntimeError("homogeneous orbit-stabilizer check failed")

        signature = (*nonzero_signature, ((), ()))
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
        relation_dimensions = tuple(
            (len(layer[0]), len(layer[1])) for layer in minimal
        )
        tail_dimension = len(slots)
        gauge_rank = len(gauge_basis)
        quotient_dimension = tail_dimension - gauge_rank
        if quotient_dimension < 0:
            raise RuntimeError("gauge rank exceeds the tail dimension")
        stabilizers[len(stabilizer)] += 1
        orbit_sizes[orbit_size] += 1
        tail_dimensions[tail_dimension] += 1
        gauge_pairs[(tail_dimension, gauge_rank)] += 1
        quotient_dimensions[quotient_dimension] += 1
        relation_types[relation_dimensions] += 1
        rows.append(
            {
                "homogeneous_orbit": orbit_index,
                "homogeneous_stabilizer_size": len(stabilizer),
                "homogeneous_orbit_size": orbit_size,
                "minimal_relation_dimensions": [
                    list(layer) for layer in relation_dimensions
                ],
                "tail_dimension": tail_dimension,
                "tail_degree_pair_distribution": dict(
                    sorted(
                        Counter(
                            f"{slot.degree}->{slot.target_degree}"
                            for slot in slots
                        ).items()
                    )
                ),
                "gauge_rank": gauge_rank,
                "gauge_quotient_dimension": quotient_dimension,
                "raw_tail_assignments": 1 << tail_dimension,
                "gauge_cover_cosets": 1 << quotient_dimension,
            }
        )

    if sum(row["homogeneous_orbit_size"] for row in rows) != 3_321:
        raise RuntimeError("the 123 orbit sizes do not recover 3321 flags")
    output = {
        "schema": "rank-two-dimension21-p9-gf2-capacity-v1",
        "status": "verified-computationally",
        "scope": (
            "exact stabilizers, minimal relations, filtered tails, and "
            "cubic-arrow gauges for all 123 homogeneous P9 representatives"
        ),
        "source": str(SOURCE.relative_to(ROOT)),
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": list(ARROWS),
            "profile_layers_through_degree_5": [
                [2, 2],
                [2, 3],
                [3, 3],
                [0, 4],
                [0, 0],
            ],
            "tail_coordinates": (
                "minimal relations in degrees 2 and 3 into the associated-"
                "graded quotient layer two degrees higher"
            ),
            "gauge": "all cubic arrow lifts modulo the graded quotient",
        },
        "counts": {
            "raw_homogeneous_flags": 3_321,
            "homogeneous_orbits": len(rows),
            "homogeneous_stabilizer_size_distribution": {
                str(key): value for key, value in sorted(stabilizers.items())
            },
            "homogeneous_orbit_size_distribution": {
                str(key): value for key, value in sorted(orbit_sizes.items())
            },
            "tail_dimension_distribution": {
                str(key): value for key, value in sorted(tail_dimensions.items())
            },
            "tail_and_gauge_rank_distribution": {
                f"tail={tail},gauge={gauge}": value
                for (tail, gauge), value in sorted(gauge_pairs.items())
            },
            "gauge_quotient_dimension_distribution": {
                str(key): value
                for key, value in sorted(quotient_dimensions.items())
            },
            "minimal_relation_dimension_type_count": len(relation_types),
            "representative_raw_tail_assignments": sum(
                row["raw_tail_assignments"] for row in rows
            ),
            "gauge_cover_cosets_upper_bound": sum(
                row["gauge_cover_cosets"] for row in rows
            ),
            "full_raw_flag_tail_assignments": sum(
                row["homogeneous_orbit_size"] * row["raw_tail_assignments"]
                for row in rows
            ),
        },
        "minimal_relation_dimension_types": [
            {
                "dimensions": [list(layer) for layer in dimensions],
                "homogeneous_orbit_count": count,
            }
            for dimensions, count in sorted(relation_types.items())
        ],
        "rows": rows,
        "seconds": time.monotonic() - started,
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension21-p9-gf2/capacity.py"
        ),
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print(f"wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
