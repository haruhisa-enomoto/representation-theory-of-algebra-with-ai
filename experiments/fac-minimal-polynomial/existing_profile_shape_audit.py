"""Audit Fac-minimal coefficient shape in the existing OP profile corpus.

This is a derived audit: it performs no module-category computation.  It reads
the certified bivariate lower-cover profiles in
``data/op-invariance/extreme_point_bivariate_profile.json``, specializes away
the subcategory level, and checks log-concavity and ultra-log-concavity of the
resulting Fac-minimal and conormal coefficient sequences.

Run at repository root:

    bash tools/uv-run python \
      experiments/fac-minimal-polynomial/existing_profile_shape_audit.py
"""

from __future__ import annotations

from collections import defaultdict
from datetime import datetime
import json
from math import comb
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/op-invariance/extreme_point_bivariate_profile.json"
OUT_JSON = ROOT / "data/fac-minimal-polynomial/existing_profile_shape_audit.json"
OUT_MD = ROOT / "results/fac-minimal-polynomial/existing_profile_shape_audit.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/fac-minimal-polynomial/existing_profile_shape_audit.py"
)


def coefficient_sequence(rows: list[list[int]]) -> list[int]:
    by_degree: dict[int, int] = defaultdict(int)
    for _level, degree, count in rows:
        by_degree[degree] += count
    return [by_degree[k] for k in range(max(by_degree) + 1)]


def log_concavity_slacks(coefficients: list[int]) -> list[int]:
    return [
        coefficients[k] ** 2 - coefficients[k - 1] * coefficients[k + 1]
        for k in range(1, len(coefficients) - 1)
    ]


def ultra_log_concavity_slacks(
    coefficients: list[int], ground_size: int
) -> list[int]:
    """Return exact cleared-denominator slacks.

    The k-th entry is nonnegative exactly when

        (a_k / binom(n,k))^2
          >= (a_(k-1) / binom(n,k-1))
             (a_(k+1) / binom(n,k+1)).
    """

    return [
        coefficients[k] ** 2
        * comb(ground_size, k - 1)
        * comb(ground_size, k + 1)
        - coefficients[k - 1]
        * coefficients[k + 1]
        * comb(ground_size, k) ** 2
        for k in range(1, len(coefficients) - 1)
    ]


def polynomial_text(coefficients: list[int]) -> str:
    terms = []
    for degree, coefficient in enumerate(coefficients):
        if not coefficient:
            continue
        if degree == 0:
            terms.append(str(coefficient))
            continue
        variable = "t" if degree == 1 else f"t^{degree}"
        terms.append(variable if coefficient == 1 else f"{coefficient}{variable}")
    return " + ".join(terms)


def main() -> None:
    source = json.loads(SOURCE.read_text())
    records = []
    all_lc = True
    all_ulc = True
    for case, profile in source["results"].items():
        for side, label, total_key in (
            ("q", "normal", "lq_size"),
            ("s", "conormal", "ls_size"),
        ):
            coefficients = coefficient_sequence(profile[f"down_{side}"])
            lc_slacks = log_concavity_slacks(coefficients)
            ulc_slacks = ultra_log_concavity_slacks(coefficients, profile["n"])
            internal_zero_free = all(coefficient > 0 for coefficient in coefficients)
            total_matches = sum(coefficients) == profile[total_key]
            boundary_matches = coefficients[:2] == [1, profile["n"]]
            lc = all(slack >= 0 for slack in lc_slacks)
            ulc = all(slack >= 0 for slack in ulc_slacks)
            if not (internal_zero_free and total_matches and boundary_matches):
                raise AssertionError((case, side, coefficients))
            all_lc &= lc
            all_ulc &= ulc
            records.append(
                {
                    "case": case,
                    "side": label,
                    "ground_size": profile["n"],
                    "coefficients": coefficients,
                    "polynomial": polynomial_text(coefficients),
                    "total": sum(coefficients),
                    "log_concave": lc,
                    "log_concavity_slacks": lc_slacks,
                    "ultra_log_concave": ulc,
                    "ultra_log_concavity_cleared_slacks": ulc_slacks,
                }
            )

    timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
    output = {
        "date": timestamp,
        "agent": "Codex",
        "command": COMMAND,
        "source": str(SOURCE.relative_to(ROOT)),
        "source_conventions": source["conventions"],
        "scope": {
            "algebras": len(source["results"]),
            "side_profiles": len(records),
            "description": (
                "the quotient and submodule lower-cover profiles of all "
                "nineteen fixed GF(2) algebras in the source certificate"
            ),
        },
        "all_log_concave": all_lc,
        "all_ultra_log_concave": all_ulc,
        "records": records,
    }
    OUT_JSON.write_text(json.dumps(output, indent=2) + "\n")

    lines = [
        "# Existing-profile Fac-minimal shape audit",
        "",
        f"Date: {timestamp}",
        f"Agent: Codex",
        f"Command: `{COMMAND}`",
        f"Source: `{SOURCE.relative_to(ROOT)}`",
        "",
        "This is a derived audit of an existing certified computation; it does "
        "not rerun QPA or recompute any module category.",
        "",
        "For `a_k` equal to the number of basic normal modules with `k` "
        "indecomposable summands, ultra-log-concavity means",
        "",
        "```text",
        "(a_k / binom(N,k))^2",
        "  >= (a_(k-1) / binom(N,k-1)) (a_(k+1) / binom(N,k+1)).",
        "```",
        "",
        f"All {len(records)} side profiles ({len(source['results'])} algebras, "
        "normal and conormal sides) are log-concave: **"
        f"{str(all_lc).lower()}**.",
        f"All {len(records)} side profiles are ultra-log-concave: **"
        f"{str(all_ulc).lower()}**.",
        "",
        "The exact scope remains the source scope: right modules over `GF(2)` "
        "for the nineteen named fixed algebras.  This is bounded evidence, not "
        "a proof for all representation-finite algebras.",
        "",
        "| case | side | `N` | coefficient sequence |",
        "|---|---|---:|---|",
    ]
    for record in records:
        lines.append(
            f"| {record['case']} | {record['side']} | "
            f"{record['ground_size']} | `{record['coefficients']}` |"
        )
    lines.extend(
        [
            "",
            "The JSON output records every ordinary and cleared-denominator "
            "ultra-log-concavity slack exactly.",
            "",
        ]
    )
    OUT_MD.write_text("\n".join(lines))


if __name__ == "__main__":
    main()
