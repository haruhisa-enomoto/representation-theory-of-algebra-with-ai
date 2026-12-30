#!/usr/bin/env python3
"""Verify the D21 and D23 arbitrary-field closures by Ext transpose."""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import platform
import sys
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DATA = ROOT / "data/cartan-determinant-counterexample"
EXPERIMENTS = ROOT / "experiments/cartan-determinant-counterexample"
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    build_finite_pd_filtration_system,
    couple_ext_transpose_filtration_systems,
    solve_filtration_system_cbc,
    solve_filtration_system_glpk,
)


EXPECTED = {
    21: {
        "frontier_schema": "rank-two-d21-gldim5-filtration-frontier-v1",
        "reduction_schema": "rank-two-d21-gldim5-all-degree-overlap-v1",
        "labels": (
            "D21-direct-(2,2)-P2",
            "D21-direct-(2,2)-P4",
            "D21-direct-(2,2)-P9",
        ),
        "layers": {
            "D21-direct-(2,2)-P2": (
                (2, 2),
                (1, 2),
                (2, 2),
                (1, 4),
                (1, 1),
                (0, 1),
                (0, 0),
            ),
            "D21-direct-(2,2)-P4": (
                (2, 2),
                (1, 3),
                (2, 2),
                (1, 3),
                (1, 1),
                (0, 1),
                (0, 0),
            ),
            "D21-direct-(2,2)-P9": (
                (2, 2),
                (2, 3),
                (3, 3),
                (0, 4),
                (0, 0),
                (0, 0),
                (0, 0),
            ),
        },
        "degrees": {},
    },
    23: {
        "frontier_schema": "rank-two-dimension23-gldim5-filtration-frontier-v1",
        "reduction_schema": "rank-two-dimension23-gldim5-overlap-frontier-v1",
        "labels": (
            "D23-S02-(5,1)-P13",
            "D23-S08-(3,2)-P4",
            "D23-S08-(3,2)-P6",
            "D23-S08-(3,2)-P24",
            "D23-S08-(3,2)-P25",
        ),
        "layers": {
            "D23-S02-(5,1)-P13": (
                (5, 1),
                (2, 3),
                (6, 1),
                (0, 3),
            ),
            "D23-S08-(3,2)-P4": (
                (3, 2),
                (1, 4),
                (2, 1),
                (1, 2),
                (2, 1),
                (0, 2),
            ),
            "D23-S08-(3,2)-P6": (
                (3, 2),
                (1, 4),
                (2, 2),
                (1, 4),
                (2, 0),
            ),
            "D23-S08-(3,2)-P24": (
                (3, 2),
                (2, 3),
                (4, 2),
                (0, 5),
            ),
            "D23-S08-(3,2)-P25": (
                (3, 2),
                (2, 4),
                (4, 2),
                (0, 4),
            ),
        },
        "degrees": {
            "D23-S08-(3,2)-P6": {
                ("left", 0): (4,),
                ("left", 1): (5,),
                ("right", 0): (5,),
                ("right", 1): (5,),
            },
        },
    },
}

KEYS = tuple(
    (side, simple)
    for side in ("left", "right")
    for simple in range(2)
)
DEFAULT_DEGREES = {key: (5,) for key in KEYS}


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def tuple_layers(layers) -> tuple[tuple[int, int], ...]:
    return tuple(tuple(layer) for layer in layers)


def source_rows(dimension: int, reduction: dict) -> list[dict]:
    if dimension == 21:
        assert reduction["counts"] == {
            "input_profiles": 5,
            "structurally_impossible_profiles": 2,
            "solver_systems": 12,
            "solver_statuses": {"feasible": 12},
            "cbc_mismatches": 0,
            "left_survivors": 3,
            "right_survivors": 3,
            "two_sided_survivors": 3,
            "excluded_profiles": 2,
        }
        rows = [
            row
            for row in reduction["profiles"]
            if row["two_sided_survivor"]
        ]
        assert tuple(reduction["survivor_labels"]) == EXPECTED[21]["labels"]
        return rows

    counts = reduction["counts"]
    assert counts["base_filtration_survivors"] == 10
    assert counts["odd_overlap_survivors"] == 6
    assert counts["all_degree_structurally_impossible"] == 1
    assert counts["all_degree_overlap_survivors"] == 5
    assert counts["window_overlap_survivors"] == 5
    assert counts["odd_overlap"]["cbc_mismatches"] == 0
    assert counts["all_degree_overlap"]["cbc_mismatches"] == 0
    rows = [row for row in reduction["profiles"] if row["final_survivor"]]
    assert tuple(reduction["final_survivor_labels"]) == EXPECTED[23]["labels"]
    return rows


def recorded_degrees(dimension: int, row: dict) -> dict:
    screens = (
        row["simple_screens"]
        if dimension == 21
        else row["all_degree_overlap"]["simple_screens"]
    )
    answer = {
        (screen["side"], screen["simple"]): tuple(
            screen["feasible_terminal_degrees"]
        )
        for screen in screens
    }
    assert set(answer) == set(KEYS)
    expected = EXPECTED[dimension]["degrees"].get(
        row["label"],
        DEFAULT_DEGREES,
    )
    assert answer == expected
    return answer


def reconstruct_profiles(dimension: int, frontier_module) -> dict[str, dict]:
    rows = (
        frontier_module.profiles()
        if dimension == 21
        else frontier_module.enumerate_profiles()["profiles"]
    )
    return {row["label"]: row for row in rows}


def verify_dimension(dimension: int) -> dict:
    stem = f"rank-two-dimension{dimension}-gldim5"
    frontier_path = DATA / f"{stem}-frontier.json"
    reduction_path = DATA / (
        f"{stem}-all-degree-overlap.json"
        if dimension == 21
        else f"{stem}-overlap.json"
    )
    program_path = EXPERIMENTS / stem / "frontier.py"
    frontier = json.loads(frontier_path.read_text())
    reduction = json.loads(reduction_path.read_text())
    expected = EXPECTED[dimension]
    assert frontier["schema"] == expected["frontier_schema"]
    assert reduction["schema"] == expected["reduction_schema"]

    module = load_module(program_path, f"d{dimension}_frontier")
    reconstructed = reconstruct_profiles(dimension, module)
    rows = source_rows(dimension, reduction)
    assert tuple(row["label"] for row in rows) == expected["labels"]

    statuses = Counter()
    source_statuses = Counter()
    combination_rows = []
    for source in rows:
        label = source["label"]
        profile = reconstructed[label]
        layers = expected["layers"][label]
        assert tuple_layers(source["source_layers"]) == layers
        assert tuple_layers(profile["source_layers"]) == layers
        assert sum(map(sum, layers)) + 2 == dimension

        canonical = next(
            row for row in frontier["profiles"] if row["label"] == label
        )
        assert tuple_layers(canonical["source_layers"]) == layers
        assert tuple(map(tuple, canonical["cartan"])) == profile["cartan"]
        assert tuple(canonical["arrow_pair"]) == profile["arrow_pair"]
        assert canonical["profile_index"] == profile["profile_index"]
        cartan = profile["cartan"]
        assert sum(map(sum, cartan)) == dimension
        assert cartan[0][0] * cartan[1][1] - cartan[0][1] * cartan[1][0] == -1

        choices = recorded_degrees(dimension, source)
        for degrees in itertools.product(*(choices[key] for key in KEYS)):
            parts = {}
            for (side, simple), degree in zip(KEYS, degrees, strict=True):
                side_cartan, arrows, matrix_layers = module.side_data(
                    profile,
                    side,
                )
                system = build_finite_pd_filtration_system(
                    cartan=side_cartan,
                    arrows=arrows,
                    layers=matrix_layers,
                    simple=simple,
                    terminal_degree=degree,
                )
                if system is None:
                    raise AssertionError(
                        f"{label}: recorded feasible system disappeared"
                    )
                source_glpk = solve_filtration_system_glpk(system)
                source_cbc = solve_filtration_system_cbc(system)
                if source_glpk.status != source_cbc.status:
                    raise AssertionError(
                        f"{label}: source-system GLPK/CBC status mismatch"
                    )
                if source_glpk.status != "feasible":
                    raise AssertionError(
                        f"{label}: recorded feasible source system is "
                        f"{source_glpk.status}"
                    )
                source_statuses[source_glpk.status] += 1
                parts[side, simple] = system

            coupled = couple_ext_transpose_filtration_systems(parts)
            assert coupled.terminal_degree == max(degrees)
            glpk = solve_filtration_system_glpk(coupled)
            cbc = solve_filtration_system_cbc(coupled)
            if glpk.status != cbc.status:
                raise AssertionError(f"{label}: GLPK/CBC status mismatch")
            statuses[glpk.status] += 1
            combination_rows.append(
                {
                    "label": label,
                    "terminal_degrees": {
                        f"{side}_S{simple}": degree
                        for (side, simple), degree in zip(
                            KEYS,
                            degrees,
                            strict=True,
                        )
                    },
                    "zero_padding_used": any(
                        degree < max(degrees) for degree in degrees
                    ),
                    "status": glpk.status,
                    "variables": len(coupled.variables),
                    "constraints": len(coupled.constraints),
                }
            )

    expected_count = len(expected["labels"])
    assert len(combination_rows) == expected_count
    assert source_statuses == Counter({"feasible": 4 * expected_count})
    assert statuses == Counter({"infeasible": expected_count})
    return {
        "dimension": dimension,
        "frontier_schema": frontier["schema"],
        "reduction_schema": reduction["schema"],
        "profiles": len(rows),
        "terminal_degree_combinations": len(combination_rows),
        "source_system_rechecks": dict(sorted(source_statuses.items())),
        "statuses": dict(sorted(statuses.items())),
        "solver_disagreements": 0,
        "rows": combination_rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    dimensions = [verify_dimension(dimension) for dimension in (21, 23)]
    output = {
        "schema": "rank-two-d21-d23-ext-duality-closure-v1",
        "status": "verified-computationally",
        "scope": (
            "all terminal-degree combinations in the arbitrary-field "
            "rank-two dimension-21 and dimension-23 gldim<=5 frontiers "
            "of Claims 131 and 141"
        ),
        "conventions": {
            "module_sides": ["left", "right"],
            "simple_indices": [0, 1],
            "profile_layers": "source-indexed on the left",
            "betti_coupling": (
                "beta_n^L(i,j)=beta_n^R(j,i) in every degree, with zero "
                "beyond each recorded terminal degree"
            ),
        },
        "source": {
            "dimension_21": [
                "data/cartan-determinant-counterexample/"
                "rank-two-dimension21-gldim5-frontier.json",
                "data/cartan-determinant-counterexample/"
                "rank-two-dimension21-gldim5-all-degree-overlap.json",
            ],
            "dimension_23": [
                "data/cartan-determinant-counterexample/"
                "rank-two-dimension23-gldim5-frontier.json",
                "data/cartan-determinant-counterexample/"
                "rank-two-dimension23-gldim5-overlap.json",
            ],
        },
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension21-dimension23-ext-duality/verify.py "
            "--output data/cartan-determinant-counterexample/"
            "rank-two-dimension21-dimension23-ext-duality-closure.json"
        ),
        "software": {
            "python": platform.python_version(),
            "glpk": "5.0",
            "cbc": "2.10.7",
        },
        "counts": {
            "dimensions": 2,
            "profiles": sum(row["profiles"] for row in dimensions),
            "terminal_degree_combinations": sum(
                row["terminal_degree_combinations"] for row in dimensions
            ),
            "statuses": {
                "infeasible": sum(
                    row["statuses"]["infeasible"] for row in dimensions
                )
            },
            "solver_disagreements": 0,
        },
        "dimensions": dimensions,
    }
    assert output["counts"] == {
        "dimensions": 2,
        "profiles": 8,
        "terminal_degree_combinations": 8,
        "statuses": {"infeasible": 8},
        "solver_disagreements": 0,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        "verified D21/D23 arbitrary-field closure: all 8 Ext-coupled "
        "terminal-degree systems are infeasible"
    )


if __name__ == "__main__":
    main()
