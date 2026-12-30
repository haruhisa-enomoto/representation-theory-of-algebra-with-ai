#!/usr/bin/env python3
"""Restartable per-homogeneous-orbit QPA depth-six audit for P22."""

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
SPEC = importlib.util.spec_from_file_location(
    "rank2_d20_p22_census",
    HERE / "census.py",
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


ARROWS = CENSUS_MODULE.ARROWS
ARROW_NAMES = CENSUS_MODULE.ARROW_NAMES
TARGET_CARTAN = ((4, 5), (5, 6))


def structure(quotient):
    is_admissible = bool(quotient.is_admissible)
    if not is_admissible:
        return None, {
            "dimension": None,
            "is_admissible": False,
            "loewy_length": None,
            "qpa_row_projective_cartan": None,
            "repository_cartan": None,
        }
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    cartan = tuple(
        tuple(int(value) for value in row)
        for row in algebra.cartan_matrix()
    )
    answer = {
        "dimension": int(quotient.dimension()),
        "is_admissible": is_admissible,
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
    module_algebra = getattr(algebra, "quotient_algebra", quotient)
    return module_algebra, answer


def simple_depth_six_screen(algebra):
    """Compute minimal simple syzygies only as far as the bounded target."""

    traces = []
    sixth_witnesses = []
    for simple_index, simple in enumerate(algebra.simple_modules()):
        current = simple
        rows = []
        for depth in range(1, 7):
            current = current.first_syzygy()
            row = {
                "depth": depth,
                "dimension_vector": [
                    int(value) for value in current.dimension_vector
                ],
                "total_dimension": sum(
                    int(value) for value in current.dimension_vector
                ),
                "is_zero": bool(current.is_zero),
                "is_projective": bool(current.is_projective),
            }
            rows.append(row)
            if depth == 6 and not current.is_zero:
                sixth_witnesses.append(
                    {
                        "simple_index": simple_index,
                        "dimension_vector": row["dimension_vector"],
                        "is_projective": row["is_projective"],
                    }
                )
            if current.is_zero or current.is_projective:
                break
        traces.append(
            {
                "simple_index": simple_index,
                "rows": rows,
            }
        )
    return {
        "depth_bound": 6,
        "traces": traces,
        "nonzero_sixth_syzygy_witnesses": sixth_witnesses,
        "closure": (
            "global_dimension_greater_than_5"
            if sixth_witnesses
            else "global_dimension_at_most_5_candidate"
        ),
    }


def checkpoint_payload(
    *,
    orbit,
    input_tails,
    rows,
    source_path,
    started,
):
    closures = Counter(row["closure"] for row in rows)
    completed_tails = [row["tail"] for row in rows]
    return {
        "schema": "rank2-d20-p22-gf2-qpa-orbit-v1",
        "scope": (
            f"homogeneous orbit {orbit} among the exact structural residual "
            "raw normalized P22 GF(2) presentations"
        ),
        "homogeneous_orbit": orbit,
        "source": str(source_path.relative_to(ROOT)),
        "input_residual_tails": input_tails,
        "complete_orbit_run": completed_tails == input_tails,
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
            "bounded_test": (
                "minimal QPA first syzygies of both simples through depth "
                "six; no host-language module computation"
            ),
        },
        "counts": {
            "input_residual_raw_tails": len(input_tails),
            "completed_raw_tails": len(rows),
            "closure_distribution": dict(sorted(closures.items())),
            "unresolved_completed_raw_tails": closures[
                "global_dimension_at_most_5_candidate"
            ],
            "remaining_uncomputed_raw_tails": len(input_tails) - len(rows),
        },
        "rows": rows,
        "runtime_seconds_current_process": time.perf_counter() - started,
    }


def write_checkpoint(path, payload):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n")
    temporary.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--orbit", required=True, type=int)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument(
        "--limit-new-cases",
        type=int,
        help="benchmark by completing at most N previously unfinished cases",
    )
    args = parser.parse_args()
    if not 1 <= args.orbit <= 41:
        raise ValueError("--orbit must lie in 1,...,41")
    if args.limit_new_cases is not None and args.limit_new_cases <= 0:
        raise ValueError("--limit-new-cases must be positive")
    started = time.perf_counter()

    census_path = args.census.resolve()
    source = json.loads(census_path.read_text())
    if not source["complete_41_orbit_run"]:
        raise RuntimeError("QPA audit needs the complete homogeneous census")
    orbit_row = next(
        row
        for row in source["orbit_rows"]
        if row["homogeneous_orbit"] == args.orbit
    )
    input_tails = [
        row["tail"]
        for row in source["residual_rows"]
        if row["homogeneous_orbit"] == args.orbit
    ]
    if input_tails != orbit_row["qpa_residual_tails"]:
        raise RuntimeError("orbit residual tail lists disagree")

    rows = []
    if args.output.exists():
        old = json.loads(args.output.read_text())
        if (
            old["schema"] != "rank2-d20-p22-gf2-qpa-orbit-v1"
            or old["homogeneous_orbit"] != args.orbit
            or old["input_residual_tails"] != input_tails
        ):
            raise RuntimeError("existing checkpoint is incompatible")
        rows = old["rows"]
    completed_tails = [row["tail"] for row in rows]
    if completed_tails != input_tails[: len(completed_tails)]:
        raise RuntimeError("checkpoint rows are not an input prefix")

    signature = CENSUS_MODULE.deserialize_signature(orbit_row["signature"])
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = tuple(
        CENSUS_MODULE.TailSlot(**slot)
        for slot in orbit_row["tail_slots"]
    )
    remaining = input_tails[len(rows) :]
    if args.limit_new_cases is not None:
        remaining = remaining[: args.limit_new_cases]

    for tail in remaining:
        case_started = time.perf_counter()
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
        module_algebra, invariants = structure(quotient)
        if module_algebra is None:
            screen = {
                "traces": [],
                "nonzero_sixth_syzygy_witnesses": [],
                "closure": "not_admissible",
            }
        else:
            screen = simple_depth_six_screen(module_algebra)
        rows.append(
            {
                "homogeneous_orbit": args.orbit,
                "tail": tail,
                "relation_components": [
                    [list(component) for component in relation]
                    for relation in relations
                ],
                "structure": invariants,
                "simple_syzygies_through_depth_6": screen["traces"],
                "nonzero_sixth_syzygy_witnesses": screen[
                    "nonzero_sixth_syzygy_witnesses"
                ],
                "closure": screen["closure"],
                "seconds": time.perf_counter() - case_started,
            }
        )
        write_checkpoint(
            args.output,
            checkpoint_payload(
                orbit=args.orbit,
                input_tails=input_tails,
                rows=rows,
                source_path=census_path,
                started=started,
            ),
        )
        print(
            f"orbit={args.orbit} completed={len(rows)}/{len(input_tails)} "
            f"tail={tail} closure={rows[-1]['closure']} "
            f"seconds={rows[-1]['seconds']:.3f}",
            flush=True,
        )

    payload = checkpoint_payload(
        orbit=args.orbit,
        input_tails=input_tails,
        rows=rows,
        source_path=census_path,
        started=started,
    )
    write_checkpoint(args.output, payload)
    print(json.dumps(payload["counts"], indent=2))


if __name__ == "__main__":
    main()
