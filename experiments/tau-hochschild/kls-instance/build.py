"""Construct and probe an explicit KLS algebra instance over a prime field.

This experimental program constructs the strong
exceptional-collection algebra Gamma and the four types of right Gamma
modules RHom(T,L) used by Kong--Liu--Shen.  QPA is responsible for quotient
algebras, modules, and resolutions; the code below only prepares exact
linear-system matrices on the blowup of P^2.
"""

from __future__ import annotations

import argparse
import math
import random
from dataclasses import dataclass

import qpa
from sympy import GF
from sympy.polys.matrices import DomainMatrix


VERTICES = ["o", *(f"e{i}" for i in range(1, 11)), "h", "q"]


def nullspace_mod(rows: list[list[int]], ncols: int, prime: int) -> list[list[int]]:
    """Return a row basis for the right nullspace over GF(prime)."""

    if not rows:
        return [[int(i == j) for j in range(ncols)] for i in range(ncols)]
    matrix = DomainMatrix.from_list(
        [[entry % prime for entry in row] for row in rows], GF(prime)
    )
    basis = matrix.nullspace().to_list()
    return [[int(entry) % prime for entry in row] for row in basis]


def rank_mod(rows: list[list[int]], prime: int) -> int:
    if not rows:
        return 0
    matrix = DomainMatrix.from_list(
        [[entry % prime for entry in row] for row in rows], GF(prime)
    )
    return matrix.rank()


def add_to_row_echelon(
    echelon: dict[int, list[int]], row: list[int], prime: int
) -> bool:
    """Add a row to a small incremental GF(prime) row basis."""

    reduced = [entry % prime for entry in row]
    for pivot in sorted(echelon):
        scale = reduced[pivot]
        if not scale:
            continue
        basis_row = echelon[pivot]
        reduced = [
            (entry - scale * basis_entry) % prime
            for entry, basis_entry in zip(reduced, basis_row, strict=True)
        ]
    try:
        pivot = next(index for index, entry in enumerate(reduced) if entry)
    except StopIteration:
        return False
    inverse = pow(reduced[pivot], -1, prime)
    echelon[pivot] = [(inverse * entry) % prime for entry in reduced]
    return True


def inverse_mod(matrix: list[list[int]], prime: int) -> list[list[int]]:
    """Invert a small square matrix over GF(prime)."""

    n = len(matrix)
    work = [
        [entry % prime for entry in row]
        + [int(i == j) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for column in range(n):
        pivot = next(row for row in range(column, n) if work[row][column])
        work[column], work[pivot] = work[pivot], work[column]
        scale = pow(work[column][column], -1, prime)
        work[column] = [(scale * entry) % prime for entry in work[column]]
        for row in range(n):
            if row == column or not work[row][column]:
                continue
            scale = work[row][column]
            work[row] = [
                (left - scale * right) % prime
                for left, right in zip(work[row], work[column], strict=True)
            ]
    return [row[n:] for row in work]


def row_times_matrix(
    row: list[int], matrix: list[list[int]], prime: int
) -> list[int]:
    if not matrix:
        return []
    return [
        sum(row[index] * matrix[index][column] for index in range(len(row)))
        % prime
        for column in range(len(matrix[0]))
    ]


def monomials(degree: int) -> list[tuple[int, int]]:
    """Exponents (x,y); z has the complementary exponent."""

    return [
        (x_degree, y_degree)
        for x_degree in range(degree + 1)
        for y_degree in range(degree - x_degree + 1)
    ]


@dataclass(frozen=True)
class PlaneSystem:
    degree: int
    multiplicities: tuple[int, ...]
    monomials: tuple[tuple[int, int], ...]
    basis: tuple[tuple[int, ...], ...]

    @property
    def dimension(self) -> int:
        return len(self.basis)


@dataclass(frozen=True)
class JetQuotient:
    """H^1 of a nonspecial fat-point ideal as a jet-space quotient."""

    degree: int
    multiplicities: tuple[int, ...]
    jet_labels: tuple[tuple[int, int, int], ...]
    rref_image: tuple[tuple[int, ...], ...]
    pivots: tuple[int, ...]
    quotient_positions: tuple[int, ...]

    @property
    def dimension(self) -> int:
        return len(self.quotient_positions)

    def reduce(self, vector: list[int], prime: int) -> list[int]:
        reduced = [entry % prime for entry in vector]
        for row, pivot in zip(self.rref_image, self.pivots, strict=True):
            coefficient = reduced[pivot]
            if coefficient:
                reduced = [
                    (left - coefficient * right) % prime
                    for left, right in zip(reduced, row, strict=True)
                ]
        return [reduced[position] for position in self.quotient_positions]


def plane_system(
    degree: int,
    multiplicities: list[int],
    points: list[tuple[int, int]],
    prime: int,
) -> PlaneSystem:
    mons = monomials(degree)
    rows: list[list[int]] = []
    for (point_x, point_y), multiplicity in zip(points, multiplicities, strict=True):
        for derivative_x in range(max(multiplicity, 0)):
            for derivative_y in range(max(multiplicity, 0) - derivative_x):
                rows.append(
                    [
                        (
                            math.comb(x_degree, derivative_x)
                            * math.comb(y_degree, derivative_y)
                            * pow(point_x, x_degree - derivative_x, prime)
                            * pow(point_y, y_degree - derivative_y, prime)
                        )
                        % prime
                        if x_degree >= derivative_x and y_degree >= derivative_y
                        else 0
                        for x_degree, y_degree in mons
                    ]
                )
    basis = nullspace_mod(rows, len(mons), prime)
    return PlaneSystem(
        degree,
        tuple(multiplicities),
        tuple(mons),
        tuple(tuple(row) for row in basis),
    )


def evaluation_matrix(
    degree: int,
    multiplicities: list[int],
    points: list[tuple[int, int]],
    prime: int,
) -> tuple[list[tuple[int, int, int]], list[list[int]]]:
    mons = monomials(degree)
    labels: list[tuple[int, int, int]] = []
    rows: list[list[int]] = []
    for point_index, ((point_x, point_y), multiplicity) in enumerate(
        zip(points, multiplicities, strict=True)
    ):
        for derivative_x in range(max(multiplicity, 0)):
            for derivative_y in range(max(multiplicity, 0) - derivative_x):
                labels.append((point_index, derivative_x, derivative_y))
                rows.append(
                    [
                        (
                            math.comb(x_degree, derivative_x)
                            * math.comb(y_degree, derivative_y)
                            * pow(point_x, x_degree - derivative_x, prime)
                            * pow(point_y, y_degree - derivative_y, prime)
                        )
                        % prime
                        if x_degree >= derivative_x and y_degree >= derivative_y
                        else 0
                        for x_degree, y_degree in mons
                    ]
                )
    return labels, rows


def jet_quotient(
    degree: int,
    multiplicities: list[int],
    points: list[tuple[int, int]],
    prime: int,
) -> JetQuotient:
    labels, evaluation = evaluation_matrix(degree, multiplicities, points, prime)
    # The column space of evaluation is the row space of its transpose.
    transposed = [list(row) for row in zip(*evaluation, strict=True)]
    matrix = DomainMatrix.from_list(transposed, GF(prime))
    rref, pivots = matrix.rref()
    rref_rows = [
        [int(entry) % prime for entry in row]
        for row in rref.to_list()[: len(pivots)]
    ]
    pivot_set = set(pivots)
    quotient_positions = [index for index in range(len(labels)) if index not in pivot_set]
    return JetQuotient(
        degree,
        tuple(multiplicities),
        tuple(labels),
        tuple(tuple(row) for row in rref_rows),
        tuple(pivots),
        tuple(quotient_positions),
    )


def jet_multiplication_coordinates(
    source: JetQuotient,
    target: JetQuotient,
    polynomial: dict[tuple[int, int], int],
    points: list[tuple[int, int]],
    prime: int,
) -> list[list[int]]:
    """Induced H^1 map, as a row-action matrix source -> target."""

    target_positions = {label: index for index, label in enumerate(target.jet_labels)}
    rows: list[list[int]] = []
    for source_position in source.quotient_positions:
        point_index, derivative_x, derivative_y = source.jet_labels[source_position]
        point_x, point_y = points[point_index]
        image = [0] * len(target.jet_labels)
        # Source basis vector is the coefficient of dx^a dy^b in a jet.
        # Multiplication convolves it with the Taylor coefficients of the
        # homogeneous polynomial in the affine z=1 chart.
        for (poly_x, poly_y), coefficient in polynomial.items():
            for extra_x in range(poly_x + 1):
                for extra_y in range(poly_y + 1):
                    target_label = (
                        point_index,
                        derivative_x + extra_x,
                        derivative_y + extra_y,
                    )
                    target_position = target_positions.get(target_label)
                    if target_position is None:
                        continue
                    taylor = (
                        coefficient
                        * math.comb(poly_x, extra_x)
                        * math.comb(poly_y, extra_y)
                        * pow(point_x, poly_x - extra_x, prime)
                        * pow(point_y, poly_y - extra_y, prime)
                    ) % prime
                    image[target_position] = (image[target_position] + taylor) % prime
        rows.append(target.reduce(image, prime))
    return rows


def jet_truncation_coordinates(
    source: JetQuotient, target: JetQuotient, prime: int
) -> list[list[int]]:
    """Map induced by including a stricter fat-point ideal in a looser one."""

    target_positions = {label: index for index, label in enumerate(target.jet_labels)}
    rows: list[list[int]] = []
    for source_position in source.quotient_positions:
        image = [0] * len(target.jet_labels)
        target_position = target_positions.get(source.jet_labels[source_position])
        if target_position is not None:
            image[target_position] = 1
        rows.append(target.reduce(image, prime))
    return rows


def pivot_columns(rows: list[list[int]], prime: int) -> list[int]:
    """Select linearly independent columns of a full-row-rank matrix."""

    if not rows:
        return []
    matrix = DomainMatrix.from_list(rows, GF(prime))
    _rref, pivots = matrix.rref()
    return list(pivots)


def multiplication_coordinates(
    source: PlaneSystem,
    target: PlaneSystem,
    polynomial: dict[tuple[int, int], int],
    prime: int,
) -> list[list[int]]:
    """Matrix of multiplication, with target coordinates in rows.

    The returned shape is ``dim(target) x dim(source)``.  This is also the
    row-action matrix for the dual map target^* -> source^*.
    """

    source_index = {monomial: index for index, monomial in enumerate(source.monomials)}
    target_index = {monomial: index for index, monomial in enumerate(target.monomials)}
    del source_index  # Kept conceptually to document the two ambient bases.

    target_basis = [list(row) for row in target.basis]
    pivots = pivot_columns(target_basis, prime)
    square = [[row[column] for column in pivots] for row in target_basis]
    square_inverse = inverse_mod(square, prime)

    columns: list[list[int]] = []
    for basis_row in source.basis:
        product = [0] * len(target.monomials)
        for source_position, (x_degree, y_degree) in enumerate(source.monomials):
            coefficient = basis_row[source_position]
            if not coefficient:
                continue
            for (extra_x, extra_y), extra_coefficient in polynomial.items():
                position = target_index[(x_degree + extra_x, y_degree + extra_y)]
                product[position] = (
                    product[position] + coefficient * extra_coefficient
                ) % prime
        restricted = [product[column] for column in pivots]
        coordinates = row_times_matrix(restricted, square_inverse, prime)
        reconstruction = [
            sum(coordinates[index] * target_basis[index][column] for index in range(len(coordinates)))
            % prime
            for column in range(len(target.monomials))
        ]
        if reconstruction != product:
            raise ValueError("multiplication left the target linear system")
        columns.append(coordinates)

    return [
        [columns[source_index][target_index] for source_index in range(source.dimension)]
        for target_index in range(target.dimension)
    ]


def nullspace_relations(
    coordinate_columns: list[list[int]], prime: int
) -> list[list[int]]:
    """Relations among vectors supplied as columns."""

    if not coordinate_columns:
        return []
    matrix_rows = [list(row) for row in zip(*coordinate_columns, strict=True)]
    return nullspace_mod(matrix_rows, len(coordinate_columns), prime)


def point_line_basis(point: tuple[int, int], prime: int) -> list[dict[tuple[int, int], int]]:
    """Two affine linear forms vanishing at (x,y)."""

    x_value, y_value = point
    return [
        {(1, 0): 1, (0, 0): -x_value % prime},
        {(0, 1): 1, (0, 0): -y_value % prime},
    ]


def add_relation(path_algebra, field, terms):
    relation = path_algebra.zero()
    for coefficient, term in terms:
        relation = relation + term.scale_left(field.element(coefficient % field.characteristic))
    return relation


def build_gamma(points: list[tuple[int, int]], prime: int):
    arrows = []
    for index in range(1, 11):
        arrows.append((f"e{index}", "o", f"s{index}"))
        arrows.extend(("h", f"e{index}", f"l{index}_{slot}") for slot in range(2))
    arrows.extend(("q", "h", name) for name in ("x", "y", "z"))
    quiver = qpa.Quiver(VERTICES, arrows)
    field = qpa.Field.prime(prime)
    path_algebra = qpa.PathAlgebra(field, quiver)

    line_vectors: list[list[int]] = []
    line_paths = []
    for index, point in enumerate(points, start=1):
        for slot, line in enumerate(point_line_basis(point, prime)):
            # Coordinates in [1,x,y].
            line_vectors.append(
                [line.get((0, 0), 0), line.get((1, 0), 0), line.get((0, 1), 0)]
            )
            line_paths.append(
                path_algebra.generator(f"l{index}_{slot}")
                * path_algebra.generator(f"s{index}")
            )
    line_kernel = nullspace_relations(line_vectors, prime)
    relations = [
        add_relation(
            path_algebra,
            field,
            [(coefficient, path) for coefficient, path in zip(row, line_paths, strict=True)],
        )
        for row in line_kernel
    ]

    coordinate_lines = {
        "x": {(1, 0): 1},
        "y": {(0, 1): 1},
        "z": {(0, 0): 1},
    }
    quadric_monomials = monomials(2)
    for index, point in enumerate(points, start=1):
        product_vectors: list[list[int]] = []
        product_paths = []
        for coordinate_name, coordinate_line in coordinate_lines.items():
            for slot, point_line in enumerate(point_line_basis(point, prime)):
                product = [0] * len(quadric_monomials)
                for (x1, y1), coefficient1 in coordinate_line.items():
                    for (x2, y2), coefficient2 in point_line.items():
                        product[quadric_monomials.index((x1 + x2, y1 + y2))] = (
                            product[quadric_monomials.index((x1 + x2, y1 + y2))]
                            + coefficient1 * coefficient2
                        ) % prime
                product_vectors.append(product)
                product_paths.append(
                    path_algebra.generator(coordinate_name)
                    * path_algebra.generator(f"l{index}_{slot}")
                )
        kernel = nullspace_relations(product_vectors, prime)
        if len(kernel) != 1:
            raise ValueError(f"expected one quadratic relation at e{index}, got {len(kernel)}")
        relations.append(
            add_relation(
                path_algebra,
                field,
                [
                    (coefficient, path)
                    for coefficient, path in zip(kernel[0], product_paths, strict=True)
                ],
            )
        )

    if len(relations) != 27:
        raise ValueError(f"expected 27 relations, got {len(relations)}")
    gamma = path_algebra.quotient(relations)
    if gamma.dimension() != "105":
        raise ValueError(f"expected dim Gamma=105, got {gamma.dimension()}")
    return gamma


def build_point_module(gamma, points: list[tuple[int, int]], prime: int):
    """RHom(T,k(x)) for the affine point x=(0,0), away from the blowups."""

    if (0, 0) in points:
        raise ValueError("the marked point must avoid the ten blowup points")
    actions: list[tuple[str, list[list[int]]]] = []
    for index, (point_x, point_y) in enumerate(points, start=1):
        actions.append((f"s{index}", [[1]]))
        actions.append((f"l{index}_0", [[-point_x % prime]]))
        actions.append((f"l{index}_1", [[-point_y % prime]]))
    actions.extend((name, [[value]]) for name, value in (("x", 0), ("y", 0), ("z", 1)))
    return gamma.module_from_integer_matrices([1] * len(VERTICES), actions)


def system_data(kind: str, special_index: int | None = None):
    """Return degree and multiplicities for K-L at the O vertex."""

    if kind == "d":
        assert special_index is not None
        multiplicities = [1] * 10
        multiplicities[special_index - 1] = 0
        return 3, multiplicities
    if kind == "f":
        return 16, [5] * 10
    if kind == "2f":
        return 35, [11] * 10
    raise ValueError(kind)


def build_rhom_module(
    gamma,
    points: list[tuple[int, int]],
    prime: int,
    kind: str,
    special_index: int | None = None,
):
    if kind == "o":
        return gamma.module_from_integer_matrices([1] + [0] * 12, [])

    base_degree, base_multiplicities = system_data(kind, special_index)
    systems: dict[str, PlaneSystem] = {}
    systems["o"] = plane_system(base_degree, base_multiplicities, points, prime)
    for index in range(1, 11):
        multiplicities = base_multiplicities.copy()
        multiplicities[index - 1] -= 1
        systems[f"e{index}"] = plane_system(base_degree, multiplicities, points, prime)
    systems["h"] = plane_system(base_degree + 1, base_multiplicities, points, prime)
    systems["q"] = plane_system(base_degree + 2, base_multiplicities, points, prime)

    expected = {
        "d": [1]
        + [1 if index == special_index else 2 for index in range(1, 11)]
        + [6, 12],
        "f": [3] + [8] * 10 + [21, 40],
        "2f": [6] + [17] * 10 + [43, 81],
    }[kind]
    dimensions = [systems[vertex].dimension for vertex in VERTICES]
    if dimensions != expected:
        raise ValueError(f"unexpected {kind} dimensions {dimensions}; expected {expected}")

    actions: list[tuple[str, list[list[int]]]] = []
    one = {(0, 0): 1}
    for index in range(1, 11):
        if systems[f"e{index}"].dimension and systems["o"].dimension:
            actions.append(
                (
                    f"s{index}",
                    multiplication_coordinates(
                        systems["o"], systems[f"e{index}"], one, prime
                    ),
                )
            )
        for slot, line in enumerate(point_line_basis(points[index - 1], prime)):
            if systems["h"].dimension and systems[f"e{index}"].dimension:
                actions.append(
                    (
                        f"l{index}_{slot}",
                        multiplication_coordinates(
                            systems[f"e{index}"], systems["h"], line, prime
                        ),
                    )
                )
    for name, line in (
        ("x", {(1, 0): 1}),
        ("y", {(0, 1): 1}),
        ("z", {(0, 0): 1}),
    ):
        if systems["q"].dimension and systems["h"].dimension:
            actions.append(
                (
                    name,
                    multiplication_coordinates(
                        systems["h"], systems["q"], line, prime
                    ),
                )
            )
    module = gamma.module_from_integer_matrices(dimensions, actions)
    return module


def h1_data(kind: str, special_index: int | None = None):
    """Degree and fat-point multiplicities for L-F-T_o."""

    if kind == "minus_f":
        return 19, [6] * 10
    if kind == "d_minus_f":
        assert special_index is not None
        multiplicities = [4] * 10
        multiplicities[special_index - 1] = 5
        return 13, multiplicities
    raise ValueError(kind)


def build_h1_rhom_module(
    gamma,
    points: list[tuple[int, int]],
    prime: int,
    kind: str,
    special_index: int | None = None,
):
    base_degree, base_multiplicities = h1_data(kind, special_index)
    systems: dict[str, JetQuotient] = {}
    systems["o"] = jet_quotient(base_degree, base_multiplicities, points, prime)
    for index in range(1, 11):
        multiplicities = base_multiplicities.copy()
        multiplicities[index - 1] += 1
        systems[f"e{index}"] = jet_quotient(
            base_degree, multiplicities, points, prime
        )
    systems["h"] = jet_quotient(
        base_degree - 1, base_multiplicities, points, prime
    )
    systems["q"] = jet_quotient(
        base_degree - 2, base_multiplicities, points, prime
    )

    expected = {
        "minus_f": [0] + [7] * 10 + [20, 39],
        "d_minus_f": [0]
        + [6 if index == special_index else 5 for index in range(1, 11)]
        + [14, 27],
    }[kind]
    dimensions = [systems[vertex].dimension for vertex in VERTICES]
    if dimensions != expected:
        raise ValueError(f"unexpected {kind} dimensions {dimensions}; expected {expected}")

    actions: list[tuple[str, list[list[int]]]] = []
    for index in range(1, 11):
        if systems[f"e{index}"].dimension and systems["o"].dimension:
            actions.append(
                (
                    f"s{index}",
                    jet_truncation_coordinates(
                        systems[f"e{index}"], systems["o"], prime
                    ),
                )
            )
        for slot, line in enumerate(point_line_basis(points[index - 1], prime)):
            actions.append(
                (
                    f"l{index}_{slot}",
                    jet_multiplication_coordinates(
                        systems["h"],
                        systems[f"e{index}"],
                        line,
                        points,
                        prime,
                    ),
                )
            )
    for name, line in (
        ("x", {(1, 0): 1}),
        ("y", {(0, 1): 1}),
        ("z", {(0, 0): 1}),
    ):
        actions.append(
            (
                name,
                jet_multiplication_coordinates(
                    systems["q"], systems["h"], line, points, prime
                ),
            )
        )
    return gamma.module_from_integer_matrices(dimensions, actions)


def build_twisted_rhom_module(
    gamma,
    points: list[tuple[int, int]],
    prime: int,
    name: str,
):
    """RHom(T_0 tensor O(F), L_name), up to its harmless cohomological shift."""

    if name == "o":
        return build_h1_rhom_module(gamma, points, prime, "minus_f")
    if name.startswith("d"):
        return build_h1_rhom_module(
            gamma,
            points,
            prime,
            "d_minus_f",
            int(name.removeprefix("d")),
        )
    if name == "f":
        return build_rhom_module(gamma, points, prime, "o")
    if name == "2f":
        return build_rhom_module(gamma, points, prime, "f")
    raise ValueError(name)


def divisor_for_name(name: str) -> tuple[int, list[int]]:
    if name == "o":
        return 0, [0] * 10
    if name.startswith("d"):
        special_index = int(name.removeprefix("d"))
        coefficients = [2] * 10
        coefficients[special_index - 1] = 1
        return -6, coefficients
    if name == "f":
        return -19, [6] * 10
    if name == "2f":
        return -38, [12] * 10
    if name.startswith("mark_e"):
        special_index = int(name.removeprefix("mark_e"))
        if not 1 <= special_index <= 10:
            raise ValueError(name)
        coefficients = [0] * 10
        coefficients[special_index - 1] = 1
        return 0, coefficients
    if name.startswith("mark_dual_e"):
        special_index = int(name.removeprefix("mark_dual_e"))
        if not 1 <= special_index <= 10:
            raise ValueError(name)
        # Under Krah--Mattoo duality K |-> K^vee tensor omega_X, this
        # ambient line bundle O(K_X-E_i) maps to Mattoo's O(E_i).
        coefficients = [1] * 10
        coefficients[special_index - 1] = 0
        return -3, coefficients
    raise ValueError(name)


def subtract_divisors(
    left: tuple[int, list[int]], right: tuple[int, list[int]]
) -> tuple[int, list[int]]:
    return left[0] - right[0], [
        x - y for x, y in zip(left[1], right[1], strict=True)
    ]


def transpose(matrix: list[list[int]]) -> list[list[int]]:
    return [list(row) for row in zip(*matrix, strict=True)] if matrix else []


def build_h0_module_for_divisor(
    gamma,
    points: list[tuple[int, int]],
    prime: int,
    divisor: tuple[int, list[int]],
):
    degree, exceptional_coefficients = divisor
    base_multiplicities = [-coefficient for coefficient in exceptional_coefficients]
    systems: dict[str, PlaneSystem] = {}
    systems["o"] = plane_system(degree, base_multiplicities, points, prime)
    for index in range(1, 11):
        multiplicities = base_multiplicities.copy()
        multiplicities[index - 1] += 1
        systems[f"e{index}"] = plane_system(degree, multiplicities, points, prime)
    systems["h"] = plane_system(degree - 1, base_multiplicities, points, prime)
    systems["q"] = plane_system(degree - 2, base_multiplicities, points, prime)
    dimensions = [systems[vertex].dimension for vertex in VERTICES]

    actions: list[tuple[str, list[list[int]]]] = []
    one = {(0, 0): 1}
    for index in range(1, 11):
        actions.append(
            (
                f"s{index}",
                transpose(
                    multiplication_coordinates(
                        systems[f"e{index}"], systems["o"], one, prime
                    )
                ),
            )
        )
        for slot, line in enumerate(point_line_basis(points[index - 1], prime)):
            actions.append(
                (
                    f"l{index}_{slot}",
                    transpose(
                        multiplication_coordinates(
                            systems["h"], systems[f"e{index}"], line, prime
                        )
                    ),
                )
            )
    for name, line in (
        ("x", {(1, 0): 1}),
        ("y", {(0, 1): 1}),
        ("z", {(0, 0): 1}),
    ):
        actions.append(
            (
                name,
                transpose(
                    multiplication_coordinates(
                        systems["q"], systems["h"], line, prime
                    )
                ),
            )
        )
    return gamma.module_from_integer_matrices(dimensions, actions)


def build_h2_module_for_divisor(
    gamma,
    points: list[tuple[int, int]],
    prime: int,
    divisor: tuple[int, list[int]],
):
    # Serre dual systems W_v = H^0(K - J + T_v).
    degree, exceptional_coefficients = divisor
    base_degree = -3 - degree
    base_multiplicities = [coefficient - 1 for coefficient in exceptional_coefficients]
    systems: dict[str, PlaneSystem] = {}
    systems["o"] = plane_system(base_degree, base_multiplicities, points, prime)
    for index in range(1, 11):
        multiplicities = base_multiplicities.copy()
        multiplicities[index - 1] -= 1
        systems[f"e{index}"] = plane_system(
            base_degree, multiplicities, points, prime
        )
    systems["h"] = plane_system(
        base_degree + 1, base_multiplicities, points, prime
    )
    systems["q"] = plane_system(
        base_degree + 2, base_multiplicities, points, prime
    )
    dimensions = [systems[vertex].dimension for vertex in VERTICES]

    actions: list[tuple[str, list[list[int]]]] = []
    one = {(0, 0): 1}
    for index in range(1, 11):
        if systems[f"e{index}"].dimension and systems["o"].dimension:
            actions.append(
                (
                    f"s{index}",
                    multiplication_coordinates(
                        systems["o"], systems[f"e{index}"], one, prime
                    ),
                )
            )
        for slot, line in enumerate(point_line_basis(points[index - 1], prime)):
            if systems["h"].dimension and systems[f"e{index}"].dimension:
                actions.append(
                    (
                        f"l{index}_{slot}",
                        multiplication_coordinates(
                            systems[f"e{index}"], systems["h"], line, prime
                        ),
                    )
                )
    for name, line in (
        ("x", {(1, 0): 1}),
        ("y", {(0, 1): 1}),
        ("z", {(0, 0): 1}),
    ):
        if systems["q"].dimension and systems["h"].dimension:
            actions.append(
                (
                    name,
                    multiplication_coordinates(
                        systems["h"], systems["q"], line, prime
                    ),
                )
            )
    return gamma.module_from_integer_matrices(dimensions, actions)


def build_h1_via_serre_module_for_divisor(
    gamma,
    points: list[tuple[int, int]],
    prime: int,
    divisor: tuple[int, list[int]],
):
    """Build H^1(J-T_v) from the dual H^1(K-J+T_v) jet quotients."""

    degree, exceptional_coefficients = divisor
    base_degree = -3 - degree
    base_multiplicities = [coefficient - 1 for coefficient in exceptional_coefficients]
    systems: dict[str, JetQuotient] = {}
    systems["o"] = jet_quotient(base_degree, base_multiplicities, points, prime)
    for index in range(1, 11):
        multiplicities = base_multiplicities.copy()
        multiplicities[index - 1] -= 1
        systems[f"e{index}"] = jet_quotient(
            base_degree, multiplicities, points, prime
        )
    systems["h"] = jet_quotient(
        base_degree + 1, base_multiplicities, points, prime
    )
    systems["q"] = jet_quotient(
        base_degree + 2, base_multiplicities, points, prime
    )
    dimensions = [systems[vertex].dimension for vertex in VERTICES]

    actions: list[tuple[str, list[list[int]]]] = []
    for index in range(1, 11):
        if systems[f"e{index}"].dimension and systems["o"].dimension:
            actions.append(
                (
                    f"s{index}",
                    transpose(
                        jet_truncation_coordinates(
                            systems["o"], systems[f"e{index}"], prime
                        )
                    ),
                )
            )
        for slot, line in enumerate(point_line_basis(points[index - 1], prime)):
            if systems["h"].dimension and systems[f"e{index}"].dimension:
                actions.append(
                    (
                        f"l{index}_{slot}",
                        transpose(
                            jet_multiplication_coordinates(
                                systems[f"e{index}"],
                                systems["h"],
                                line,
                                points,
                                prime,
                            )
                        ),
                    )
                )
    for name, line in (
        ("x", {(1, 0): 1}),
        ("y", {(0, 1): 1}),
        ("z", {(0, 0): 1}),
    ):
        if systems["q"].dimension and systems["h"].dimension:
            actions.append(
                (
                    name,
                    transpose(
                        jet_multiplication_coordinates(
                            systems["h"], systems["q"], line, points, prime
                        )
                    ),
                )
            )
    return gamma.module_from_integer_matrices(dimensions, actions)


def build_balanced_twist_module(
    gamma,
    points: list[tuple[int, int]],
    prime: int,
    name: str,
):
    """Use T_0 tensor O(G), G=-12H+3 sum E_i."""

    twist = (-12, [3] * 10)
    divisor = subtract_divisors(divisor_for_name(name), twist)
    if divisor[0] >= 0:
        return build_h0_module_for_divisor(gamma, points, prime, divisor)
    return build_h1_via_serre_module_for_divisor(
        gamma, points, prime, divisor
    )


def build_moderate_twist_module(
    gamma,
    points: list[tuple[int, int]],
    prime: int,
    name: str,
):
    """Use T_0 tensor O(G), G=-15H+4 sum E_i."""

    twist = (-15, [4] * 10)
    divisor = subtract_divisors(divisor_for_name(name), twist)
    if divisor[0] >= 0:
        return build_h0_module_for_divisor(gamma, points, prime, divisor)
    return build_h1_via_serre_module_for_divisor(
        gamma, points, prime, divisor
    )


def build_minimax_twist_module(
    gamma,
    points: list[tuple[int, int]],
    prime: int,
    name: str,
):
    """Use T_0 tensor O(G), G=-18H+5 sum E_i.

    This minimizes the largest folded K_0 size among symmetric twists in the
    tested range.  For L=F, L-G=-H+sum E_i has only H^2 after subtracting
    T_q=O(2H), so its image is the one-dimensional module at q.
    """

    if name == "f":
        return gamma.module_from_integer_matrices([0] * 12 + [1], [])
    twist = (-18, [5] * 10)
    divisor = subtract_divisors(divisor_for_name(name), twist)
    if divisor[0] >= 0:
        return build_h0_module_for_divisor(gamma, points, prime, divisor)
    return build_h1_via_serre_module_for_divisor(
        gamma, points, prime, divisor
    )


def choose_points(prime: int, seed: int) -> list[tuple[int, int]]:
    generator = random.Random(seed)
    return [
        (generator.randrange(prime), generator.randrange(prime))
        for _ in range(10)
    ]


def scalar_to_int(scalar, prime: int) -> int:
    representative = scalar.representative
    if representative is None:
        raise ValueError(f"expected a prime-field scalar, got {scalar}")
    return representative % prime


def integer_matrix(matrix, prime: int) -> list[list[int]]:
    return [
        [scalar_to_int(entry, prime) for entry in row]
        for row in matrix
    ]


def zero_matrix(rows: int, columns: int) -> list[list[int]]:
    return [[0] * columns for _ in range(rows)]


def block_diagonal(matrices: list[list[list[int]]]) -> list[list[int]]:
    row_count = sum(len(matrix) for matrix in matrices)
    column_count = sum(len(matrix[0]) if matrix else 0 for matrix in matrices)
    result = zero_matrix(row_count, column_count)
    row_offset = 0
    column_offset = 0
    for matrix in matrices:
        rows = len(matrix)
        columns = len(matrix[0]) if matrix else 0
        for row in range(rows):
            result[row_offset + row][column_offset : column_offset + columns] = matrix[row]
        row_offset += rows
        column_offset += columns
    return result


def build_lambda(gamma, prime: int):
    field = qpa.Field.prime(prime)
    delta_path = qpa.PathAlgebra(
        field, qpa.Quiver(["w"], [("w", "w", "eps")])
    )
    eps = delta_path.generator("eps")
    delta = delta_path.quotient([eps * eps])
    tensor = qpa.QuiverAlgebra.from_quotient_algebra(gamma).tensor_product(
        qpa.QuiverAlgebra.from_quotient_algebra(delta)
    )
    lam = tensor.quotient
    if lam.dimension() != "210":
        raise ValueError(f"expected dim Lambda=210, got {lam.dimension()}")
    return lam, tensor


def fold_projective_resolution(module, lam, prime: int):
    """Fold the finite minimal Gamma-projective resolution into Lambda."""

    resolution = module.projective_resolution()
    terms = []
    degree = 0
    while True:
        term = resolution.object(degree)
        if term.is_zero:
            break
        terms.append(term)
        degree += 1
    differentials = [None] + [
        resolution.differential(degree) for degree in range(1, len(terms))
    ]
    dimensions = [
        sum(term.dimension_vector[vertex] for term in terms)
        for vertex in range(len(VERTICES))
    ]
    actions: list[tuple[str, list[list[int]]]] = []
    gamma_arrows = module.right_acting_algebra.quiver.arrows
    vertex_positions = {name: index for index, name in enumerate(VERTICES)}
    for arrow_index, (source, target, arrow_name) in enumerate(gamma_arrows):
        blocks = []
        source_sizes = []
        target_sizes = []
        for term in terms:
            expected_shape = (
                term.dimension_vector[vertex_positions[source]],
                term.dimension_vector[vertex_positions[target]],
            )
            source_sizes.append(expected_shape[0])
            target_sizes.append(expected_shape[1])
            raw = integer_matrix(term.arrow_matrices[arrow_index], prime)
            raw_shape = (len(raw), len(raw[0]) if raw else 0)
            if raw_shape == expected_shape:
                blocks.append(raw)
            elif 0 in expected_shape and all(
                not entry for row in raw for entry in row
            ):
                blocks.append(zero_matrix(*expected_shape))
            else:
                raise ValueError(
                    f"unexpected arrow block shape {raw_shape}; expected "
                    f"{expected_shape} for {arrow_name}"
                )
        arrow_matrix = zero_matrix(sum(source_sizes), sum(target_sizes))
        source_offset = 0
        target_offset = 0
        for block, source_size, target_size in zip(
            blocks, source_sizes, target_sizes, strict=True
        ):
            for row_index, row in enumerate(block):
                arrow_matrix[source_offset + row_index][
                    target_offset : target_offset + target_size
                ] = row
            source_offset += source_size
            target_offset += target_size
        if sum(source_sizes) and sum(target_sizes):
            actions.append((f"{arrow_name}_w", arrow_matrix))

    for vertex_index, vertex_name in enumerate(VERTICES):
        block_sizes = [term.dimension_vector[vertex_index] for term in terms]
        total = sum(block_sizes)
        epsilon = zero_matrix(total, total)
        offsets = []
        running_offset = 0
        for block_size in block_sizes:
            offsets.append(running_offset)
            running_offset += block_size
        for degree in range(1, len(terms)):
            differential = differentials[degree]
            assert differential is not None
            raw_block = integer_matrix(
                differential.vertex_matrices[vertex_index], prime
            )
            raw_shape = (
                len(raw_block),
                len(raw_block[0]) if raw_block else 0,
            )
            expected_shape = (block_sizes[degree], block_sizes[degree - 1])
            if raw_shape == expected_shape:
                block = raw_block
            elif raw_shape == expected_shape[::-1]:
                block = transpose(raw_block)
            elif 0 in expected_shape and (
                not raw_block or all(not entry for row in raw_block for entry in row)
            ):
                block = zero_matrix(*expected_shape)
            else:
                raise ValueError(
                    f"unexpected differential block shape {raw_shape}; "
                    f"expected {expected_shape} at vertex {vertex_name}, degree {degree}"
                )
            source_offset = offsets[degree]
            target_offset = offsets[degree - 1]
            for row_index, row in enumerate(block):
                epsilon[source_offset + row_index][
                    target_offset : target_offset + len(row)
                ] = row
        if total:
            actions.append((f"{vertex_name}_eps", epsilon))

    return lam.module_from_integer_matrices(dimensions, actions)


def direct_sum_labels(source, modules: list, labels: list[str]) -> list[str]:
    summands = source.direct_sum_summands()
    if summands is None:
        summands = [source]
    result: list[str] = []
    for summand in summands:
        matches = [
            label
            for module, label in zip(modules, labels, strict=True)
            if summand.isomorphic_to(module)
        ]
        if len(matches) != 1:
            result.append(f"unknown(dim={summand.dimension_vector},matches={matches})")
        else:
            result.append(matches[0])
    return result


def projective_resolution_vertex_support(module, vertex_name: str) -> list[int]:
    """Multiplicity of one indecomposable projective in each minimal term."""

    vertex_index = VERTICES.index(vertex_name) + 1
    resolution = module.projective_resolution()
    multiplicities: list[int] = []
    degree = 0
    while True:
        term = resolution.object(degree)
        if term.is_zero:
            break
        description = term.projective_description()
        multiplicities.append(description.count(vertex_index))
        degree += 1
    return multiplicities


def strip_add_summands(kernel, modules: list):
    for module in modules:
        while True:
            common = kernel.common_direct_summand(module)
            if common.status != "found":
                break
            assert common.source_complement is not None
            kernel = common.source_complement
    return kernel


def trace_simple_endo_resolution(
    modules: list,
    labels: list[str],
    one_based_index: int,
    length: int,
) -> None:
    diagonal_module = modules[one_based_index - 1]
    approximation = qpa.MatrixModule.radical_right_approximation_by_add(
        modules, one_based_index
    )
    print(
        f"simple {labels[one_based_index - 1]} P1="
        f"{direct_sum_labels(approximation.source, modules, labels)}",
        flush=True,
    )
    for degree in range(1, length):
        if approximation.source.is_zero or approximation.is_injective:
            print(f"  stops at degree {degree}", flush=True)
            return
        kernel = strip_add_summands(approximation.kernel(), modules)
        if kernel.is_zero:
            print(f"  stripped kernel zero at degree {degree}", flush=True)
            return
        diagonal_hom = diagonal_module.hom_basis_to(kernel) or []
        print(
            f"  Omega^{degree + 1} diagonal-dim={len(diagonal_hom)}",
            flush=True,
        )
        approximation = qpa.MatrixModule.right_approximation_by_add_list(
            modules, kernel
        )
        print(
            f"  P{degree + 1}={direct_sum_labels(approximation.source, modules, labels)} "
            f"kernel_dim={kernel.dimension_vector}",
            flush=True,
        )


def trace_relative_resolution(
    modules: list,
    labels: list[str],
    target_index: int,
    length: int,
) -> None:
    """Resolve Hom(add-generator,target) using all summands except target."""

    approximating_modules = [
        module for index, module in enumerate(modules) if index != target_index
    ]
    approximating_labels = [
        label for index, label in enumerate(labels) if index != target_index
    ]
    current = modules[target_index]
    print(
        f"relative-resolution {labels[target_index]} over add(all except target)",
        flush=True,
    )
    for degree in range(length):
        approximation = qpa.MatrixModule.right_approximation_by_add_list(
            approximating_modules, current
        )
        kernel = approximation.kernel()
        stripped_kernel = strip_add_summands(kernel, approximating_modules)
        print(
            f"  P{degree}={direct_sum_labels(approximation.source, approximating_modules, approximating_labels)} "
            f"surjective={approximation.is_surjective} "
            f"kernel={kernel.dimension_vector} "
            f"stripped={stripped_kernel.dimension_vector}",
            flush=True,
        )
        if stripped_kernel.is_zero:
            print(f"  stops after P{degree}", flush=True)
            return
        current = stripped_kernel


def loop_factorization_filter(modules: list, labels: list[str]) -> None:
    """Test whether each Lambda-projective dual-number loop lies in rad^2 End(M)."""

    projective_count = len(VERTICES)
    for projective_index in range(projective_count):
        projective = modules[projective_index]
        endomorphisms = projective.hom_basis_to(projective) or []
        factor_labels: list[str] = []
        for intermediate_index, intermediate in enumerate(modules):
            if intermediate_index == projective_index:
                continue
            forward = projective.hom_basis_to(intermediate) or []
            backward = intermediate.hom_basis_to(projective) or []
            found = False
            for first in forward:
                for second in backward:
                    if not first.compose(second).is_zero:
                        found = True
                        break
                if found:
                    break
            if found:
                factor_labels.append(labels[intermediate_index])
        print(
            f"loop-filter {labels[projective_index]}: End-dim={len(endomorphisms)} "
            f"nonzero-factorizations={factor_labels}",
            flush=True,
        )


def hom_target_profile(
    modules: list,
    labels: list[str],
    target_index: int,
) -> None:
    """Print Hom(-, target) and radical dimensions without forming an approximation."""

    target = modules[target_index]
    print(f"hom-target {labels[target_index]}", flush=True)
    for source_index, (source, label) in enumerate(
        zip(modules, labels, strict=True)
    ):
        hom_basis = source.hom_basis_with_coefficients_to(target)
        hom_dimension = 0 if hom_basis is None else hom_basis.dimension
        if source_index == target_index:
            radical_dimension = len(
                source.endomorphism_algebra().radical_basis_matrices
            )
        else:
            radical_dimension = hom_dimension
        print(
            f"  {label}: Hom={hom_dimension} rad={radical_dimension}",
            flush=True,
        )


def coevaluation_profile(
    modules: list,
    labels: list[str],
    source_index: int,
    target_index: int,
    strip_cokernel: bool = False,
) -> None:
    """Evaluate a Hom basis as one map source -> target^(Hom dimension)."""

    source = modules[source_index]
    target = modules[target_index]
    homomorphisms = source.hom_basis_to(target) or []
    print(
        f"coevaluation {labels[source_index]} -> {labels[target_index]}: "
        f"Hom={len(homomorphisms)}",
        flush=True,
    )
    if not homomorphisms:
        return
    direct_sum = qpa.MatrixModule.direct_sum([target] * len(homomorphisms))
    if direct_sum is None:
        raise ValueError("failed to construct coevaluation target")
    inclusions = direct_sum.direct_sum_inclusions()
    components = [
        homomorphism.compose(inclusion)
        for homomorphism, inclusion in zip(
            homomorphisms, inclusions, strict=True
        )
    ]
    coevaluation = components[0]
    for component in components[1:]:
        coevaluation = coevaluation.add(component)
    cokernel = coevaluation.cokernel()
    print(
        f"  map: image={coevaluation.image_module().dimension_vector} "
        f"kernel={coevaluation.kernel().dimension_vector} "
        f"cokernel={cokernel.dimension_vector}",
        flush=True,
    )
    if not strip_cokernel:
        print("  add(M)-summand stripping skipped", flush=True)
        return
    stripped_cokernel = strip_add_summands(cokernel, modules)
    print(
        f"  stripped-cokernel={stripped_cokernel.dimension_vector}",
        flush=True,
    )
    return_hom = stripped_cokernel.hom_basis_to(source) or []
    print(
        f"  stripped-coker-to-source Hom={len(return_hom)} "
        f"top={stripped_cokernel.top().dimension_vector} "
        f"radical={stripped_cokernel.radical().dimension_vector}",
        flush=True,
    )


def radical_basis_maps(module, *, stable_exceptional: bool = False) -> list:
    if stable_exceptional:
        quotient = module.stable_endomorphism_quotient()
        if quotient.range.dimension != 1:
            raise ValueError(
                "expected an exceptional fold with one-dimensional stable End, "
                f"got dimension {quotient.range.dimension}"
            )
        matrices = quotient.kernel_basis_matrices
    else:
        matrices = module.endomorphism_algebra().radical_basis_matrices
    return [module.endomorphism_from_matrix(matrix) for matrix in matrices]


def central_epsilon_endomorphism(module):
    """Right multiplication by the central dual-number generator."""

    quiver = module.right_acting_algebra.quiver
    loop_actions = {}
    for arrow_index, (source, target, name) in enumerate(quiver.arrows):
        if source == target and "eps" in name:
            loop_actions[source] = module.arrow_matrices[arrow_index]
    if set(loop_actions) != set(quiver.vertices):
        raise ValueError(
            f"could not identify all epsilon loops: {sorted(loop_actions)}"
        )
    return module.homomorphism_to(
        module, [loop_actions[vertex] for vertex in quiver.vertices]
    )


def irreducible_pair_profile(
    modules: list,
    labels: list[str],
    source_index: int,
    target_index: int,
    prime: int,
    kernel_length: int = 0,
) -> None:
    """Compute rad^2(source,target) by composition through the listed summands."""

    source = modules[source_index]
    target = modules[target_index]
    hom_basis = source.hom_basis_with_coefficients_to(target)
    if hom_basis is None:
        print(
            f"irr-pair {labels[source_index]} -> {labels[target_index]}: Hom unavailable",
            flush=True,
        )
        return
    radical_source_target = (
        radical_basis_maps(
            source, stable_exceptional=source_index >= len(VERTICES)
        )
        if source_index == target_index
        else hom_basis.basis
    )
    radical_rows = [
        [scalar_to_int(entry, prime) for entry in hom_basis.coefficients(mapping)]
        for mapping in radical_source_target
    ]
    radical_dimension = rank_mod(radical_rows, prime)
    square_echelon: dict[int, list[int]] = {}
    square_rank = 0
    print(
        f"irr-pair {labels[source_index]} -> {labels[target_index]}: "
        f"Hom={hom_basis.dimension} rad={radical_dimension}",
        flush=True,
    )
    # Projective intermediates cheaply remove the maps which factor through the
    # radical of a projective target.  Folded summands then test the genuinely
    # new shortcuts introduced by the KLS generator.
    intermediate_indices = [
        *range(len(VERTICES)),
        *(
            index
            for index in range(len(VERTICES), len(modules))
            if index != source_index
        ),
    ]
    if source_index >= len(VERTICES):
        intermediate_indices.append(source_index)

    def accumulate_compositions(left_maps: list, right_maps: list) -> bool:
        nonlocal square_rank
        for left in left_maps:
            for right in right_maps:
                composite = left.compose(right)
                if composite.is_zero:
                    continue
                coefficients = hom_basis.coefficients(composite)
                if coefficients is None:
                    raise ValueError("composition was not in the ambient Hom basis")
                row = [scalar_to_int(entry, prime) for entry in coefficients]
                if add_to_row_echelon(square_echelon, row, prime):
                    square_rank += 1
                    if square_rank == radical_dimension:
                        return True
        return False

    for intermediate_index in intermediate_indices:
        intermediate = modules[intermediate_index]
        if (
            intermediate_index == source_index
            and source_index >= len(VERTICES)
        ):
            epsilon_maps = [central_epsilon_endomorphism(source)]
            epsilon_targets = source.hom_basis_to(target) or []
            completed = accumulate_compositions(
                epsilon_maps, epsilon_targets
            )
            print(
                f"  via {labels[intermediate_index]} central-epsilon: "
                f"rad2-rank={square_rank}",
                flush=True,
            )
            if completed:
                print(
                    f"  Irr-dim=0 (completed via central epsilon on "
                    f"{labels[intermediate_index]})",
                    flush=True,
                )
                return
        if (
            intermediate_index == source_index
            and radical_dimension - square_rank == 1
        ):
            # The span accumulated so far is stable under precomposition by
            # End(source).  Its one-dimensional quotient is therefore killed
            # by the nilpotent Jacobson radical, so self-factorizations add
            # nothing and computing a large endomorphism radical is unnecessary.
            print(
                f"  via {labels[intermediate_index]}: radEnd acts trivially "
                "on the 1-dimensional residual quotient",
                flush=True,
            )
            continue
        left_maps = (
            radical_basis_maps(
                source, stable_exceptional=source_index >= len(VERTICES)
            )
            if source_index == intermediate_index
            else (source.hom_basis_to(intermediate) or [])
        )
        right_maps = (
            radical_basis_maps(
                target, stable_exceptional=target_index >= len(VERTICES)
            )
            if intermediate_index == target_index
            else (intermediate.hom_basis_to(target) or [])
        )
        previous_rank = square_rank
        completed = accumulate_compositions(left_maps, right_maps)
        print(
            f"  via {labels[intermediate_index]}: "
            f"left={len(left_maps)} right={len(right_maps)} "
            f"rad2-rank={square_rank}",
            flush=True,
        )
        if square_rank == radical_dimension:
            print(
                f"  Irr-dim=0 (completed via {labels[intermediate_index]})",
                flush=True,
            )
            return
        if square_rank < previous_rank:
            raise AssertionError("radical-square rank decreased")
    irreducible_dimension = radical_dimension - square_rank
    print(f"  Irr-dim={irreducible_dimension}", flush=True)
    if irreducible_dimension:
        witness = None
        for mapping, row in zip(
            radical_source_target, radical_rows, strict=True
        ):
            test_echelon = {
                pivot: list(basis_row)
                for pivot, basis_row in square_echelon.items()
            }
            if add_to_row_echelon(test_echelon, row, prime):
                witness = mapping
                break
        if witness is None:
            raise AssertionError("failed to recover an irreducible witness")
        kernel = witness.kernel()
        image = witness.image_module()
        print(
            f"  witness: kernel={kernel.dimension_vector} "
            f"image={image.dimension_vector} "
            f"injective={witness.is_injective} surjective={witness.is_surjective}",
            flush=True,
        )
        stripped_kernel = strip_add_summands(kernel, modules)
        diagonal_hom = target.hom_basis_to(stripped_kernel) or []
        print(
            f"  witness stripped-kernel={stripped_kernel.dimension_vector} "
            f"next-diagonal-dim={len(diagonal_hom)}",
            flush=True,
        )
        ordinary_cover = stripped_kernel.projective_cover()
        print(
            f"  witness kernel-top={stripped_kernel.top().dimension_vector} "
            f"radical={stripped_kernel.radical().dimension_vector}",
            flush=True,
        )
        print(
            f"  witness Lambda-cover={ordinary_cover.source.dimension_vector} "
            f"description={ordinary_cover.source.projective_description()} "
            f"Lambda-syzygy={ordinary_cover.kernel().dimension_vector}",
            flush=True,
        )
        current_kernel = stripped_kernel
        for degree in range(2, kernel_length + 1):
            if current_kernel.is_zero:
                print(f"  kernel trace stops before P{degree}", flush=True)
                break
            approximation = qpa.MatrixModule.right_approximation_by_add_list(
                modules, current_kernel
            )
            print(
                f"  kernel P{degree}="
                f"{direct_sum_labels(approximation.source, modules, labels)}",
                flush=True,
            )
            if approximation.source.is_zero or approximation.is_injective:
                print(f"  kernel trace stops at P{degree}", flush=True)
                break
            current_kernel = strip_add_summands(
                approximation.kernel(), modules
            )
            print(
                f"  kernel after P{degree}={current_kernel.dimension_vector}",
                flush=True,
            )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=101)
    parser.add_argument("--seed", type=int, default=260800177)
    parser.add_argument(
        "--modules",
        default="o,d1,f,2f",
        help=(
            "comma-separated subset of o,d1,...,d10,f,2f and the diagnostic "
            "ambient markings mark_e1,...,mark_e10, "
            "mark_dual_e1,...,mark_dual_e10, or mark_point"
        ),
    )
    parser.add_argument(
        "--twist-f",
        action="store_true",
        help="use the equally valid tilting bundle T_0 tensor O(F)",
    )
    parser.add_argument(
        "--balanced-twist",
        action="store_true",
        help="use T_0 tensor O(-12H+3 sum E_i), optimized for folded size",
    )
    parser.add_argument(
        "--moderate-twist",
        action="store_true",
        help="use T_0 tensor O(-15H+4 sum E_i), reducing the largest module",
    )
    parser.add_argument(
        "--minimax-twist",
        action="store_true",
        help="use T_0 tensor O(-18H+5 sum E_i), minimizing the largest fold",
    )
    parser.add_argument(
        "--fold",
        action="store_true",
        help="construct Lambda and fold the selected projective resolutions",
    )
    parser.add_argument(
        "--endo-simple",
        default="",
        help="after folding all selected modules, trace these comma-separated M labels",
    )
    parser.add_argument(
        "--dual-endo-simple",
        default="",
        help="trace left A-simples via right End(DM)=A^op resolutions",
    )
    parser.add_argument("--endo-length", type=int, default=5)
    parser.add_argument(
        "--quiet-resolutions",
        action="store_true",
        help="suppress the intermediate Gamma-resolution display",
    )
    parser.add_argument(
        "--resolution-support",
        default="",
        help="print minimal Gamma-projective multiplicities at this vertex",
    )
    parser.add_argument(
        "--loop-filter",
        action="store_true",
        help="test projective-vertex loops for factorization through other M summands",
    )
    parser.add_argument(
        "--hom-target",
        default="",
        help="print Hom(-, target) dimensions for this M label",
    )
    parser.add_argument(
        "--coevaluation",
        default="",
        help="evaluate Hom(source,target) into target^dimHom",
    )
    parser.add_argument("--coevaluation-strip", action="store_true")
    parser.add_argument(
        "--irr-pair",
        default="",
        help="compute Irr(source,target) for comma-separated M labels",
    )
    parser.add_argument(
        "--dual-irr-pair",
        default="",
        help="compute Irr over End(DM)=A^op for comma-separated labels",
    )
    parser.add_argument("--irr-kernel-length", type=int, default=0)
    parser.add_argument(
        "--relative-resolution",
        default="",
        help="trace a target through right add-approximations by every other M summand",
    )
    parser.add_argument("--relative-length", type=int, default=4)
    args = parser.parse_args()

    points = choose_points(args.prime, args.seed)
    print(f"prime={args.prime} seed={args.seed} points={points}", flush=True)
    gamma = build_gamma(points, args.prime)
    print(f"Gamma: {gamma.view()}", flush=True)
    selected_modules = []
    selected_names = []
    for name in (name for name in args.modules.split(",") if name):
        if name == "mark_point":
            module = build_point_module(gamma, points, args.prime)
        elif args.minimax_twist:
            module = build_minimax_twist_module(
                gamma, points, args.prime, name
            )
        elif args.moderate_twist:
            module = build_moderate_twist_module(
                gamma, points, args.prime, name
            )
        elif args.balanced_twist:
            module = build_balanced_twist_module(
                gamma, points, args.prime, name
            )
        elif args.twist_f:
            module = build_twisted_rhom_module(
                gamma, points, args.prime, name
            )
        elif name.startswith("d"):
            module = build_rhom_module(
                gamma, points, args.prime, "d", int(name.removeprefix("d"))
            )
        else:
            module = build_rhom_module(gamma, points, args.prime, name)
        print(
            f"{name}: dim={module.dimension} vector={module.dimension_vector}",
            flush=True,
        )
        selected_names.append(name)
        selected_modules.append(module)
        if args.resolution_support:
            print(
                f"  P_{args.resolution_support}-support="
                f"{projective_resolution_vertex_support(module, args.resolution_support)}",
                flush=True,
            )
        if not args.quiet_resolutions:
            resolution = module.projective_resolution()
            for degree in range(-1, 4):
                try:
                    obj = resolution.object(degree)
                    differential = resolution.differential(degree)
                    print(
                        f"  degree {degree}: object={None if obj is None else obj.dimension_vector} "
                        f"differential={None if differential is None else (differential.source.dimension_vector, differential.range.dimension_vector)}",
                        flush=True,
                    )
                except Exception as error:
                    print(f"  degree {degree}: ERROR {type(error).__name__}: {error}", flush=True)
                    break

    if args.fold:
        lam, tensor = build_lambda(gamma, args.prime)
        print(f"Lambda: {lam.view()}", flush=True)
        folded = []
        for name, module in zip(selected_names, selected_modules, strict=True):
            folded_module = fold_projective_resolution(
                module, lam, args.prime
            )
            folded.append(folded_module)
            print(
                f"Fold({name}): dim={folded_module.dimension} "
                f"vector={folded_module.dimension_vector}",
                flush=True,
            )
        if (
            args.endo_simple
            or args.dual_endo_simple
            or args.loop_filter
            or args.hom_target
            or args.coevaluation
            or args.irr_pair
            or args.dual_irr_pair
            or args.relative_resolution
        ):
            projectives = lam.indecomposable_projectives()
            modules = [*projectives, *folded]
            labels = [f"p:{name}" for name in VERTICES] + [
                f"n:{name}" for name in selected_names
            ]
            if args.loop_filter:
                loop_factorization_filter(modules, labels)
            if args.hom_target:
                hom_target_profile(
                    modules, labels, labels.index(args.hom_target)
                )
            if args.coevaluation:
                source_label, target_label = args.coevaluation.split(",")
                coevaluation_profile(
                    modules,
                    labels,
                    labels.index(source_label),
                    labels.index(target_label),
                    args.coevaluation_strip,
                )
            if args.irr_pair:
                source_label, target_label = args.irr_pair.split(",")
                irreducible_pair_profile(
                    modules,
                    labels,
                    labels.index(source_label),
                    labels.index(target_label),
                    args.prime,
                    args.irr_kernel_length,
                )
            if args.dual_irr_pair:
                source_label, target_label = args.dual_irr_pair.split(",")
                dual_modules = [module.dual() for module in modules]
                print(
                    f"dual-left Irr {source_label} -> {target_label}",
                    flush=True,
                )
                irreducible_pair_profile(
                    dual_modules,
                    labels,
                    labels.index(source_label),
                    labels.index(target_label),
                    args.prime,
                    args.irr_kernel_length,
                )
            if args.relative_resolution:
                trace_relative_resolution(
                    modules,
                    labels,
                    labels.index(args.relative_resolution),
                    args.relative_length,
                )
            for label in args.endo_simple.split(","):
                if not label:
                    continue
                trace_simple_endo_resolution(
                    modules, labels, labels.index(label) + 1, args.endo_length
                )
            if args.dual_endo_simple:
                dual_modules = [module.dual() for module in modules]
                for label in args.dual_endo_simple.split(","):
                    if not label:
                        continue
                    print(f"dual-left trace for {label}", flush=True)
                    trace_simple_endo_resolution(
                        dual_modules,
                        labels,
                        labels.index(label) + 1,
                        args.endo_length,
                    )


if __name__ == "__main__":
    main()
