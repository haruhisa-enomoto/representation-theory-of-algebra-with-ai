#!/usr/bin/env python3
"""Exact affine-E6 check for an endpoint path on an unramified bridge.

If the initial parameter of an unramified bridge leaves its base, the full
three-object corner contains arrows

    y -l-> z -a-> y -b-> x,       t:x->x,

with ``lab=bt`` and nonzero ``bt^2`` before quotienting.  In the quotient by
``bt^2`` the seven occurrence objects below form an acyclic affine-E6 source.

This program verifies the Cartan null root and solves every two-sided
Hom-bifunctor naturality equation for the displayed alternating-path
skeleton.  Several corner nilpotence cutoffs are checked; the human proof
explains why unused higher layers have zero coefficient.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction


SOURCE_VERTICES = (
    "y_top",
    "z_top",
    "y_middle",
    "z_bottom",
    "y_bottom",
    "x_top",
    "x_bottom",
)
SOURCE_OBJECT = {
    "y_top": "y",
    "z_top": "z",
    "y_middle": "y",
    "z_bottom": "z",
    "y_bottom": "y",
    "x_top": "x",
    "x_bottom": "x",
}
SOURCE_ARROWS = (
    ("y_top", "z_top", ("l",)),
    ("z_top", "y_middle", ("a",)),
    ("y_middle", "z_bottom", ("l",)),
    ("z_bottom", "y_bottom", ("a",)),
    ("y_middle", "x_bottom", ("b",)),
    ("x_top", "x_bottom", ("t", "t")),
)
NULL_ROOT = {
    "y_top": 1,
    "z_top": 2,
    "y_middle": 3,
    "z_bottom": 2,
    "y_bottom": 1,
    "x_top": 1,
    "x_bottom": 2,
}


def positive_definite(matrix: list[list[int]]) -> bool:
    size = len(matrix)
    lower = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    diagonal = [Fraction(0) for _ in range(size)]
    for i in range(size):
        lower[i][i] = 1
        pivot = Fraction(matrix[i][i]) - sum(
            lower[i][j] * lower[i][j] * diagonal[j] for j in range(i)
        )
        if pivot <= 0:
            return False
        diagonal[i] = pivot
        for row in range(i + 1, size):
            numerator = Fraction(matrix[row][i]) - sum(
                lower[row][j] * lower[i][j] * diagonal[j] for j in range(i)
            )
            lower[row][i] = numerator / pivot
    return True


def verify_affine_cartan() -> None:
    size = len(SOURCE_VERTICES)
    adjacency = [[0 for _ in range(size)] for _ in range(size)]
    for source, target, _ in SOURCE_ARROWS:
        i = SOURCE_VERTICES.index(source)
        j = SOURCE_VERTICES.index(target)
        adjacency[i][j] = adjacency[j][i] = 1
    assert sum(sum(row) for row in adjacency) // 2 == size - 1

    cartan = [
        [2 * int(i == j) - adjacency[i][j] for j in range(size)]
        for i in range(size)
    ]
    root = [NULL_ROOT[vertex] for vertex in SOURCE_VERTICES]
    assert [sum(row[j] * root[j] for j in range(size)) for row in cartan] == [
        0
    ] * size
    for removed in range(size):
        principal = [
            [entry for j, entry in enumerate(row) if j != removed]
            for i, row in enumerate(cartan)
            if i != removed
        ]
        assert positive_definite(principal)


def source_paths() -> dict[tuple[str, str], tuple[str, ...]]:
    outgoing: dict[str, list[tuple[str, tuple[str, ...]]]] = defaultdict(list)
    for source, target, word in SOURCE_ARROWS:
        outgoing[source].append((target, word))
    result = {(vertex, vertex): () for vertex in SOURCE_VERTICES}

    def extend(start: str, end: str, word: tuple[str, ...]) -> None:
        for target, arrow_word in outgoing[end]:
            key = (start, target)
            assert key not in result
            result[key] = word + arrow_word
            extend(start, target, result[key])

    for vertex in SOURCE_VERTICES:
        extend(vertex, vertex, ())
    assert len(result) == 21
    return result


def normalize(
    word: tuple[str, ...], cycle_cutoff: int, loop_cutoff: int
) -> tuple[str, ...] | None:
    if not word:
        return word
    if all(letter == "t" for letter in word):
        return word if len(word) < loop_cutoff else None

    if "b" in word:
        if word.count("b") != 1:
            return None
        b_index = word.index("b")
        prefix = word[:b_index]
        suffix = word[b_index + 1 :]
        if any(letter != "t" for letter in suffix):
            return None
        if not prefix:
            initial = ()
            cycles = 0
        elif prefix[0] == "l":
            if prefix != ("l", "a") * (len(prefix) // 2):
                return None
            if len(prefix) % 2:
                return None
            initial = ()
            cycles = len(prefix) // 2
        elif prefix[0] == "a":
            if prefix != ("a",) + ("l", "a") * ((len(prefix) - 1) // 2):
                return None
            if len(prefix) % 2 == 0:
                return None
            initial = ("a",)
            cycles = (len(prefix) - 1) // 2
        else:
            return None
        bridge_depth = cycles + len(suffix)
        if bridge_depth >= 2:
            return None
        return initial + ("b",) + ("t",) * bridge_depth

    if any(letter not in {"l", "a"} for letter in word):
        return None
    if any(word[i] == word[i + 1] for i in range(len(word) - 1)):
        return None
    completed_cycles = len(word) // 2
    if completed_cycles >= cycle_cutoff:
        return None
    return word


def target_basis(
    cycle_cutoff: int, loop_cutoff: int
) -> dict[tuple[str, str], list[tuple[str, ...]]]:
    result: dict[tuple[str, str], list[tuple[str, ...]]] = defaultdict(list)
    for vertex in ("x", "y", "z"):
        result[vertex, vertex].append(())
    result["x", "x"] += [("t",) * i for i in range(1, loop_cutoff)]
    result["y", "y"] += [
        ("l", "a") * i for i in range(1, cycle_cutoff)
    ]
    result["z", "z"] += [
        ("a", "l") * i for i in range(1, cycle_cutoff)
    ]
    result["y", "z"] += [
        ("l", "a") * i + ("l",) for i in range(cycle_cutoff)
    ]
    result["z", "y"] += [
        ("a", "l") * i + ("a",) for i in range(cycle_cutoff)
    ]
    result["y", "x"] += [("b",), ("b", "t")]
    result["z", "x"] += [("a", "b"), ("a", "b", "t")]
    return result


class EqualityClasses:
    def __init__(self) -> None:
        self.parent: dict[object, object] = {}
        self.value: dict[object, int] = {}

    def add(self, item: object) -> None:
        self.parent.setdefault(item, item)

    def find(self, item: object) -> object:
        parent = self.parent[item]
        if parent != item:
            self.parent[item] = self.find(parent)
        return self.parent[item]

    def equate(self, first: object, second: object) -> None:
        left = self.find(first)
        right = self.find(second)
        if left == right:
            return
        left_value = self.value.get(left)
        right_value = self.value.get(right)
        if left_value is not None and right_value is not None:
            assert left_value == right_value
        self.parent[right] = left
        if left_value is None and right_value is not None:
            self.value[left] = right_value
        self.value.pop(right, None)

    def assign(self, item: object, value: int) -> None:
        root = self.find(item)
        previous = self.value.get(root)
        if previous is not None:
            assert previous == value
        self.value[root] = value

    def get(self, item: object) -> int:
        return self.value.get(self.find(item), 0)


def solve_retraction(cycle_cutoff: int, loop_cutoff: int) -> tuple[int, int]:
    paths = source_paths()
    basis = target_basis(cycle_cutoff, loop_cutoff)
    equations = EqualityClasses()

    def variable(source: str, target: str, word: tuple[str, ...]):
        if (source, target) not in paths:
            return None
        if word not in basis[SOURCE_OBJECT[source], SOURCE_OBJECT[target]]:
            return None
        key = (source, target, word)
        equations.add(key)
        return key

    for source, target in paths:
        for word in basis[SOURCE_OBJECT[source], SOURCE_OBJECT[target]]:
            variable(source, target, word)
    for (source, target), word in paths.items():
        normal = normalize(word, cycle_cutoff, loop_cutoff)
        assert normal is not None
        key = variable(source, target, normal)
        assert key is not None
        equations.assign(key, 1)

    for outer_source, inner_source, arrow_word in SOURCE_ARROWS:
        for target in SOURCE_VERTICES:
            for word in basis[SOURCE_OBJECT[inner_source], SOURCE_OBJECT[target]]:
                right = variable(inner_source, target, word)
                composite = normalize(
                    arrow_word + word, cycle_cutoff, loop_cutoff
                )
                left = (
                    None
                    if composite is None
                    else variable(outer_source, target, composite)
                )
                if left is None and right is not None:
                    equations.assign(right, 0)
                elif left is not None and right is None:
                    equations.assign(left, 0)
                elif left is not None and right is not None:
                    equations.equate(left, right)

    for inner_target, outer_target, arrow_word in SOURCE_ARROWS:
        for source in SOURCE_VERTICES:
            for word in basis[SOURCE_OBJECT[source], SOURCE_OBJECT[inner_target]]:
                left = variable(source, inner_target, word)
                composite = normalize(
                    word + arrow_word, cycle_cutoff, loop_cutoff
                )
                right = (
                    None
                    if composite is None
                    else variable(source, outer_target, composite)
                )
                if left is None and right is not None:
                    equations.assign(right, 0)
                elif right is None and left is not None:
                    equations.assign(left, 0)
                elif left is not None and right is not None:
                    equations.equate(left, right)

    solution = {key: equations.get(key) for key in equations.parent}
    for (source, target), word in paths.items():
        normal = normalize(word, cycle_cutoff, loop_cutoff)
        assert normal is not None
        assert solution[source, target, normal] == 1
    return len(solution), sum(solution.values())


def main() -> None:
    verify_affine_cartan()
    reports = []
    for cycle_cutoff in range(3, 9):
        for loop_cutoff in range(3, 9):
            variables, selected = solve_retraction(cycle_cutoff, loop_cutoff)
            assert selected == 21
            reports.append((variables, selected))

    print("occurrence graph: affine E6")
    print("null root in source-vertex order:", tuple(NULL_ROOT[v] for v in SOURCE_VERTICES))
    print("source Hom paths selected by every retraction: 21")
    print("nilpotence pairs checked:", len(reports))
    print("target coefficients ranged from", min(v for v, _ in reports), "to", max(v for v, _ in reports))
    print("quotient relation: b t^2 = 0")
    print("load-bearing corner fact: a b is the full generator of B(z,x)")


if __name__ == "__main__":
    main()
