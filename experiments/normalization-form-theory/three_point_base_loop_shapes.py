#!/usr/bin/env python3
"""Exact finite checks for the folded base-loop residue.

The first check enumerates all three-vertex quivers containing the four-arm
shape x<->s and x<->t, with no loop at x and no parallel arrows.  Gabriel's
radical-square-zero criterion says that only quivers with Dynkin separated
graph can occur in finite type.  The program proves exactly which optional
arrows survive that test.

The second check records the acyclic affine-D6 occurrence diagram used for
the bare four-arm case.  It verifies its affine Cartan null root, verifies
that every directed occurrence path survives the displayed monomial
quotient, and solves the complete two-sided naturality equations for a
Hom-bifunctor retraction.  Thus the occurrence functor is cleaving.

The final check records the two separated graphs forced by an overlap of two
completed folded carriers.  A common base gives affine D5, while distinct
bases with a common interior vertex give affine A5.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations


VERTICES = ("x", "s", "t")
BASE_ARROWS = {
    ("x", "s"),
    ("s", "x"),
    ("x", "t"),
    ("t", "x"),
}
OPTIONAL_ARROWS = (
    ("s", "s"),
    ("t", "t"),
    ("s", "t"),
    ("t", "s"),
)


def connected_components(adjacency: list[list[int]]) -> list[list[int]]:
    result: list[list[int]] = []
    unseen = {i for i, row in enumerate(adjacency) if any(row)}
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        stack = [root]
        component: list[int] = []
        while stack:
            vertex = stack.pop()
            component.append(vertex)
            for neighbor, edge in enumerate(adjacency[vertex]):
                if edge and neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
        result.append(sorted(component))
    return result


def positive_definite(matrix: list[list[int]]) -> bool:
    """Exact symmetric LDL test without square roots or numeric tolerance."""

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
                lower[row][j] * lower[i][j] * diagonal[j]
                for j in range(i)
            )
            lower[row][i] = numerator / pivot
    return True


def separated_adjacency(arrows: set[tuple[str, str]]) -> list[list[int]]:
    size = len(VERTICES)
    adjacency = [[0 for _ in range(2 * size)] for _ in range(2 * size)]
    for source, target in arrows:
        left = VERTICES.index(source)
        right = size + VERTICES.index(target)
        adjacency[left][right] = adjacency[right][left] = 1
    return adjacency


def dynkin_separated_graph(arrows: set[tuple[str, str]]) -> bool:
    adjacency = separated_adjacency(arrows)
    for component in connected_components(adjacency):
        restricted = [[adjacency[i][j] for j in component] for i in component]
        edge_count = sum(sum(row) for row in restricted) // 2
        if edge_count != len(component) - 1:
            return False
        cartan = [
            [2 * int(i == j) - restricted[i][j] for j in range(len(component))]
            for i in range(len(component))
        ]
        if not positive_definite(cartan):
            return False
    return True


def enumerate_three_point_survivors() -> list[frozenset[tuple[str, str]]]:
    survivors: list[frozenset[tuple[str, str]]] = []
    for length in range(len(OPTIONAL_ARROWS) + 1):
        for chosen in combinations(OPTIONAL_ARROWS, length):
            arrows = BASE_ARROWS | set(chosen)
            if dynkin_separated_graph(arrows):
                survivors.append(frozenset(chosen))
    expected = {
        frozenset(),
        frozenset({("s", "s")}),
        frozenset({("t", "t")}),
        frozenset({("s", "t")}),
        frozenset({("t", "s")}),
    }
    assert set(survivors) == expected
    return survivors


FIGURE23_VERTICES = (
    "x_top",
    "t_middle",
    "x_bottom",
    "s_top",
    "t_top",
    "s_bottom",
    "t_bottom",
)
FIGURE23_ARROWS = (
    ("t_top", "x_top", "mu"),
    ("x_top", "s_top", "lambda"),
    ("x_top", "t_middle", "beta"),
    ("t_middle", "x_bottom", "mu"),
    ("s_bottom", "x_bottom", "alpha"),
    ("x_bottom", "t_bottom", "beta"),
)
FIGURE23_NULL_ROOT = {
    "x_top": 2,
    "t_middle": 2,
    "x_bottom": 2,
    "s_top": 1,
    "t_top": 1,
    "s_bottom": 1,
    "t_bottom": 1,
}
TARGET_ARROWS = {
    "alpha": ("s", "x"),
    "lambda": ("x", "s"),
    "beta": ("x", "t"),
    "mu": ("t", "x"),
}
TARGET_FORBIDDEN = {
    ("beta", "mu", "beta", "mu"),
    ("lambda", "alpha"),
    ("alpha", "lambda"),
    ("alpha", "beta", "mu", "lambda"),
}


def figure23_adjacency() -> list[list[int]]:
    size = len(FIGURE23_VERTICES)
    adjacency = [[0 for _ in range(size)] for _ in range(size)]
    for source, target, _ in FIGURE23_ARROWS:
        i = FIGURE23_VERTICES.index(source)
        j = FIGURE23_VERTICES.index(target)
        adjacency[i][j] = adjacency[j][i] = 1
    return adjacency


def directed_path_words() -> set[tuple[str, ...]]:
    outgoing: dict[str, list[tuple[str, str]]] = {
        vertex: [] for vertex in FIGURE23_VERTICES
    }
    for source, target, label in FIGURE23_ARROWS:
        outgoing[source].append((target, label))
    words: set[tuple[str, ...]] = set()

    def extend(vertex: str, word: tuple[str, ...]) -> None:
        for target, label in outgoing[vertex]:
            longer = word + (label,)
            words.add(longer)
            extend(target, longer)

    for vertex in FIGURE23_VERTICES:
        extend(vertex, ())
    return words


def contains_subword(word: tuple[str, ...], forbidden: tuple[str, ...]) -> bool:
    return any(
        word[index : index + len(forbidden)] == forbidden
        for index in range(len(word) - len(forbidden) + 1)
    )


def target_path_basis() -> dict[tuple[str, str], set[tuple[str, ...]]]:
    result = {(source, target): set() for source in VERTICES for target in VERTICES}
    for vertex in VERTICES:
        result[vertex, vertex].add(())

    outgoing: dict[str, list[tuple[str, str]]] = {vertex: [] for vertex in VERTICES}
    for label, (source, target) in TARGET_ARROWS.items():
        outgoing[source].append((target, label))

    def extend(start: str, end: str, word: tuple[str, ...]) -> None:
        for target, label in outgoing[end]:
            longer = word + (label,)
            if any(contains_subword(longer, relation) for relation in TARGET_FORBIDDEN):
                continue
            slot = result[start, target]
            if longer in slot:
                raise AssertionError("the monomial target unexpectedly has an infinite path cycle")
            slot.add(longer)
            extend(start, target, longer)

    for vertex in VERTICES:
        extend(vertex, vertex, ())
    return result


def occurrence_labels() -> dict[str, str]:
    return {vertex: vertex.split("_", 1)[0] for vertex in FIGURE23_VERTICES}


def source_path_words() -> dict[tuple[str, str], tuple[str, ...]]:
    outgoing: dict[str, list[tuple[str, str]]] = {
        vertex: [] for vertex in FIGURE23_VERTICES
    }
    for source, target, label in FIGURE23_ARROWS:
        outgoing[source].append((target, label))
    result = {(vertex, vertex): () for vertex in FIGURE23_VERTICES}

    def extend(start: str, end: str, word: tuple[str, ...]) -> None:
        for target, label in outgoing[end]:
            key = (start, target)
            assert key not in result
            result[key] = word + (label,)
            extend(start, target, result[key])

    for vertex in FIGURE23_VERTICES:
        extend(vertex, vertex, ())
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


def concatenate_target(
    first: tuple[str, ...], second: tuple[str, ...]
) -> tuple[str, ...] | None:
    word = first + second
    if any(contains_subword(word, relation) for relation in TARGET_FORBIDDEN):
        return None
    return word


def verify_figure23_cleaving() -> dict[tuple[str, str, tuple[str, ...]], int]:
    """Solve the exact left/right Hom-retraction naturality equations."""

    target_basis = target_path_basis()
    source_paths = source_path_words()
    labels = occurrence_labels()
    equations = EqualityClasses()

    def variable(source: str, target: str, word: tuple[str, ...]):
        if (source, target) not in source_paths:
            return None
        key = (source, target, word)
        equations.add(key)
        return key

    for source, target in source_paths:
        for word in target_basis[labels[source], labels[target]]:
            variable(source, target, word)

    # The retraction is the identity on every source path image.
    for (source, target), word in source_paths.items():
        key = variable(source, target, word)
        assert key is not None
        equations.assign(key, 1)

    # Naturality under precomposition by every source arrow.
    for outer_source, inner_source, arrow_word in FIGURE23_ARROWS:
        arrow = (arrow_word,)
        for target in FIGURE23_VERTICES:
            for word in target_basis[labels[inner_source], labels[target]]:
                right = variable(inner_source, target, word)
                composite = concatenate_target(arrow, word)
                left = None if composite is None else variable(outer_source, target, composite)
                if left is None and right is not None:
                    equations.assign(right, 0)
                elif left is not None and right is None:
                    equations.assign(left, 0)
                elif left is not None and right is not None:
                    equations.equate(left, right)

    # Naturality under postcomposition by every source arrow.
    for inner_target, outer_target, arrow_word in FIGURE23_ARROWS:
        arrow = (arrow_word,)
        for source in FIGURE23_VERTICES:
            for word in target_basis[labels[source], labels[inner_target]]:
                left = variable(source, inner_target, word)
                composite = concatenate_target(word, arrow)
                right = None if composite is None else variable(source, outer_target, composite)
                if left is None and right is not None:
                    equations.assign(right, 0)
                elif left is not None and right is None:
                    equations.assign(left, 0)
                elif left is not None and right is not None:
                    equations.equate(left, right)

    solution = {
        key: equations.get(key)
        for key in equations.parent
        if isinstance(key, tuple) and len(key) == 3
    }
    for (source, target), word in source_paths.items():
        assert solution[source, target, word] == 1
    return solution


def verify_figure23() -> set[tuple[str, ...]]:
    adjacency = figure23_adjacency()
    components = connected_components(adjacency)
    assert len(components) == 1
    assert sum(sum(row) for row in adjacency) // 2 == len(FIGURE23_VERTICES) - 1

    root = [FIGURE23_NULL_ROOT[vertex] for vertex in FIGURE23_VERTICES]
    cartan = [
        [2 * int(i == j) - adjacency[i][j] for j in range(len(adjacency))]
        for i in range(len(adjacency))
    ]
    assert [sum(row[j] * root[j] for j in range(len(root))) for row in cartan] == [
        0
    ] * len(root)
    for removed in range(len(cartan)):
        principal = [
            [entry for j, entry in enumerate(row) if j != removed]
            for i, row in enumerate(cartan)
            if i != removed
        ]
        assert positive_definite(principal)

    words = directed_path_words()
    assert all(
        not contains_subword(word, relation)
        for word in words
        for relation in TARGET_FORBIDDEN
    )
    return words


FOLDED_OVERLAP_ARROWS = {
    "common_base": {
        ("x", "x"),
        ("x", "s"),
        ("s", "x"),
        ("x", "t"),
        ("t", "x"),
    },
    "distinct_bases": {
        ("x", "x"),
        ("t", "t"),
        ("x", "s"),
        ("s", "x"),
        ("s", "t"),
        ("t", "s"),
    },
}
FOLDED_OVERLAP_ROOTS = {
    "common_base": (2, 1, 1, 2, 1, 1),
    "distinct_bases": (1, 1, 1, 1, 1, 1),
}


def verify_folded_overlap_graphs() -> None:
    for name, arrows in FOLDED_OVERLAP_ARROWS.items():
        adjacency = separated_adjacency(arrows)
        components = connected_components(adjacency)
        assert len(components) == 1
        component = components[0]
        cartan = [
            [
                2 * int(i == j) - adjacency[component[i]][component[j]]
                for j in range(len(component))
            ]
            for i in range(len(component))
        ]
        root = FOLDED_OVERLAP_ROOTS[name]
        assert [
            sum(cartan[i][j] * root[j] for j in range(len(root)))
            for i in range(len(root))
        ] == [0] * len(root)
        for removed in range(len(cartan)):
            principal = [
                [entry for j, entry in enumerate(row) if j != removed]
                for i, row in enumerate(cartan)
                if i != removed
            ]
            assert positive_definite(principal)


def main() -> None:
    survivors = enumerate_three_point_survivors()
    words = verify_figure23()
    retraction = verify_figure23_cleaving()
    verify_folded_overlap_graphs()
    print("three-point survivors:")
    for survivor in sorted(survivors, key=lambda item: (len(item), sorted(item))):
        print(" ", sorted(survivor))
    print("figure-23 occurrence graph: affine D6, null root (2,2,2,1,1,1,1)")
    print(
        "figure-23 Hom retraction:",
        sum(retraction.values()),
        "selected target-path coefficients out of",
        len(retraction),
    )
    print("figure-23 nonempty directed path words:")
    for word in sorted(words, key=lambda item: (len(item), item)):
        print(" ", " ".join(word))
    print("folded-overlap separated graphs:")
    print("  common base: affine D5, null root (2,1,1,2,1,1)")
    print("  distinct bases: affine A5, null root (1,1,1,1,1,1)")


if __name__ == "__main__":
    main()
