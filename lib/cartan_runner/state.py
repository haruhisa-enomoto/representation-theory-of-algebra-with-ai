"""Atomic operational state for resumable Cartan-runner jobs."""

from __future__ import annotations

import fcntl
import json
import os
from datetime import datetime
from pathlib import Path
from typing import IO

from .models import RunnerConfig


STATE_SCHEMA = "cartan-runner-manifest-v1"
RESULT_SCHEMA = "cartan-runner-case-result-v1"
OUTCOMES = {"closed", "candidate", "inconclusive", "error"}


class RunLockError(RuntimeError):
    """A run directory is already owned by another live process."""


def timestamp() -> str:
    """Return a timezone-aware local timestamp."""

    return datetime.now().astimezone().isoformat(timespec="seconds")


def atomic_write_json(path: Path, payload: object) -> None:
    """Install one JSON file atomically without content hashing."""

    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.tmp-{os.getpid()}")
    encoder = json.JSONEncoder(indent=2, sort_keys=True, allow_nan=False)
    try:
        with temporary.open("w") as stream:
            stream.writelines(encoder.iterencode(payload))
            stream.write("\n")
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()


def atomic_write_text(path: Path, text: str) -> None:
    """Install one text file atomically."""

    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.tmp-{os.getpid()}")
    try:
        temporary.write_text(text)
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()


def load_json(path: Path) -> dict:
    """Load one JSON object."""

    payload = json.loads(path.read_text())
    if not isinstance(payload, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return payload


class RunLock:
    """Exclusive nonblocking lock for a run directory."""

    def __init__(self, path: Path):
        self.path = path
        self.stream: IO[str] | None = None

    def __enter__(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.stream = self.path.open("a+")
        try:
            fcntl.flock(
                self.stream.fileno(),
                fcntl.LOCK_EX | fcntl.LOCK_NB,
            )
        except BlockingIOError as error:
            self.stream.close()
            self.stream = None
            raise RunLockError(f"another runner owns {self.path.parent}") from error
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if self.stream is not None:
            # Do not explicitly unlock: workers inherit this open-file
            # description, so close-on-last-reference is the hard-parent
            # safety barrier against overlapping resumed attempts.
            self.stream.close()
            self.stream = None

    def fileno(self) -> int:
        """Return the held descriptor for inheritance by worker processes."""

        if self.stream is None:
            raise RuntimeError("run lock is not held")
        return self.stream.fileno()


def _case_row(case_id: str) -> dict[str, object]:
    return {
        "id": case_id,
        "state": "queued",
        "attempts": 0,
        "outcome": None,
        "result": f"jobs/{case_id}/result.json",
        "log": f"logs/{case_id}.log",
        "active_attempt": None,
        "active_result": None,
        "worker_pid": None,
        "started_at": None,
        "finished_at": None,
        "elapsed_seconds": None,
        "peak_observed_rss_mib": 0.0,
        "detail": None,
    }


def initialize_manifest(
    *,
    run_dir: Path,
    config: RunnerConfig,
    config_source: Path,
    retry_errors: bool,
) -> dict:
    """Create or resume a manifest after exact normalized-config comparison."""

    run_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = run_dir / "manifest.json"
    normalized = json.loads(json.dumps(config.to_dict(), allow_nan=False))
    if not manifest_path.exists():
        created = timestamp()
        manifest = {
            "schema": STATE_SCHEMA,
            "run_name": config.run_name,
            "mode": config.mode,
            "config_source": str(config_source.resolve()),
            "normalized_config": normalized,
            "created_at": created,
            "updated_at": created,
            "cases": {case.id: _case_row(case.id) for case in config.cases},
        }
        atomic_write_json(
            run_dir / "resolved-config.json",
            normalized,
        )
        atomic_write_json(manifest_path, manifest)
        return manifest

    manifest = load_json(manifest_path)
    if manifest.get("schema") != STATE_SCHEMA:
        raise ValueError("run directory contains an unknown manifest schema")
    if manifest.get("normalized_config") != normalized:
        raise ValueError(
            "run directory belongs to a different normalized configuration"
        )
    expected_cases = {case.id for case in config.cases}
    recorded_cases = set(manifest.get("cases", {}))
    if recorded_cases != expected_cases:
        raise ValueError("manifest case set disagrees with the configuration")

    changed = False
    for case_id, row in manifest["cases"].items():
        for key, default in {
            "active_attempt": None,
            "active_result": None,
            "worker_pid": None,
        }.items():
            if key not in row:
                row[key] = default
                changed = True
        if row["state"] in {"launching", "running"}:
            row["state"] = "queued"
            row["detail"] = "requeued after an interrupted invocation"
            row["started_at"] = None
            row["active_attempt"] = None
            row["active_result"] = None
            row["worker_pid"] = None
            changed = True
        if row["state"] in {"completed", "error", "parked"}:
            result_path = run_dir / row["result"]
            valid = False
            if result_path.exists():
                try:
                    result = load_json(result_path)
                    valid = (
                        result.get("schema") == RESULT_SCHEMA
                        and result.get("case_id") == case_id
                        and result.get("outcome") in OUTCOMES
                    )
                except (ValueError, json.JSONDecodeError):
                    valid = False
            if not valid:
                row["state"] = "queued"
                row["outcome"] = None
                row["detail"] = "requeued because the result was missing or invalid"
                row["finished_at"] = None
                row["active_attempt"] = None
                row["active_result"] = None
                row["worker_pid"] = None
                changed = True
            elif row["state"] == "error" and retry_errors:
                row["state"] = "queued"
                row["outcome"] = None
                row["detail"] = "explicitly requeued by --retry-errors"
                row["finished_at"] = None
                row["active_attempt"] = None
                row["active_result"] = None
                row["worker_pid"] = None
                changed = True
    if changed:
        manifest["updated_at"] = timestamp()
        atomic_write_json(manifest_path, manifest)
    return manifest


def save_manifest(run_dir: Path, manifest: dict) -> None:
    """Atomically checkpoint the parent-owned manifest."""

    manifest["updated_at"] = timestamp()
    atomic_write_json(run_dir / "manifest.json", manifest)
