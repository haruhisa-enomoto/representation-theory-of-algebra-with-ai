import itertools

import pytest

from subcat.type_a_image_closure import (
    chords_cross_in_order,
    coxeter_cyclic_order,
    dependency_graph,
    ext_dimension,
    hom_nonzero,
    interval_chord,
    interval_modules,
    interval_sinks,
    interval_sources,
    is_acyclic,
    is_exceptionality_defect_pair,
    minimal_stem_containing,
    requirement_support,
    root_requirements,
    topological_order,
)


def orientations(n):
    return ("".join(word) for word in itertools.product("RL", repeat=n - 1))


def test_oriented_overlap_and_requirements():
    assert hom_nonzero((2, 4), (1, 3), "RLR")
    assert not hom_nonzero((1, 4), (2, 3), "RLR")
    assert interval_sources((1, 4), "RLR") == (1, 3)
    assert interval_sinks((1, 4), "RLR") == (2, 4)
    assert root_requirements((1, 4), "RLR") == frozenset(
        {("q", 1), ("q", 3), ("s", 2), ("s", 4)}
    )
    assert requirement_support((2, 4), (1, 4), "RLR") == frozenset({("q", 3)})
    assert requirement_support((1, 3), (1, 4), "RLR") == frozenset({("s", 2)})


def test_hom_ext_defects_are_adapted_chord_crossings():
    for rank in range(2, 7):
        for orientation in orientations(rank):
            cyclic_order = coxeter_cyclic_order(orientation)
            assert set(cyclic_order) == set(range(1, rank + 2))
            for first, second in itertools.permutations(interval_modules(rank), 2):
                assert ext_dimension(first, second, orientation) in (0, 1)
                if hom_nonzero(second, first, orientation):
                    assert is_exceptionality_defect_pair(
                        first, second, orientation
                    ) == (first[0] != second[0] and first[1] != second[1])
                directed = (
                    is_exceptionality_defect_pair(first, second, orientation),
                    is_exceptionality_defect_pair(second, first, orientation),
                )
                crossing = chords_cross_in_order(
                    interval_chord(first), interval_chord(second), cyclic_order
                )
                assert any(directed) == crossing
                assert sum(directed) <= 1


def test_all_a4_orientations_are_acyclic():
    for orientation in orientations(4):
        graph = dependency_graph(orientation)
        assert is_acyclic(graph)
        order = topological_order(graph)
        position = {module: index for index, module in enumerate(order)}
        assert all(
            position[premise] < position[root]
            for premise, roots in graph.items()
            for root in roots
        )


def test_a5_is_acyclic_exactly_for_equioriented_words():
    assert {
        orientation
        for orientation in orientations(5)
        if is_acyclic(dependency_graph(orientation))
    } == {"RRRR", "LLLL"}


def test_five_a5_cycle_orbit_certificates_are_minimal_stems():
    cycles = {
        "RRRL": ((2, 5), (3, 5)),
        "RRLR": ((1, 5), (2, 5)),
        "RRLL": ((1, 4), (2, 4)),
        "RLRL": ((1, 4), (3, 4)),
        "RLLR": ((1, 3), (1, 5)),
    }
    for orientation, (left, right) in cycles.items():
        graph = dependency_graph(orientation)
        assert right in graph[left]
        assert left in graph[right]
        for premise, root in ((left, right), (right, left)):
            stem = minimal_stem_containing(orientation, premise, root)
            universe = root_requirements(root, orientation)
            assert universe <= set().union(
                *(requirement_support(module, root, orientation) for module in stem)
            )
            assert all(
                not universe
                <= set().union(
                    *(
                        requirement_support(module, root, orientation)
                        for module in stem - {removed}
                    )
                )
                for removed in stem
            )


def test_invalid_input_and_cyclic_topological_order():
    with pytest.raises(ValueError):
        hom_nonzero((1, 1), (1, 1), "X")
    graph = dependency_graph("RRRL")
    with pytest.raises(ValueError):
        topological_order(graph)
    with pytest.raises(ValueError):
        minimal_stem_containing("RRR", (1, 1), (4, 4))


def test_interval_order_is_stable():
    assert interval_modules(3) == (
        (1, 1),
        (1, 2),
        (1, 3),
        (2, 2),
        (2, 3),
        (3, 3),
    )
