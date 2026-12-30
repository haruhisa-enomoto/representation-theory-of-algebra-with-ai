#!/usr/bin/env python3
"""QPA structure and gldim<=5 audit for a slice of P20 residual classes."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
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
NAMES = (("a", "b", "c"), ("d", "e"))
TARGET_CARTAN = ((4, 5), (5, 6))
DATA = ROOT / "data/cartan-determinant-counterexample"
HOMOGENEOUS = DATA / "rank-two-dimension20-p20-gf2-homogeneous.json"
STRUCTURAL = DATA / "rank-two-dimension20-p20-gf2-structural.json"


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
                    "dimension_vector": row["dimension_vector"],
                    "is_projective": row["is_projective"],
                }
            )
    return answer


def scan_one(payload):
    residual_index, residual, representative = payload
    started = time.monotonic()
    # Every one of the 680 terminal lines has zero universal degree-six
    # continuation (audited in the homogeneous census), so no new minimal
    # degree-six relation exists.  Computing through degree five is exact and
    # avoids reconstructing a large already-forced terminal ideal.
    signature = deserialize_signature(representative["signature"])
    minimal_started = time.monotonic()
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    minimal_seconds = time.monotonic() - minimal_started
    slots = gf2_bipartite_tail_slots(
        signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    tail = residual["canonical_tail"]

    quotient_started = time.monotonic()
    quotient = gf2_filtered_bipartite_qpa_quotient(
        minimal,
        slots,
        tail,
        ARROWS,
        names_by_start=NAMES,
    )
    dimension_value = quotient.dimension()
    if dimension_value is None:
        raise RuntimeError("QPA did not certify a finite quotient")
    dimension = int(dimension_value)
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    cartan = tuple(
        tuple(int(value) for value in row)
        for row in algebra.cartan_matrix()
    )
    structure = {
        "dimension": dimension,
        "is_admissible": bool(quotient.is_admissible),
        "loewy_length": int(quotient.loewy_length),
        "qpa_row_projective_cartan": [list(row) for row in cartan],
        "repository_cartan": [
            [cartan[column][row] for column in range(2)]
            for row in range(2)
        ],
    }
    if (
        dimension != 20
        or not structure["is_admissible"]
        or structure["loewy_length"] != 6
        or cartan != TARGET_CARTAN
    ):
        raise RuntimeError(f"unexpected QPA structure: {structure}")
    quotient_seconds = time.monotonic() - quotient_started

    cycle_started = time.monotonic()
    cycle = find_syzygy_summand_cycle(
        algebra,
        max_nodes=128,
        max_expansions=128,
    ).to_dict()
    cycle_seconds = time.monotonic() - cycle_started
    bounded = None
    sixth = []
    bounded_seconds = 0.0
    if cycle["status"] == "cycle_certified":
        closure = "infinite_projective_dimension_cycle"
    else:
        bounded_started = time.monotonic()
        bounded = bounded_simple_syzygy_screen(
            algebra,
            max_depth=6,
            source_dimension_cap=100_000,
            target_dimension_cap=100_000,
        )
        bounded_seconds = time.monotonic() - bounded_started
        sixth = depth_six_witnesses(bounded)
        if bounded["status"] == "recurrence_certified":
            closure = "infinite_projective_dimension_recurrence"
        elif sixth:
            closure = "global_dimension_greater_than_5"
        elif bounded["status"] == "both_simples_terminated":
            closure = "candidate_global_dimension_at_most_5"
        else:
            closure = "unresolved_bound"
    return {
        "residual_index": residual_index,
        **residual,
        "minimal_relation_dimensions": [
            [len(layer[0]), len(layer[1])] for layer in minimal
        ],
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
        "timing": {
            "minimal_relations_seconds": minimal_seconds,
            "quotient_and_structure_seconds": quotient_seconds,
            "cycle_seconds": cycle_seconds,
            "bounded_screen_seconds": bounded_seconds,
            "total_seconds": time.monotonic() - started,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--residual-start", type=int, required=True)
    parser.add_argument("--residual-count", type=int, required=True)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    homogeneous = json.loads(HOMOGENEOUS.read_text())
    structural = json.loads(STRUCTURAL.read_text())
    residuals = structural["residual_rows"]
    selected = residuals[
        args.residual_start - 1 :
        args.residual_start - 1 + args.residual_count
    ]
    if len(selected) != args.residual_count:
        raise ValueError("requested residual slice lies outside the source")
    representatives = homogeneous["terminal_representatives"]
    payloads = [
        (
            args.residual_start + offset,
            residual,
            representatives[residual["homogeneous_orbit"] - 1],
        )
        for offset, residual in enumerate(selected)
    ]

    started = time.monotonic()
    if args.jobs == 1:
        rows = [scan_one(payload) for payload in payloads]
    else:
        with ProcessPoolExecutor(max_workers=args.jobs) as executor:
            rows = list(executor.map(scan_one, payloads))
    rows.sort(key=lambda row: row["residual_index"])
    closures = Counter(row["closure"] for row in rows)
    output = {
        "schema": "rank2-d20-p20-gf2-qpa-v1",
        "status": "verified-computationally",
        "scope": "selected exact structural residual P20 gauge classes",
        "selection": {
            "residual_start": args.residual_start,
            "residual_count": args.residual_count,
            "residual_end": args.residual_start + args.residual_count - 1,
        },
        "software": {
            "python": platform.python_version(),
            "qpa_python_binding": str(Path(qpa.__file__).resolve()),
            "qpa_engine": "qpa-rust 0.1.0",
        },
        "conventions": {
            "field": "GF(2)",
            "arrows_by_start": [list(row) for row in NAMES],
            "path_multiplication": "left-to-right",
            "qpa_module_side": "right modules",
            "qpa_cartan": "rows are indecomposable projectives",
            "repository_cartan": (
                "columns are indecomposable projective left modules"
            ),
            "target": "exclude global dimension at most 5",
        },
        "counts": {
            "residuals_checked": len(rows),
            "qpa_structurally_validated": len(rows),
            "closure_distribution": dict(sorted(closures.items())),
            "unresolved": sum(
                row["closure"] in (
                    "unresolved_bound",
                    "candidate_global_dimension_at_most_5",
                )
                for row in rows
            ),
        },
        "rows": rows,
        "jobs": args.jobs,
        "seconds": time.monotonic() - started,
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension20-p20-gf2/qpa_chunk.py "
            f"--residual-start {args.residual_start} "
            f"--residual-count {args.residual_count} --jobs {args.jobs} "
            f"--output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print(f"seconds: {output['seconds']:.3f}")
    print(f"wrote {args.output.resolve().relative_to(ROOT)}")


if __name__ == "__main__":
    main()
