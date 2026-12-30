from __future__ import annotations

import argparse
import tempfile
from pathlib import Path
from typing import Any

from subcat.qpa_pipeline_lib import (
    REPO_ROOT,
    apply_exact_strong_sperner,
    build_payload,
    load_config,
    repo_path,
    run_gap_config,
    run_sage_strong_sperner,
    should_run_exact_peck,
    write_payload,
)


DEFAULT_DATA_DIR = REPO_ROOT / "data" / "pipeline_examples"
DEFAULT_RESULT_DIR = REPO_ROOT / "results" / "pipeline_examples"


def markdown_table(rows: list[list[Any]]) -> str:
    return "\n".join("| " + " | ".join(str(item) for item in row) + " |" for row in rows)


def write_markdown(payload: dict[str, Any], path: Path) -> None:
    path = repo_path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if payload.get("gap_status") != "ok":
        text = f"""# {payload["case"]} Pipeline Result

GAP status: `{payload.get("gap_status")}`

```text
{payload.get("gap_output_tail", payload.get("skip_reason", ""))}
```
"""
        path.write_text(text, encoding="utf-8")
        return

    normality_failures = [
        check for check in payload["normality_checks"] if not check["normal"]
    ]
    normality_text = "None"
    if normality_failures:
        normality_text = "\n".join(
            f"- rank {check['lower_rank']}->{check['lower_rank'] + 1}: max violation {check['max_violation']}"
            for check in normality_failures
        )

    module_rows = [
        ["index", "dimension vector", "top vector", "mu"],
        ["---:", "---", "---", "---:"],
    ]
    local_data = {int(key): value for key, value in payload["local_trace_top_data"].items()}
    for module in payload["modules"]:
        module_rows.append(
            [
                module["index"],
                module["dimension_vector"],
                module["top_vector"],
                local_data[module["index"]]["mu"],
            ]
        )

    certificate = payload.get("monomial_string_certificate", {})
    if certificate.get("supported"):
        representation_finite_certificate = (
            "`string algebra conditions + no band`"
            if certificate.get("representation_finite_by_string_no_band")
            else "`not certified by string/no-band check`"
        )
    else:
        representation_finite_certificate = f"`not supported: {certificate.get('reason', 'unknown')}`"

    text = f"""# {payload["case"]} Pipeline Result

## Algebra

- Field: `{payload["field"]}`
- Quiver: `{payload["quiver"]}`
- Relation case: `{payload["relation_case"]}`
- Relations: `{payload["relation"]}`
- Indecomposables: `{payload["module_count"]}`
- Closed sets: `{payload["closed_set_count"]}`
- Representation-finite certificate: {representation_finite_certificate}

## Rank And Peck

- Rank polynomial: `{payload["rank_polynomial"]}`
- Rank symmetric: `{payload["rank_symmetric"]}`
- Rank unimodal: `{payload["rank_unimodal"]}`
- Rank log-concave: `{payload["rank_log_concave"]}`
- Exact width: `{payload["width"]}`
- Maximum rank size: `{payload["max_rank_size"]}`
- Sperner: `{payload["sperner"]}`
- Normalized matching: `{payload["normalized_matching"]}`
- Strong Sperner: `{payload["strong_sperner"]}`
- Peck: `{payload["peck"]}`
- Peck method: `{payload["peck_method"]}`
- Peck status: `{payload["peck_status"]}`

## Supersolvability

- Dependency edges: `{len(payload["dependency_edges"])}`
- Mutual dependency pairs: `{payload["mutual_dependency_pairs"]}`
- Dependency cycle: `{payload["dependency_cycle"]}`
- Supersolvable by dependency acyclicity: `{payload["supersolvable_by_dependency_acyclicity"]}`

## Normality Failures

{normality_text}

## Indecomposable Summary

{markdown_table(module_rows)}
"""
    path.write_text(text, encoding="utf-8")


def default_paths(config: dict[str, Any]) -> tuple[Path, Path]:
    stem = config["case"]
    return DEFAULT_DATA_DIR / f"{stem}.json", DEFAULT_RESULT_DIR / f"{stem}.md"


def run_pipeline(
    config_path: Path,
    data_out: Path | None,
    result_out: Path | None,
    exact_peck: str,
    timeout_seconds: int,
) -> dict[str, Any]:
    config = load_config(config_path)
    if data_out is None or result_out is None:
        default_data, default_result = default_paths(config)
        data_out = data_out or default_data
        result_out = result_out or default_result

    status, output = run_gap_config(config, timeout_seconds)
    payload = build_payload(
        config,
        output if status == "ok" else "",
        gap_status=status,
        gap_output_tail=output[-4000:] if status != "ok" else None,
    )

    data_out = repo_path(data_out)
    result_out = repo_path(result_out)
    write_payload(payload, data_out)

    if should_run_exact_peck(payload, exact_peck):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as data_handle:
            sage_data_out = Path(data_handle.name)
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as result_handle:
            sage_result_out = Path(result_handle.name)
        try:
            analysis = run_sage_strong_sperner(data_out, sage_data_out, sage_result_out)
            payload = apply_exact_strong_sperner(payload, analysis)
            write_payload(payload, data_out)
        finally:
            sage_data_out.unlink(missing_ok=True)
            sage_result_out.unlink(missing_ok=True)

    write_markdown(payload, result_out)
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Config-driven QPA trace-top, quotient-closed, dependency, and Peck pipeline."
    )
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--data-out", type=Path)
    parser.add_argument("--result-out", type=Path)
    parser.add_argument("--exact-peck", choices=["auto", "always", "never"], default="auto")
    parser.add_argument("--timeout-seconds", type=int, default=60)
    args = parser.parse_args()

    payload = run_pipeline(
        args.config,
        args.data_out,
        args.result_out,
        args.exact_peck,
        args.timeout_seconds,
    )

    print(f"case={payload['case']}")
    print(f"gap_status={payload.get('gap_status')}")
    if payload.get("gap_status") == "ok":
        print(f"modules={payload['module_count']} closed_sets={payload['closed_set_count']}")
        print(f"rank_polynomial={payload['rank_polynomial']}")
        print(f"peck={payload['peck']} method={payload['peck_method']} status={payload['peck_status']}")


if __name__ == "__main__":
    main()
