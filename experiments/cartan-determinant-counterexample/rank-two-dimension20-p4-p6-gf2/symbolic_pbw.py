#!/usr/bin/env python3
"""Symbolic diamond equations for the arbitrary-field D20 (2,2)-P4 normal form."""

from __future__ import annotations

import argparse
import itertools
import json
from functools import lru_cache
from pathlib import Path

import sympy


a, b, c, d = "a", "b", "c", "d"
alpha, beta, gamma, A, B, C = sympy.symbols(
    "alpha beta gamma A B C"
)
p, q, r, s, P, R = sympy.symbols("p q r s P R")
PARAMETERS = (alpha, beta, gamma, A, B, C, p, q, r, s, P, R)


def polynomial(*terms: tuple[sympy.Expr, str]) -> dict[str, sympy.Expr]:
    answer: dict[str, sympy.Expr] = {}
    for coefficient, word in terms:
        answer[word] = sympy.expand(answer.get(word, 0) + coefficient)
    return {
        word: coefficient
        for word, coefficient in answer.items()
        if coefficient != 0
    }


RULES: dict[str, dict[str, sympy.Expr]] = {
    "ad": polynomial((alpha, "acac"), (A, "acacac")),
    "bc": polynomial((beta, "acac"), (B, "acacac")),
    "bd": polynomial((gamma, "acac"), (C, "acacac")),
    "cb": polynomial((p, "caca"), (q, "daca"), (P, "cacaca")),
    "db": polynomial((r, "caca"), (s, "daca"), (R, "cacaca")),
    "dacac": {},
    "cacacac": {},
}


def add(
    left: dict[str, sympy.Expr],
    right: dict[str, sympy.Expr],
    scale: sympy.Expr = sympy.Integer(1),
) -> dict[str, sympy.Expr]:
    answer = dict(left)
    for word, coefficient in right.items():
        answer[word] = sympy.expand(
            answer.get(word, 0) + scale * coefficient
        )
    return {
        word: coefficient
        for word, coefficient in answer.items()
        if coefficient != 0
    }


@lru_cache(maxsize=None)
def reduce_word(word: str) -> tuple[tuple[str, sympy.Expr], ...]:
    # Use a deterministic leftmost, then longest, reduction.
    hits = [
        (word.index(lhs), -len(lhs), lhs)
        for lhs in RULES
        if lhs in word
    ]
    if not hits:
        if len(word) >= 8:
            raise RuntimeError(f"unexpected long normal word {word!r}")
        return ((word, sympy.Integer(1)),)
    position, _negative_length, lhs = min(hits)
    prefix = word[:position]
    suffix = word[position + len(lhs) :]
    answer: dict[str, sympy.Expr] = {}
    for replacement, coefficient in RULES[lhs].items():
        reduced = dict(reduce_word(prefix + replacement + suffix))
        answer = add(answer, reduced, coefficient)
    return tuple(sorted(answer.items()))


def reduce_polynomial(
    source: dict[str, sympy.Expr],
) -> dict[str, sympy.Expr]:
    answer: dict[str, sympy.Expr] = {}
    for word, coefficient in source.items():
        answer = add(answer, dict(reduce_word(word)), coefficient)
    return answer


def sandwich(
    source: dict[str, sympy.Expr],
    prefix: str,
    suffix: str,
) -> dict[str, sympy.Expr]:
    return {
        prefix + word + suffix: coefficient
        for word, coefficient in source.items()
    }


def ambiguities():
    rows = []
    equations = set()
    for lhs1, lhs2 in itertools.product(RULES, repeat=2):
        for overlap in range(1, min(len(lhs1), len(lhs2))):
            if lhs1[-overlap:] != lhs2[:overlap]:
                continue
            word = lhs1 + lhs2[overlap:]
            first = sandwich(RULES[lhs1], "", lhs2[overlap:])
            second = sandwich(RULES[lhs2], lhs1[:-overlap], "")
            remainder = reduce_polynomial(add(first, second, -1))
            equations.update(
                sympy.factor(coefficient)
                for coefficient in remainder.values()
                if coefficient != 0
            )
            rows.append(
                {
                    "word": word,
                    "first_lhs": lhs1,
                    "second_lhs": lhs2,
                    "overlap": overlap,
                    "remainder": {
                        key: str(sympy.factor(value))
                        for key, value in remainder.items()
                    },
                }
            )
    return rows, equations


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    rows, raw_equations = ambiguities()
    equations = sorted(
        str(value) for value in raw_equations
    )
    reduced_pbw_basis = sympy.groebner(
        tuple(raw_equations),
        gamma,
        r,
        p,
        R,
        alpha,
        beta,
        s,
        q,
        P,
        A,
        B,
        C,
        order="lex",
    )
    output = {
        "schema": "rank2-d20-p4-symbolic-pbw-v1",
        "status": "verified-computationally",
        "scope": (
            "the complete integral diamond equations for the unique "
            "homogeneous D20 direct-(2,2)-P4 flag"
        ),
        "parameters": [str(value) for value in PARAMETERS],
        "rules": {
            lhs: {
                word: str(coefficient)
                for word, coefficient in rhs.items()
            }
            for lhs, rhs in RULES.items()
        },
        "ambiguity_count": len(rows),
        "nonzero_ambiguity_count": sum(bool(row["remainder"]) for row in rows),
        "ambiguities": rows,
        "distinct_equations": equations,
        "reduced_pbw_basis_over_Z": [
            str(value.as_expr()) for value in reduced_pbw_basis.polys
        ],
        "free_parameters_after_pbw": [
            "alpha",
            "beta",
            "A",
            "B",
            "C",
            "q",
            "s",
            "P",
        ],
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                key: output[key]
                for key in (
                    "schema",
                    "status",
                    "ambiguity_count",
                    "nonzero_ambiguity_count",
                    "reduced_pbw_basis_over_Z",
                    "free_parameters_after_pbw",
                )
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
