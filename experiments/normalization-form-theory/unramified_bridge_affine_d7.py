#!/usr/bin/env python3
"""Exact finite audit for the unramified-bridge occurrence diagram.

The source is the eight-object acyclic affine-D7 tree used when a bitransit
bridge generator factors through an interior object.  The program checks its
Cartan null root and solves the complete left/right Hom-bifunctor naturality
equations for the displayed bridge skeleton.

The skeleton has endpoint parameters ``s`` and ``t``, a middle parameter
``h``, boundary maps ``a`` and ``b``, and bridge ``g=ab``.  Its relations are

    s g = g t,       s g t = 0,       a h^j b = 0  (j > 0).

The nilpotence cutoffs are varied to confirm that higher unused endpoint and
middle layers introduce only zero coefficients.  The human proof supplies
the representation-theoretic reduction to exactly this skeleton; this file
audits the remaining finite Cartan and naturality calculations.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction


SOURCE_VERTICES = (
    "x0",
    "x1",
    "x2",
    "z_beta",
    "y0",
    "y1",
    "y2",
    "z_alpha",
)
SOURCE_OBJECT = {
    "x0": "x",
    "x1": "x",
    "x2": "x",
    "z_beta": "z",
    "y0": "y",
    "y1": "y",
    "y2": "y",
    "z_alpha": "z",
}
SOURCE_ARROWS = (
    ("x0", "x1", ("t",)),
    ("x1", "x2", ("t",)),
    ("z_beta", "x1", ("b",)),
    ("y0", "x2", ("a", "b")),
    ("y0", "y1", ("s",)),
    ("y1", "y2", ("s",)),
    ("y1", "z_alpha", ("a",)),
)
NULL_ROOT = {
    "x0": 1,
    "x1": 2,
    "x2": 2,
    "z_beta": 1,
    "y0": 2,
    "y1": 2,
    "y2": 1,
    "z_alpha": 1,
}


def positive_definite(matrix: list[list[int]]) -> bool:
    """Exact symmetric LDL test."""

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
    assert len(result) == 19
    return result


def normalize(
    word: tuple[str, ...], left_cutoff: int, middle_cutoff: int, right_cutoff: int
) -> tuple[str, ...] | None:
    """Return the skeleton normal word, or None for a zero product."""

    if not word:
        return word
    if all(letter == "s" for letter in word):
        return word if len(word) < left_cutoff else None
    if all(letter == "h" for letter in word):
        return word if len(word) < middle_cutoff else None
    if all(letter == "t" for letter in word):
        return word if len(word) < right_cutoff else None

    a_count = word.count("a")
    b_count = word.count("b")
    if a_count > 1 or b_count > 1:
        return None

    if a_count == 1 and b_count == 0:
        a_index = word.index("a")
        if word[:a_index] != ("s",) * a_index:
            return None
        middle = word[a_index + 1 :]
        if any(letter != "h" for letter in middle):
            return None
        if a_index >= left_cutoff or len(middle) >= middle_cutoff:
            return None
        return word

    if a_count == 0 and b_count == 1:
        b_index = word.index("b")
        middle = word[:b_index]
        right = word[b_index + 1 :]
        if any(letter != "h" for letter in middle):
            return None
        if any(letter != "t" for letter in right):
            return None
        if len(middle) >= middle_cutoff or len(right) >= right_cutoff:
            return None
        return word

    if a_count == 1 and b_count == 1:
        a_index = word.index("a")
        b_index = word.index("b")
        if a_index >= b_index:
            return None
        left = word[:a_index]
        middle = word[a_index + 1 : b_index]
        right = word[b_index + 1 :]
        if left != ("s",) * len(left) or right != ("t",) * len(right):
            return None
        if middle:
            # This is the bridge-specific middle-radical reduction.
            return None
        bridge_depth = len(left) + len(right)
        if bridge_depth >= 2:
            return None
        return ("a", "b") + ("t",) * bridge_depth

    return None


def target_basis(
    left_cutoff: int, middle_cutoff: int, right_cutoff: int
) -> dict[tuple[str, str], list[tuple[str, ...]]]:
    result: dict[tuple[str, str], list[tuple[str, ...]]] = defaultdict(list)
    for vertex in ("x", "y", "z"):
        result[vertex, vertex].append(())
    result["y", "y"] += [("s",) * i for i in range(1, left_cutoff)]
    result["z", "z"] += [("h",) * i for i in range(1, middle_cutoff)]
    result["x", "x"] += [("t",) * i for i in range(1, right_cutoff)]
    result["y", "z"] += [
        ("s",) * i + ("a",) + ("h",) * j
        for i in range(left_cutoff)
        for j in range(middle_cutoff)
    ]
    result["z", "x"] += [
        ("h",) * j + ("b",) + ("t",) * i
        for j in range(middle_cutoff)
        for i in range(right_cutoff)
    ]
    result["y", "x"] += [("a", "b"), ("a", "b", "t")]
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


def solve_retraction(
    left_cutoff: int, middle_cutoff: int, right_cutoff: int
) -> tuple[int, int]:
    paths = source_paths()
    basis = target_basis(left_cutoff, middle_cutoff, right_cutoff)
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
        normal = normalize(word, left_cutoff, middle_cutoff, right_cutoff)
        assert normal is not None
        key = variable(source, target, normal)
        assert key is not None
        equations.assign(key, 1)

    for outer_source, inner_source, arrow_word in SOURCE_ARROWS:
        for target in SOURCE_VERTICES:
            slot = basis[SOURCE_OBJECT[inner_source], SOURCE_OBJECT[target]]
            for word in slot:
                right = variable(inner_source, target, word)
                composite = normalize(
                    arrow_word + word,
                    left_cutoff,
                    middle_cutoff,
                    right_cutoff,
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
            slot = basis[SOURCE_OBJECT[source], SOURCE_OBJECT[inner_target]]
            for word in slot:
                left = variable(source, inner_target, word)
                composite = normalize(
                    word + arrow_word,
                    left_cutoff,
                    middle_cutoff,
                    right_cutoff,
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
        normal = normalize(word, left_cutoff, middle_cutoff, right_cutoff)
        assert normal is not None
        assert solution[source, target, normal] == 1
    return len(solution), sum(solution.values())


def main() -> None:
    verify_affine_cartan()
    reports = []
    for left_cutoff in range(3, 8):
        for middle_cutoff in range(1, 6):
            for right_cutoff in range(3, 8):
                variables, selected = solve_retraction(
                    left_cutoff, middle_cutoff, right_cutoff
                )
                assert selected == 19
                reports.append((variables, selected))

    print("occurrence graph: affine D7")
    print("null root in source-vertex order:", tuple(NULL_ROOT[v] for v in SOURCE_VERTICES))
    print("source Hom paths selected by every retraction: 19")
    print("nilpotence triples checked:", len(reports))
    print("target coefficients ranged from", min(v for v, _ in reports), "to", max(v for v, _ in reports))
    print("critical human reductions:")
    print("  B(x,y) = 0")
    print("  alpha prohibits transit")
    print("  beta prohibits cotransit")
    print("  alpha rad B(z,z) beta = 0")
    print("  sigma g tau = 0")


if __name__ == "__main__":
    main()
