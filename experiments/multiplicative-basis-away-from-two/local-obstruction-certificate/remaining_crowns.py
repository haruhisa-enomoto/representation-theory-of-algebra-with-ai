#!/usr/bin/env python3
"""Exact proof DAGs for five crown occurrences in Sections 6.1--6.3.

The checker enumerates both comparison directions at every adjacent pair and
uses only typed relation rewriting, safe contextual extension, and nonzero ray
cancellation.  Terminal nodes belong to a six-item semantic interface which
the human proof must establish before invoking the finite certificate.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Callable


Word = tuple[str, ...]
Equation = tuple[Word, Word]
RayType = tuple[str, str]
Terminal = Callable[[Equation], str | None]


@dataclass(frozen=True)
class Ray:
    word: Word
    source: str
    target: str


def canonical(equation: Equation) -> Equation:
    left, right = equation
    return (left, right) if left <= right else (right, left)


def word_type(word: Word, types: dict[str, RayType]) -> RayType:
    assert word
    source, target = types[word[0]]
    for symbol in word[1:]:
        following_source, following_target = types[symbol]
        assert target == following_source, (word, target, following_source)
        target = following_target
    return source, target


def valid(equation: Equation, types: dict[str, RayType]) -> bool:
    left, right = equation
    return bool(left and right and word_type(left, types) == word_type(right, types))


def rewrite_words(
    word: Word, relations: tuple[Equation, ...], maximum_length: int
) -> set[Word]:
    result: set[Word] = set()
    for left, right in relations:
        for old, new in ((left, right), (right, left)):
            for index in range(len(word) - len(old) + 1):
                if word[index : index + len(old)] != old:
                    continue
                candidate = word[:index] + new + word[index + len(old) :]
                if len(candidate) <= maximum_length:
                    result.add(candidate)
    return result


def successors(
    equation: Equation,
    relations: tuple[Equation, ...],
    types: dict[str, RayType],
) -> set[Equation]:
    left, right = equation
    result = {
        canonical((candidate, right))
        for candidate in rewrite_words(left, relations, 8)
    }
    result.update(
        canonical((left, candidate))
        for candidate in rewrite_words(right, relations, 8)
    )

    if left[0] == right[0]:
        result.add(canonical((left[1:], right[1:])))
    if left[-1] == right[-1]:
        result.add(canonical((left[:-1], right[:-1])))

    # Context is added only until one side becomes a displayed nonzero side
    # of a relation.  This supplies the nonvanishing needed for cancellation;
    # arbitrary multiplication of a ray equality is forbidden.
    for known in relations:
        for relation_side in known:
            for current, other in ((left, right), (right, left)):
                if len(current) < len(relation_side):
                    if relation_side[: len(current)] == current:
                        suffix = relation_side[len(current) :]
                        result.add(canonical(((*current, *suffix), (*other, *suffix))))
                    if relation_side[-len(current) :] == current:
                        prefix = relation_side[: -len(current)]
                        result.add(canonical(((*prefix, *current), (*prefix, *other))))

    result.discard(canonical(equation))
    return {
        candidate
        for candidate in result
        if candidate[0]
        and candidate[1]
        and max(map(len, candidate)) <= 8
        and valid(candidate, types)
    }


def factorization(
    equation: Equation,
    subject: str,
    through: str,
    position: str,
) -> bool:
    for left, right in (equation, (equation[1], equation[0])):
        if left != (subject,) or len(right) < 2:
            continue
        if position == "first" and right[0] == through:
            return True
        if position == "last" and right[-1] == through:
            return True
        if position == "either" and (right[0] == through or right[-1] == through):
            return True
    return False


def split(equation: Equation, symbols: set[str]) -> str | None:
    for symbol in sorted(symbols):
        for left, right in (equation, (equation[1], equation[0])):
            if left == (symbol,) and len(right) >= 2:
                return "an irreducible or full displayed arrow splits"
    return None


def search(
    initial: Equation,
    relations: tuple[Equation, ...],
    types: dict[str, RayType],
    terminal: Terminal,
    maximum_depth: int = 10,
) -> tuple[str, tuple[Equation, ...]]:
    start = canonical(initial)
    assert valid(start, types)
    assert all(valid(relation, types) for relation in relations)
    queue = deque([(start, ())])
    seen = {start}
    while queue:
        state, history = queue.popleft()
        conclusion = terminal(state)
        if conclusion is not None:
            return conclusion, (*history, state)
        if len(history) >= maximum_depth:
            continue
        for following in successors(state, relations, types):
            if following not in seen:
                seen.add(following)
                queue.append((following, (*history, state)))
    raise AssertionError(f"no semantic terminal reached from {initial}")


def ray(word: Word, types: dict[str, RayType]) -> Ray:
    source, target = word_type(word, types)
    return Ray(word, source, target)


def comparisons(
    name: str,
    cycle: tuple[Word, ...],
    types: dict[str, RayType],
) -> tuple[tuple[str, Equation], ...]:
    rays = tuple(ray(word, types) for word in cycle)
    result: list[tuple[str, Equation]] = []
    for index, first in enumerate(rays):
        second = rays[(index + 1) % len(rays)]
        for direction, (subject, through) in enumerate(
            ((first, second), (second, first)), start=1
        ):
            factor = f"c_{name}_{index + 1}_{direction}"
            if first.source == second.source:
                types[factor] = (through.target, subject.target)
                expression = (*through.word, factor)
                kind = "source"
            else:
                assert first.target == second.target
                types[factor] = (subject.source, through.source)
                expression = (factor, *through.word)
                kind = "target"
            result.append(
                (f"{kind}:{index + 1}:{direction}", (subject.word, expression))
            )
    return tuple(result)


def run_case(
    name: str,
    types: dict[str, RayType],
    relations: tuple[Equation, ...],
    cycle: tuple[Word, ...],
    terminal: Terminal,
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for label, equation in comparisons(name, cycle, types):
        conclusion, proof = search(equation, relations, types, terminal)
        rows.append(
            {
                "comparison": label,
                "equation": equation,
                "conclusion": conclusion,
                "steps": len(proof) - 1,
                "proof": proof,
            }
        )
    assert len(rows) == 2 * len(cycle)
    return rows


COMMON_TYPES: dict[str, RayType] = {
    "gamma": ("x", "z"),
    "alpha": ("z", "y"),
    "delta": ("x", "t"),
    "beta": ("t", "y"),
    "rho": ("y", "y"),
    "tau": ("z", "z"),
    "psi_cross": ("t", "z"),
    "psi_self": ("t", "t"),
    "phi": ("z", "t"),
    "eta": ("t", "z"),
}


def state_i_four_terminal(equation: Equation) -> str | None:
    direct = split(equation, {"alpha", "beta"})
    if direct:
        return direct
    for terminal_arrow in ("alpha", "beta"):
        if factorization(equation, "rho", terminal_arrow, "last"):
            return "an endpoint parameter factors through a contour side"
    return None


def state_i_six_terminal(equation: Equation) -> str | None:
    direct = split(equation, {"alpha", "beta"})
    if direct:
        return direct
    for subject, through in (("gamma", "delta"), ("delta", "gamma")):
        if factorization(equation, subject, through, "first"):
            return "contour paths interlace"
    for terminal_arrow in ("alpha", "beta"):
        if factorization(equation, "rho", terminal_arrow, "last"):
            return "an endpoint parameter factors through a contour side"
    for subject, through in (("psi_self", "delta"), ("tau", "gamma")):
        if factorization(equation, subject, through, "last"):
            return "source parameter factors through an initial contour path"
    for subject, through in (("delta", "psi_self"), ("gamma", "tau")):
        if factorization(equation, subject, through, "last"):
            return "the killed endpoint square forces the contour ray to zero"
    return None


def state_ii_terminal(equation: Equation) -> str | None:
    direct = split(equation, {"alpha", "beta"})
    if direct:
        return direct
    for subject, through in (("gamma", "delta"), ("delta", "gamma")):
        if factorization(equation, subject, through, "first"):
            return "contour paths interlace"
    for terminal_arrow in ("alpha", "beta"):
        if factorization(equation, "rho", terminal_arrow, "last"):
            return "an endpoint parameter factors through a contour side"
    if factorization(equation, "phi", "delta", "last"):
        return "excluded self-transport at alpha"
    if factorization(equation, "eta", "gamma", "last"):
        return "source parameter factors through an initial contour path"
    for subject, through in (("delta", "phi"), ("gamma", "eta")):
        if factorization(equation, subject, through, "last"):
            return "the killed endpoint square forces the contour ray to zero"
    return None


def fold_supplement_terminal(equation: Equation) -> str | None:
    direct = split(equation, {"a_fold", "b_fold", "epsilon"})
    if direct:
        return direct
    for cycle_segment in ("a_fold", "b_fold"):
        if factorization(equation, "r_fold", cycle_segment, "either"):
            return "an endpoint parameter factors through a contour side"
    return None


def shared_fold_terminal(equation: Equation) -> str | None:
    for first, second in (
        ("a_shared", "c_shared"), ("c_shared", "a_shared"),
        ("d_shared", "b_shared"), ("b_shared", "d_shared"),
    ):
        if factorization(equation, first, second, "either"):
            return "contour paths interlace"
    direct = split(
        equation,
        {"rho_shared", "sigma_shared", "a_shared", "b_shared", "c_shared", "d_shared"},
    )
    if direct:
        return direct
    return None


def all_cases() -> dict[str, list[dict[str, object]]]:
    first = run_case(
        "I4",
        dict(COMMON_TYPES),
        (
            (("alpha", "rho"), ("tau", "alpha")),
            (("beta", "rho"), ("psi_cross", "alpha")),
        ),
        (("beta",), ("psi_cross",), ("tau",), ("alpha",)),
        state_i_four_terminal,
    )
    second = run_case(
        "I6",
        dict(COMMON_TYPES),
        (
            (("alpha", "rho"), ("tau", "alpha")),
            (("beta", "rho"), ("psi_self", "beta")),
            (("gamma", "alpha"), ("delta", "beta")),
        ),
        (("beta",), ("psi_self",), ("delta",),
         ("gamma",), ("tau",), ("alpha",)),
        state_i_six_terminal,
    )
    third = run_case(
        "II6",
        dict(COMMON_TYPES),
        (
            (("gamma", "alpha"), ("delta", "beta")),
            (("alpha", "rho"), ("phi", "beta")),
            (("beta", "rho"), ("eta", "alpha")),
        ),
        (("gamma",), ("delta",), ("phi",),
         ("alpha",), ("beta",), ("eta",)),
        state_ii_terminal,
    )
    fourth = run_case(
        "FOLD4",
        {
            "r_fold": ("xf", "xf"),
            "a_fold": ("xf", "yf"),
            "epsilon": ("yf", "yf"),
            "b_fold": ("yf", "xf"),
        },
        (),
        (("r_fold",), ("a_fold",), ("epsilon",), ("b_fold",)),
        fold_supplement_terminal,
    )
    fifth = run_case(
        "SHARED6",
        {
            "rho_shared": ("xs", "xs"),
            "a_shared": ("xs", "ys"),
            "c_shared": ("xps", "ys"),
            "sigma_shared": ("xps", "xps"),
            "d_shared": ("ys", "xps"),
            "b_shared": ("ys", "xs"),
        },
        (),
        (
            ("rho_shared",), ("a_shared",), ("c_shared",),
            ("sigma_shared",), ("d_shared",), ("b_shared",),
        ),
        shared_fold_terminal,
    )
    return {
        "state-I-four": first,
        "state-I-six": second,
        "state-II-six": third,
        "fold-supplement": fourth,
        "shared-fold-vertex": fifth,
    }


def main() -> None:
    cases = all_cases()
    rows = [row for case_rows in cases.values() for row in case_rows]
    assert len(rows) == 52
    assert max(int(row["steps"]) for row in rows) <= 5
    conclusions: dict[str, int] = {}
    for row in rows:
        conclusion = str(row["conclusion"])
        conclusions[conclusion] = conclusions.get(conclusion, 0) + 1
    assert len(conclusions) == 6
    print(
        {
            "crowns": len(cases),
            "comparison_directions": len(rows),
            "immediate_semantic_terminals": sum(row["steps"] == 0 for row in rows),
            "derived_by_rewrite_or_cancellation": sum(row["steps"] > 0 for row in rows),
            "maximum_steps": max(int(row["steps"]) for row in rows),
            "semantic_terminal_kinds": len(conclusions),
            "conclusions": conclusions,
        }
    )
    for name, case_rows in cases.items():
        print(name)
        for row in case_rows:
            print(
                " ", row["comparison"], row["equation"], "=>",
                row["conclusion"], row["steps"],
            )


if __name__ == "__main__":
    main()
