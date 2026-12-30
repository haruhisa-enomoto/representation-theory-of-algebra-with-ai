#!/usr/bin/env python3
"""QPA bounded-syzygy audit for structural residuals in the P22 cover."""

from __future__ import annotations

import argparse
import importlib.metadata
import importlib.util
import json
import platform
import sys
import time
from collections import Counter
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
HERE = Path(__file__).resolve().parent
CENSUS_MODULE_PATH = HERE / "census.py"
SPEC = importlib.util.spec_from_file_location(
    "rank2_d20_p22_census",
    CENSUS_MODULE_PATH,
)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("could not load P22 census helpers")
CENSUS_MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = CENSUS_MODULE
SPEC.loader.exec_module(CENSUS_MODULE)

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_qpa_quotient,
    gf2_minimal_bipartite_relation_layers,
)
from lib.syzygy_cycles_qpa import (  # noqa: E402
    bounded_simple_syzygy_screen,
)


ARROWS = CENSUS_MODULE.ARROWS
ARROW_NAMES = CENSUS_MODULE.ARROW_NAMES
TARGET_CARTAN = ((4, 5), (5, 6))


def structure(quotient):
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    cartan = tuple(
        tuple(int(value) for value in row)
        for row in algebra.cartan_matrix()
    )
    answer = {
        "dimension": int(quotient.dimension()),
        "is_admissible": bool(quotient.is_admissible),
        "loewy_length": int(quotient.loewy_length),
        "qpa_row_projective_cartan": [list(row) for row in cartan],
        "repository_cartan": [
            [cartan[column][row] for column in range(2)]
            for row in range(2)
        ],
    }
    if (
        answer["dimension"] != 20
        or not answer["is_admissible"]
        or answer["loewy_length"] != 7
        or cartan != TARGET_CARTAN
    ):
        raise RuntimeError(f"unexpected QPA structure: {answer}")
    return algebra, answer


def sixth_syzygy_witnesses(screen):
    rows = []
    for trace in screen["traces"]:
        witness = next(
            (row for row in trace["rows"] if row["depth"] == 6),
            None,
        )
        if witness is not None and not witness["is_zero"]:
            rows.append(
                {
                    "simple_index": trace["simple_index"],
                    "dimension_vector": witness["dimension_vector"],
                    "is_projective": witness["is_projective"],
                }
            )
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument(
        "--limit",
        type=int,
        help="pilot on the first N residual raw tails",
    )
    args = parser.parse_args()
    started = time.perf_counter()

    source = json.loads(args.census.read_text())
    if not source["complete_41_orbit_run"]:
        raise RuntimeError("QPA audit needs the complete homogeneous census")
    orbit_lookup = {
        row["homogeneous_orbit"]: row for row in source["orbit_rows"]
    }
    residuals = source["residual_rows"]
    if args.limit is not None:
        if not 1 <= args.limit <= len(residuals):
            raise ValueError("--limit is outside the residual range")
        residuals = residuals[: args.limit]

    rows = []
    closure_counts = Counter()
    for residual in residuals:
        case_started = time.perf_counter()
        orbit_index = residual["homogeneous_orbit"]
        orbit_row = orbit_lookup[orbit_index]
        signature = CENSUS_MODULE.deserialize_signature(
            orbit_row["signature"]
        )
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = tuple(
            CENSUS_MODULE.TailSlot(**slot)
            for slot in orbit_row["tail_slots"]
        )
        tail = int(residual["tail"])
        relations = CENSUS_MODULE.filtered_relation_components(
            minimal,
            slots,
            tail,
        )
        quotient = gf2_bipartite_qpa_quotient(
            relations,
            ARROWS,
            names_by_start=ARROW_NAMES,
        )
        algebra, invariants = structure(quotient)
        screen = bounded_simple_syzygy_screen(
            algebra,
            max_depth=6,
            source_dimension_cap=1_000_000,
            target_dimension_cap=1_000_000,
        )
        sixth = sixth_syzygy_witnesses(screen)
        if screen["status"] == "recurrence_certified":
            closure = "infinite_projective_dimension_recurrence"
        elif sixth:
            closure = "global_dimension_greater_than_5"
        else:
            closure = "not_closed"
        closure_counts[closure] += 1
        rows.append(
            {
                **residual,
                "relation_components": [
                    [list(component) for component in relation]
                    for relation in relations
                ],
                "structure": invariants,
                "bounded_simple_syzygy_screen_depth_6": screen,
                "nonzero_sixth_syzygy_witnesses": sixth,
                "closure": closure,
                "seconds": time.perf_counter() - case_started,
            }
        )

    output = {
        "schema": "rank-two-dimension20-p22-gf2-qpa-audit-v1",
        "status": "verified-computationally",
        "scope": (
            "selected structural-residual raw normalized presentations in "
            "the exact D20 direct-(2,2)-P22 GF(2) cover"
        ),
        "complete_2003_residual_run": len(rows) == 2003,
        "source": str(args.census),
        "software": {
            "python": platform.python_version(),
            "qpa_distribution": (
                f"qpa-rust {importlib.metadata.version('qpa-rust')}"
            ),
            "qpa_engine": "qpa-rust through the qpa Python binding",
        },
        "conventions": {
            "field": "GF(2)",
            "arrows_by_start": [list(row) for row in ARROW_NAMES],
            "path_multiplication": "left-to-right",
            "qpa_module_side": "right modules",
            "qpa_cartan": "rows are indecomposable projectives",
            "repository_cartan": (
                "columns are indecomposable projective left modules"
            ),
            "target": "exclude global dimension at most 5",
        },
        "counts": {
            "input_structural_residual_raw_tails": len(rows),
            "qpa_structurally_validated": len(rows),
            "closure_distribution": dict(sorted(closure_counts.items())),
            "remaining_after_qpa": sum(
                row["closure"] == "not_closed" for row in rows
            ),
        },
        "rows": rows,
        "seconds": time.perf_counter() - started,
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension20-p22-gf2/qpa_audit.py "
            f"--census {args.census} "
            + (f"--limit {args.limit} " if args.limit is not None else "")
            + f"--output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print(f"seconds={output['seconds']:.3f}")


if __name__ == "__main__":
    main()
