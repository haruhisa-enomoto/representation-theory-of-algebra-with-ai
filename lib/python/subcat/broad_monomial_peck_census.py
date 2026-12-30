from __future__ import annotations

import argparse
import itertools
import json
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

from .qpa_pipeline_lib import (
    REPO_ROOT,
    apply_exact_strong_sperner,
    build_payload,
    run_gap_config,
    run_sage_strong_sperner,
    should_run_exact_peck,
    write_payload,
)


DEFAULT_DATA_OUT = REPO_ROOT / "data" / "broad_monomial_peck_census.json"
DEFAULT_RESULT_OUT = REPO_ROOT / "results" / "broad_monomial_peck_census.md"

ArrowPair = tuple[int, int]
Path2 = tuple[ArrowPair, ArrowPair]


def display_path(path: Path) -> str:
    try:
        return str(path.relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


@dataclass(frozen=True)
class GeneratedCase:
    case: str
    vertices: int
    arrow_pairs: tuple[ArrowPair, ...]
    relation_paths: tuple[Path2, ...]


def connected_underlying(vertices: int, arrows: tuple[ArrowPair, ...]) -> bool:
    if vertices <= 1:
        return True
    adjacency = {vertex: set() for vertex in range(1, vertices + 1)}
    for source, target in arrows:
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


def length_two_paths(arrows: tuple[ArrowPair, ...]) -> list[Path2]:
    return [
        (first, second)
        for first in arrows
        for second in arrows
        if first[1] == second[0]
    ]


def relation_subsets(paths: list[Path2], include_empty: bool, max_relations: int) -> list[tuple[Path2, ...]]:
    subsets: list[tuple[Path2, ...]] = [()] if include_empty else []
    upper = min(max_relations, len(paths))
    for size in range(1, upper + 1):
        subsets.extend(itertools.combinations(paths, size))
    return subsets


def canonical_key(vertices: int, arrows: tuple[ArrowPair, ...], relations: tuple[Path2, ...]) -> Any:
    best = None
    for perm in itertools.permutations(range(1, vertices + 1)):
        vertex_map = {index + 1: image for index, image in enumerate(perm)}
        permuted_arrows = tuple(sorted((vertex_map[source], vertex_map[target]) for source, target in arrows))
        permuted_relations = tuple(
            sorted(
                (
                    (vertex_map[first[0]], vertex_map[first[1]]),
                    (vertex_map[second[0]], vertex_map[second[1]]),
                )
                for first, second in relations
            )
        )
        key = (permuted_arrows, permuted_relations)
        if best is None or key < best:
            best = key
    return best


def generate_cases(
    *,
    vertices: int,
    min_arrows: int,
    max_arrows: int,
    max_path_relations: int,
    max_relations_per_case: int,
    include_empty_relations: bool,
    connected_only: bool,
    max_cases: int,
) -> list[GeneratedCase]:
    possible_arrows = [
        (source, target)
        for source in range(1, vertices + 1)
        for target in range(1, vertices + 1)
        if source != target
    ]
    seen: set[Any] = set()
    cases: list[GeneratedCase] = []
    for arrow_count in range(min_arrows, max_arrows + 1):
        for arrow_subset in itertools.combinations(possible_arrows, arrow_count):
            arrows = tuple(sorted(arrow_subset))
            if connected_only and not connected_underlying(vertices, arrows):
                continue
            paths = length_two_paths(arrows)
            if len(paths) > max_path_relations:
                continue
            for relations in relation_subsets(paths, include_empty_relations, max_relations_per_case):
                if not relations and not include_empty_relations:
                    continue
                key = canonical_key(vertices, arrows, tuple(relations))
                if key in seen:
                    continue
                seen.add(key)
                cases.append(
                    GeneratedCase(
                        case=f"broad_m{vertices}_{len(cases) + 1:04d}",
                        vertices=vertices,
                        arrow_pairs=arrows,
                        relation_paths=tuple(relations),
                    )
                )
                if len(cases) >= max_cases:
                    return cases
    return cases


def arrow_name(index: int) -> str:
    return f"a{index}"


def relation_name(path: Path2, arrow_names: dict[ArrowPair, str]) -> str:
    return f"{arrow_names[path[0]]}_{arrow_names[path[1]]}"


def make_config(case: GeneratedCase, max_modules: int) -> dict[str, Any]:
    arrow_names = {arrow: arrow_name(index) for index, arrow in enumerate(case.arrow_pairs, start=1)}
    return {
        "case": case.case,
        "family": "broad_monomial",
        "field": "GF(2)",
        "vertices": case.vertices,
        "arrows": [
            {"source": source, "target": target, "name": arrow_names[(source, target)]}
            for source, target in case.arrow_pairs
        ],
        "relations": [
            {
                "name": relation_name(path, arrow_names),
                "path": [arrow_names[path[0]], arrow_names[path[1]]],
            }
            for path in case.relation_paths
        ],
        "max_modules": max_modules,
        "generator": {
            "vertices": case.vertices,
            "arrow_pairs": [list(arrow) for arrow in case.arrow_pairs],
            "relation_paths": [
                [list(first), list(second)]
                for first, second in case.relation_paths
            ],
        },
    }


def compact_payload(payload: dict[str, Any], keep_full_counterexamples: bool = True) -> dict[str, Any]:
    compact = dict(payload)
    compact.pop("raw_gap_output", None)
    if keep_full_counterexamples and (
        payload.get("peck") is False
        or payload.get("rank_symmetric") is False
        or payload.get("rank_unimodal") is False
        or payload.get("rank_log_concave") is False
        or payload.get("sperner") is False
    ):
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


def run_exact_if_needed(payload: dict[str, Any], exact_peck: str, max_exact_closed_sets: int) -> dict[str, Any]:
    if not should_run_exact_peck(payload, exact_peck):
        return payload
    if int(payload.get("closed_set_count", 0)) > max_exact_closed_sets:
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


def classify_interest(payload: dict[str, Any]) -> str:
    if payload.get("gap_status") == "skip":
        reason = payload.get("skip_reason", "")
        if "finite_dimensional" in reason:
            return "not_finite_dimensional"
        if "module_count_gt_max" in reason:
            return "module_count_gt_max"
        return "skip"
    if payload.get("gap_status") != "ok":
        return str(payload.get("gap_status", "gap_failure"))
    if payload.get("rank_symmetric") is False:
        return "rank_symmetry_failure"
    if payload.get("rank_unimodal") is False:
        return "rank_unimodality_failure"
    if payload.get("rank_log_concave") is False:
        return "log_concavity_failure"
    if payload.get("sperner") is False:
        return "sperner_failure"
    if payload.get("peck") is False:
        return "non_peck_strong_sperner_failure"
    if payload.get("peck") is True:
        if payload.get("normalized_matching"):
            return "peck_by_normalized_matching"
        return "peck_by_exact_strong_sperner"
    if payload.get("exact_peck_skipped_reason"):
        return "unresolved_exact_skipped"
    return "unresolved_strong_sperner"


def scan(
    cases: list[GeneratedCase],
    *,
    timeout_seconds: int,
    exact_peck: str,
    max_modules: int,
    max_exact_closed_sets: int,
    verbose: bool,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    total = len(cases)
    for index, case in enumerate(cases, start=1):
        config = make_config(case, max_modules)
        if verbose:
            relation_count = len(config["relations"])
            print(f"[{index}/{total}] {config['case']} arrows={len(config['arrows'])} relations={relation_count}", flush=True)
        status, output = run_gap_config(config, timeout_seconds)
        try:
            payload = build_payload(
                config,
                output if status == "ok" else "",
                gap_status=status,
                gap_output_tail=output[-4000:] if status != "ok" else None,
            )
            if payload.get("gap_status") == "ok":
                payload = run_exact_if_needed(payload, exact_peck, max_exact_closed_sets)
        except Exception as exc:
            payload = {
                "case": config["case"],
                "config": config,
                "gap_status": "analysis_error",
                "error": str(exc),
                "gap_output_tail": output[-4000:],
            }
        payload["family"] = "broad_monomial"
        payload["interest"] = classify_interest(payload)
        rows.append(compact_payload(payload))
    return rows


def count_rows(rows: list[dict[str, Any]], predicate: Callable[[dict[str, Any]], bool]) -> int:
    return sum(1 for row in rows if predicate(row))


def markdown_bool(value: Any) -> str:
    if value is True:
        return "yes"
    if value is False:
        return "no"
    if value is None:
        return "unknown"
    return str(value)


def relation_label(row: dict[str, Any]) -> str:
    relations = row.get("config", {}).get("relations", [])
    if not relations:
        return "none"
    return ",".join(relation["name"] for relation in relations)


def representation_finite_label(row: dict[str, Any]) -> str:
    certificate = row.get("monomial_string_certificate", {})
    if certificate.get("representation_finite_by_string_no_band"):
        return "string_no_band"
    if certificate.get("supported"):
        return "not_certified"
    return "unsupported"


def arrow_label(row: dict[str, Any]) -> str:
    arrows = row.get("config", {}).get("arrows", [])
    return ",".join(f"{arrow['source']}->{arrow['target']}" for arrow in arrows)


def write_markdown(rows: list[dict[str, Any]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    finite_rows = [row for row in rows if row.get("gap_status") == "ok"]
    peck_rows = [row for row in finite_rows if row.get("peck") is True]
    exact_rows = [row for row in finite_rows if row.get("peck_method") == "greene_kleitman"]
    failure_rows = [
        row
        for row in finite_rows
        if row["interest"]
        in {
            "rank_symmetry_failure",
            "rank_unimodality_failure",
            "log_concavity_failure",
            "sperner_failure",
            "non_peck_strong_sperner_failure",
        }
    ]
    unresolved_rows = [row for row in finite_rows if row.get("peck") is None and row["interest"].startswith("unresolved")]
    normality_failures = [row for row in finite_rows if row.get("normalized_matching") is False]
    rep_finite_certified = [
        row
        for row in finite_rows
        if row.get("monomial_string_certificate", {}).get("representation_finite_by_string_no_band")
    ]

    interest_counts = {}
    for row in rows:
        interest_counts[row["interest"]] = interest_counts.get(row["interest"], 0) + 1
    interest_table = [
        "| interest | count |",
        "|---|---:|",
        *[
            f"| `{interest}` | {count} |"
            for interest, count in sorted(interest_counts.items(), key=lambda item: (-item[1], item[0]))
        ],
    ]

    case_table = [
        "| case | arrows | relations | status | rep-finite cert | indecs | closed | rank polynomial | normal | Peck | method | interest |",
        "|---|---|---|---|---|---:|---:|---|---|---|---|---|",
    ]
    for row in rows:
        case_table.append(
            "| {case} | `{arrows}` | `{relations}` | {status} | `{rep_finite}` | {modules} | {closed} | `{rank}` | {normal} | {peck} | `{method}` | `{interest}` |".format(
                case=row["case"],
                arrows=arrow_label(row),
                relations=relation_label(row),
                status=row.get("gap_status"),
                rep_finite=representation_finite_label(row) if row.get("gap_status") == "ok" else "",
                modules=row.get("module_count", ""),
                closed=row.get("closed_set_count", ""),
                rank=row.get("rank_polynomial", ""),
                normal=markdown_bool(row.get("normalized_matching")),
                peck=markdown_bool(row.get("peck")),
                method=row.get("peck_method", ""),
                interest=row["interest"],
            )
        )

    text = f"""# Broad Monomial Peck Census

This is an automated bounded search over small connected loop-free monomial quiver algebras over `GF(2)`.
For each generated case, QPA enumerates indecomposables up to the configured module cap, the trace-top quotient-closed lattice is computed exactly, and Sage Greene-Kleitman is used when normalized matching does not certify Peck.

## Summary

- Cases attempted: `{len(rows)}`
- Finite cases within module cap: `{len(finite_rows)}`
- Representation-finite cases certified by string/no-band criterion: `{len(rep_finite_certified)}`
- Peck cases among finite cases: `{len(peck_rows)}`
- Exact Greene-Kleitman resolutions: `{len(exact_rows)}`
- Normalized-matching failures among finite cases: `{len(normality_failures)}`
- Genuine rank/log-concavity/Sperner/Peck failures found: `{len(failure_rows)}`
- Unresolved finite cases: `{len(unresolved_rows)}`

## Interest Counts

{chr(10).join(interest_table)}

## Failure Or Unresolved Cases

{chr(10).join(case_table[:2] + [line for line, row in zip(case_table[2:], rows) if row in failure_rows or row in unresolved_rows]) if failure_rows or unresolved_rows else "None"}

## All Cases

{chr(10).join(case_table)}
"""
    path.write_text(text, encoding="utf-8")


def write_data(rows: list[dict[str, Any]], cases: list[GeneratedCase], args: argparse.Namespace, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "description": "Automated bounded exact Peck census for small monomial quiver algebras.",
        "parameters": {
            "vertices": args.vertices,
            "min_arrows": args.min_arrows,
            "max_arrows": args.max_arrows,
            "max_path_relations": args.max_path_relations,
            "max_relations_per_case": args.max_relations_per_case,
            "include_empty_relations": args.include_empty_relations,
            "connected_only": not args.allow_disconnected,
            "max_cases": args.max_cases,
            "max_modules": args.max_modules,
            "max_exact_closed_sets": args.max_exact_closed_sets,
            "timeout_seconds": args.timeout_seconds,
            "exact_peck": args.exact_peck,
        },
        "generated_case_count": len(cases),
        "rows": rows,
    }
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Automated bounded exact Peck census for small monomial algebras.")
    parser.add_argument("--vertices", type=int, default=3)
    parser.add_argument("--min-arrows", type=int, default=2)
    parser.add_argument("--max-arrows", type=int, default=4)
    parser.add_argument("--max-path-relations", type=int, default=6)
    parser.add_argument("--max-relations-per-case", type=int, default=4)
    parser.add_argument("--include-empty-relations", action="store_true")
    parser.add_argument("--allow-disconnected", action="store_true")
    parser.add_argument("--max-cases", type=int, default=120)
    parser.add_argument("--max-modules", type=int, default=14)
    parser.add_argument("--max-exact-closed-sets", type=int, default=2000)
    parser.add_argument("--timeout-seconds", type=int, default=15)
    parser.add_argument("--exact-peck", choices=["auto", "always", "never"], default="auto")
    parser.add_argument("--data-out", type=Path, default=DEFAULT_DATA_OUT)
    parser.add_argument("--result-out", type=Path, default=DEFAULT_RESULT_OUT)
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    data_out = args.data_out if args.data_out.is_absolute() else REPO_ROOT / args.data_out
    result_out = args.result_out if args.result_out.is_absolute() else REPO_ROOT / args.result_out
    cases = generate_cases(
        vertices=args.vertices,
        min_arrows=args.min_arrows,
        max_arrows=args.max_arrows,
        max_path_relations=args.max_path_relations,
        max_relations_per_case=args.max_relations_per_case,
        include_empty_relations=args.include_empty_relations,
        connected_only=not args.allow_disconnected,
        max_cases=args.max_cases,
    )
    rows = scan(
        cases,
        timeout_seconds=args.timeout_seconds,
        exact_peck=args.exact_peck,
        max_modules=args.max_modules,
        max_exact_closed_sets=args.max_exact_closed_sets,
        verbose=not args.quiet,
    )
    write_data(rows, cases, args, data_out)
    write_markdown(rows, result_out)

    finite = count_rows(rows, lambda row: row.get("gap_status") == "ok")
    peck = count_rows(rows, lambda row: row.get("peck") is True)
    failures = count_rows(
        rows,
        lambda row: row["interest"]
        in {
            "rank_symmetry_failure",
            "rank_unimodality_failure",
            "log_concavity_failure",
            "sperner_failure",
            "non_peck_strong_sperner_failure",
        },
    )
    unresolved = count_rows(rows, lambda row: row.get("gap_status") == "ok" and row.get("peck") is None)

    print(f"generated_cases={len(cases)}")
    print(f"wrote {display_path(data_out)}")
    print(f"wrote {display_path(result_out)}")
    print(f"summary: finite={finite} peck={peck} failures={failures} unresolved={unresolved}")


if __name__ == "__main__":
    main()
