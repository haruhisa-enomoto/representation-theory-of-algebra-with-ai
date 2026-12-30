from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .broad_monomial_peck_census import classify_interest, display_path
from .minimal_monomial_counterexample_search import (
    compact_payload,
    exact_if_needed,
    minimal_summary,
    rank_histogram,
)
from .minimal_monomial_counterexample_search_general import (
    Arrow,
    canonical_relabelings,
    connected_underlying,
    generate_arrow_multisets,
    length_two_paths,
    string_local_relation_subsets,
)
from .qpa_pipeline_lib import (
    REPO_ROOT,
    build_payload,
    monomial_string_certificate,
    run_gap_config,
)


DEFAULT_DATA_OUT = REPO_ROOT / "data" / "minimal_monomial_counterexample_search_long_relations.json"
DEFAULT_RESULT_OUT = REPO_ROOT / "results" / "minimal_monomial_counterexample_search_long_relations.md"
PathIdx = tuple[int, ...]


@dataclass(frozen=True)
class LongRelationCase:
    case: str
    vertices: int
    arrows: tuple[Arrow, ...]
    relations: tuple[PathIdx, ...]


def path_indices(arrows: tuple[Arrow, ...], length: int) -> list[PathIdx]:
    paths: list[PathIdx] = []

    def extend(prefix: tuple[int, ...]) -> None:
        if len(prefix) == length:
            paths.append(prefix)
            return
        last_target = arrows[prefix[-1]][1]
        for index, (source, _target) in enumerate(arrows):
            if source == last_target:
                extend(prefix + (index,))

    for index in range(len(arrows)):
        extend((index,))
    return paths


def path_contains_relation(path: PathIdx, relations: tuple[PathIdx, ...]) -> bool:
    for relation in relations:
        if len(relation) > len(path):
            continue
        for start in range(0, len(path) - len(relation) + 1):
            if path[start : start + len(relation)] == relation:
                return True
    return False


def all_subsets(items: list[PathIdx]) -> list[tuple[PathIdx, ...]]:
    return [
        tuple(item for index, item in enumerate(items) if mask & (1 << index))
        for mask in range(1 << len(items))
    ]


def relation_candidates(
    arrows: tuple[Arrow, ...],
    *,
    max_relation_length: int,
    include_empty_relations: bool,
) -> list[tuple[PathIdx, ...]]:
    length2 = length_two_paths(arrows)
    candidates: list[tuple[PathIdx, ...]] = [
        tuple(sorted(subset))
        for subset in string_local_relation_subsets(
            length2,
            arrows,
            include_empty=include_empty_relations,
            max_relations_per_case=None,
        )
    ]
    for length in range(3, max_relation_length + 1):
        next_candidates: list[tuple[PathIdx, ...]] = []
        paths = path_indices(arrows, length)
        for current in candidates:
            available = [
                path
                for path in paths
                if not path_contains_relation(path, current)
            ]
            for extra in all_subsets(available):
                combined = tuple(sorted(current + extra, key=lambda path: (len(path), path)))
                next_candidates.append(combined)
        candidates = next_candidates
    return candidates


def canonical_key_long(vertices: int, arrows: tuple[Arrow, ...], relations: tuple[PathIdx, ...]) -> Any:
    best = None
    for permuted_arrows, old_to_new in canonical_relabelings(vertices, arrows):
        permuted_relations = tuple(
            sorted(tuple(old_to_new[index] for index in relation) for relation in relations)
        )
        key = (permuted_arrows, permuted_relations)
        if best is None or key < best:
            best = key
    return best


def generate_cases(
    *,
    min_vertices: int,
    max_vertices: int,
    min_arrows: int,
    max_arrows: int,
    allow_loops: bool,
    max_parallel: int,
    max_relation_length: int,
    include_empty_relations: bool,
    connected_only: bool,
    lower_bound_cap: int | None,
) -> tuple[list[LongRelationCase], dict[str, int]]:
    cases: list[LongRelationCase] = []
    seen: set[Any] = set()
    stats = Counter()

    for vertices in range(min_vertices, max_vertices + 1):
        for arrows in generate_arrow_multisets(
            vertices=vertices,
            min_arrows=min_arrows,
            max_arrows=max_arrows,
            allow_loops=allow_loops,
            max_parallel=max_parallel,
            enforce_string_vertex=True,
        ):
            stats["raw_quivers"] += 1
            if lower_bound_cap is not None and vertices + len(arrows) > lower_bound_cap:
                stats["lower_bound_skipped"] += 1
                continue
            if connected_only and not connected_underlying(vertices, arrows):
                stats["disconnected_skipped"] += 1
                continue
            for relations in relation_candidates(
                arrows,
                max_relation_length=max_relation_length,
                include_empty_relations=include_empty_relations,
            ):
                stats["raw_cases"] += 1
                key = (vertices, canonical_key_long(vertices, arrows, relations))
                if key in seen:
                    stats["isomorphic_skipped"] += 1
                    continue
                seen.add(key)
                cases.append(
                    LongRelationCase(
                        case=f"long_m{vertices}_{len(cases) + 1:05d}",
                        vertices=vertices,
                        arrows=arrows,
                        relations=relations,
                    )
                )
    stats["unique_cases"] = len(cases)
    return cases, dict(stats)


def make_config(case: LongRelationCase, max_modules: int) -> dict[str, Any]:
    arrow_names = {index: f"a{index + 1}" for index in range(len(case.arrows))}
    return {
        "case": case.case,
        "family": "minimal_monomial_string_no_band_long_relations",
        "field": "GF(2)",
        "vertices": case.vertices,
        "arrows": [
            {"source": source, "target": target, "name": arrow_names[index]}
            for index, (source, target) in enumerate(case.arrows)
        ],
        "relations": [
            {
                "name": "_".join(arrow_names[index] for index in relation),
                "path": [arrow_names[index] for index in relation],
            }
            for relation in case.relations
        ],
        "max_modules": max_modules,
        "generator": {
            "vertices": case.vertices,
            "arrows": [list(arrow) for arrow in case.arrows],
            "relation_paths": [list(path) for path in case.relations],
            "max_relation_length": max((len(path) for path in case.relations), default=0),
            "allows_loops_or_parallel": True,
        },
    }


def scan_cases(
    cases: list[LongRelationCase],
    *,
    max_modules: int,
    timeout_seconds: int,
    exact_peck: str,
    max_exact_closed_sets: int,
    verbose: bool,
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    rows: list[dict[str, Any]] = []
    stats = Counter()
    certified_cases: list[tuple[LongRelationCase, dict[str, Any]]] = []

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
        payload["family"] = "minimal_monomial_string_no_band_long_relations"
        payload["interest"] = classify_interest(payload)
        rows.append(compact_payload(payload))

    stats["scanned_cases"] = len(rows)
    stats["gap_ok"] = sum(1 for row in rows if row.get("gap_status") == "ok")
    stats["non_peck"] = sum(1 for row in rows if row.get("peck") is False)
    stats["unresolved"] = sum(1 for row in rows if row.get("gap_status") == "ok" and row.get("peck") is None)
    stats["failed_or_timeout"] = sum(1 for row in rows if row.get("gap_status") != "ok")
    return rows, dict(stats)


def arrow_label(row: dict[str, Any]) -> str:
    arrows = row.get("config", {}).get("arrows", [])
    return ",".join(f"{arrow['name']}:{arrow['source']}->{arrow['target']}" for arrow in arrows)


def relation_label(row: dict[str, Any]) -> str:
    relations = row.get("config", {}).get("relations", [])
    return ",".join(relation["name"] for relation in relations) or "none"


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
        arrows = ",".join(f"{arrow['name']}:{arrow['source']}->{arrow['target']}" for arrow in row["arrows"])
        relations = ",".join(relation["name"] for relation in row["relations"])
        minimal_rows.append(
            f"| {row['case']} | {row['module_count']} | {row['closed_set_count']} | `{row['rank_polynomial']}` | `{arrows}` | `{relations}` |"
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

    text = f"""# Long-Relation Minimal Monomial/String Counterexample Search

This search allows monomial path relations up to length `{args.max_relation_length}` and uses the generalized string/no-band certificate.

## Scope

- Vertices: `{args.min_vertices}` to `{args.max_vertices}`
- Arrows: `{args.min_arrows}` to `{args.max_arrows}`
- Loops allowed: `{args.allow_loops}`
- Max parallel arrows per ordered vertex pair: `{args.max_parallel}`
- Connected underlying quiver: `{not args.allow_disconnected}`
- Max relation length: `{args.max_relation_length}`
- Lower-bound cap `vertices + arrows <= max_modules`: `{not args.no_lower_bound_cap}`
- Prefilter: string-algebra local conditions plus no band
- Field for QPA trace-top computation: `GF(2)`

This is a certification inside the stated finite search space, not a theorem over all string algebras.

## Summary

- Arrow multisets emitted before connected/relation filters: `{generation_stats.get("raw_quivers", 0)}`
- Lower-bound skipped arrow multisets: `{generation_stats.get("lower_bound_skipped", 0)}`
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
        "description": "Minimal counterexample search allowing monomial relations longer than length 2.",
        "scope": {
            "min_vertices": args.min_vertices,
            "max_vertices": args.max_vertices,
            "min_arrows": args.min_arrows,
            "max_arrows": args.max_arrows,
            "allow_loops": args.allow_loops,
            "max_parallel": args.max_parallel,
            "max_relation_length": args.max_relation_length,
            "connected_only": not args.allow_disconnected,
            "lower_bound_cap": None if args.no_lower_bound_cap else args.max_modules,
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
    parser = argparse.ArgumentParser(description="Search monomial string/no-band cases with longer relations.")
    parser.add_argument("--min-vertices", type=int, default=1)
    parser.add_argument("--max-vertices", type=int, default=3)
    parser.add_argument("--min-arrows", type=int, default=1)
    parser.add_argument("--max-arrows", type=int, default=4)
    parser.add_argument("--allow-loops", action="store_true")
    parser.add_argument("--max-parallel", type=int, default=2)
    parser.add_argument("--max-relation-length", type=int, default=3)
    parser.add_argument("--allow-disconnected", action="store_true")
    parser.add_argument("--no-lower-bound-cap", action="store_true")
    parser.add_argument("--max-modules", type=int, default=11)
    parser.add_argument("--max-exact-closed-sets", type=int, default=5000)
    parser.add_argument("--timeout-seconds", type=int, default=30)
    parser.add_argument("--exact-peck", choices=["auto", "always", "never"], default="auto")
    parser.add_argument("--data-out", type=Path, default=DEFAULT_DATA_OUT)
    parser.add_argument("--result-out", type=Path, default=DEFAULT_RESULT_OUT)
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    data_out = args.data_out if args.data_out.is_absolute() else REPO_ROOT / args.data_out
    result_out = args.result_out if args.result_out.is_absolute() else REPO_ROOT / args.result_out
    cases, generation_stats = generate_cases(
        min_vertices=args.min_vertices,
        max_vertices=args.max_vertices,
        min_arrows=args.min_arrows,
        max_arrows=args.max_arrows,
        allow_loops=args.allow_loops,
        max_parallel=args.max_parallel,
        max_relation_length=args.max_relation_length,
        include_empty_relations=True,
        connected_only=not args.allow_disconnected,
        lower_bound_cap=None if args.no_lower_bound_cap else args.max_modules,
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
        "summary: generated={generated} scanned={scanned} gap_ok={gap_ok} non_peck={non_peck} "
        "minimal_modules={minimal} certified={certified}".format(
            generated=generation_stats.get("unique_cases", 0),
            scanned=scan_stats.get("scanned_cases", 0),
            gap_ok=scan_stats.get("gap_ok", 0),
            non_peck=scan_stats.get("non_peck", 0),
            minimal=summary.get("minimal_module_count"),
            certified=summary.get("no_smaller_counterexample_certified"),
        )
    )


if __name__ == "__main__":
    main()
