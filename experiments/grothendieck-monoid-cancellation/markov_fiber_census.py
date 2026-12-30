"""Exact Markov-fiber criterion for Grothendieck-monoid cancellativity.

This started as the bounded discovery probe for the cancellation campaign.  Its
``--markov-fibers`` mode is exact for one representation-finite algebra: it
enumerates all torsion-free classes, computes a Markov basis of the dimension
vectors of their relative simple objects, and verifies every Markov move in the
full fixed-dimension exact-sequence graph.  The older bounded modes remain
available for candidate discovery, but do not support an unrestricted claim.

Conventions: right modules over GF(2); relation words are left-to-right.
"""

from __future__ import annotations

import argparse
import collections
import fractions
import itertools
import json
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib" / "python"))

from subcat.qpa_lattice import enumerate_ind_by_knitting  # noqa: E402
from subcat.faithful_oracle import FL1_CASES  # noqa: E402
from subcat.finite_family_generators import (  # noqa: E402
    enumerate_brauer_trees,
    enumerate_radical_square_zero_quivers,
    positive_root_count,
    radical_square_zero_config,
)
from subcat.nonsb_op_test import op_cfg  # noqa: E402


CASES = {
    **FL1_CASES,
    "loop_arrow_r2": {
        "vertices": ["1", "2"],
        "arrows": [("u", "1", "1"), ("a", "1", "2")],
        "mono": [["u", "u"]],
        "bi": [],
    },
    "paper_loop_incoming": {
        "vertices": ["1", "2"],
        "arrows": [("u", "1", "1"), ("a", "2", "1")],
        "mono": [["u", "u"]],
        "bi": [],
    },
    "zero_A3": {
        "vertices": ["1", "2", "3"],
        "arrows": [("a", "1", "2"), ("b", "2", "3")],
        "mono": [["a", "b"]],
        "bi": [],
    },
    "brauer_line2_m1": {
        "brauer": {
            "edges": [(0, 1), (1, 2)],
            "cyclic": {0: (0,), 1: (0, 1), 2: (1,)},
            "marked": None,
            "multiplicity": 1,
        }
    },
    "brauer_line2_m2_end": {
        "brauer": {
            "edges": [(0, 1), (1, 2)],
            "cyclic": {0: (0,), 1: (0, 1), 2: (1,)},
            "marked": 0,
            "multiplicity": 2,
        }
    },
    "brauer_line2_m2_middle": {
        "brauer": {
            "edges": [(0, 1), (1, 2)],
            "cyclic": {0: (0,), 1: (0, 1), 2: (1,)},
            "marked": 1,
            "multiplicity": 2,
        }
    },
    "brauer_line3_m1": {
        "brauer": {
            "edges": [(0, 1), (1, 2), (2, 3)],
            "cyclic": {0: (0,), 1: (0, 1), 2: (1, 2), 3: (2,)},
            "marked": None,
            "multiplicity": 1,
        }
    },
    "brauer_line3_m2_middle": {
        "brauer": {
            "edges": [(0, 1), (1, 2), (2, 3)],
            "cyclic": {0: (0,), 1: (0, 1), 2: (1, 2), 3: (2,)},
            "marked": 1,
            "multiplicity": 2,
        }
    },
    "brauer_star3_m1": {
        "brauer": {
            "edges": [(0, 1), (0, 2), (0, 3)],
            "cyclic": {0: (0, 1, 2), 1: (0,), 2: (1,), 3: (2,)},
            "marked": None,
            "multiplicity": 1,
        }
    },
    "brauer_star3_m2_center": {
        "brauer": {
            "edges": [(0, 1), (0, 2), (0, 3)],
            "cyclic": {0: (0, 1, 2), 1: (0,), 2: (1,), 3: (2,)},
            "marked": 0,
            "multiplicity": 2,
        }
    },
    "nonstandard_rfsi_lambda2": {
        "vertices": ["1", "2"],
        "arrows": [
            ("rho", "1", "1"),
            ("sigma1", "1", "2"),
            ("sigma2", "2", "1"),
        ],
        "mono": [
            ["sigma1", "sigma2", "sigma1"],
            ["sigma2", "sigma1", "sigma2"],
        ],
        "bi": [
            (["rho", "rho"], ["sigma1", "sigma2"]),
            (["sigma2", "sigma1"], ["sigma2", "rho", "sigma1"]),
        ],
    },
    "cluster_a5_two_separate_ears": {
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "2", "4"),
            ("b", "4", "3"),
            ("c", "3", "2"),
            ("d", "2", "1"),
            ("e", "3", "0"),
        ],
        "mono": [["a", "b"], ["b", "c"], ["c", "a"]],
        "bi": [],
    },
    "cluster_a5_two_edge_arm_sink": {
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "2", "4"),
            ("b", "4", "3"),
            ("c", "3", "2"),
            ("d", "3", "1"),
            ("e", "0", "1"),
        ],
        "mono": [["a", "b"], ["b", "c"], ["c", "a"]],
        "bi": [],
    },
    "fork_auslander_extra_cut": {
        "vertices": ["1", "2", "3", "4", "5", "6"],
        "arrows": [
            ("a1", "1", "5"),
            ("a2", "2", "1"),
            ("a3", "2", "3"),
            ("a4", "3", "5"),
            ("a5", "5", "4"),
            ("a6", "5", "6"),
        ],
        "mono": [
            ["a1", "a6"],
            ["a4", "a5"],
            ["a2", "a1", "a5"],
            ["a1", "a5"],
        ],
        "bi": [(["a2", "a1"], ["a3", "a4"])],
    },
}

BRAUER_CASES = {
    name for name, config in CASES.items() if "brauer" in config
}

# Closed durable battery.  It consists of the shared 23-case
# representation-finite QPA library, the algebra underlying the finite exact
# counterexample in Enomoto's paper and its opposite, a zero-relation A3
# control, seven Brauer tree algebras, one nonstandard RFS algebra, two
# cluster-tilted A5 algebras, and one Auslander-mesh quotient.  Non-Brauer
# cases are checked on both A and A^op; the selected line/star Brauer
# presentations are mirror-self-opposite.
BATTERY_CASES = list(FL1_CASES) + [
    "paper_loop_incoming",
    "zero_A3",
    "brauer_line2_m1",
    "brauer_line2_m2_end",
    "brauer_line2_m2_middle",
    "brauer_line3_m1",
    "brauer_line3_m2_middle",
    "brauer_star3_m1",
    "brauer_star3_m2_center",
    "nonstandard_rfsi_lambda2",
    "cluster_a5_two_separate_ears",
    "cluster_a5_two_edge_arm_sink",
    "fork_auslander_extra_cut",
]


def build_algebra(config: dict):
    field = qpa.Field.prime(2)
    if "brauer" in config:
        data = config["brauer"]
        vertices = [
            (f"v{vertex}", data["multiplicity"] if vertex == data["marked"] else 1)
            for vertex in range(len(data["edges"]) + 1)
        ]
        polygons = [
            (f"e{index}", [f"v{left}", f"v{right}"])
            for index, (left, right) in enumerate(data["edges"])
        ]
        cyclic = data["cyclic"]
        orientations = []
        for vertex in range(len(data["edges"]) + 1):
            key = vertex if vertex in cyclic else str(vertex)
            orientations.append([f"e{edge}" for edge in cyclic[key]])
        brauer_config = qpa.BrauerConfiguration(vertices, polygons, orientations)
        result = qpa.brauer_configuration_algebra(field, brauer_config)
        if not result.is_valid:
            raise RuntimeError(
                f"Brauer constructor rejected input: {result.validation_error}"
            )
        algebra = result.algebra.algebra
        if algebra.quotient_algebra is not None:
            return algebra.quotient_algebra
        return algebra.path_algebra.ideal([]).quotient()
    quiver = qpa.Quiver(
        config["vertices"],
        [(source, target, name) for name, source, target in config["arrows"]],
    )
    path = qpa.PathAlgebra(field, quiver)
    if not config["mono"] and not config["bi"]:
        return path
    generators = {name: path.generator(name) for name, _, _ in config["arrows"]}

    def word(names: list[str]):
        answer = generators[names[0]]
        for name in names[1:]:
            answer = answer * generators[name]
        return answer

    relations = [word(names) for names in config["mono"]]
    relations.extend(word(left) - word(right) for left, right in config["bi"])
    return path.quotient_high_level(relations)


def index_of(indecomposables: list, module) -> int:
    for index, candidate in enumerate(indecomposables):
        if candidate.isomorphic_to(module):
            return index
    raise AssertionError(f"missing indecomposable of dimension {module.dimension_vector}")


def type_of(indecomposables: list, module) -> tuple[int, ...]:
    counts = [0] * len(indecomposables)
    for summand in module.decompose():
        counts[index_of(indecomposables, summand)] += 1
    return tuple(counts)


def add_types(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a + b for a, b in zip(left, right))


def support_mask(module_type: tuple[int, ...]) -> int:
    return sum(1 << index for index, count in enumerate(module_type) if count)


def torsion_free_classes(indecomposables: list) -> list[int]:
    n = len(indecomposables)
    full = (1 << n) - 1
    hom_out = []
    for source in indecomposables:
        row = 0
        for target_index, target in enumerate(indecomposables):
            if source.hom_basis_to(target):
                row |= 1 << target_index
        hom_out.append(row)

    def right_perp(mask: int) -> int:
        answer = full
        for source in range(n):
            if (mask >> source) & 1:
                answer &= ~hom_out[source]
        return answer & full

    def left_perp(mask: int) -> int:
        return sum(
            1 << source
            for source in range(n)
            if not (hom_out[source] & mask)
        )

    def closure(mask: int) -> int:
        return right_perp(left_perp(mask))

    # Enumerate the closed sets of the double-perpendicular closure without
    # scanning all 2^n subsets.  If C is closed, adjoining one indecomposable
    # and closing stays inside every closed set which contains both; hence a
    # breadth-first traversal from closure(0) reaches every closed set.
    initial = closure(0)
    seen = {initial}
    queue = collections.deque([initial])
    while queue:
        category = queue.popleft()
        for index in range(n):
            if category >> index & 1:
                continue
            enlarged = closure(category | (1 << index))
            if enlarged not in seen:
                seen.add(enlarged)
                queue.append(enlarged)
    return sorted(seen)


def quotient_types(indecomposables: list, module) -> set[tuple[int, ...]]:
    output = set()
    for inclusion in module.all_submodules().flattened:
        submodule = inclusion.source
        quotient = inclusion.cokernel()
        if submodule.is_zero or quotient.is_zero:
            continue
        output.add(type_of(indecomposables, quotient))
    return output


def object_types(lengths: list[int], max_length: int) -> list[tuple[int, ...]]:
    output = []

    def visit(index: int, remaining: int, prefix: list[int]) -> None:
        if index == len(lengths):
            output.append(tuple(prefix))
            return
        for count in range(remaining // lengths[index] + 1):
            prefix.append(count)
            visit(index + 1, remaining - count * lengths[index], prefix)
            prefix.pop()

    visit(0, max_length, [])
    return output


def object_types_of_dimension(
    dimensions: list[tuple[int, ...]],
    target: tuple[int, ...],
    category: int,
) -> list[tuple[int, ...]]:
    """All Krull--Schmidt types in ``category`` with one exact dimension."""
    output = []
    zero = tuple(0 for _ in target)

    def visit(
        index: int,
        remaining: tuple[int, ...],
        prefix: list[int],
    ) -> None:
        if index == len(dimensions):
            if remaining == zero:
                output.append(tuple(prefix))
            return
        dimension = dimensions[index]
        if not (category >> index & 1) or any(
            value > bound for value, bound in zip(dimension, remaining)
        ):
            prefix.append(0)
            visit(index + 1, remaining, prefix)
            prefix.pop()
            return
        maximum = min(
            remaining[vertex] // value
            for vertex, value in enumerate(dimension)
            if value
        )
        for count in range(maximum + 1):
            prefix.append(count)
            visit(
                index + 1,
                tuple(
                    bound - count * value
                    for bound, value in zip(remaining, dimension)
                ),
                prefix,
            )
            prefix.pop()

    visit(0, target, [])
    return output


def module_of(indecomposables: list, module_type: tuple[int, ...]):
    summands = [
        indecomposables[index]
        for index, count in enumerate(module_type)
        for _ in range(count)
    ]
    if not summands:
        return None
    return summands[0].direct_sum(summands)


def dimension_of(
    dimensions: list[tuple[int, ...]], module_type: tuple[int, ...]
) -> tuple[int, ...]:
    return tuple(
        sum(count * dimensions[index][vertex] for index, count in enumerate(module_type))
        for vertex in range(len(dimensions[0]))
    )


def rational_rank(rows: list[tuple[int, ...]]) -> int:
    work = [[fractions.Fraction(value) for value in row] for row in rows]
    rank = 0
    for column in range(len(work[0]) if work else 0):
        pivot = next((index for index in range(rank, len(work)) if work[index][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][column]
        work[rank] = [value / scale for value in work[rank]]
        for index in range(len(work)):
            if index == rank or not work[index][column]:
                continue
            scale = work[index][column]
            work[index] = [a - scale * b for a, b in zip(work[index], work[rank])]
        rank += 1
    return rank


def components_for_category(
    category: int,
    types: list[tuple[int, ...]],
    dimensions: list[tuple[int, ...]],
    splits: dict[tuple[int, ...], set[tuple[tuple[int, ...], tuple[int, ...]]]],
):
    eligible = [module_type for module_type in types if support_mask(module_type) & ~category == 0]
    by_dimension = collections.defaultdict(list)
    for module_type in eligible:
        by_dimension[dimension_of(dimensions, module_type)].append(module_type)

    component = {}
    adjacency = {}
    edge_data = {}
    for fiber in by_dimension.values():
        local = {module_type: set() for module_type in fiber}
        for middle in fiber:
            for submodule, quotient in splits.get(middle, set()):
                if support_mask(submodule) & ~category or support_mask(quotient) & ~category:
                    continue
                ends = add_types(submodule, quotient)
                local[middle].add(ends)
                local[ends].add(middle)
                edge_data[(middle, ends)] = (middle, submodule, quotient)
                edge_data[(ends, middle)] = (middle, submodule, quotient)
        next_component = 0
        for start in fiber:
            if start in component:
                continue
            queue = [start]
            component[start] = next_component
            while queue:
                here = queue.pop()
                for there in local[here]:
                    if there not in component:
                        component[there] = next_component
                        queue.append(there)
            next_component += 1
        adjacency.update(local)
    return eligible, by_dimension, component, adjacency, edge_data


def shortest_path(start, goal, adjacency, edge_data):
    queue = collections.deque([start])
    parent = {start: None}
    while queue:
        here = queue.popleft()
        if here == goal:
            break
        for there in adjacency[here]:
            if there not in parent:
                parent[there] = here
                queue.append(there)
    if goal not in parent:
        return None
    vertices = []
    here = goal
    while here is not None:
        vertices.append(here)
        here = parent[here]
    vertices.reverse()
    return [
        {
            "from": vertices[index],
            "to": vertices[index + 1],
            "exact": edge_data[(vertices[index], vertices[index + 1])],
        }
        for index in range(len(vertices) - 1)
    ]


def atomic_types_up_to(
    simple_indices: list[int],
    simple_dimensions: list[tuple[int, ...]],
    indecomposable_count: int,
    max_atoms: int,
):
    by_dimension = collections.defaultdict(list)
    for multiplicities in object_types([1] * len(simple_indices), max_atoms):
        if not any(multiplicities):
            continue
        module_type = [0] * indecomposable_count
        for position, count in enumerate(multiplicities):
            module_type[simple_indices[position]] = count
        dimension = dimension_of(simple_dimensions, multiplicities)
        by_dimension[dimension].append(tuple(module_type))
    return {
        dimension: types
        for dimension, types in by_dimension.items()
        if len(types) > 1
    }


def markov_basis(
    simple_dimensions: list[tuple[int, ...]],
) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    """Return positive/negative pairs of a 4ti2 Markov basis."""
    if not simple_dimensions:
        return []
    row_count = len(simple_dimensions[0])
    column_count = len(simple_dimensions)
    rows = [
        [simple_dimensions[column][row] for column in range(column_count)]
        for row in range(row_count)
    ]
    with tempfile.TemporaryDirectory(prefix="groth-monoid-markov-") as directory:
        project = Path(directory) / "fiber"
        matrix_text = f"{row_count} {column_count}\n" + "\n".join(
            " ".join(str(value) for value in row) for row in rows
        ) + "\n"
        project.write_text(matrix_text, encoding="utf-8")
        subprocess.run(
            ["4ti2-markov", "--quiet", str(project)],
            check=True,
            capture_output=True,
            text=True,
        )
        lines = project.with_suffix(".mar").read_text(encoding="utf-8").splitlines()
    basis_count, output_columns = (int(value) for value in lines[0].split())
    assert output_columns == column_count
    assert len(lines[1:]) == basis_count
    answer = []
    for line in lines[1:]:
        vector = tuple(int(value) for value in line.split())
        assert len(vector) == column_count
        answer.append(
            (
                tuple(max(value, 0) for value in vector),
                tuple(max(-value, 0) for value in vector),
            )
        )
    return answer


def atomic_module_type(
    multiplicities: tuple[int, ...],
    simple_indices: list[int],
    indecomposable_count: int,
) -> tuple[int, ...]:
    answer = [0] * indecomposable_count
    for position, count in enumerate(multiplicities):
        answer[simple_indices[position]] = count
    return tuple(answer)


def exact_fiber_components(
    category: int,
    target: tuple[int, ...],
    indecomposables: list,
    dimensions: list[tuple[int, ...]],
    split_cache: dict,
):
    fiber = object_types_of_dimension(dimensions, target, category)
    fiber_set = set(fiber)
    adjacency = {module_type: set() for module_type in fiber}
    edge_data = {}
    for middle_type in fiber:
        if middle_type not in split_cache:
            middle = module_of(indecomposables, middle_type)
            exact = set()
            for inclusion in middle.all_submodules().flattened:
                submodule = inclusion.source
                quotient = inclusion.cokernel()
                if submodule.is_zero or quotient.is_zero:
                    continue
                exact.add(
                    (
                        type_of(indecomposables, submodule),
                        type_of(indecomposables, quotient),
                    )
                )
            split_cache[middle_type] = exact
        for submodule, quotient in split_cache[middle_type]:
            if support_mask(submodule) & ~category or support_mask(quotient) & ~category:
                continue
            ends = add_types(submodule, quotient)
            assert ends in fiber_set
            adjacency[middle_type].add(ends)
            adjacency[ends].add(middle_type)
            edge_data[(middle_type, ends)] = (middle_type, submodule, quotient)
            edge_data[(ends, middle_type)] = (middle_type, submodule, quotient)

    component = {}
    next_component = 0
    for start in fiber:
        if start in component:
            continue
        queue = [start]
        component[start] = next_component
        while queue:
            here = queue.pop()
            for there in adjacency[here]:
                if there not in component:
                    component[there] = next_component
                    queue.append(there)
        next_component += 1
    return fiber, component, adjacency, edge_data


def relative_simples(
    category: int,
    indecomposable_quotients: list[set[tuple[int, ...]]],
) -> list[int]:
    return [
        index
        for index in range(len(indecomposable_quotients))
        if category >> index & 1
        and not any(
            support_mask(quotient_type) & ~category == 0
            for quotient_type in indecomposable_quotients[index]
        )
    ]


def markov_census_row(
    case_name: str,
    opposite: bool,
    *,
    record_paths: bool,
    progress: bool = True,
) -> dict:
    """Run the exact criterion for one algebra side and return a certificate."""
    config = CASES[case_name]
    effective_config = op_cfg(config) if opposite and "brauer" not in config else config
    algebra = build_algebra(effective_config)
    indecomposables, complete = enumerate_ind_by_knitting(algebra, cap=100)
    if not complete:
        raise RuntimeError(f"AR knitting did not complete for {case_name}, opposite={opposite}")
    dimensions = [
        tuple(int(value) for value in module.dimension_vector)
        for module in indecomposables
    ]
    classes = torsion_free_classes(indecomposables)
    indecomposable_quotients = [
        quotient_types(indecomposables, module) for module in indecomposables
    ]
    split_cache = {}
    relation_count = 0
    nontrivial_category_count = 0
    max_fiber_size = 0
    max_path_length = 0
    certificates = []

    for category_position, category in enumerate(classes, start=1):
        simples = relative_simples(category, indecomposable_quotients)
        simple_dimensions = [dimensions[index] for index in simples]
        basis = markov_basis(simple_dimensions)
        if not basis:
            continue
        nontrivial_category_count += 1
        category_certificate = {
            "category_position": category_position,
            "category_mask": category,
            "simple_indices": simples,
            "simple_dimensions": simple_dimensions,
            "markov_moves": [],
        }
        for left_multiplicities, right_multiplicities in basis:
            relation_count += 1
            left = atomic_module_type(
                left_multiplicities, simples, len(indecomposables)
            )
            right = atomic_module_type(
                right_multiplicities, simples, len(indecomposables)
            )
            target = dimension_of(simple_dimensions, left_multiplicities)
            if target != dimension_of(simple_dimensions, right_multiplicities):
                raise AssertionError("4ti2 returned a vector outside the integer kernel")
            fiber, component, adjacency, edge_data = exact_fiber_components(
                category,
                target,
                indecomposables,
                dimensions,
                split_cache,
            )
            path = shortest_path(left, right, adjacency, edge_data)
            max_fiber_size = max(max_fiber_size, len(fiber))
            if path is None:
                return {
                    "case": case_name,
                    "opposite": opposite,
                    "config": effective_config,
                    "complete": True,
                    "indecomposable_count": len(indecomposables),
                    "indecomposable_dimensions": dimensions,
                    "torsion_free_class_count": len(classes),
                    "torsion_free_class_masks": classes,
                    "cancellative": False,
                    "counterexample": {
                        **category_certificate,
                        "left_multiplicities": left_multiplicities,
                        "right_multiplicities": right_multiplicities,
                        "left_type": left,
                        "right_type": right,
                        "target_dimension": target,
                        "fiber_size": len(fiber),
                        "component_count": len(set(component.values())),
                        "fiber_types": fiber,
                        "fiber_components": [component[module_type] for module_type in fiber],
                    },
                }
            max_path_length = max(max_path_length, len(path))
            move = {
                "left_multiplicities": left_multiplicities,
                "right_multiplicities": right_multiplicities,
                "target_dimension": target,
                "fiber_size": len(fiber),
                "path_length": len(path),
            }
            if record_paths:
                move["exact_path"] = path
            category_certificate["markov_moves"].append(move)
        certificates.append(category_certificate)
        if progress and category_position % 100 == 0:
            print(
                {
                    "case": case_name,
                    "opposite": opposite,
                    "category_progress": category_position,
                    "of": len(classes),
                    "markov_relations": relation_count,
                },
                flush=True,
            )

    return {
        "case": case_name,
        "opposite": opposite,
        "config": effective_config,
        "complete": True,
        "indecomposable_count": len(indecomposables),
        "indecomposable_dimensions": dimensions,
        "torsion_free_class_count": len(classes),
        "torsion_free_class_masks": classes,
        "cancellative": True,
        "nontrivial_markov_category_count": nontrivial_category_count,
        "markov_relation_count": relation_count,
        "max_checked_fiber_size": max_fiber_size,
        "max_exact_path_length": max_path_length,
        "split_cache_size": len(split_cache),
        "markov_certificates": certificates if record_paths else [],
    }


def battery_sides(case_name: str) -> list[bool]:
    return [False] if case_name in BRAUER_CASES else [False, True]


def register_family_strata() -> tuple[list[tuple[str, bool]], dict]:
    """Register the closed Brauer and radical-square-zero census strata."""
    sides = []
    brauer_counts = collections.Counter()
    brauer_positions = collections.Counter()
    for edges, cyclic, vertex_count, marked, multiplicity in enumerate_brauer_trees(
        5, 2
    ):
        edge_count = len(edges)
        if edge_count not in {4, 5}:
            continue
        position = brauer_positions[edge_count]
        brauer_positions[edge_count] += 1
        name = (
            f"family_brauer_e{edge_count}_{position:02d}_m{multiplicity}"
        )
        CASES[name] = {
            "brauer": {
                "edges": edges,
                "cyclic": cyclic,
                "marked": marked,
                "multiplicity": multiplicity,
            }
        }
        BRAUER_CASES.add(name)
        sides.append((name, False))
        brauer_counts[edge_count] += 1

    radical_counts = {}
    for vertex_count, maximum_roots in ((3, None), (4, 20)):
        rows = enumerate_radical_square_zero_quivers(
            vertex_count,
            identify_opposite=True,
        )
        if maximum_roots is not None:
            rows = [
                row
                for row in rows
                if positive_root_count(row[1]) <= maximum_roots
            ]
        radical_counts[vertex_count] = len(rows)
        for position, (arrows, _dynkin_type) in enumerate(rows):
            name = f"family_rsz_v{vertex_count}_{position:03d}"
            CASES[name] = radical_square_zero_config(vertex_count, arrows)
            sides.extend(((name, False), (name, True)))

    if dict(brauer_counts) != {4: 13, 5: 32}:
        raise AssertionError(f"Brauer family enumeration changed: {brauer_counts}")
    if radical_counts != {3: 30, 4: 68}:
        raise AssertionError(
            f"radical-square-zero family enumeration changed: {radical_counts}"
        )
    scope = {
        "brauer_trees": {
            "edge_counts": [4, 5],
            "maximum_exceptional_multiplicity": 2,
            "orientation_preserving_isomorphism_representatives": {
                "4": 13,
                "5": 32,
            },
            "opposite_coverage": (
                "all planar cyclic-order types are enumerated, so mirrored "
                "opposite presentations occur in the same closed list"
            ),
        },
        "radical_square_zero": {
            "exactly_three_vertices_up_to_isomorphism_and_opposite": 30,
            "four_vertices_with_separated_positive_root_count_at_most_20": 68,
            "opposite_sides_per_representative": 2,
            "relations": "all paths of length two",
            "representation_finite_filter": (
                "every connected component of the separated quiver is Dynkin ADE"
            ),
        },
    }
    return sides, scope


def write_family_payload(
    path: Path,
    rows: list[dict],
    expected_sides: list[tuple[str, bool]],
    scope: dict,
    started: float,
) -> None:
    payload = {
        "schema": "grothendieck_monoid_markov_fiber_census_v1",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "module_convention": "finite-dimensional right modules",
        "path_convention": "relation words are left-to-right",
        "backend": {
            "modules": f"Rust QPA Python binding at {Path(qpa.__file__).resolve()}",
            "markov_basis": "4ti2-markov",
        },
        "criterion": (
            "For each torsion-free class, a 4ti2 Markov basis for the matrix "
            "of relative-simple dimension vectors is checked in the complete "
            "fixed-dimension exact-sequence graph."
        ),
        "family_strata": scope,
        "expected_sides": expected_sides,
        "expected_side_count": len(expected_sides),
        "completed_side_count": len(rows),
        "elapsed_seconds": round(time.monotonic() - started, 3),
        "all_cancellative": all(row.get("cancellative") for row in rows),
        "rows": rows,
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )


def run_family_strata(out_json: Path, resume: bool) -> None:
    expected_sides, scope = register_family_strata()
    started = time.monotonic()
    rows = []
    completed = set()
    if resume and out_json.exists():
        old = json.loads(out_json.read_text(encoding="utf-8"))
        if old.get("expected_sides") != [list(side) for side in expected_sides]:
            raise AssertionError("existing family certificate has a different scope")
        rows = old.get("rows", [])
        completed = {(row["case"], row["opposite"]) for row in rows}
        print({"resumed_family_sides": len(completed)}, flush=True)

    for case_name, opposite in expected_sides:
        if (case_name, opposite) in completed:
            continue
        row = markov_census_row(
            case_name,
            opposite,
            record_paths=True,
            progress=True,
        )
        rows.append(row)
        write_family_payload(out_json, rows, expected_sides, scope, started)
        print(
            {
                "family_side": len(rows),
                "of": len(expected_sides),
                "case": case_name,
                "opposite": opposite,
                "indecomposables": row["indecomposable_count"],
                "torsion_free_classes": row["torsion_free_class_count"],
                "markov_relations": row.get("markov_relation_count"),
                "cancellative": row["cancellative"],
            },
            flush=True,
        )
        if not row["cancellative"]:
            print({"family_stopped_on_counterexample": True}, flush=True)
            return
    print(
        {
            "family_complete": True,
            "side_count": len(rows),
            "all_cancellative": all(row["cancellative"] for row in rows),
            "output": str(out_json),
        },
        flush=True,
    )


def write_battery_payload(path: Path, rows: list[dict], started: float) -> None:
    completed = len(rows)
    payload = {
        "schema": "grothendieck_monoid_markov_fiber_census_v1",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "module_convention": "finite-dimensional right modules",
        "path_convention": "relation words are left-to-right",
        "backend": {
            "modules": f"Rust QPA Python binding at {Path(qpa.__file__).resolve()}",
            "markov_basis": "4ti2-markov",
        },
        "criterion": (
            "For each torsion-free class, a 4ti2 Markov basis for the matrix "
            "of relative-simple dimension vectors is checked in the complete "
            "fixed-dimension exact-sequence graph."
        ),
        "battery_cases": BATTERY_CASES,
        "expected_side_count": sum(len(battery_sides(name)) for name in BATTERY_CASES),
        "completed_side_count": completed,
        "elapsed_seconds": round(time.monotonic() - started, 3),
        "all_cancellative": all(row.get("cancellative") for row in rows),
        "rows": rows,
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )


def run_battery(out_json: Path) -> None:
    started = time.monotonic()
    rows = []
    for case_name in BATTERY_CASES:
        for opposite in battery_sides(case_name):
            row = markov_census_row(
                case_name,
                opposite,
                record_paths=True,
                progress=True,
            )
            rows.append(row)
            write_battery_payload(out_json, rows, started)
            print(
                {
                    "case": case_name,
                    "opposite": opposite,
                    "indecomposables": row["indecomposable_count"],
                    "torsion_free_classes": row["torsion_free_class_count"],
                    "markov_relations": row.get("markov_relation_count"),
                    "cancellative": row["cancellative"],
                },
                flush=True,
            )
            if not row["cancellative"]:
                print({"battery_stopped_on_counterexample": True}, flush=True)
                return
    print(
        {
            "battery_complete": True,
            "side_count": len(rows),
            "all_cancellative": True,
            "output": str(out_json),
        },
        flush=True,
    )


def canonical_move(left, right):
    pair = (tuple(left), tuple(right))
    return tuple(sorted(pair))


def verify_certificate(path: Path) -> None:
    """Verify the positive certificate without re-enumerating whole fibers."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload.get("schema") != "grothendieck_monoid_markov_fiber_census_v1":
        raise AssertionError("unexpected certificate schema")
    rows = payload["rows"]
    if len(rows) != payload["expected_side_count"]:
        raise AssertionError("certificate is not a complete battery")
    if "expected_sides" in payload:
        expected_sides = [
            (case_name, bool(opposite))
            for case_name, opposite in payload["expected_sides"]
        ]
        actual_sides = [
            (row["case"], bool(row["opposite"])) for row in rows
        ]
        if actual_sides != expected_sides:
            raise AssertionError("certificate rows do not match the closed family list")
    verified_relations = 0
    verified_exact_steps = 0

    for row_position, row in enumerate(rows, start=1):
        if not row.get("complete") or not row.get("cancellative"):
            raise AssertionError(f"row {row_position} is not a positive complete row")
        algebra = build_algebra(row["config"])
        indecomposables, complete = enumerate_ind_by_knitting(algebra, cap=100)
        if not complete:
            raise AssertionError(f"row {row_position}: knitting did not complete")
        dimensions = [
            tuple(int(value) for value in module.dimension_vector)
            for module in indecomposables
        ]
        if dimensions != [tuple(vector) for vector in row["indecomposable_dimensions"]]:
            raise AssertionError(f"row {row_position}: indecomposable list changed")
        classes = torsion_free_classes(indecomposables)
        if classes != row["torsion_free_class_masks"]:
            raise AssertionError(f"row {row_position}: torsion-free classes changed")
        indecomposable_quotients = [
            quotient_types(indecomposables, module) for module in indecomposables
        ]
        certificate_by_mask = {
            certificate["category_mask"]: certificate
            for certificate in row["markov_certificates"]
        }
        expected_nontrivial_masks = set()
        exact_cache = {}

        for category in classes:
            simples = relative_simples(category, indecomposable_quotients)
            simple_dimensions = [dimensions[index] for index in simples]
            basis = markov_basis(simple_dimensions)
            if not basis:
                continue
            expected_nontrivial_masks.add(category)
            certificate = certificate_by_mask.get(category)
            if certificate is None:
                raise AssertionError(
                    f"row {row_position}: missing category certificate {category}"
                )
            if certificate["simple_indices"] != simples:
                raise AssertionError(f"row {row_position}: relative simples changed")
            recorded_moves = {
                canonical_move(
                    move["left_multiplicities"], move["right_multiplicities"]
                ): move
                for move in certificate["markov_moves"]
            }
            expected_moves = {
                canonical_move(left, right) for left, right in basis
            }
            if set(recorded_moves) != expected_moves:
                raise AssertionError(f"row {row_position}: Markov basis changed")

            for move_key, move in recorded_moves.items():
                left_multiplicities = tuple(move["left_multiplicities"])
                right_multiplicities = tuple(move["right_multiplicities"])
                left = atomic_module_type(
                    left_multiplicities, simples, len(indecomposables)
                )
                right = atomic_module_type(
                    right_multiplicities, simples, len(indecomposables)
                )
                current = left
                exact_path = move.get("exact_path")
                if exact_path is None:
                    raise AssertionError(f"row {row_position}: path was not recorded")
                for step in exact_path:
                    source = tuple(step["from"])
                    target = tuple(step["to"])
                    middle, submodule, quotient = (
                        tuple(module_type) for module_type in step["exact"]
                    )
                    if source != current:
                        raise AssertionError(f"row {row_position}: discontinuous path")
                    ends = add_types(submodule, quotient)
                    if {source, target} != {middle, ends}:
                        raise AssertionError(f"row {row_position}: malformed exact move")
                    if (
                        support_mask(middle) & ~category
                        or support_mask(submodule) & ~category
                        or support_mask(quotient) & ~category
                    ):
                        raise AssertionError(f"row {row_position}: move leaves category")
                    if middle not in exact_cache:
                        middle_module = module_of(indecomposables, middle)
                        exact_cache[middle] = {
                            (
                                type_of(indecomposables, inclusion.source),
                                type_of(indecomposables, inclusion.cokernel()),
                            )
                            for inclusion in middle_module.all_submodules().flattened
                            if not inclusion.source.is_zero
                            and not inclusion.cokernel().is_zero
                        }
                    if (submodule, quotient) not in exact_cache[middle]:
                        raise AssertionError(f"row {row_position}: exact move is not exact")
                    current = target
                    verified_exact_steps += 1
                if current != right:
                    raise AssertionError(f"row {row_position}: path has wrong endpoint")
                verified_relations += 1

        if set(certificate_by_mask) != expected_nontrivial_masks:
            raise AssertionError(f"row {row_position}: extra category certificate")
        if row["markov_relation_count"] != sum(
            len(certificate["markov_moves"])
            for certificate in row["markov_certificates"]
        ):
            raise AssertionError(f"row {row_position}: relation count mismatch")
        print(
            {
                "verified_row": row_position,
                "of": len(rows),
                "case": row["case"],
                "opposite": row["opposite"],
            },
            flush=True,
        )

    if verified_relations != sum(row["markov_relation_count"] for row in rows):
        raise AssertionError("global relation count mismatch")
    print(
        {
            "certificate_verified": True,
            "side_count": len(rows),
            "markov_relations": verified_relations,
            "exact_path_steps": verified_exact_steps,
        },
        flush=True,
    )


def run(
    case_name: str,
    max_length: int,
    simple_collisions_only: bool,
    atomic_fibers: int | None,
    markov_fibers: bool,
    opposite: bool,
) -> None:
    config = CASES[case_name]
    if opposite and "brauer" not in config:
        config = op_cfg(config)
    algebra = build_algebra(config)
    indecomposables, complete = enumerate_ind_by_knitting(algebra, cap=100)
    dimensions = [tuple(int(x) for x in module.dimension_vector) for module in indecomposables]
    lengths = [sum(vector) for vector in dimensions]
    classes = torsion_free_classes(indecomposables)
    indecomposable_quotients = [
        quotient_types(indecomposables, module) for module in indecomposables
    ]

    summary = {
        "case": case_name,
        "opposite": opposite,
        "complete": complete,
        "indecomposable_count": len(indecomposables),
        "dimensions": dimensions,
        "torsion_free_class_count": len(classes),
    }
    if markov_fibers:
        print(summary, flush=True)
        split_cache = {}
        relation_count = 0
        nontrivial_category_count = 0
        checked_fibers = 0
        for category_position, category in enumerate(classes, start=1):
            simples = relative_simples(category, indecomposable_quotients)
            simple_dimensions = [dimensions[index] for index in simples]
            basis = markov_basis(simple_dimensions)
            if basis:
                nontrivial_category_count += 1
            for left_multiplicities, right_multiplicities in basis:
                relation_count += 1
                left = atomic_module_type(
                    left_multiplicities, simples, len(indecomposables)
                )
                right = atomic_module_type(
                    right_multiplicities, simples, len(indecomposables)
                )
                target = dimension_of(simple_dimensions, left_multiplicities)
                assert target == dimension_of(simple_dimensions, right_multiplicities)
                fiber, component, adjacency, edge_data = exact_fiber_components(
                    category,
                    target,
                    indecomposables,
                    dimensions,
                    split_cache,
                )
                checked_fibers += 1
                if component[left] != component[right]:
                    print(
                        {
                            "markov_counterexample": True,
                            "category_position": category_position,
                            "category_mask": category,
                            "category_indices": [
                                index
                                for index in range(len(indecomposables))
                                if category >> index & 1
                            ],
                            "simple_indices": simples,
                            "simple_dimensions": simple_dimensions,
                            "left_multiplicities": left_multiplicities,
                            "right_multiplicities": right_multiplicities,
                            "target_dimension": target,
                            "fiber_size": len(fiber),
                            "component_count": len(set(component.values())),
                            "left": left,
                            "right": right,
                        },
                        flush=True,
                    )
                    return
            if category_position % 100 == 0:
                print(
                    {
                        "category_progress": category_position,
                        "of": len(classes),
                        "markov_relations": relation_count,
                        "split_cache_size": len(split_cache),
                    },
                    flush=True,
                )
        print(
            {
                "markov_counterexample": False,
                "category_count": len(classes),
                "nontrivial_markov_category_count": nontrivial_category_count,
                "markov_relation_count": relation_count,
                "checked_fiber_count": checked_fibers,
                "split_cache_size": len(split_cache),
            },
            flush=True,
        )
        return

    if atomic_fibers is not None:
        print(summary, flush=True)
        split_cache = {}
        dependent_categories = 0
        candidate_fibers = 0
        for category in classes:
            simples = relative_simples(category, indecomposable_quotients)
            simple_dimensions = [dimensions[index] for index in simples]
            if rational_rank(simple_dimensions) == len(simples):
                continue
            dependent_categories += 1
            candidates = atomic_types_up_to(
                simples,
                simple_dimensions,
                len(indecomposables),
                atomic_fibers,
            )
            for target, atomic_types in sorted(
                candidates.items(), key=lambda item: (sum(item[0]), item[0])
            ):
                candidate_fibers += 1
                fiber, component, adjacency, edge_data = exact_fiber_components(
                    category,
                    target,
                    indecomposables,
                    dimensions,
                    split_cache,
                )
                for left, right in itertools.combinations(atomic_types, 2):
                    if component[left] == component[right]:
                        continue
                    print(
                        {
                            "noninjective_atomic_fiber": True,
                            "category_mask": category,
                            "category_indices": [
                                index
                                for index in range(len(indecomposables))
                                if category >> index & 1
                            ],
                            "simple_indices": simples,
                            "simple_dimensions": simple_dimensions,
                            "target_dimension": target,
                            "fiber_size": len(fiber),
                            "component_count": len(set(component.values())),
                            "left": left,
                            "right": right,
                        },
                        flush=True,
                    )
                    return
        print(
            {
                "noninjective_atomic_fiber": False,
                "max_atoms": atomic_fibers,
                "dependent_category_count": dependent_categories,
                "candidate_fiber_count": candidate_fibers,
                "split_cache_size": len(split_cache),
            },
            flush=True,
        )
        return

    if simple_collisions_only:
        print(summary, flush=True)
        collision_count = 0
        dependent_count = 0
        for category in classes:
            simples = relative_simples(category, indecomposable_quotients)
            simple_dimensions = [dimensions[index] for index in simples]
            if rational_rank(simple_dimensions) < len(simples):
                dependent_count += 1
            by_dimension = collections.defaultdict(list)
            for index in simples:
                by_dimension[dimensions[index]].append(index)
            collisions = {
                dimension: indices
                for dimension, indices in by_dimension.items()
                if len(indices) > 1
            }
            if collisions:
                collision_count += 1
                print(
                    {
                        "simple_collision": True,
                        "category_mask": category,
                        "category_indices": [
                            index
                            for index in range(len(indecomposables))
                            if category >> index & 1
                        ],
                        "simple_indices": simples,
                        "simple_dimensions": simple_dimensions,
                        "collisions": collisions,
                    },
                    flush=True,
                )
        print(
            {
                "simple_collision_category_count": collision_count,
                "dependent_simple_dimension_category_count": dependent_count,
            },
            flush=True,
        )
        return

    types = object_types(lengths, max_length)
    zero = tuple(0 for _ in indecomposables)

    splits = {}
    for position, middle_type in enumerate(types):
        if middle_type == zero:
            continue
        middle = module_of(indecomposables, middle_type)
        exact = set()
        for inclusion in middle.all_submodules().flattened:
            submodule = inclusion.source
            quotient = inclusion.cokernel()
            if submodule.is_zero or quotient.is_zero:
                continue
            exact.add(
                (
                    type_of(indecomposables, submodule),
                    type_of(indecomposables, quotient),
                )
            )
        splits[middle_type] = exact
        if position and position % 100 == 0:
            print({"precomputed": position, "of": len(types)}, flush=True)

    summary.update({"object_type_count": len(types), "max_length": max_length})
    print(summary, flush=True)

    for category in classes:
        simples = relative_simples(category, indecomposable_quotients)
        simple_dims = [dimensions[index] for index in simples]
        if rational_rank(simple_dims) == len(simples):
            continue
        eligible, by_dimension, component, adjacency, edge_data = components_for_category(
            category, types, dimensions, splits
        )
        eligible_set = set(eligible)
        for fiber in by_dimension.values():
            for left, right in itertools.combinations(fiber, 2):
                if component[left] == component[right]:
                    continue
                for stabilizer in eligible:
                    left_sum = add_types(left, stabilizer)
                    right_sum = add_types(right, stabilizer)
                    if left_sum not in eligible_set or right_sum not in eligible_set:
                        continue
                    if component[left_sum] != component[right_sum]:
                        continue
                    print(
                        {
                            "witness": True,
                            "category_mask": category,
                            "category_indices": [i for i in range(len(indecomposables)) if category >> i & 1],
                            "simple_indices": simples,
                            "simple_dimensions": simple_dims,
                            "left": left,
                            "right": right,
                            "stabilizer": stabilizer,
                            "stable_path": shortest_path(left_sum, right_sum, adjacency, edge_data),
                        },
                        flush=True,
                    )
                    return
        print(
            {
                "dependent_category_checked": category,
                "simple_indices": simples,
                "simple_dimensions": simple_dims,
            },
            flush=True,
        )
    print({"witness": False}, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("case", nargs="?", choices=sorted(CASES))
    parser.add_argument("--max-length", type=int, default=6)
    parser.add_argument("--simple-collisions-only", action="store_true")
    parser.add_argument(
        "--atomic-fibers",
        type=int,
        metavar="MAX_ATOMS",
        help="test exact fibers of atomic dependencies up to this many atoms",
    )
    parser.add_argument(
        "--markov-fibers",
        action="store_true",
        help="decide cancellativity by checking a Markov basis in exact fibers",
    )
    parser.add_argument("--opposite", action="store_true")
    parser.add_argument(
        "--battery",
        action="store_true",
        help="run the durable both-sided GF(2) battery and write its certificate",
    )
    parser.add_argument(
        "--family-strata",
        action="store_true",
        help="run the closed Brauer and radical-square-zero family strata",
    )
    parser.add_argument(
        "--resume",
        action="store_true",
        help="resume a checkpointed --family-strata certificate",
    )
    parser.add_argument(
        "--out-json",
        type=Path,
        help="certificate output (defaults depend on --battery/--family-strata)",
    )
    parser.add_argument(
        "--verify-json",
        type=Path,
        help="verify a completed positive battery certificate",
    )
    args = parser.parse_args()
    if args.verify_json is not None:
        if args.case is not None or args.battery or args.family_strata:
            parser.error(
                "--verify-json cannot be combined with a case, --battery, "
                "or --family-strata"
            )
        verify_certificate(args.verify_json)
        raise SystemExit(0)
    if args.family_strata:
        if args.case is not None or args.battery:
            parser.error(
                "--family-strata cannot be combined with a case or --battery"
            )
        family_output = args.out_json or (
            ROOT
            / "data/grothendieck-monoid-cancellation"
            / "family_strata_markov_f2.json"
        )
        run_family_strata(family_output, args.resume)
        raise SystemExit(0)
    if args.battery:
        if args.case is not None:
            parser.error("the positional case cannot be combined with --battery")
        if args.resume:
            parser.error("--resume is currently only supported by --family-strata")
        battery_output = args.out_json or (
            ROOT
            / "data/grothendieck-monoid-cancellation"
            / "markov_fiber_census_f2.json"
        )
        run_battery(battery_output)
        raise SystemExit(0)
    if args.resume:
        parser.error("--resume requires --family-strata")
    if args.case is None:
        parser.error("provide a case or use --battery")
    run(
        args.case,
        args.max_length,
        args.simple_collisions_only,
        args.atomic_fibers,
        args.markov_fibers,
        args.opposite,
    )
