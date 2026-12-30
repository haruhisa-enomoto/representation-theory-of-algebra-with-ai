from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any

from subcat.minimal_monomial_counterexample_search_long_relations import (
    LongRelationCase,
    generate_cases,
    make_config,
)
from subcat.qpa_pipeline_lib import REPO_ROOT, monomial_string_certificate
from subcat import nonsb_op_test
from nonsb_op_sweep import run_case


def op_cfg_from_long(case: LongRelationCase) -> dict[str, Any]:
    arrow_names = {index: f"a{index + 1}" for index in range(len(case.arrows))}
    return {
        "vertices": [str(v) for v in range(1, case.vertices + 1)],
        "arrows": [
            (arrow_names[index], str(source), str(target))
            for index, (source, target) in enumerate(case.arrows)
        ],
        "mono": [
            [arrow_names[index] for index in relation]
            for relation in case.relations
        ],
        "bi": [],
    }


def summarize(rows: list[dict[str, Any]], generation_stats: dict[str, int], scan_stats: Counter) -> dict[str, Any]:
    done = [r for r in rows if r.get("status") == "done"]
    matched = [r for r in done if r.get("op_ok") and r.get("dual_ok")]
    mismatched = [r for r in done if not (r.get("op_ok") and r.get("dual_ok"))]
    return {
        "generated_unique_cases": generation_stats.get("unique_cases", 0),
        "string_no_band_certified": scan_stats.get("string_no_band_certified", 0),
        "skipped_under_module_floor": scan_stats.get("module_floor_skipped", 0),
        "skipped_over_module_cap": scan_stats.get("module_cap_skipped", 0),
        "attempted_qpa_cases": len(rows),
        "done": len(done),
        "matched": len(matched),
        "mismatched": len(mismatched),
        "failed_or_timeout": len(rows) - len(done),
        "max_indec_matched": max((r.get("n_indec", 0) for r in matched), default=0),
        "max_profile_sum_matched": max((r.get("profile_sum", 0) for r in matched), default=0),
        "status_counts": dict(Counter(r.get("status") for r in rows)),
    }


def write_payload(path: Path, started_at: str, args: argparse.Namespace, rows: list[dict[str, Any]], generation_stats: dict[str, int], scan_stats: Counter) -> None:
    payload = {
        "created_at": started_at,
        "updated_at": datetime.now().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "backend": "QPA AR-knitting via lib/python/subcat/nonsb_op_test.py",
        "scope": {
            "min_vertices": args.min_vertices,
            "max_vertices": args.max_vertices,
            "min_arrows": args.min_arrows,
            "max_arrows": args.max_arrows,
            "allow_loops": args.allow_loops,
            "allow_disconnected": args.allow_disconnected,
            "max_parallel": args.max_parallel,
            "max_relation_length": args.max_relation_length,
            "min_relation_length": args.min_relation_length,
            "min_modules": args.min_modules,
            "max_modules": args.max_modules,
            "qpa_cap": args.qpa_cap,
            "limit": args.limit,
            "start": args.start,
        },
        "generation_stats": generation_stats,
        "scan_stats": dict(scan_stats),
        "summary": summarize(rows, generation_stats, scan_stats),
        "rows": rows,
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def write_markdown(path: Path, payload_path: Path, args: argparse.Namespace, rows: list[dict[str, Any]], generation_stats: dict[str, int], scan_stats: Counter) -> None:
    summary = summarize(rows, generation_stats, scan_stats)
    done = [r for r in rows if r.get("status") == "done"]
    matched = [r for r in done if r.get("op_ok") and r.get("dual_ok")]
    mismatched = [r for r in done if not (r.get("op_ok") and r.get("dual_ok"))]
    failures = [r for r in rows if r.get("status") != "done"]

    by_max_relation = Counter(str(r.get("max_relation_length")) for r in matched)
    by_arrows = Counter(str(r.get("arrows_count")) for r in matched)
    bucket_rows = [
        "| bucket | matched |",
        "|---|---:|",
        *[f"| max relation length={k} | {v} |" for k, v in sorted(by_max_relation.items())],
        *[f"| arrows={k} | {v} |" for k, v in sorted(by_arrows.items(), key=lambda kv: int(kv[0]))],
    ]

    largest = sorted(matched, key=lambda r: (r.get("n_indec", 0), r.get("profile_sum", 0)), reverse=True)[:10]
    largest_rows = [
        "| case | vertices | arrows | relations | max rel len | indecs | profile sum |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in largest:
        largest_rows.append(
            f"| `{row['case']}` | {row.get('vertices_count')} | {row.get('arrows_count')} | "
            f"{row.get('relations_count')} | {row.get('max_relation_length')} | "
            f"{row.get('n_indec')} | {row.get('profile_sum')} |"
        )

    mismatch_text = "None." if not mismatched else "\n".join(
        f"- `{r['case']}`: Q(A)={r.get('profile_Q_A')} Q(Aop)={r.get('profile_Q_op')} S(A)={r.get('profile_S_A')}"
        for r in mismatched
    )
    failure_text = "None." if not failures else "\n".join(
        f"- `{r['case']}`: {r.get('status')} {r.get('error', '')}".rstrip()
        for r in failures[:30]
    )

    text = f"""# Systematic Long-Relation String OP Census

Date: {datetime.now().date().isoformat()}

Machine-readable output: `{payload_path.as_posix()}`

## Scope

This census enumerates canonical connected monomial string/no-band cases with
relations of length at most `{args.max_relation_length}` inside the stated
finite bounds and checks

```text
R_Q(A) = R_Q(A^op) = R_S(A)
```

using the QPA AR-knitting backend over `GF(2)`.

- Vertices: `{args.min_vertices}` to `{args.max_vertices}`
- Arrows: `{args.min_arrows}` to `{args.max_arrows}`
- Loops allowed: `{args.allow_loops}`
- Max parallel arrows per ordered pair: `{args.max_parallel}`
- Connected only: `{not args.allow_disconnected}`
- Max relation length: `{args.max_relation_length}`
- Min actual relation length: `{args.min_relation_length}`
- Module floor before QPA: `{args.min_modules}`
- Module cap before QPA: `{args.max_modules}`
- QPA AR-knitting cap: `{args.qpa_cap}`

This is systematic evidence inside a finite monomial string class, not a
theorem for all string algebras.

## Summary

- Unique generated quiver/relation cases before prefilter: `{generation_stats.get("unique_cases", 0)}`
- String/no-band certified cases: `{scan_stats.get("string_no_band_certified", 0)}`
- Skipped under module floor: `{scan_stats.get("module_floor_skipped", 0)}`
- Skipped by module cap: `{scan_stats.get("module_cap_skipped", 0)}`
- QPA attempted cases: `{summary["attempted_qpa_cases"]}`
- Completed QPA cases: `{summary["done"]}`
- OP triple matches: `{summary["matched"]}`
- Mismatches: `{summary["mismatched"]}`
- Failed/timeouts: `{summary["failed_or_timeout"]}`
- Largest matched indecomposable count: `{summary["max_indec_matched"]}`
- Largest matched profile sum: `{summary["max_profile_sum_matched"]}`

## Matched Buckets

{chr(10).join(bucket_rows)}

## Largest Matched Cases

{chr(10).join(largest_rows)}

## Mismatches

{mismatch_text}

## Failed Or Timed Out

{failure_text}
"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-vertices", type=int, default=1)
    parser.add_argument("--max-vertices", type=int, default=3)
    parser.add_argument("--min-arrows", type=int, default=1)
    parser.add_argument("--max-arrows", type=int, default=3)
    parser.add_argument("--allow-loops", action="store_true")
    parser.add_argument("--allow-disconnected", action="store_true")
    parser.add_argument("--max-parallel", type=int, default=2)
    parser.add_argument("--max-relation-length", type=int, default=3)
    parser.add_argument("--min-relation-length", type=int, default=0)
    parser.add_argument("--min-modules", type=int, default=0)
    parser.add_argument("--max-modules", type=int, default=40)
    parser.add_argument("--qpa-cap", type=int, default=60)
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--out", default=None)
    parser.add_argument("--result-out", default=None)
    args = parser.parse_args()
    nonsb_op_test.CAP = args.qpa_cap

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
        lower_bound_cap=None,
    )
    cases = cases[args.start :]
    if args.limit is not None:
        cases = cases[: args.limit]

    stamp = datetime.now().strftime("%Y-%m-%d-%H%M%S")
    out = Path(args.out) if args.out else REPO_ROOT / "data" / f"systematic_long_string_op_census_{stamp}.json"
    result_out = Path(args.result_out) if args.result_out else REPO_ROOT / "results" / f"systematic_long_string_op_census_{stamp}.md"
    started_at = datetime.now().isoformat(timespec="seconds")

    rows: list[dict[str, Any]] = []
    scan_stats: Counter = Counter()
    write_payload(out, started_at, args, rows, generation_stats, scan_stats)

    for index, case in enumerate(cases, start=args.start):
        actual_max_relation_length = max((len(path) for path in case.relations), default=0)
        if actual_max_relation_length < args.min_relation_length:
            scan_stats["relation_floor_skipped"] += 1
            continue
        config_for_certificate = make_config(case, args.max_modules)
        certificate = monomial_string_certificate(config_for_certificate)
        if not certificate.get("representation_finite_by_string_no_band"):
            scan_stats["prefilter_skipped"] += 1
            continue
        scan_stats["string_no_band_certified"] += 1
        module_count = certificate.get("string_module_count")
        if module_count is not None and int(module_count) < args.min_modules:
            scan_stats["module_floor_skipped"] += 1
            continue
        if module_count is not None and int(module_count) > args.max_modules:
            scan_stats["module_cap_skipped"] += 1
            continue

        cfg = op_cfg_from_long(case)
        row = run_case(case.case, cfg, args.timeout)
        row["index"] = index
        row["vertices_count"] = case.vertices
        row["arrows_count"] = len(case.arrows)
        row["relations_count"] = len(case.relations)
        row["max_relation_length"] = actual_max_relation_length
        row["generator_arrows"] = [list(a) for a in case.arrows]
        row["generator_relations"] = [list(r) for r in case.relations]
        row["string_module_count"] = module_count
        row["monomial_string_certificate"] = certificate
        rows.append(row)

        write_payload(out, started_at, args, rows, generation_stats, scan_stats)
        print(
            index,
            case.case,
            row["status"],
            "v=" + str(case.vertices),
            "a=" + str(len(case.arrows)),
            "r=" + str(len(case.relations)),
            "n=" + str(row.get("n_indec")),
            "op=" + str(row.get("op_ok")),
            "dual=" + str(row.get("dual_ok")),
            flush=True,
        )

    write_payload(out, started_at, args, rows, generation_stats, scan_stats)
    write_markdown(result_out, out, args, rows, generation_stats, scan_stats)
    print("SUMMARY", summarize(rows, generation_stats, scan_stats), flush=True)
    print("WROTE", out, flush=True)
    print("WROTE", result_out, flush=True)


if __name__ == "__main__":
    main()
