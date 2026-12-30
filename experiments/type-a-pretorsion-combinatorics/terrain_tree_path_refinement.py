#!/usr/bin/env python3
"""Certify the path-edge refinement of connected terrain trees."""

from __future__ import annotations

import argparse
from collections import Counter
from functools import cache
from datetime import datetime
from heapq import heapify, heappop, heappush
from itertools import combinations, product
import json
from math import comb
from pathlib import Path
import platform
import time


Polynomial = list[int]
Edge = tuple[int, int]
Skeleton = tuple[int, tuple[int, ...], tuple[Edge, ...]]


def polynomial_add(*polynomials: Polynomial) -> Polynomial:
    result = [0] * max(map(len, polynomials), default=1)
    for polynomial in polynomials:
        for degree, coefficient in enumerate(polynomial):
            result[degree] += coefficient
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def polynomial_product(left: Polynomial, right: Polynomial) -> Polynomial:
    result = [0] * (len(left) + len(right) - 1)
    for i, left_coefficient in enumerate(left):
        for j, right_coefficient in enumerate(right):
            result[i + j] += left_coefficient * right_coefficient
    return result


def polynomial_scale(polynomial: Polynomial, scalar: int) -> Polynomial:
    return [scalar * coefficient for coefficient in polynomial]


def series_power_coefficient(
    series: list[Polynomial], power: int, degree: int
) -> Polynomial:
    if degree < 0:
        return [0]
    result = [[1]] + [[0] for _ in range(degree)]
    base = series[: degree + 1]
    for _ in range(power):
        new_result = [[0] for _ in range(degree + 1)]
        for i, left in enumerate(result):
            for j, right in enumerate(base[: degree + 1 - i]):
                new_result[i + j] = polynomial_add(
                    new_result[i + j],
                    polynomial_product(left, right),
                )
        result = new_result
    return result[degree]


def algebraic_rows(maximum_vertex_count: int) -> list[Polynomial]:
    """Expand the proved quartic, with coefficients listed by path-edge count."""
    one_less_v = [-1, 1]
    one_less_v_squared = [1, -2, 1]
    four_less_three_v = [4, -3]
    rows = [[1]]
    for degree in range(1, maximum_vertex_count):
        inner_square = [0]
        for left_degree in range(1, degree):
            inner_square = polynomial_add(
                inner_square,
                polynomial_product(
                    rows[left_degree], rows[degree - left_degree]
                ),
            )
        next_row = polynomial_add(
            inner_square,
            polynomial_product(
                one_less_v_squared,
                series_power_coefficient(rows, 4, degree - 3),
            ),
            polynomial_scale(
                polynomial_product(
                    one_less_v,
                    series_power_coefficient(rows, 3, degree - 2),
                ),
                2,
            ),
            polynomial_product(
                four_less_three_v,
                series_power_coefficient(rows, 2, degree - 1),
            ),
            polynomial_scale(
                polynomial_product(
                    one_less_v_squared,
                    series_power_coefficient(rows, 2, degree - 2),
                ),
                2,
            ),
            polynomial_scale(
                polynomial_product(one_less_v, rows[degree - 1]), 4
            ),
        )
        assert len(next_row) <= degree + 1
        next_row += [0] * (degree + 1 - len(next_row))
        rows.append(next_row)
    return rows


def prufer_tree(code: tuple[int, ...], vertex_count: int) -> tuple[Edge, ...]:
    if vertex_count == 1:
        return ()
    degrees = [1] * vertex_count
    for vertex in code:
        degrees[vertex] += 1
    leaves = [vertex for vertex, degree in enumerate(degrees) if degree == 1]
    heapify(leaves)
    edges = []
    for vertex in code:
        leaf = heappop(leaves)
        edges.append(tuple(sorted((leaf, vertex))))
        degrees[vertex] -= 1
        if degrees[vertex] == 1:
            heappush(leaves, vertex)
    edges.append(tuple(sorted((heappop(leaves), heappop(leaves)))))
    return tuple(edges)


def is_terrain(edges: tuple[Edge, ...], vertex_count: int) -> bool:
    chosen = set(edges)
    return all(
        (a, c) not in chosen or (b, d) not in chosen or (a, d) in chosen
        for a, b, c, d in combinations(range(vertex_count), 4)
    )


def path_defect_skeleton(
    edges: tuple[Edge, ...], vertex_count: int
) -> Skeleton:
    chosen = set(edges)
    missing = {
        index
        for index in range(vertex_count - 1)
        if (index, index + 1) not in chosen
    }
    nonpath = {
        (left, right)
        for left, right in chosen
        if right != left + 1
    }
    active = sorted(
        missing
        | {left for left, _ in nonpath}
        | {right - 1 for _, right in nonpath}
    )
    standard = {label: index for index, label in enumerate(active)}
    return (
        len(active),
        tuple(sorted(standard[label] for label in missing)),
        tuple(
            sorted(
                (standard[left], standard[right - 1])
                for left, right in nonpath
            )
        ),
    )


def direct_row_and_skeletons(
    vertex_count: int,
) -> tuple[Polynomial, Counter[Skeleton]]:
    counts: Counter[int] = Counter()
    skeletons: Counter[Skeleton] = Counter()
    for code in product(range(vertex_count), repeat=max(0, vertex_count - 2)):
        edges = prufer_tree(code, vertex_count)
        if is_terrain(edges, vertex_count):
            path_count = sum(right == left + 1 for left, right in edges)
            counts[path_count] += 1
            skeletons[path_defect_skeleton(edges, vertex_count)] += 1
    return [counts[degree] for degree in range(vertex_count)], skeletons


def is_tree(edges: set[Edge], vertex_count: int) -> bool:
    if len(edges) != vertex_count - 1:
        return False
    adjacency = [[] for _ in range(vertex_count)]
    for left, right in edges:
        adjacency[left].append(right)
        adjacency[right].append(left)
    seen = {0}
    stack = [0]
    while stack:
        vertex = stack.pop()
        for neighbor in adjacency[vertex]:
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)
    return len(seen) == vertex_count


def shift_pairs(pairs: tuple[Edge, ...], amount: int) -> tuple[Edge, ...]:
    return tuple((left + amount, right + amount) for left, right in pairs)


@cache
def ternary_top_skeletons(
    defect: int,
) -> tuple[tuple[tuple[str, ...], tuple[Edge, ...]], ...]:
    if defect == 0:
        return (((), ()),)
    result = []
    for first_defect in range(defect):
        for second_defect in range(defect - first_defect):
            third_defect = defect - 1 - first_defect - second_defect
            for first_word, first_pairs in ternary_top_skeletons(first_defect):
                for second_word, second_pairs in ternary_top_skeletons(
                    second_defect
                ):
                    for third_word, third_pairs in ternary_top_skeletons(
                        third_defect
                    ):
                        second_offset = 2 + len(first_word)
                        right_position = second_offset + len(second_word)
                        third_offset = right_position + 1
                        word = (
                            ("L",)
                            + first_word
                            + ("D",)
                            + second_word
                            + ("R",)
                            + third_word
                        )
                        pairs = tuple(
                            sorted(
                                ((0, right_position),)
                                + shift_pairs(first_pairs, 1)
                                + shift_pairs(second_pairs, second_offset)
                                + shift_pairs(third_pairs, third_offset)
                            )
                        )
                        result.append((word, pairs))
    assert len(result) == len(set(result))
    return tuple(result)


def graph_from_top_skeleton(
    word: tuple[str, ...], pairs: tuple[Edge, ...]
) -> set[Edge]:
    edges = {
        (index, index + 1)
        for index, letter in enumerate(word)
        if letter != "D"
    }
    edges.update((left, right + 1) for left, right in pairs)
    return edges


def perfect_matchings(points: tuple[int, ...]):
    if not points:
        yield ()
        return
    left = points[0]
    for index in range(1, len(points)):
        right = points[index]
        rest = points[1:index] + points[index + 1 :]
        for matching in perfect_matchings(rest):
            yield ((left, right),) + matching


def brute_top_skeletons(
    defect: int,
) -> set[tuple[tuple[str, ...], tuple[Edge, ...]]]:
    support = 3 * defect
    result = set()
    for missing_tuple in combinations(range(support), defect):
        missing = set(missing_tuple)
        endpoints = tuple(index for index in range(support) if index not in missing)
        for pairs in perfect_matchings(endpoints):
            edges = graph_from_top_skeleton(
                tuple(
                    "D"
                    if index in missing
                    else "L"
                    if any(left == index for left, _ in pairs)
                    else "R"
                    for index in range(support)
                ),
                pairs,
            )
            if is_tree(edges, support + 1) and is_terrain(
                tuple(edges), support + 1
            ):
                word = ["D"] * support
                for left, right in pairs:
                    word[left] = "L"
                    word[right] = "R"
                result.add((tuple(word), tuple(sorted(pairs))))
    return result


def ternary_catalan(index: int) -> int:
    return comb(3 * index, index) // (2 * index + 1)


def differences(values: list[int], order: int) -> list[int]:
    result = values
    for _ in range(order):
        result = [right - left for left, right in zip(result, result[1:])]
    return result


def first_path_defect(vertex_count: int) -> int:
    return (vertex_count - 1) * (vertex_count - 2) * (vertex_count + 3) // 6


def second_path_defect(vertex_count: int) -> int:
    return (
        (vertex_count - 3)
        * (vertex_count - 2) ** 2
        * (vertex_count - 1)
        * (vertex_count**2 + 11 * vertex_count + 20)
        // 240
    )


def compute(maximum_direct_n: int, maximum_algebraic_n: int) -> dict:
    assert 2 <= maximum_direct_n <= 9
    assert maximum_direct_n <= maximum_algebraic_n <= 40
    started = time.perf_counter()
    rows = algebraic_rows(maximum_algebraic_n)

    direct_rows = []
    direct_skeleton_rows: dict[int, Counter[Skeleton]] = {}
    for vertex_count in range(1, maximum_direct_n + 1):
        direct, skeletons = direct_row_and_skeletons(vertex_count)
        assert direct == rows[vertex_count - 1]
        direct_rows.append(direct)
        direct_skeleton_rows[vertex_count] = skeletons

    for vertex_count, row in enumerate(rows, start=1):
        first_index = vertex_count - 2
        second_index = vertex_count - 3
        first_actual = row[first_index] if first_index >= 0 else 0
        second_actual = row[second_index] if second_index >= 0 else 0
        assert first_actual == first_path_defect(vertex_count)
        assert second_actual == second_path_defect(vertex_count)

    fixed_path_defects = []
    for defect in range(1, 6):
        values = [
            row[vertex_count - 1 - defect]
            if vertex_count - 1 - defect >= 0
            else 0
            for vertex_count, row in enumerate(rows, start=1)
        ]
        top_differences = differences(values, 3 * defect)
        expected = ternary_catalan(defect)
        assert top_differences
        assert set(top_differences) == {expected}
        fixed_path_defects.append(
            {
                "defect": defect,
                "polynomial_degree": 3 * defect,
                "top_finite_difference": expected,
                "leading_coefficient": {
                    "numerator": 1,
                    "denominator": product_of(
                        range(1, defect + 1)
                    )
                    * product_of(range(1, 2 * defect + 2)),
                },
                "values_by_vertex_count": values,
            }
        )

    maximum_newton_defect = min(10, (maximum_algebraic_n - 1) // 3)
    path_defect_newton_rows = []
    newton_by_defect: dict[int, list[int]] = {}
    for defect in range(maximum_newton_defect + 1):
        values = [
            row[vertex_count - 1 - defect]
            if vertex_count - 1 - defect >= 0
            else 0
            for vertex_count, row in enumerate(rows, start=1)
        ]
        current = values
        newton_coefficients = []
        for _ in range(3 * defect + 1):
            newton_coefficients.append(current[0])
            current = differences(current, 1)
        assert min(newton_coefficients) >= 0
        assert not current or set(current) == {0}
        assert newton_coefficients[-1] == ternary_catalan(defect)
        if defect >= 1:
            assert newton_coefficients[3 * defect - 1] == (
                2 * defect * ternary_catalan(defect)
            )
            assert newton_coefficients[3 * defect - 2] == (
                2
                * (defect - 1)
                * (3 * defect + 1)
                * ternary_catalan(defect)
                // 3
            )
        assert all(
            coefficient == 0
            for coefficient in newton_coefficients[:defect]
        )
        assert newton_coefficients[defect] == rows[defect][0]
        newton_by_defect[defect] = newton_coefficients
        path_defect_newton_rows.append(
            {
                "defect": defect,
                "coefficients_by_active_support": newton_coefficients,
                "top_coefficient": newton_coefficients[-1],
                "bottom_coefficient": newton_coefficients[defect],
            }
        )

    distinct_skeletons = set().union(
        *(counter.keys() for counter in direct_skeleton_rows.values())
    )
    for skeleton in distinct_skeletons:
        support, missing, nonpath = skeleton
        assert len(missing) == len(nonpath)
        for vertex_count in range(support + 1, maximum_direct_n + 1):
            assert direct_skeleton_rows[vertex_count][skeleton] == comb(
                vertex_count - 1, support
            )
    skeleton_counts = Counter(
        (len(missing), support)
        for support, missing, _ in distinct_skeletons
    )
    for (defect, support), count in skeleton_counts.items():
        assert count == newton_by_defect[defect][support]

    ternary_grammar_through = min(8, maximum_newton_defect)
    for defect in range(ternary_grammar_through + 1):
        grammar = ternary_top_skeletons(defect)
        assert len(grammar) == ternary_catalan(defect)
        for word, pairs in grammar:
            edges = graph_from_top_skeleton(word, pairs)
            assert is_tree(edges, len(word) + 1)
            assert is_terrain(tuple(edges), len(word) + 1)
    brute_top_through = min(4, ternary_grammar_through)
    for defect in range(brute_top_through + 1):
        assert brute_top_skeletons(defect) == set(
            ternary_top_skeletons(defect)
        )

    return {
        "schema": "terrain-tree-path-refinement-v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "complete Pruefer enumeration, skeleton compression, and exact quartic coefficient recurrence",
        "python": platform.python_version(),
        "platform": platform.platform(),
        "deterministic": True,
        "scope": {
            "complete_direct_tree_vertex_count": [1, maximum_direct_n],
            "algebraic_vertex_count": [1, maximum_algebraic_n],
            "fixed_path_defect": [1, 5],
            "newton_path_defect": [0, maximum_newton_defect],
            "direct_skeleton_vertex_count": [1, maximum_direct_n],
            "ternary_top_grammar_defect": [0, ternary_grammar_through],
            "brute_top_skeleton_defect": [0, brute_top_through],
        },
        "quartic": "x^3(v-1)^2T^4+2x^2(v-1)T^3+(1+x(4-3v)+2x^2(v-1)^2)T^2+(4x(v-1)-3)T+2=0",
        "direct_rows": direct_rows,
        "algebraic_rows": rows,
        "path_edge_free_counts": [row[0] for row in rows],
        "fixed_path_defects": fixed_path_defects,
        "path_defect_newton_rows": path_defect_newton_rows,
        "direct_distinct_skeleton_counts": [
            {
                "defect": defect,
                "active_support": support,
                "count": skeleton_counts[defect, support],
            }
            for defect, support in sorted(skeleton_counts)
        ],
        "direct_skeleton_fibers_are_binomial": True,
        "ternary_top_grammar_counts": [
            len(ternary_top_skeletons(defect))
            for defect in range(ternary_grammar_through + 1)
        ],
        "top_skeleton_codiagonals": {
            "support_3h": "Cat3(h)=binom(3h,h)/(2h+1)",
            "support_3h_minus_1": "2h Cat3(h)",
            "support_3h_minus_2": "2(h-1)(3h+1) Cat3(h)/3",
        },
        "elapsed_seconds": time.perf_counter() - started,
    }


def product_of(values) -> int:
    result = 1
    for value in values:
        result *= value
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--direct-through", type=int, default=8)
    parser.add_argument("--algebraic-through", type=int, default=40)
    parser.add_argument("--compact", action="store_true")
    parser.add_argument("--output-json", type=Path)
    args = parser.parse_args()
    serialized = json.dumps(
        compute(args.direct_through, args.algebraic_through),
        indent=None if args.compact else 2,
    )
    if args.output_json is None:
        print(serialized)
    else:
        args.output_json.write_text(serialized + "\n")


if __name__ == "__main__":
    main()
