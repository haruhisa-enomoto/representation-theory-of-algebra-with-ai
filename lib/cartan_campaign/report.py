"""Compact owner-facing report generation for autonomous Cartan runs."""

from __future__ import annotations

from collections import Counter


def _profile_outcomes(row: dict[str, object]) -> tuple[Counter, int]:
    profiles = row.get("profiles", {})
    if not isinstance(profiles, dict):
        return Counter(), 0
    outcomes = Counter(
        profile.get("outcome")
        for profile in profiles.values()
        if isinstance(profile, dict)
        and profile.get("finished") is True
        and isinstance(profile.get("outcome"), str)
    )
    return outcomes, sum(outcomes.values())


def build_summary(manifest: dict[str, object]) -> dict[str, object]:
    request = manifest.get("request")
    dimensions = manifest.get("dimensions")
    if not isinstance(request, dict) or not isinstance(dimensions, dict):
        raise ValueError("campaign manifest has malformed request or dimensions")
    min_dimension = request.get("min_dimension")
    max_dimension = request.get("max_dimension")
    if (
        not isinstance(min_dimension, int)
        or isinstance(min_dimension, bool)
        or not isinstance(max_dimension, int)
        or isinstance(max_dimension, bool)
    ):
        raise ValueError("campaign manifest has malformed dimension bounds")

    rows = []
    dimension_outcomes = Counter()
    aggregate_profile_outcomes = Counter()
    profile_total = 0
    profile_visited = 0
    dimension_visited = 0
    censuses_reused = 0
    exact_profiles_reused = 0
    presentation_covers_reused = 0
    finite_candidates_reused = 0
    run_status = manifest.get("status")
    for dimension in range(min_dimension, max_dimension + 1):
        state = dimensions.get(str(dimension))
        if not isinstance(state, dict):
            rows.append(
                {
                    "dimension": dimension,
                    "outcome": "pending",
                    "method": None,
                    "profile_count": 0,
                    "profiles_visited": 0,
                    "profiles_pending": None,
                    "profile_outcomes": {},
                    "profile_scan_complete": False,
                    "detail": None,
                }
            )
            dimension_outcomes["pending"] += 1
            continue

        dimension_visited += 1
        if state.get("finished") is not True:
            outcome = (
                "running"
                if run_status == "running"
                else ("interrupted" if run_status == "interrupted" else "pending")
            )
        else:
            outcome = state.get("outcome")
            if not isinstance(outcome, str):
                outcome = "parked"
        dimension_outcomes[outcome] += 1
        outcomes, visited = _profile_outcomes(state)
        aggregate_profile_outcomes.update(outcomes)
        if state.get("census_source") == "shared-cache":
            censuses_reused += 1
        count = state.get("profile_count", 0)
        if not isinstance(count, int) or isinstance(count, bool) or count < 0:
            count = 0
        profile_total += count
        profile_visited += visited
        profiles = state.get("profiles", {})
        if isinstance(profiles, dict):
            for profile in profiles.values():
                reuse = profile.get("reuse") if isinstance(profile, dict) else None
                kind = reuse.get("kind") if isinstance(reuse, dict) else None
                if kind == "exact-profile-result":
                    exact_profiles_reused += 1
                elif kind == "presentation-cover":
                    presentation_covers_reused += 1
                elif kind == "finite-candidate":
                    finite_candidates_reused += 1
        complete_profile_count = (
            sum(
                isinstance(profile, dict) and profile.get("scan_complete") is True
                for profile in profiles.values()
            )
            if isinstance(profiles, dict)
            else 0
        )
        rows.append(
            {
                "dimension": dimension,
                "outcome": outcome,
                "method": state.get("method"),
                "profile_count": count,
                "profiles_visited": visited,
                "profiles_scan_complete": complete_profile_count,
                "profiles_pending": max(0, count - complete_profile_count),
                "profile_outcomes": dict(sorted(outcomes.items())),
                "profile_scan_complete": state.get("profile_scan_complete") is True,
                "detail": state.get("detail"),
            }
        )

    dimension_requested = max_dimension - min_dimension + 1
    scan_complete = dimension_visited == dimension_requested and all(
        row.get("profile_scan_complete") is True for row in rows
    )
    return {
        "schema": "cartan-campaign-summary-v2",
        "status": manifest["status"],
        "outcome": manifest.get("outcome"),
        "scan_complete": scan_complete,
        "request": request,
        "run_dir": manifest["run_dir"],
        "execution": manifest.get(
            "execution",
            {
                "qpa_workers": 1,
                "qpa_parallelism": "sequential",
            },
        ),
        "shared_cache": manifest.get("shared_cache", {"enabled": False}),
        "reuse": {
            "censuses": censuses_reused,
            "exact_profile_results": exact_profiles_reused,
            "presentation_covers": presentation_covers_reused,
            "finite_candidates": finite_candidates_reused,
        },
        "counts": {
            "dimensions_requested": dimension_requested,
            "dimensions_visited": dimension_visited,
            "dimensions_pending": dimension_requested - dimension_visited,
            "dimensions_closed": dimension_outcomes["closed"],
            "dimensions_candidate": dimension_outcomes["candidate"],
            "dimensions_parked": dimension_outcomes["parked"],
            "dimensions_running": dimension_outcomes["running"],
            "dimensions_interrupted": dimension_outcomes["interrupted"],
            "profiles_total": profile_total,
            "profiles_visited": profile_visited,
            "profiles_scan_complete": sum(
                int(row.get("profiles_scan_complete", 0)) for row in rows
            ),
            "profiles_pending": max(
                0,
                profile_total
                - sum(int(row.get("profiles_scan_complete", 0)) for row in rows),
            ),
            "profiles_closed": aggregate_profile_outcomes["closed"],
            "profiles_candidate": aggregate_profile_outcomes["candidate"],
            "profiles_parked": aggregate_profile_outcomes["parked"],
            "profiles_error": aggregate_profile_outcomes["error"],
        },
        "dimensions": rows,
        "candidate": manifest.get("candidate"),
    }


def markdown_summary(summary: dict[str, object]) -> str:
    request = summary["request"]
    counts = summary["counts"]
    reuse = summary.get("reuse", {})
    execution = summary.get("execution", {})
    lines = [
        "# Binary two-simple Cartan hunt",
        "",
        f"State: `{summary['status']}`.",
    ]
    if summary["status"] == "finished":
        lines.append(f"Final outcome: `{summary['outcome']}`.")
    elif summary["status"] == "interrupted":
        lines.append(
            "The previous invocation was interrupted; repeat the same command "
            "to resume it."
        )
    lines.extend(
        [
            "",
            (
                f"QPA workers: {execution.get('qpa_workers', 1)} "
                f"({execution.get('qpa_parallelism', 'sequential')})."
            ),
            "",
            (
                "Scope: split-basic algebras over `GF(2)`, two simples, "
                "determinant `-1`, algebra "
                f"dimensions `{request['min_dimension']}.."
                f"{request['max_dimension']}`, global dimension at most "
                f"`{request['global_dimension_bound']}`."
            ),
            "",
            (
                f"Dimensions: {counts['dimensions_visited']}/"
                f"{counts['dimensions_requested']} visited; "
                f"{counts['dimensions_closed']} closed, "
                f"{counts['dimensions_candidate']} candidate, "
                f"{counts['dimensions_parked']} parked, "
                f"{counts['dimensions_running']} running, "
                f"{counts['dimensions_interrupted']} interrupted, "
                f"{counts['dimensions_pending']} pending."
            ),
            "",
            f"Exact box scan complete: `{'yes' if summary['scan_complete'] else 'no'}`.",
            "",
            (
                f"Discovered profiles: {counts['profiles_visited']} processed, "
                f"{counts['profiles_scan_complete']}/"
                f"{counts['profiles_total']} fully scanned; "
                f"{counts['profiles_closed']} closed, "
                f"{counts['profiles_candidate']} candidate, "
                f"{counts['profiles_parked']} parked, "
                f"{counts['profiles_error']} error, "
                f"{counts['profiles_pending']} pending."
            ),
            "",
            (
                "Cross-request reuse: "
                f"{reuse.get('censuses', 0)} censuses, "
                f"{reuse.get('exact_profile_results', 0)} exact profile results, "
                f"{reuse.get('presentation_covers', 0)} presentation covers, "
                f"{reuse.get('finite_candidates', 0)} finite candidates."
            ),
            "",
            "| Dimension | Outcome | Method | Profiles | Scan complete | Detail |",
            "|---:|---|---|---:|---|---|",
        ]
    )
    for row in summary["dimensions"]:
        detail = str(row.get("detail") or "").replace("|", "\\|")
        profile_count = row.get("profile_count", 0)
        profiles_visited = row.get("profiles_visited", 0)
        profiles = (
            "unknown"
            if row.get("profiles_pending") is None
            else f"{profiles_visited}/{profile_count}"
        )
        complete = "yes" if row.get("profile_scan_complete") else "no"
        lines.append(
            f"| {row['dimension']} | {row['outcome']} | "
            f"{row.get('method') or ''} | {profiles} | {complete} | "
            f"{detail} |"
        )
    if summary.get("candidate") is not None:
        lines.extend(
            [
                "",
                "A QPA-verified candidate was found. Its exact presentation "
                "and bounded-resolution certificate are in the referenced "
                "candidate checkpoint.",
            ]
        )
    else:
        lines.extend(
            [
                "",
                "`parked` means an explicitly configured coverage cap was "
                "reached; it is never counted as closure. Operational failures "
                "stop the invocation and are retried on the next invocation.",
            ]
        )
    return "\n".join(lines) + "\n"
