"""Integral normal-form and cleaving-occurrence verification.

Products and path words are written left-to-right.  The routines here do not
decide representation type of a target algebra.  They verify the finite
coefficient calculations that recur when an occurrence functor from an affine
source is shown to split on the two-sided Hom bifunctor.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from math import gcd, lcm
from typing import Callable


Word = tuple[str, ...]
Normalizer = Callable[[Word], Word | None]
FactorCondition = tuple[str, tuple[str, ...], str]


class EqualityClasses:
    """Union-find solver for coefficient equations ``x=y`` and ``x=0/1``."""

    def __init__(self) -> None:
        self.parent: dict[object, object] = {}
        self.value: dict[object, int] = {}

    def add(self, item: object) -> object:
        self.parent.setdefault(item, item)
        return item

    def find(self, item: object) -> object:
        parent = self.parent[item]
        if parent != item:
            self.parent[item] = self.find(parent)
        return self.parent[item]

    def equate(self, first: object, second: object) -> None:
        left, right = self.find(first), self.find(second)
        if left == right:
            return
        left_value, right_value = self.value.get(left), self.value.get(right)
        if left_value is not None and right_value is not None:
            assert left_value == right_value
        self.parent[right] = left
        if left_value is None and right_value is not None:
            self.value[left] = right_value
        self.value.pop(right, None)

    def assign(self, item: object, value: int) -> None:
        root = self.find(item)
        old = self.value.get(root)
        if old is not None:
            assert old == value
        self.value[root] = value


def contains(word: Word, subword: Word) -> bool:
    return any(
        word[index : index + len(subword)] == subword
        for index in range(len(word) - len(subword) + 1)
    )


def completed_normalizer(
    zero_words: tuple[Word, ...],
    rewrites: tuple[tuple[Word, Word], ...] = (),
) -> Normalizer:
    """Return a terminating monic rewrite system supplied by the caller.

    Termination and confluence are properties of the concrete system.  The
    finite-basis traversal and expected dimension used by each certificate
    catch the small systems occurring in this campaign.
    """

    def normalize(word: Word) -> Word | None:
        current = word
        while True:
            if any(contains(current, relation) for relation in zero_words):
                return None
            for left, right in rewrites:
                for index in range(len(current) - len(left) + 1):
                    if current[index : index + len(left)] == left:
                        current = (
                            current[:index] + right + current[index + len(left) :]
                        )
                        break
                else:
                    continue
                break
            else:
                return current

    return normalize


def target_basis(
    objects: tuple[str, ...],
    arrows: dict[str, tuple[str, str]],
    normalize: Normalizer,
    expected_dimension: int,
    *,
    maximum_normal_length: int = 12,
) -> dict[tuple[str, str], tuple[Word, ...]]:
    """Enumerate all normal target paths and check the asserted dimension."""

    result: dict[tuple[str, str], set[Word]] = defaultdict(set)
    frontier: list[tuple[str, str, Word]] = []
    for obj in objects:
        result[obj, obj].add(())
        frontier.append((obj, obj, ()))
    while frontier:
        start, end, word = frontier.pop()
        for label, (source, target) in arrows.items():
            if source != end:
                continue
            normal = normalize(word + (label,))
            if normal is not None and normal not in result[start, target]:
                assert len(normal) <= maximum_normal_length, normal
                result[start, target].add(normal)
                frontier.append((start, target, normal))
    assert sum(map(len, result.values())) == expected_dimension
    return {
        slot: tuple(sorted(words, key=lambda item: (len(item), item)))
        for slot, words in result.items()
    }


def source_basis(
    vertices: tuple[str, ...],
    arrows: tuple[tuple[str, str, Word], ...],
    normalize: Normalizer,
) -> dict[tuple[str, str], set[Word]]:
    """Enumerate source paths after applying their target-word relations."""

    outgoing: dict[str, list[tuple[str, Word]]] = defaultdict(list)
    for source, target, word in arrows:
        outgoing[source].append((target, word))
    result: dict[tuple[str, str], set[Word]] = defaultdict(set)
    frontier: list[tuple[str, str, Word]] = []
    for vertex in vertices:
        result[vertex, vertex].add(())
        frontier.append((vertex, vertex, ()))
    while frontier:
        start, end, word = frontier.pop()
        for target, arrow_word in outgoing[end]:
            normal = normalize(word + arrow_word)
            if normal is not None and normal not in result[start, target]:
                result[start, target].add(normal)
                frontier.append((start, target, normal))
    return result


def verify_hom_retraction(
    vertices: tuple[str, ...],
    labels: dict[str, str],
    arrows: tuple[tuple[str, str, Word], ...],
    basis: dict[tuple[str, str], tuple[Word, ...]],
    normalize: Normalizer,
    expected_source_dimension: int,
) -> int:
    """Solve all left/right naturality equations for a coefficient retraction."""

    source = source_basis(vertices, arrows, normalize)
    assert sum(map(len, source.values())) == expected_source_dimension
    assert all(len(words) <= 1 for words in source.values())
    equations = EqualityClasses()

    def variable(source_vertex: str, target_vertex: str, word: Word):
        if not source.get((source_vertex, target_vertex)):
            return None
        if word not in basis.get((labels[source_vertex], labels[target_vertex]), ()):
            return None
        return equations.add((source_vertex, target_vertex, word))

    for source_vertex, target_vertex in source:
        for word in basis.get((labels[source_vertex], labels[target_vertex]), ()):
            variable(source_vertex, target_vertex, word)
    for (source_vertex, target_vertex), words in source.items():
        for word in words:
            selected = variable(source_vertex, target_vertex, word)
            assert selected is not None
            equations.assign(selected, 1)

    equation_count = 0
    for outer_source, inner_source, arrow_word in arrows:
        for target_vertex in vertices:
            for word in basis.get((labels[inner_source], labels[target_vertex]), ()):
                right = variable(inner_source, target_vertex, word)
                composite = normalize(arrow_word + word)
                left = (
                    None
                    if composite is None
                    else variable(outer_source, target_vertex, composite)
                )
                equation_count += 1
                if left is None and right is not None:
                    equations.assign(right, 0)
                elif left is not None and right is None:
                    equations.assign(left, 0)
                elif left is not None and right is not None:
                    equations.equate(left, right)

    for inner_target, outer_target, arrow_word in arrows:
        for source_vertex in vertices:
            for word in basis.get((labels[source_vertex], labels[inner_target]), ()):
                left = variable(source_vertex, inner_target, word)
                composite = normalize(word + arrow_word)
                right = (
                    None
                    if composite is None
                    else variable(source_vertex, outer_target, composite)
                )
                equation_count += 1
                if left is None and right is not None:
                    equations.assign(right, 0)
                elif left is not None and right is None:
                    equations.assign(left, 0)
                elif left is not None and right is not None:
                    equations.equate(left, right)
    return equation_count


def verify_bound_hom_retraction(
    vertices: tuple[str, ...],
    labels: dict[str, str],
    arrows: tuple[tuple[str, str, Word], ...],
    basis: dict[tuple[str, str], tuple[Word, ...]],
    normalize: Normalizer,
    expected_source_dimension: int,
) -> int:
    """Verify a Hom-bifunctor retraction for a schurian bound source.

    Unlike :func:`verify_hom_retraction`, this routine allows a composite of
    two source arrows to be zero.  Its variables are the coefficients of a
    prospective projection from each target Hom space onto the (zero- or
    one-dimensional) source Hom space.  The two naturality equations use the
    actual source multiplication, so a target product which is zero imposes
    no condition when the corresponding source product is also zero.

    All supplied target rewrites are monic.  Consequently the resulting
    linear system consists only of equations ``x=y``, ``x=0``, and ``x=1``;
    :class:`EqualityClasses` solves it integrally and hence uniformly in the
    coefficient field.
    """

    source = source_basis(vertices, arrows, normalize)
    assert sum(map(len, source.values())) == expected_source_dimension
    assert all(len(words) <= 1 for words in source.values())
    equations = EqualityClasses()

    def variable(source_vertex: str, target_vertex: str, word: Word):
        if not source.get((source_vertex, target_vertex)):
            return None
        if word not in basis.get((labels[source_vertex], labels[target_vertex]), ()):
            return None
        return equations.add((source_vertex, target_vertex, word))

    for source_vertex, target_vertex in source:
        for word in basis.get((labels[source_vertex], labels[target_vertex]), ()):
            variable(source_vertex, target_vertex, word)
    for (source_vertex, target_vertex), words in source.items():
        for word in words:
            selected = variable(source_vertex, target_vertex, word)
            assert selected is not None
            equations.assign(selected, 1)

    equation_count = 0

    def impose(left, right, source_product_survives: bool) -> None:
        nonlocal equation_count
        equation_count += 1
        if not source_product_survives:
            right = None
        if left is None and right is not None:
            equations.assign(right, 0)
        elif left is not None and right is None:
            equations.assign(left, 0)
        elif left is not None and right is not None:
            equations.equate(left, right)

    for outer_source, inner_source, arrow_word in arrows:
        for target_vertex in vertices:
            source_word = next(
                iter(source.get((inner_source, target_vertex), ())), None
            )
            source_composite = (
                None
                if source_word is None
                else normalize(arrow_word + source_word)
            )
            survives = (
                source_composite is not None
                and source_composite
                in source.get((outer_source, target_vertex), ())
            )
            for word in basis.get(
                (labels[inner_source], labels[target_vertex]), ()
            ):
                composite = normalize(arrow_word + word)
                left = (
                    None
                    if composite is None
                    else variable(outer_source, target_vertex, composite)
                )
                impose(
                    left,
                    variable(inner_source, target_vertex, word),
                    survives,
                )

    for inner_target, outer_target, arrow_word in arrows:
        for source_vertex in vertices:
            source_word = next(
                iter(source.get((source_vertex, inner_target), ())), None
            )
            source_composite = (
                None
                if source_word is None
                else normalize(source_word + arrow_word)
            )
            survives = (
                source_composite is not None
                and source_composite
                in source.get((source_vertex, outer_target), ())
            )
            for word in basis.get(
                (labels[source_vertex], labels[inner_target]), ()
            ):
                composite = normalize(word + arrow_word)
                right = (
                    None
                    if composite is None
                    else variable(source_vertex, outer_target, composite)
                )
                impose(
                    right,
                    variable(source_vertex, inner_target, word),
                    survives,
                )
    return equation_count


def positive_definite(matrix: list[list[int]]) -> bool:
    """Check positive definiteness by exact LDL decomposition."""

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


def nonpositive_tits_vector(matrix: list[list[int]]) -> tuple[int, ...] | None:
    """Return an integral nonzero vector ``v`` with ``v^T C v <= 0``.

    The input is a symmetric integral matrix.  Exact LDL decomposition either
    proves positive definiteness or finds the first nonpositive pivot.  In the
    latter case, solving ``L^T x=e_i`` realizes that pivot as the value of the
    quadratic form.  Clearing denominators gives the promised checkable
    integral certificate.
    """

    size = len(matrix)
    assert all(len(row) == size for row in matrix)
    assert all(matrix[i][j] == matrix[j][i] for i in range(size) for j in range(size))
    lower = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    diagonal = [Fraction(0) for _ in range(size)]
    for i in range(size):
        lower[i][i] = 1
        pivot = Fraction(matrix[i][i]) - sum(
            lower[i][j] * lower[i][j] * diagonal[j] for j in range(i)
        )
        if pivot <= 0:
            rational = [Fraction(0) for _ in range(size)]
            rational[i] = 1
            for row in range(i - 1, -1, -1):
                rational[row] = -sum(
                    lower[column][row] * rational[column]
                    for column in range(row + 1, i + 1)
                )
            denominator = lcm(*(entry.denominator for entry in rational))
            # For a simply-laced Tits matrix, replacing coordinates by their
            # absolute values can only decrease the form.  This makes the
            # certificate a genuine nonnegative dimension vector.
            integral = [abs(int(entry * denominator)) for entry in rational]
            divisor = 0
            for entry in integral:
                divisor = gcd(divisor, abs(entry))
            assert divisor > 0
            integral = [entry // divisor for entry in integral]
            value = sum(
                integral[row] * matrix[row][column] * integral[column]
                for row in range(size)
                for column in range(size)
            )
            assert value <= 0
            return tuple(integral)
        diagonal[i] = pivot
        for row in range(i + 1, size):
            numerator = Fraction(matrix[row][i]) - sum(
                lower[row][j] * lower[i][j] * diagonal[j] for j in range(i)
            )
            lower[row][i] = numerator / pivot
    return None


def verify_affine_tree(
    vertices: tuple[str, ...],
    arrows: tuple[tuple[str, str, Word], ...],
    root: dict[str, int],
) -> None:
    """Check a positive affine null root and every proper principal minor."""

    size = len(vertices)
    adjacency = [[0 for _ in range(size)] for _ in range(size)]
    for source, target, _ in arrows:
        i, j = vertices.index(source), vertices.index(target)
        adjacency[i][j] = adjacency[j][i] = 1
    cartan = [
        [2 * int(i == j) - adjacency[i][j] for j in range(size)]
        for i in range(size)
    ]
    vector = [root[vertex] for vertex in vertices]
    assert [sum(row[j] * vector[j] for j in range(size)) for row in cartan] == [
        0
    ] * size
    for removed in range(size):
        principal = [
            [entry for j, entry in enumerate(row) if j != removed]
            for i, row in enumerate(cartan)
            if i != removed
        ]
        assert positive_definite(principal)


def cleaving_conditions(
    edges: tuple[tuple[str, str, str], ...],
) -> tuple[FactorCondition, ...]:
    """Enumerate all source/sink factorization checks of an acyclic tree."""

    outgoing: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    incoming: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    for edge in edges:
        outgoing[edge[0]].append(edge)
        incoming[edge[1]].append(edge)

    def forward(edge: tuple[str, str, str]) -> list[tuple[str, ...]]:
        tails = outgoing.get(edge[1], [])
        if not tails:
            return [(edge[2],)]
        return [
            (edge[2], *tail)
            for next_edge in tails
            for tail in forward(next_edge)
        ]

    def backward(edge: tuple[str, str, str]) -> list[tuple[str, ...]]:
        heads = incoming.get(edge[0], [])
        if not heads:
            return [(edge[2],)]
        return [
            (*head, edge[2])
            for previous in heads
            for head in backward(previous)
        ]

    result: set[FactorCondition] = set()
    for arms in outgoing.values():
        if len(arms) < 2:
            continue
        for through in arms:
            for start in arms:
                if start != through:
                    for path in forward(start):
                        result.add(("left", path, through[2]))
    for arms in incoming.values():
        if len(arms) < 2:
            continue
        for through in arms:
            for end in arms:
                if end != through:
                    for path in backward(end):
                        result.add(("right", path, through[2]))
    return tuple(sorted(result))
