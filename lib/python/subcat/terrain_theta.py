"""Ordered terrain theta templates and their bridge-decoration languages."""

from __future__ import annotations

from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb
from typing import Iterable

import sympy as sp


Edge = tuple[int, int]
PathWord = tuple[int, ...]
PathTriple = tuple[PathWord, PathWord, PathWord]
Graph = frozenset[Edge]
Words = tuple[tuple[int, ...], ...]


def graph_from_paths(vertex_count: int, paths: PathTriple) -> Graph | None:
    edges: set[Edge] = set()
    for path in paths:
        if len(path) != len(set(path)):
            return None
        for first, second in zip(path, path[1:]):
            if first == second:
                return None
            edges.add(tuple(sorted((first, second))))
    degrees = [0] * vertex_count
    for first, second in edges:
        degrees[first] += 1
        degrees[second] += 1
    if (
        len(edges) != vertex_count + 1
        or sorted(degrees) != [2] * (vertex_count - 2) + [3, 3]
    ):
        return None
    return frozenset(edges)


def branch_vertices(vertex_count: int, graph: Graph) -> tuple[int, int]:
    degrees = [0] * vertex_count
    for first, second in graph:
        degrees[first] += 1
        degrees[second] += 1
    branch = tuple(
        vertex for vertex, degree in enumerate(degrees) if degree == 3
    )
    if len(branch) != 2:
        raise ValueError("a theta graph must have exactly two branch vertices")
    return branch  # type: ignore[return-value]


def reflect_paths(vertex_count: int, paths: PathTriple) -> PathTriple:
    maximum = vertex_count - 1
    return tuple(  # type: ignore[return-value]
        tuple(maximum - vertex for vertex in path) for path in paths
    )


def one_cycle_templates(
    vertex_count: int, source: int, target: int
) -> list[PathTriple]:
    maximum = vertex_count - 1
    if 0 < source < target < maximum:
        if target == source + 1:
            return []
        direct = (source, target)
        middle = {
            tuple([source] + list(range(source + 1, target)) + [target]),
            tuple([source] + list(range(target - 1, source, -1)) + [target]),
        }
        exterior = {
            tuple(
                [source]
                + list(range(source - 1, -1, -1))
                + list(range(maximum, target, -1))
                + [target]
            ),
            tuple(
                [source]
                + list(range(source - 1, 0, -1))
                + [maximum, 0]
                + list(range(maximum - 1, target, -1))
                + [target]
            ),
        }
        return [
            (direct, middle_path, exterior_path)
            for middle_path in middle
            for exterior_path in exterior
        ]

    if source == 0 and target < maximum:
        direct = (0, target)
        middle_up = tuple(range(0, target + 1))
        middle_down = tuple(
            [0] + list(range(target - 1, 0, -1)) + [target]
        )
        right_full = tuple(
            [0] + list(range(maximum, target, -1)) + [target]
        )
        right_without_maximum = tuple(
            [0] + list(range(maximum - 1, target, -1)) + [target]
        )
        maximum_single = (0, maximum, target)
        maximum_middle = tuple(
            [0, maximum] + list(range(1, target)) + [target]
        )
        right_low = tuple(
            [0] + list(range(maximum - 2, target, -1)) + [target]
        )
        penultimate_single = (0, maximum - 1, target)
        return [
            (direct, middle_up, right_full),
            (direct, middle_down, right_full),
            (middle_up, right_without_maximum, maximum_single),
            (direct, right_without_maximum, maximum_middle),
            (right_low, penultimate_single, maximum_middle),
        ]

    if source > 0 and target == maximum:
        reflected = one_cycle_templates(
            vertex_count, 0, maximum - source
        )
        return [reflect_paths(vertex_count, paths) for paths in reflected]

    if (source, target) != (0, maximum):
        raise ValueError("branch vertices must satisfy source < target")
    direct = (0, maximum)
    cross = (0, maximum - 1, 1, maximum)
    middle_up = tuple(
        [0] + list(range(2, maximum - 1)) + [maximum]
    )
    middle_down = tuple(
        [0] + list(range(maximum - 2, 1, -1)) + [maximum]
    )
    return [(direct, cross, middle_up), (direct, cross, middle_down)]


def three_cycle_templates(
    vertex_count: int, source: int, target: int
) -> list[PathTriple]:
    maximum = vertex_count - 1
    if (source, target) == (1, maximum):
        reflected = three_cycle_templates(vertex_count, 0, maximum - 1)
        return [reflect_paths(vertex_count, paths) for paths in reflected]
    if (source, target) == (0, maximum - 1):
        direct = (0, target)
        result = []
        for start in range(2, maximum - 1):
            increasing = tuple([0] + list(range(start, target + 1)))
            complement = tuple(
                [0, maximum] + list(range(1, start)) + [target]
            )
            result.append((direct, increasing, complement))
        for start in range(2, maximum - 2):
            decreasing = tuple(
                [0]
                + list(range(target - 1, start - 1, -1))
                + [target]
            )
            complement = tuple(
                [0, maximum] + list(range(1, start)) + [target]
            )
            result.append((direct, decreasing, complement))
        return result
    if (source, target) != (0, maximum):
        return []

    direct = (0, maximum)
    result = []
    for cut in range(1, maximum - 1):
        left = tuple(range(1, cut + 1))
        right = tuple(range(cut + 1, maximum))
        for left_order in {left, tuple(reversed(left))}:
            for right_order in {right, tuple(reversed(right))}:
                result.append(
                    (
                        direct,
                        (0,) + left_order + (maximum,),
                        (0,) + right_order + (maximum,),
                    )
                )
    return result


def template_graphs(
    vertex_count: int,
    source: int,
    target: int,
    cycles: int = 1,
) -> set[Graph]:
    templates = (
        one_cycle_templates(vertex_count, source, target)
        if cycles == 1
        else three_cycle_templates(vertex_count, source, target)
    )
    return {
        graph
        for paths in templates
        if (graph := graph_from_paths(vertex_count, paths)) is not None
    }


def one_cycle_cores(vertex_count: int) -> list[Graph]:
    result: set[Graph] = set()
    for source, target in combinations(range(vertex_count), 2):
        result |= template_graphs(vertex_count, source, target, 1)
    return sorted(result)


def one_cycle_theta_core_count(vertex_count: int) -> int:
    """Count one-cycle terrain theta cores on an ordered vertex set."""

    if vertex_count < 4:
        return 0
    if vertex_count == 4:
        return 4
    if vertex_count == 5:
        return 17
    return 2 * vertex_count**2 - 6 * vertex_count - 2


def core_category(graph: Graph, vertex_count: int) -> str:
    source, target = branch_vertices(vertex_count, graph)
    maximum = vertex_count - 1
    middle = target - source - 1
    if source > 0 and target < maximum:
        return (
            "interior-middle-1"
            if middle == 1
            else "interior-middle-ge-2"
        )
    if source == 0 and target == maximum:
        return "both-boundary"
    exterior = maximum - target if source == 0 else source
    if middle == 0:
        return "one-boundary-middle-0"
    if middle == 1:
        return "one-boundary-middle-1"
    if exterior == 1:
        return "one-boundary-long-exterior-1"
    if exterior == 2:
        return "one-boundary-long-exterior-2"
    return "one-boundary-long-exterior-ge-3"


def crossing_outer_edge(first: Edge, second: Edge) -> Edge | None:
    a, c = first
    b, d = second
    if a < b < c < d:
        return (a, d)
    if b < a < d < c:
        return (b, c)
    return None


def is_terrain(edges: Iterable[Edge]) -> bool:
    chosen = set(edges)
    rows = sorted(chosen)
    return all(
        forced is None or forced in chosen
        for index, first in enumerate(rows)
        for second in rows[index + 1 :]
        for forced in [crossing_outer_edge(first, second)]
    )


def theta_insertion_slot_visible(
    core: Graph, vertex: int, gap: int, root_count: int
) -> bool:
    """Test whether another theta core can be nested at ``(vertex, gap)``."""

    if not 0 <= vertex < root_count:
        raise ValueError("vertex must index a core root")
    if not 0 <= gap < root_count - 1:
        raise ValueError("gap must lie between consecutive core roots")
    if vertex <= gap:
        return all(
            not (left < vertex < right <= gap)
            and (
                not (vertex < left <= gap < right)
                or (vertex, right) in core
            )
            for left, right in core
        )
    return all(
        not (gap < left < vertex < right)
        and (
            not (left <= gap < right < vertex)
            or (left, vertex) in core
        )
        for left, right in core
    )


def theta_insertion_slot_census(root_count: int) -> int:
    """Count visible insertion slots directly over all theta cores."""

    return sum(
        theta_insertion_slot_visible(core, vertex, gap, root_count)
        for core in one_cycle_cores(root_count)
        for vertex in range(root_count)
        for gap in range(root_count - 1)
    )


def theta_insertion_slot_count(root_count: int) -> int:
    """Closed count of visible insertion slots over all theta cores."""

    if root_count < 4:
        return 0
    if root_count == 4:
        return 40
    if root_count == 5:
        return 220
    return (
        4 * root_count**3
        - 4 * root_count**2
        - 40 * root_count
        + 36
    )


def primitive_two_theta_core_count(vertex_count: int) -> int:
    """Count primitive genus-two cores with exactly two theta blocks."""

    return sum(
        theta_insertion_slot_count(outer_size)
        * one_cycle_theta_core_count(vertex_count + 1 - outer_size)
        for outer_size in range(4, vertex_count - 2)
    )


def atomic_core(words: Words, core: Graph) -> set[Edge]:
    root_count = len(words) + 1
    roots = []
    colors = []
    for color, word in enumerate(words):
        roots.append(len(colors))
        colors.append(color)
        colors.extend(word)
    roots.append(len(colors))
    colors.append(root_count - 1)
    edges = {
        tuple(sorted((roots[first], roots[second]))) for first, second in core
    }
    for gap, word in enumerate(words):
        start = roots[gap] + 1
        end = roots[gap + 1]
        cursor = start
        while cursor < end:
            color = colors[cursor]
            run_end = cursor + 1
            while run_end < end and colors[run_end] == color:
                run_end += 1
            for vertex in range(cursor, run_end - 1):
                edges.add((vertex, vertex + 1))
            root = roots[color]
            attachment = cursor if root < cursor else run_end - 1
            edges.add(tuple(sorted((root, attachment))))
            cursor = run_end
    return edges


def _singleton(root_count: int, gap: int, color: int) -> Words:
    words = [()] * (root_count - 1)
    words[gap] = (color,)
    return tuple(words)


def _pair(
    root_count: int,
    first_gap: int,
    first_color: int,
    second_gap: int,
    second_color: int,
) -> Words:
    words = [()] * (root_count - 1)
    if first_gap == second_gap:
        words[first_gap] = (first_color, second_color)
    else:
        if first_gap >= second_gap:
            raise ValueError("cross-gap pairs must be in ambient order")
        words[first_gap] = (first_color,)
        words[second_gap] = (second_color,)
    return tuple(words)


def word_restrictions(core: Graph, root_count: int):
    allowed: list[frozenset[int]] = []
    forbidden_pairs: list[frozenset[tuple[int, int]]] = []
    cross_gap: list[tuple[int, int, int, int]] = []
    for gap in range(root_count - 1):
        allowed.append(
            frozenset(
                color
                for color in range(root_count)
                if is_terrain(
                    atomic_core(_singleton(root_count, gap, color), core)
                )
            )
        )
    for first_gap in range(root_count - 1):
        local = set()
        for first_color in allowed[first_gap]:
            for second_color in allowed[first_gap]:
                if not is_terrain(
                    atomic_core(
                        _pair(
                            root_count,
                            first_gap,
                            first_color,
                            first_gap,
                            second_color,
                        ),
                        core,
                    )
                ):
                    local.add((first_color, second_color))
        forbidden_pairs.append(frozenset(local))
        for second_gap in range(first_gap + 1, root_count - 1):
            for first_color in allowed[first_gap]:
                for second_color in allowed[second_gap]:
                    if not is_terrain(
                        atomic_core(
                            _pair(
                                root_count,
                                first_gap,
                                first_color,
                                second_gap,
                                second_color,
                            ),
                            core,
                        )
                    ):
                        cross_gap.append(
                            (
                                first_gap,
                                first_color,
                                second_gap,
                                second_color,
                            )
                        )
    return tuple(allowed), tuple(forbidden_pairs), tuple(cross_gap)


def gap_language_series(
    allowed: Iterable[int],
    forbidden: Iterable[tuple[int, int]],
    variable: sp.Symbol,
) -> sp.Expr:
    letters = tuple(sorted(allowed))
    relation = frozenset(forbidden)
    outgoing = {
        letter: frozenset(
            second for first, second in relation if first == letter
        )
        for letter in letters
    }

    @lru_cache(None)
    def visit(banned: frozenset[int]) -> sp.Expr:
        stay = 0
        advancing: Counter[frozenset[int]] = Counter()
        for letter in letters:
            if letter in banned:
                continue
            next_banned = banned | outgoing[letter]
            if next_banned == banned:
                stay += 1
            else:
                advancing[next_banned] += 1
        numerator = 1 + variable * sum(
            multiplicity * visit(next_banned)
            for next_banned, multiplicity in advancing.items()
        )
        return sp.cancel(numerator / (1 - stay * variable))

    return sp.factor(visit(frozenset()))


def core_decoration_series(
    core: Graph, root_count: int, variable: sp.Symbol
) -> sp.Expr:
    allowed, forbidden_pairs, cross_gap = word_restrictions(core, root_count)
    gap_series = [
        gap_language_series(gap_allowed, gap_pairs, variable)
        for gap_allowed, gap_pairs in zip(allowed, forbidden_pairs)
    ]
    result = sp.prod(gap_series)
    if len(cross_gap) > 1:
        raise ValueError("theta templates should have at most one cross-gap pair")
    if cross_gap:
        first_gap, first_color, second_gap, second_color = cross_gap[0]
        first_avoid = gap_language_series(
            allowed[first_gap] - {first_color},
            forbidden_pairs[first_gap],
            variable,
        )
        second_avoid = gap_language_series(
            allowed[second_gap] - {second_color},
            forbidden_pairs[second_gap],
            variable,
        )
        first_contain = gap_series[first_gap] - first_avoid
        second_contain = gap_series[second_gap] - second_avoid
        result *= 1 - first_contain * second_contain / (
            gap_series[first_gap] * gap_series[second_gap]
        )
    return sp.factor(result)


def normalized_core_weight(
    core: Graph, root_count: int, variable: sp.Symbol
) -> sp.Expr:
    return sp.factor(
        core_decoration_series(core, root_count, variable)
        * (1 - variable) ** 2
        * (1 - 2 * variable) ** (root_count + 3)
    )


def expected_normalized_weights(
    root_count: int, variable: sp.Symbol
) -> Counter[sp.Expr]:
    if root_count < 7:
        raise ValueError("the stable table starts at seven core vertices")
    a = 1 - variable
    p = 1 - 2 * variable
    h = a**2 + variable**2
    return Counter(
        {
            sp.factor(a * p): 2,
            sp.factor(a * p * h): 2,
            sp.factor(a**2): 1 + (root_count - 6) * (root_count - 5) // 2,
            sp.factor(a**2 * h): root_count - 3,
            sp.factor(a**3 * p): 2 * (root_count - 5),
            sp.factor(a**4): (root_count - 4) * (root_count - 3),
            sp.factor(a**6): root_count * (root_count - 3) // 2,
            sp.factor(p * h): 2,
            sp.factor(a**2 * p): 2 * (root_count - 6),
            sp.factor(a**2 * p * h): 2,
            sp.factor(a**4 * p): 2 * (root_count - 4),
            sp.factor(h): root_count - 5,
        }
    )


def normalized_weight_census(
    root_count: int, variable: sp.Symbol
) -> Counter[sp.Expr]:
    return Counter(
        normalized_core_weight(core, root_count, variable)
        for core in one_cycle_cores(root_count)
    )


def stable_aggregate_numerator(
    root_count: int | sp.Expr, variable: sp.Symbol
) -> sp.Expr:
    n = root_count
    b = variable
    return sp.expand(
        n * (n - 3) * b**6 / 2
        + (-3 * n**2 + 5 * n + 8) * b**5
        + (17 * n**2 - 11 * n - 100) * b**4 / 2
        + (-14 * n**2 + 2 * n + 124) * b**3
        + (14 * n**2 - 5 * n - 139) * b**2
        + (-8 * n**2 + 12 * n + 52) * b
        + 2 * n**2
        - 6 * n
        - 2
    )


_INITIAL_REDUCED_SCHEMES = (4, 1, 6, 8, 8, 7)


def genus_one_reduced_scheme_count(size: int) -> int:
    """Coefficient of the positive reduced theta-scheme series."""

    if size < 0:
        return 0
    if size < len(_INITIAL_REDUCED_SCHEMES):
        return _INITIAL_REDUCED_SCHEMES[size]
    return 6 + comb(size - 6, 2) + comb(size - 5, 3)


def genus_one_slot_count(size: int) -> int:
    """Place tokens in two plain, three binary, and one 4-coloured word slots."""

    if size < 0:
        return 0
    numerator = (
        128 * 4**size
        - (18 * size**2 + 54 * size + 144) * 2**size
        + 3 * size
        + 25
    )
    if numerator % 9:
        raise ArithmeticError("the closed slot formula must be integral")
    return numerator // 9


def primitive_genus_one_slot_count(size: int) -> int:
    """Place tokens in three binary and one 4-coloured primitive slots."""

    if size < 0:
        return 0
    numerator = 16 * 4**size - (size**2 + 7 * size + 14) * 2**size
    if numerator % 2:
        raise ArithmeticError("the closed primitive-slot formula must be integral")
    return numerator // 2


def outer_tree_tuple_count(edge_size: int, piece_count: int) -> int:
    """Count ordered tuples of outer terrain trees by total edge size."""

    if piece_count == 0:
        return int(edge_size == 0)
    if not 1 <= piece_count <= edge_size:
        return 0
    return (
        piece_count
        * 2 ** (edge_size - piece_count)
        * comb(2 * edge_size - piece_count - 1, edge_size - piece_count)
        // edge_size
    )


def genus_one_dcycle_count(half_size: int) -> int:
    """Return the genus-one coefficient [t]J_n(t) for n=half_size."""

    if half_size < 4:
        return 0
    edge_size = half_size - 1
    return sum(
        genus_one_reduced_scheme_count(scheme_size)
        * genus_one_slot_count(slot_size)
        * outer_tree_tuple_count(
            edge_size, scheme_size + slot_size + 3
        )
        for scheme_size in range(edge_size - 2)
        for slot_size in range(edge_size - scheme_size - 2)
    )


def primitive_genus_one_dcycle_count(half_size: int) -> int:
    """Count genus-one D-cycle terrain graphs containing their outer edge."""

    if half_size < 4:
        return 0
    edge_size = half_size - 1
    return sum(
        genus_one_reduced_scheme_count(scheme_size)
        * primitive_genus_one_slot_count(slot_size)
        * outer_tree_tuple_count(
            edge_size, scheme_size + slot_size + 3
        )
        for scheme_size in range(edge_size - 2)
        for slot_size in range(edge_size - scheme_size - 2)
    )
