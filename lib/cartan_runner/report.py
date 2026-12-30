"""Compact JSON and Markdown summaries for runner state."""

from __future__ import annotations

import collections
from pathlib import Path

from .state import atomic_write_json, atomic_write_text, load_json, timestamp


def build_summary(run_dir: Path, manifest: dict) -> dict[str, object]:
    """Build a compact summary from the parent manifest and case results."""

    rows = []
    outcomes = collections.Counter()
    states = collections.Counter()
    for case_id, row in manifest["cases"].items():
        states[row["state"]] += 1
        outcome = row.get("outcome")
        if outcome is not None:
            outcomes[outcome] += 1
        result_path = run_dir / row["result"]
        terminal = row["state"] in {"completed", "error", "parked"}
        result = load_json(result_path) if terminal and result_path.exists() else None
        rows.append(
            {
                "case_id": case_id,
                "state": row["state"],
                "outcome": outcome,
                "elapsed_seconds": row.get("elapsed_seconds"),
                "peak_observed_rss_mib": row.get("peak_observed_rss_mib"),
                "detail": row.get("detail"),
                "result": row["result"] if result is not None else None,
                "stage_count": (
                    len(result.get("stages", [])) if result is not None else 0
                ),
            }
        )
    return {
        "schema": "cartan-runner-summary-v1",
        "run_name": manifest["run_name"],
        "mode": manifest["mode"],
        "updated_at": timestamp(),
        "state_counts": dict(sorted(states.items())),
        "outcome_counts": dict(sorted(outcomes.items())),
        "cases": rows,
    }


def _seconds(value: object) -> str:
    if isinstance(value, (int, float)):
        return f"{float(value):.3f}"
    return "-"


def _markdown(summary: dict[str, object]) -> str:
    lines = [
        f"# Cartan runner: {summary['run_name']}",
        "",
        f"Mode: `{summary['mode']}`",
        "",
        "| Case | State | Outcome | Seconds | Peak RSS MiB | Detail |",
        "|---|---|---|---:|---:|---|",
    ]
    for row in summary["cases"]:
        detail = str(row.get("detail") or "").replace("|", "\\|")
        lines.append(
            "| `{case_id}` | `{state}` | `{outcome}` | {seconds} | "
            "{rss} | {detail} |".format(
                case_id=row["case_id"],
                state=row["state"],
                outcome=row.get("outcome") or "-",
                seconds=_seconds(row.get("elapsed_seconds")),
                rss=_seconds(row.get("peak_observed_rss_mib")),
                detail=detail,
            )
        )
    lines.extend(
        [
            "",
            "Timeouts, resource guards, and capped projections are "
            "`inconclusive`; they are never counted as closures.",
            "",
        ]
    )
    return "\n".join(lines)


def write_reports(run_dir: Path, manifest: dict) -> dict[str, object]:
    """Install the current compact JSON and Markdown summaries."""

    summary = build_summary(run_dir, manifest)
    atomic_write_json(run_dir / "summary.json", summary)
    atomic_write_text(run_dir / "summary.md", _markdown(summary))
    return summary
