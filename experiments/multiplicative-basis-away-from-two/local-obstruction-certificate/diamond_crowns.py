#!/usr/bin/env python3
"""Exhaust the four crown comparisons in Proposition 6.4.

For each residual factorization from ``final_source.py``, endpoint
comparability gives a four-cycle.  Each adjacent pair has two possible
factorization directions.  This program enumerates all 32 directions and
checks, by bounded noncommutative rewriting and ray cancellation, that each
direction either splits one of the six relative arrows or reduces to an
already excluded factorization.

The bounded search is proof-producing: every state is an equality of nonzero
ray words.  Replacing an equal subword preserves that equality, and cancelling
a common first or last ray is exactly cancellation of nonzero rays.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass


Word = tuple[str, ...]
Equation = tuple[Word, Word]


@dataclass(frozen=True)
class Ray:
    word: Word
    source: str
    target: str


BASE_TYPES: dict[str, tuple[str, str]] = {
    "a": ("t", "y"),
    "b": ("y", "x"),
    "g": ("t", "z"),
    "d": ("z", "x"),
    "l": ("x", "y"),
    "m": ("z", "t"),
    "q": ("y", "y"),
    "rho": ("x", "x"),
    "G": ("t", "x"),
}
RELATIVE_ARROWS = {"a", "b", "g", "d", "l", "m"}

GLOBAL_RELATIONS: tuple[Equation, ...] = (
    (("q",), ("b", "l")),
    (("rho",), ("l", "b")),
    (("G",), ("a", "b")),
    (("G",), ("g", "d")),
    (("d", "l"), ("m", "a")),
)


def canonical(equation: Equation) -> Equation:
    left, right = equation
    return (left, right) if left <= right else (right, left)


def rewrites(word: Word, relations: tuple[Equation, ...], limit: int) -> set[Word]:
    result: set[Word] = set()
    for left, right in relations:
        for old, new in ((left, right), (right, left)):
            for index in range(len(word) - len(old) + 1):
                if word[index : index + len(old)] != old:
                    continue
                candidate = word[:index] + new + word[index + len(old) :]
                if len(candidate) <= limit:
                    result.add(candidate)
    return result


def word_type(word: Word, types: dict[str, tuple[str, str]]) -> tuple[str, str]:
    assert word
    source, target = types[word[0]]
    for symbol in word[1:]:
        next_source, next_target = types[symbol]
        assert target == next_source, (word, target, next_source)
        target = next_target
    return source, target


def valid_equation(equation: Equation, types: dict[str, tuple[str, str]]) -> bool:
    left, right = equation
    return bool(left and right and word_type(left, types) == word_type(right, types))


def successors(
    equation: Equation,
    relations: tuple[Equation, ...],
    types: dict[str, tuple[str, str]],
) -> set[Equation]:
    left, right = equation
    result = {
        canonical((new_left, right)) for new_left in rewrites(left, relations, 7)
    }
    result.update(
        canonical((left, new_right)) for new_right in rewrites(right, relations, 7)
    )
    if left and right and left[0] == right[0]:
        result.add(canonical((left[1:], right[1:])))
    if left and right and left[-1] == right[-1]:
        result.add(canonical((left[:-1], right[:-1])))

    # A context may be added only when one side thereby becomes a displayed
    # nonzero side of a known relation.  This records the nonvanishing needed
    # before ray cancellation; arbitrary contextual multiplication is not
    # permitted.
    for known in relations:
        for relation_side in known:
            for current in (left, right):
                other = right if current == left else left
                if len(current) < len(relation_side) and relation_side[: len(current)] == current:
                    suffix = relation_side[len(current) :]
                    candidate = canonical(((*current, *suffix), (*other, *suffix)))
                    if max(map(len, candidate)) <= 7:
                        result.add(candidate)
                if len(current) < len(relation_side) and relation_side[-len(current) :] == current:
                    prefix = relation_side[: -len(current)]
                    candidate = canonical(((*prefix, *current), (*prefix, *other)))
                    if max(map(len, candidate)) <= 7:
                        result.add(candidate)
    result.discard(canonical(equation))
    return {item for item in result if item[0] and item[1] and valid_equation(item, types)}


def conclusion(equation: Equation) -> str | None:
    left, right = equation
    for first, second in ((left, right), (right, left)):
        if len(first) == 1 and first[0] in RELATIVE_ARROWS and len(second) >= 2:
            return f"splits relative arrow {first[0]}"
        if first == ("rho",) and len(second) == 2 and second[-1] == "G":
            return "target parameter factors through G"
        if first == ("q",) and len(second) == 2 and second[-1] == "a":
            return "previous residual q through a"
        if first == ("m", "g") and len(second) == 2 and second[0] == "d":
            return "previous residual mg through d"
    return None


def search(
    initial: Equation,
    relations: tuple[Equation, ...],
    types: dict[str, tuple[str, str]],
    *,
    maximum_depth: int = 12,
) -> tuple[str, tuple[Equation, ...]]:
    start = canonical(initial)
    assert valid_equation(start, types)
    assert all(valid_equation(relation, types) for relation in relations)
    queue = deque([(start, ())])
    seen = {start}
    while queue:
        state, history = queue.popleft()
        found = conclusion(state)
        if found is not None:
            return found, (*history, state)
        if len(history) >= maximum_depth:
            continue
        for following in successors(state, relations, types):
            if following in seen or not following[0] or not following[1]:
                continue
            seen.add(following)
            queue.append((following, (*history, state)))
    raise AssertionError(f"no contradiction derived from {initial}")


def ray(word: Word, types: dict[str, tuple[str, str]]) -> Ray:
    assert word
    source = types[word[0]][0]
    target = types[word[0]][1]
    for symbol in word[1:]:
        next_source, next_target = types[symbol]
        assert target == next_source, (word, target, next_source)
        target = next_target
    return Ray(word, source, target)


def comparisons(
    name: str,
    cycle: tuple[Word, Word, Word, Word],
    types: dict[str, tuple[str, str]],
) -> tuple[tuple[str, Equation], ...]:
    result: list[tuple[str, Equation]] = []
    rays = tuple(ray(word, types) for word in cycle)
    for index, first in enumerate(rays):
        second = rays[(index + 1) % len(rays)]
        for direction, (left, through) in enumerate(
            ((first, second), (second, first)), start=1
        ):
            factor = f"c_{name}_{index + 1}_{direction}"
            if first.source == second.source:
                types[factor] = (through.target, left.target)
                right = (*through.word, factor)
                kind = "common-source"
            else:
                assert first.target == second.target
                types[factor] = (left.source, through.source)
                right = (factor, *through.word)
                kind = "common-target"
            result.append((f"{kind}:{index + 1}:{direction}", (left.word, right)))
    return tuple(result)


def run_case(
    name: str,
    extra_types: dict[str, tuple[str, str]],
    residual: Equation,
    cycle: tuple[Word, Word, Word, Word],
) -> list[dict[str, object]]:
    types = {**BASE_TYPES, **extra_types}
    relations = (*GLOBAL_RELATIONS, residual)
    result: list[dict[str, object]] = []
    for label, equation in comparisons(name, cycle, types):
        immediate = conclusion(canonical(equation))
        if immediate is not None:
            result.append(
                {"comparison": label, "equation": equation, "result": immediate, "steps": 0}
            )
            continue
        found, proof = search(equation, relations, types)
        result.append(
            {
                "comparison": label,
                "equation": equation,
                "result": found,
                "steps": len(proof) - 1,
                "proof": proof,
            }
        )
    assert len(result) == 8
    return result


def all_cases() -> dict[str, list[dict[str, object]]]:
    return {
        "R1": run_case(
            "R1",
            {"h1": ("y", "t")},
            (("q",), ("h1", "a")),
            (("h1",), ("b",), ("d",), ("m",)),
        ),
        "R2": run_case(
            "R2",
            {"e2": ("y", "z")},
            (("q", "b"), ("e2", "d")),
            (("a",), ("q",), ("e2",), ("g",)),
        ),
        "R3": run_case(
            "R3",
            {"h3": ("x", "z")},
            (("m", "g"), ("d", "h3")),
            (("l",), ("a",), ("g",), ("h3",)),
        ),
        "R4": run_case(
            "R4",
            {"e4": ("y", "z")},
            (("g", "m", "g"), ("a", "e4")),
            (("d",), ("m", "g"), ("e4",), ("b",)),
        ),
    }


def main() -> None:
    cases = all_cases()
    rows = [row for case in cases.values() for row in case]
    assert len(rows) == 32
    assert max(int(row["steps"]) for row in rows) <= 7
    summary: dict[str, int] = {}
    for row in rows:
        summary[str(row["result"])] = summary.get(str(row["result"]), 0) + 1
    print(
        {
            "residual_cases": len(cases),
            "comparison_directions": len(rows),
            "immediate_conclusions": sum(
                row["steps"] == 0 for row in rows
            ),
            "derived_comparisons": sum(row["steps"] > 0 for row in rows),
            "maximum_rewrite_and_cancellation_steps": max(
                int(row["steps"]) for row in rows
            ),
            "conclusions": summary,
        }
    )
    for name, case in cases.items():
        print(name)
        for row in case:
            print(" ", row["comparison"], row["equation"], "=>", row["result"], row["steps"])


if __name__ == "__main__":
    main()
