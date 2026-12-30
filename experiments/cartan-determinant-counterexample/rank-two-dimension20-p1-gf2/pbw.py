#!/usr/bin/env python3
"""Exact symbolic/GF(2) PBW census for the four D20 (2,2)-P1 flags."""

from __future__ import annotations

import argparse
import itertools
import json
from functools import lru_cache
from pathlib import Path

import sympy


def make_symbols(names):
    values = sympy.symbols(" ".join(names))
    if len(names) == 1:
        values = (values,)
    return dict(zip(names, values, strict=True))


def polynomial(*terms):
    answer = {}
    for coefficient, word in terms:
        answer[word] = sympy.expand(answer.get(word, 0) + coefficient)
    return {
        word: coefficient
        for word, coefficient in answer.items()
        if coefficient != 0
    }


def orbit_rules(orbit: int):
    common = (
        "ad4",
        "ad6",
        "bc4",
        "bc6",
        "bd4",
        "bd6",
        "r14",
        "r16",
        "r18",
        "r24",
        "r26",
        "r28",
    )
    names = common + (("r35", "r37") if orbit in (1, 2) else ())
    x = make_symbols(names)
    rules = {
        "ad": polynomial((x["ad4"], "acac"), (x["ad6"], "acacac")),
        "bc": polynomial((x["bc4"], "acac"), (x["bc6"], "acacac")),
        "bd": polynomial((x["bd4"], "acac"), (x["bd6"], "acacac")),
        "acacacac": {},
    }
    if orbit == 1:
        rules.update(
            {
                "da": polynomial(
                    (x["r14"], "caca"),
                    (x["r16"], "cacaca"),
                    (x["r18"], "cacacaca"),
                ),
                "db": polynomial(
                    (x["r24"], "caca"),
                    (x["r26"], "cacaca"),
                    (x["r28"], "cacacaca"),
                ),
                "acb": polynomial(
                    (x["r35"], "acaca"),
                    (x["r37"], "acacaca"),
                ),
            }
        )
    elif orbit == 2:
        rules.update(
            {
                "cb": polynomial(
                    (x["r14"], "caca"),
                    (x["r16"], "cacaca"),
                    (x["r18"], "cacacaca"),
                ),
                "db": polynomial(
                    (x["r24"], "caca"),
                    (x["r26"], "cacaca"),
                    (x["r28"], "cacacaca"),
                ),
                "dac": polynomial(
                    (x["r35"], "cacac"),
                    (x["r37"], "cacacac"),
                ),
            }
        )
    elif orbit == 3:
        rules.update(
            {
                "da": polynomial(
                    (1, "cb"),
                    (x["r14"], "caca"),
                    (x["r16"], "cacaca"),
                    (x["r18"], "cacacaca"),
                ),
                "db": polynomial(
                    (x["r24"], "caca"),
                    (x["r26"], "cacaca"),
                    (x["r28"], "cacacaca"),
                ),
            }
        )
    elif orbit == 4:
        rules.update(
            {
                "da": polynomial(
                    (x["r14"], "caca"),
                    (x["r16"], "cacaca"),
                    (x["r18"], "cacacaca"),
                ),
                "cb": polynomial(
                    (x["r24"], "caca"),
                    (x["r26"], "cacaca"),
                    (x["r28"], "cacacaca"),
                ),
            }
        )
    else:
        raise ValueError("orbit must be in 1,...,4")
    return names, x, rules


def analyze_orbit(orbit: int):
    names, symbols, rules = orbit_rules(orbit)

    def add(left, right, scale=sympy.Integer(1)):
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
    def reduce_word(word: str):
        hits = [
            (word.index(lhs), -len(lhs), lhs)
            for lhs in rules
            if lhs in word
        ]
        if not hits:
            if len(word) >= 9:
                raise RuntimeError(
                    f"orbit {orbit}: unexpected long normal word {word!r}"
                )
            return ((word, sympy.Integer(1)),)
        position, _negative_length, lhs = min(hits)
        prefix = word[:position]
        suffix = word[position + len(lhs) :]
        answer = {}
        for replacement, coefficient in rules[lhs].items():
            answer = add(
                answer,
                dict(reduce_word(prefix + replacement + suffix)),
                coefficient,
            )
        return tuple(sorted(answer.items()))

    def reduce_polynomial(source):
        answer = {}
        for word, coefficient in source.items():
            answer = add(answer, dict(reduce_word(word)), coefficient)
        return answer

    ambiguity_rows = []
    equations = []
    for lhs1, lhs2 in itertools.product(rules, repeat=2):
        for overlap in range(1, min(len(lhs1), len(lhs2))):
            if lhs1[-overlap:] != lhs2[:overlap]:
                continue
            word = lhs1 + lhs2[overlap:]
            first = {
                replacement + lhs2[overlap:]: coefficient
                for replacement, coefficient in rules[lhs1].items()
            }
            second = {
                lhs1[:-overlap] + replacement: coefficient
                for replacement, coefficient in rules[lhs2].items()
            }
            remainder = reduce_polynomial(add(first, second, -1))
            equations.extend(remainder.values())
            ambiguity_rows.append(
                {
                    "word": word,
                    "first_lhs": lhs1,
                    "second_lhs": lhs2,
                    "overlap": overlap,
                    "remainder": {
                        normal: str(sympy.factor(coefficient))
                        for normal, coefficient in remainder.items()
                    },
                }
            )

    variables = tuple(symbols[name] for name in names)
    binary_equations = []
    serialized_equations = []
    seen = set()
    for equation in equations:
        poly = sympy.Poly(equation, *variables, modulus=2)
        monomial_masks = set()
        for exponents, coefficient in poly.terms():
            if int(coefficient) & 1:
                mask = sum(
                    (exponent != 0) << index
                    for index, exponent in enumerate(exponents)
                )
                if mask in monomial_masks:
                    monomial_masks.remove(mask)
                else:
                    monomial_masks.add(mask)
        encoded = tuple(sorted(monomial_masks))
        if not encoded or encoded in seen:
            continue
        seen.add(encoded)
        binary_equations.append(encoded)
        serialized_equations.append(
            {
                "expression_mod_2": str(poly.as_expr()),
                "monomial_masks": list(encoded),
            }
        )

    def equation_holds(equation, assignment):
        value = 0
        for monomial in equation:
            value ^= (assignment & monomial) == monomial
        return value == 0

    valid = [
        assignment
        for assignment in range(1 << len(names))
        if all(
            equation_holds(equation, assignment)
            for equation in binary_equations
        )
    ]
    return {
        "orbit": orbit,
        "parameter_names": list(names),
        "leading_rules": {
            lhs: {
                word: str(coefficient)
                for word, coefficient in rhs.items()
            }
            for lhs, rhs in rules.items()
        },
        "ambiguity_count": len(ambiguity_rows),
        "nonzero_ambiguity_count": sum(
            bool(row["remainder"]) for row in ambiguity_rows
        ),
        "ambiguities": ambiguity_rows,
        "binary_equations": serialized_equations,
        "raw_tail_assignment_count": 1 << len(names),
        "pbw_flat_assignment_count": len(valid),
        "pbw_flat_assignments": valid,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    rows = [analyze_orbit(orbit) for orbit in range(1, 5)]
    output = {
        "schema": "rank2-d20-p1-gf2-pbw-v1",
        "status": "verified-computationally",
        "scope": (
            "all filtered tail assignments on the four exact homogeneous "
            "GF(2) arrow-space orbits of D20 direct-(2,2)-P1"
        ),
        "rows": rows,
        "counts": {
            "homogeneous_orbits": 4,
            "raw_tail_assignments": sum(
                row["raw_tail_assignment_count"] for row in rows
            ),
            "pbw_flat_assignments": sum(
                row["pbw_flat_assignment_count"] for row in rows
            ),
        },
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "counts": output["counts"],
                "orbits": [
                    {
                        key: row[key]
                        for key in (
                            "orbit",
                            "raw_tail_assignment_count",
                            "ambiguity_count",
                            "nonzero_ambiguity_count",
                            "pbw_flat_assignment_count",
                        )
                    }
                    for row in rows
                ],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
