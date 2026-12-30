"""Explore two-term simple-minded mutations while their labels are rigid absolute bricks.

A same-sign orthogonal pair with Ext¹ of dimension at least two is returned as a
witness instead of being mutated. For a completed component the return value
contains every module, signed heart, adjacent heart, and ordered local update.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from typing import Any

import qpa


@dataclass
class MutationGraph:
    modules: dict[int, Any]
    states: list[tuple[int, ...]]
    neighbors: list[list[int]]
    updates: dict[tuple[int, int], int]
    space_counts: Counter
    shifted_standard_index: int


@dataclass
class OrthogonalExtensionPair:
    source: Any
    target: Any
    ext_dimension: int


class _PairFound(Exception):
    def __init__(self, pair):
        self.pair = pair


class _MutationCatalog:
    def __init__(self):
        self.modules = {}
        self.by_dimension = defaultdict(list)
        self.updates = {}
        self.spaces = Counter()

    def label(self, module):
        dim = tuple(module.dimension_vector)
        for label in self.by_dimension[dim]:
            if self.modules[label].isomorphic_to(module):
                return label
        if len(module.hom_basis_to(module)) != 1 or module.ext1_dimension(module) != 0:
            raise ValueError(f"Expected a rigid absolute brick at {dim}")
        label = len(self.modules) + 1
        self.modules[label] = module
        self.by_dimension[dim].append(label)
        return label

    def same_sign_update(self, pivot, other):
        pivot_module = self.modules[abs(pivot)]
        other_module = self.modules[abs(other)]
        if pivot_module.hom_basis_to(other_module) or other_module.hom_basis_to(pivot_module):
            raise ValueError(f"Nonorthogonal simples of the same sign at {(pivot, other)}")
        source, target = (
            (other_module, pivot_module) if pivot > 0 else (pivot_module, other_module)
        )
        ext = source.ext1(target)
        self.spaces[f"ext_{ext.dimension}"] += 1
        if ext.dimension >= 2:
            raise _PairFound(OrthogonalExtensionPair(source, target, ext.dimension))
        if not ext.dimension:
            return other
        middle = ext.syzygy_inclusion.push_out_with(ext.basis[0])[0].range
        label = self.label(middle)
        return label if other > 0 else -label

    def opposite_sign_update(self, pivot, other):
        negative, positive = (
            (self.modules[-other], self.modules[pivot])
            if pivot > 0 else (self.modules[-pivot], self.modules[other])
        )
        basis = negative.hom_basis_to(positive) or []
        self.spaces[f"hom_{len(basis)}"] += 1
        if not basis:
            return other
        if len(basis) == 1:
            evaluation = basis[0]
        elif pivot > 0:
            copies = qpa.MatrixModule.direct_sum([positive] * len(basis))
            inclusions = copies.direct_sum_inclusions()
            evaluation = basis[0].compose(inclusions[0])
            for g, inc in zip(basis[1:], inclusions[1:], strict=True):
                evaluation = evaluation + g.compose(inc)
        else:
            copies = qpa.MatrixModule.direct_sum([negative] * len(basis))
            projections = copies.direct_sum_projections()
            evaluation = projections[0].compose(basis[0])
            for g, proj in zip(basis[1:], projections[1:], strict=True):
                evaluation = evaluation + proj.compose(g)
        kernel, cokernel = evaluation.kernel(), evaluation.cokernel()
        if kernel.is_zero == cokernel.is_zero:
            raise ValueError(f"Expected a proper injection or surjection at {(pivot, other)}")
        return self.label(cokernel) if kernel.is_zero else -self.label(kernel)

    def update(self, pivot, other):
        key = (pivot, other)
        if key not in self.updates:
            if (pivot > 0) == (other > 0):
                self.updates[key] = self.same_sign_update(pivot, other)
            else:
                self.updates[key] = self.opposite_sign_update(pivot, other)
        return self.updates[key]


def explore_rigid_simple_mutations(algebra) -> MutationGraph | OrthogonalExtensionPair:
    """Start at the simples and exhaust all two-term mutations, or exhibit an Ext pair."""
    catalog = _MutationCatalog()
    standard = tuple(sorted(catalog.label(m) for m in algebra.simple_modules()))
    rank = len(standard)
    states = [standard]
    indices = {standard: 0}
    neighbors = []
    try:
        for state in states:
            row = []
            for pivot in state:
                other_labels = [catalog.update(pivot, j) for j in state if j != pivot]
                adjacent = tuple(sorted([-pivot, *other_labels]))
                if len(set(map(abs, adjacent))) != rank:
                    raise ValueError(f"Repeated simple at {state}, pivot {pivot}")
                if adjacent not in indices:
                    indices[adjacent] = len(states)
                    states.append(adjacent)
                row.append(indices[adjacent])
            if len(set(row)) != rank:
                raise ValueError(f"Repeated neighbor at {state}")
            neighbors.append(row)
    except _PairFound as result:
        return result.pair
    for i, state in enumerate(states):
        for pivot, j in zip(state, neighbors[i], strict=True):
            if neighbors[j][states[j].index(-pivot)] != i:
                raise ValueError(f"Invalid reverse mutation from {i} to {j} at {pivot}")
    shifted = tuple(sorted(-i for i in standard))
    if shifted not in indices:
        raise ValueError("The shifted standard collection is absent")
    return MutationGraph(
        catalog.modules, states, neighbors, catalog.updates, catalog.spaces, indices[shifted]
    )
