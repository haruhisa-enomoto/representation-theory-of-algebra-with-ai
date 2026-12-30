#!/usr/bin/env python3
"""Exact rank-four endpoint coefficients for oriented type A.

This is the finite coefficient-determination certificate for the exact
rank-four endpoint formulas.  The boundary-cut order-compression theorem
(Claims 63--64) proves that alternating counts are parity polynomials of
degree at most eight and equioriented counts are polynomials of degree at
most eight.  Nine values in each alternating parity and nine equioriented
values therefore prove the displayed formulas in every rank.

The counter does not enumerate subcategories.  It constructs every rooted
image circuit of premise size at most four from Claim 60's alternating-
subsequence factorization and marks the four-element interval sets which
violate at least one circuit implication.  The equioriented specialization
uses its binary crossing circuits.  A direct source/sink-cover scan through
alternating A_8 is an independent regression check.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/fixed_rank_four_orientation_endpoints.py
"""

from __future__ import annotations

import json
import platform
from itertools import combinations
from math import comb
from pathlib import Path

from subcat.type_a_image_closure import (
    interval_modules,
    requirement_support,
    root_requirements,
)


REPO = Path(__file__).resolve().parents[2]
DATA = REPO / "data/type-a-pretorsion-combinatorics/fixed_rank_four_orientation_endpoints_v1.json"
RESULTS = REPO / "results/type-a-pretorsion-combinatorics/fixed_rank_four_orientation_endpoints_v1.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/"
    "fixed_rank_four_orientation_endpoints.py"
)


def colex_rank_four(items: tuple[int, int, int, int]) -> int:
    """Colexicographic rank in [0, binom(N,4))."""
    a, b, c, d = items
    return a + comb(b, 2) + comb(c, 3) + comb(d, 4)


def alternating_stems(
    n: int, word: str, a: int, b: int, kind: str
) -> dict[int, list[tuple[tuple[int, int], ...]]]:
    """Claim 60 q- or s-stems of sizes one through three at [a,b]."""
    pattern = "RL" if kind == "q" else "LR"
    left_letter = "L" if kind == "q" else "R"
    right_letter = "R" if kind == "q" else "L"
    left_ok = a > 1 and word[a - 2] == left_letter
    right_ok = b < n and word[b - 1] == right_letter
    out: dict[int, list[tuple[tuple[int, int], ...]]] = {
        1: [],
        2: [],
        3: [],
    }

    left_lifts = [a] + (list(range(1, a)) if left_ok else [])
    right_lifts = [b] + (list(range(b + 1, n + 1)) if right_ok else [])
    for left in left_lifts:
        for right in right_lifts:
            if (left, right) != (a, b):
                out[1].append(((left, right),))

    for size in (2, 3):
        for positions in combinations(range(a, b), 2 * size - 2):
            if "".join(word[index - 1] for index in positions) != pattern * (size - 1):
                continue
            images = [(a, positions[1])]
            images.extend(
                (positions[2 * step - 2] + 1, positions[2 * step + 1])
                for step in range(1, size - 1)
            )
            images.append((positions[-2] + 1, b))
            for left in left_lifts:
                for right in right_lifts:
                    premises = images[:]
                    premises[0] = (left, premises[0][1])
                    premises[-1] = (premises[-1][0], right)
                    out[size].append(tuple(premises))
    return out


def alternating_rules(
    n: int,
) -> tuple[int, set[tuple[tuple[int, ...], int]]]:
    word = ("LR" * n)[: n - 1]
    modules = interval_modules(n)
    index = {module: position for position, module in enumerate(modules)}
    rules: set[tuple[tuple[int, ...], int]] = set()
    for a, b in modules:
        q_stems = alternating_stems(n, word, a, b, "q")
        s_stems = alternating_stems(n, word, a, b, "s")
        root = index[(a, b)]
        for q_size in (1, 2, 3):
            for s_size in (1, 2, 3):
                if q_size + s_size > 4:
                    continue
                for q_stem in q_stems[q_size]:
                    for s_stem in s_stems[s_size]:
                        premises = tuple(
                            sorted(index[module] for module in q_stem + s_stem)
                        )
                        if len(premises) == q_size + s_size:
                            rules.add((premises, root))
    return len(modules), rules


def linear_rules(n: int) -> tuple[int, set[tuple[tuple[int, ...], int]]]:
    modules = interval_modules(n)
    index = {module: position for position, module in enumerate(modules)}
    rules: set[tuple[tuple[int, ...], int]] = set()
    for a in range(1, n + 1):
        for b in range(a + 1, n + 1):
            for c in range(b, n):
                for d in range(c + 1, n + 1):
                    premises = tuple(sorted((index[(a, c)], index[(b, d)])))
                    rules.add((premises, index[(b, c)]))
    return len(modules), rules


def defect_from_rules(
    module_count: int, rules: set[tuple[tuple[int, ...], int]]
) -> int:
    universe = comb(module_count, 4)
    marked = bytearray((universe + 7) // 8)

    def mark(items: tuple[int, int, int, int]) -> None:
        rank = colex_rank_four(items)
        marked[rank >> 3] |= 1 << (rank & 7)

    for premises, root in rules:
        available = [
            item
            for item in range(module_count)
            if item not in premises and item != root
        ]
        if len(premises) == 2:
            for first, second in combinations(available, 2):
                mark(tuple(sorted(premises + (first, second))))
        elif len(premises) == 3:
            for item in available:
                mark(tuple(sorted(premises + (item,))))
        else:
            mark(premises)  # type: ignore[arg-type]
    return sum(byte.bit_count() for byte in marked)


def direct_alternating_defect(n: int) -> int:
    """Independent Claim-49 source/sink-cover count, used only through A_8."""
    word = ("LR" * n)[: n - 1]
    modules = interval_modules(n)
    requirements: list[int] = []
    supports: list[list[int]] = []
    for root in modules:
        universe = root_requirements(root, word)
        bits = {requirement: 1 << position for position, requirement in enumerate(universe)}
        requirements.append((1 << len(universe)) - 1)
        supports.append(
            [
                sum(bits[item] for item in requirement_support(module, root, word))
                for module in modules
            ]
        )
    defect = 0
    for chosen in combinations(range(len(modules)), 4):
        for root in range(len(modules)):
            if root in chosen:
                continue
            covered = 0
            for premise in chosen:
                covered |= supports[root][premise]
            if covered == requirements[root]:
                defect += 1
                break
    return defect


def alternating_closed_formula(n: int) -> int:
    m = n // 2
    if n % 2 == 0:
        numerator = m * (m - 1) * (
            1173 * m**6
            + 7745 * m**5
            + 15788 * m**4
            - 641 * m**3
            - 25589 * m**2
            + 864 * m
            + 6516
        )
    else:
        numerator = m * (m + 1) * (
            1173 * m**6
            + 10091 * m**5
            + 29165 * m**4
            + 21249 * m**3
            - 22712 * m**2
            - 4322 * m
            + 3156
        )
    assert numerator % 5040 == 0
    return numerator // 5040


def linear_closed_formula(n: int) -> int:
    numerator = (
        n
        * (n - 2)
        * (n - 1)
        * (n + 1)
        * (n + 7)
        * (n**3 + 11 * n**2 + 30 * n - 72)
    )
    assert numerator % 2880 == 0
    return numerator // 2880


def main() -> None:
    alternating = []
    for n in range(2, 20):
        module_count, rules = alternating_rules(n)
        defect = defect_from_rules(module_count, rules)
        closed = comb(module_count, 4) - defect
        assert closed == alternating_closed_formula(n)
        alternating.append(
            {
                "n": n,
                "module_count": module_count,
                "circuit_rules_size_at_most_4": len(rules),
                "nonclosed_four_sets": defect,
                "closed_four_sets": closed,
            }
        )
        print(f"alternating A_{n}: defect={defect}, closed={closed}")

    direct_checks = []
    for n in range(2, 9):
        direct = direct_alternating_defect(n)
        circuit = alternating[n - 2]["nonclosed_four_sets"]
        assert direct == circuit
        direct_checks.append({"n": n, "defect": direct})

    linear = []
    for n in range(1, 11):
        module_count, rules = linear_rules(n)
        defect = defect_from_rules(module_count, rules)
        closed = comb(module_count, 4) - defect
        assert closed == linear_closed_formula(n)
        linear.append(
            {
                "n": n,
                "module_count": module_count,
                "binary_circuit_rules": len(rules),
                "nonclosed_four_sets": defect,
                "closed_four_sets": closed,
            }
        )

    payload = {
        "name": "fixed_rank_four_orientation_endpoints_v1",
        "date": "2026-08-12",
        "command": COMMAND,
        "python": platform.python_version(),
        "scope": {
            "alternating_formula_determination": "A_2 through A_19; nine values in each parity",
            "linear_formula_determination_and_check": "A_1 through A_10",
            "independent_direct_cover_crosscheck": "alternating A_2 through A_8",
        },
        "method": (
            "Claim 60 alternating-subsequence rooted circuits of premise size <=4; "
            "exact union marked in a colex bitset; independent Claim 49 source/sink-cover scan"
        ),
        "alternating": alternating,
        "linear": linear,
        "direct_crosschecks": direct_checks,
        "formulas": {
            "alternating_even_n_2m": (
                "m(m-1)(1173m^6+7745m^5+15788m^4-641m^3-25589m^2+864m+6516)/5040"
            ),
            "alternating_odd_n_2m_plus_1": (
                "m(m+1)(1173m^6+10091m^5+29165m^4+21249m^3-22712m^2-4322m+3156)/5040"
            ),
            "linear": (
                "n(n-2)(n-1)(n+1)(n+7)(n^3+11n^2+30n-72)/2880"
            ),
        },
    }
    DATA.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(payload, indent=1) + "\n")

    lines = [
        "# Exact fixed-rank-four orientation endpoints",
        "",
        f"- Command: `{COMMAND}`",
        f"- Python: `{payload['python']}`",
        f"- Method: {payload['method']}.",
        "- All formula-determination assertions and the independent direct-cover crosschecks passed.",
        "- Claims 63--64 supply the exact degree-eight (parity-)polynomial bound used for all-rank interpolation.",
        "",
        "## Alternating orientation",
        "",
        "| n | N | circuit rules | nonclosed 4-sets | closed 4-sets |",
        "|---:|---:|---:|---:|---:|",
    ]
    for row in alternating:
        lines.append(
            f"| {row['n']} | {row['module_count']} | "
            f"{row['circuit_rules_size_at_most_4']} | "
            f"{row['nonclosed_four_sets']} | {row['closed_four_sets']} |"
        )
    lines.extend(
        [
            "",
            "## Equioriented orientation",
            "",
            "| n | N | binary circuit rules | nonclosed 4-sets | closed 4-sets |",
            "|---:|---:|---:|---:|---:|",
        ]
    )
    for row in linear:
        lines.append(
            f"| {row['n']} | {row['module_count']} | {row['binary_circuit_rules']} | "
            f"{row['nonclosed_four_sets']} | {row['closed_four_sets']} |"
        )
    RESULTS.write_text("\n".join(lines) + "\n")
    print(f"wrote {DATA.relative_to(REPO)}")
    print(f"wrote {RESULTS.relative_to(REPO)}")


if __name__ == "__main__":
    main()
