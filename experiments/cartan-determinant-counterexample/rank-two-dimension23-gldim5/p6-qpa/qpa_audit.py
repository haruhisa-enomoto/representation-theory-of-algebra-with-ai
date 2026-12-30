#!/usr/bin/env python3
"""QPA audit of the three D23 P6 GF(2) stabilizer residuals."""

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


ARROWS = (3, 2)
ARROW_NAMES = (("a", "b", "c"), ("d", "e"))
TARGET_DIMENSION = 23
TARGET_QPA_CARTAN = ((3, 7), (4, 9))
TARGET_REPOSITORY_CARTAN = ((3, 4), (7, 9))
TARGET_LOEWY_LENGTH = 6
EXPECTED_FILTERED_RESIDUAL_ORBITS = 3
EXPECTED_RESIDUAL_COVER_CLASSES = 7


def deserialize_signature(serialized):
    return tuple(
        (
            tuple(int(value) for value in layer["h0_basis"]),
            tuple(int(value) for value in layer["h1_basis"]),
        )
        for layer in serialized
    )


def depth_six_witnesses(screen):
    answer = []
    for trace in screen["traces"]:
        row = next(
            (row for row in trace["rows"] if row["depth"] == 6),
            None,
        )
        if row is not None and not row["is_zero"]:
            answer.append(
                {
                    "simple_index": trace["simple_index"],
                    "depth": 6,
                    "dimension_vector": row["dimension_vector"],
                    "is_projective": row["is_projective"],
                }
            )
    return answer


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cost", required=True, type=Path)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--stabilizer", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.monotonic()
    cost = json.loads(args.cost.read_text())
    census = json.loads(args.census.read_text())
    stabilizer = json.loads(args.stabilizer.read_text())
    residual_orbits = stabilizer["qpa_residual_filtered_orbits"]
    if (
        len(residual_orbits) != EXPECTED_FILTERED_RESIDUAL_ORBITS
        or stabilizer["counts"]["post_stabilizer_qpa_residual_cover_classes"]
        != EXPECTED_RESIDUAL_COVER_CLASSES
    ):
        raise RuntimeError("the stabilizer residual scope changed")

    source_orbit = cost["profiles"][0]["orbit_representatives"][1]
    signature = (
        *deserialize_signature(source_orbit["signature"]),
        ((), ()),
    )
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
    if list(gauge) != stabilizer["gauge_basis"]:
        raise RuntimeError("the QPA gauge reconstruction changed")
    source_residuals = {
        int(row["canonical_tail"])
        for row in census["residual_rows"]
        if row["homogeneous_orbit"] == 2
    }
    residual_cover = {
        int(tail)
        for row in residual_orbits
        for tail in row["constituent_cover_tails"]
    }
    if len(source_residuals) != 32 or not residual_cover <= source_residuals:
        raise RuntimeError("the QPA residual cover linkage changed")

    rows = []
    closure_counts = collections.Counter()
    closure_cover_weights = collections.Counter()
    for residual_index, residual in enumerate(residual_orbits, start=1):
        tail = int(residual["canonical_tail"])
        gauge_constituents = sorted(
            tail ^ translation for translation in gf2_span(gauge)
        )
        quotient = gf2_filtered_bipartite_qpa_quotient(
            minimal,
            slots,
            tail,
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
            raise RuntimeError(f"unexpected QPA structure: {structure}")

        cycle = find_syzygy_summand_cycle(
            algebra,
            max_nodes=128,
            max_expansions=128,
        ).to_dict()
        bounded = None
        sixth = []
        if cycle["status"] == "cycle_certified":
            closure = "infinite_projective_dimension_cycle"
        else:
            bounded = bounded_simple_syzygy_screen(
                algebra,
                max_depth=6,
                source_dimension_cap=100_000,
                target_dimension_cap=100_000,
            )
            sixth = depth_six_witnesses(bounded)
            if bounded["status"] == "recurrence_certified":
                closure = "infinite_projective_dimension_recurrence"
            elif sixth:
                closure = "global_dimension_greater_than_5"
            elif bounded["status"] == "both_simples_terminated":
                closure = "candidate_global_dimension_at_most_5"
            else:
                closure = "unresolved_bound"
        cover_weight = int(residual["gauge_coset_orbit_size"])
        closure_counts[closure] += 1
        closure_cover_weights[closure] += cover_weight
        rows.append(
            {
                "residual_index": residual_index,
                "canonical_tail": tail,
                "stabilizer_cover_tails": residual[
                    "constituent_cover_tails"
                ],
                "stabilizer_cover_weight": cover_weight,
                "gauge_constituent_tails": gauge_constituents,
                "relation_components": [
                    [list(component) for component in relation]
                    for relation in gf2_filtered_relation_components(
                        minimal,
                        slots,
                        tail,
                    )
                ],
                "structure": structure,
                "syzygy_summand_cycle": cycle,
                "bounded_simple_syzygy_screen_depth_6": bounded,
                "nonzero_sixth_syzygy_witnesses": sixth,
                "closure": closure,
            }
        )

    unresolved = {
        "candidate_global_dimension_at_most_5",
        "unresolved_bound",
    }
    remaining_orbits = sum(
        row["closure"] in unresolved for row in rows
    )
    remaining_cover_weight = sum(
        row["stabilizer_cover_weight"]
        for row in rows
        if row["closure"] in unresolved
    )
    outcome = (
        "exact_complete_gf2_p6_exclusion_for_global_dimension_at_most_5"
        if remaining_orbits == 0
        else "bounded_qpa_residual_remains"
    )
    output = {
        "schema": "rank-two-dimension23-p6-gf2-qpa-audit-v1",
        "status": "verified-computationally",
        "outcome": outcome,
        "scope": (
            "one representative of each of the three post-stabilizer "
            "filtered-isomorphism residual orbits, covering all seven "
            "remaining P6 GF(2) tail-gauge classes"
        ),
        "source": {
            "cost": str(args.cost),
            "census": str(args.census),
            "stabilizer": str(args.stabilizer),
        },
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
            "input_qpa_residual_filtered_orbits": len(rows),
            "input_qpa_residual_cover_weight": sum(
                row["stabilizer_cover_weight"] for row in rows
            ),
            "qpa_structurally_validated": len(rows),
            "closure_orbit_distribution": dict(
                sorted(closure_counts.items())
            ),
            "closure_cover_weight_distribution": dict(
                sorted(closure_cover_weights.items())
            ),
            "remaining_after_qpa_filtered_orbits": remaining_orbits,
            "remaining_after_qpa_cover_weight": remaining_cover_weight,
        },
        "rows": rows,
        "seconds": time.monotonic() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    for row in rows:
        print(
            "tail",
            row["canonical_tail"],
            "weight",
            row["stabilizer_cover_weight"],
            row["closure"],
            "cycle",
            row["syzygy_summand_cycle"]["cycle_length"],
        )


if __name__ == "__main__":
    main()
