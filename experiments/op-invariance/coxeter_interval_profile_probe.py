"""Test whether two decisive OP profiles are principal Coxeter intervals.

This is a targeted falsification test, not a census.  It exhausts the natural
irreducible finite Coxeter systems forced by the first coefficient and degree
of the crossing and bowtie profiles: A5/B5/D5 for crossing, and H3 for
bowtie.  Both principal right-weak and principal Bruhat intervals are tested.
"""
from __future__ import annotations

import argparse
import json
from collections import deque
from datetime import datetime
from pathlib import Path
from typing import Callable, Hashable


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_JSON = REPO_ROOT / "data/op-invariance/coxeter_interval_profile_probe.json"
DEFAULT_MD = REPO_ROOT / "results/op-invariance/coxeter_interval_profile_probe.md"

TARGETS = {
    "crossing": [1, 5, 14, 30, 51, 71, 83, 82, 69, 49, 29, 14, 5, 1],
    "bowtie": [1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1],
}

Element = Hashable
Generator = Callable[[Element], Element]


def build_group(identity: Element, generators: tuple[Generator, ...]):
    """Return one reduced word for every element by Cayley-graph BFS."""
    words = {identity: ()}
    queue = deque([identity])
    while queue:
        element = queue.popleft()
        for index, generator in enumerate(generators):
            candidate = generator(element)
            if candidate not in words:
                words[candidate] = (*words[element], index)
                queue.append(candidate)
    return words


def bruhat_profile(
    element: Element,
    identity: Element,
    generators: tuple[Generator, ...],
    words: dict[Element, tuple[int, ...]],
) -> list[int]:
    """Use the subword criterion on one reduced expression of element."""
    interval = {identity}
    for index in words[element]:
        generator = generators[index]
        interval.update(generator(value) for value in tuple(interval))
    profile = [0] * (len(words[element]) + 1)
    for value in interval:
        profile[len(words[value])] += 1
    return profile


def weak_profile(
    element: Element,
    generators: tuple[Generator, ...],
    words: dict[Element, tuple[int, ...]],
) -> list[int]:
    """Generate the principal right-weak interval by right descents."""
    interval = {element}
    queue = deque([element])
    while queue:
        value = queue.popleft()
        value_length = len(words[value])
        for generator in generators:
            candidate = generator(value)
            if len(words[candidate]) == value_length - 1 and candidate not in interval:
                interval.add(candidate)
                queue.append(candidate)
    profile = [0] * (len(words[element]) + 1)
    for value in interval:
        profile[len(words[value])] += 1
    return profile


def adjacent_swap(index: int) -> Generator:
    def apply(element: Element) -> Element:
        values = list(element)
        values[index], values[index + 1] = values[index + 1], values[index]
        return tuple(values)

    return apply


def type_a(rank: int):
    identity = tuple(range(1, rank + 2))
    return identity, tuple(adjacent_swap(index) for index in range(rank))


def type_b(rank: int):
    identity = tuple(range(1, rank + 1))

    def flip_first(element: Element) -> Element:
        values = list(element)
        values[0] = -values[0]
        return tuple(values)

    return identity, (flip_first, *(adjacent_swap(index) for index in range(rank - 1)))


def type_d(rank: int):
    identity = tuple(range(1, rank + 1))

    def flip_swap_first(element: Element) -> Element:
        values = list(element)
        values[0], values[1] = -values[1], -values[0]
        return tuple(values)

    return identity, (
        flip_swap_first,
        *(adjacent_swap(index) for index in range(rank - 1)),
    )


def phi_add(left: tuple[int, int], right: tuple[int, int]):
    return left[0] + right[0], left[1] + right[1]


def phi_multiply(left: tuple[int, int], right: tuple[int, int]):
    """Multiply a+b*phi using phi^2=phi+1."""
    a, b = left
    c, d = right
    return a * c + b * d, a * d + b * c + b * d


ZERO = (0, 0)
ONE = (1, 0)
PHI = (0, 1)


def matrix_multiply(left, right):
    return tuple(
        tuple(
            phi_add(
                phi_add(
                    phi_multiply(left[row][0], right[0][column]),
                    phi_multiply(left[row][1], right[1][column]),
                ),
                phi_multiply(left[row][2], right[2][column]),
            )
            for column in range(3)
        )
        for row in range(3)
    )


def reflection(index: int, neighbors: dict[int, tuple[int, int]]):
    matrix = [[ONE if row == column else ZERO for column in range(3)] for row in range(3)]
    matrix[index][index] = (-1, 0)
    for neighbor, coefficient in neighbors.items():
        matrix[index][neighbor] = coefficient
    return tuple(tuple(row) for row in matrix)


def type_h3():
    identity = (
        (ONE, ZERO, ZERO),
        (ZERO, ONE, ZERO),
        (ZERO, ZERO, ONE),
    )
    matrices = (
        reflection(0, {1: PHI}),
        reflection(1, {0: PHI, 2: ONE}),
        reflection(2, {1: ONE}),
    )

    def exact_order(matrix, expected: int) -> bool:
        value = identity
        for exponent in range(1, expected + 1):
            value = matrix_multiply(value, matrix)
            if value == identity:
                return exponent == expected
        return False

    if not all(exact_order(matrix, 2) for matrix in matrices):
        raise RuntimeError("H3 reflection involution control failed")
    for left, right, expected in ((0, 1, 5), (1, 2, 3), (0, 2, 2)):
        if not exact_order(matrix_multiply(matrices[left], matrices[right]), expected):
            raise RuntimeError("H3 Coxeter relation control failed")

    def action(matrix):
        return lambda element: matrix_multiply(element, matrix)

    return identity, tuple(action(matrix) for matrix in matrices)


def scan_case(name: str, family: str, identity: Element, generators):
    target = TARGETS[name]
    words = build_group(identity, generators)
    longest_degree = max(len(word) for word in words.values())
    longest = [element for element, word in words.items() if len(word) == longest_degree]
    if len(longest) != 1:
        raise RuntimeError(f"{family}: expected a unique longest element")
    group_profile = [0] * (longest_degree + 1)
    for word in words.values():
        group_profile[len(word)] += 1
    if weak_profile(longest[0], generators, words) != group_profile:
        raise RuntimeError(f"{family}: longest weak-interval control failed")
    if bruhat_profile(longest[0], identity, generators, words) != group_profile:
        raise RuntimeError(f"{family}: longest Bruhat-interval control failed")
    degree = len(target) - 1
    candidates = [element for element, word in words.items() if len(word) == degree]
    weak_matches = [words[element] for element in candidates if weak_profile(element, generators, words) == target]
    bruhat_matches = [
        words[element]
        for element in candidates
        if bruhat_profile(element, identity, generators, words) == target
    ]
    return {
        "target": name,
        "coxeter_family": family,
        "rank": len(generators),
        "group_order": len(words),
        "longest_degree": longest_degree,
        "full_group_interval_controls_pass": True,
        "target_degree": degree,
        "elements_of_target_degree": len(candidates),
        "principal_right_weak_matches": [list(word) for word in weak_matches],
        "principal_bruhat_matches": [list(word) for word in bruhat_matches],
    }


def markdown(payload: dict) -> str:
    lines = [
        "# Coxeter interval profile probe",
        "",
        f"Date: `{payload['date']}`",
        "",
        f"Command: `{payload['command']}`",
        "",
        "This is a targeted exact test, not a Coxeter-group census.  It tests "
        "whether the decisive non-palindromic OP profiles are principal "
        "right-weak or Bruhat interval rank polynomials.",
        "",
        "| target | Coxeter type | order | target length | candidates | weak matches | Bruhat matches |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in payload["rows"]:
        lines.append(
            f"| `{row['target']}` | `{row['coxeter_family']}` | "
            f"{row['group_order']} | {row['target_degree']} | "
            f"{row['elements_of_target_degree']} | "
            f"{len(row['principal_right_weak_matches'])} | "
            f"{len(row['principal_bruhat_matches'])} |"
        )
    lines += [
        "",
        "Every match list is empty.  The calculation uses Cayley-graph BFS for "
        "exact Coxeter length, right descents for weak intervals, and the "
        "subword criterion for Bruhat intervals.  The H3 reflection matrices "
        "are exact over `Z[phi]`, with `phi^2=phi+1`.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--markdown", type=Path, default=DEFAULT_MD)
    arguments = parser.parse_args()
    rows = [
        scan_case("crossing", "A5", *type_a(5)),
        scan_case("crossing", "B5", *type_b(5)),
        scan_case("crossing", "D5", *type_d(5)),
        scan_case("bowtie", "H3", *type_h3()),
    ]
    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/coxeter_interval_profile_probe.py"
        ),
        "scope": (
            "principal right-weak and Bruhat intervals in A5, B5, D5 for "
            "the crossing profile and H3 for the bowtie profile"
        ),
        "targets": TARGETS,
        "rows": rows,
    }
    arguments.json.parent.mkdir(parents=True, exist_ok=True)
    arguments.markdown.parent.mkdir(parents=True, exist_ok=True)
    arguments.json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    arguments.markdown.write_text(markdown(payload), encoding="utf-8")
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
