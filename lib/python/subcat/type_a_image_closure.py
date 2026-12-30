"""Combinatorics of image closure for arbitrarily oriented type-A paths.

For an orientation word in ``R``/``L`` notation, indecomposables are interval
modules.  The oriented-overlap theorem reduces membership of a root interval
in image closure to a finite cover problem on its sources and sinks.  This
module implements that field-independent cover model and its compressed
dependency-edge criterion.

Conventions: ``R`` at position i means i -> i+1, and ``L`` means i+1 -> i.
Intervals use one-based inclusive endpoints.
"""

from __future__ import annotations

from collections.abc import Iterable


Interval = tuple[int, int]
Requirement = tuple[str, int]


def validate_orientation(orientation: str) -> None:
    if any(direction not in "RL" for direction in orientation):
        raise ValueError("orientation must contain only R and L")


def interval_modules(vertex_count: int) -> tuple[Interval, ...]:
    if vertex_count < 1:
        raise ValueError("vertex_count must be positive")
    return tuple(
        (left, right)
        for left in range(1, vertex_count + 1)
        for right in range(left, vertex_count + 1)
    )


def hom_nonzero(source: Interval, target: Interval, orientation: str) -> bool:
    """Return whether the canonical thin interval modules have nonzero Hom."""
    validate_orientation(orientation)
    c, d = source
    a, b = target
    vertex_count = len(orientation) + 1
    if not (1 <= c <= d <= vertex_count and 1 <= a <= b <= vertex_count):
        raise ValueError("interval is outside the oriented path")
    if max(a, c) > min(b, d):
        return False
    if c < a and orientation[a - 2] != "L":
        return False
    if a < c and orientation[c - 2] != "R":
        return False
    if d > b and orientation[b - 1] != "R":
        return False
    if b > d and orientation[d - 1] != "L":
        return False
    return True


def euler_form(first: Interval, second: Interval, orientation: str) -> int:
    """Euler pairing of the dimension vectors of two interval modules."""
    validate_orientation(orientation)
    vertex_count = len(orientation) + 1
    for interval in (first, second):
        if not (1 <= interval[0] <= interval[1] <= vertex_count):
            raise ValueError("interval is outside the oriented path")
    value = sum(
        int(first[0] <= vertex <= first[1])
        * int(second[0] <= vertex <= second[1])
        for vertex in range(1, vertex_count + 1)
    )
    for cut, direction in enumerate(orientation, start=1):
        source, target = (cut, cut + 1) if direction == "R" else (cut + 1, cut)
        value -= int(first[0] <= source <= first[1]) * int(
            second[0] <= target <= second[1]
        )
    return value


def ext_dimension(first: Interval, second: Interval, orientation: str) -> int:
    """Dimension of ``Ext^1(first, second)`` for interval modules."""
    dimension = int(hom_nonzero(first, second, orientation)) - euler_form(
        first, second, orientation
    )
    if dimension not in (0, 1):
        raise AssertionError("type-A interval Ext dimension must be zero or one")
    return dimension


def is_exceptionality_defect_pair(
    first: Interval, second: Interval, orientation: str
) -> bool:
    """Return whether ``Hom(second, first)`` and ``Ext^1(first, second)`` coexist."""
    return hom_nonzero(second, first, orientation) and bool(
        ext_dimension(first, second, orientation)
    )


def coxeter_cyclic_order(orientation: str) -> tuple[int, ...]:
    """Cyclic order on chord endpoints adapted to the oriented path."""
    validate_orientation(orientation)
    rank = len(orientation) + 1
    right_heads = tuple(
        cut + 1
        for cut, direction in enumerate(orientation, start=1)
        if direction == "R"
    )
    left_heads = tuple(
        cut + 1
        for cut, direction in reversed(tuple(enumerate(orientation, start=1)))
        if direction == "L"
    )
    return (1,) + right_heads + (rank + 1,) + left_heads


def interval_chord(interval: Interval) -> tuple[int, int]:
    """Positive-root chord associated with an interval module."""
    return interval[0], interval[1] + 1


def chords_cross_in_order(
    first: tuple[int, int],
    second: tuple[int, int],
    cyclic_order: tuple[int, ...],
) -> bool:
    """Return whether two chords cross for the supplied cyclic vertex order."""
    if set(first) & set(second):
        return False
    if set(first + second) - set(cyclic_order):
        raise ValueError("chord endpoint is absent from the cyclic order")
    position = {vertex: index for index, vertex in enumerate(cyclic_order)}
    first_left, first_right = (position[vertex] for vertex in first)
    second_left, second_right = (position[vertex] for vertex in second)
    size = len(cyclic_order)

    def between(left: int, right: int, value: int) -> bool:
        return 0 < (value - left) % size < (right - left) % size

    return between(first_left, first_right, second_left) != between(
        first_left, first_right, second_right
    )


def interval_sources(root: Interval, orientation: str) -> tuple[int, ...]:
    """Sources of the oriented subpath induced on ``root``."""
    validate_orientation(orientation)
    left, right = root
    return tuple(
        vertex
        for vertex in range(left, right + 1)
        if (vertex == left or orientation[vertex - 2] == "L")
        and (vertex == right or orientation[vertex - 1] == "R")
    )


def interval_sinks(root: Interval, orientation: str) -> tuple[int, ...]:
    """Sinks of the oriented subpath induced on ``root``."""
    validate_orientation(orientation)
    left, right = root
    return tuple(
        vertex
        for vertex in range(left, right + 1)
        if (vertex == left or orientation[vertex - 2] == "R")
        and (vertex == right or orientation[vertex - 1] == "L")
    )


def root_requirements(root: Interval, orientation: str) -> frozenset[Requirement]:
    """The disjoint q-source and s-sink requirements for image-generating root."""
    return frozenset(
        [("q", vertex) for vertex in interval_sources(root, orientation)]
        + [("s", vertex) for vertex in interval_sinks(root, orientation)]
    )


def requirement_support(
    premise: Interval, root: Interval, orientation: str
) -> frozenset[Requirement]:
    """Requirements at ``root`` met by the interval ``premise``."""
    support: set[Requirement] = set()
    if premise == root:
        return frozenset()
    if hom_nonzero(premise, root, orientation):
        support.update(
            ("q", vertex)
            for vertex in interval_sources(root, orientation)
            if premise[0] <= vertex <= premise[1]
        )
    if hom_nonzero(root, premise, orientation):
        support.update(
            ("s", vertex)
            for vertex in interval_sinks(root, orientation)
            if premise[0] <= vertex <= premise[1]
        )
    return frozenset(support)


def dependency_private_witnesses(
    orientation: str,
) -> dict[tuple[Interval, Interval], Requirement]:
    """Return one private requirement certifying each dependency edge.

    The key ``(premise, root)`` occurs exactly when ``premise`` belongs to a
    rooted-circuit stem at ``root`` for image closure.  The value is a
    requirement that can be kept private to ``premise`` while all requirements
    outside its support are covered by premises avoiding that value.
    """
    validate_orientation(orientation)
    modules = interval_modules(len(orientation) + 1)
    witnesses: dict[tuple[Interval, Interval], Requirement] = {}
    for root in modules:
        universe = root_requirements(root, orientation)
        supports = {
            premise: requirement_support(premise, root, orientation)
            for premise in modules
            if premise != root
        }
        for premise, support in supports.items():
            for private in sorted(support):
                avoid_union = frozenset().union(
                    *(
                        other_support
                        for other_support in supports.values()
                        if private not in other_support
                    )
                )
                if universe - support <= avoid_union:
                    witnesses[(premise, root)] = private
                    break
    return witnesses


def dependency_graph(orientation: str) -> dict[Interval, frozenset[Interval]]:
    """The rooted-circuit dependency digraph of the image-closure geometry."""
    modules = interval_modules(len(orientation) + 1)
    graph: dict[Interval, set[Interval]] = {module: set() for module in modules}
    for premise, root in dependency_private_witnesses(orientation):
        graph[premise].add(root)
    return {premise: frozenset(roots) for premise, roots in graph.items()}


def minimal_stem_containing(
    orientation: str, premise: Interval, root: Interval
) -> frozenset[Interval]:
    """Construct one rooted-circuit stem at ``root`` containing ``premise``.

    Raises ``ValueError`` when there is no corresponding dependency edge.
    """
    modules = interval_modules(len(orientation) + 1)
    universe = root_requirements(root, orientation)
    supports = {
        module: requirement_support(module, root, orientation)
        for module in modules
        if module != root
    }
    if premise not in supports:
        raise ValueError("premise must be a non-root interval on the path")
    premise_support = supports[premise]
    for private in sorted(premise_support):
        chosen = {premise}
        covered = set(premise_support)
        for requirement in sorted(universe - premise_support):
            if requirement in covered:
                continue
            candidate = next(
                (
                    module
                    for module, support in supports.items()
                    if requirement in support and private not in support
                ),
                None,
            )
            if candidate is None:
                break
            chosen.add(candidate)
            covered.update(supports[candidate])
        else:
            if universe <= covered:
                for candidate in sorted(chosen - {premise}):
                    remaining = chosen - {candidate}
                    remaining_cover = set().union(
                        *(supports[module] for module in remaining)
                    )
                    if universe <= remaining_cover:
                        chosen = remaining
                assert all(
                    not universe
                    <= set().union(
                        *(supports[module] for module in chosen - {candidate})
                    )
                    for candidate in chosen
                )
                return frozenset(chosen)
    raise ValueError("premise is not a dependency predecessor of root")


def is_acyclic(graph: dict[Interval, Iterable[Interval]]) -> bool:
    """Decide acyclicity of a finite dependency graph."""
    indegree = {vertex: 0 for vertex in graph}
    for targets in graph.values():
        for target in targets:
            indegree[target] += 1
    ready = [vertex for vertex, degree in indegree.items() if degree == 0]
    seen = 0
    while ready:
        vertex = ready.pop()
        seen += 1
        for target in graph[vertex]:
            indegree[target] -= 1
            if indegree[target] == 0:
                ready.append(target)
    return seen == len(graph)


def topological_order(
    graph: dict[Interval, Iterable[Interval]],
) -> tuple[Interval, ...]:
    """Return a deterministic topological order, or raise on a cycle."""
    indegree = {vertex: 0 for vertex in graph}
    for targets in graph.values():
        for target in targets:
            indegree[target] += 1
    ready = sorted(vertex for vertex, degree in indegree.items() if degree == 0)
    order: list[Interval] = []
    while ready:
        vertex = ready.pop(0)
        order.append(vertex)
        for target in sorted(graph[vertex]):
            indegree[target] -= 1
            if indegree[target] == 0:
                ready.append(target)
                ready.sort()
    if len(order) != len(graph):
        raise ValueError("dependency graph contains a directed cycle")
    return tuple(order)
