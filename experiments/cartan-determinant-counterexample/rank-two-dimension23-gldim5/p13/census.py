#!/usr/bin/env python3
"""Structural and QPA census of the two exact D23 P13 GF(2) classes."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import shlex
import sys
import time
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_filtered_bipartite_qpa_quotient,
    gf2_filtered_relation_components,
    gf2_minimal_bipartite_relation_layers,
    gf2_span,
)
from lib.syzygy_cycles_qpa import (  # noqa: E402
    bounded_simple_syzygy_screen,
    find_syzygy_summand_cycle,
)


ARROWS = (5, 1)
ARROW_NAMES = (("a", "b", "c", "d", "e"), ("f",))
TARGET_DIMENSION = 23
TARGET_QPA_CARTAN = ((3, 11), (2, 7))
TARGET_REPOSITORY_CARTAN = ((3, 2), (11, 7))
TARGET_LOEWY_LENGTH = 5
EXPECTED_HOMOGENEOUS_ORBITS = 2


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
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.monotonic()
    source = json.loads(args.homogeneous.read_text())
    representatives = source["terminal_representatives"]
    if (
        source["terminal_homogeneous_orbit_count"]
        != EXPECTED_HOMOGENEOUS_ORBITS
        or len(representatives) != EXPECTED_HOMOGENEOUS_ORBITS
    ):
        raise RuntimeError("the P13 homogeneous scope changed")

    rows = []
    cycle_counts = collections.Counter()
    recurrence_counts = collections.Counter()
    for orbit_index, representative in enumerate(
        representatives,
        start=1,
    ):
        signature = (
            *deserialize_signature(representative["signature"]),
            ((), ()),
        )
        minimal = gf2_minimal_bipartite_relation_layers(
            signature,
            ARROWS,
        )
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
        if (
            len(slots) != representative["tail_slot_dimension"] == 6
            or len(gauge)
            != representative["cubic_arrow_gauge_dimension"]
            == 6
            or len(gf2_span(gauge)) != 1 << len(slots)
        ):
            raise RuntimeError("a P13 tail gauge reconstruction changed")

        quotient = gf2_filtered_bipartite_qpa_quotient(
            minimal,
            slots,
            0,
            ARROWS,
            names_by_start=ARROW_NAMES,
        )
        dimension = quotient.dimension()
        if dimension is None:
            raise RuntimeError("QPA did not certify finite dimension")
        algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
        qpa_cartan = tuple(
            tuple(int(value) for value in row)
            for row in algebra.cartan_matrix()
        )
        repository_cartan = tuple(
            tuple(qpa_cartan[column][row] for column in range(2))
            for row in range(2)
        )
        structure = {
            "dimension": int(dimension),
            "is_admissible": bool(quotient.is_admissible),
            "loewy_length": int(quotient.loewy_length),
            "qpa_row_projective_cartan": [
                list(row) for row in qpa_cartan
            ],
            "repository_cartan": [
                list(row) for row in repository_cartan
            ],
        }
        if (
            structure["dimension"] != TARGET_DIMENSION
            or not structure["is_admissible"]
            or structure["loewy_length"] != TARGET_LOEWY_LENGTH
            or qpa_cartan != TARGET_QPA_CARTAN
            or repository_cartan != TARGET_REPOSITORY_CARTAN
        ):
            raise RuntimeError(f"unexpected P13 QPA structure: {structure}")

        cycle = find_syzygy_summand_cycle(
            algebra,
            max_nodes=128,
            max_expansions=128,
        ).to_dict()
        bounded = bounded_simple_syzygy_screen(
            algebra,
            max_depth=6,
            source_dimension_cap=100_000,
            target_dimension_cap=100_000,
        )
        cycle_counts[cycle["status"]] += 1
        recurrence_counts[bounded["status"]] += 1
        closure = (
            "infinite_projective_dimension_cycle"
            if cycle["status"] == "cycle_certified"
            else "infinite_projective_dimension_recurrence"
            if bounded["status"] == "recurrence_certified"
            else "path_length_graded_structural"
        )
        rows.append(
            {
                "homogeneous_orbit": orbit_index,
                "quadratic_intersection_dimension": representative[
                    "quadratic_intersection_dimension"
                ],
                "homogeneous_orbit_size": representative[
                    "homogeneous_orbit_size"
                ],
                "homogeneous_stabilizer_order": representative[
                    "stabilizer_order"
                ],
                "tail_dimension": len(slots),
                "gauge_rank": len(gauge),
                "tail_gauge_classes": 1,
                "canonical_tail": 0,
                "structural_category": "path_length_graded",
                "relation_components": [
                    [list(component) for component in relation]
                    for relation in gf2_filtered_relation_components(
                        minimal,
                        slots,
                        0,
                    )
                ],
                "structure": structure,
                "syzygy_summand_cycle": cycle,
                "bounded_simple_syzygy_screen_depth_6": bounded,
                "closure": closure,
            }
        )

    remaining = sum(
        row["closure"] == "path_length_graded_structural"
        and row["structural_category"] != "path_length_graded"
        for row in rows
    )
    output = {
        "schema": "rank-two-dimension23-p13-gf2-census-v1",
        "status": "verified-computationally",
        "outcome": "exact_complete_gf2_p13_exclusion_for_gldim_at_most_5",
        "scope": (
            "both exact P13 homogeneous GL(5,2) orbits and their complete "
            "one-class tail-gauge quotients"
        ),
        "source": str(args.homogeneous),
        "software": {
            "python": platform.python_version(),
            "qpa_python_binding": str(Path(qpa.__file__).resolve()),
            "qpa_engine": "qpa-rust 0.1.0",
        },
        "conventions": {
            "field": "GF(2)",
            "arrows_by_start": [list(row) for row in ARROW_NAMES],
            "path_multiplication": "left-to-right",
            "qpa_module_side": "right modules",
            "qpa_cartan": "rows are indecomposable projective right modules",
            "repository_cartan": (
                "columns are indecomposable projective left modules"
            ),
            "target": "exclude global dimension at most 5",
        },
        "counts": {
            "raw_homogeneous_flags": source[
                "terminal_raw_flag_count"
            ],
            "homogeneous_orbits": len(rows),
            "tail_gauge_cover_classes": sum(
                row["tail_gauge_classes"] for row in rows
            ),
            "path_length_graded_classes": len(rows),
            "qpa_cycle_status_distribution": dict(
                sorted(cycle_counts.items())
            ),
            "bounded_screen_status_distribution": dict(
                sorted(recurrence_counts.items())
            ),
            "remaining_after_structural_and_qpa": remaining,
        },
        "rows": rows,
        "seconds": time.monotonic() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    for row in rows:
        print(
            "orbit",
            row["homogeneous_orbit"],
            "r",
            row["quadratic_intersection_dimension"],
            "weight",
            row["homogeneous_orbit_size"],
            row["closure"],
            "cycle",
            row["syzygy_summand_cycle"]["cycle_length"],
        )


if __name__ == "__main__":
    main()
