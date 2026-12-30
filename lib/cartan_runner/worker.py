"""Isolated case worker for the Cartan runner."""

from __future__ import annotations

import argparse
import os
import signal
import threading
import time
import traceback
from pathlib import Path

from .config import config_from_dict
from .engine import execute_case
from .state import RESULT_SCHEMA, atomic_write_json, load_json, timestamp


def _watch_parent(expected_parent: int) -> None:
    """Terminate this isolated process group if its scheduler disappears."""

    while True:
        if os.getppid() != expected_parent:
            # Parent death has no graceful state to preserve. Killing the
            # whole isolated group also covers descendants that ignore TERM.
            os.killpg(os.getpgrp(), signal.SIGKILL)
            return
        time.sleep(0.25)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    request = load_json(args.request)
    expected_parent = int(request["parent_pid"])
    watcher = threading.Thread(
        target=_watch_parent,
        args=(expected_parent,),
        daemon=True,
    )
    watcher.start()
    config = config_from_dict(request["normalized_config"])
    case_id = str(request["case_id"])
    attempt = int(request["attempt"])
    work_dir = Path(request["work_dir"])
    started_at = timestamp()
    try:
        result = execute_case(config, config.case(case_id), work_dir)
    except BaseException as error:
        result = {
            "schema": RESULT_SCHEMA,
            "case_id": case_id,
            "mode": config.mode,
            "outcome": "error",
            "detail": f"{type(error).__name__}: {error}",
            "started_at": started_at,
            "finished_at": timestamp(),
            "traceback": traceback.format_exc(),
        }
    result["attempt"] = attempt
    atomic_write_json(args.output, result)


if __name__ == "__main__":
    main()
