from __future__ import annotations

import argparse
import itertools
import json
import tempfile
from collections import Counter
from pathlib import Path
from typing import Any

from .broad_monomial_peck_census import (
    GeneratedCase,
    arrow_label,
    canonical_key,
    classify_interest,
    connected_underlying,
    display_path,
    length_two_paths,
    make_config,
    relation_label,
)
from .qpa_pipeline_lib import (
    REPO_ROOT,
    apply_exact_strong_sperner,
    build_payload,
    monomial_string_certificate,
    run_gap_config,
    run_sage_strong_sperner,
    should_run_exact_peck,
    write_payload,
)


DEFAULT_DATA_OUT = REPO_ROOT / "data" / "minimal_monomial_counterexample_search.json"
DEFAULT_RESULT_OUT = REPO_ROOT / "results" / "minimal_monomial_counterexample_search.md"


def all_relation_subsets(paths: list[Any], include_empty: bool) -> list[tuple[Any, ...]]:
    subsets: list[tuple[Any, ...]] = []
    start = 0 if include_empty else 1
    for mask in range(start, 1 << len(paths)):
        subsets.append(tuple(path for index, path in enumerate(paths) if mask & (1 << index)))
    return subsets


def generate_all_cases(
    *,
    min_vertices: int,
    max_vertices: int,
    min_arrows: int,
    max_arrows: int,
    include_empty_relations: bool,
    connected_only: bool,
) -> tuple[list[GeneratedCase], dict[str, int]]:
    cases: list[GeneratedCase] = []
    seen: set[Any] = set()
    stats = Counter()

    for vertices in range(min_vertices, max_vertices + 1):
        possible_arrows = [
            (source, target)
            for source in range(1, vertices + 1)
            for target in range(1, vertices + 1)
            if source != target
        ]
        for arrow_count in range(min_arrows, min(max_arrows, len(possible_arrows)) + 1):
            for arrow_subset in itertools.combinations(possible_arrows, arrow_count):
                arrows = tuple(sorted(arrow_subset))
                if connected_only and not connected_underlying(vertices, arrows):
                    stats["disconnected_skipped"] += 1
                    continue
                paths = length_two_paths(arrows)
                for relations in all_relation_subsets(paths, include_empty_relations):
                    stats["raw_cases"] += 1
                    key = (vertices, canonical_key(vertices, arrows, tuple(relations)))
                    if key in seen:
                        stats["isomorphic_skipped"] += 1
                        continue
                    seen.add(key)
                    cases.append(
                        GeneratedCase(
                            case=f"minimal_m{vertices}_{len(cases) + 1:04d}",
                            vertices=vertices,
                            arrow_pairs=arrows,
                            relation_paths=tuple(relations),
                        )
                    )
    stats["unique_cases"] = len(cases)
    return cases, dict(stats)


def exact_if_needed(payload: dict[str, Any], exact_peck: str, max_exact_closed_sets: int) -> dict[str, Any]:
    if not should_run_exact_peck(payload, exact_peck):
        return payload
    if payload.get("closed_set_count", 0) > max_exact_closed_sets:
        payload["peck_method"] = "exact_skipped_closed_set_cap"
        payload["peck_status"] = "rank_ok_but_strong_sperner_unknown"
        payload["exact_peck_skipped_reason"] = f"closed_set_count>{max_exact_closed_sets}"
        return payload

    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as input_handle:
        input_path = Path(input_handle.name)
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as data_handle:
        sage_data_out = Path(data_handle.name)
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as result_handle:
        sage_result_out = Path(result_handle.name)
    try:
        write_payload(payload, input_path)
        analysis = run_sage_strong_sperner(input_path, sage_data_out, sage_result_out)
        return apply_exact_strong_sperner(payload, analysis)
    finally:
        input_path.unlink(missing_ok=True)
        sage_data_out.unlink(missing_ok=True)
        sage_result_out.unlink(missing_ok=True)


def compact_payload(payload: dict[str, Any]) -> dict[str, Any]:
    compact = dict(payload)
    compact.pop("raw_gap_output", None)
    if payload.get("peck") is False:
        return compact
    for key in [
        "closed_sets_bitmasks",
        "trace_top_masks",
        "dependency_edges",
        "local_trace_top_data",
        "strong_sperner_k_results",
    ]:
        compact.pop(key, None)
    return compact


def scan_cases(
    cases: list[GeneratedCase],
    *,
    max_modules: int,
    timeout_seconds: int,
    exact_peck: str,
    max_exact_closed_sets: int,
    verbose: bool,
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    rows: list[dict[str, Any]] = []
    stats = Counter()
    certified_cases: list[tuple[GeneratedCase, dict[str, Any]]] = []

    for case in cases:
        config = make_config(case, max_modules)
        certificate = monomial_string_certificate(config)
        if certificate.get("representation_finite_by_string_no_band"):
            certified_cases.append((case, certificate))
            stats["string_no_band_certified"] += 1
        else:
            stats["prefilter_skipped"] += 1

    for index, (case, certificate) in enumerate(certified_cases, start=1):
        config = make_config(case, max_modules)
        if verbose:
            print(
                f"[{index}/{len(certified_cases)}] {config['case']} "
                f"v={config['vertices']} arrows={len(config['arrows'])} relations={len(config['relations'])}",
                flush=True,
            )
        string_module_count = certificate.get("string_module_count")
        if string_module_count is not None and int(string_module_count) > max_modules:
            payload = {
                "case": config["case"],
                "config": config,
                "gap_status": "skip",
                "skip_reason": f"SKIP\tmodule_count_gt_max\tstring_module_count={string_module_count}",
                "monomial_string_certificate": certificate,
            }
        else:
            status, output = run_gap_config(config, timeout_seconds)
            try:
                payload = build_payload(
                    config,
                    output if status == "ok" else "",
                    gap_status=status,
                    gap_output_tail=output[-4000:] if status != "ok" else None,
                )
                if payload.get("gap_status") == "ok":
                    payload = exact_if_needed(payload, exact_peck, max_exact_closed_sets)
            except Exception as exc:
                payload = {
                    "case": config["case"],
                    "config": config,
                    "gap_status": "analysis_error",
                    "error": str(exc),
                    "gap_output_tail": output[-4000:],
                }
        payload["family"] = "minimal_monomial_string_no_band"
        payload["interest"] = classify_interest(payload)
        rows.append(compact_payload(payload))

    stats["scanned_cases"] = len(rows)
    stats["gap_ok"] = sum(1 for row in rows if row.get("gap_status") == "ok")
    stats["non_peck"] = sum(1 for row in rows if row.get("peck") is False)
    stats["unresolved"] = sum(1 for row in rows if row.get("gap_status") == "ok" and row.get("peck") is None)
    stats["failed_or_timeout"] = sum(1 for row in rows if row.get("gap_status") != "ok")
    return rows, dict(stats)


def counterexample_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(
        [row for row in rows if row.get("peck") is False],
        key=lambda row: (
            row.get("module_count", 10**9),
            row.get("closed_set_count", 10**9),
            row["case"],
        ),
    )


IGNORABLE_OUT_OF_SCOPE_INTERESTS = {"module_count_gt_max", "not_finite_dimensional"}


def unresolved_or_failed_blockers(
    rows: list[dict[str, Any]],
    *,
    module_threshold: int | None,
) -> list[dict[str, Any]]:
    blockers: list[dict[str, Any]] = []
    for row in rows:
        if row.get("gap_status") == "ok":
            if row.get("peck") is None and (
                module_threshold is None or row.get("module_count", 10**9) < module_threshold
            ):
                blockers.append(row)
            continue
        if row.get("interest") in IGNORABLE_OUT_OF_SCOPE_INTERESTS:
            continue
        blockers.append(row)
    return blockers


def blocker_payload(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        {
            "case": row["case"],
            "gap_status": row.get("gap_status"),
            "module_count": row.get("module_count"),
            "interest": row.get("interest"),
        }
        for row in rows
    ]


def minimal_summary(rows: list[dict[str, Any]]) -> dict[str, Any]:
    counterexamples = counterexample_rows(rows)
    if not counterexamples:
        blockers = unresolved_or_failed_blockers(rows, module_threshold=None)
        return {
            "counterexample_found": False,
            "minimal_module_count": None,
            "minimal_closed_set_count": None,
            "minimal_counterexamples": [],
            "no_smaller_counterexample_certified": not blockers,
            "no_counterexample_within_module_cap_certified": not blockers,
            "possible_blockers_below": blocker_payload(blockers),
        }

    minimal_modules = counterexamples[0]["module_count"]
    minimal_closed = min(
        row["closed_set_count"]
        for row in counterexamples
        if row["module_count"] == minimal_modules
    )
    minimal = [
        row
        for row in counterexamples
        if row["module_count"] == minimal_modules and row["closed_set_count"] == minimal_closed
    ]
    possible_blockers_below = unresolved_or_failed_blockers(rows, module_threshold=minimal_modules)
    return {
        "counterexample_found": True,
        "minimal_module_count": minimal_modules,
        "minimal_closed_set_count": minimal_closed,
        "minimal_counterexamples": [
            {
                "case": row["case"],
                "module_count": row["module_count"],
                "closed_set_count": row["closed_set_count"],
                "rank_polynomial": row["rank_polynomial"],
                "arrows": row["config"]["arrows"],
                "relations": row["config"]["relations"],
            }
            for row in minimal
        ],
        "no_smaller_counterexample_certified": not possible_blockers_below,
        "no_counterexample_within_module_cap_certified": None,
        "possible_blockers_below": blocker_payload(possible_blockers_below),
    }


def rank_histogram(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    buckets: dict[int, Counter] = {}
    for row in rows:
        if row.get("gap_status") != "ok":
            continue
        module_count = int(row["module_count"])
        buckets.setdefault(module_count, Counter())
        if row.get("peck") is False:
            buckets[module_count]["non_peck"] += 1
        elif row.get("peck") is True:
            buckets[module_count]["peck"] += 1
        else:
            buckets[module_count]["unresolved"] += 1
    return [
        {
            "module_count": module_count,
            "peck": counter["peck"],
            "non_peck": counter["non_peck"],
            "unresolved": counter["unresolved"],
            "total": sum(counter.values()),
        }
        for module_count, counter in sorted(buckets.items())
    ]


def write_markdown(
    rows: list[dict[str, Any]],
    generation_stats: dict[str, int],
    scan_stats: dict[str, int],
    summary: dict[str, Any],
    args: argparse.Namespace,
    path: Path,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    histogram = rank_histogram(rows)
    histogram_table = [
        "| indecomposables | Peck | non-Peck | unresolved | total |",
        "|---:|---:|---:|---:|---:|",
        *[
            "| {module_count} | {peck} | {non_peck} | {unresolved} | {total} |".format(**row)
            for row in histogram
        ],
    ]

    minimal_rows = [
        "| case | indecs | closed | rank polynomial | arrows | relations |",
        "|---|---:|---:|---|---|---|",
    ]
    for row in summary["minimal_counterexamples"]:
        arrows = ",".join(f"{arrow['source']}->{arrow['target']}:{arrow['name']}" for arrow in row["arrows"])
        relations = ",".join(relation["name"] for relation in row["relations"])
        minimal_rows.append(
            "| {case} | {module_count} | {closed_set_count} | `{rank_polynomial}` | `{arrows}` | `{relations}` |".format(
                case=row["case"],
                module_count=row["module_count"],
                closed_set_count=row["closed_set_count"],
                rank_polynomial=row["rank_polynomial"],
                arrows=arrows,
                relations=relations,
            )
        )

    all_rows = [
        "| case | v | arrows | relations | indecs | closed | Peck | interest |",
        "|---|---:|---|---|---:|---:|---|---|",
    ]
    for row in rows:
        all_rows.append(
            "| {case} | {vertices} | `{arrows}` | `{relations}` | {modules} | {closed} | {peck} | `{interest}` |".format(
                case=row["case"],
                vertices=row.get("config", {}).get("vertices", ""),
                arrows=arrow_label(row),
                relations=relation_label(row),
                modules=row.get("module_count", ""),
                closed=row.get("closed_set_count", ""),
                peck=row.get("peck"),
                interest=row.get("interest"),
            )
        )

    text = f"""# Minimal Monomial/String Counterexample Search

This search targets minimal rank-symmetry / Peck counterexamples among representation-finite monomial string algebras in a bounded no-parallel loop-free search space.

## Scope

- Vertices: `{args.min_vertices}` to `{args.max_vertices}`
- Arrows: `{args.min_arrows}` to `{args.max_arrows}`
- Connected underlying quiver: `{not args.allow_disconnected}`
- Relations: all subsets of length-2 monomial paths
- Prefilter: string-algebra local conditions plus no band
- Field for QPA trace-top computation: `GF(2)`

This is a certification inside the stated finite search space, not a theorem over all string algebras.

## Summary

- Unique quiver/relation cases before prefilter: `{generation_stats.get("unique_cases", 0)}`
- String/no-band certified cases scanned by QPA: `{scan_stats.get("scanned_cases", 0)}`
- QPA successful cases: `{scan_stats.get("gap_ok", 0)}`
- Non-Peck cases: `{scan_stats.get("non_peck", 0)}`
- Unresolved successful cases: `{scan_stats.get("unresolved", 0)}`
- Failed/timeout certified cases: `{scan_stats.get("failed_or_timeout", 0)}`
- Minimal non-Peck indecomposable count: `{summary.get("minimal_module_count")}`
- No smaller counterexample certified in this scope: `{summary.get("no_smaller_counterexample_certified")}`
- No counterexample within module cap certified: `{summary.get("no_counterexample_within_module_cap_certified")}`

## Minimal Counterexamples

{chr(10).join(minimal_rows) if summary["minimal_counterexamples"] else "None found"}

## Counts By Indecomposable Number

{chr(10).join(histogram_table)}

## All Scanned String/No-Band Cases

{chr(10).join(all_rows)}
"""
    path.write_text(text, encoding="utf-8")


def write_data(
    rows: list[dict[str, Any]],
    generation_stats: dict[str, int],
    scan_stats: dict[str, int],
    summary: dict[str, Any],
    args: argparse.Namespace,
    path: Path,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "description": "Minimal counterexample search among bounded representation-finite monomial string algebras.",
        "scope": {
            "min_vertices": args.min_vertices,
            "max_vertices": args.max_vertices,
            "min_arrows": args.min_arrows,
            "max_arrows": args.max_arrows,
            "include_empty_relations": args.include_empty_relations,
            "connected_only": not args.allow_disconnected,
            "max_modules": args.max_modules,
            "max_exact_closed_sets": args.max_exact_closed_sets,
            "timeout_seconds": args.timeout_seconds,
            "exact_peck": args.exact_peck,
        },
        "generation_stats": generation_stats,
        "scan_stats": scan_stats,
        "minimal_summary": summary,
        "rank_histogram": rank_histogram(rows),
        "rows": rows,
    }
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Minimal counterexample search for monomial string algebras.")
    parser.add_argument("--min-vertices", type=int, default=2)
    parser.add_argument("--max-vertices", type=int, default=3)
    parser.add_argument("--min-arrows", type=int, default=1)
    parser.add_argument("--max-arrows", type=int, default=4)
    parser.add_argument("--include-empty-relations", action="store_true", default=True)
    parser.add_argument("--allow-disconnected", action="store_true")
    parser.add_argument("--max-modules", type=int, default=20)
    parser.add_argument("--max-exact-closed-sets", type=int, default=5000)
    parser.add_argument("--timeout-seconds", type=int, default=30)
    parser.add_argument("--exact-peck", choices=["auto", "always", "never"], default="auto")
    parser.add_argument("--data-out", type=Path, default=DEFAULT_DATA_OUT)
    parser.add_argument("--result-out", type=Path, default=DEFAULT_RESULT_OUT)
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    data_out = args.data_out if args.data_out.is_absolute() else REPO_ROOT / args.data_out
    result_out = args.result_out if args.result_out.is_absolute() else REPO_ROOT / args.result_out
    cases, generation_stats = generate_all_cases(
        min_vertices=args.min_vertices,
        max_vertices=args.max_vertices,
        min_arrows=args.min_arrows,
        max_arrows=args.max_arrows,
        include_empty_relations=args.include_empty_relations,
        connected_only=not args.allow_disconnected,
    )
    rows, scan_stats = scan_cases(
        cases,
        max_modules=args.max_modules,
        timeout_seconds=args.timeout_seconds,
        exact_peck=args.exact_peck,
        max_exact_closed_sets=args.max_exact_closed_sets,
        verbose=not args.quiet,
    )
    summary = minimal_summary(rows)
    write_data(rows, generation_stats, scan_stats, summary, args, data_out)
    write_markdown(rows, generation_stats, scan_stats, summary, args, result_out)

    print(f"wrote {display_path(data_out)}")
    print(f"wrote {display_path(result_out)}")
    print(
        "summary: scanned={scanned} gap_ok={gap_ok} non_peck={non_peck} "
        "minimal_modules={minimal} certified={certified}".format(
            scanned=scan_stats.get("scanned_cases", 0),
            gap_ok=scan_stats.get("gap_ok", 0),
            non_peck=scan_stats.get("non_peck", 0),
            minimal=summary.get("minimal_module_count"),
            certified=summary.get("no_smaller_counterexample_certified"),
        )
    )


if __name__ == "__main__":
    main()
