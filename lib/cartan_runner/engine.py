"""Case-pipeline execution inside an isolated runner worker."""

from __future__ import annotations

import platform
import shutil
import subprocess
import time
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from .models import CaseSpec, RunnerConfig
from .state import RESULT_SCHEMA, timestamp


def _package_version(package: str) -> str | None:
    try:
        return version(package)
    except PackageNotFoundError:
        return None


def _command_version(command: str, *arguments: str) -> str | None:
    executable = shutil.which(command)
    if executable is None:
        return None
    completed = subprocess.run(
        [executable, *arguments],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
        timeout=10,
    )
    lines = [line.strip() for line in completed.stdout.splitlines() if line.strip()]
    return " | ".join(lines[:3]) or None


def execute_case(
    config: RunnerConfig,
    case: CaseSpec,
    work_dir: Path,
) -> dict[str, object]:
    """Execute a case pipeline until closure, candidate, or obstruction."""

    started_at = timestamp()
    started = time.perf_counter()
    stage_results = []
    outcome = None
    detail = None
    for index, stage in enumerate(case.stages):
        stage_dir = work_dir / f"{index + 1:02d}-{stage.id}"
        stage_dir.mkdir(parents=True, exist_ok=True)
        stage_started = time.perf_counter()
        if stage.kind == "route1":
            from .route1 import run_route1

            assert stage.profile is not None
            result = run_route1(
                config.profile(stage.profile),
                stage,
                artifact_directory=stage_dir,
            )
        elif stage.kind == "qpa-control":
            from .adapters import run_qpa_control

            assert stage.control is not None
            assert stage.prime is not None
            assert stage.bound is not None
            assert stage.expected is not None
            result = run_qpa_control(
                control=stage.control,
                prime=stage.prime,
                bound=stage.bound,
                expected=stage.expected,
            )
        elif stage.kind == "replay-adapter":
            from .adapters import run_replay_adapter

            if config.mode != "replay":
                raise ValueError("historical adapters are replay-only")
            assert stage.adapter is not None
            result = run_replay_adapter(stage.adapter, stage_dir)
        else:  # strict configuration validation guards this branch
            raise AssertionError(stage.kind)
        decision = result.get("decision")
        if decision not in {
            "closed",
            "candidate",
            "continue",
            "inconclusive",
            "error",
        }:
            raise RuntimeError(
                f"stage {stage.id} returned invalid decision {decision!r}"
            )
        stage_results.append(
            {
                "id": stage.id,
                "kind": stage.kind,
                "seconds": time.perf_counter() - stage_started,
                "work_directory": str(stage_dir),
                "result": result,
            }
        )
        if decision == "closed":
            outcome = "closed"
            detail = f"closed by stage {stage.id}"
            break
        if decision == "candidate":
            outcome = "candidate"
            detail = f"candidate returned by stage {stage.id}"
            break
        if decision in {"inconclusive", "error"}:
            outcome = decision
            detail = f"{decision} at stage {stage.id}"
            break
        if index == len(case.stages) - 1:
            outcome = "inconclusive"
            detail = (
                f"stage {stage.id} survived and no complete next stage was configured"
            )

    if outcome is None:
        raise RuntimeError("case pipeline ended without an outcome")
    software = {
        "python": platform.python_version(),
        "qpa-rust": _package_version("qpa-rust"),
        "z3-solver": _package_version("z3-solver"),
        "glpk": _command_version("glpsol", "--version"),
        "cbc": _command_version("cbc", "-version"),
    }
    return {
        "schema": RESULT_SCHEMA,
        "case_id": case.id,
        "description": case.description,
        "mode": config.mode,
        "outcome": outcome,
        "detail": detail,
        "started_at": started_at,
        "finished_at": timestamp(),
        "seconds": time.perf_counter() - started,
        "stages": stage_results,
        "software": software,
    }
