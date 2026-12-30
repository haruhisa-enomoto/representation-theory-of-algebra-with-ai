#!/usr/bin/env python3
"""Verify the canonical monomial A-infinity operations with graded signs."""

from __future__ import annotations

from fractions import Fraction


Ops = dict[int, dict[tuple[str, ...], dict[str, Fraction]]]


DEGREE = {
    **{f"a{i}": 1 for i in range(9)},
    "sL": 2,
    "z": 2,
    "sR": 2,
    "v": 3,
    "u": 3,
    "t": 4,
}


def add(ops: Ops, inputs: tuple[str, ...], output: str, coefficient: int) -> None:
    assert DEGREE[output] == sum(DEGREE[x] for x in inputs) + 2 - len(inputs)
    ops.setdefault(len(inputs), {}).setdefault(inputs, {})[output] = Fraction(coefficient)


def stasheff(
    ops: Ops, graded_tensor_sign: bool
) -> dict[tuple[int, tuple[str, ...], str], Fraction]:
    result: dict[tuple[int, tuple[str, ...], str], Fraction] = {}
    for outer_arity, outer_values in ops.items():
        for outer_inputs, outer_outputs in outer_values.items():
            for position, expected in enumerate(outer_inputs):
                tail = outer_arity - 1 - position
                for inner_arity, inner_values in ops.items():
                    operadic_sign = (-1) ** (position + inner_arity * tail)
                    for inner_inputs, inner_outputs in inner_values.items():
                        inner_coefficient = inner_outputs.get(expected)
                        if inner_coefficient is None:
                            continue
                        inputs = (
                            outer_inputs[:position]
                            + inner_inputs
                            + outer_inputs[position + 1 :]
                        )
                        tensor_sign = 1
                        if graded_tensor_sign:
                            degree_before = sum(DEGREE[x] for x in inputs[:position])
                            exponent = (2 - inner_arity) * degree_before
                            tensor_sign = -1 if exponent % 2 else 1
                        for output, outer_coefficient in outer_outputs.items():
                            key = (outer_arity + inner_arity - 1, inputs, output)
                            result[key] = result.get(key, Fraction(0)) + (
                                operadic_sign
                                * tensor_sign
                                * outer_coefficient
                                * inner_coefficient
                            )
    return {key: value for key, value in result.items() if value}


def main() -> None:
    ops: Ops = {}
    add(ops, ("a0", "a1", "a2"), "sL", +1)
    add(ops, tuple(f"a{i}" for i in range(1, 8)), "z", +1)
    add(ops, ("a6", "a7", "a8"), "sR", +1)

    add(ops, ("a0", "z"), "v", +1)
    add(ops, ("sL", "a3", "a4", "a5", "a6", "a7"), "v", +1)
    add(ops, ("z", "a8"), "u", +1)
    add(ops, ("a1", "a2", "a3", "a4", "a5", "sR"), "u", +1)

    add(ops, ("v", "a8"), "t", -1)
    add(ops, ("a0", "u"), "t", -1)
    add(ops, ("sL", "a3", "a4", "a5", "sR"), "t", -1)

    proper = stasheff(ops, graded_tensor_sign=True)
    assert not proper, proper

    omitted = stasheff(ops, graded_tensor_sign=False)
    assert omitted

    print("graded Stasheff identities over Q: PASS")
    print("nonzero defects if tensor Koszul signs are omitted:")
    for key, value in sorted(omitted.items()):
        print(key, value)


if __name__ == "__main__":
    main()
