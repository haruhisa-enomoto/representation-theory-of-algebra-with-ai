#!/usr/bin/env python3
"""Check the image-closed middle theorem for equioriented type A.

Conventions: A = k(1 -> 2 -> ... -> n), with indecomposables M[a,b].
The stored QPA masks use their own canonical module order, so this script
translates them to lexicographic interval masks before comparison.

For an image-closed additive subcategory Z, the candidate maximal first half
has row vector

    u_a = min({d-1 : some M[c,d] in Z with c<a, but M[a,d] not in Z}
              union {n}).

The script exhaustively checks the elementary hypotheses of linear-A Theorem
T1 (ledger row 30), equality with every stored realized-middle set for n=2..5,
and maximality of the candidate first half in every fixed-Z fiber.
"""

from __future__ import annotations

import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

from subcat.qpa_pipeline_lib import REPO_ROOT


OUTPUT = (
    REPO_ROOT
    / "data/pretorsion-partner/pretorsion_middle_image_closed_linear_a.json"
)
MARKDOWN = (
    REPO_ROOT
    / "results/pretorsion-partner/pretorsion_middle_image_closed_linear_a.md"
)
INPUTS = (
    REPO_ROOT / "data/pretorsion_residual_qpa.json",
    REPO_ROOT / "data/pretorsion_residual_qpa_a5_linear.json",
)


def intervals(n: int) -> list[tuple[int, int]]:
    return [(a, b) for a in range(1, n + 1) for b in range(a, n + 1)]


def members(mask: int, objects: list[tuple[int, int]]) -> list[tuple[int, int]]:
    return [obj for i, obj in enumerate(objects) if mask >> i & 1]


def image_rules(
    objects: list[tuple[int, int]],
) -> list[tuple[int, int, int]]:
    """Rules X,Y in Z => im(f) in Z for every nonzero indec map X->Y."""
    position = {obj: i for i, obj in enumerate(objects)}
    rules = []
    for i, (a, b) in enumerate(objects):
        for j, (c, d) in enumerate(objects):
            # Hom(M[a,b],M[c,d]) != 0 iff c <= a <= d <= b;
            # every nonzero map then has image M[a,d].
            if c <= a <= d <= b:
                rules.append((i, j, position[(a, d)]))
    return rules


def is_image_closed(mask: int, rules: list[tuple[int, int, int]]) -> bool:
    return all(
        not (mask >> source & 1 and mask >> target & 1)
        or mask >> image & 1
        for source, target, image in rules
    )


def upper_vector(
    n: int, z_mask: int, objects: list[tuple[int, int]]
) -> tuple[int, ...]:
    position = {obj: i for i, obj in enumerate(objects)}
    result = []
    for a in range(1, n + 1):
        blockers = [
            d - 1
            for d in range(a, n + 1)
            if not (z_mask >> position[(a, d)] & 1)
            and any(
                z_mask >> position[(c, d)] & 1 for c in range(1, a)
            )
        ]
        result.append(min(blockers, default=n))
    return tuple(result)


def row_mask(
    beta: tuple[int, ...], objects: list[tuple[int, int]]
) -> int:
    return sum(
        1 << i
        for i, (a, b) in enumerate(objects)
        if b <= beta[a - 1]
    )


def lower_vector(
    n: int, z_mask: int, objects: list[tuple[int, int]]
) -> tuple[int, ...]:
    position = {obj: i for i, obj in enumerate(objects)}
    result = []
    for b in range(1, n + 1):
        blockers = [
            a + 1
            for a in range(1, b + 1)
            if not (z_mask >> position[(a, b)] & 1)
            and any(
                z_mask >> position[(a, d)] & 1 for d in range(b + 1, n + 1)
            )
        ]
        result.append(max(blockers, default=1))
    return tuple(result)


def column_mask(
    alpha: tuple[int, ...], objects: list[tuple[int, int]]
) -> int:
    return sum(
        1 << i
        for i, (a, b) in enumerate(objects)
        if a >= alpha[b - 1]
    )


def z0_mask(
    beta: tuple[int, ...], objects: list[tuple[int, int]]
) -> int:
    return sum(
        1 << i
        for i, (a, d) in enumerate(objects)
        if d <= beta[a - 1]
        and any(beta[c - 1] == d - 1 for c in range(1, a))
    )


def column_closed_in_t(
    z_mask: int,
    beta: tuple[int, ...],
    objects: list[tuple[int, int]],
) -> bool:
    position = {obj: i for i, obj in enumerate(objects)}
    for d in range(1, len(beta) + 1):
        for a in range(1, d + 1):
            if not (z_mask >> position[(a, d)] & 1):
                continue
            for later in range(a, d + 1):
                if beta[later - 1] >= d and not (
                    z_mask >> position[(later, d)] & 1
                ):
                    return False
    return True


def load_stored_cases() -> dict[int, dict[str, Any]]:
    result: dict[int, dict[str, Any]] = {}
    for path in INPUTS:
        payload = json.loads(path.read_text(encoding="utf-8"))
        for case in payload["cases"]:
            if case["case"] != "A2_hereditary" and "linear_hereditary" not in case["case"]:
                continue
            n = len(case["modules"][0]["dimension_vector"])
            result[n] = case
    return result


def stored_to_interval_map(
    case: dict[str, Any], objects: list[tuple[int, int]]
) -> dict[int, int]:
    position = {obj: i for i, obj in enumerate(objects)}
    result = {}
    for stored_index, module in enumerate(case["modules"]):
        support = [
            vertex + 1
            for vertex, dimension in enumerate(module["dimension_vector"])
            if dimension
        ]
        assert support == list(range(min(support), max(support) + 1))
        assert all(dimension in {0, 1} for dimension in module["dimension_vector"])
        result[stored_index] = position[(min(support), max(support))]
    return result


def translate_mask(mask: int, translation: dict[int, int]) -> int:
    return sum(
        1 << interval_index
        for stored_index, interval_index in translation.items()
        if mask >> stored_index & 1
    )


def analyze(n: int, stored: dict[str, Any] | None) -> dict[str, Any]:
    objects = intervals(n)
    rules = image_rules(objects)
    image_closed = {
        mask
        for mask in range(1 << len(objects))
        if is_image_closed(mask, rules)
    }

    construction_failures = []
    candidate_t_by_z = {}
    candidate_f_by_z = {}
    for z_mask in sorted(image_closed):
        beta = upper_vector(n, z_mask, objects)
        t_mask = row_mask(beta, objects)
        z0 = z0_mask(beta, objects)
        contains_z = z_mask & ~t_mask == 0
        column_closed = column_closed_in_t(z_mask, beta, objects)
        contains_z0 = z0 & ~z_mask == 0
        candidate_t_by_z[z_mask] = t_mask
        candidate_f_by_z[z_mask] = column_mask(
            lower_vector(n, z_mask, objects), objects
        )
        if not (contains_z and column_closed and contains_z0):
            construction_failures.append(
                {
                    "Z": z_mask,
                    "Z_intervals": members(z_mask, objects),
                    "u": beta,
                    "T": t_mask,
                    "Z0": z0,
                    "contains_Z": contains_z,
                    "column_closed_in_T": column_closed,
                    "contains_Z0": contains_z0,
                }
            )

    row: dict[str, Any] = {
        "n": n,
        "indecomposable_count": len(objects),
        "additive_subcategory_count": 1 << len(objects),
        "image_closed_count": len(image_closed),
        "construction_failures": construction_failures,
    }
    if stored is None:
        row["stored_census_comparison"] = None
        return row

    translation = stored_to_interval_map(stored, objects)
    pairs = [
        (
            translate_mask(pair["T_mask"], translation),
            translate_mask(pair["F_mask"], translation),
        )
        for pair in stored["pretorsion_pairs"]
    ]
    realized = {t_mask & f_mask for t_mask, f_mask in pairs}
    pair_tz = {(t_mask, t_mask & f_mask) for t_mask, f_mask in pairs}
    pair_fz = {(f_mask, t_mask & f_mask) for t_mask, f_mask in pairs}
    pairs_by_z: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for t_mask, f_mask in pairs:
        pairs_by_z[t_mask & f_mask].append((t_mask, f_mask))
    maximal_t_failures = []
    maximal_f_failures = []
    candidate_t_pair_failures = []
    candidate_f_pair_failures = []
    for z_mask, candidate_t in candidate_t_by_z.items():
        candidate_f = candidate_f_by_z[z_mask]
        if (candidate_t, z_mask) not in pair_tz:
            candidate_t_pair_failures.append(z_mask)
        if (candidate_f, z_mask) not in pair_fz:
            candidate_f_pair_failures.append(z_mask)
        for t_mask, f_mask in pairs_by_z[z_mask]:
            if t_mask & ~candidate_t:
                maximal_t_failures.append(
                    {
                        "Z": z_mask,
                        "candidate_T": candidate_t,
                        "larger_witness_T": t_mask,
                    }
                )
                break
        for t_mask, f_mask in pairs_by_z[z_mask]:
            if f_mask & ~candidate_f:
                maximal_f_failures.append(
                    {
                        "Z": z_mask,
                        "candidate_F": candidate_f,
                        "larger_witness_F": f_mask,
                    }
                )
                break

    row["stored_census_comparison"] = {
        "case": stored["case"],
        "pretorsion_count": len(pairs),
        "realized_middle_count": len(realized),
        "image_closed_not_realized": sorted(image_closed - realized),
        "realized_not_image_closed": sorted(realized - image_closed),
        "candidate_T_pair_failures": candidate_t_pair_failures,
        "candidate_F_pair_failures": candidate_f_pair_failures,
        "maximal_T_failures": maximal_t_failures,
        "maximal_F_failures": maximal_f_failures,
    }
    return row


def render(payload: dict[str, Any]) -> str:
    lines = [
        "# Image-closed middles for equioriented type A",
        "",
        f"Generated: {payload['generated_at']}",
        "",
        "Conventions: `A = k(1 -> 2 -> ... -> n)` and indecomposables are",
        "intervals `M[a,b]`. Computation is field-independent interval",
        "combinatorics; stored pretorsion censuses used for comparison were",
        "computed in QPA over GF(2).",
        "",
        "Exact command:",
        "`bash tools/uv-run python experiments/pretorsion-partner/pretorsion_middle_image_closed_linear_a.py`",
        "",
        "| n | indecs | additive subcats | image-closed | realized middles | construction | census equality | extremal halves |",
        "|---:|---:|---:|---:|---:|---|---|---|",
    ]
    for row in payload["cases"]:
        comparison = row["stored_census_comparison"]
        if comparison is None:
            realized = "—"
            census = "—"
            extremal = "—"
        else:
            realized = str(comparison["realized_middle_count"])
            census = (
                "pass"
                if not comparison["image_closed_not_realized"]
                and not comparison["realized_not_image_closed"]
                and not comparison["candidate_T_pair_failures"]
                and not comparison["candidate_F_pair_failures"]
                else "FAIL"
            )
            extremal = (
                "pass"
                if not comparison["maximal_T_failures"]
                and not comparison["maximal_F_failures"]
                else "FAIL"
            )
        construction = "pass" if not row["construction_failures"] else "FAIL"
        lines.append(
            f"| {row['n']} | {row['indecomposable_count']} | "
            f"{row['additive_subcategory_count']} | {row['image_closed_count']} | "
            f"{realized} | {construction} | {census} | {extremal} |"
        )
    lines.extend(
        [
            "",
            "The construction column checks `Z <= T^+(Z)`, closure under",
            "submodules lying in `T^+(Z)`, and `Z0(T^+(Z)) <= Z` for every",
            "image-closed mask. The last two columns independently compare",
            "against every stored pretorsion pair for linear A2--A5. The",
            "extremal check covers both the maximal quotient-closed first half",
            "and its dual, the maximal submodule-closed second half.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    stored = load_stored_cases()
    cases = [analyze(n, stored.get(n)) for n in range(1, 6)]
    payload = {
        "schema": "pretorsion_middle_image_closed_linear_a_v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "conventions": {
            "algebra": "k(1->2->...->n)",
            "indecomposable": "M[a,b]",
            "hom_rule": "Hom(M[a,b],M[c,d]) nonzero iff c<=a<=d<=b; image M[a,d]",
            "qpa_field_for_stored_censuses": "GF(2)",
        },
        "inputs": [str(path.relative_to(REPO_ROOT)) for path in INPUTS],
        "command": "bash tools/uv-run python experiments/pretorsion-partner/pretorsion_middle_image_closed_linear_a.py",
        "cases": cases,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    MARKDOWN.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    summary = render(payload)
    MARKDOWN.write_text(summary, encoding="utf-8")
    print(summary, end="")


if __name__ == "__main__":
    main()
