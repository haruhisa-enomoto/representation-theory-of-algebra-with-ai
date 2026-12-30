"""Check the finite symbolic certificate excluding k[t]/t^4 -> D.

This checks bar-coalgebra identities, not algebra or module resolutions.
Source: H=k[u]/u^3, |u|=1. Target: Ext over k[t]/t^4 with b_2,b_4.
Suspended input letters 0 and 1 mean su and s(u^2). All coefficients
are exact symbolic rationals; no numerical parameter search is used.
"""

import argparse
import json
from datetime import datetime
from itertools import combinations, product
from pathlib import Path

import sympy as sp


def partitions(length, count):
    for cuts in combinations(range(1, length), count - 1):
        yield tuple(zip((0,) + cuts, cuts + (length,)))


def binary_coefficient(left, right):
    return 0 if left % 2 == right % 2 == 0 else (-1) ** (left + 1)


def equation(word, components):
    value = sp.Integer(0)
    for cut in range(1, len(word)):
        left, right = word[:cut], word[cut:]
        value += (
            binary_coefficient(sum(left), sum(right))
            * components.get(left, 0) * components.get(right, 0)
        )
    for intervals in partitions(len(word), 4):
        chunks = [word[a:b] for a, b in intervals]
        if all(sum(chunk) % 2 == 0 for chunk in chunks):
            value += sp.prod(components.get(chunk, 0) for chunk in chunks)
    for index in range(len(word) - 1):
        if word[index:index + 2] == (0, 0):
            contracted = word[:index] + (1,) + word[index + 2:]
            value -= (-1) ** (sum(word[:index]) + 1) * components.get(contracted, 0)
    return sp.expand(value)


def target_bar_differential(word):
    terms = {}
    for arity in (2, 4):
        for index in range(len(word) - arity + 1):
            block = word[index:index + arity]
            coefficient = (
                binary_coefficient(*block) if arity == 2
                else int(all(degree % 2 == 0 for degree in block))
            )
            coefficient *= (-1) ** sum(word[:index])
            result = word[:index] + (sum(block) + 1,) + word[index + arity:]
            terms[result] = terms.get(result, 0) + coefficient
    return {word: coefficient for word, coefficient in terms.items() if coefficient}


def verify():
    # Coefficients depend only on parity. These are all arities at which
    # compositions of b_2 and b_4 can contribute to b squared.
    for length in (3, 5, 7):
        for word in product((0, 1), repeat=length):
            square = {}
            for intermediate, first in target_bar_differential(word).items():
                for result, second in target_bar_differential(intermediate).items():
                    square[result] = square.get(result, 0) + first * second
            assert not any(square.values()), (word, square)

    components = {(0,): sp.Integer(1), (1,): sp.Integer(0)}
    for length in (3, 5, 7):
        q = (length - 1) // 2
        for word in product((0, 1), repeat=length):
            if sum(word) in (2 * q - 1, 2 * q):
                components[word] = sp.Symbol("f" + "".join(map(str, word)))

    third_words = [word for word in components if len(word) == 3]
    variables = [components[word] for word in third_words]
    equations4 = [equation(word, components) for word in product((0, 1), repeat=4)]
    solutions = sp.linsolve(equations4, variables)
    solution = next(iter(solutions))
    r, t = sp.symbols("r t")
    substitutions = {sp.Symbol("f101"): r, sp.Symbol("f110"): t}
    components.update({word: value.subs(substitutions) for word, value in zip(third_words, solution)})
    assert set().union(*(value.free_symbols for value in solution)) == {
        sp.Symbol("f101"), sp.Symbol("f110")
    }

    words6 = [tuple(map(int, word)) for word in ("000101", "010001", "010100", "010101")]
    sum6 = sp.factor(sum(equation(word, components) for word in words6))
    p = 3 * r**2 - 6 * r - 1
    assert sp.expand(sum6 + p / 4) == 0
    alternating6 = equation(tuple(map(int, "010101")), components)
    g = components[tuple(map(int, "10101"))]
    assert sp.expand(alternating6 + g + r * (r + 1) / 2) == 0

    alternating8 = equation(tuple(map(int, "01010101")), components)
    q = sp.factor(alternating8.subs(g, -r * (r + 1) / 2))
    assert sp.expand(q - r * (r**2 + 6 * r + 1) / 4) == 0
    assert sp.rem(q, p, r) == (13 * r + 2) / 3
    bezout = sp.expand(-169 * p + (39 * r - 84) * (13 * r + 2))
    assert bezout == 1
    return {
        "bar_square_zero_parity_check_arities": [3, 5, 7],
        "third_components": {"".join(map(str, word)): str(components[word]) for word in third_words},
        "arity_six_combination_words": ["".join(map(str, word)) for word in words6],
        "arity_six_combination": str(sum6),
        "alternating_arity_six": str(alternating6),
        "alternating_arity_eight_after_substitution": str(q),
        "remainder_modulo_first_polynomial": str(sp.rem(q, p, r)),
        "bezout_identity": "-169*(3*r**2-6*r-1)+(39*r-84)*(13*r+2)=1",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    record = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "SymPy exact symbolic polynomial arithmetic",
        "sympy_version": sp.__version__,
        "coefficient_ring": "Q[r,t,formal higher-morphism coefficients]",
        "certificate": verify(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
