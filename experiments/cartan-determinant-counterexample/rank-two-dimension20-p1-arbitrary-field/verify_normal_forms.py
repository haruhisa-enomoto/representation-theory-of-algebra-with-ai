#!/usr/bin/env python3
"""Verify the arbitrary-field D20 direct-(2,2) P1 normal-form reductions.

The integral calculation checks the exhaustive PBW families, the empty
mixed type, and the unitriangular arrow changes used in the proof.
"""

from __future__ import annotations

import argparse
import itertools
import json
import platform
from functools import lru_cache
from pathlib import Path

import sympy


Poly = dict[str, sympy.Expr]


def add(left: Poly, right: Poly, scale: sympy.Expr = sympy.Integer(1)) -> Poly:
    answer = dict(left)
    for word, coefficient in right.items():
        answer[word] = sympy.expand(
            answer.get(word, sympy.Integer(0)) + scale * coefficient
        )
    return {
        word: coefficient
        for word, coefficient in answer.items()
        if coefficient != 0
    }


def raw_multiply(left: Poly, right: Poly) -> Poly:
    answer: Poly = {}
    for first, first_coefficient in left.items():
        for second, second_coefficient in right.items():
            word = first + second
            answer[word] = sympy.expand(
                answer.get(word, sympy.Integer(0))
                + first_coefficient * second_coefficient
            )
    return {
        word: coefficient
        for word, coefficient in answer.items()
        if coefficient != 0
    }


class Reducer:
    def __init__(self, rules: dict[str, Poly]):
        self.rules = rules

    @lru_cache(maxsize=None)
    def word(self, word: str) -> tuple[tuple[str, sympy.Expr], ...]:
        hits = [
            (word.index(leading), -len(leading), leading)
            for leading in self.rules
            if leading in word
        ]
        if not hits:
            if len(word) >= 10:
                raise RuntimeError(f"unexpected long normal word {word!r}")
            return ((word, sympy.Integer(1)),)
        position, _negative_length, leading = min(hits)
        prefix = word[:position]
        suffix = word[position + len(leading) :]
        answer: Poly = {}
        for replacement, coefficient in self.rules[leading].items():
            answer = add(
                answer,
                dict(self.word(prefix + replacement + suffix)),
                coefficient,
            )
        return tuple(sorted(answer.items()))

    def polynomial(self, source: Poly) -> Poly:
        answer: Poly = {}
        for word, coefficient in source.items():
            answer = add(answer, dict(self.word(word)), coefficient)
        return answer

    def multiply(self, left: Poly, right: Poly) -> Poly:
        return self.polynomial(raw_multiply(left, right))

    def substitute(self, word: str, images: dict[str, Poly]) -> Poly:
        answer: Poly = {"": sympy.Integer(1)}
        for letter in word:
            answer = self.multiply(answer, images[letter])
        return answer

    def critical_remainders(self) -> tuple[Poly, ...]:
        answer = []
        for first, second in itertools.product(self.rules, repeat=2):
            for overlap in range(1, min(len(first), len(second))):
                if first[-overlap:] != second[:overlap]:
                    continue
                first_route = {
                    replacement + second[overlap:]: coefficient
                    for replacement, coefficient in self.rules[first].items()
                }
                second_route = {
                    first[:-overlap] + replacement: coefficient
                    for replacement, coefficient in self.rules[second].items()
                }
                answer.append(
                    self.polynomial(add(first_route, second_route, -1))
                )
        return tuple(answer)


def monomial(coefficient: sympy.Expr, word: str) -> Poly:
    return {} if coefficient == 0 else {word: coefficient}


def polynomial(*terms: tuple[sympy.Expr, str]) -> Poly:
    answer: Poly = {}
    for coefficient, word in terms:
        answer = add(answer, monomial(coefficient, word))
    return answer


x, y, z, w, u, v, t = sympy.symbols("x y z w u v t")
GENERIC_NAMES = (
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
    "r35",
    "r37",
)
GENERIC = dict(
    zip(
        GENERIC_NAMES,
        sympy.symbols(" ".join(GENERIC_NAMES)),
        strict=True,
    )
)


def generic_rules(homogeneous_type: int) -> dict[str, Poly]:
    q = GENERIC
    rules = {
        "ad": polynomial((q["ad4"], "acac"), (q["ad6"], "acacac")),
        "bc": polynomial((q["bc4"], "acac"), (q["bc6"], "acacac")),
        "bd": polynomial((q["bd4"], "acac"), (q["bd6"], "acacac")),
        "acacacac": {},
    }
    first = polynomial(
        (q["r14"], "caca"),
        (q["r16"], "cacaca"),
        (q["r18"], "cacacaca"),
    )
    second = polynomial(
        (q["r24"], "caca"),
        (q["r26"], "cacaca"),
        (q["r28"], "cacacaca"),
    )
    if homogeneous_type == 1:
        rules.update(
            {
                "da": first,
                "db": second,
                "acb": polynomial(
                    (q["r35"], "acaca"),
                    (q["r37"], "acacaca"),
                ),
            }
        )
    elif homogeneous_type == 2:
        rules.update(
            {
                "cb": first,
                "db": second,
                "dac": polynomial(
                    (q["r35"], "cacac"),
                    (q["r37"], "cacacac"),
                ),
            }
        )
    elif homogeneous_type == 3:
        rules.update(
            {
                "da": add({"cb": sympy.Integer(1)}, first),
                "db": second,
            }
        )
    elif homogeneous_type == 4:
        rules.update({"da": first, "cb": second})
    else:
        raise ValueError(homogeneous_type)
    return rules


def critical_coefficients(rules: dict[str, Poly]) -> tuple[sympy.Expr, ...]:
    coefficients = {
        sympy.expand(coefficient)
        for remainder in Reducer(rules).critical_remainders()
        for coefficient in remainder.values()
    }
    return tuple(sorted(coefficients, key=str))


def has_equation(
    coefficients: tuple[sympy.Expr, ...],
    expected: sympy.Expr,
) -> bool:
    return any(
        sympy.expand(coefficient - expected) == 0
        or sympy.expand(coefficient + expected) == 0
        for coefficient in coefficients
    )


def audit_exhaustive_pbw(
    homogeneous_type: int,
    necessary: tuple[sympy.Expr, ...],
    substitution: dict[sympy.Symbol, sympy.Expr],
) -> int:
    coefficients = critical_coefficients(generic_rules(homogeneous_type))
    missing = [
        equation
        for equation in necessary
        if not has_equation(coefficients, equation)
    ]
    if missing:
        raise AssertionError(
            f"type {homogeneous_type} missing necessary equations {missing}"
        )
    residual = [
        sympy.expand(coefficient.subs(substitution))
        for coefficient in coefficients
        if sympy.expand(coefficient.subs(substitution)) != 0
    ]
    if residual:
        raise AssertionError(
            f"type {homogeneous_type} unsolved critical coefficients {residual}"
        )
    return len(coefficients)


def type_one_rules() -> dict[str, Poly]:
    return {
        "ad": polynomial((x, "acac"), (y, "acacac")),
        "bc": polynomial((z, "acac"), (w, "acacac")),
        "bd": polynomial((x * z, "acacac")),
        "da": polynomial((x, "caca"), (y, "cacaca"), (u, "cacacaca")),
        "db": polynomial((x * z, "cacaca"), (v, "cacacaca")),
        "acb": polynomial((z, "acaca"), (t, "acacaca")),
        "acacacac": {},
    }


def type_two_rules() -> dict[str, Poly]:
    return {
        "ad": polynomial((x, "acac"), (y, "acacac")),
        "bc": polynomial((z, "acac"), (w, "acacac")),
        "bd": polynomial((x * z, "acacac")),
        "cb": polynomial((z, "caca"), (w, "cacaca"), (u, "cacacaca")),
        "db": polynomial((x * z, "cacaca"), (v, "cacacaca")),
        "dac": polynomial((x, "cacac"), (t, "cacacac")),
        "acacacac": {},
    }


def type_four_rules() -> dict[str, Poly]:
    return {
        "ad": polynomial((x, "acac"), (y, "acacac")),
        "bc": polynomial((z, "acac"), (w, "acacac")),
        "bd": polynomial((x * z, "acacac")),
        "da": polynomial((x, "caca"), (y, "cacaca"), (u, "cacacaca")),
        "cb": polynomial((z, "caca"), (w, "cacaca"), (v, "cacacaca")),
        "acacacac": {},
    }


def identity_images() -> dict[str, Poly]:
    return {letter: {letter: sympy.Integer(1)} for letter in "abcd"}


def assert_zero(reducer: Reducer, source: Poly) -> None:
    remainder = reducer.polynomial(source)
    if remainder:
        raise AssertionError(remainder)


def audit_type_one() -> dict[str, object]:
    q = GENERIC
    substitution = {
        q["ad4"]: x,
        q["ad6"]: y,
        q["bc4"]: z,
        q["bc6"]: w,
        q["bd4"]: 0,
        q["bd6"]: x * z,
        q["r14"]: x,
        q["r16"]: y,
        q["r18"]: u,
        q["r24"]: 0,
        q["r26"]: x * z,
        q["r28"]: v,
        q["r35"]: z,
        q["r37"]: t,
    }
    necessary = (
        q["ad4"] - q["r14"],
        q["ad6"] - q["r16"],
        q["r24"],
        q["bd4"],
        q["bc4"] - q["r35"],
        q["r26"] - q["ad4"] * q["r35"],
        q["bd6"] - q["bc4"] * q["r14"],
    )
    critical_coefficient_count = audit_exhaustive_pbw(
        1, necessary, substitution
    )
    reducer = Reducer(type_one_rules())
    if any(reducer.critical_remainders()):
        raise AssertionError("type 1 PBW critical pair failed")
    images = identity_images()
    images["b"] = polynomial((1, "b"), (-z, "aca"), (-w, "acaca"))
    images["d"] = polynomial(
        (1, "d"),
        (-x, "cac"),
        (-y, "cacac"),
        (-u, "cacacac"),
    )
    nu = sympy.expand(v - x * t - y * z)
    tau = sympy.expand(t - w)
    for word in ("ad", "bc", "bd", "da", "acacacac"):
        assert_zero(reducer, reducer.substitute(word, images))
    assert_zero(
        reducer,
        add(
            reducer.substitute("db", images),
            monomial(nu, "cacacaca"),
            -1,
        ),
    )
    assert_zero(
        reducer,
        add(
            reducer.substitute("acb", images),
            monomial(tau, "acacaca"),
            -1,
        ),
    )
    return {
        "free_parameters": 7,
        "critical_coefficients": critical_coefficient_count,
        "normal_parameters": (str(nu), str(tau)),
    }


def audit_type_two() -> dict[str, object]:
    q = GENERIC
    substitution = {
        q["ad4"]: x,
        q["ad6"]: y,
        q["bc4"]: z,
        q["bc6"]: w,
        q["bd4"]: 0,
        q["bd6"]: x * z,
        q["r14"]: z,
        q["r16"]: w,
        q["r18"]: u,
        q["r24"]: 0,
        q["r26"]: x * z,
        q["r28"]: v,
        q["r35"]: x,
        q["r37"]: t,
    }
    necessary = (
        q["r24"],
        q["bd4"],
        q["bc4"] - q["r14"],
        q["bc6"] - q["r16"],
        q["ad4"] - q["r35"],
        q["r26"] - q["ad4"] * q["r14"],
        q["bd6"] - q["ad4"] * q["r14"],
    )
    critical_coefficient_count = audit_exhaustive_pbw(
        2, necessary, substitution
    )
    reducer = Reducer(type_two_rules())
    if any(reducer.critical_remainders()):
        raise AssertionError("type 2 PBW critical pair failed")
    images = identity_images()
    images["b"] = polynomial(
        (1, "b"),
        (-z, "aca"),
        (-w, "acaca"),
        (-u, "acacaca"),
    )
    images["d"] = polynomial((1, "d"), (-x, "cac"), (-y, "cacac"))
    nu = sympy.expand(v - z * t - x * w)
    tau = sympy.expand(t - y)
    for word in ("ad", "bc", "bd", "cb", "acacacac"):
        assert_zero(reducer, reducer.substitute(word, images))
    assert_zero(
        reducer,
        add(
            reducer.substitute("db", images),
            monomial(nu, "cacacaca"),
            -1,
        ),
    )
    assert_zero(
        reducer,
        add(
            reducer.substitute("dac", images),
            monomial(tau, "cacacac"),
            -1,
        ),
    )
    return {
        "free_parameters": 7,
        "critical_coefficients": critical_coefficient_count,
        "normal_parameters": (str(nu), str(tau)),
    }


def audit_type_four() -> dict[str, object]:
    q = GENERIC
    substitution = {
        q["ad4"]: x,
        q["ad6"]: y,
        q["bc4"]: z,
        q["bc6"]: w,
        q["bd4"]: 0,
        q["bd6"]: x * z,
        q["r14"]: x,
        q["r16"]: y,
        q["r18"]: u,
        q["r24"]: z,
        q["r26"]: w,
        q["r28"]: v,
    }
    necessary = (
        q["ad4"] - q["r14"],
        q["ad6"] - q["r16"],
        q["bd4"],
        q["bc4"] - q["r24"],
        q["bc6"] - q["r26"],
        q["bd6"] - q["bc4"] * q["r14"],
    )
    critical_coefficient_count = audit_exhaustive_pbw(
        4, necessary, substitution
    )
    reducer = Reducer(type_four_rules())
    if any(reducer.critical_remainders()):
        raise AssertionError("type 4 PBW critical pair failed")
    images = identity_images()
    images["b"] = polynomial(
        (1, "b"),
        (-z, "aca"),
        (-w, "acaca"),
        (-v, "acacaca"),
    )
    images["d"] = polynomial(
        (1, "d"),
        (-x, "cac"),
        (-y, "cacac"),
        (-u, "cacacac"),
    )
    for word in ("ad", "bc", "bd", "da", "cb", "acacacac"):
        assert_zero(reducer, reducer.substitute(word, images))
    return {
        "free_parameters": 6,
        "critical_coefficients": critical_coefficient_count,
        "normal_parameters": (),
    }


def normal_word_count(tips: tuple[str, ...]) -> tuple[int, int]:
    by_start = {0: ("a", "b"), 1: ("c", "d")}
    normal = 2  # the two vertex idempotents
    last_nonzero_degree = 0
    for degree in range(1, 11):
        count = 0
        for start in (0, 1):
            for choices in itertools.product((0, 1), repeat=degree):
                word = "".join(
                    by_start[(start + position) % 2][choice]
                    for position, choice in enumerate(choices)
                )
                if not any(tip in word for tip in tips):
                    count += 1
        if count:
            last_nonzero_degree = degree
        normal += count
    return normal, last_nonzero_degree


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    # In the mixed homogeneous type <ca,cb+da>, the critical word ada has
    # one reduction route containing the normal word acb with unit
    # coefficient and the other route does not.  Hence its remainder has
    # coefficient +/-1 over every field.
    mixed_coefficients = critical_coefficients(generic_rules(3))
    if not any(coefficient in (1, -1) for coefficient in mixed_coefficients):
        raise AssertionError("the mixed type lost its unit critical remainder")
    mixed_obstruction = {
        "critical_word": "ada",
        "unit_normal_term": "acb",
        "critical_coefficients": len(mixed_coefficients),
    }
    type_rows = {
        "type_1": audit_type_one(),
        "type_2": audit_type_two(),
        "type_3_mixed": mixed_obstruction,
        "type_4": audit_type_four(),
    }
    tips = {
        "type_1": ("ad", "bc", "bd", "da", "db", "acb", "acacacac"),
        "type_2": ("ad", "bc", "bd", "cb", "db", "dac", "acacacac"),
        "type_4": ("ad", "bc", "bd", "da", "cb", "acacacac"),
    }
    for name, leading_words in tips.items():
        dimension, last_degree = normal_word_count(leading_words)
        if (dimension, last_degree) != (20, 8):
            raise AssertionError((name, dimension, last_degree))
        type_rows[name]["normal_word_dimension"] = dimension
        type_rows[name]["loewy_length"] = last_degree + 1
    output = {
        "schema": "rank-two-dimension20-p1-arbitrary-field-symbolic-v1",
        "status": "verified-computationally",
        "scope": (
            "integral critical-pair equations and unitriangular normal-form "
            "identities for all four characteristic-free P1 homogeneous types"
        ),
        "software": {
            "python": platform.python_version(),
            "sympy": sympy.__version__,
        },
        "conventions": {
            "arrows": "a,b:0->1 and c,d:1->0",
            "path_multiplication": "left-to-right",
            "coefficient_ring": "Z[x,y,z,w,u,v,t]",
        },
        "types": type_rows,
    }
    if args.output:
        args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
