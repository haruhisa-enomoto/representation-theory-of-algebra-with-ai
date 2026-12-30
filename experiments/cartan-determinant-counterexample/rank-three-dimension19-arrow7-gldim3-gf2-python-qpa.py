#!/usr/bin/env python3
"""Exact bounded-QPA checks for selected rank-three dimension-19 profiles."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import platform
import shlex
import sys
import time
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.bounded_global_dimension_qpa import (  # noqa: E402
    bounded_right_global_dimension,
)
from lib.cartan_search import (  # noqa: E402
    arrows_from_multiplicities,
    factorial_normal_languages,
    gf2_anf_evaluate,
    gf2_overlap_equations,
    gf2_path_algebra_context,
    gf2_quotient_from_reduced_basis,
    matrix_transpose,
    minimal_forbidden_tips,
    normal_words,
    reduced_tail_coordinates,
)


CELL_KEYS = {
    "468": {
        "cartan": (
            (1, 1, 2),
            (3, 2, 4),
            (2, 1, 3),
        ),
        "arrows": (
            (0, 1, 1),
            (1, 0, 1),
            (1, 2, 0),
        ),
        "layers": (
            (
                (0, 1, 1),
                (1, 0, 2),
                (1, 1, 0),
            ),
            (
                (0, 0, 1),
                (1, 1, 1),
                (1, 0, 1),
            ),
            (
                (0, 0, 0),
                (1, 0, 0),
                (0, 0, 1),
            ),
            (
                (0, 0, 0),
                (0, 0, 1),
                (0, 0, 0),
            ),
        ),
        "languages": 24,
        "raw_assignments": 468,
        "overlap_valid": 189,
    },
    "4200": {
        "cartan": (
            (1, 1, 2),
            (3, 2, 4),
            (2, 1, 3),
        ),
        "arrows": (
            (0, 1, 1),
            (0, 0, 1),
            (2, 2, 0),
        ),
        "layers": (
            (
                (0, 0, 2),
                (1, 0, 2),
                (1, 1, 0),
            ),
            (
                (0, 1, 0),
                (1, 1, 1),
                (1, 0, 1),
            ),
            (
                (0, 0, 0),
                (1, 0, 0),
                (0, 0, 1),
            ),
            (
                (0, 0, 0),
                (0, 0, 1),
                (0, 0, 0),
            ),
        ),
        "languages": 64,
        "raw_assignments": 4_200,
        "overlap_valid": 1_215,
    },
    "43008": {
        "cartan": (
            (1, 1, 1),
            (3, 2, 2),
            (4, 2, 3),
        ),
        "arrows": (
            (0, 1, 2),
            (0, 0, 2),
            (1, 1, 0),
        ),
        "layers": (
            (
                (0, 0, 1),
                (1, 0, 1),
                (2, 2, 0),
            ),
            (
                (0, 1, 0),
                (2, 0, 1),
                (2, 0, 2),
            ),
            (
                (0, 0, 0),
                (0, 1, 0),
                (0, 0, 0),
            ),
        ),
        "languages": 12,
        "raw_assignments": 43_008,
        "overlap_valid": 3_822,
    },
    "68160": {
        "cartan": (
            (1, 1, 2),
            (3, 2, 4),
            (2, 1, 3),
        ),
        "arrows": (
            (0, 1, 1),
            (1, 0, 1),
            (1, 2, 0),
        ),
        "layers": (
            (
                (0, 1, 1),
                (1, 0, 2),
                (1, 1, 0),
            ),
            (
                (0, 0, 1),
                (2, 1, 1),
                (1, 0, 2),
            ),
            (
                (0, 0, 0),
                (0, 0, 1),
                (0, 0, 0),
            ),
        ),
        "languages": 46,
        "raw_assignments": 68_160,
        "overlap_valid": 5_844,
    },
}


def tuple_matrix(matrix):
    return tuple(tuple(row) for row in matrix)


def tuple_layers(layers):
    return tuple(tuple_matrix(layer) for layer in layers)


def profile_key(row):
    return {
        "cartan": tuple_matrix(row["cartan"]),
        "arrows": tuple_matrix(row["arrows"]),
        "layers": tuple_layers(row["layers"]),
    }


def select_cell(frontier, name: str):
    expected = CELL_KEYS[name]
    matches = [
        row
        for row in frontier["dimension_nineteen_structural_frontier"][
            "surviving_profiles"
        ]
        if profile_key(row)
        == {
            key: expected[key]
            for key in ("cartan", "arrows", "layers")
        }
    ]
    if len(matches) != 1:
        raise RuntimeError(
            f"expected one full-profile match for cell {name}, got "
            f"{len(matches)}"
        )
    return expected


def counter_add(target, source) -> None:
    for key, value in source.items():
        target[key] += value


def process_language(
    *,
    name: str,
    cell,
    context,
    language,
    language_index: int,
):
    arrows = context.arrows
    normal = normal_words(len(arrows), language)
    tips = minimal_forbidden_tips(arrows, normal)
    coordinates = reduced_tail_coordinates(arrows, normal, tips)
    equations = gf2_overlap_equations(tips, coordinates)
    counts = collections.Counter()
    omega_four = collections.Counter()
    within_bound = []
    qpa_seconds = 0.0
    started = time.perf_counter()
    expected_cartan = [
        list(row) for row in matrix_transpose(cell["cartan"])
    ]

    for values in itertools.product((0, 1), repeat=len(coordinates)):
        counts["raw_assignments"] += 1
        if any(
            gf2_anf_evaluate(equation, values)
            for equation in equations
        ):
            counts["overlap_rejected"] += 1
            continue
        counts["overlap_valid"] += 1
        qpa_started = time.perf_counter()
        quotient = gf2_quotient_from_reduced_basis(
            context,
            tips=tips,
            coordinates=coordinates,
            values=values,
        )
        if not quotient.is_admissible:
            raise RuntimeError("overlap-valid quotient is not admissible")
        if int(quotient.dimension()) != 19:
            raise RuntimeError("overlap-valid quotient has wrong dimension")
        actual_cartan = qpa.QuiverAlgebra.from_quotient_algebra(
            quotient
        ).cartan_matrix()
        if actual_cartan != expected_cartan:
            raise RuntimeError(
                f"QPA Cartan mismatch: {actual_cartan} != "
                f"{expected_cartan}"
            )
        decision = bounded_right_global_dimension(quotient, bound=3)
        qpa_seconds += time.perf_counter() - qpa_started
        counts[decision.status] += 1
        if decision.status == "exceeds_bound":
            if decision.witness is None:
                raise RuntimeError("missing nonzero fourth-syzygy witness")
            omega_four[str(decision.witness.omega_dimension_vector)] += 1
        else:
            within_bound.append(
                {
                    "coefficient_bits": "".join(map(str, values)),
                    "decision": decision.to_dict(),
                }
            )

    return {
        "cell": name,
        "language_index": language_index,
        "tip_count": len(tips),
        "tail_coordinate_count": len(coordinates),
        "overlap_equation_count": len(equations),
        "counts": dict(counts),
        "omega_four_dimension_distribution": dict(omega_four),
        "within_bound_candidates": within_bound,
        "runtime_seconds": {
            "qpa": qpa_seconds,
            "total": time.perf_counter() - started,
        },
    }


def process_cell(
    *,
    name: str,
    frontier,
    language_index: int | None,
):
    cell = select_cell(frontier, name)
    arrows = arrows_from_multiplicities(cell["arrows"])
    languages = factorial_normal_languages(arrows, cell["layers"])
    if len(languages) != cell["languages"]:
        raise RuntimeError("factorial-language count changed")
    indices = (
        range(len(languages))
        if language_index is None
        else (language_index,)
    )
    if any(index < 0 or index >= len(languages) for index in indices):
        raise ValueError(
            f"language index must lie in 0..{len(languages) - 1}"
        )
    context = gf2_path_algebra_context(
        vertex_count=3,
        arrows=arrows,
    )
    rows = []
    totals = collections.Counter()
    omega_four = collections.Counter()
    started = time.perf_counter()
    for index in indices:
        row = process_language(
            name=name,
            cell=cell,
            context=context,
            language=languages[index],
            language_index=index,
        )
        rows.append(row)
        counter_add(totals, row["counts"])
        counter_add(
            omega_four,
            row["omega_four_dimension_distribution"],
        )
        print(
            json.dumps(
                {
                    "cell": name,
                    "language_index": index,
                    "tail_coordinates": row["tail_coordinate_count"],
                    "counts": row["counts"],
                    "runtime_seconds": row["runtime_seconds"]["total"],
                }
            ),
            flush=True,
        )

    complete = len(rows) == len(languages)
    if complete:
        if totals["raw_assignments"] != cell["raw_assignments"]:
            raise RuntimeError("raw-assignment count changed")
        if totals["overlap_valid"] != cell["overlap_valid"]:
            raise RuntimeError("overlap-valid count changed")
    return {
        "cell": name,
        "cartan": [list(row) for row in cell["cartan"]],
        "arrows": [list(row) for row in cell["arrows"]],
        "layers": [
            [list(row) for row in layer] for layer in cell["layers"]
        ],
        "languages_total": len(languages),
        "language_indices_processed": [
            row["language_index"] for row in rows
        ],
        "complete_language_universe": complete,
        "totals": dict(totals),
        "omega_four_dimension_distribution": dict(omega_four),
        "within_bound_candidates": [
            {
                "language_index": row["language_index"],
                **candidate,
            }
            for row in rows
            for candidate in row["within_bound_candidates"]
        ],
        "language_rows": rows,
        "runtime_seconds": {
            "total": time.perf_counter() - started,
            "summed_qpa": sum(
                row["runtime_seconds"]["qpa"] for row in rows
            ),
        },
    }


def combine_parts(paths: list[Path]):
    documents = [json.loads(path.read_text()) for path in paths]
    cells = [
        cell for document in documents for cell in document["cells"]
    ]
    names = {cell["cell"] for cell in cells}
    if len(names) != 1:
        raise ValueError("part files must belong to exactly one cell")
    name = names.pop()
    expected = CELL_KEYS[name]
    rows = [
        row for cell in cells for row in cell["language_rows"]
    ]
    indices = [row["language_index"] for row in rows]
    if len(indices) != len(set(indices)):
        raise ValueError("part files contain duplicate language indices")
    if sorted(indices) != list(range(expected["languages"])):
        raise ValueError("part files do not cover the complete language set")

    totals = collections.Counter()
    omega_four = collections.Counter()
    for row in rows:
        counter_add(totals, row["counts"])
        counter_add(
            omega_four,
            row["omega_four_dimension_distribution"],
        )
    if totals["raw_assignments"] != expected["raw_assignments"]:
        raise RuntimeError("combined raw-assignment count changed")
    if totals["overlap_valid"] != expected["overlap_valid"]:
        raise RuntimeError("combined overlap-valid count changed")
    return {
        "cell": name,
        "cartan": [list(row) for row in expected["cartan"]],
        "arrows": [list(row) for row in expected["arrows"]],
        "layers": [
            [list(row) for row in layer] for layer in expected["layers"]
        ],
        "languages_total": expected["languages"],
        "language_indices_processed": sorted(indices),
        "complete_language_universe": True,
        "totals": dict(totals),
        "omega_four_dimension_distribution": dict(omega_four),
        "within_bound_candidates": [
            {
                "language_index": row["language_index"],
                **candidate,
            }
            for row in rows
            for candidate in row["within_bound_candidates"]
        ],
        "language_rows": sorted(
            rows,
            key=lambda row: row["language_index"],
        ),
        "runtime_seconds": {
            "summed_total": sum(
                row["runtime_seconds"]["total"] for row in rows
            ),
            "summed_qpa": sum(
                row["runtime_seconds"]["qpa"] for row in rows
            ),
        },
    }


def result_document(*, cells, frontier_path: Path, mode: str):
    return {
        "schema": "rank-three-dimension19-arrow7-gldim3-gf2-v1",
        "run": {
            "date": datetime.now().astimezone().isoformat(),
            "command": shlex.join(["uv", "run", "python", *sys.argv]),
            "python": platform.python_version(),
            "qpa_package": "qpa-rust",
            "qpa_version": version("qpa-rust"),
            "mode": mode,
            "nondeterminism": "none",
        },
        "scope": {
            "field": "GF(2)",
            "dimension": 19,
            "simple_modules": 3,
            "cartan_determinant": -1,
            "global_dimension_box": "gldim <= 3",
            "frontier_artifact": str(frontier_path),
        },
        "conventions": {
            "path_products": "left-to-right",
            "modules": "QPA right modules",
            "cartan": (
                "repository rows are terminal simples and columns are "
                "projective sources; QPA reports its transpose"
            ),
            "layers": (
                "layers[d-1][target][source] is the degree-d radical layer"
            ),
            "order": "length-left-lex on the fixed labeled arrows",
            "global_dimension_bridge": (
                "finite left and right global dimensions agree; a nonzero "
                "right Omega^4 excludes left gldim<=3"
            ),
        },
        "cells": cells,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frontier", required=True, type=Path)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument(
        "--cells",
        nargs="+",
        choices=tuple(CELL_KEYS),
    )
    action.add_argument(
        "--combine-parts",
        nargs="+",
        type=Path,
    )
    parser.add_argument("--language-index", type=int)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    frontier = json.loads(args.frontier.read_text())
    if args.combine_parts:
        if args.language_index is not None:
            parser.error("--language-index cannot be used with --combine-parts")
        cells = [combine_parts(args.combine_parts)]
        mode = "combined_language_parts"
    else:
        if args.language_index is not None and len(args.cells) != 1:
            parser.error(
                "--language-index requires exactly one selected cell"
            )
        cells = [
            process_cell(
                name=name,
                frontier=frontier,
                language_index=args.language_index,
            )
            for name in args.cells
        ]
        mode = (
            "single_language"
            if args.language_index is not None
            else "complete_cells"
        )

    result = result_document(
        cells=cells,
        frontier_path=args.frontier,
        mode=mode,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                cell["cell"]: {
                    "languages": len(cell["language_rows"]),
                    "totals": cell["totals"],
                    "within_bound_candidates": len(
                        cell["within_bound_candidates"]
                    ),
                }
                for cell in cells
            },
            indent=2,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
