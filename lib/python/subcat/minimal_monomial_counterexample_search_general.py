from __future__ import annotations

import argparse
import functools
import itertools
import json
import tempfile
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterator

from .broad_monomial_peck_census import classify_interest, display_path
from .minimal_monomial_counterexample_search import (
    compact_payload,
    exact_if_needed,
    minimal_summary,
    rank_histogram,
)
from .qpa_pipeline_lib import (
    REPO_ROOT,
    build_payload,
    monomial_string_certificate,
    run_gap_config,
)


DEFAULT_DATA_OUT = REPO_ROOT / "data" / "minimal_monomial_counterexample_search_general.json"
DEFAULT_RESULT_OUT = REPO_ROOT / "results" / "minimal_monomial_counterexample_search_general.md"

Arrow = tuple[int, int]
Path2 = tuple[int, int]


@dataclass(frozen=True)
class GeneralCase:
    case: str
    vertices: int
    arrows: tuple[Arrow, ...]
    relations: tuple[Path2, ...]


def connected_underlying(vertices: int, arrows: tuple[Arrow, ...]) -> bool:
    if vertices <= 1:
        return True
    adjacency = {vertex: set() for vertex in range(1, vertices + 1)}
    for source, target in arrows:
        if source == target:
            continue
        adjacency[source].add(target)
        adjacency[target].add(source)
    seen = {1}
    stack = [1]
    while stack:
        vertex = stack.pop()
        for neighbor in adjacency[vertex]:
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)
    return len(seen) == vertices


def length_two_paths(arrows: tuple[Arrow, ...]) -> list[Path2]:
    return [
        (first_index, second_index)
        for first_index, first in enumerate(arrows)
        for second_index, second in enumerate(arrows)
        if first[1] == second[0]
    ]


def relation_subsets(
    paths: list[Path2],
    *,
    include_empty: bool,
    max_relations_per_case: int | None,
) -> list[tuple[Path2, ...]]:
    if max_relations_per_case is None:
        start = 0 if include_empty else 1
        return [
            tuple(path for index, path in enumerate(paths) if mask & (1 << index))
            for mask in range(start, 1 << len(paths))
        ]

    subsets: list[tuple[Path2, ...]] = [()] if include_empty else []
    upper = min(max_relations_per_case, len(paths))
    for size in range(1, upper + 1):
        subsets.extend(itertools.combinations(paths, size))
    return subsets


def string_vertex_condition(arrows: tuple[Arrow, ...]) -> bool:
    incoming: dict[int, int] = {}
    outgoing: dict[int, int] = {}
    for source, target in arrows:
        outgoing[source] = outgoing.get(source, 0) + 1
        incoming[target] = incoming.get(target, 0) + 1
    return all(count <= 2 for count in incoming.values()) and all(
        count <= 2 for count in outgoing.values()
    )


def string_local_relation_subsets(
    paths: list[Path2],
    arrows: tuple[Arrow, ...],
    *,
    include_empty: bool,
    max_relations_per_case: int | None,
) -> list[tuple[Path2, ...]]:
    path_index = {path: index for index, path in enumerate(paths)}
    constraints: list[list[int]] = []

    for first_index, (_source, middle) in enumerate(arrows):
        continuations = [
            path_index[(first_index, second_index)]
            for second_index, (second_source, _second_target) in enumerate(arrows)
            if second_source == middle
        ]
        if len(continuations) > 2:
            return []
        if len(continuations) == 2:
            constraints.append(continuations)

        predecessors = [
            path_index[(predecessor_index, first_index)]
            for predecessor_index, (_pre_source, pre_target) in enumerate(arrows)
            if pre_target == arrows[first_index][0]
        ]
        if len(predecessors) > 2:
            return []
        if len(predecessors) == 2:
            constraints.append(predecessors)

    subsets: list[tuple[Path2, ...]] = []
    start = 0 if include_empty else 1
    for mask in range(start, 1 << len(paths)):
        if max_relations_per_case is not None and mask.bit_count() > max_relations_per_case:
            continue
        if all(sum(1 for index in constraint if mask & (1 << index)) == 1 for constraint in constraints):
            subsets.append(tuple(path for index, path in enumerate(paths) if mask & (1 << index)))
    return subsets


@functools.lru_cache(maxsize=100000)
def canonical_relabelings(vertices: int, arrows: tuple[Arrow, ...]) -> tuple[tuple[tuple[Arrow, ...], tuple[int, ...]], ...]:
    relabelings: list[tuple[tuple[Arrow, ...], tuple[int, ...]]] = []
    for vertex_perm in itertools.permutations(range(1, vertices + 1)):
        vertex_map = {index + 1: image for index, image in enumerate(vertex_perm)}
        grouped: dict[Arrow, list[int]] = {}
        for old, (source, target) in enumerate(arrows):
            grouped.setdefault((vertex_map[source], vertex_map[target]), []).append(old)
        endpoints = sorted(grouped)
        group_permutations = [
            list(itertools.permutations(grouped[endpoint]))
            for endpoint in endpoints
        ]
        permuted_arrows = tuple(
            endpoint
            for endpoint in endpoints
            for _old in grouped[endpoint]
        )
        for group_choice in itertools.product(*group_permutations):
            arrow_perm = tuple(old for group in group_choice for old in group)
            old_to_new = [0] * len(arrows)
            for new, old in enumerate(arrow_perm):
                old_to_new[old] = new
            relabelings.append((permuted_arrows, tuple(old_to_new)))
    return tuple(relabelings)


def canonical_key(vertices: int, arrows: tuple[Arrow, ...], relations: tuple[Path2, ...]) -> Any:
    best = None
    for permuted_arrows, old_to_new in canonical_relabelings(vertices, arrows):
        permuted_relations = tuple(
            sorted((old_to_new[first], old_to_new[second]) for first, second in relations)
        )
        key = (permuted_arrows, permuted_relations)
        if best is None or key < best:
            best = key
    return best


def endpoint_slots(vertices: int, allow_loops: bool) -> list[Arrow]:
    return [
        (source, target)
        for source in range(1, vertices + 1)
        for target in range(1, vertices + 1)
        if allow_loops or source != target
    ]


def positive_count_tuples(length: int, total: int, max_part: int) -> Iterator[tuple[int, ...]]:
    if length == 0:
        if total == 0:
            yield ()
        return
    remaining_slots = length - 1
    low = max(1, total - remaining_slots * max_part)
    high = min(max_part, total - remaining_slots)
    for first in range(low, high + 1):
        for rest in positive_count_tuples(remaining_slots, total - first, max_part):
            yield (first,) + rest


def generate_arrow_multisets(
    *,
    vertices: int,
    min_arrows: int,
    max_arrows: int,
    allow_loops: bool,
    max_parallel: int,
    enforce_string_vertex: bool = False,
) -> Iterator[tuple[Arrow, ...]]:
    slots = endpoint_slots(vertices, allow_loops)
    if enforce_string_vertex:
        vertex_range = tuple(range(1, vertices + 1))
        for arrow_count in range(min_arrows, max_arrows + 1):
            yield from string_vertex_arrow_multisets(
                slots=tuple(slots),
                slot_index=0,
                remaining=arrow_count,
                max_parallel=max_parallel,
                incoming_remaining={vertex: 2 for vertex in vertex_range},
                outgoing_remaining={vertex: 2 for vertex in vertex_range},
                counts=[],
            )
        return

    for arrow_count in range(min_arrows, max_arrows + 1):
        min_support = (arrow_count + max_parallel - 1) // max_parallel
        max_support = min(arrow_count, len(slots))
        for support_size in range(min_support, max_support + 1):
            for support in itertools.combinations(range(len(slots)), support_size):
                for counts in positive_count_tuples(support_size, arrow_count, max_parallel):
                    arrows: list[Arrow] = []
                    for slot_index, count in zip(support, counts):
                        arrows.extend([slots[slot_index]] * count)
                    yield tuple(arrows)


def remaining_arrow_capacity(
    slots: tuple[Arrow, ...],
    start: int,
    *,
    max_parallel: int,
    incoming_remaining: dict[int, int],
    outgoing_remaining: dict[int, int],
) -> int:
    capacity = 0
    for source, target in slots[start:]:
        capacity += min(
            max_parallel,
            outgoing_remaining.get(source, 0),
            incoming_remaining.get(target, 0),
        )
    return capacity


def string_vertex_arrow_multisets(
    *,
    slots: tuple[Arrow, ...],
    slot_index: int,
    remaining: int,
    max_parallel: int,
    incoming_remaining: dict[int, int],
    outgoing_remaining: dict[int, int],
    counts: list[int],
) -> Iterator[tuple[Arrow, ...]]:
    if remaining == 0:
        arrows: list[Arrow] = []
        for slot, count in zip(slots, counts):
            arrows.extend([slot] * count)
        yield tuple(arrows)
        return
    if slot_index == len(slots):
        return
    if remaining > remaining_arrow_capacity(
        slots,
        slot_index,
        max_parallel=max_parallel,
        incoming_remaining=incoming_remaining,
        outgoing_remaining=outgoing_remaining,
    ):
        return

    source, target = slots[slot_index]
    upper = min(
        max_parallel,
        remaining,
        outgoing_remaining.get(source, 0),
        incoming_remaining.get(target, 0),
    )
    for count in range(upper + 1):
        counts.append(count)
        if count:
            outgoing_remaining[source] -= count
            incoming_remaining[target] -= count
        yield from string_vertex_arrow_multisets(
            slots=slots,
            slot_index=slot_index + 1,
            remaining=remaining - count,
            max_parallel=max_parallel,
            incoming_remaining=incoming_remaining,
            outgoing_remaining=outgoing_remaining,
            counts=counts,
        )
        if count:
            outgoing_remaining[source] += count
            incoming_remaining[target] += count
        counts.pop()


def generate_all_cases(
    *,
    min_vertices: int,
    max_vertices: int,
    min_arrows: int,
    max_arrows: int,
    allow_loops: bool,
    max_parallel: int,
    include_empty_relations: bool,
    max_paths_per_quiver: int | None,
    max_relations_per_case: int | None,
    string_local_generation_filter: bool,
    connected_only: bool,
) -> tuple[list[GeneralCase], dict[str, int]]:
    cases: list[GeneralCase] = []
    seen: set[Any] = set()
    stats = Counter()

    for vertices in range(min_vertices, max_vertices + 1):
        for arrows in generate_arrow_multisets(
            vertices=vertices,
            min_arrows=min_arrows,
            max_arrows=max_arrows,
            allow_loops=allow_loops,
            max_parallel=max_parallel,
            enforce_string_vertex=string_local_generation_filter,
        ):
            stats["raw_quivers"] += 1
            if connected_only and not connected_underlying(vertices, arrows):
                stats["disconnected_skipped"] += 1
                continue
            if string_local_generation_filter and not string_vertex_condition(arrows):
                stats["string_vertex_skipped"] += 1
                continue
            paths = length_two_paths(arrows)
            if max_paths_per_quiver is not None and len(paths) > max_paths_per_quiver:
                stats["path_cap_skipped"] += 1
                continue
            if string_local_generation_filter:
                relation_candidates = string_local_relation_subsets(
                    paths,
                    arrows,
                    include_empty=include_empty_relations,
                    max_relations_per_case=max_relations_per_case,
                )
            else:
                relation_candidates = relation_subsets(
                    paths,
                    include_empty=include_empty_relations,
                    max_relations_per_case=max_relations_per_case,
                )
            for relations in relation_candidates:
                stats["raw_cases"] += 1
                key = (vertices, canonical_key(vertices, arrows, tuple(relations)))
                if key in seen:
                    stats["isomorphic_skipped"] += 1
                    continue
                seen.add(key)
                cases.append(
                    GeneralCase(
                        case=f"general_m{vertices}_{len(cases) + 1:05d}",
                        vertices=vertices,
                        arrows=arrows,
                        relations=tuple(relations),
                    )
                )
    stats["unique_cases"] = len(cases)
    return cases, dict(stats)


def make_config(case: GeneralCase, max_modules: int) -> dict[str, Any]:
    arrow_names = {index: f"a{index + 1}" for index in range(len(case.arrows))}
    return {
        "case": case.case,
        "family": "minimal_monomial_string_no_band_general",
        "field": "GF(2)",
        "vertices": case.vertices,
        "arrows": [
            {"source": source, "target": target, "name": arrow_names[index]}
            for index, (source, target) in enumerate(case.arrows)
        ],
        "relations": [
            {
                "name": f"{arrow_names[first]}_{arrow_names[second]}",
                "path": [arrow_names[first], arrow_names[second]],
            }
            for first, second in case.relations
        ],
        "max_modules": max_modules,
        "generator": {
            "vertices": case.vertices,
            "arrows": [list(arrow) for arrow in case.arrows],
            "relation_paths": [
                [first, second]
                for first, second in case.relations
            ],
            "allows_loops_or_parallel": True,
        },
    }


def scan_cases(
    cases: list[GeneralCase],
    *,
    max_modules: int,
    timeout_seconds: int,
    exact_peck: str,
    max_exact_closed_sets: int,
    verbose: bool,
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    rows: list[dict[str, Any]] = []
    stats = Counter()
    certified_cases: list[tuple[GeneralCase, dict[str, Any]]] = []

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
        payload["family"] = "minimal_monomial_string_no_band_general"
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
    if not relations:
        return "none"
    return ",".join(relation["name"] for relation in relations)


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

    relation_cap = "all" if args.max_relations_per_case < 0 else str(args.max_relations_per_case)
    path_cap = "none" if args.max_paths_per_quiver < 0 else str(args.max_paths_per_quiver)
    text = f"""# General Minimal Monomial/String Counterexample Search

This search allows loops and parallel arrows, while still restricting to bounded length-2 monomial relation subsets and string/no-band certified representation-finite cases.

## Scope

- Vertices: `{args.min_vertices}` to `{args.max_vertices}`
- Arrows: `{args.min_arrows}` to `{args.max_arrows}`
- Loops allowed: `{args.allow_loops}`
- Max parallel arrows per ordered vertex pair: `{args.max_parallel}`
- Connected underlying quiver: `{not args.allow_disconnected}`
- Length-2 paths per quiver cap: `{path_cap}`
- Relations per case: `{relation_cap}`
- String-local generation filter: `{args.string_local_generation_filter}`
- Prefilter: string-algebra local conditions plus no band
- Field for QPA trace-top computation: `GF(2)`

This is a certification inside the stated finite search space, not a theorem over all string algebras.

## Summary

- Arrow multisets emitted before connected/relation filters: `{generation_stats.get("raw_quivers", 0)}`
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
        "description": "General minimal counterexample search allowing loops and parallel arrows.",
        "scope": {
            "min_vertices": args.min_vertices,
            "max_vertices": args.max_vertices,
            "min_arrows": args.min_arrows,
            "max_arrows": args.max_arrows,
            "allow_loops": args.allow_loops,
            "max_parallel": args.max_parallel,
            "include_empty_relations": args.include_empty_relations,
            "connected_only": not args.allow_disconnected,
            "max_paths_per_quiver": None if args.max_paths_per_quiver < 0 else args.max_paths_per_quiver,
            "max_relations_per_case": None if args.max_relations_per_case < 0 else args.max_relations_per_case,
            "string_local_generation_filter": args.string_local_generation_filter,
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
    parser = argparse.ArgumentParser(
        description="Minimal counterexample search allowing loops and parallel arrows."
    )
    parser.add_argument("--min-vertices", type=int, default=1)
    parser.add_argument("--max-vertices", type=int, default=3)
    parser.add_argument("--min-arrows", type=int, default=1)
    parser.add_argument("--max-arrows", type=int, default=3)
    parser.add_argument("--allow-loops", action="store_true")
    parser.add_argument("--max-parallel", type=int, default=2)
    parser.add_argument("--include-empty-relations", action="store_true", default=True)
    parser.add_argument("--max-paths-per-quiver", type=int, default=-1)
    parser.add_argument("--max-relations-per-case", type=int, default=-1)
    parser.add_argument("--string-local-generation-filter", action="store_true")
    parser.add_argument("--allow-disconnected", action="store_true")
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
    cases, generation_stats = generate_all_cases(
        min_vertices=args.min_vertices,
        max_vertices=args.max_vertices,
        min_arrows=args.min_arrows,
        max_arrows=args.max_arrows,
        allow_loops=args.allow_loops,
        max_parallel=args.max_parallel,
        include_empty_relations=args.include_empty_relations,
        max_paths_per_quiver=None if args.max_paths_per_quiver < 0 else args.max_paths_per_quiver,
        max_relations_per_case=None if args.max_relations_per_case < 0 else args.max_relations_per_case,
        string_local_generation_filter=args.string_local_generation_filter,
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
