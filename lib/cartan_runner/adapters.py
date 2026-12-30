"""Checked QPA controls and historical replay adapters."""

from __future__ import annotations

import json
import subprocess
import sys
import time
from importlib.metadata import version
from pathlib import Path

from lib.bounded_global_dimension_qpa import bounded_right_global_dimension


ROOT = Path(__file__).resolve().parents[2]


def _run(command: list[str], *, work_dir: Path) -> dict[str, object]:
    work_dir.mkdir(parents=True, exist_ok=True)
    sequence = len(tuple(work_dir.glob("command-*.log"))) + 1
    log_path = work_dir / f"command-{sequence:02d}.log"
    started = time.perf_counter()
    with log_path.open("w") as log_stream:
        completed = subprocess.run(
            command,
            cwd=ROOT,
            text=True,
            stdout=log_stream,
            stderr=subprocess.STDOUT,
            check=False,
        )
    elapsed = time.perf_counter() - started
    with log_path.open("rb") as log_stream:
        log_stream.seek(0, 2)
        size = log_stream.tell()
        log_stream.seek(max(0, size - 8000))
        tail = log_stream.read().decode(errors="replace")
    if completed.returncode:
        raise RuntimeError(
            f"replay command failed with exit code {completed.returncode}:\n{tail}"
        )
    return {
        "argv": command,
        "seconds": elapsed,
        "stdout_tail": tail[-4000:],
        "stdout_log": str(log_path),
        "work_dir": str(work_dir),
    }


def _script(relative: str, *arguments: object) -> list[str]:
    return [
        sys.executable,
        str(ROOT / relative),
        *(str(argument) for argument in arguments),
    ]


def _load(path: Path) -> dict:
    return json.loads(path.read_text())


def _d22_numerical(work_dir: Path) -> dict[str, object]:
    output = work_dir / "frontier.json"
    command = _run(
        _script(
            "experiments/cartan-determinant-counterexample/"
            "rank-two-dimension22-gldim5/frontier.py",
            "--output",
            output,
        ),
        work_dir=work_dir,
    )
    data = _load(output)
    expected = {
        "labeled_cartans": 8,
        "cartan_orbits": 2,
        "normalized_states": 3,
        "profiles": 10,
        "systems": 200,
        "preinfeasible": 40,
        "solver_calls": 160,
        "solver_statuses": {"infeasible": 156, "feasible": 4},
        "cbc_mismatches": 0,
        "left_survivors": 0,
        "right_survivors": 2,
        "two_sided_survivors": 0,
    }
    if data.get("counts") != expected:
        raise RuntimeError("D22 numerical replay counts changed")
    return {
        "decision": "closed",
        "adapter": "d22-numerical",
        "scope": "complete normalized dimension-22 gldim<=5 numerical box",
        "counts": expected,
        "commands": [command],
    }


def _gf2_cost_command(
    *,
    output: Path,
    labels: tuple[str, ...],
) -> list[str]:
    command = _script(
        "experiments/cartan-determinant-counterexample/"
        "rank-two-dimension23-gldim5/gf2_cost.py",
        "--dimension",
        24,
        "--overlap",
        ROOT / "data/cartan-determinant-counterexample/"
        "rank-two-dimension24-gldim5-overlap.json",
        "--output",
        output,
        "--materialize-limit",
        20_000,
        "--orbit-work-limit",
        100_000,
    )
    for label in labels:
        command.extend(["--include-label", label])
    return command


def _d24_empty(work_dir: Path) -> dict[str, object]:
    output = work_dir / "empty.json"
    labels = (
        "D24-S04-(2,2)-P8",
        "D24-S04-(2,2)-P109",
    )
    commands = [
        _run(
            _gf2_cost_command(output=output, labels=labels),
            work_dir=work_dir,
        ),
        _run(
            _script(
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension24-gldim5/verify_gf2_empty.py",
                "--input",
                output,
            ),
            work_dir=work_dir,
        ),
    ]
    return {
        "decision": "closed",
        "adapter": "d24-empty-p8-p109",
        "scope": "complete binary homogeneous covers for D24 P8 and P109",
        "commands": commands,
    }


def _d24_p142(work_dir: Path) -> dict[str, object]:
    homogeneous = work_dir / "homogeneous.json"
    census = work_dir / "census.json"
    cycles = work_dir / "cycles.json"
    label = "D24-S04-(2,2)-P142"
    commands = [
        _run(
            _gf2_cost_command(output=homogeneous, labels=(label,)),
            work_dir=work_dir,
        ),
        _run(
            _script(
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension24-gldim5/p142/census.py",
                "--homogeneous",
                homogeneous,
                "--output",
                census,
            ),
            work_dir=work_dir,
        ),
        _run(
            _script(
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension24-gldim5/p142/cycle_qpa.py",
                "--homogeneous",
                homogeneous,
                "--census",
                census,
                "--output",
                cycles,
            ),
            work_dir=work_dir,
        ),
        _run(
            _script(
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension24-gldim5/p142/verify.py",
                "--homogeneous",
                homogeneous,
                "--census",
                census,
                "--cycles",
                cycles,
            ),
            work_dir=work_dir,
        ),
    ]
    return {
        "decision": "closed",
        "adapter": "d24-p142",
        "scope": "all 140 P142 tail-gauge classes over GF(2)",
        "commands": commands,
        "counts": _load(census)["counts"],
    }


def _d25_p18(work_dir: Path) -> dict[str, object]:
    cost = work_dir / "cost.json"
    closure = work_dir / "closure.json"
    progress = work_dir / "progress.json"
    label = "D25-S14-(3,1)-P18"
    commands = [
        _run(
            _script(
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension25-p18-gf2/cover_cost.py",
                "--label",
                label,
                "--output",
                cost,
            ),
            work_dir=work_dir,
        ),
        _run(
            _script(
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension25-p18-gf2/complete.py",
                "--cost",
                cost,
                "--output",
                closure,
                "--progress",
                progress,
            ),
            work_dir=work_dir,
        ),
    ]
    data = _load(closure)
    if (
        data.get("label") != label
        or not data.get("complete")
        or data.get("candidate") is not None
        or data.get("outcome") != "full_box_closed_for_global_dimension_at_most_5"
        or data.get("counts", {}).get("raw_tail_assignments") != 128
        or data.get("counts", {}).get("filtered_isomorphism_orbits") != 1
    ):
        raise RuntimeError("D25 P18 replay outcome changed")
    return {
        "decision": "closed",
        "adapter": "d25-p18",
        "scope": "complete binary D25 P18 presentation cover",
        "commands": commands,
        "counts": data["counts"],
    }


def _d25_p2_method0(work_dir: Path) -> dict[str, object]:
    cost = work_dir / "cost.json"
    closure = work_dir / "closure.json"
    progress = work_dir / "progress.json"
    label = "D25-S12-(2,2)-P2"
    commands = [
        _run(
            _script(
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension25-p2-gf2/stagewise_cost.py",
                "--label",
                label,
                "--output",
                cost,
            ),
            work_dir=work_dir,
        ),
        _run(
            _script(
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension25-p2-gf2/complete.py",
                "--cost",
                cost,
                "--output",
                closure,
                "--progress",
                progress,
            ),
            work_dir=work_dir,
        ),
        _run(
            _script(
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension25-p2-gf2/verify.py",
                "--input",
                closure,
            ),
            work_dir=work_dir,
        ),
    ]
    data = _load(closure)
    return {
        "decision": "closed",
        "adapter": "d25-p2-method0",
        "scope": "complete binary D25 P2 presentation-first cover",
        "commands": commands,
        "counts": data["counts"],
    }


_ADAPTER_FUNCTIONS = {
    "d22-numerical": _d22_numerical,
    "d24-empty-p8-p109": _d24_empty,
    "d24-p142": _d24_p142,
    "d25-p18": _d25_p18,
    "d25-p2-method0": _d25_p2_method0,
}


def run_replay_adapter(adapter: str, work_dir: Path) -> dict[str, object]:
    """Run one repository-checked historical replay adapter."""

    try:
        function = _ADAPTER_FUNCTIONS[adapter]
    except KeyError as error:
        raise ValueError(f"unknown replay adapter: {adapter}") from error
    work_dir.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    result = function(work_dir)
    result["seconds"] = time.perf_counter() - started
    return result


def _control_quotient(control: str, prime: int):
    import qpa

    field = qpa.Field.prime(prime)
    if control == "a2-path":
        parent = qpa.PathAlgebra(
            field,
            qpa.Quiver.indexed(2, [(1, 2, "a")]),
        )
        return parent.quotient([]), 1, ([1, 0], [0, 1])
    if control == "radical-square-zero-a4":
        parent = qpa.PathAlgebra(
            field,
            qpa.Quiver.indexed(
                4,
                [(1, 2, "a"), (2, 3, "b"), (3, 4, "c")],
            ),
        )
        a = parent.generator("a")
        b = parent.generator("b")
        c = parent.generator("c")
        return (
            parent.quotient([a * b, b * c]),
            3,
            ([3, 2, 1, 0], [0, 1, 2, 3]),
        )
    if control == "two-cycle-one-relation":
        parent = qpa.PathAlgebra(
            field,
            qpa.Quiver.indexed(2, [(1, 2, "a"), (2, 1, "b")]),
        )
        return (
            parent.quotient([parent.generator("a") * parent.generator("b")]),
            2,
            ([2, 1], [2, 1]),
        )
    if control == "radical-square-zero-two-cycle":
        parent = qpa.PathAlgebra(
            field,
            qpa.Quiver.indexed(2, [(1, 2, "a"), (2, 1, "b")]),
        )
        a = parent.generator("a")
        b = parent.generator("b")
        return parent.quotient([a * b, b * a]), None, (None, None)
    raise ValueError(f"unknown QPA control: {control}")


def _finite_pds(result) -> list[int]:
    return [row.projective_dimension for row in result.finite_resolutions]


def run_qpa_control(
    *,
    control: str,
    prime: int,
    bound: int,
    expected: str,
) -> dict[str, object]:
    """Recompute one small known algebra on both module sides."""

    import qpa

    started = time.perf_counter()
    quotient, expected_gldim, expected_pds = _control_quotient(control, prime)
    right = bounded_right_global_dimension(quotient, bound=bound)
    opposite = bounded_right_global_dimension(quotient.opposite(), bound=bound)
    for side, result in (("right", right), ("left_via_opposite", opposite)):
        if result.status != expected:
            raise RuntimeError(
                f"{control} {side} returned {result.status}, expected {expected}"
            )
    if expected_gldim is not None:
        if (
            right.global_dimension != expected_gldim
            or opposite.global_dimension != expected_gldim
            or _finite_pds(right) != expected_pds[0]
            or _finite_pds(opposite) != expected_pds[1]
        ):
            raise RuntimeError(f"{control} projective dimensions changed")
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    return {
        "schema": "cartan-runner-qpa-control-v1",
        "decision": "closed",
        "control": control,
        "field": f"GF({prime})",
        "bound": bound,
        "dimension": int(quotient.dimension()),
        "qpa_row_projective_cartan": algebra.cartan_matrix(),
        "right": right.to_dict(),
        "left_via_opposite": opposite.to_dict(),
        "seconds": time.perf_counter() - started,
        "engine": {
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "api": "Python binding import qpa",
            "module_side": "right and opposite-right",
        },
    }
