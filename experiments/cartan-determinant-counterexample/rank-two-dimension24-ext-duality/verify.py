#!/usr/bin/env python3
"""Audit the complete Claim-140 D24 frontier by all-degree Ext transpose."""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import platform
import sys
import time
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FRONTIER_PROGRAM = (
    ROOT
    / "experiments/cartan-determinant-counterexample/"
    "rank-two-dimension24-gldim5/frontier.py"
)
OVERLAP_PROGRAM = (
    ROOT
    / "experiments/cartan-determinant-counterexample/"
    "rank-two-dimension24-gldim5/overlap.py"
)
FRONTIER_DATA = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension24-gldim5-frontier.json"
)
OVERLAP_DATA = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension24-gldim5-overlap.json"
)
EXPECTED_LABELS = (
    "D24-S01-(3,3)-P3",
    "D24-S04-(2,2)-P1",
    "D24-S04-(2,2)-P4",
    "D24-S04-(2,2)-P8",
    "D24-S04-(2,2)-P13",
    "D24-S04-(2,2)-P14",
    "D24-S04-(2,2)-P22",
    "D24-S04-(2,2)-P24",
    "D24-S04-(2,2)-P30",
    "D24-S04-(2,2)-P35",
    "D24-S04-(2,2)-P41",
    "D24-S04-(2,2)-P59",
    "D24-S04-(2,2)-P68",
    "D24-S04-(2,2)-P72",
    "D24-S04-(2,2)-P78",
    "D24-S04-(2,2)-P109",
    "D24-S04-(2,2)-P112",
    "D24-S04-(2,2)-P117",
    "D24-S04-(2,2)-P122",
    "D24-S04-(2,2)-P125",
    "D24-S04-(2,2)-P129",
    "D24-S04-(2,2)-P142",
    "D24-S05-(2,3)-P5",
    "D24-S05-(2,3)-P14",
    "D24-S05-(2,3)-P17",
    "D24-S05-(2,3)-P22",
    "D24-S05-(2,3)-P28",
    "D24-S05-(2,3)-P46",
    "D24-S05-(2,3)-P53",
    "D24-S05-(2,3)-P59",
    "D24-S05-(2,3)-P63",
    "D24-S05-(2,3)-P65",
    "D24-S05-(2,3)-P68",
    "D24-S05-(2,3)-P79",
    "D24-S05-(2,3)-P91",
    "D24-S05-(2,3)-P93",
    "D24-S05-(2,3)-P117",
    "D24-S05-(2,3)-P123",
    "D24-S05-(2,3)-P131",
    "D24-S05-(2,3)-P139",
    "D24-S05-(2,3)-P145",
    "D24-S05-(2,3)-P148",
    "D24-S05-(2,3)-P157",
    "D24-S06-(2,4)-P4",
    "D24-S06-(2,4)-P16",
    "D24-S06-(2,4)-P29",
    "D24-S06-(2,4)-P53",
    "D24-S06-(2,4)-P60",
    "D24-S06-(2,4)-P63",
    "D24-S08-(3,3)-P25",
    "D24-S08-(3,3)-P34",
)
EXPECTED_SURVIVORS = {
    "D24-S04-(2,2)-P1": (5, 4, 5, 4),
    "D24-S04-(2,2)-P13": (4, 5, 4, 5),
    "D24-S04-(2,2)-P14": (4, 5, 4, 5),
    "D24-S04-(2,2)-P22": (5, 4, 5, 4),
    "D24-S04-(2,2)-P30": (5, 4, 5, 4),
    "D24-S04-(2,2)-P109": (5, 4, 5, 4),
    "D24-S04-(2,2)-P112": (5, 4, 5, 4),
    "D24-S04-(2,2)-P117": (5, 4, 5, 4),
    "D24-S04-(2,2)-P142": (5, 4, 5, 4),
    "D24-S05-(2,3)-P93": (4, 5, 4, 5),
    "D24-S05-(2,3)-P117": (4, 5, 4, 5),
}
SYSTEM_KEYS = tuple(
    (side, simple)
    for side in ("left", "right")
    for simple in range(2)
)

sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    build_finite_pd_filtration_system,
    couple_ext_transpose_filtration_systems,
    solve_filtration_system_cbc,
    solve_filtration_system_glpk,
)


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load canonical program {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def tuple_matrix(matrix):
    return tuple(tuple(row) for row in matrix)


def tuple_layers(layers):
    return tuple(tuple_matrix(layer) for layer in layers)


def screen_map(stage: dict) -> dict[tuple[str, int], tuple[int, ...]]:
    rows = stage["simple_screens"]
    if tuple((row["side"], row["simple"]) for row in rows) != SYSTEM_KEYS:
        raise AssertionError("simple-screen labels or order changed")
    choices = {}
    for row in rows:
        feasible = tuple(row["feasible_terminal_degrees"])
        if not feasible or feasible != tuple(sorted(set(feasible))):
            raise AssertionError("terminal degrees are empty or noncanonical")
        statuses = {
            degree_row["terminal_degree"]: degree_row["status"]
            for degree_row in row["degrees"]
        }
        if tuple(
            degree for degree, status in statuses.items() if status == "feasible"
        ) != feasible:
            raise AssertionError("recorded degree rows disagree with feasible list")
        if any(degree not in range(1, 6) for degree in feasible):
            raise AssertionError("terminal degree is outside the Claim-140 bound")
        choices[row["side"], row["simple"]] = feasible
    return choices


def solve_pair(system):
    glpk = solve_filtration_system_glpk(system)
    cbc = solve_filtration_system_cbc(system)
    if glpk.status != cbc.status:
        raise AssertionError("GLPK/CBC status mismatch")
    return {
        "status": glpk.status,
        "glpk_seconds": glpk.seconds,
        "cbc_seconds": cbc.seconds,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.monotonic()

    frontier_source = json.loads(FRONTIER_DATA.read_text())
    overlap_source = json.loads(OVERLAP_DATA.read_text())
    assert (
        frontier_source["schema"]
        == "rank-two-dimension24-gldim5-filtration-frontier-v1"
    )
    assert (
        overlap_source["schema"]
        == "rank-two-dimension24-gldim5-overlap-frontier-v1"
    )
    assert frontier_source["counts"]["profiles"] == 722
    assert frontier_source["counts"]["two_sided_survivors"] == 143
    assert overlap_source["counts"]["base_filtration_survivors"] == 143
    assert overlap_source["counts"]["window_overlap_survivors"] == 51
    assert tuple(overlap_source["final_survivor_labels"]) == EXPECTED_LABELS

    frontier = load_module("d24_frontier", FRONTIER_PROGRAM)
    overlap = load_module("d24_overlap", OVERLAP_PROGRAM)
    generated = frontier.enumerate_profiles()["profiles"]
    if len(generated) != 722:
        raise AssertionError("canonical generator no longer has 722 profiles")
    generated_by_label = {row["label"]: row for row in generated}
    base_by_label = {
        row["label"]: row for row in frontier_source["profiles"]
    }
    if len(generated_by_label) != 722 or len(base_by_label) != 722:
        raise AssertionError("profile labels are not unique")

    final_rows = [
        row for row in overlap_source["profiles"] if row["final_survivor"]
    ]
    assert tuple(row["label"] for row in final_rows) == EXPECTED_LABELS
    status_counts = {
        "base": Counter(),
        "all_degree_capacity": Counter(),
    }
    solver_seconds = {
        "base_glpk": 0.0,
        "base_cbc": 0.0,
        "all_degree_capacity_glpk": 0.0,
        "all_degree_capacity_cbc": 0.0,
    }
    output_rows = []

    for row_index, recorded in enumerate(final_rows, start=1):
        label = recorded["label"]
        base = base_by_label[label]
        profile = generated_by_label[label]
        assert base["two_sided_survivor"]
        assert recorded["all_degree_overlap"]["two_sided_survivor"]
        assert recorded["window_overlap"]["two_sided_survivor"]
        assert tuple_matrix(recorded["cartan"]) == profile["cartan"]
        assert tuple(recorded["arrow_pair"]) == profile["arrow_pair"]
        assert recorded["profile_index"] == profile["profile_index"]
        assert tuple(map(tuple, recorded["source_layers"])) == tuple(
            profile["source_layers"]
        )
        assert tuple_matrix(base["cartan"]) == profile["cartan"]
        assert tuple(base["arrow_pair"]) == profile["arrow_pair"]
        assert tuple_matrix(base["arrows"]) == profile["arrows"]
        assert tuple(map(tuple, base["source_layers"])) == tuple(
            profile["source_layers"]
        )
        assert tuple_layers(base["matrix_layers"]) == profile["layers"]

        odd_choices = screen_map(recorded["odd_overlap"])
        degree_choices = screen_map(recorded["all_degree_overlap"])
        base_choices = screen_map({"simple_screens": base["simple_screens"]})
        for key in SYSTEM_KEYS:
            if not set(degree_choices[key]).issubset(odd_choices[key]):
                raise AssertionError("all-degree choice escaped odd stage")
            if not set(odd_choices[key]).issubset(base_choices[key]):
                raise AssertionError("odd choice escaped base stage")

        combinations = []
        for degrees in itertools.product(
            *(degree_choices[key] for key in SYSTEM_KEYS)
        ):
            base_parts = {}
            enriched_parts = {}
            for (side, simple), degree in zip(
                SYSTEM_KEYS,
                degrees,
                strict=True,
            ):
                cartan, arrows, layers = frontier.side_data(profile, side)
                system = build_finite_pd_filtration_system(
                    cartan=cartan,
                    arrows=arrows,
                    layers=layers,
                    simple=simple,
                    terminal_degree=degree,
                )
                if system is None:
                    raise AssertionError(
                        "a recorded feasible filtration system disappeared"
                    )
                base_parts[side, simple] = system
                capacity = tuple_matrix(
                    recorded["all_degree_overlap"][f"{side}_capacity"]
                )
                enriched_parts[side, simple] = (
                    overlap.with_all_degree_capacity(
                        system,
                        simple=simple,
                        capacity=capacity,
                    )
                )

            base_coupled = couple_ext_transpose_filtration_systems(base_parts)
            base_result = solve_pair(base_coupled)
            enriched_coupled = couple_ext_transpose_filtration_systems(
                enriched_parts
            )
            enriched_result = solve_pair(enriched_coupled)
            if (
                base_result["status"] == "infeasible"
                and enriched_result["status"] != "infeasible"
            ):
                raise AssertionError(
                    "adding overlap constraints restored feasibility"
                )
            status_counts["base"][base_result["status"]] += 1
            status_counts["all_degree_capacity"][
                enriched_result["status"]
            ] += 1
            solver_seconds["base_glpk"] += base_result["glpk_seconds"]
            solver_seconds["base_cbc"] += base_result["cbc_seconds"]
            solver_seconds["all_degree_capacity_glpk"] += enriched_result[
                "glpk_seconds"
            ]
            solver_seconds["all_degree_capacity_cbc"] += enriched_result[
                "cbc_seconds"
            ]
            combination = {
                "terminal_degrees": {
                    f"{side}_S{simple}": degree
                    for (side, simple), degree in zip(
                        SYSTEM_KEYS,
                        degrees,
                        strict=True,
                    )
                },
                "base": {
                    "status": base_result["status"],
                    "variables": len(base_coupled.variables),
                    "constraints": len(base_coupled.constraints),
                },
                "all_degree_capacity": {
                    "status": enriched_result["status"],
                    "variables": len(enriched_coupled.variables),
                    "constraints": len(enriched_coupled.constraints),
                },
            }
            combinations.append(combination)
        output_rows.append(
            {
                "label": label,
                "cartan": recorded["cartan"],
                "arrow_pair": recorded["arrow_pair"],
                "profile_index": recorded["profile_index"],
                "source_layers": recorded["source_layers"],
                "recorded_terminal_degree_choices": {
                    f"{side}_S{simple}": list(degree_choices[side, simple])
                    for side, simple in SYSTEM_KEYS
                },
                "combinations": combinations,
            }
        )
        print(
            f"[{row_index:02d}/51] {label}: "
            f"{len(combinations)} combinations",
            flush=True,
        )

    combination_count = sum(
        len(row["combinations"]) for row in output_rows
    )
    assert combination_count == 107
    for mode in ("base", "all_degree_capacity"):
        survivors = {
            row["label"]: tuple(
                combination["terminal_degrees"][
                    f"{side}_S{simple}"
                ]
                for side, simple in SYSTEM_KEYS
            )
            for row in output_rows
            for combination in row["combinations"]
            if combination[mode]["status"] == "feasible"
        }
        assert survivors == EXPECTED_SURVIVORS
    output = {
        "schema": "rank-two-dimension24-ext-duality-frontier-v1",
        "status": "verified-computationally",
        "scope": (
            "every recorded joint terminal-degree combination in the "
            "51 arbitrary-field Claim-140 D24 gldim<=5 profiles"
        ),
        "field_scope": "arbitrary",
        "conventions": {
            "module_sides": ["left", "right"],
            "simple_indices": [0, 1],
            "profile_layers": "source-indexed on the left",
            "betti_coupling": (
                "beta_n^L(i,j)=beta_n^R(j,i), with zero beyond each "
                "recorded terminal degree"
            ),
            "base_system": (
                "maintained all-stage finite-pd filtration system"
            ),
            "supplemental_system": (
                "the base system plus the recorded all-degree overlap "
                "relation-capacity bounds"
            ),
            "glpk_witness_mode": (
                "full parsed feasible witnesses, including wrapped "
                "long-name rows"
            ),
        },
        "sources": {
            "frontier_program": str(FRONTIER_PROGRAM.relative_to(ROOT)),
            "overlap_program": str(OVERLAP_PROGRAM.relative_to(ROOT)),
            "frontier_data": str(FRONTIER_DATA.relative_to(ROOT)),
            "overlap_data": str(OVERLAP_DATA.relative_to(ROOT)),
        },
        "software": {
            "python": platform.python_version(),
            "glpk": "5.0",
            "cbc": "2.10.7",
        },
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension24-ext-duality/verify.py --output "
            "data/cartan-determinant-counterexample/"
            "rank-two-dimension24-ext-duality-frontier.json"
        ),
        "counts": {
            "profiles": len(output_rows),
            "terminal_degree_combinations": combination_count,
            "base_statuses": dict(sorted(status_counts["base"].items())),
            "all_degree_capacity_statuses": dict(
                sorted(status_counts["all_degree_capacity"].items())
            ),
            "solver_disagreements": 0,
        },
        "solver_seconds": solver_seconds,
        "wall_seconds": time.monotonic() - started,
        "rows": output_rows,
    }
    assert output["counts"] == {
        "profiles": 51,
        "terminal_degree_combinations": 107,
        "base_statuses": {"feasible": 11, "infeasible": 96},
        "all_degree_capacity_statuses": {
            "feasible": 11,
            "infeasible": 96,
        },
        "solver_disagreements": 0,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
