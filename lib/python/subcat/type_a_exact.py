"""Finite exact-category calculations for interval modules of a type-A quiver.

The implementation uses the standard interval representatives over GF(2), but
the outputs are field-independent.  For a type-A quiver, Hom and Ext^1 between
indecomposable interval modules have dimension at most one.  Thus a map from or
to an additive generator is determined, up to automorphisms and zero summands,
by the set of indecomposable summands on which it is nonzero.  Enumerating those
sets handles arbitrary finite direct sums, including repeated summands.

Conventions match the relative-program ledger: right modules over kQ, with an
arrow i -> j represented by a linear map M_i -> M_j.  A ``Production`` records
an admissible epi/mono whose middle-term indecomposable support is ``premise``
and whose indecomposable quotient/kernel is ``root``.  ``complement`` records
the kernel/cokernel multiplicities and permits restriction to an induced exact
subcategory.

The linear-algebra and interval-representation core is promoted from the
archived ``exact_structure_interpolation_small.py`` engine; kernel/cokernel and
joint-map enumeration are shared here for later relative exact-category work.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass
from fractions import Fraction
from functools import cached_property


def rref_gf2(rows: list[list[int]], ncols: int) -> tuple[list[list[int]], list[int]]:
    """Reduced row basis and pivot columns over GF(2)."""
    basis: list[list[int]] = []
    pivots: list[int] = []
    for original in rows:
        row = original[:]
        for vector, pivot in zip(basis, pivots):
            if row[pivot]:
                row = [x ^ y for x, y in zip(row, vector)]
        pivot = next((i for i, x in enumerate(row) if x), None)
        if pivot is None:
            continue
        for i, vector in enumerate(basis):
            if vector[pivot]:
                basis[i] = [x ^ y for x, y in zip(vector, row)]
        basis.append(row)
        pivots.append(pivot)
        order = sorted(range(len(pivots)), key=pivots.__getitem__)
        basis = [basis[i] for i in order]
        pivots = [pivots[i] for i in order]
    if any(len(row) != ncols for row in basis):
        raise ValueError("row width does not match ncols")
    return basis, pivots


def rank_gf2(rows: list[list[int]], ncols: int) -> int:
    return len(rref_gf2(rows, ncols)[0])


def nullspace_gf2(rows: list[list[int]], ncols: int) -> list[list[int]]:
    basis, pivots = rref_gf2(rows, ncols)
    free = [j for j in range(ncols) if j not in pivots]
    result = []
    for column in free:
        vector = [0] * ncols
        vector[column] = 1
        for row, pivot in zip(basis, pivots):
            if row[column]:
                vector[pivot] = 1
        result.append(vector)
    return result


def inverse_gf2(matrix: list[list[int]]) -> list[list[int]]:
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise ValueError("matrix is not square")
    work = [row[:] + [int(i == j) for j in range(n)]
            for i, row in enumerate(matrix)]
    for column in range(n):
        pivot = next(row for row in range(column, n) if work[row][column])
        work[column], work[pivot] = work[pivot], work[column]
        for row in range(n):
            if row != column and work[row][column]:
                work[row] = [x ^ y for x, y in zip(work[row], work[column])]
    return [row[n:] for row in work]


def matrix_product(left: list[list[int]], right: list[list[int]]) -> list[list[int]]:
    if not left:
        return []
    if not right:
        return [[] for _ in left]
    return [
        [sum(left[i][k] * right[k][j] for k in range(len(right))) % 2
         for j in range(len(right[0]))]
        for i in range(len(left))
    ]


@dataclass
class Module:
    dims: list[int]
    mats: list[list[list[int]]]
    name: str

    @property
    def total_dimension(self) -> int:
        return sum(self.dims)


@dataclass(frozen=True)
class Production:
    premise: frozenset[int]
    root: int
    complement: tuple[int, ...]


def arrows_of(orientation: str) -> list[tuple[int, int]]:
    """Return zero-based arrows; R means i -> i+1 and L means i+1 -> i."""
    if any(direction not in "RL" for direction in orientation):
        raise ValueError("orientation must contain only R and L")
    return [
        (i, i + 1) if direction == "R" else (i + 1, i)
        for i, direction in enumerate(orientation)
    ]


def interval_module(
    vertex_count: int,
    arrows: list[tuple[int, int]],
    left: int,
    right: int,
) -> Module:
    dims = [int(left <= vertex + 1 <= right) for vertex in range(vertex_count)]
    mats = []
    for source, target in arrows:
        if dims[source] and dims[target]:
            mats.append([[1]])
        else:
            mats.append([[0] * dims[source] for _ in range(dims[target])])
    return Module(dims, mats, f"M[{left},{right}]")


def hom_basis(
    source: Module,
    target: Module,
    arrows: list[tuple[int, int]],
) -> list[list[list[list[int]]]]:
    """A basis of Hom(source,target), as matrices at every vertex."""
    variables: dict[tuple[int, int, int], int] = {}
    variable_count = 0
    for vertex in range(len(source.dims)):
        for row in range(target.dims[vertex]):
            for column in range(source.dims[vertex]):
                variables[(vertex, row, column)] = variable_count
                variable_count += 1
    equations: list[list[int]] = []
    for arrow_index, (arrow_source, arrow_target) in enumerate(arrows):
        for row in range(target.dims[arrow_target]):
            for column in range(source.dims[arrow_source]):
                equation = [0] * variable_count
                for middle in range(source.dims[arrow_target]):
                    if source.mats[arrow_index][middle][column]:
                        equation[variables[(arrow_target, row, middle)]] ^= 1
                for middle in range(target.dims[arrow_source]):
                    if target.mats[arrow_index][row][middle]:
                        equation[variables[(arrow_source, middle, column)]] ^= 1
                equations.append(equation)
    solutions = nullspace_gf2(equations, variable_count) if variable_count else []
    result = []
    for solution in solutions:
        result.append([
            [
                [solution[variables[(vertex, row, column)]]
                 for column in range(source.dims[vertex])]
                for row in range(target.dims[vertex])
            ]
            for vertex in range(len(source.dims))
        ])
    return result


def direct_sum(
    modules: list[Module],
    vertex_count: int,
    arrows: list[tuple[int, int]],
) -> Module:
    dims = [sum(module.dims[vertex] for module in modules)
            for vertex in range(vertex_count)]
    mats = []
    for arrow_index, (source, target) in enumerate(arrows):
        matrix = [[0] * dims[source] for _ in range(dims[target])]
        row_offset = column_offset = 0
        for module in modules:
            block = module.mats[arrow_index]
            for row in range(module.dims[target]):
                for column in range(module.dims[source]):
                    matrix[row_offset + row][column_offset + column] = block[row][column]
            row_offset += module.dims[target]
            column_offset += module.dims[source]
        mats.append(matrix)
    return Module(dims, mats, "direct_sum")


def _basis_complement(basis: list[list[int]], dimension: int) -> list[list[int]]:
    complement: list[list[int]] = []
    for coordinate in range(dimension):
        vector = [int(i == coordinate) for i in range(dimension)]
        if rank_gf2(basis + complement + [vector], dimension) > len(basis) + len(complement):
            complement.append(vector)
    return complement


def kernel_module(
    morphism: list[list[list[int]]],
    domain: Module,
    arrows: list[tuple[int, int]],
) -> Module:
    sections: list[list[list[int]]] = []
    coordinates: list[list[list[int]]] = []
    dims: list[int] = []
    for vertex, dimension in enumerate(domain.dims):
        basis = nullspace_gf2(morphism[vertex], dimension)
        kernel_dimension = len(basis)
        columns = basis + _basis_complement(basis, dimension)
        change = [[columns[column][row] for column in range(dimension)]
                  for row in range(dimension)]
        inverse = inverse_gf2(change) if dimension else []
        sections.append([
            [basis[column][row] for column in range(kernel_dimension)]
            for row in range(dimension)
        ])
        coordinates.append(inverse[:kernel_dimension])
        dims.append(kernel_dimension)
    mats = [
        matrix_product(
            matrix_product(coordinates[target], domain.mats[arrow_index]),
            sections[source],
        )
        for arrow_index, (source, target) in enumerate(arrows)
    ]
    return Module(dims, mats, "kernel")


def cokernel_module(
    morphism: list[list[list[int]]],
    domain: Module,
    codomain: Module,
    arrows: list[tuple[int, int]],
) -> Module:
    sections: list[list[list[int]]] = []
    coordinates: list[list[list[int]]] = []
    dims: list[int] = []
    for vertex, dimension in enumerate(codomain.dims):
        image_columns = [
            [morphism[vertex][row][column] for row in range(dimension)]
            for column in range(domain.dims[vertex])
        ]
        basis: list[list[int]] = []
        for column in image_columns:
            if rank_gf2(basis + [column], dimension) > len(basis):
                basis.append(column)
        image_dimension = len(basis)
        complement = _basis_complement(basis, dimension)
        columns = basis + complement
        change = [[columns[column][row] for column in range(dimension)]
                  for row in range(dimension)]
        inverse = inverse_gf2(change) if dimension else []
        sections.append([
            [complement[column][row] for column in range(len(complement))]
            for row in range(dimension)
        ])
        coordinates.append(inverse[image_dimension:])
        dims.append(len(complement))
    mats = [
        matrix_product(
            matrix_product(coordinates[target], codomain.mats[arrow_index]),
            sections[source],
        )
        for arrow_index, (source, target) in enumerate(arrows)
    ]
    return Module(dims, mats, "cokernel")


def extension_representatives(
    quotient: Module,
    kernel: Module,
    arrows: list[tuple[int, int]],
) -> list[list[list[list[int]]]]:
    """Representatives of all nonzero Ext^1 classes for a hereditary quiver."""
    codomain_variables: dict[tuple[int, int, int], int] = {}
    codomain_dimension = 0
    for arrow_index, (source, target) in enumerate(arrows):
        for row in range(kernel.dims[target]):
            for column in range(quotient.dims[source]):
                codomain_variables[(arrow_index, row, column)] = codomain_dimension
                codomain_dimension += 1
    domain_variables: dict[tuple[int, int, int], int] = {}
    domain_dimension = 0
    for vertex in range(len(quotient.dims)):
        for row in range(kernel.dims[vertex]):
            for column in range(quotient.dims[vertex]):
                domain_variables[(vertex, row, column)] = domain_dimension
                domain_dimension += 1
    image_vectors = []
    for variable in range(domain_dimension):
        vertex, row0, column0 = next(
            key for key, value in domain_variables.items() if value == variable
        )
        vector = [0] * codomain_dimension
        for arrow_index, (source, target) in enumerate(arrows):
            if source == vertex:
                for row in range(kernel.dims[target]):
                    if kernel.mats[arrow_index][row][row0]:
                        vector[codomain_variables[(arrow_index, row, column0)]] ^= 1
            if target == vertex:
                for column in range(quotient.dims[source]):
                    if quotient.mats[arrow_index][column0][column]:
                        vector[codomain_variables[(arrow_index, row0, column)]] ^= 1
        image_vectors.append(vector)
    _, pivots = rref_gf2(image_vectors, codomain_dimension)
    free = [column for column in range(codomain_dimension) if column not in pivots]
    representatives = []
    for size in range(1, len(free) + 1):
        for chosen in itertools.combinations(free, size):
            vector = [0] * codomain_dimension
            for column in chosen:
                vector[column] = 1
            representatives.append([
                [
                    [vector[codomain_variables[(arrow_index, row, column)]]
                     for column in range(quotient.dims[source])]
                    for row in range(kernel.dims[target])
                ]
                for arrow_index, (source, target) in enumerate(arrows)
            ])
    return representatives


def extension_middle(
    quotient: Module,
    kernel: Module,
    cocycle: list[list[list[int]]],
    arrows: list[tuple[int, int]],
) -> Module:
    dims = [kernel.dims[vertex] + quotient.dims[vertex]
            for vertex in range(len(quotient.dims))]
    mats = []
    for arrow_index, (source, target) in enumerate(arrows):
        matrix = [[0] * dims[source] for _ in range(dims[target])]
        for row in range(kernel.dims[target]):
            for column in range(kernel.dims[source]):
                matrix[row][column] = kernel.mats[arrow_index][row][column]
            for column in range(quotient.dims[source]):
                matrix[row][kernel.dims[source] + column] = cocycle[arrow_index][row][column]
        for row in range(quotient.dims[target]):
            for column in range(quotient.dims[source]):
                matrix[kernel.dims[target] + row][kernel.dims[source] + column] = (
                    quotient.mats[arrow_index][row][column]
                )
        mats.append(matrix)
    return Module(dims, mats, "extension_middle")


class TypeAIntervalCategory:
    """The indecomposable interval model of right modules over a type-A quiver."""

    def __init__(self, vertex_count: int, orientation: str):
        if len(orientation) != vertex_count - 1:
            raise ValueError("orientation length must be vertex_count - 1")
        self.vertex_count = vertex_count
        self.orientation = orientation
        self.arrows = arrows_of(orientation)
        self.names = tuple(
            (left, right)
            for left in range(1, vertex_count + 1)
            for right in range(left, vertex_count + 1)
        )
        self.index = {name: i for i, name in enumerate(self.names)}
        self.indec = tuple(
            interval_module(vertex_count, self.arrows, *name) for name in self.names
        )
        self.hom = {
            (source, target): hom_basis(
                self.indec[source], self.indec[target], self.arrows
            )
            for source in range(len(self.indec))
            for target in range(len(self.indec))
        }
        if max(map(len, self.hom.values()), default=0) > 1:
            raise AssertionError("type-A interval Hom dimension exceeded one")
        self.hom_dimension_matrix = [
            [len(self.hom[(source, target)]) for target in range(len(self.indec))]
            for source in range(len(self.indec))
        ]

    @property
    def indecomposable_count(self) -> int:
        return len(self.indec)

    def format_name(self, index: int) -> str:
        left, right = self.names[index]
        return f"[{left},{right}]"

    def format_set(self, indices: frozenset[int]) -> list[str]:
        return [self.format_name(index) for index in sorted(indices)]

    def fac_member(self, sources: frozenset[int], target: int) -> bool:
        module = self.indec[target]
        for vertex, dimension in enumerate(module.dims):
            if not dimension:
                continue
            vectors: list[list[int]] = []
            for source in sources:
                source_module = self.indec[source]
                for morphism in self.hom[(source, target)]:
                    for column in range(source_module.dims[vertex]):
                        vectors.append([
                            morphism[vertex][row][column] for row in range(dimension)
                        ])
            for arrow_index, (_, arrow_target) in enumerate(self.arrows):
                if arrow_target == vertex:
                    arrow_matrix = module.mats[arrow_index]
                    for column in range(len(arrow_matrix[0]) if arrow_matrix else 0):
                        vectors.append([row[column] for row in arrow_matrix])
            if rank_gf2(vectors, dimension) < dimension:
                return False
        return True

    def decompose(self, module: Module) -> tuple[int, ...]:
        hom_to_module = [
            len(hom_basis(source, module, self.arrows)) for source in self.indec
        ]
        count = self.indecomposable_count
        matrix = [
            [Fraction(self.hom_dimension_matrix[row][column]) for column in range(count)]
            + [Fraction(hom_to_module[row])]
            for row in range(count)
        ]
        for column in range(count):
            pivot = next(row for row in range(column, count) if matrix[row][column])
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            factor = matrix[column][column]
            matrix[column] = [entry / factor for entry in matrix[column]]
            for row in range(count):
                if row != column and matrix[row][column]:
                    factor = matrix[row][column]
                    matrix[row] = [
                        entry - factor * pivot_entry
                        for entry, pivot_entry in zip(matrix[row], matrix[column])
                    ]
        multiplicities = tuple(int(matrix[i][count]) for i in range(count))
        if any(matrix[i][count].denominator != 1 or matrix[i][count] < 0
               for i in range(count)):
            raise AssertionError("invalid Krull-Schmidt decomposition")
        if sum(mult * indec.total_dimension
               for mult, indec in zip(multiplicities, self.indec)) != module.total_dimension:
            raise AssertionError("decomposition has the wrong dimension")
        return multiplicities

    @cached_property
    def extension_middles(self) -> dict[tuple[int, int], tuple[tuple[int, ...], ...]]:
        result = {}
        for kernel in range(self.indecomposable_count):
            for quotient in range(self.indecomposable_count):
                middles = []
                for cocycle in extension_representatives(
                    self.indec[quotient], self.indec[kernel], self.arrows
                ):
                    middle = extension_middle(
                        self.indec[quotient], self.indec[kernel], cocycle, self.arrows
                    )
                    middles.append(self.decompose(middle))
                result[(kernel, quotient)] = tuple(middles)
        return result

    def _sum_to_target_morphism(
        self, sources: tuple[int, ...], target: int
    ) -> tuple[Module, list[list[list[int]]]]:
        domain = direct_sum(
            [self.indec[source] for source in sources], self.vertex_count, self.arrows
        )
        morphism = []
        for vertex in range(self.vertex_count):
            rows = []
            for row in range(self.indec[target].dims[vertex]):
                joined = []
                for source in sources:
                    joined.extend(self.hom[(source, target)][0][vertex][row])
                rows.append(joined)
            morphism.append(rows)
        return domain, morphism

    def _source_to_sum_morphism(
        self, source: int, targets: tuple[int, ...]
    ) -> tuple[Module, list[list[list[int]]]]:
        codomain = direct_sum(
            [self.indec[target] for target in targets], self.vertex_count, self.arrows
        )
        morphism = []
        for vertex in range(self.vertex_count):
            rows = []
            for target in targets:
                rows.extend(self.hom[(source, target)][0][vertex])
            morphism.append(rows)
        return codomain, morphism

    @cached_property
    def deflation_productions(self) -> frozenset[Production]:
        result = set()
        for root in range(self.indecomposable_count):
            possible = [
                source for source in range(self.indecomposable_count)
                if source != root and self.hom[(source, root)]
            ]
            for size in range(1, len(possible) + 1):
                for sources in itertools.combinations(possible, size):
                    domain, morphism = self._sum_to_target_morphism(sources, root)
                    if any(
                        rank_gf2(morphism[vertex], domain.dims[vertex])
                        < self.indec[root].dims[vertex]
                        for vertex in range(self.vertex_count)
                    ):
                        continue
                    kernel = kernel_module(morphism, domain, self.arrows)
                    result.add(Production(
                        frozenset(sources), root, self.decompose(kernel)
                    ))
        return frozenset(result)

    @cached_property
    def inflation_productions(self) -> frozenset[Production]:
        result = set()
        for root in range(self.indecomposable_count):
            possible = [
                target for target in range(self.indecomposable_count)
                if target != root and self.hom[(root, target)]
            ]
            for size in range(1, len(possible) + 1):
                for targets in itertools.combinations(possible, size):
                    codomain, morphism = self._source_to_sum_morphism(root, targets)
                    if any(
                        rank_gf2(morphism[vertex], self.indec[root].dims[vertex])
                        < self.indec[root].dims[vertex]
                        for vertex in range(self.vertex_count)
                    ):
                        continue
                    cokernel = cokernel_module(
                        morphism, self.indec[root], codomain, self.arrows
                    )
                    result.add(Production(
                        frozenset(targets), root, self.decompose(cokernel)
                    ))
        return frozenset(result)


def restrict_productions(
    productions: frozenset[Production], objects: frozenset[int]
) -> frozenset[Production]:
    """Keep precisely the conflations lying in the induced exact category."""
    return frozenset(
        production
        for production in productions
        if production.root in objects
        and production.premise <= objects
        and all(
            multiplicity == 0 or index in objects
            for index, multiplicity in enumerate(production.complement)
        )
    )


def minimal_implications(
    productions: frozenset[Production],
) -> tuple[tuple[frozenset[int], int], ...]:
    """Remove premise-redundant Horn implications, forgetting complements."""
    pairs = {(production.premise, production.root) for production in productions}
    minimal = [
        (premise, root)
        for premise, root in pairs
        if not any(other < premise and other_root == root
                   for other, other_root in pairs)
    ]
    return tuple(sorted(minimal, key=lambda item: (item[1], len(item[0]), sorted(item[0]))))


def closed_family(
    objects: frozenset[int], productions: frozenset[Production]
) -> tuple[frozenset[int], ...]:
    implications = minimal_implications(productions)
    members = sorted(objects)
    family = []
    for size in range(len(members) + 1):
        for chosen in itertools.combinations(members, size):
            subset = frozenset(chosen)
            if all(not (premise <= subset) or root in subset
                   for premise, root in implications):
                family.append(subset)
    return tuple(family)


def rank_profile(
    family: tuple[frozenset[int], ...], ground_set_size: int
) -> tuple[int, ...]:
    return tuple(
        sum(len(member) == rank for member in family)
        for rank in range(ground_set_size + 1)
    )
