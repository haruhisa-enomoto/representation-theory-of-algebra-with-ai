#!/usr/bin/env python3
"""Verify the compact runner validation and benchmark artifact."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_runner.config import load_config  # noqa: E402
from lib.cartan_runner.state import load_json  # noqa: E402


DEFAULT_INPUT = (
    ROOT / "data/cartan-determinant-counterexample/"
    "cartan-runner-validation-benchmark-v1.json"
)
CONFIGS = Path(__file__).resolve().parent / "configs"


def _case_result(run_dir: Path, case_id: str) -> dict:
    manifest = load_json(run_dir / "manifest.json")
    row = manifest["cases"][case_id]
    assert row["state"] == "completed"
    return load_json(run_dir / row["result"])


def _verify_run(
    run_dir: Path,
    config_name: str,
    expected_cases: int,
) -> dict:
    config = load_config(CONFIGS / config_name)
    manifest = load_json(run_dir / "manifest.json")
    normalized = json.loads(json.dumps(config.to_dict()))
    assert manifest["normalized_config"] == normalized
    assert len(manifest["cases"]) == expected_cases
    assert all(row["state"] == "completed" for row in manifest["cases"].values())
    assert all(row["outcome"] == "closed" for row in manifest["cases"].values())
    return manifest


def _verify_runner_outputs(
    replay_run: Path,
    regression_run: Path,
    benchmark_run: Path,
) -> None:
    _verify_run(replay_run, "replay-v1.toml", 12)
    _verify_run(regression_run, "full-regression.toml", 2)
    _verify_run(benchmark_run, "benchmark-p2.toml", 4)

    d22 = _case_result(replay_run, "historical-d22-numerical")
    d22_counts = d22["stages"][0]["result"]["counts"]
    assert d22_counts["profiles"] == 10
    assert d22_counts["systems"] == 200
    assert d22_counts["preinfeasible"] == 40
    assert d22_counts["solver_statuses"] == {
        "infeasible": 156,
        "feasible": 4,
    }
    assert d22_counts["two_sided_survivors"] == 0
    assert d22_counts["cbc_mismatches"] == 0

    p142 = _case_result(replay_run, "historical-d24-p142")
    p142_counts = p142["stages"][0]["result"]["counts"]
    assert p142_counts["tail_gauge_cover_classes"] == 140
    assert p142_counts["truncated_dimension_distribution"]["24"] == 138
    assert (
        sum(
            p142_counts["exclusive_categories"][key]
            for key in (
                "path_length_graded",
                "positive_weight",
                "saorin_guard_only",
            )
        )
        == 135
    )
    assert p142_counts["qpa_residual_gauge_classes"] == 3

    p18 = _case_result(regression_run, "historical-d25-p18")
    p18_counts = p18["stages"][0]["result"]["counts"]
    assert p18_counts["raw_tail_assignments"] == 128
    assert p18_counts["filtered_isomorphism_orbits"] == 1

    projection = _case_result(regression_run, "historical-d25-p2-projection")
    projection_stage = projection["stages"][0]
    projection_result = projection_stage["result"]
    assert projection_result["metrics"]["projection_points"] == 261
    projection_row = projection_result["terminal_rows"][0]
    assert projection_row["projection_complete"] is True
    assert projection_row["survivor_count"] == 0
    artifact_path = (
        Path(projection_stage["work_directory"]) / projection_row["projection_artifact"]
    )
    artifact = load_json(artifact_path)
    assert len(artifact["points"]) == 261
    assert artifact["survivor_indices"] == []

    benchmark_results = {
        case_id: _case_result(benchmark_run, case_id)
        for case_id in (
            "method0-presentation-first",
            "route1a-full-projection",
            "route1b-direct",
            "route1c-lazy",
        )
    }
    method0 = benchmark_results["method0-presentation-first"]
    projected = benchmark_results["route1a-full-projection"]
    direct = benchmark_results["route1b-direct"]
    lazy = benchmark_results["route1c-lazy"]
    assert projected["stages"][0]["result"]["metrics"]["projection_points"] == 261
    assert direct["stages"][0]["result"]["metrics"]["solver_calls"] == 1
    assert lazy["stages"][0]["result"]["metrics"]["cuts_added"] == 1
    assert (
        direct["scheduler"]["elapsed_seconds"]
        < projected["scheduler"]["elapsed_seconds"]
        < method0["scheduler"]["elapsed_seconds"]
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--replay-run", type=Path)
    parser.add_argument("--regression-run", type=Path)
    parser.add_argument("--benchmark-run", type=Path)
    args = parser.parse_args()
    supplied_runs = (
        args.replay_run,
        args.regression_run,
        args.benchmark_run,
    )
    if any(path is not None for path in supplied_runs) and not all(
        path is not None for path in supplied_runs
    ):
        parser.error("supply all three run directories or none")
    data = json.loads(args.input.read_text())

    assert data["schema"] == "cartan-runner-validation-benchmark-v1"
    assert data["status"] == "verified-computationally"
    validation = data["validation"]
    assert validation["case_count"] == 12
    assert validation["outcome_distribution"] == {"closed": 12}
    assert len(validation["qpa_controls"]) == 4
    assert {tuple(row["fields"]) for row in validation["qpa_controls"]} == {
        ("GF(2)", "GF(3)")
    }
    assert validation["historical_replays"]["D22_numerical"] == {
        "profiles": 10,
        "systems": 200,
        "preinfeasible": 40,
        "infeasible": 156,
        "feasible_one_sided": 4,
        "two_sided_survivors": 0,
        "glpk_cbc_mismatches": 0,
    }
    assert validation["historical_replays"]["D24_P142"] == {
        "tail_gauge_cover_classes": 140,
        "target_dimension_classes": 138,
        "structurally_closed_target_classes": 135,
        "qpa_cycle_residuals": 3,
    }
    assert validation["full_regression"]["D25_P2_projection"] == {
        "projection_points": 261,
        "retained_artifact_points": 261,
        "complete": True,
        "cut_survivors": 0,
        "outcome": "closed",
    }

    rows = {row["method"]: row for row in data["benchmark"]["rows"]}
    assert set(rows) == {
        "Method 0 presentation-first",
        "Route 1A full projection",
        "Route 1B direct bounds",
        "Route 1C lazy certified cuts",
    }
    assert all(row["outcome"] == "closed" for row in rows.values())
    assert rows["Route 1A full projection"]["projection_points"] == 261
    assert rows["Route 1C lazy certified cuts"]["certified_cuts_added"] == 1
    direct = rows["Route 1B direct bounds"]
    assert direct["solver_calls"] == 1
    assert (
        direct["end_to_end_seconds"]
        < rows["Route 1A full projection"]["end_to_end_seconds"]
        < rows["Method 0 presentation-first"]["end_to_end_seconds"]
    )
    audit = data["benchmark"]["optimization_audit"]
    assert audit["direct_end_to_end_seconds_after"] < (
        audit["direct_end_to_end_seconds_before"] / 10
    )
    assert data["software"]["rust_used_for_runner"] is False
    assert data["resource_policy"]["recommended_initial_workers"] == 3
    assert data["runner_safety"]["hard_parent_death"] == (
        "worker group killed and inherited lock verified"
    )

    replay = load_config(CONFIGS / "replay-v1.toml")
    benchmark = load_config(CONFIGS / "benchmark-p2.toml")
    regression = load_config(CONFIGS / "full-regression.toml")
    frontier = load_config(CONFIGS / "frontier-d25-route1.toml")
    assert (replay.mode, benchmark.mode, regression.mode) == (
        "replay",
        "replay",
        "replay",
    )
    assert frontier.mode == "frontier"
    assert all(
        stage.kind == "route1" for case in frontier.cases for stage in case.stages
    )

    if all(path is not None for path in supplied_runs):
        _verify_runner_outputs(*supplied_runs)
        print(
            "verified from runner outputs: 12-case replay, P18/P2 full "
            "regression, four-way P2 comparison, and retained projection "
            "artifact; frontier configuration is Route-1-only"
        )
    else:
        print(
            "verified internal consistency of the compact artifact and all "
            "maintained configurations; pass the three --*-run directories "
            "to derive the validation checks from fresh runner outputs"
        )


if __name__ == "__main__":
    main()
