"""Bounded subprocess scheduler for resumable Cartan-runner cases."""

from __future__ import annotations

import json
import os
import shutil
import signal
import subprocess
import sys
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import IO

from .config import load_config
from .report import write_reports
from .state import (
    RESULT_SCHEMA,
    RunLock,
    atomic_write_json,
    initialize_manifest,
    load_json,
    save_manifest,
    timestamp,
)


ROOT = Path(__file__).resolve().parents[2]


@dataclass
class RunningJob:
    case_id: str
    attempt: int
    process: subprocess.Popen
    result_path: Path
    log_stream: IO[str]
    started_monotonic: float
    peak_rss_mib: float = 0.0


def _proc_status(pid: int) -> tuple[int, int] | None:
    try:
        lines = (Path("/proc") / str(pid) / "status").read_text().splitlines()
    except (FileNotFoundError, ProcessLookupError, PermissionError):
        return None
    parent = None
    rss_kib = 0
    for line in lines:
        if line.startswith("PPid:"):
            parent = int(line.split()[1])
        elif line.startswith("VmRSS:"):
            rss_kib = int(line.split()[1])
    return None if parent is None else (parent, rss_kib)


def _process_tree_rss_mib(root_pid: int) -> float:
    rows = {}
    for entry in Path("/proc").iterdir():
        if not entry.name.isdigit():
            continue
        status = _proc_status(int(entry.name))
        if status is not None:
            rows[int(entry.name)] = status
    descendants = {root_pid}
    changed = True
    while changed:
        changed = False
        for pid, (parent, _rss) in rows.items():
            if pid not in descendants and parent in descendants:
                descendants.add(pid)
                changed = True
    return sum(rows.get(pid, (0, 0))[1] for pid in descendants) / 1024


def _terminate(job: RunningJob) -> None:
    process_group = job.process.pid
    try:
        os.killpg(process_group, signal.SIGTERM)
    except ProcessLookupError:
        return
    deadline = time.monotonic() + 2
    while time.monotonic() < deadline:
        try:
            os.killpg(process_group, 0)
        except ProcessLookupError:
            break
        time.sleep(0.05)
    else:
        try:
            os.killpg(process_group, signal.SIGKILL)
        except ProcessLookupError:
            pass
    if job.process.poll() is None:
        try:
            job.process.wait(timeout=2)
        except subprocess.TimeoutExpired:
            job.process.kill()
            job.process.wait()


def _synthetic_result(
    *,
    case_id: str,
    mode: str,
    outcome: str,
    detail: str,
    elapsed_seconds: float | None,
) -> dict[str, object]:
    return {
        "schema": RESULT_SCHEMA,
        "case_id": case_id,
        "mode": mode,
        "outcome": outcome,
        "detail": detail,
        "seconds": elapsed_seconds,
        "finished_at": timestamp(),
        "stages": [],
    }


def _complete_row(
    *,
    run_dir: Path,
    manifest: dict,
    case_id: str,
    result: dict,
    elapsed: float,
    peak_rss_mib: float,
) -> None:
    row = manifest["cases"][case_id]
    outcome = result["outcome"]
    row["state"] = (
        "error"
        if outcome == "error"
        else ("parked" if outcome == "inconclusive" else "completed")
    )
    row["outcome"] = outcome
    row["finished_at"] = timestamp()
    row["elapsed_seconds"] = elapsed
    row["peak_observed_rss_mib"] = round(peak_rss_mib, 3)
    row["detail"] = result.get("detail")
    result.setdefault("attempt", row.get("active_attempt"))
    result["scheduler"] = {
        "elapsed_seconds": elapsed,
        "peak_observed_rss_mib": round(peak_rss_mib, 3),
    }
    atomic_write_json(run_dir / row["result"], result)
    row["active_attempt"] = None
    row["active_result"] = None
    row["worker_pid"] = None
    save_manifest(run_dir, manifest)


def _requeue_active_row(row: dict, detail: str) -> None:
    row["state"] = "queued"
    row["outcome"] = None
    row["started_at"] = None
    row["finished_at"] = None
    row["active_attempt"] = None
    row["active_result"] = None
    row["worker_pid"] = None
    row["detail"] = detail


def _cleanup_running(
    *,
    run_dir: Path,
    manifest: dict,
    running: dict[str, RunningJob],
    detail: str,
) -> list[BaseException]:
    """Terminate all known process groups and checkpoint them as queued."""

    errors: list[BaseException] = []
    active = list(running.items())
    for case_id, job in active:
        try:
            _terminate(job)
        except BaseException as error:
            errors.append(error)
        try:
            job.log_stream.close()
        except BaseException as error:
            errors.append(error)
        _requeue_active_row(manifest["cases"][case_id], detail)
        running.pop(case_id, None)
    if active:
        try:
            save_manifest(run_dir, manifest)
            write_reports(run_dir, manifest)
        except BaseException as error:
            errors.append(error)
    return errors


def _park_queued(
    *,
    run_dir: Path,
    manifest: dict,
    detail: str,
) -> None:
    for case_id, row in manifest["cases"].items():
        if row["state"] != "queued":
            continue
        result = _synthetic_result(
            case_id=case_id,
            mode=manifest["mode"],
            outcome="inconclusive",
            detail=detail,
            elapsed_seconds=None,
        )
        _complete_row(
            run_dir=run_dir,
            manifest=manifest,
            case_id=case_id,
            result=result,
            elapsed=0.0,
            peak_rss_mib=0.0,
        )


def run(
    *,
    config_path: Path,
    run_dir: Path,
    allow_frontier: bool = False,
    retry_errors: bool = False,
) -> dict[str, object]:
    """Run or resume a checked configuration."""

    config = load_config(config_path)
    if config.mode == "frontier" and not allow_frontier:
        raise ValueError(
            "frontier configurations require the explicit --allow-frontier flag"
        )
    run_dir = run_dir.resolve()
    with RunLock(run_dir / ".run.lock") as run_lock:
        manifest = initialize_manifest(
            run_dir=run_dir,
            config=config,
            config_source=config_path,
            retry_errors=retry_errors,
        )
        resources = config.resources
        worker_limit = min(
            resources.workers,
            max(1, int(resources.memory_budget_gib // resources.per_job_memory_gib)),
        )
        running: dict[str, RunningJob] = {}
        candidate_found = resources.stop_on_candidate and any(
            row.get("outcome") == "candidate" for row in manifest["cases"].values()
        )
        previous_handlers: dict[int, object] = {}
        interrupted_by: int | None = None

        def interrupt_handler(signal_number, _frame):
            nonlocal interrupted_by
            interrupted_by = signal_number
            raise KeyboardInterrupt

        if threading.current_thread() is threading.main_thread():
            previous_handlers = {
                signal_number: signal.getsignal(signal_number)
                for signal_number in (signal.SIGINT, signal.SIGTERM)
            }
            for signal_number in previous_handlers:
                signal.signal(signal_number, interrupt_handler)

        try:
            while True:
                queued = [
                    case.id
                    for case in config.cases
                    if manifest["cases"][case.id]["state"] == "queued"
                ]
                if not queued and not running:
                    break

                free_gib = shutil.disk_usage(run_dir).free / (1024**3)
                disk_guard = free_gib < resources.min_free_disk_gib
                disk_detail = (
                    "disk guard: "
                    f"{free_gib:.2f} GiB free is below "
                    f"{resources.min_free_disk_gib:.2f} GiB"
                )
                if disk_guard and not running:
                    _park_queued(
                        run_dir=run_dir,
                        manifest=manifest,
                        detail=f"{disk_detail} before launch",
                    )
                    break

                while (
                    queued
                    and len(running) < worker_limit
                    and not disk_guard
                    and not candidate_found
                ):
                    case_id = queued.pop(0)
                    row = manifest["cases"][case_id]
                    attempt = int(row["attempts"]) + 1
                    job_dir = run_dir / "jobs" / case_id / f"attempt-{attempt:04d}"
                    request_path = job_dir / "request.json"
                    result_path = job_dir / "result.json"
                    log_path = run_dir / "logs" / case_id / f"attempt-{attempt:04d}.log"
                    job_dir.mkdir(parents=True, exist_ok=True)
                    atomic_write_json(
                        request_path,
                        {
                            "case_id": case_id,
                            "attempt": attempt,
                            "parent_pid": os.getpid(),
                            "work_dir": str(job_dir / "work"),
                            "normalized_config": config.to_dict(),
                        },
                    )
                    row["state"] = "launching"
                    row["attempts"] = attempt
                    row["active_attempt"] = attempt
                    row["active_result"] = str(result_path.relative_to(run_dir))
                    row["log"] = str(log_path.relative_to(run_dir))
                    row["started_at"] = timestamp()
                    row["detail"] = None
                    save_manifest(run_dir, manifest)

                    process = None
                    log_stream = None
                    try:
                        log_path.parent.mkdir(parents=True, exist_ok=True)
                        log_stream = log_path.open("a")
                        process = subprocess.Popen(
                            [
                                sys.executable,
                                "-m",
                                "lib.cartan_runner.worker",
                                "--request",
                                str(request_path),
                                "--output",
                                str(result_path),
                            ],
                            cwd=ROOT,
                            stdout=log_stream,
                            stderr=subprocess.STDOUT,
                            start_new_session=True,
                            pass_fds=(run_lock.fileno(),),
                        )
                        job = RunningJob(
                            case_id=case_id,
                            attempt=attempt,
                            process=process,
                            result_path=result_path,
                            log_stream=log_stream,
                            started_monotonic=time.monotonic(),
                        )
                        running[case_id] = job
                        row["state"] = "running"
                        row["worker_pid"] = process.pid
                        save_manifest(run_dir, manifest)
                    except BaseException:
                        if process is not None:
                            temporary_job = RunningJob(
                                case_id=case_id,
                                attempt=attempt,
                                process=process,
                                result_path=result_path,
                                log_stream=log_stream,
                                started_monotonic=time.monotonic(),
                            )
                            _terminate(temporary_job)
                        if log_stream is not None:
                            log_stream.close()
                        running.pop(case_id, None)
                        _requeue_active_row(
                            row,
                            "worker launch failed; case requeued",
                        )
                        try:
                            save_manifest(run_dir, manifest)
                        except BaseException:
                            pass
                        raise

                rss_by_case = {}
                for case_id, job in running.items():
                    rss = _process_tree_rss_mib(job.process.pid)
                    job.peak_rss_mib = max(job.peak_rss_mib, rss)
                    rss_by_case[case_id] = rss

                resource_kills: dict[str, str] = {}
                if disk_guard:
                    resource_kills.update(
                        (case_id, f"{disk_detail} while running") for case_id in running
                    )
                for case_id, rss in rss_by_case.items():
                    if rss > resources.per_job_memory_gib * 1024:
                        resource_kills.setdefault(
                            case_id,
                            (
                                f"per-job memory guard: {rss:.1f} MiB exceeds "
                                f"{resources.per_job_memory_gib * 1024:.1f} MiB"
                            ),
                        )
                total_rss = sum(rss_by_case.values())
                if total_rss > resources.memory_budget_gib * 1024 and rss_by_case:
                    largest = max(rss_by_case, key=rss_by_case.get)
                    resource_kills.setdefault(
                        largest,
                        (
                            f"global memory guard: {total_rss:.1f} MiB exceeds "
                            f"{resources.memory_budget_gib * 1024:.1f} MiB"
                        ),
                    )

                now = time.monotonic()
                for case_id, job in list(running.items()):
                    elapsed = now - job.started_monotonic
                    detail = resource_kills.get(case_id)
                    if detail is None and elapsed > resources.job_timeout_seconds:
                        detail = (
                            "job timeout after "
                            f"{resources.job_timeout_seconds:.1f} seconds"
                        )
                    if detail is not None:
                        _terminate(job)
                        job.log_stream.close()
                        result = _synthetic_result(
                            case_id=case_id,
                            mode=config.mode,
                            outcome="inconclusive",
                            detail=detail,
                            elapsed_seconds=elapsed,
                        )
                        _complete_row(
                            run_dir=run_dir,
                            manifest=manifest,
                            case_id=case_id,
                            result=result,
                            elapsed=elapsed,
                            peak_rss_mib=job.peak_rss_mib,
                        )
                        del running[case_id]
                        continue

                    return_code = job.process.poll()
                    if return_code is None:
                        continue
                    _terminate(job)
                    job.log_stream.close()
                    if return_code != 0 or not job.result_path.exists():
                        result = _synthetic_result(
                            case_id=case_id,
                            mode=config.mode,
                            outcome="error",
                            detail=(
                                f"worker exited {return_code} without a valid result"
                            ),
                            elapsed_seconds=elapsed,
                        )
                    else:
                        try:
                            result = load_json(job.result_path)
                            if (
                                result.get("schema") != RESULT_SCHEMA
                                or result.get("case_id") != case_id
                                or result.get("attempt") != job.attempt
                                or result.get("outcome")
                                not in {
                                    "closed",
                                    "candidate",
                                    "inconclusive",
                                    "error",
                                }
                            ):
                                raise ValueError(
                                    "invalid or stale worker result fields"
                                )
                        except (ValueError, json.JSONDecodeError) as error:
                            result = _synthetic_result(
                                case_id=case_id,
                                mode=config.mode,
                                outcome="error",
                                detail=f"invalid worker result: {error}",
                                elapsed_seconds=elapsed,
                            )
                    _complete_row(
                        run_dir=run_dir,
                        manifest=manifest,
                        case_id=case_id,
                        result=result,
                        elapsed=elapsed,
                        peak_rss_mib=job.peak_rss_mib,
                    )
                    del running[case_id]
                    if result["outcome"] == "candidate" and resources.stop_on_candidate:
                        candidate_found = True

                if candidate_found:
                    for case_id, job in list(running.items()):
                        elapsed = time.monotonic() - job.started_monotonic
                        _terminate(job)
                        job.log_stream.close()
                        result = _synthetic_result(
                            case_id=case_id,
                            mode=config.mode,
                            outcome="inconclusive",
                            detail=("stopped after another case produced a candidate"),
                            elapsed_seconds=elapsed,
                        )
                        _complete_row(
                            run_dir=run_dir,
                            manifest=manifest,
                            case_id=case_id,
                            result=result,
                            elapsed=elapsed,
                            peak_rss_mib=job.peak_rss_mib,
                        )
                        del running[case_id]
                    _park_queued(
                        run_dir=run_dir,
                        manifest=manifest,
                        detail=(
                            "not launched because another case produced a candidate"
                        ),
                    )
                    break

                if running:
                    time.sleep(resources.poll_seconds)

            return write_reports(run_dir, manifest)
        finally:
            active_exception = sys.exc_info()[0] is not None
            detail = (
                f"scheduler interrupted by signal {interrupted_by}; case requeued"
                if interrupted_by is not None
                else "scheduler exited unexpectedly; case requeued"
            )
            cleanup_errors = _cleanup_running(
                run_dir=run_dir,
                manifest=manifest,
                running=running,
                detail=detail,
            )
            for signal_number, handler in previous_handlers.items():
                try:
                    signal.signal(signal_number, handler)
                except BaseException as error:
                    cleanup_errors.append(error)
            if cleanup_errors and not active_exception:
                raise RuntimeError("runner cleanup failed") from cleanup_errors[0]
