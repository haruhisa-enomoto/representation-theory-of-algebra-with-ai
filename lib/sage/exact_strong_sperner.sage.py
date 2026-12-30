from __future__ import annotations

import argparse
import json
from pathlib import Path
from time import monotonic

from sage.all import Poset


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUTS = [
    REPO_ROOT / "data" / "string_7_6_rank_beta_delta.json",
    REPO_ROOT / "data" / "string_7_6_rank_delta_beta.json",
]
DEFAULT_DATA_OUT = REPO_ROOT / "data" / "exact_strong_sperner_normality_failures.json"
DEFAULT_RESULT_OUT = REPO_ROOT / "results" / "exact_strong_sperner_normality_failures.md"


def display_path(path: Path) -> str:
    try:
        return str(path.relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


def expected_k_family_sizes(rank_polynomial: list[int]) -> dict[int, int]:
    sizes = sorted(rank_polynomial, reverse=True)
    return {k: sum(sizes[:k]) for k in range(1, len(rank_polynomial) + 1)}


def is_rank_symmetric(coefficients: list[int]) -> bool:
    return coefficients == list(reversed(coefficients))


def is_unimodal(coefficients: list[int]) -> bool:
    if not coefficients:
        return True
    peak_index = max(range(len(coefficients)), key=coefficients.__getitem__)
    return all(coefficients[i] <= coefficients[i + 1] for i in range(peak_index)) and all(
        coefficients[i] >= coefficients[i + 1] for i in range(peak_index, len(coefficients) - 1)
    )


def inclusion_relations(closed_sets: list[int]) -> list[tuple[int, int]]:
    return [
        (lower_index, upper_index)
        for lower_index, lower in enumerate(closed_sets)
        for upper_index, upper in enumerate(closed_sets)
        if lower_index != upper_index and lower & ~upper == 0
    ]


def greene_antichain_maxima(closed_sets: list[int]) -> list[int]:
    poset = Poset((list(range(len(closed_sets))), inclusion_relations(closed_sets)))
    chain_increment_partition = poset.greene_shape()
    antichain_increment_partition = chain_increment_partition.conjugate()
    increments = list(antichain_increment_partition)
    maxima = []
    total = 0
    for increment in increments:
        total += int(increment)
        maxima.append(total)
    while len(maxima) < len(closed_sets):
        maxima.append(len(closed_sets))
    return maxima


def analyze_input(path: Path) -> dict:
    start = monotonic()
    payload = json.loads(path.read_text(encoding="utf-8"))
    closed_sets = [int(mask) for mask in payload["closed_sets_bitmasks"]]
    rank_polynomial = [int(value) for value in payload["rank_polynomial"]]
    expected = expected_k_family_sizes(rank_polynomial)
    maxima = greene_antichain_maxima(closed_sets)

    nonmatching = []
    k_results = []
    for k in range(1, len(rank_polynomial) + 1):
        result = {
            "k": k,
            "expected_sum_largest_ranks": expected[k],
            "maximum_k_family_size": maxima[k - 1],
            "matches_strong_sperner_bound": maxima[k - 1] == expected[k],
        }
        k_results.append(result)
        if not result["matches_strong_sperner_bound"]:
            nonmatching.append(result)

    rank_symmetric = is_rank_symmetric(rank_polynomial)
    rank_unimodal = is_unimodal(rank_polynomial)
    strong_sperner = not nonmatching

    return {
        "input": display_path(path),
        "case": payload.get("case", path.stem),
        "relation_case": payload.get("relation_case"),
        "relation": payload.get("relation"),
        "module_count": payload["module_count"],
        "closed_set_count": len(closed_sets),
        "rank_polynomial": rank_polynomial,
        "rank_symmetric": rank_symmetric,
        "rank_unimodal": rank_unimodal,
        "strong_sperner": strong_sperner,
        "peck": rank_symmetric and rank_unimodal and strong_sperner,
        "nonmatching_k_results": nonmatching,
        "k_results": k_results,
        "seconds": monotonic() - start,
    }


def write_markdown(analyses: list[dict], path: Path) -> None:
    rows = [
        "| input | relation case | closed sets | rank symmetric | rank unimodal | strong Sperner | Peck | seconds |",
        "|---|---|---:|---|---|---|---|---:|",
    ]
    for analysis in analyses:
        rows.append(
            "| {input} | {relation_case} | {closed_set_count} | {rank_symmetric} | {rank_unimodal} | {strong_sperner} | {peck} | {seconds:.3f} |".format(
                **analysis,
            )
        )

    detail_sections = []
    for analysis in analyses:
        detail_rows = [
            "| k | sum of k largest ranks | max k-family size | match |",
            "|---:|---:|---:|---|",
        ]
        for result in analysis["k_results"]:
            detail_rows.append(
                "| {k} | {expected_sum_largest_ranks} | {maximum_k_family_size} | {matches_strong_sperner_bound} |".format(
                    **result
                )
            )
        detail_sections.append(f"### {analysis['input']}\n\n{chr(10).join(detail_rows)}")

    text = f"""# Exact Strong Sperner Check For Normality-Failure Cases

This Sage check resolves the two current normality-failure cases using Greene-Kleitman theory.

For a finite poset, Sage's `greene_shape()` gives the Greene-Kleitman partition. Its conjugate gives the increments of the maximum size of a union of `k` antichains. Thus the table below computes the maximum `k`-family size exactly and compares it with the sum of the `k` largest rank sizes.

The poset is Peck iff it is rank-symmetric, rank-unimodal, and strongly Sperner.

## Summary

{chr(10).join(rows)}

## k-Family Maxima

{chr(10).join(detail_sections)}
"""
    path.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Exact Greene-Kleitman strong-Sperner checker.")
    parser.add_argument("--input", type=Path, action="append", dest="inputs")
    parser.add_argument("--data-out", type=Path, default=DEFAULT_DATA_OUT)
    parser.add_argument("--result-out", type=Path, default=DEFAULT_RESULT_OUT)
    args = parser.parse_args()

    inputs = args.inputs if args.inputs else DEFAULT_INPUTS
    inputs = [path if path.is_absolute() else REPO_ROOT / path for path in inputs]
    data_out = args.data_out if args.data_out.is_absolute() else REPO_ROOT / args.data_out
    result_out = args.result_out if args.result_out.is_absolute() else REPO_ROOT / args.result_out

    analyses = [analyze_input(path) for path in inputs]
    data_out.parent.mkdir(parents=True, exist_ok=True)
    result_out.parent.mkdir(parents=True, exist_ok=True)
    data_out.write_text(json.dumps({"analyses": analyses}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_markdown(analyses, result_out)

    print(f"wrote {display_path(data_out)}")
    print(f"wrote {display_path(result_out)}")
    for analysis in analyses:
        print(
            f"{analysis['input']}: strong_sperner={analysis['strong_sperner']} "
            f"peck={analysis['peck']} seconds={analysis['seconds']:.3f}"
        )


if __name__ == "__main__":
    main()
