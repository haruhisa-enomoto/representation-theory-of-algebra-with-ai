"""Necessary radical-layer profiles for bipartite rank-two algebras.

The enumerator in this module is deliberately presentation-free.  It uses
only corner-dimension budgets, generation of the radical-graded algebra in
degree one, and the dimension bounds obtained by splitting a product at
every possible intermediate degree.
"""

from __future__ import annotations

from dataclasses import dataclass
from collections.abc import Iterator
from typing import Iterable


DimensionPair = tuple[int, int]


@dataclass(frozen=True, order=True)
class BipartiteRadicalLayerProfile:
    """Dimensions of the two oriented radical layers in each positive degree.

    ``layers[degree - 1][vertex]`` is the dimension of the degree-``degree``
    layer whose paths start at ``vertex``.  The endpoint is determined by
    bipartite parity.
    """

    layers: tuple[DimensionPair, ...]

    @property
    def radical_cap(self) -> int:
        """Return the exponent ``c`` for which the profile assumes ``J^c=0``."""

        return len(self.layers) + 1

    @property
    def arrow_counts(self) -> DimensionPair:
        """Return the two oriented degree-one dimensions."""

        return self.layers[0]

    def layer(self, degree: int) -> DimensionPair:
        """Return the oriented dimensions in one positive degree."""

        if degree <= 0 or degree > len(self.layers):
            raise ValueError(
                f"degree must lie between 1 and {len(self.layers)}, got {degree}"
            )
        return self.layers[degree - 1]

    @property
    def graded_quadratic_kernel_dimensions(self) -> DimensionPair:
        """Return the two kernels of degree-two arrow multiplication."""

        arrow_product_dimension = self.arrow_counts[0] * self.arrow_counts[1]
        degree_two = self.layer(2)
        return (
            arrow_product_dimension - degree_two[0],
            arrow_product_dimension - degree_two[1],
        )


def _validated_pair(name: str, values: DimensionPair) -> DimensionPair:
    if len(values) != 2:
        raise ValueError(f"{name} must have exactly two entries")
    if any(not isinstance(value, int) or isinstance(value, bool) for value in values):
        raise TypeError(f"{name} entries must be integers")
    if any(value < 0 for value in values):
        raise ValueError(f"{name} entries must be nonnegative")
    return tuple(values)  # type: ignore[return-value]


def iter_necessary_bipartite_layer_profiles(
    *,
    diagonal_radical_dimensions: DimensionPair,
    off_diagonal_dimensions: DimensionPair,
    arrow_counts: DimensionPair,
    radical_cap: int,
    required_nonzero_degrees: Iterable[int] = (),
) -> Iterator[BipartiteRadicalLayerProfile]:
    """Yield presentation-free necessary radical-layer profiles.

    ``diagonal_radical_dimensions`` excludes the two primitive idempotents.
    ``off_diagonal_dimensions`` includes the arrow layers, whose oriented
    dimensions are supplied separately in ``arrow_counts``.  ``radical_cap``
    means that ``J**radical_cap`` is zero.

    The returned profiles satisfy the four corner budgets and every
    dimension inequality

    ``g_n^i <= g_a^i * g_(n-a)^(i+a mod 2)``,

    forced by generation in degree one and associativity.  In particular,
    every nonzero layer has nonzero predecessor layers in both orientations.
    ``required_nonzero_degrees`` can encode external information such as
    ``J^4 != 0`` after translating it to a nonzero fourth graded layer.

    Layers are assigned degree by degree. Corner-budget and product-splitting
    bounds are imposed immediately, avoiding the much larger Cartesian
    product of unrestricted weak compositions while preserving the same
    sorted output.
    """

    diagonal = _validated_pair(
        "diagonal_radical_dimensions", diagonal_radical_dimensions
    )
    off_diagonal = _validated_pair("off_diagonal_dimensions", off_diagonal_dimensions)
    arrows = _validated_pair("arrow_counts", arrow_counts)
    if not isinstance(radical_cap, int) or isinstance(radical_cap, bool):
        raise TypeError("radical_cap must be an integer")
    if radical_cap < 3:
        raise ValueError("radical_cap must be at least 3")
    if any(arrow > total for arrow, total in zip(arrows, off_diagonal)):
        raise ValueError("arrow counts cannot exceed off-diagonal dimensions")

    required = tuple(sorted(set(required_nonzero_degrees)))
    if any(
        not isinstance(degree, int) or isinstance(degree, bool) for degree in required
    ):
        raise TypeError("required nonzero degrees must be integers")
    if any(degree <= 0 or degree >= radical_cap for degree in required):
        raise ValueError(
            "required nonzero degrees must be positive and below radical_cap"
        )

    if 1 in required and not any(arrows):
        return ()

    def generation_upper(
        layers: tuple[DimensionPair, ...],
        degree: int,
        source: int,
    ) -> int:
        return min(
            layers[left_degree - 1][source]
            * layers[degree - left_degree - 1][(source + left_degree) % 2]
            for left_degree in range(1, degree)
        )

    stack = [
        (
            2,
            (arrows,),
            diagonal,
            (
                off_diagonal[0] - arrows[0],
                off_diagonal[1] - arrows[1],
            ),
        )
    ]
    while stack:
        degree, layers, even_left, odd_left = stack.pop()
        if degree == radical_cap:
            if even_left == (0, 0) and odd_left == (0, 0):
                yield BipartiteRadicalLayerProfile(layers=layers)
            continue

        remaining = even_left if degree % 2 == 0 else odd_left
        later_same_parity = degree + 2 < radical_cap
        upper = tuple(
            min(
                remaining[source],
                generation_upper(layers, degree, source),
            )
            for source in (0, 1)
        )
        options: list[range | tuple[int, ...]] = []
        for source in (0, 1):
            if later_same_parity:
                options.append(range(upper[source] + 1))
            elif remaining[source] <= upper[source]:
                options.append((remaining[source],))
            else:
                options.append(())

        for first in options[0]:
            for second in options[1]:
                layer = (first, second)
                if degree in required and not any(layer):
                    continue
                residual = (
                    remaining[0] - first,
                    remaining[1] - second,
                )
                if degree % 2 == 0:
                    stack.append(
                        (
                            degree + 1,
                            (*layers, layer),
                            residual,
                            odd_left,
                        )
                    )
                else:
                    stack.append(
                        (
                            degree + 1,
                            (*layers, layer),
                            even_left,
                            residual,
                        )
                    )


def necessary_bipartite_layer_profiles(
    *,
    diagonal_radical_dimensions: DimensionPair,
    off_diagonal_dimensions: DimensionPair,
    arrow_counts: DimensionPair,
    radical_cap: int,
    required_nonzero_degrees: Iterable[int] = (),
) -> tuple[BipartiteRadicalLayerProfile, ...]:
    """Return all profiles yielded by the streaming exact enumerator."""

    return tuple(
        sorted(
            iter_necessary_bipartite_layer_profiles(
                diagonal_radical_dimensions=diagonal_radical_dimensions,
                off_diagonal_dimensions=off_diagonal_dimensions,
                arrow_counts=arrow_counts,
                radical_cap=radical_cap,
                required_nonzero_degrees=required_nonzero_degrees,
            ),
            key=lambda profile: profile.layers[1:],
        )
    )
