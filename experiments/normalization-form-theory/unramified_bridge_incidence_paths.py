#!/usr/bin/env python3
"""Exact checks for the incidence graph of unramified bridges.

The program verifies three finite pieces used in the human proof:

* two bridges with a common target admit no extra relative arrow between
  their origins (the separated Cartan matrix ceases to be positive definite);
* after quotienting by the square of one origin loop, the five-occurrence
  common-target diagram is cleaving with affine-D4 source;
* a directed cycle of loop-arrow-loop bridge supports has affine separated
  graph A_(2n-1) for every checked cycle length.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction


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


def separated_adjacency(
    vertices: tuple[str, ...], arrows: set[tuple[str, str]]
) -> list[list[int]]:
    size = len(vertices)
    adjacency = [[0 for _ in range(2 * size)] for _ in range(2 * size)]
    for source, target in arrows:
        left = vertices.index(source)
        right = size + vertices.index(target)
        adjacency[left][right] = adjacency[right][left] = 1
    return adjacency


def verify_common_target_relative_quiver() -> None:
    vertices = ("y", "z", "x")
    base = {
        ("y", "y"),
        ("z", "z"),
        ("x", "x"),
        ("y", "x"),
        ("z", "x"),
    }
    for optional in (("y", "z"), ("z", "y")):
        adjacency = separated_adjacency(vertices, base | {optional})
        cartan = [
            [2 * int(i == j) - adjacency[i][j] for j in range(6)]
            for i in range(6)
        ]
        assert not positive_definite(cartan)


SOURCE_VERTICES = ("x_top", "x_middle", "x_bottom", "y", "z")
SOURCE_OBJECT = {
    "x_top": "x",
    "x_middle": "x",
    "x_bottom": "x",
    "y": "y",
    "z": "z",
}
SOURCE_ARROWS = (
    ("x_top", "x_middle", ("t",)),
    ("x_middle", "x_bottom", ("t",)),
    ("y", "x_middle", ("n",)),
    ("z", "x_middle", ("p",)),
)
NULL_ROOT = {
    "x_top": 1,
    "x_middle": 2,
    "x_bottom": 1,
    "y": 1,
    "z": 1,
}


def verify_affine_d4() -> None:
    size = len(SOURCE_VERTICES)
    adjacency = [[0 for _ in range(size)] for _ in range(size)]
    for source, target, _ in SOURCE_ARROWS:
        i = SOURCE_VERTICES.index(source)
        j = SOURCE_VERTICES.index(target)
        adjacency[i][j] = adjacency[j][i] = 1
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
    assert len(result) == 12
    return result


def normalize(word: tuple[str, ...], cutoff: int) -> tuple[str, ...] | None:
    if not word:
        return word
    if all(letter == "t" for letter in word):
        return word if len(word) < cutoff else None
    if all(letter == "s" for letter in word):
        return word if len(word) < cutoff else None
    if all(letter == "f" for letter in word):
        return word if len(word) < 2 else None

    if "n" in word:
        if word.count("n") != 1:
            return None
        index = word.index("n")
        left = word[:index]
        right = word[index + 1 :]
        if any(letter != "s" for letter in left):
            return None
        if any(letter != "t" for letter in right):
            return None
        depth = len(left) + len(right)
        return None if depth >= cutoff else ("n",) + ("t",) * depth

    if "p" in word:
        if word.count("p") != 1:
            return None
        index = word.index("p")
        left = word[:index]
        right = word[index + 1 :]
        if any(letter != "f" for letter in left):
            return None
        if any(letter != "t" for letter in right):
            return None
        depth = len(left) + len(right)
        # The quotient by f^2 makes p t^2 zero through fp=pt.
        return None if depth >= 2 else ("p",) + ("t",) * depth
    return None


def target_basis(cutoff: int) -> dict[tuple[str, str], list[tuple[str, ...]]]:
    result: dict[tuple[str, str], list[tuple[str, ...]]] = defaultdict(list)
    for vertex in ("x", "y", "z"):
        result[vertex, vertex].append(())
    result["x", "x"] += [("t",) * i for i in range(1, cutoff)]
    result["y", "y"] += [("s",) * i for i in range(1, cutoff)]
    result["z", "z"] += [("f",)]
    result["y", "x"] += [("n",) + ("t",) * i for i in range(cutoff)]
    result["z", "x"] += [("p",), ("p", "t")]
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


def solve_retraction(cutoff: int) -> tuple[int, int]:
    paths = source_paths()
    basis = target_basis(cutoff)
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
        normal = normalize(word, cutoff)
        assert normal is not None
        key = variable(source, target, normal)
        assert key is not None
        equations.assign(key, 1)

    for outer_source, inner_source, arrow_word in SOURCE_ARROWS:
        for target in SOURCE_VERTICES:
            for word in basis[SOURCE_OBJECT[inner_source], SOURCE_OBJECT[target]]:
                right = variable(inner_source, target, word)
                composite = normalize(arrow_word + word, cutoff)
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
                composite = normalize(word + arrow_word, cutoff)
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
        normal = normalize(word, cutoff)
        assert normal is not None
        assert solution[source, target, normal] == 1
    return len(solution), sum(solution.values())


def verify_directed_bridge_cycles() -> None:
    for length in range(2, 11):
        vertices = tuple(f"v{i}" for i in range(length))
        arrows = {(vertex, vertex) for vertex in vertices}
        arrows |= {
            (vertices[i], vertices[(i + 1) % length]) for i in range(length)
        }
        adjacency = separated_adjacency(vertices, arrows)
        cartan = [
            [2 * int(i == j) - adjacency[i][j] for j in range(2 * length)]
            for i in range(2 * length)
        ]
        assert [sum(row) for row in cartan] == [0] * (2 * length)
        for removed in range(2 * length):
            principal = [
                [entry for j, entry in enumerate(row) if j != removed]
                for i, row in enumerate(cartan)
                if i != removed
            ]
            assert positive_definite(principal)


def verify_two_fold_anchors_on_a_bridge_path() -> None:
    for bridge_length in range(1, 11):
        path_vertices = tuple(f"x{i}" for i in range(bridge_length + 1))
        vertices = path_vertices + ("left_fold_arm", "right_fold_arm")
        arrows = {(vertex, vertex) for vertex in path_vertices}
        arrows |= {
            (path_vertices[i], path_vertices[i + 1])
            for i in range(bridge_length)
        }
        arrows |= {
            (path_vertices[0], "left_fold_arm"),
            ("left_fold_arm", path_vertices[0]),
            (path_vertices[-1], "right_fold_arm"),
            ("right_fold_arm", path_vertices[-1]),
        }
        adjacency = separated_adjacency(vertices, arrows)
        edge_count = sum(sum(row) for row in adjacency) // 2
        assert edge_count == len(adjacency) - 1
        assert sorted(sum(row) for row in adjacency).count(3) == 2
        cartan = [
            [2 * int(i == j) - adjacency[i][j] for j in range(len(adjacency))]
            for i in range(len(adjacency))
        ]
        assert not positive_definite(cartan)


def main() -> None:
    verify_common_target_relative_quiver()
    verify_affine_d4()
    reports = [solve_retraction(cutoff) for cutoff in range(3, 9)]
    assert all(selected == 12 for _, selected in reports)
    verify_directed_bridge_cycles()
    verify_two_fold_anchors_on_a_bridge_path()

    print("common-target occurrence graph: affine D4")
    print("common-target Hom paths selected: 12")
    print("nilpotence cutoffs checked:", len(reports))
    print("directed bridge cycles checked: lengths 2 through 10")
    print("cycle separated graph: affine A_(2n-1), null root all ones")
    print("two-fold-anchor bridge paths checked: lengths 1 through 10")
    print("anchor separated tree has exactly two trivalent vertices")


if __name__ == "__main__":
    main()
