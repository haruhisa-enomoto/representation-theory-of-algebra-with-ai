from __future__ import annotations

import argparse
import json
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from subcat.qpa_pipeline_lib import (
    REPO_ROOT,
    apply_exact_strong_sperner,
    build_payload,
    run_gap_config,
    run_sage_strong_sperner,
    should_run_exact_peck,
    write_payload,
)


DEFAULT_DATA_OUT = REPO_ROOT / "data" / "small_exact_peck_census.json"
DEFAULT_RESULT_OUT = REPO_ROOT / "results" / "small_exact_peck_census.md"


@dataclass(frozen=True)
class CensusFamily:
    name: str
    description: str
    vertex_count: int
    arrows: list[dict[str, Any]]
    relation_codes: dict[str, str]
    relation_subsets: list[tuple[str, ...]]


def relation_subsets(names: list[str], *, require: set[str] | None = None) -> list[tuple[str, ...]]:
    require = require or set()
    subsets: list[tuple[str, ...]] = []
    for mask in range(1, 1 << len(names)):
        subset = tuple(name for index, name in enumerate(names) if mask & (1 << index))
        if require.issubset(subset):
            subsets.append(subset)
    return subsets


FAMILIES = [
    CensusFamily(
        name="section_7_6_nearby",
        description="Three-vertex neighborhood of the unresolved section 7.6 rank candidate.",
        vertex_count=3,
        arrows=[
            {"source": 1, "target": 2, "name": "alpha"},
            {"source": 2, "target": 3, "name": "beta"},
            {"source": 3, "target": 2, "name": "delta"},
        ],
        relation_codes={
            "alpha_beta": "KQ.alpha * KQ.beta",
            "beta_delta": "KQ.beta * KQ.delta",
            "delta_beta": "KQ.delta * KQ.beta",
        },
        relation_subsets=relation_subsets(["alpha_beta", "beta_delta", "delta_beta"]),
    ),
    CensusFamily(
        name="gentle_6_4_nearby_cycle_killed",
        description="Four-vertex neighborhood of the verified gentle section 6.4 example.",
        vertex_count=4,
        arrows=[
            {"source": 2, "target": 3, "name": "alpha"},
            {"source": 3, "target": 4, "name": "beta"},
            {"source": 4, "target": 3, "name": "delta"},
            {"source": 1, "target": 4, "name": "gamma"},
        ],
        relation_codes={
            "alpha_beta": "KQ.alpha * KQ.beta",
            "beta_delta": "KQ.beta * KQ.delta",
            "delta_beta": "KQ.delta * KQ.beta",
            "gamma_delta": "KQ.gamma * KQ.delta",
        },
        relation_subsets=relation_subsets(
            ["alpha_beta", "beta_delta", "delta_beta", "gamma_delta"],
            require={"beta_delta", "delta_beta"},
        ),
    ),
]


def relation_key(subset: tuple[str, ...]) -> str:
    return "__".join(subset) if subset else "none"


def make_config(family: CensusFamily, subset: tuple[str, ...]) -> dict[str, Any]:
    return {
        "case": f"{family.name}__{relation_key(subset)}",
        "family": family.name,
        "vertices": family.vertex_count,
        "arrows": family.arrows,
        "relations": [
            {"name": name, "code": family.relation_codes[name]}
            for name in subset
        ],
        "field": "GF(2)",
    }


def compact_payload(payload: dict[str, Any]) -> dict[str, Any]:
    compact = dict(payload)
    compact.pop("raw_gap_output", None)
    return compact


def run_exact_if_needed(payload: dict[str, Any], exact_peck: str) -> dict[str, Any]:
    if not should_run_exact_peck(payload, exact_peck):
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
        return "not_finite_dimensional"
    if payload.get("gap_status") != "ok":
        return str(payload.get("gap_status", "gap_failure"))
    if payload.get("peck") is True:
        if payload.get("normalized_matching"):
            return "peck_by_normalized_matching"
        return "peck_by_exact_strong_sperner"
    if payload.get("peck") is False:
        if not payload.get("rank_symmetric"):
            return "non_peck_rank_not_symmetric"
        if not payload.get("rank_unimodal"):
            return "non_peck_rank_not_unimodal"
        if not payload.get("sperner"):
            return "non_peck_not_sperner"
        return "non_peck_not_strong_sperner"
    if not payload.get("rank_symmetric", True):
        return "rank_symmetry_failure"
    if not payload.get("rank_unimodal", True):
        return "rank_unimodality_failure"
    if payload.get("sperner") is False:
        return "sperner_failure"
    return "unresolved_strong_sperner"


def scan(timeout_seconds: int, exact_peck: str, verbose: bool) -> list[dict[str, Any]]:
    cases = [
        (family, subset)
        for family in FAMILIES
        for subset in family.relation_subsets
    ]
    rows: list[dict[str, Any]] = []
    for index, (family, subset) in enumerate(cases, start=1):
        config = make_config(family, subset)
        if verbose:
            print(f"[{index}/{len(cases)}] {config['case']}", flush=True)
        status, output = run_gap_config(config, timeout_seconds)
        payload = build_payload(
            config,
            output if status == "ok" else "",
            gap_status=status,
            gap_output_tail=output[-4000:] if status != "ok" else None,
        )
        if status == "ok":
            try:
                payload = run_exact_if_needed(payload, exact_peck)
            except Exception as exc:
                payload["exact_peck_error"] = str(exc)
                payload["peck_method"] = "greene_kleitman_error"
                payload["peck_status"] = "exact_peck_error"
        payload["family"] = family.name
        payload["family_description"] = family.description
        payload["relation_subset"] = list(subset)
        payload["interest"] = classify_interest(payload)
        rows.append(compact_payload(payload))
    return rows


def count_rows(rows: list[dict[str, Any]], predicate: Any) -> int:
    return sum(1 for row in rows if predicate(row))


def markdown_bool(value: Any) -> str:
    if value is True:
        return "yes"
    if value is False:
        return "no"
    if value is None:
        return "unknown"
    return str(value)


def write_markdown(rows: list[dict[str, Any]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    finite_rows = [row for row in rows if row.get("gap_status") == "ok"]
    non_peck_rows = [row for row in finite_rows if row.get("peck") is False or row["interest"].startswith(("rank_", "sperner_"))]
    unresolved_rows = [row for row in finite_rows if row.get("peck") is None and not row["interest"].startswith(("rank_", "sperner_"))]
    normality_failures = [row for row in finite_rows if row.get("normalized_matching") is False]
    exact_rows = [row for row in finite_rows if row.get("peck_method") == "greene_kleitman"]

    table = [
        "| family | relations | status | indecs | closed | rank polynomial | normal | Peck | method | interest |",
        "|---|---|---|---:|---:|---|---|---|---|---|",
    ]
    for row in rows:
        table.append(
            "| {family} | `{relations}` | {status} | {modules} | {closed} | `{rank}` | {normal} | {peck} | `{method}` | `{interest}` |".format(
                family=row["family"],
                relations=",".join(row["relation_subset"]),
                status=row.get("gap_status"),
                modules=row.get("module_count", ""),
                closed=row.get("closed_set_count", ""),
                rank=row.get("rank_polynomial", ""),
                normal=markdown_bool(row.get("normalized_matching")),
                peck=markdown_bool(row.get("peck")),
                method=row.get("peck_method", ""),
                interest=row["interest"],
            )
        )

    normality_table = [
        "| family | relations | failures | exact Peck method | Peck |",
        "|---|---|---|---|---|",
    ]
    for row in normality_failures:
        failures = [
            f"{check['lower_rank']}->{check['lower_rank'] + 1} (violation {check['max_violation']})"
            for check in row.get("normality_checks", [])
            if not check["normal"]
        ]
        normality_table.append(
            "| {family} | `{relations}` | {failures} | `{method}` | {peck} |".format(
                family=row["family"],
                relations=",".join(row["relation_subset"]),
                failures=", ".join(failures),
                method=row.get("peck_method", ""),
                peck=markdown_bool(row.get("peck")),
            )
        )

    text = f"""# Small Exact Peck Census

This census reruns the small monomial/gentle neighborhoods through the config-driven QPA trace-top pipeline.
It treats normalized matching only as a sufficient certificate. When rank symmetry and unimodality survive but normalized matching fails, it runs the exact Sage Greene-Kleitman strong-Sperner check.

## Summary

- Total cases attempted: `{len(rows)}`
- Finite-dimensional cases analyzed: `{len(finite_rows)}`
- Cases certified Peck by normalized matching: `{count_rows(finite_rows, lambda row: row.get("peck") is True and row.get("normalized_matching") is True)}`
- Cases certified Peck by exact Greene-Kleitman after normality failure: `{len(exact_rows)}`
- Genuine non-Peck or rank/Sperner failures found: `{len(non_peck_rows)}`
- Unresolved finite cases: `{len(unresolved_rows)}`

## Cases

{chr(10).join(table)}

## Normality Failures Resolved Exactly

{chr(10).join(normality_table) if normality_failures else "None"}
"""
    path.write_text(text, encoding="utf-8")


def write_data(rows: list[dict[str, Any]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "description": "Exact small Peck census using QPA trace-top closures and Sage Greene-Kleitman where needed.",
        "families": [
            {
                "name": family.name,
                "description": family.description,
                "vertex_count": family.vertex_count,
                "arrows": family.arrows,
                "relation_names": list(family.relation_codes),
                "relation_subsets": [list(subset) for subset in family.relation_subsets],
            }
            for family in FAMILIES
        ],
        "rows": rows,
    }
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Exact small Peck census for monomial/gentle trace-top lattices.")
    parser.add_argument("--timeout-seconds", type=int, default=60)
    parser.add_argument("--exact-peck", choices=["auto", "always", "never"], default="auto")
    parser.add_argument("--data-out", type=Path, default=DEFAULT_DATA_OUT)
    parser.add_argument("--result-out", type=Path, default=DEFAULT_RESULT_OUT)
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    data_out = args.data_out if args.data_out.is_absolute() else REPO_ROOT / args.data_out
    result_out = args.result_out if args.result_out.is_absolute() else REPO_ROOT / args.result_out

    rows = scan(args.timeout_seconds, args.exact_peck, verbose=not args.quiet)
    write_data(rows, data_out)
    write_markdown(rows, result_out)

    print(f"wrote {data_out.relative_to(REPO_ROOT)}")
    print(f"wrote {result_out.relative_to(REPO_ROOT)}")
    print(
        "summary: finite={finite} peck={peck} non_peck_or_rank_failures={non_peck} unresolved={unresolved}".format(
            finite=count_rows(rows, lambda row: row.get("gap_status") == "ok"),
            peck=count_rows(rows, lambda row: row.get("peck") is True),
            non_peck=count_rows(
                rows,
                lambda row: row.get("peck") is False or row["interest"].startswith(("rank_", "sperner_")),
            ),
            unresolved=count_rows(rows, lambda row: row.get("gap_status") == "ok" and row.get("peck") is None),
        )
    )


if __name__ == "__main__":
    main()
