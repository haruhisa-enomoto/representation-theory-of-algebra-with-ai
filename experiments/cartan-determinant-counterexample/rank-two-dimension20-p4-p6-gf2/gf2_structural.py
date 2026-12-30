#!/usr/bin/env python3
"""Structural census of every PBW-flat binary P4 normal-form tail."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from collections import Counter
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_canonical_basis,
    gf2_full_left_factor_space,
    gf2_full_right_factor_space,
    gf2_intersection_basis,
    gf2_span,
    gf2_tensor_subspace,
    positive_integral_weight,
    saorin_guard_sequence,
)


ARROWS = (2, 2)
NAMES = (("a", "b"), ("c", "d"))


def path_bits(start: int, word: str) -> int:
    words = bipartite_words(ARROWS, start, len(word))
    encoded = tuple(
        NAMES[(start + index) % 2].index(letter)
        for index, letter in enumerate(word)
    )
    return 1 << words.index(encoded)


def top_dimensions(row: dict[str, int]) -> tuple[int, int, int, int]:
    r0_leading = (
        path_bits(0, "ad"),
        path_bits(0, "bc"),
        path_bits(0, "bd"),
    )
    r0_tails = (
        row["alpha"] | row["A"] << 1,
        row["beta"] | row["B"] << 1,
        row["gamma"] | row["C"] << 1,
    )
    r1_leading = (
        path_bits(1, "cb"),
        path_bits(1, "db"),
    )
    r1_tails = (
        row["p"] | row["q"] << 1 | row["P"] << 2,
        row["r"] | row["s"] << 1 | row["R"] << 2,
    )

    def actual_xor(leaders, tails):
        answer = []
        for coefficients in range(1 << len(leaders)):
            leading = 0
            tail = 0
            for index in range(len(leaders)):
                if coefficients >> index & 1:
                    leading ^= leaders[index]
                    tail ^= tails[index]
            if tail == 0:
                answer.append(leading)
        return gf2_canonical_basis(answer)

    r0 = actual_xor(r0_leading, r0_tails)
    r1 = actual_xor(r1_leading, r1_tails)
    left0 = gf2_full_left_factor_space(gf2_span(r0), 2, 2)
    right0 = gf2_full_right_factor_space(gf2_span(r0), 2, 2)
    left1 = gf2_full_left_factor_space(gf2_span(r1), 2, 2)
    right1 = gf2_full_right_factor_space(gf2_span(r1), 2, 2)
    tests = (
        gf2_intersection_basis(
            r0,
            gf2_tensor_subspace((1, 2), left1, 2),
        ),
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace((1, 2), left0, 2),
        ),
        gf2_intersection_basis(
            r0,
            gf2_tensor_subspace(right1, (1, 2), 2),
        ),
        gf2_intersection_basis(
            r1,
            gf2_tensor_subspace(right0, (1, 2), 2),
        ),
    )
    return tuple(len(value) for value in tests)


def count_vector(word: str) -> tuple[int, int, int, int]:
    return tuple(word.count(name) for name in ("a", "b", "c", "d"))


def grading(row: dict[str, int]):
    relations = [
        ("ad", ("acac", row["alpha"]), ("acacac", row["A"])),
        ("bc", ("acac", row["beta"]), ("acacac", row["B"])),
        ("bd", ("acac", row["gamma"]), ("acacac", row["C"])),
        (
            "cb",
            ("caca", row["p"]),
            ("daca", row["q"]),
            ("cacaca", row["P"]),
        ),
        (
            "db",
            ("caca", row["r"]),
            ("daca", row["s"]),
            ("cacaca", row["R"]),
        ),
        ("dacac",),
        ("cacacac",),
    ]
    support_pattern = []
    for relation in relations:
        support = [count_vector(relation[0])]
        support.extend(
            count_vector(word)
            for word, coefficient in relation[1:]
            if coefficient
        )
        if len(support) > 1:
            support_pattern.append(tuple(sorted(support)))
    support_pattern = tuple(sorted(support_pattern))
    rref = equation_rref(support_pattern, 4)
    weight = positive_integral_weight(rref, 4)
    guard = None if weight is not None else saorin_guard_sequence(
        support_pattern, 4
    )
    return support_pattern, weight, guard


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    rows = []
    categories = Counter()
    masks = Counter()
    guard_categories = Counter()
    for values in itertools.product((0, 1), repeat=8):
        alpha, beta, A, B, C, q, s, P = values
        row = {
            "alpha": alpha,
            "beta": beta,
            "gamma": 0,
            "A": A,
            "B": B,
            "C": C,
            "p": beta,
            "q": q,
            "r": 0,
            "s": s,
            "P": P,
            "R": alpha * (beta ^ s),
        }
        dimensions = top_dimensions(row)
        mask = sum(
            (dimension != 0) << index
            for index, dimension in enumerate(dimensions)
        )
        support, weight, guard = grading(row)
        if mask:
            category = "top_socle"
        elif weight is not None:
            category = "positive_weight"
        elif guard is not None:
            category = "saorin_guard"
        else:
            category = "residual"
        categories[category] += 1
        masks[mask] += 1
        guard_categories[
            "positive" if weight is not None else "guard" if guard else "neither"
        ] += 1
        rows.append(
            {
                "free_parameters": {
                    name: row[name]
                    for name in ("alpha", "beta", "A", "B", "C", "q", "s", "P")
                },
                "dependent_parameters": {
                    name: row[name] for name in ("gamma", "p", "r", "R")
                },
                "top_test_dimensions": list(dimensions),
                "top_side_mask": mask,
                "positive_weight": list(weight) if weight is not None else None,
                "guard_length": len(guard) if guard is not None else None,
                "category": category,
                "support_pattern": [
                    [list(vector) for vector in relation]
                    for relation in support
                ],
            }
        )
    if (
        len(rows) != 256
        or categories
        != {
            "top_socle": 47,
            "positive_weight": 19,
            "saorin_guard": 3,
            "residual": 187,
        }
    ):
        raise RuntimeError("the exact binary structural census changed")
    output = {
        "schema": "rank2-d20-p4-gf2-structural-v1",
        "status": "verified-computationally",
        "scope": (
            "all 2^8 PBW-flat coefficient assignments in the unique "
            "homogeneous P4 normal form over GF(2), before filtered "
            "arrow-change quotienting"
        ),
        "count": len(rows),
        "exclusive_category_counts": dict(sorted(categories.items())),
        "top_side_mask_counts": dict(sorted(masks.items())),
        "grading_category_counts": dict(sorted(guard_categories.items())),
        "rows": rows,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                key: output[key]
                for key in (
                    "scope",
                    "count",
                    "exclusive_category_counts",
                    "top_side_mask_counts",
                    "grading_category_counts",
                )
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
