"""Command-line interface for the Cartan finite-stratum runner."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .config import load_config
from .report import build_summary, write_reports
from .scheduler import run
from .state import load_json


def _plan(config_path: Path) -> dict[str, object]:
    config = load_config(config_path)
    return {
        "schema": "cartan-runner-plan-v1",
        "run_name": config.run_name,
        "mode": config.mode,
        "case_count": len(config.cases),
        "profile_count": len(config.profiles),
        "cases": [
            {
                "id": case.id,
                "stages": [
                    {
                        "id": stage.id,
                        "kind": stage.kind,
                        "variant": stage.variant,
                        "profile": stage.profile,
                        "adapter": stage.adapter,
                        "control": stage.control,
                    }
                    for stage in case.stages
                ],
            }
            for case in config.cases
        ],
        "resources": config.to_dict()["resources"],
        "note": ("plan validates only; it does not launch replay or frontier work"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    plan = subparsers.add_parser("plan", help="validate without running")
    plan.add_argument("config", type=Path)

    replay = subparsers.add_parser("replay", help="run a replay configuration")
    replay.add_argument("config", type=Path)
    replay.add_argument("--run-dir", type=Path, required=True)
    replay.add_argument("--retry-errors", action="store_true")

    execute = subparsers.add_parser("run", help="run or resume a configuration")
    execute.add_argument("config", type=Path)
    execute.add_argument("--run-dir", type=Path, required=True)
    execute.add_argument("--allow-frontier", action="store_true")
    execute.add_argument("--retry-errors", action="store_true")

    status = subparsers.add_parser("status", help="show current run state")
    status.add_argument("run_dir", type=Path)

    report = subparsers.add_parser("report", help="rebuild run summaries")
    report.add_argument("run_dir", type=Path)

    args = parser.parse_args()
    if args.command == "plan":
        payload = _plan(args.config)
    elif args.command in {"run", "replay"}:
        config = load_config(args.config)
        if args.command == "replay" and config.mode != "replay":
            raise ValueError("the replay command refuses frontier configurations")
        payload = run(
            config_path=args.config,
            run_dir=args.run_dir,
            allow_frontier=(args.command == "run" and args.allow_frontier),
            retry_errors=args.retry_errors,
        )
    else:
        run_dir = args.run_dir.resolve()
        manifest = load_json(run_dir / "manifest.json")
        payload = (
            write_reports(run_dir, manifest)
            if args.command == "report"
            else build_summary(run_dir, manifest)
        )
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
