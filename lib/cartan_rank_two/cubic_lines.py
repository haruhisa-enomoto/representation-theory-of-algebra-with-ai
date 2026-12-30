"""Reusable ``GF(2)`` machinery for rank-two cubic-line flags."""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from functools import cached_property, lru_cache
from typing import Iterable, Sequence

from .flags import (
    gf2_complement_basis,
    gf2_extend_bipartite_left,
    gf2_extend_bipartite_right,
    gf2_subspaces_inside,
)
from .gf2 import (
    GF2Basis,
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_nullspace,
    gf2_standard_basis,
    gf2_tensor,
    gf2_tensor_endomorphism_columns,
)


GF2Columns = tuple[int, ...]
ArrowChange = tuple[GF2Columns, GF2Columns]
Layer = tuple[GF2Basis, GF2Basis]
Signature = tuple[Layer, ...]


def gf2_iterated_tensor_endomorphism_columns(
    *factors: Sequence[int],
) -> GF2Columns:
    """Return the tensor action induced by two or more column maps."""

    if not factors:
        raise ValueError("at least one tensor factor is required")
    answer = tuple(int(value) for value in factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


def gf2_tensor_factor_supports(
    tensor: int,
    left_dimension: int,
    right_dimension: int,
) -> tuple[GF2Basis, GF2Basis]:
    """Return the left and right contraction supports of a binary tensor."""

    if left_dimension < 0 or right_dimension < 0:
        raise ValueError("tensor-factor dimensions must be nonnegative")
    if tensor < 0 or tensor >= 1 << (left_dimension * right_dimension):
        raise ValueError("tensor lies outside the declared matrix space")
    right_slices = tuple(
        (tensor >> (left * right_dimension))
        & ((1 << right_dimension) - 1)
        for left in range(left_dimension)
    )
    left_slices = tuple(
        sum(
            ((tensor >> (left * right_dimension + right)) & 1) << left
            for left in range(left_dimension)
        )
        for right in range(right_dimension)
    )
    return (
        gf2_canonical_basis(left_slices),
        gf2_canonical_basis(right_slices),
    )


def gf2_is_subspace(left: Iterable[int], right: Iterable[int]) -> bool:
    """Return whether ``span(left)`` is contained in ``span(right)``."""

    left_basis = gf2_canonical_basis(left)
    right_basis = gf2_canonical_basis(right)
    return gf2_canonical_basis((*right_basis, *left_basis)) == right_basis


def gf2_subspaces_containing(
    ambient_basis: Sequence[int],
    forced_basis: Sequence[int],
    target_dimension: int,
) -> tuple[GF2Basis, ...]:
    """Enumerate target-dimensional subspaces between two represented spaces."""

    ambient = gf2_canonical_basis(ambient_basis)
    forced = gf2_canonical_basis(forced_basis)
    if not gf2_is_subspace(forced, ambient):
        raise ValueError("forced space is not contained in the ambient space")
    if not len(forced) <= target_dimension <= len(ambient):
        return ()
    complement = gf2_complement_basis(ambient, forced)
    return tuple(
        gf2_canonical_basis((*forced, *lift))
        for lift in gf2_subspaces_inside(
            complement,
            target_dimension - len(forced),
        )
    )


def gf2_direct_sum_coordinate_lookup(
    columns: Sequence[int],
) -> dict[int, int]:
    """Map each vector in an independent column span to its coordinates."""

    lookup = {0: 0}
    for index, column in enumerate(columns):
        old = tuple(lookup.items())
        for value, coordinates in old:
            image = value ^ int(column)
            if image in lookup:
                raise ValueError("columns are linearly dependent")
            lookup[image] = coordinates | (1 << index)
    if len(lookup) != 1 << len(columns):
        raise RuntimeError("coordinate lookup did not exhaust its span")
    return lookup


def gf2_coordinates_in_basis(value: int, basis: Sequence[int]) -> int:
    """Express ``value`` in the supplied independent basis."""

    lookup = gf2_direct_sum_coordinate_lookup(basis)
    try:
        return lookup[int(value)]
    except KeyError as error:
        raise ValueError("vector does not lie in the supplied basis") from error


def gf2_inverse_columns(columns: Sequence[int]) -> GF2Columns:
    """Invert a square invertible binary matrix encoded by columns."""

    matrix = tuple(int(value) for value in columns)
    dimension = len(matrix)
    if any(value < 0 or value >= 1 << dimension for value in matrix):
        raise ValueError("columns do not encode a square binary matrix")
    lookup = gf2_direct_sum_coordinate_lookup(matrix)
    if len(lookup) != 1 << dimension:
        raise ValueError("matrix is singular")
    return tuple(lookup[1 << index] for index in range(dimension))


def gf2_transpose_columns(columns: Sequence[int]) -> GF2Columns:
    """Transpose a square binary matrix encoded by columns."""

    matrix = tuple(int(value) for value in columns)
    dimension = len(matrix)
    if any(value < 0 or value >= 1 << dimension for value in matrix):
        raise ValueError("columns do not encode a square binary matrix")
    return tuple(
        sum(
            ((matrix[source] >> target) & 1) << source
            for source in range(dimension)
        )
        for target in range(dimension)
    )


def gf2_dual_action_to_primal_columns(
    dual_action_columns: Sequence[int],
) -> GF2Columns:
    """Convert a dual action to the corresponding primal action."""

    return gf2_transpose_columns(gf2_inverse_columns(dual_action_columns))


@lru_cache(maxsize=None)
def _general_linear_generators(dimension: int) -> tuple[GF2Columns, ...]:
    if dimension < 1:
        raise ValueError("dimension must be positive")
    identity = list(gf2_standard_basis(dimension))
    if dimension == 1:
        return ()
    generators = []
    for index in range(dimension - 1):
        columns = identity.copy()
        columns[index], columns[index + 1] = (
            columns[index + 1],
            columns[index],
        )
        generators.append(tuple(columns))
    transvection = identity.copy()
    transvection[0] ^= transvection[1]
    generators.append(tuple(transvection))
    return tuple(generators)


def _general_linear_order(dimension: int) -> int:
    answer = 1
    for index in range(dimension):
        answer *= (1 << dimension) - (1 << index)
    return answer


@dataclass(frozen=True)
class GF2BipartiteCubicLineContext:
    """Exact action and contraction data for a start-one cubic line."""

    arrow_counts: tuple[int, int]

    def __post_init__(self) -> None:
        if len(self.arrow_counts) != 2 or any(
            count < 1 for count in self.arrow_counts
        ):
            raise ValueError("both arrow counts must be positive")

    @property
    def u_dimension(self) -> int:
        return self.arrow_counts[0]

    @property
    def v_dimension(self) -> int:
        return self.arrow_counts[1]

    @property
    def q_ambient_dimension(self) -> int:
        return self.v_dimension * self.u_dimension * self.v_dimension

    @property
    def group_order(self) -> int:
        return _general_linear_order(
            self.u_dimension
        ) * _general_linear_order(self.v_dimension)

    @cached_property
    def h1(self) -> Layer:
        return (
            gf2_standard_basis(self.u_dimension),
            gf2_standard_basis(self.v_dimension),
        )

    @cached_property
    def full_quadratic(self) -> GF2Basis:
        return gf2_standard_basis(self.u_dimension * self.v_dimension)

    @cached_property
    def arrow_change_generators(self) -> tuple[ArrowChange, ...]:
        identity_u = gf2_standard_basis(self.u_dimension)
        identity_v = gf2_standard_basis(self.v_dimension)
        return (
            *(
                (generator, identity_v)
                for generator in _general_linear_generators(self.u_dimension)
            ),
            *(
                (identity_u, generator)
                for generator in _general_linear_generators(self.v_dimension)
            ),
        )

    def action_columns(
        self,
        gu: Sequence[int],
        gv: Sequence[int],
        start: int,
        degree: int,
    ) -> GF2Columns:
        if start not in (0, 1):
            raise ValueError("start must be zero or one")
        if degree < 0:
            raise ValueError("degree must be nonnegative")
        factors = []
        vertex = start
        for _ in range(degree):
            factors.append(tuple(gu) if vertex == 0 else tuple(gv))
            vertex = 1 - vertex
        if not factors:
            return (1,)
        return gf2_iterated_tensor_endomorphism_columns(*factors)

    @cached_property
    def q_generator_columns(self) -> tuple[GF2Columns, ...]:
        return tuple(
            self.action_columns(gu, gv, 1, 3)
            for gu, gv in self.arrow_change_generators
        )

    @cached_property
    def q_orbits(self) -> tuple[tuple[int, int], ...]:
        remaining = set(range(1, 1 << self.q_ambient_dimension))
        records = []
        while remaining:
            seed = min(remaining)
            orbit = {seed}
            queue = deque((seed,))
            while queue:
                current = queue.popleft()
                for columns in self.q_generator_columns:
                    image = gf2_apply_linear_map(columns, current)
                    if image not in orbit:
                        orbit.add(image)
                        queue.append(image)
            records.append((seed, len(orbit)))
            remaining.difference_update(orbit)
        if sum(size for _representative, size in records) != (
            1 << self.q_ambient_dimension
        ) - 1:
            raise RuntimeError("cubic orbits do not exhaust nonzero tensors")
        if any(self.group_order % size for _representative, size in records):
            raise RuntimeError("cubic orbit size does not divide group order")
        return tuple(records)

    @lru_cache(maxsize=None)
    def q_supports(self, q: int) -> tuple[GF2Basis, GF2Basis]:
        _left_v, e_support = gf2_tensor_factor_supports(
            q,
            self.v_dimension,
            self.u_dimension * self.v_dimension,
        )
        f_support, _right_v = gf2_tensor_factor_supports(
            q,
            self.v_dimension * self.u_dimension,
            self.v_dimension,
        )
        return e_support, f_support

    @lru_cache(maxsize=None)
    def degree4_start0_data(
        self,
        q: int,
        a: int,
    ) -> tuple[int, GF2Basis, GF2Basis]:
        w0 = gf2_tensor(a, q, self.q_ambient_dimension)
        quadratic_dimension = self.u_dimension * self.v_dimension
        e_left, e_right = gf2_tensor_factor_supports(
            w0,
            quadratic_dimension,
            quadratic_dimension,
        )
        p_left, _final_v = gf2_tensor_factor_supports(
            w0,
            self.u_dimension * self.v_dimension * self.u_dimension,
            self.v_dimension,
        )
        return w0, gf2_canonical_basis((*e_left, *e_right)), p_left

    @lru_cache(maxsize=None)
    def degree4_start1_data(
        self,
        q: int,
        l_space: Sequence[int],
    ) -> tuple[GF2Basis, GF2Basis, GF2Basis]:
        w1_space = tuple(
            gf2_tensor(q, value, self.u_dimension)
            for value in gf2_canonical_basis(l_space)
        )
        f_forced = []
        p_forced = []
        quadratic_dimension = self.v_dimension * self.u_dimension
        for w1 in w1_space:
            f_left, f_right = gf2_tensor_factor_supports(
                w1,
                quadratic_dimension,
                quadratic_dimension,
            )
            _first_v, p_right = gf2_tensor_factor_supports(
                w1,
                self.v_dimension,
                self.u_dimension * self.v_dimension * self.u_dimension,
            )
            f_forced.extend((*f_left, *f_right))
            p_forced.extend(p_right)
        return (
            gf2_canonical_basis(w1_space),
            gf2_canonical_basis(f_forced),
            gf2_canonical_basis(p_forced),
        )

    def quadratic_subspaces_containing(
        self,
        forced_basis: Sequence[int],
        target_dimension: int,
    ) -> tuple[GF2Basis, ...]:
        return gf2_subspaces_containing(
            self.full_quadratic,
            forced_basis,
            target_dimension,
        )

    @lru_cache(maxsize=None)
    def universal_start0_cubic_basis(
        self,
        e_space: Sequence[int],
        f_space: Sequence[int],
    ) -> GF2Basis:
        right = gf2_extend_bipartite_right(
            e_space,
            self.arrow_counts,
            0,
            2,
        )
        left = gf2_extend_bipartite_left(
            f_space,
            self.arrow_counts,
            0,
            2,
        )
        ambient = (
            self.u_dimension * self.v_dimension * self.u_dimension
        )
        right_perp = gf2_nullspace(right, ambient)
        left_perp = gf2_nullspace(left, ambient)
        return gf2_nullspace((*right_perp, *left_perp), ambient)

    def q_stabilizer(
        self,
        q: int,
        degrees: Sequence[int],
    ) -> tuple[tuple[GF2Columns, GF2Columns, tuple[Layer, ...]], ...]:
        answer = []
        for gu in gf2_invertible_column_matrices(self.u_dimension):
            for gv in gf2_invertible_column_matrices(self.v_dimension):
                q_columns = self.action_columns(gu, gv, 1, 3)
                if gf2_apply_linear_map(q_columns, q) != q:
                    continue
                actions = tuple(
                    (
                        self.action_columns(gu, gv, 0, degree),
                        self.action_columns(gu, gv, 1, degree),
                    )
                    for degree in degrees
                )
                answer.append((tuple(gu), tuple(gv), actions))
        return tuple(answer)

    @staticmethod
    def transform_signature(
        signature: Signature,
        actions: Sequence[Layer],
    ) -> Signature:
        if len(signature) != len(actions):
            raise ValueError("signature and action degrees do not match")
        return tuple(
            (
                gf2_image_basis(action0, layer[0]),
                gf2_image_basis(action1, layer[1]),
            )
            for layer, (action0, action1) in zip(
                signature,
                actions,
                strict=True,
            )
        )
