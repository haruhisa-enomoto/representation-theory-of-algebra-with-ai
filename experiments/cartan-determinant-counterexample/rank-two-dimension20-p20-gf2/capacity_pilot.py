#!/usr/bin/env python3
"""Exact tail/gauge capacity pilot for all 680 homogeneous P20 orbits."""

from __future__ import annotations

import json
import sys
import time
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_minimal_bipartite_relation_layers,
)


ARROWS = (3, 2)
DATA = ROOT / "data/cartan-determinant-counterexample"
SOURCE = DATA / "rank-two-dimension20-p20-gf2-homogeneous.json"
OUTPUT = DATA / "rank-two-dimension20-p20-gf2-capacity.json"


def deserialize_signature(serialized):
    return tuple(
        (
            tuple(int(value) for value in layer["h0_basis"]),
            tuple(int(value) for value in layer["h1_basis"]),
        )
        for layer in serialized
    )


def relation_dimensions(minimal):
    return tuple(
        (len(layer[0]), len(layer[1]))
        for layer in minimal
    )


def main():
    started = time.monotonic()
    source = json.loads(SOURCE.read_text())
    representatives = source["terminal_representatives"]
    if (
        source["terminal_orbit_count"] != 680
        or source["terminal_raw_flag_count"] != 218_673
        or len(representatives) != 680
    ):
        raise RuntimeError("homogeneous P20 source changed")

    rows = []
    tail_distribution = Counter()
    gauge_distribution = Counter()
    quotient_distribution = Counter()
    relation_distribution = Counter()
    raw_tail_total = 0
    gauge_cover_total = 0
    raw_flag_weighted_tail_total = 0
    for orbit_index, representative in enumerate(representatives, start=1):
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
        tail_dimension = len(slots)
        gauge_rank = len(gauge_basis)
        quotient_dimension = tail_dimension - gauge_rank
        if quotient_dimension < 0:
            raise RuntimeError("gauge rank exceeds tail dimension")
        raw_tails = 1 << tail_dimension
        gauge_cosets = 1 << quotient_dimension
        raw_tail_total += raw_tails
        gauge_cover_total += gauge_cosets
        raw_flag_weighted_tail_total += (
            representative["orbit_size"] * raw_tails
        )
        tail_distribution[tail_dimension] += 1
        gauge_distribution[(tail_dimension, gauge_rank)] += 1
        quotient_distribution[quotient_dimension] += 1
        dimensions = relation_dimensions(minimal)
        relation_distribution[dimensions] += 1
        rows.append(
            {
                "homogeneous_orbit": orbit_index,
                "homogeneous_stabilizer_order": representative[
                    "stabilizer_order"
                ],
                "homogeneous_orbit_size": representative["orbit_size"],
                "minimal_relation_dimensions": [
                    list(layer) for layer in dimensions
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
                "raw_tail_assignments": raw_tails,
                "gauge_cover_cosets": gauge_cosets,
            }
        )

    output = {
        "schema": "rank2-d20-p20-gf2-capacity-v1",
        "status": "verified-computationally",
        "scope": (
            "exact minimal-relation, filtered-tail, and cubic-arrow-gauge "
            "capacities for all 680 homogeneous P20 orbits"
        ),
        "source": str(SOURCE.relative_to(ROOT)),
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": list(ARROWS),
            "profile_layers_through_degree_6": [
                [3, 2],
                [2, 3],
                [2, 2],
                [1, 2],
                [0, 1],
                [0, 0],
            ],
            "tail_coordinates": (
                "minimal relations in degrees 2,3 into the associated-"
                "graded quotient layer two degrees higher"
            ),
            "gauge": "all cubic arrow lifts modulo the graded quotient",
        },
        "counts": {
            "raw_homogeneous_flags": 218_673,
            "homogeneous_orbits": 680,
            "tail_dimension_distribution": {
                str(key): value
                for key, value in sorted(tail_distribution.items())
            },
            "tail_and_gauge_rank_distribution": {
                f"tail={tail},gauge={gauge}": value
                for (tail, gauge), value in sorted(gauge_distribution.items())
            },
            "gauge_quotient_dimension_distribution": {
                str(key): value
                for key, value in sorted(quotient_distribution.items())
            },
            "minimal_relation_dimension_type_count": len(relation_distribution),
            "representative_raw_tail_assignments": raw_tail_total,
            "gauge_cover_cosets_upper_bound": gauge_cover_total,
            "full_raw_flag_tail_assignments": raw_flag_weighted_tail_total,
        },
        "minimal_relation_dimension_types": [
            {
                "dimensions": [list(layer) for layer in dimensions],
                "homogeneous_orbit_count": count,
            }
            for dimensions, count in sorted(relation_distribution.items())
        ],
        "rows": rows,
        "seconds": time.monotonic() - started,
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension20-p20-gf2/capacity_pilot.py"
        ),
        "path_space_dimensions": {
            str(degree): [
                len(bipartite_words(ARROWS, 0, degree)),
                len(bipartite_words(ARROWS, 1, degree)),
            ]
            for degree in range(1, 7)
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print(f"wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
