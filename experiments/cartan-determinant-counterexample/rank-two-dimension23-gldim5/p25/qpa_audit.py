#!/usr/bin/env python3
"""QPA audit of a shard of D23 P25 post-stabilizer residuals."""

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
)
from lib.syzygy_cycles_qpa import (  # noqa: E402
    bounded_simple_syzygy_screen,
    find_syzygy_summand_cycle,
)


ARROWS = (3, 2)
ARROW_NAMES = (("a", "b", "c"), ("d", "e"))
TARGET_QPA_CARTAN = ((3, 7), (4, 9))
EXPECTED_RESIDUAL_ORBITS = 1_037
EXPECTED_RESIDUAL_WEIGHT = 1_577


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
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--stabilizer", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--residual-start", type=int, default=1)
    parser.add_argument("--residual-stop", type=int)
    args = parser.parse_args()

    started = time.monotonic()
    census = json.loads(args.census.read_text())
    stabilizer = json.loads(args.stabilizer.read_text())
    residuals = stabilizer["qpa_residual_filtered_orbits"]
    if (
        len(residuals) != EXPECTED_RESIDUAL_ORBITS
        or stabilizer["counts"][
            "post_stabilizer_residual_gauge_classes"
        ]
        != EXPECTED_RESIDUAL_WEIGHT
    ):
        raise RuntimeError("the P25 QPA residual scope changed")
    residual_stop = args.residual_stop or len(residuals)
    if not 1 <= args.residual_start <= residual_stop <= len(residuals):
        raise ValueError("invalid inclusive residual range")
    selected = list(enumerate(residuals, start=1))[
        args.residual_start - 1 : residual_stop
    ]

    rows = []
    closures = collections.Counter()
    closure_weights = collections.Counter()
    for local_index, (residual_index, residual) in enumerate(
        selected,
        start=1,
    ):
        orbit_index = int(residual["homogeneous_orbit"])
        source_orbit = census["orbit_rows"][orbit_index - 1]
        signature = (
            *deserialize_signature(source_orbit["signature"]),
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
        if list(gauge) != source_orbit["gauge_basis"]:
            raise RuntimeError("a P25 QPA gauge reconstruction changed")
        tail = int(residual["canonical_tail"])
        source_flat = next(
            row
            for row in source_orbit["flat_rows"]
            if int(row["canonical_tail"]) == tail
        )
        if source_flat["category"] != "qpa_residual":
            raise RuntimeError("a P25 QPA representative was already covered")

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
        structure = {
            "dimension": int(dimension),
            "is_admissible": bool(quotient.is_admissible),
            "loewy_length": int(quotient.loewy_length),
            "qpa_row_projective_cartan": [
                list(row) for row in qpa_cartan
            ],
            "repository_cartan": [
                [qpa_cartan[column][row] for column in range(2)]
                for row in range(2)
            ],
        }
        if (
            structure["dimension"] != 23
            or not structure["is_admissible"]
            or structure["loewy_length"] != 5
            or qpa_cartan != TARGET_QPA_CARTAN
        ):
            raise RuntimeError(f"unexpected P25 QPA structure: {structure}")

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
        closures[closure] += 1
        closure_weights[closure] += cover_weight
        rows.append(
            {
                "residual_index": residual_index,
                "homogeneous_orbit": orbit_index,
                "canonical_tail": tail,
                "stabilizer_cover_tails": residual[
                    "constituent_cover_tails"
                ],
                "stabilizer_cover_weight": cover_weight,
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
        if local_index % 10 == 0:
            print(
                f"{local_index}/{len(selected)} QPA cases: "
                f"{dict(closures)}",
                file=sys.stderr,
                flush=True,
            )

    unresolved = {
        "candidate_global_dimension_at_most_5",
        "unresolved_bound",
    }
    output = {
        "schema": "rank-two-dimension23-p25-gf2-qpa-shard-v1",
        "status": "verified-computationally",
        "command": "uv run python "
        + " ".join(shlex.quote(part) for part in sys.argv),
        "scope": "inclusive shard of post-stabilizer P25 QPA residuals",
        "source": {
            "census": str(args.census),
            "stabilizer": str(args.stabilizer),
        },
        "residual_range": {
            "start": args.residual_start,
            "stop": residual_stop,
            "full_residual_orbit_count": len(residuals),
        },
        "software": {
            "python": platform.python_version(),
            "qpa_python_binding": str(Path(qpa.__file__).resolve()),
            "qpa_engine": "qpa-rust 0.1.0",
        },
        "conventions": census["conventions"],
        "counts": {
            "input_filtered_orbits": len(rows),
            "input_cover_weight": sum(
                row["stabilizer_cover_weight"] for row in rows
            ),
            "closure_orbit_distribution": dict(sorted(closures.items())),
            "closure_cover_weight_distribution": dict(
                sorted(closure_weights.items())
            ),
            "remaining_filtered_orbits": sum(
                row["closure"] in unresolved for row in rows
            ),
            "remaining_cover_weight": sum(
                row["stabilizer_cover_weight"]
                for row in rows
                if row["closure"] in unresolved
            ),
        },
        "rows": rows,
        "seconds": time.monotonic() - started,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
