"""Exact arrow-change orbits of binary bipartite quotient-dual flags.

The stored matrices act on degree-one quotient-dual coordinates.  Converting
one of them into a substitution on primal arrows requires the componentwise
inverse transpose.
"""

from __future__ import annotations

import collections
import math
from array import array
from contextvars import ContextVar
from dataclasses import dataclass
from functools import lru_cache
from typing import Callable, Iterable, Iterator, Mapping, Sequence

from sympy.combinatorics import Permutation, PermutationGroup

from .cubic_lines import gf2_inverse_columns
from .dense_gf2 import (
    DenseGF2Keys,
    DenseGF2Neighbors,
    dense_gf2_action_neighbors,
    dense_gf2_closed_action_neighbors,
    dense_gf2_closed_subspace_keys,
    dense_gf2_subspace_keys,
    dense_gf2_unpack_basis,
)
from .flags import (
    BipartiteArrowCounts,
    BipartiteDualLayer,
    bipartite_words,
    gf2_complement_basis,
    gf2_extend_bipartite_left,
    gf2_extend_bipartite_right,
    gf2_subspaces_inside,
    gf2_universal_bipartite_next,
    gf2_universal_bipartite_next_dimensions,
)
from .gf2 import (
    GF2Basis,
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_image_basis,
    gf2_rank,
    gf2_standard_basis,
    gf2_subspace_count,
    gf2_subspaces,
    gf2_tensor_endomorphism_columns,
)


GF2BipartiteGroupElement = tuple[tuple[int, ...], tuple[int, ...]]
GF2BipartiteSignature = tuple[BipartiteDualLayer, ...]


@dataclass(frozen=True)
class GF2FlagOrbitProgressEvent:
    """One throttled update from an exact flag-orbit computation.

    ``total`` is ``None`` while a finite total is not yet known. ``detail``
    carries phase-specific indices and exact subgroup or fiber metadata.
    """

    phase: str
    current: int
    total: int | None
    detail: Mapping[str, object]


GF2FlagOrbitProgressCallback = Callable[
    [GF2FlagOrbitProgressEvent],
    None,
]


class _ProgressReporter:
    """Coalesce hot-loop updates before invoking an optional callback."""

    _UPDATE_INTERVAL = 4096

    def __init__(
        self,
        callback: GF2FlagOrbitProgressCallback | None,
    ) -> None:
        if callback is not None and not callable(callback):
            raise TypeError("progress must be callable")
        self.callback = callback
        self.emitted = False
        self._last_current: dict[str, int] = {}

    def emit(
        self,
        phase: str,
        current: int,
        total: int | None,
        detail: Mapping[str, object] | None = None,
        *,
        force: bool = False,
    ) -> None:
        if self.callback is None:
            return
        last_current = self._last_current.get(phase)
        if (
            not force
            and last_current is not None
            and current - last_current < self._UPDATE_INTERVAL
        ):
            return
        self._last_current[phase] = current
        self.emitted = True
        self.callback(
            GF2FlagOrbitProgressEvent(
                phase=phase,
                current=current,
                total=total,
                detail=dict(detail or {}),
            )
        )


_ACTIVE_PROGRESS_REPORTER: ContextVar[_ProgressReporter | None] = (
    ContextVar(
        "cartan_rank_two_flag_orbit_progress",
        default=None,
    )
)


@dataclass(frozen=True)
class GF2BipartiteFlagOrbit:
    """One quotient-dual flag modulo homogeneous arrow changes."""

    signature: GF2BipartiteSignature
    raw_weight: int
    stabilizer_order: int
    stabilizer_generators: tuple[GF2BipartiteGroupElement, ...]


@dataclass(frozen=True)
class GF2BipartiteFlagOrbitStage:
    """One exact recursive extension stage."""

    degree: int
    target_dimensions: tuple[int, int]
    required_next_dimensions: tuple[int, int] | None
    input_orbit_count: int
    input_raw_flag_count: int
    representative_extension_count: int
    raw_output_flag_count: int
    lookahead_compatible_representative_extension_count: int
    lookahead_compatible_raw_output_flag_count: int
    orbits: tuple[GF2BipartiteFlagOrbit, ...]
    universal_dimension_distribution: tuple[
        tuple[tuple[int, int], int], ...
    ]
    choice_count_distribution: tuple[tuple[int, int], ...]
    parent_stabilizer_order_distribution: tuple[tuple[int, int], ...]

    def summary_dict(self) -> dict[str, object]:
        answer = {
            "degree": self.degree,
            "target_dimensions": list(self.target_dimensions),
            "input_orbit_count": self.input_orbit_count,
            "input_raw_flag_count": self.input_raw_flag_count,
            "representative_extension_count": (
                self.representative_extension_count
            ),
            "raw_output_flag_count": self.raw_output_flag_count,
            "output_orbit_count": len(self.orbits),
            "universal_dimension_distribution_on_orbit_reps": {
                str(key): value
                for key, value in self.universal_dimension_distribution
            },
            "choice_count_distribution_on_orbit_reps": {
                str(key): value
                for key, value in self.choice_count_distribution
            },
            "parent_stabilizer_order_distribution": {
                str(key): value
                for key, value in (
                    self.parent_stabilizer_order_distribution
                )
            },
            "child_raw_weight_distribution": {
                str(key): value
                for key, value in sorted(
                    collections.Counter(
                        orbit.raw_weight for orbit in self.orbits
                    ).items()
                )
            },
            "child_stabilizer_order_distribution": {
                str(key): value
                for key, value in sorted(
                    collections.Counter(
                        orbit.stabilizer_order for orbit in self.orbits
                    ).items()
                )
            },
        }
        if self.required_next_dimensions is not None:
            answer.update(
                {
                    "required_next_dimensions": list(
                        self.required_next_dimensions
                    ),
                    "lookahead_compatible_representative_extension_count": (
                        self.lookahead_compatible_representative_extension_count
                    ),
                    "lookahead_rejected_representative_extension_count": (
                        self.representative_extension_count
                        - self.lookahead_compatible_representative_extension_count
                    ),
                    "lookahead_compatible_raw_output_flag_count": (
                        self.lookahead_compatible_raw_output_flag_count
                    ),
                    "lookahead_rejected_raw_output_flag_count": (
                        self.raw_output_flag_count
                        - self.lookahead_compatible_raw_output_flag_count
                    ),
                }
            )
        return answer


@dataclass(frozen=True)
class GF2BipartiteTransverseQuadraticFlagOrbitStage:
    """Exact degree-two cover after the quadratic ``HH_0`` gate.

    The start-one component is cyclically rotated into the start-zero path
    coordinates.  The retained pairs are precisely those with zero
    intersection there.
    """

    target_dimensions: tuple[int, int]
    primary_start: int
    ambient_pair_count: int
    transverse_pair_count: int
    obstructed_pair_count: int
    primary_subspace_count: int
    primary_orbit_count: int
    quotient_subspace_choices_on_primary_representatives: int
    quotient_subspace_orbits_on_primary_representatives: int
    graph_choices_on_quotient_representatives: int
    orbits: tuple[GF2BipartiteFlagOrbit, ...]

    @property
    def degree(self) -> int:
        return 2

    @property
    def raw_output_flag_count(self) -> int:
        return self.transverse_pair_count

    def summary_dict(self) -> dict[str, object]:
        return {
            "kind": "quadratic-hh0-transverse-flag-orbit-stage",
            "degree": 2,
            "target_dimensions": list(self.target_dimensions),
            "input_orbit_count": 1,
            "input_raw_flag_count": 1,
            "primary_start": self.primary_start,
            "extension_constraint": "quadratic-hh0-transverse",
            "ambient_pair_count": self.ambient_pair_count,
            "transverse_pair_count": self.transverse_pair_count,
            "obstructed_pair_count": self.obstructed_pair_count,
            "unconstrained_representative_extension_count": (
                self.ambient_pair_count
            ),
            "unconstrained_raw_output_flag_count": self.ambient_pair_count,
            "quadratic_hh0_rejected_representative_extensions": (
                self.obstructed_pair_count
            ),
            "quadratic_hh0_rejected_raw_flags": self.obstructed_pair_count,
            "representative_extension_count": self.transverse_pair_count,
            "estimated_representative_extensions": (
                self.transverse_pair_count
            ),
            "primary_subspace_count": self.primary_subspace_count,
            "primary_orbit_count": self.primary_orbit_count,
            "quotient_subspace_choices_on_primary_representatives": (
                self.quotient_subspace_choices_on_primary_representatives
            ),
            "quotient_subspace_orbits_on_primary_representatives": (
                self.quotient_subspace_orbits_on_primary_representatives
            ),
            "graph_choices_on_quotient_representatives": (
                self.graph_choices_on_quotient_representatives
            ),
            "raw_output_flag_count": self.transverse_pair_count,
            "output_orbit_count": len(self.orbits),
            "child_raw_weight_distribution": {
                str(key): value
                for key, value in sorted(
                    collections.Counter(
                        orbit.raw_weight for orbit in self.orbits
                    ).items()
                )
            },
            "child_stabilizer_order_distribution": {
                str(key): value
                for key, value in sorted(
                    collections.Counter(
                        orbit.stabilizer_order for orbit in self.orbits
                    ).items()
                )
            },
        }


@dataclass(frozen=True)
class GF2BipartiteTargetAwareQuadraticFlagOrbitStage:
    """Exact transverse quadratic cover viable for a prescribed cubic layer."""

    quadratic_target_dimensions: tuple[int, int]
    required_cubic_dimensions: tuple[int, int]
    primary_start: int
    ambient_pair_count: int
    transverse_pair_count: int
    obstructed_pair_count: int
    cubic_compatible_pair_count: int
    cubic_incompatible_pair_count: int
    primary_subspace_count: int
    primary_orbit_count: int
    quotient_subspace_choices_on_primary_representatives: int
    quotient_subspace_orbits_on_primary_representatives: int
    graph_choices_on_quotient_representatives: int
    cubic_compatible_graph_choices_on_quotient_representatives: int
    orbits: tuple[GF2BipartiteFlagOrbit, ...]

    @property
    def degree(self) -> int:
        return 2

    @property
    def raw_output_flag_count(self) -> int:
        return self.cubic_compatible_pair_count

    def summary_dict(self) -> dict[str, object]:
        return {
            "kind": (
                "quadratic-hh0-cubic-target-aware-flag-orbit-stage"
            ),
            "degree": 2,
            "target_dimensions": list(
                self.quadratic_target_dimensions
            ),
            "required_cubic_dimensions": list(
                self.required_cubic_dimensions
            ),
            "input_orbit_count": 1,
            "input_raw_flag_count": 1,
            "primary_start": self.primary_start,
            "extension_constraint": (
                "quadratic-hh0-transverse-and-cubic-target-viable"
            ),
            "ambient_pair_count": self.ambient_pair_count,
            "transverse_pair_count": self.transverse_pair_count,
            "obstructed_pair_count": self.obstructed_pair_count,
            "cubic_compatible_pair_count": (
                self.cubic_compatible_pair_count
            ),
            "cubic_incompatible_pair_count": (
                self.cubic_incompatible_pair_count
            ),
            "unconstrained_representative_extension_count": (
                self.ambient_pair_count
            ),
            "unconstrained_raw_output_flag_count": (
                self.ambient_pair_count
            ),
            "quadratic_hh0_rejected_representative_extensions": (
                self.obstructed_pair_count
            ),
            "quadratic_hh0_rejected_raw_flags": (
                self.obstructed_pair_count
            ),
            "cubic_target_rejected_representative_extensions": (
                self.cubic_incompatible_pair_count
            ),
            "cubic_target_rejected_raw_flags": (
                self.cubic_incompatible_pair_count
            ),
            "representative_extension_count": (
                self.cubic_compatible_pair_count
            ),
            "estimated_representative_extensions": (
                self.cubic_compatible_pair_count
            ),
            "primary_subspace_count": self.primary_subspace_count,
            "primary_orbit_count": self.primary_orbit_count,
            "quotient_subspace_choices_on_primary_representatives": (
                self.quotient_subspace_choices_on_primary_representatives
            ),
            "quotient_subspace_orbits_on_primary_representatives": (
                self.quotient_subspace_orbits_on_primary_representatives
            ),
            "factorized_subspace_choices": (
                self.primary_subspace_count
                + self.quotient_subspace_choices_on_primary_representatives
            ),
            "graph_choices_on_quotient_representatives": (
                self.graph_choices_on_quotient_representatives
            ),
            "graph_rank_tests": (
                self.graph_choices_on_quotient_representatives
            ),
            "graph_compatibility_method": (
                "fixed-extension-quotient-rank"
            ),
            "cubic_compatible_graph_choices_on_quotient_representatives": (
                self.cubic_compatible_graph_choices_on_quotient_representatives
            ),
            "cubic_incompatible_graph_choices_on_quotient_representatives": (
                self.graph_choices_on_quotient_representatives
                - self.cubic_compatible_graph_choices_on_quotient_representatives
            ),
            "raw_output_flag_count": self.cubic_compatible_pair_count,
            "output_orbit_count": len(self.orbits),
            "child_raw_weight_distribution": {
                str(key): value
                for key, value in sorted(
                    collections.Counter(
                        orbit.raw_weight for orbit in self.orbits
                    ).items()
                )
            },
            "child_stabilizer_order_distribution": {
                str(key): value
                for key, value in sorted(
                    collections.Counter(
                        orbit.stabilizer_order for orbit in self.orbits
                    ).items()
                )
            },
        }


@dataclass(frozen=True)
class GF2BipartiteTargetAwareQuadraticWorkLimits:
    """Optional incomplete-coverage guards for bounded diagnostics."""

    factorized_subspace_choices: int | None = None
    graph_rank_tests: int | None = None
    compatible_graph_choices: int | None = None
    output_orbits: int | None = None

    def __post_init__(self) -> None:
        values = (
            self.factorized_subspace_choices,
            self.graph_rank_tests,
            self.compatible_graph_choices,
            self.output_orbits,
        )
        if any(
            value is not None
            and (
                not isinstance(value, int)
                or isinstance(value, bool)
                or value <= 0
            )
            for value in values
        ):
            raise ValueError(
                "target-aware quadratic work limits must be positive "
                "integers or None"
            )

    def to_dict(self) -> dict[str, int | None]:
        return {
            "factorized_subspace_choices": (
                self.factorized_subspace_choices
            ),
            "graph_rank_tests": self.graph_rank_tests,
            "compatible_graph_choices": self.compatible_graph_choices,
            "output_orbits": self.output_orbits,
        }


class GF2BipartiteTargetAwareQuadraticWorkLimitExceeded(
    RuntimeError
):
    """A monotone operational guard stopped an incomplete orbit cover."""

    def __init__(
        self,
        *,
        phase: str,
        count: int,
        limit: int,
        counts: dict[str, int],
    ) -> None:
        self.phase = phase
        self.count = count
        self.limit = limit
        self.counts = dict(counts)
        super().__init__(
            f"target-aware quadratic {phase} count {count} exceeds "
            f"cap {limit}"
        )

    def to_dict(self) -> dict[str, object]:
        return {
            "phase": self.phase,
            "count": self.count,
            "limit": self.limit,
            "counts_before_stop": dict(self.counts),
            "meaning": (
                "operational incomplete-cover guard; never a closure"
            ),
        }


class GF2BipartiteOrdinaryStageWorkLimitExceeded(RuntimeError):
    """A monotone per-parent guard stopped an incomplete ordinary stage."""

    def __init__(
        self,
        *,
        degree: int,
        parent_index: int,
        parent_total: int,
        subspace_choices: int,
        component_choice_totals: tuple[int, int],
        limit: int,
    ) -> None:
        self.degree = degree
        self.parent_index = parent_index
        self.parent_total = parent_total
        self.subspace_choices = subspace_choices
        self.component_choice_totals = tuple(component_choice_totals)
        self.limit = limit
        super().__init__(
            f"degree-{degree} parent {parent_index}/{parent_total} needs "
            f"{max(subspace_choices, *component_choice_totals)} subspace "
            f"choices, exceeding cap {limit}"
        )

    def to_dict(self) -> dict[str, object]:
        return {
            "degree": self.degree,
            "parent_index": self.parent_index,
            "parent_total": self.parent_total,
            "subspace_choices": self.subspace_choices,
            "component_choice_totals": list(self.component_choice_totals),
            "limit": self.limit,
            "meaning": (
                "operational incomplete-cover guard; never a closure"
            ),
        }


@dataclass(frozen=True)
class _GF2ComponentSubspaceOrbit:
    """One component-subspace orbit and its exact stabilizer."""

    representative: GF2Basis
    orbit_size: int
    stabilizer_order: int
    stabilizer_generators: tuple[GF2BipartiteGroupElement, ...]


def _gl_order(dimension: int) -> int:
    return math.prod(
        (1 << dimension) - (1 << index)
        for index in range(dimension)
    )


def gf2_bipartite_arrow_change_order(
    arrows: BipartiteArrowCounts,
) -> int:
    """Return ``|GL(arrows[0],2) x GL(arrows[1],2)|``."""

    bipartite_words(arrows, 0, 1)
    return _gl_order(arrows[0]) * _gl_order(arrows[1])


def _identity_matrix(dimension: int) -> tuple[int, ...]:
    return tuple(1 << index for index in range(dimension))


def _identity_element(
    arrows: BipartiteArrowCounts,
) -> GF2BipartiteGroupElement:
    return (_identity_matrix(arrows[0]), _identity_matrix(arrows[1]))


def _gl_generators(dimension: int) -> tuple[tuple[int, ...], ...]:
    if dimension <= 1:
        return ()
    if dimension == 3:
        identity = _identity_matrix(3)
        cycle = (identity[2], identity[0], identity[1])
        transvection = list(identity)
        transvection[0] ^= identity[1]
        return cycle, tuple(transvection)
    generators = []
    for index in range(dimension - 1):
        swap = list(_identity_matrix(dimension))
        swap[index], swap[index + 1] = swap[index + 1], swap[index]
        generators.append(tuple(swap))
    transvection = list(_identity_matrix(dimension))
    transvection[0] ^= 1 << 1
    generators.append(tuple(transvection))
    return tuple(generators)


def _paired_gl3_square_generators(
) -> tuple[GF2BipartiteGroupElement, ...]:
    """Return two generators of ``GL(3,2) x GL(3,2)``."""

    identity = _identity_matrix(3)
    cycle, first_shear = _gl_generators(3)
    second_shear = list(identity)
    second_shear[1] ^= identity[0]
    second_shear[2] ^= identity[1]
    return (
        (cycle, cycle),
        (first_shear, tuple(second_shear)),
    )


def _two_gl_generators(
    dimension: int,
) -> tuple[tuple[int, ...], ...]:
    """Return the standard cycle/transvection pair for ``GL(dimension, 2)``."""

    if dimension <= 1:
        return ()
    identity = _identity_matrix(dimension)
    cycle = (identity[-1], *identity[:-1])
    transvection = list(identity)
    transvection[0] ^= identity[1]
    return cycle, tuple(transvection)


def _group_generators(
    arrows: BipartiteArrowCounts,
) -> tuple[GF2BipartiteGroupElement, ...]:
    if arrows == (3, 3):
        # Pairing the two component generators cuts the dominant orbit
        # traversal from six action edges per subspace to two.  The exact
        # full product order is checked when these candidates are compacted.
        return _paired_gl3_square_generators()
    identities = _identity_element(arrows)
    paired = ()
    if arrows[0] != arrows[1] and min(arrows) > 1:
        first = _two_gl_generators(arrows[0])
        second = _two_gl_generators(arrows[1])
        paired = tuple(zip(first, second, strict=True))
    rows = [
        (generator, identities[1])
        for generator in _gl_generators(arrows[0])
    ]
    rows.extend(
        (identities[0], generator)
        for generator in _gl_generators(arrows[1])
    )
    # The paired generators normally generate the full product for unequal
    # nontrivial factors.  The componentwise rows are a completion-safe
    # fallback: _compact_generators certifies the exact target order and reads
    # them only if the paired subgroup is proper.
    return (*paired, *rows)


def _compose_columns(
    left: Sequence[int],
    right: Sequence[int],
) -> tuple[int, ...]:
    images = []
    for column in right:
        image = 0
        value = column
        while value:
            pivot = value & -value
            image ^= left[pivot.bit_length() - 1]
            value ^= pivot
        images.append(image)
    return tuple(images)


def _compose_elements(
    left: GF2BipartiteGroupElement,
    right: GF2BipartiteGroupElement,
) -> GF2BipartiteGroupElement:
    return (
        _compose_columns(left[0], right[0]),
        _compose_columns(left[1], right[1]),
    )


@lru_cache(maxsize=None)
def _inverse_element(
    element: GF2BipartiteGroupElement,
) -> GF2BipartiteGroupElement:
    return (
        gf2_inverse_columns(element[0]),
        gf2_inverse_columns(element[1]),
    )


@dataclass(frozen=True)
class _GF2GL3SquareCodec:
    blocks: tuple[tuple[int, ...], ...]
    block_indices: Mapping[tuple[int, ...], int]
    multiplication: tuple[tuple[int, ...], ...]
    inverse_blocks: tuple[int, ...]

    def encode(self, element: GF2BipartiteGroupElement) -> int:
        return (
            self.block_indices[element[0]] * 168
            + self.block_indices[element[1]]
        )

    def decode(self, value: int) -> GF2BipartiteGroupElement:
        first, second = divmod(value, 168)
        return self.blocks[first], self.blocks[second]

    def compose(self, left: int, right: int) -> int:
        left_first, left_second = divmod(left, 168)
        right_first, right_second = divmod(right, 168)
        return (
            self.multiplication[left_first][right_first] * 168
            + self.multiplication[left_second][right_second]
        )

    def inverse(self, value: int) -> int:
        first, second = divmod(value, 168)
        return (
            self.inverse_blocks[first] * 168
            + self.inverse_blocks[second]
        )


@lru_cache(maxsize=1)
def _gl3_square_codec() -> _GF2GL3SquareCodec:
    identity = _identity_matrix(3)
    block_group = {identity}
    pending = [identity]
    for current in pending:
        for generator in _gl_generators(3):
            product = _compose_columns(generator, current)
            if product not in block_group:
                block_group.add(product)
                pending.append(product)
    blocks = tuple(sorted(block_group))
    if len(blocks) != 168:
        raise RuntimeError("the exact GL(3,2) block group changed")
    block_indices = {
        block: index for index, block in enumerate(blocks)
    }
    multiplication = tuple(
        tuple(
            block_indices[_compose_columns(left, right)]
            for right in blocks
        )
        for left in blocks
    )
    inverse_blocks = tuple(
        block_indices[gf2_inverse_columns(block)]
        for block in blocks
    )
    return _GF2GL3SquareCodec(
        blocks=blocks,
        block_indices=block_indices,
        multiplication=multiplication,
        inverse_blocks=inverse_blocks,
    )


def _tensor_columns(*factors: Sequence[int]) -> tuple[int, ...]:
    answer = tuple(factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


@lru_cache(maxsize=None)
def _validate_group_element(
    element: GF2BipartiteGroupElement,
) -> None:
    if len(element) != 2 or any(not matrix for matrix in element):
        raise ValueError("a bipartite group element needs two nonempty blocks")
    for matrix in element:
        gf2_inverse_columns(matrix)


def _checked_group_element(element) -> GF2BipartiteGroupElement:
    try:
        normalized = tuple(tuple(matrix) for matrix in element)
    except TypeError as error:
        raise ValueError("invalid bipartite group element") from error
    if len(normalized) != 2:
        raise ValueError("a bipartite group element needs two blocks")
    checked = (normalized[0], normalized[1])
    _validate_group_element(checked)
    return checked


def _checked_element_for_arrows(
    element,
    arrows: BipartiteArrowCounts,
) -> GF2BipartiteGroupElement:
    checked = _checked_group_element(element)
    if tuple(map(len, checked)) != tuple(arrows):
        raise ValueError("group-element block sizes do not match the arrows")
    return checked


def gf2_gl_generators(dimension: int) -> tuple[tuple[int, ...], ...]:
    """Return a compact elementary generating set for ``GL(dimension, 2)``."""

    if (
        not isinstance(dimension, int)
        or isinstance(dimension, bool)
        or dimension < 1
    ):
        raise ValueError("dimension must be a positive integer")
    return _gl_generators(dimension)


def gf2_bipartite_identity_element(
    arrows: BipartiteArrowCounts,
) -> GF2BipartiteGroupElement:
    """Return the identity arrow-coordinate change for a bipartite quiver."""

    arrows = tuple(arrows)
    gf2_bipartite_arrow_change_order(arrows)
    return _identity_element(arrows)


def gf2_compose_bipartite_group_elements(
    left: GF2BipartiteGroupElement,
    right: GF2BipartiteGroupElement,
) -> GF2BipartiteGroupElement:
    """Compose two column-encoded bipartite arrow-coordinate changes."""

    checked_left = _checked_group_element(left)
    checked_right = _checked_group_element(right)
    if tuple(map(len, checked_left)) != tuple(map(len, checked_right)):
        raise ValueError("group elements have different block sizes")
    return _compose_elements(checked_left, checked_right)


def gf2_generated_bipartite_group_elements(
    generators: Sequence[GF2BipartiteGroupElement],
    arrows: BipartiteArrowCounts,
) -> frozenset[GF2BipartiteGroupElement]:
    """Enumerate the finite subgroup generated by explicit arrow changes."""

    arrows = tuple(arrows)
    identity = gf2_bipartite_identity_element(arrows)
    checked_generators = tuple(
        _checked_element_for_arrows(generator, arrows)
        for generator in generators
    )
    group = {identity}
    pending = [identity]
    while pending:
        current = pending.pop()
        for generator in checked_generators:
            product = _compose_elements(generator, current)
            if product not in group:
                group.add(product)
                pending.append(product)
    return frozenset(group)


def gf2_generated_bipartite_group_order(
    generators: Sequence[GF2BipartiteGroupElement],
    arrows: BipartiteArrowCounts,
) -> int:
    """Return the exact order generated by explicit bipartite arrow changes.

    This uses the faithful permutation action on the nonzero vectors in the
    two arrow spaces, so it does not enumerate every matrix in the subgroup.
    """

    arrows = tuple(arrows)
    gf2_bipartite_identity_element(arrows)
    checked = tuple(
        _checked_element_for_arrows(generator, arrows)
        for generator in generators
    )
    if not checked:
        return 1
    return int(
        PermutationGroup(
            [_element_permutation(generator, arrows) for generator in checked]
        ).order()
    )


@lru_cache(maxsize=None)
def _action_columns(
    g0: tuple[int, ...],
    g1: tuple[int, ...],
    start: int,
    degree: int,
) -> tuple[int, ...]:
    factors = []
    vertex = start
    for _index in range(degree):
        factors.append(g0 if vertex == 0 else g1)
        vertex = 1 - vertex
    return _tensor_columns(*factors)


_SMALL_LINEAR_MAP_TABLE_MAX_SOURCE_DIMENSION = 12


@lru_cache(maxsize=256)
def _small_linear_map_value_table(
    columns: tuple[int, ...],
) -> tuple[int, ...]:
    """Tabulate a repeatedly used small linear map on its whole source."""

    values = [0] * (1 << len(columns))
    for value in range(1, len(values)):
        bit = value & -value
        values[value] = (
            values[value ^ bit]
            ^ columns[bit.bit_length() - 1]
        )
    return tuple(values)


def _canonical_independent_basis_3(
    values: tuple[int, int, int],
) -> GF2Basis:
    """Reduce three independent rows to the canonical basis."""

    first, second, third = values
    if second > first:
        first, second = second, first
    if third > first:
        first, third = third, first
    pivot = 1 << (first.bit_length() - 1)
    if second & pivot:
        second ^= first
    if third & pivot:
        third ^= first

    if third > second:
        second, third = third, second
    pivot = 1 << (second.bit_length() - 1)
    if first & pivot:
        first ^= second
    if third & pivot:
        third ^= second

    pivot = 1 << (third.bit_length() - 1)
    if first & pivot:
        first ^= third
    if second & pivot:
        second ^= third
    return first, second, third


def _canonical_independent_basis_4(
    values: tuple[int, int, int, int],
) -> GF2Basis:
    """Reduce four independent rows to the canonical basis."""

    first, second, third, fourth = values
    if second > first:
        first, second = second, first
    if third > first:
        first, third = third, first
    if fourth > first:
        first, fourth = fourth, first
    pivot = 1 << (first.bit_length() - 1)
    if second & pivot:
        second ^= first
    if third & pivot:
        third ^= first
    if fourth & pivot:
        fourth ^= first

    if third > second:
        second, third = third, second
    if fourth > second:
        second, fourth = fourth, second
    pivot = 1 << (second.bit_length() - 1)
    if first & pivot:
        first ^= second
    if third & pivot:
        third ^= second
    if fourth & pivot:
        fourth ^= second

    if fourth > third:
        third, fourth = fourth, third
    pivot = 1 << (third.bit_length() - 1)
    if first & pivot:
        first ^= third
    if second & pivot:
        second ^= third
    if fourth & pivot:
        fourth ^= third

    pivot = 1 << (fourth.bit_length() - 1)
    if first & pivot:
        first ^= fourth
    if second & pivot:
        second ^= fourth
    if third & pivot:
        third ^= fourth
    return first, second, third, fourth


def _repeated_linear_map_image_basis(
    columns: Sequence[int],
    basis: Iterable[int],
) -> GF2Basis:
    """Apply a validated repeated small map, falling back outside the table cap."""

    column_values = tuple(columns)
    basis_values = tuple(basis)
    if (
        len(column_values)
        > _SMALL_LINEAR_MAP_TABLE_MAX_SOURCE_DIMENSION
        or any(
            value < 0 or value >= 1 << len(column_values)
            for value in basis_values
        )
    ):
        return gf2_image_basis(column_values, basis_values)
    table = _small_linear_map_value_table(column_values)
    if len(column_values) == 9 and len(basis_values) == 3:
        return _canonical_independent_basis_3(
            tuple(table[value] for value in basis_values)
        )
    if len(column_values) == 9 and len(basis_values) == 4:
        return _canonical_independent_basis_4(
            tuple(table[value] for value in basis_values)
        )
    return gf2_canonical_basis(
        table[value] for value in basis_values
    )


def gf2_transform_bipartite_layer(
    layer: BipartiteDualLayer,
    element: GF2BipartiteGroupElement,
    degree: int,
) -> BipartiteDualLayer:
    """Apply one quotient-dual arrow-coordinate change to a layer."""

    if (
        not isinstance(degree, int)
        or isinstance(degree, bool)
        or degree < 1
    ):
        raise ValueError("degree must be a positive integer")
    element = _checked_group_element(element)
    return _transform_bipartite_layer_checked(layer, element, degree)


def _transform_bipartite_layer_checked(
    layer: BipartiteDualLayer,
    element: GF2BipartiteGroupElement,
    degree: int,
) -> BipartiteDualLayer:
    """Transform a layer after the public argument checks have passed."""

    g0, g1 = element
    return (
        _repeated_linear_map_image_basis(
            _action_columns(g0, g1, 0, degree),
            layer[0],
        ),
        _repeated_linear_map_image_basis(
            _action_columns(g0, g1, 1, degree),
            layer[1],
        ),
    )


def gf2_transform_bipartite_signature(
    signature: GF2BipartiteSignature,
    element: GF2BipartiteGroupElement,
) -> GF2BipartiteSignature:
    """Apply one quotient-dual arrow-coordinate change to a flag."""

    if not signature:
        raise ValueError("a quotient-dual signature cannot be empty")
    element = _checked_group_element(element)
    if any(
        signature[0][start]
        != gf2_standard_basis(len(element[start]))
        for start in (0, 1)
    ):
        raise ValueError(
            "the degree-one layer and group element have different arrows"
        )
    return tuple(
        layer
        if degree == 1
        else gf2_transform_bipartite_layer(layer, element, degree)
        for degree, layer in enumerate(signature, start=1)
    )


def gf2_bipartite_signature_action_permutations(
    signatures: Sequence[GF2BipartiteSignature],
    generators: Sequence[GF2BipartiteGroupElement],
) -> tuple[tuple[int, ...], ...]:
    """Return exact generator permutations on a closed signature universe."""

    signatures = tuple(signatures)
    if not signatures or len(set(signatures)) != len(signatures):
        raise ValueError("signatures must be a nonempty duplicate-free set")
    lookup = {
        signature: index for index, signature in enumerate(signatures)
    }
    permutations = []
    for generator in generators:
        checked = _checked_group_element(generator)
        images = []
        for signature in signatures:
            transformed = gf2_transform_bipartite_signature(
                signature,
                checked,
            )
            image = lookup.get(transformed)
            if image is None:
                raise ValueError(
                    "a generator left the supplied signature universe"
                )
            images.append(image)
        if len(set(images)) != len(signatures):
            raise RuntimeError("a group generator did not act bijectively")
        permutations.append(tuple(images))
    return tuple(permutations)


def _element_permutation(
    element: GF2BipartiteGroupElement,
    arrows: BipartiteArrowCounts,
) -> Permutation:
    sizes = tuple((1 << dimension) - 1 for dimension in arrows)
    offsets = (0, sizes[0])
    images = list(range(sum(sizes)))
    for start, matrix in enumerate(element):
        for value in range(1, 1 << arrows[start]):
            image = gf2_apply_linear_map(matrix, value)
            images[offsets[start] + value - 1] = (
                offsets[start] + image - 1
            )
    return Permutation(images, size=sum(sizes))


def _compact_generators(
    generators: Iterable[GF2BipartiteGroupElement],
    arrows: BipartiteArrowCounts,
    expected_order: int,
    *,
    progress: _ProgressReporter | None = None,
    progress_phase: str = "stabilizer-selection",
    progress_detail: Mapping[str, object] | None = None,
    candidate_upper_bound: int | None = None,
) -> tuple[GF2BipartiteGroupElement, ...]:
    reporter = progress or _ACTIVE_PROGRESS_REPORTER.get()
    detail = dict(progress_detail or {})
    detail["expected_order"] = expected_order
    if candidate_upper_bound is not None:
        detail["candidate_upper_bound"] = candidate_upper_bound
    reporter and reporter.emit(
        progress_phase,
        0,
        None,
        detail,
        force=True,
    )
    identity = _identity_element(arrows)
    if expected_order == 1:
        if reporter is not None:
            reporter.emit(
                progress_phase,
                0,
                0,
                {
                    **detail,
                    "selected_generators": 0,
                },
                force=True,
            )
        return ()

    selected_elements: list[GF2BipartiteGroupElement] = []
    selected_permutations: list[Permutation] = []
    subgroup: PermutationGroup | None = None
    examined = 0
    for element in generators:
        examined += 1
        if reporter is not None:
            reporter.emit(
                progress_phase,
                examined,
                None,
                {
                    **detail,
                    "selected_generators": len(selected_elements),
                },
            )
        if element == identity:
            continue
        permutation = _element_permutation(element, arrows)
        if subgroup is not None and subgroup.contains(permutation):
            continue
        extended = PermutationGroup(
            [*selected_permutations, permutation]
        )
        order = int(extended.order())
        if expected_order % order:
            if reporter is not None:
                reporter.emit(
                    progress_phase,
                    examined,
                    examined,
                    {
                        **detail,
                        "selected_generators": len(selected_elements),
                        "subgroup_order": order,
                        "status": "invalid-order",
                    },
                    force=True,
                )
            raise RuntimeError("the proposed generators have the wrong order")
        selected_elements.append(element)
        selected_permutations.append(permutation)
        subgroup = extended
        if order == expected_order:
            # Callers supply elements already known to lie in the target
            # stabilizer. Equal finite orders therefore certify equality,
            # so the remaining redundant Schreier elements need not be read.
            if reporter is not None:
                reporter.emit(
                    progress_phase,
                    examined,
                    examined,
                    {
                        **detail,
                        "selected_generators": len(selected_elements),
                        "subgroup_order": order,
                    },
                    force=True,
                )
            return tuple(selected_elements)

    if reporter is not None:
        reporter.emit(
            progress_phase,
            examined,
            examined,
            {
                **detail,
                "selected_generators": len(selected_elements),
                "status": "incomplete",
            },
            force=True,
        )
    raise RuntimeError("the proposed generators have the wrong order")


def gf2_initial_bipartite_flag_orbit(
    arrows: BipartiteArrowCounts,
) -> GF2BipartiteFlagOrbit:
    """Return the unique full degree-one flag and its arrow-change group."""

    order = gf2_bipartite_arrow_change_order(arrows)
    first = (
        gf2_standard_basis(len(bipartite_words(arrows, 0, 1))),
        gf2_standard_basis(len(bipartite_words(arrows, 1, 1))),
    )
    generators = _compact_generators(
        _group_generators(arrows),
        arrows,
        order,
    )
    return GF2BipartiteFlagOrbit(
        signature=(first,),
        raw_weight=1,
        stabilizer_order=order,
        stabilizer_generators=generators,
    )


def _finite_subspace_orbits(
    choices: Sequence[GF2Basis],
    generators: Sequence[GF2BipartiteGroupElement],
    *,
    group_order: int,
    arrows: BipartiteArrowCounts,
    action: Callable[
        [GF2Basis, GF2BipartiteGroupElement],
        GF2Basis,
    ],
    universe_label: str,
    progress: _ProgressReporter | None = None,
    progress_phase: str = "subspace",
    progress_detail: Mapping[str, object] | None = None,
) -> tuple[_GF2ComponentSubspaceOrbit, ...]:
    """Take exact subspace orbits while retaining original group elements."""

    reporter = progress or _ACTIVE_PROGRESS_REPORTER.get()
    base_detail = {
        "universe": universe_label,
        **dict(progress_detail or {}),
    }
    choices = tuple(choices)
    choice_set = frozenset(choices)
    if len(choice_set) != len(choices):
        raise ValueError("component subspace choices are duplicated")
    if not choice_set:
        if reporter is not None:
            for suffix in (
                "classified-choices",
                "orbit-traversal",
                "orbits",
            ):
                reporter.emit(
                    f"{progress_phase}-{suffix}",
                    0,
                    0,
                    base_detail,
                    force=True,
                )
        return ()
    unseen = set(choice_set)
    ordered_choices = tuple(sorted(choices))
    next_seed_index = 0
    generators = tuple(generators)
    rows = []
    classified_count = 0
    traversed_edges = 0
    traversal_edge_total = len(choices) * len(generators)
    if reporter is not None:
        reporter.emit(
            f"{progress_phase}-classified-choices",
            0,
            len(choices),
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-orbit-traversal",
            0,
            traversal_edge_total,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-orbits",
            0,
            None,
            base_detail,
            force=True,
        )
    while unseen:
        while ordered_choices[next_seed_index] not in unseen:
            next_seed_index += 1
        seed = ordered_choices[next_seed_index]
        transversal = {seed: _identity_element(arrows)}
        # Breadth-first, in step with the dense routes so both build the
        # same Schreier tree and select the same stabilizer generators.
        orbit = [seed]
        cursor = 0
        while cursor < len(orbit):
            current = orbit[cursor]
            cursor += 1
            current_transversal = transversal[current]
            for generator in generators:
                traversed_edges += 1
                if reporter is not None:
                    reporter.emit(
                        f"{progress_phase}-orbit-traversal",
                        traversed_edges,
                        traversal_edge_total,
                        {
                            **base_detail,
                            "orbit_index": len(rows) + 1,
                        },
                    )
                image = action(current, generator)
                if image not in choice_set:
                    raise RuntimeError(
                        f"a subgroup left its {universe_label} universe"
                    )
                if image not in transversal:
                    transversal[image] = _compose_elements(
                        generator,
                        current_transversal,
                    )
                    orbit.append(image)
        orbit_set = set(orbit)
        unseen.difference_update(orbit_set)
        orbit_size = len(orbit)
        classified_count += orbit_size
        if reporter is not None:
            reporter.emit(
                f"{progress_phase}-classified-choices",
                classified_count,
                len(choices),
                {
                    **base_detail,
                    "orbit_index": len(rows) + 1,
                },
            )
        if group_order % orbit_size:
            raise RuntimeError(
                "component orbit does not divide its acting group"
            )
        stabilizer_order = group_order // orbit_size

        def schreier_generators() -> Iterator[GF2BipartiteGroupElement]:
            for current in orbit:
                current_transversal = transversal[current]
                for generator in generators:
                    image = action(current, generator)
                    yield _compose_elements(
                        _inverse_element(transversal[image]),
                        _compose_elements(generator, current_transversal),
                    )

        stabilizer_generators = _compact_generators(
            schreier_generators(),
            arrows,
            stabilizer_order,
            progress=reporter,
            progress_phase=(
                f"{progress_phase}-stabilizer-selection"
            ),
            progress_detail={
                **base_detail,
                "orbit_index": len(rows) + 1,
                "orbit_size": orbit_size,
            },
            candidate_upper_bound=orbit_size * len(generators),
        )
        if any(
            action(seed, generator) != seed
            for generator in stabilizer_generators
        ):
            raise RuntimeError(
                f"a compressed generator left the {universe_label}"
            )
        rows.append(
            _GF2ComponentSubspaceOrbit(
                representative=seed,
                orbit_size=orbit_size,
                stabilizer_order=stabilizer_order,
                stabilizer_generators=stabilizer_generators,
            )
        )
        if reporter is not None:
            reporter.emit(
                f"{progress_phase}-orbits",
                len(rows),
                None,
                {
                    **base_detail,
                    "classified_choices": classified_count,
                },
            )
    if sum(row.orbit_size for row in rows) != len(choices):
        raise RuntimeError(f"{universe_label} orbit weights do not reconstruct")
    if reporter is not None:
        reporter.emit(
            f"{progress_phase}-classified-choices",
            len(choices),
            len(choices),
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-orbit-traversal",
            traversal_edge_total,
            traversal_edge_total,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-orbits",
            len(rows),
            len(rows),
            base_detail,
            force=True,
        )
    return tuple(sorted(rows, key=lambda row: row.representative))


def _dense_gl3_square_key_orbits(
    keys: DenseGF2Keys,
    neighbors: DenseGF2Neighbors,
    subspace_dimension: int,
    generators: Sequence[GF2BipartiteGroupElement],
    *,
    group_order: int,
    action: Callable[
        [GF2Basis, GF2BipartiteGroupElement],
        GF2Basis,
    ],
    universe_label: str,
    progress: _ProgressReporter | None = None,
    progress_phase: str = "subspace",
    progress_detail: Mapping[str, object] | None = None,
) -> tuple[_GF2ComponentSubspaceOrbit, ...]:
    """Traverse one certified packed ``GL(3,2)^2``-stable key universe."""

    ambient_dimension = 9
    arrows = (3, 3)
    generators = tuple(generators)
    choice_count = len(keys)
    if (
        not choice_count
        or not generators
        or not 1 <= subspace_dimension <= 7
        or group_order < 1
        or 28_224 % group_order
        or neighbors.shape != (choice_count, len(generators))
    ):
        raise ValueError("unsupported dense GL(3,2)-square key universe")
    reporter = progress or _ACTIVE_PROGRESS_REPORTER.get()
    base_detail = {
        "universe": universe_label,
        **dict(progress_detail or {}),
    }
    traversal_edge_total = choice_count * len(generators)
    codec = _gl3_square_codec()
    generator_ids = tuple(
        codec.encode(generator) for generator in generators
    )
    generator_left_products = tuple(
        array(
            "H",
            (
                codec.compose(generator_id, value)
                for value in range(28_224)
            ),
        )
        for generator_id in generator_ids
    )
    identity_id = codec.encode(_identity_element(arrows))
    unset_transporter = (1 << 16) - 1
    transporters = array("H", [unset_transporter]) * choice_count
    classified = bytearray(choice_count)
    rows = []
    classified_count = 0
    traversed_edges = 0
    next_seed = 0
    while next_seed < choice_count:
        while next_seed < choice_count and classified[next_seed]:
            next_seed += 1
        if next_seed == choice_count:
            break
        seed = next_seed
        transporters[seed] = identity_id
        # Breadth-first, in step with the other orbit routes so all
        # build the same Schreier tree and stabilizer generators.
        orbit = [seed]
        cursor = 0
        while cursor < len(orbit):
            current = orbit[cursor]
            cursor += 1
            current_transporter = transporters[current]
            for generator_index in range(len(generators)):
                image = int(neighbors[current, generator_index])
                if transporters[image] == unset_transporter:
                    transporters[image] = generator_left_products[
                        generator_index
                    ][current_transporter]
                    orbit.append(image)
            traversed_edges += len(generators)
            if reporter is not None:
                reporter.emit(
                    f"{progress_phase}-orbit-traversal",
                    traversed_edges,
                    traversal_edge_total,
                    {
                        **base_detail,
                        "orbit_index": len(rows) + 1,
                    },
                )
        orbit_size = len(orbit)
        if group_order % orbit_size:
            raise RuntimeError(
                "dense component orbit does not divide its acting group"
            )
        stabilizer_order = group_order // orbit_size

        def schreier_generators() -> Iterator[GF2BipartiteGroupElement]:
            for current in orbit:
                current_transporter = transporters[current]
                for generator_index in range(len(generators)):
                    image = int(neighbors[current, generator_index])
                    image_transporter = transporters[image]
                    if image_transporter == unset_transporter:
                        raise RuntimeError(
                            "a dense Schreier edge left its orbit"
                        )
                    yield codec.decode(
                        codec.compose(
                            codec.inverse(image_transporter),
                            generator_left_products[generator_index][
                                current_transporter
                            ],
                        )
                    )

        stabilizer_generators = _compact_generators(
            schreier_generators(),
            arrows,
            stabilizer_order,
            progress=reporter,
            progress_phase=(
                f"{progress_phase}-stabilizer-selection"
            ),
            progress_detail={
                **base_detail,
                "orbit_index": len(rows) + 1,
                "orbit_size": orbit_size,
            },
            candidate_upper_bound=orbit_size * len(generators),
        )
        representative = dense_gf2_unpack_basis(
            int(keys[seed]),
            ambient_dimension,
            subspace_dimension,
        )
        if any(
            action(representative, generator) != representative
            for generator in stabilizer_generators
        ):
            raise RuntimeError(
                f"a compressed generator left the {universe_label}"
            )
        rows.append(
            _GF2ComponentSubspaceOrbit(
                representative=representative,
                orbit_size=orbit_size,
                stabilizer_order=stabilizer_order,
                stabilizer_generators=stabilizer_generators,
            )
        )
        for index in orbit:
            classified[index] = 1
            transporters[index] = unset_transporter
        classified_count += orbit_size
        if reporter is not None:
            reporter.emit(
                f"{progress_phase}-classified-choices",
                classified_count,
                choice_count,
                {
                    **base_detail,
                    "orbit_index": len(rows),
                },
            )
            reporter.emit(
                f"{progress_phase}-orbits",
                len(rows),
                None,
                {
                    **base_detail,
                    "classified_choices": classified_count,
                },
            )
    if classified_count != choice_count:
        raise RuntimeError(f"{universe_label} orbit weights do not reconstruct")
    if reporter is not None:
        reporter.emit(
            f"{progress_phase}-classified-choices",
            choice_count,
            choice_count,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-orbit-traversal",
            traversal_edge_total,
            traversal_edge_total,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-neighbor-materialization",
            traversal_edge_total,
            traversal_edge_total,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-orbits",
            len(rows),
            len(rows),
            base_detail,
            force=True,
        )
    return tuple(rows)


def _dense_gf2_key_orbits(
    keys: DenseGF2Keys,
    neighbors: DenseGF2Neighbors,
    ambient_dimension: int,
    subspace_dimension: int,
    generators: Sequence[GF2BipartiteGroupElement],
    *,
    group_order: int,
    arrows: BipartiteArrowCounts,
    action: Callable[
        [GF2Basis, GF2BipartiteGroupElement],
        GF2Basis,
    ],
    universe_label: str,
    progress: _ProgressReporter | None = None,
    progress_phase: str = "subspace",
    progress_detail: Mapping[str, object] | None = None,
) -> tuple[_GF2ComponentSubspaceOrbit, ...]:
    """Traverse a certified packed subspace universe with bounded storage."""

    generators = tuple(generators)
    choice_count = len(keys)
    parent_sentinel = (1 << 32) - 1
    if (
        not choice_count
        or not generators
        or len(generators) >= 1 << 8
        or not 1 <= subspace_dimension <= ambient_dimension
        or ambient_dimension * subspace_dimension > 64
        or choice_count >= parent_sentinel
        or group_order < 1
        or neighbors.shape != (choice_count, len(generators))
    ):
        raise ValueError("unsupported dense GF(2) key universe")
    reporter = progress or _ACTIVE_PROGRESS_REPORTER.get()
    base_detail = {
        "universe": universe_label,
        **dict(progress_detail or {}),
    }
    traversal_edge_total = choice_count * len(generators)
    classified = bytearray(choice_count)
    parents = array("I", [parent_sentinel]) * choice_count
    if parents.itemsize != 4:
        raise RuntimeError(
            "dense parent indices require 32-bit unsigned integers"
        )
    parent_generators = bytearray(choice_count)
    rows = []
    classified_count = 0
    traversed_edges = 0
    next_seed = 0
    while next_seed < choice_count:
        while next_seed < choice_count and classified[next_seed]:
            next_seed += 1
        if next_seed == choice_count:
            break
        seed = next_seed
        classified[seed] = 1
        parents[seed] = seed
        # Breadth-first traversal keeps every Schreier parent chain no
        # longer than the orbit diameter, so lazy transporter walks stay
        # short and their per-point caches stay small even on orbits
        # with millions of points.
        orbit = array("I", [seed])
        cursor = 0
        while cursor < len(orbit):
            current = int(orbit[cursor])
            cursor += 1
            for generator_index in range(len(generators)):
                image = int(neighbors[current, generator_index])
                if not classified[image]:
                    classified[image] = 1
                    parents[image] = current
                    parent_generators[image] = generator_index
                    orbit.append(image)
            traversed_edges += len(generators)
            if reporter is not None:
                reporter.emit(
                    f"{progress_phase}-orbit-traversal",
                    traversed_edges,
                    traversal_edge_total,
                    {
                        **base_detail,
                        "orbit_index": len(rows) + 1,
                    },
                )
        orbit_size = len(orbit)
        if group_order % orbit_size:
            raise RuntimeError(
                "dense component orbit does not divide its acting group"
            )
        stabilizer_order = group_order // orbit_size
        transporter_cache = {
            seed: _identity_element(arrows),
        }

        def transporter(
            index: int,
        ) -> GF2BipartiteGroupElement:
            cached = transporter_cache.get(index)
            if cached is not None:
                return cached
            path = []
            current = index
            while current not in transporter_cache:
                parent = int(parents[current])
                if parent == parent_sentinel:
                    raise RuntimeError(
                        "a dense orbit point has no Schreier parent"
                    )
                path.append(current)
                current = parent
            value = transporter_cache[current]
            for child in reversed(path):
                value = _compose_elements(
                    generators[parent_generators[child]],
                    value,
                )
                transporter_cache[child] = value
            return value

        def schreier_generators(
        ) -> Iterator[GF2BipartiteGroupElement]:
            for raw_current in orbit:
                current = int(raw_current)
                current_transporter = transporter(current)
                for generator_index, generator in enumerate(generators):
                    image = int(neighbors[current, generator_index])
                    yield _compose_elements(
                        _inverse_element(transporter(image)),
                        _compose_elements(
                            generator,
                            current_transporter,
                        ),
                    )

        stabilizer_generators = _compact_generators(
            schreier_generators(),
            arrows,
            stabilizer_order,
            progress=reporter,
            progress_phase=(
                f"{progress_phase}-stabilizer-selection"
            ),
            progress_detail={
                **base_detail,
                "orbit_index": len(rows) + 1,
                "orbit_size": orbit_size,
            },
            candidate_upper_bound=orbit_size * len(generators),
        )
        representative = dense_gf2_unpack_basis(
            int(keys[seed]),
            ambient_dimension,
            subspace_dimension,
        )
        if any(
            action(representative, generator) != representative
            for generator in stabilizer_generators
        ):
            raise RuntimeError(
                f"a compressed generator left the {universe_label}"
            )
        rows.append(
            _GF2ComponentSubspaceOrbit(
                representative=representative,
                orbit_size=orbit_size,
                stabilizer_order=stabilizer_order,
                stabilizer_generators=stabilizer_generators,
            )
        )
        classified_count += orbit_size
        if reporter is not None:
            reporter.emit(
                f"{progress_phase}-classified-choices",
                classified_count,
                choice_count,
                {
                    **base_detail,
                    "orbit_index": len(rows),
                },
            )
            reporter.emit(
                f"{progress_phase}-orbits",
                len(rows),
                None,
                {
                    **base_detail,
                    "classified_choices": classified_count,
                },
            )
    if classified_count != choice_count:
        raise RuntimeError(
            f"{universe_label} orbit weights do not reconstruct"
        )
    if reporter is not None:
        reporter.emit(
            f"{progress_phase}-classified-choices",
            choice_count,
            choice_count,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-orbit-traversal",
            traversal_edge_total,
            traversal_edge_total,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-neighbor-materialization",
            traversal_edge_total,
            traversal_edge_total,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-orbits",
            len(rows),
            len(rows),
            base_detail,
            force=True,
        )
    return tuple(rows)


def _dense_bipartite_complete_subspace_orbits(
    ambient_dimension: int,
    subspace_dimension: int,
    generators: Sequence[GF2BipartiteGroupElement],
    *,
    group_order: int,
    arrows: BipartiteArrowCounts,
    action: Callable[
        [GF2Basis, GF2BipartiteGroupElement],
        GF2Basis,
    ],
    universe_label: str,
    enumeration_progress: Callable[[int, int], None] | None = None,
    progress: _ProgressReporter | None = None,
    progress_phase: str = "subspace",
    progress_detail: Mapping[str, object] | None = None,
) -> tuple[_GF2ComponentSubspaceOrbit, ...]:
    """Take exact arrow-change orbits in one packed full Grassmannian."""

    arrows = tuple(arrows)
    generators = tuple(generators)
    choice_count = gf2_subspace_count(
        ambient_dimension,
        subspace_dimension,
    )
    if (
        ambient_dimension != math.prod(arrows)
        or ambient_dimension > 16
        or ambient_dimension * subspace_dimension > 64
        or not 1 <= subspace_dimension < ambient_dimension
        or choice_count >= (1 << 32) - 1
        or group_order < 1
        or gf2_bipartite_arrow_change_order(arrows) % group_order
        or not generators
    ):
        raise ValueError(
            "unsupported dense bipartite orbit universe"
        )
    reporter = progress or _ACTIVE_PROGRESS_REPORTER.get()
    base_detail = {
        "universe": universe_label,
        **dict(progress_detail or {}),
    }
    traversal_edge_total = choice_count * len(generators)
    if reporter is not None:
        reporter.emit(
            f"{progress_phase}-classified-choices",
            0,
            choice_count,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-orbit-traversal",
            0,
            traversal_edge_total,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-neighbor-materialization",
            0,
            traversal_edge_total,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-orbits",
            0,
            None,
            base_detail,
            force=True,
        )
    keys = dense_gf2_subspace_keys(
        ambient_dimension,
        subspace_dimension,
        progress=enumeration_progress,
    )
    action_tables = tuple(
        _small_linear_map_value_table(
            _action_columns(*generator, 0, 2)
        )
        for generator in generators
    )

    def neighbor_progress(current: int, total: int) -> None:
        if reporter is not None:
            reporter.emit(
                f"{progress_phase}-neighbor-materialization",
                current,
                total,
                base_detail,
                force=current in (0, total),
            )

    neighbors = dense_gf2_action_neighbors(
        keys,
        ambient_dimension,
        subspace_dimension,
        action_tables,
        progress=neighbor_progress if reporter is not None else None,
    )
    return _dense_gf2_key_orbits(
        keys,
        neighbors,
        ambient_dimension,
        subspace_dimension,
        generators,
        group_order=group_order,
        arrows=arrows,
        action=action,
        universe_label=universe_label,
        progress=reporter,
        progress_phase=progress_phase,
        progress_detail=progress_detail,
    )


def _dense_gl3_square_subspace_orbits(
    subspace_dimension: int,
    generators: Sequence[GF2BipartiteGroupElement],
    *,
    group_order: int,
    action: Callable[
        [GF2Basis, GF2BipartiteGroupElement],
        GF2Basis,
    ],
    universe_label: str,
    enumeration_progress: Callable[[int, int], None] | None = None,
    progress: _ProgressReporter | None = None,
    progress_phase: str = "subspace",
    progress_detail: Mapping[str, object] | None = None,
) -> tuple[_GF2ComponentSubspaceOrbit, ...]:
    """Take exact full-product orbits in a dense ``Gr(k,9)(GF(2))``."""

    ambient_dimension = 9
    generators = tuple(generators)
    if (
        not 1 <= subspace_dimension <= 7
        or group_order != 28_224
        or not generators
    ):
        raise ValueError("unsupported dense GL(3,2)-square orbit universe")
    reporter = progress or _ACTIVE_PROGRESS_REPORTER.get()
    base_detail = {
        "universe": universe_label,
        **dict(progress_detail or {}),
    }
    keys = dense_gf2_subspace_keys(
        ambient_dimension,
        subspace_dimension,
        progress=enumeration_progress,
    )
    choice_count = len(keys)
    traversal_edge_total = choice_count * len(generators)
    if reporter is not None:
        reporter.emit(
            f"{progress_phase}-classified-choices",
            0,
            choice_count,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-orbit-traversal",
            0,
            traversal_edge_total,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-neighbor-materialization",
            0,
            traversal_edge_total,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-orbits",
            0,
            None,
            base_detail,
            force=True,
        )
    action_tables = tuple(
        _small_linear_map_value_table(
            _action_columns(*generator, 0, 2)
        )
        for generator in generators
    )

    def neighbor_progress(current: int, total: int) -> None:
        if reporter is not None:
            reporter.emit(
                f"{progress_phase}-neighbor-materialization",
                current,
                total,
                base_detail,
                force=current in (0, total),
            )

    neighbors = dense_gf2_action_neighbors(
        keys,
        ambient_dimension,
        subspace_dimension,
        action_tables,
        progress=neighbor_progress if reporter is not None else None,
    )
    return _dense_gl3_square_key_orbits(
        keys,
        neighbors,
        subspace_dimension,
        generators,
        group_order=group_order,
        action=action,
        universe_label=universe_label,
        progress=reporter,
        progress_phase=progress_phase,
        progress_detail=progress_detail,
    )


@lru_cache(maxsize=4)
def _cached_dense_gl3_square_primary_subspace_orbits(
    subspace_dimension: int,
    primary_start: int,
) -> tuple[_GF2ComponentSubspaceOrbit, ...]:
    """Reuse the full ``GL(3,2)^2`` primary cover across target profiles."""

    if primary_start not in (0, 1):
        raise ValueError("a quadratic primary component must be zero or one")
    arrows = (3, 3)
    initial = gf2_initial_bipartite_flag_orbit(arrows)
    reporter = _ACTIVE_PROGRESS_REPORTER.get()
    detail = {
        "ambient_dimension": 9,
        "subspace_dimension": subspace_dimension,
        "component": primary_start,
    }

    def enumeration_progress(current: int, total: int) -> None:
        if reporter is not None:
            reporter.emit(
                "quadratic-primary-dense-subspaces",
                current,
                total,
                detail,
                force=current in (0, total),
            )

    def action(
        subspace: GF2Basis,
        element: GF2BipartiteGroupElement,
    ) -> GF2Basis:
        return _repeated_linear_map_image_basis(
            _action_columns(*element, 0, 2),
            subspace,
        )

    return _dense_gl3_square_subspace_orbits(
        subspace_dimension,
        initial.stabilizer_generators,
        group_order=initial.stabilizer_order,
        action=action,
        universe_label="quadratic primary subspace",
        enumeration_progress=(
            enumeration_progress if reporter is not None else None
        ),
        progress=reporter,
        progress_phase="quadratic-primary-dense",
        progress_detail={"component": primary_start},
    )


_DENSE_COMPLETE_MIN_CHOICES = 8_192
_DENSE_GL3_SQUARE_CLOSED_MIN_CHOICES = 8_192


def _dense_gl3_square_closed_subspace_orbits(
    choices: Sequence[GF2Basis],
    generators: Sequence[GF2BipartiteGroupElement],
    *,
    group_order: int,
    action: Callable[
        [GF2Basis, GF2BipartiteGroupElement],
        GF2Basis,
    ],
    universe_label: str,
    progress: _ProgressReporter | None = None,
    progress_phase: str = "subspace",
    progress_detail: Mapping[str, object] | None = None,
) -> tuple[_GF2ComponentSubspaceOrbit, ...]:
    """Take exact subgroup orbits in a packed closed subset of ``Gr(k,9)``."""

    choices = tuple(choices)
    generators = tuple(generators)
    if (
        not choices
        or not generators
        or group_order < 1
        or 28_224 % group_order
        or len({len(choice) for choice in choices}) != 1
    ):
        raise ValueError(
            "unsupported dense closed GL(3,2)-square orbit universe"
        )
    subspace_dimension = len(choices[0])
    if not 1 <= subspace_dimension <= 7:
        raise ValueError(
            "unsupported dense closed GL(3,2)-square orbit universe"
        )
    reporter = progress or _ACTIVE_PROGRESS_REPORTER.get()
    base_detail = {
        "universe": universe_label,
        **dict(progress_detail or {}),
    }
    choice_count = len(choices)
    traversal_edge_total = choice_count * len(generators)
    if reporter is not None:
        reporter.emit(
            f"{progress_phase}-classified-choices",
            0,
            choice_count,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-orbit-traversal",
            0,
            traversal_edge_total,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-key-packing",
            0,
            choice_count,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-neighbor-materialization",
            0,
            traversal_edge_total,
            base_detail,
            force=True,
        )
        reporter.emit(
            f"{progress_phase}-orbits",
            0,
            None,
            base_detail,
            force=True,
        )
    keys = dense_gf2_closed_subspace_keys(
        choices,
        9,
        subspace_dimension,
    )
    if reporter is not None:
        reporter.emit(
            f"{progress_phase}-key-packing",
            choice_count,
            choice_count,
            base_detail,
            force=True,
        )
    action_tables = tuple(
        _small_linear_map_value_table(
            _action_columns(*generator, 0, 2)
        )
        for generator in generators
    )

    def neighbor_progress(current: int, total: int) -> None:
        if reporter is not None:
            reporter.emit(
                f"{progress_phase}-neighbor-materialization",
                current,
                total,
                base_detail,
                force=current in (0, total),
            )

    neighbors = dense_gf2_closed_action_neighbors(
        keys,
        9,
        subspace_dimension,
        action_tables,
        progress=neighbor_progress if reporter is not None else None,
    )
    return _dense_gl3_square_key_orbits(
        keys,
        neighbors,
        subspace_dimension,
        generators,
        group_order=group_order,
        action=action,
        universe_label=universe_label,
        progress=reporter,
        progress_phase=progress_phase,
        progress_detail=progress_detail,
    )


def _component_subspace_orbits(
    choices: Sequence[GF2Basis],
    generators: Sequence[GF2BipartiteGroupElement],
    *,
    group_order: int,
    arrows: BipartiteArrowCounts,
    degree: int,
    start: int,
    progress: _ProgressReporter | None = None,
    progress_phase: str = "ordinary-component",
    progress_detail: Mapping[str, object] | None = None,
) -> tuple[_GF2ComponentSubspaceOrbit, ...]:
    """Take exact component-subspace orbits under one represented subgroup."""

    def action(
        subspace: GF2Basis,
        element: GF2BipartiteGroupElement,
    ) -> GF2Basis:
        return _repeated_linear_map_image_basis(
            _action_columns(*element, start, degree),
            subspace,
        )

    return _finite_subspace_orbits(
        choices,
        generators,
        group_order=group_order,
        arrows=arrows,
        action=action,
        universe_label="component extension",
        progress=progress,
        progress_phase=progress_phase,
        progress_detail=progress_detail,
    )


def _extension_orbits(
    choices_by_start: tuple[Sequence[GF2Basis], Sequence[GF2Basis]],
    parent: GF2BipartiteFlagOrbit,
    *,
    arrows: BipartiteArrowCounts,
    degree: int,
    group_order: int,
    required_next_dimensions: tuple[int, int] | None = None,
    universal: BipartiteDualLayer | None = None,
    progress: _ProgressReporter | None = None,
    parent_index: int | None = None,
    parent_total: int | None = None,
) -> tuple[GF2BipartiteFlagOrbit, ...]:
    """Take product orbits by a primary-orbit/stabilizer-fiber split."""

    choice_counts = tuple(map(len, choices_by_start))

    def assembled_layer(
        primary: int,
        primary_basis: GF2Basis,
        secondary_basis: GF2Basis,
    ) -> BipartiteDualLayer:
        layer: list[GF2Basis] = [(), ()]
        layer[primary] = primary_basis
        layer[1 - primary] = secondary_basis
        return tuple(layer)  # type: ignore[return-value]

    def reaches_next_target(layer: BipartiteDualLayer) -> bool:
        if required_next_dimensions is None:
            return True
        universal_dimensions = gf2_universal_bipartite_next_dimensions(
            layer,
            arrows,
            degree,
        )
        return all(
            required_next_dimensions[start]
            <= universal_dimensions[start]
            for start in (0, 1)
        )

    if choice_counts == (1, 1):
        progress_detail = {
            "degree": degree,
            "parent_index": parent_index,
            "parent_total": parent_total,
        }
        if progress is not None:
            progress.emit(
                "ordinary-component-extensions",
                0,
                1,
                progress_detail,
                force=True,
            )
            progress.emit(
                "ordinary-unique-child",
                0,
                1,
                progress_detail,
                force=True,
            )
        child_layer: BipartiteDualLayer = (
            choices_by_start[0][0],
            choices_by_start[1][0],
        )
        if required_next_dimensions is not None:
            progress and progress.emit(
                "ordinary-next-target-tests",
                0,
                1,
                progress_detail,
                force=True,
            )
            compatible = reaches_next_target(child_layer)
            progress and progress.emit(
                "ordinary-next-target-tests",
                1,
                1,
                {
                    **progress_detail,
                    "compatible_choices": int(compatible),
                },
                force=True,
            )
            if not compatible:
                progress and progress.emit(
                    "ordinary-unique-child",
                    0,
                    0,
                    {
                        **progress_detail,
                        "status": "next-target-incompatible",
                    },
                    force=True,
                )
                progress and progress.emit(
                    "ordinary-component-extensions",
                    0,
                    0,
                    {
                        **progress_detail,
                        "status": "next-target-incompatible",
                    },
                    force=True,
                )
                return ()
        signature = (*parent.signature, child_layer)
        child_generators = _compact_generators(
            parent.stabilizer_generators,
            arrows,
            parent.stabilizer_order,
            progress=progress,
            progress_phase=(
                "ordinary-unique-child-stabilizer-selection"
            ),
            progress_detail=progress_detail,
            candidate_upper_bound=len(parent.stabilizer_generators),
        )
        if any(
            gf2_transform_bipartite_signature(signature, generator)
            != signature
            for generator in child_generators
        ):
            raise RuntimeError("a fiber stabilizer left the child flag")
        if (
            group_order % parent.raw_weight
            or group_order // parent.raw_weight
            != parent.stabilizer_order
        ):
            raise RuntimeError("global orbit-stabilizer check failed")
        child = GF2BipartiteFlagOrbit(
            signature=signature,  # type: ignore[arg-type]
            raw_weight=parent.raw_weight,
            stabilizer_order=parent.stabilizer_order,
            stabilizer_generators=child_generators,
        )
        if progress is not None:
            progress.emit(
                "ordinary-unique-child",
                1,
                1,
                progress_detail,
                force=True,
            )
            progress.emit(
                "ordinary-component-extensions",
                1,
                1,
                progress_detail,
                force=True,
            )
        return (child,)

    primary = min((0, 1), key=lambda start: (choice_counts[start], start))
    secondary = 1 - primary
    detail = {
        "degree": degree,
        "parent_index": parent_index,
        "parent_total": parent_total,
        "component": primary,
        "role": "primary",
    }
    primary_orbits = _component_subspace_orbits(
        choices_by_start[primary],
        parent.stabilizer_generators,
        group_order=parent.stabilizer_order,
        arrows=arrows,
        degree=degree,
        start=primary,
        progress=progress,
        progress_phase="ordinary-primary-component",
        progress_detail=detail,
    )
    rows = []
    lookahead_tests = 0
    lookahead_compatible_choices = 0
    lookahead_test_total = (
        len(primary_orbits) * choice_counts[secondary]
        if required_next_dimensions is not None
        else 0
    )
    if progress is not None and required_next_dimensions is not None:
        progress.emit(
            "ordinary-next-target-tests",
            0,
            lookahead_test_total,
            {
                "degree": degree,
                "parent_index": parent_index,
                "parent_total": parent_total,
                "required_next_dimensions": (
                    required_next_dimensions
                ),
            },
            force=True,
        )
    if progress is not None:
        progress.emit(
            "ordinary-component-extensions",
            0,
            None,
            {
                "degree": degree,
                "parent_index": parent_index,
                "parent_total": parent_total,
            },
            force=True,
        )
    next_starts: tuple[int, ...] = ()
    universal_secondary_extensions: dict[int, GF2Basis] = {}
    if required_next_dimensions is not None:
        next_starts = tuple(
            sorted(
                (0, 1),
                key=lambda start: (
                    -required_next_dimensions[start],
                    start,
                ),
            )
        )
        if universal is not None:
            for next_start in next_starts:
                if secondary == next_start:
                    universal_secondary_extensions[next_start] = (
                        gf2_extend_bipartite_right(
                            universal[secondary],
                            arrows,
                            next_start,
                            degree,
                        )
                    )
                else:
                    universal_secondary_extensions[next_start] = (
                        gf2_extend_bipartite_left(
                            universal[secondary],
                            arrows,
                            next_start,
                            degree,
                        )
                    )

    def secondary_variable_extension(
        next_start: int,
        secondary_choice: GF2Basis,
    ) -> GF2Basis:
        # Computed per choice on demand.  Materializing the whole choice
        # tier at once keeps O(choices x extension rows) resident for
        # the entire parent; on wide parents that is tens of GiB.
        if secondary == next_start:
            return gf2_extend_bipartite_right(
                secondary_choice,
                arrows,
                next_start,
                degree,
            )
        return gf2_extend_bipartite_left(
            secondary_choice,
            arrows,
            next_start,
            degree,
        )

    for primary_index, primary_orbit in enumerate(
        primary_orbits,
        start=1,
    ):
        secondary_choices = choices_by_start[secondary]
        if required_next_dimensions is not None:
            fixed_extensions = {}
            for next_start in next_starts:
                if primary == next_start:
                    fixed_extensions[next_start] = (
                        gf2_extend_bipartite_right(
                            primary_orbit.representative,
                            arrows,
                            next_start,
                            degree,
                        )
                    )
                else:
                    fixed_extensions[next_start] = (
                        gf2_extend_bipartite_left(
                            primary_orbit.representative,
                            arrows,
                            next_start,
                            degree,
                        )
                    )
            if universal_secondary_extensions:
                # Every secondary choice lies inside the secondary
                # universal space, so its extension lies inside the
                # extension of that space.  If even the full space
                # misses a required next dimension against this fixed
                # primary side, no choice can meet it.
                primary_viable = True
                for next_start in next_starts:
                    fixed_extension = fixed_extensions[next_start]
                    full_extension = universal_secondary_extensions[
                        next_start
                    ]
                    upper_bound = (
                        len(fixed_extension)
                        + len(full_extension)
                        - gf2_rank(
                            (
                                *fixed_extension,
                                *full_extension,
                            )
                        )
                    )
                    if (
                        upper_bound
                        < required_next_dimensions[next_start]
                    ):
                        primary_viable = False
                        break
                if not primary_viable:
                    lookahead_tests += len(secondary_choices)
                    if progress is not None:
                        progress.emit(
                            "ordinary-next-target-tests",
                            lookahead_tests,
                            lookahead_test_total,
                            {
                                "degree": degree,
                                "parent_index": parent_index,
                                "parent_total": parent_total,
                                "primary_index": primary_index,
                                "primary_total": len(primary_orbits),
                                "compatible_choices": (
                                    lookahead_compatible_choices
                                ),
                                "status": (
                                    "universal-secondary-incompatible"
                                ),
                            },
                        )
                    continue
            fixed_pivots_by_start = {}
            for next_start in next_starts:
                pivots: dict[int, int] = {}
                for original in fixed_extensions[next_start]:
                    value = original
                    while value:
                        pivot = value.bit_length() - 1
                        row = pivots.get(pivot)
                        if row is None:
                            pivots[pivot] = value
                            break
                        value ^= row
                if len(pivots) != len(fixed_extensions[next_start]):
                    raise RuntimeError(
                        "a fixed lookahead extension basis is dependent"
                    )
                fixed_pivots_by_start[next_start] = pivots
            compatible_secondary_choices = []
            for secondary_choice in secondary_choices:
                lookahead_tests += 1
                compatible = True
                for next_start in next_starts:
                    variable_extension = secondary_variable_extension(
                        next_start,
                        secondary_choice,
                    )
                    fixed_pivots = fixed_pivots_by_start[next_start]
                    residual_pivots: dict[int, int] = {}
                    for original in variable_extension:
                        value = original
                        while value:
                            pivot = value.bit_length() - 1
                            row = fixed_pivots.get(pivot)
                            if row is None:
                                row = residual_pivots.get(pivot)
                                if row is None:
                                    residual_pivots[pivot] = value
                                    break
                            value ^= row
                    # The universal next dimension is the intersection of
                    # the two extension spans:
                    # dim(F cap V) = len(F) + len(V) - rank(F u V), and with
                    # F independent that is len(V) - len(residual_pivots).
                    universal_dimension = (
                        len(variable_extension)
                        - len(residual_pivots)
                    )
                    if (
                        universal_dimension
                        < required_next_dimensions[next_start]
                    ):
                        compatible = False
                        break
                if compatible:
                    compatible_secondary_choices.append(
                        secondary_choice
                    )
                    lookahead_compatible_choices += 1
                if progress is not None:
                    progress.emit(
                        "ordinary-next-target-tests",
                        lookahead_tests,
                        lookahead_test_total,
                        {
                            "degree": degree,
                            "parent_index": parent_index,
                            "parent_total": parent_total,
                            "primary_index": primary_index,
                            "primary_total": len(primary_orbits),
                            "compatible_choices": (
                                lookahead_compatible_choices
                            ),
                        },
                    )
            secondary_choices = tuple(
                compatible_secondary_choices
            )
            if not secondary_choices:
                continue
        secondary_orbits = _component_subspace_orbits(
            secondary_choices,
            primary_orbit.stabilizer_generators,
            group_order=primary_orbit.stabilizer_order,
            arrows=arrows,
            degree=degree,
            start=secondary,
            progress=progress,
            progress_phase="ordinary-secondary-component",
            progress_detail={
                "degree": degree,
                "parent_index": parent_index,
                "parent_total": parent_total,
                "component": secondary,
                "role": "secondary",
                "primary_index": primary_index,
                "primary_total": len(primary_orbits),
            },
        )
        for secondary_index, secondary_orbit in enumerate(
            secondary_orbits,
            start=1,
        ):
            child_layer = assembled_layer(
                primary,
                primary_orbit.representative,
                secondary_orbit.representative,
            )
            signature = (*parent.signature, child_layer)
            child_stabilizer_order = secondary_orbit.stabilizer_order
            child_generators = secondary_orbit.stabilizer_generators
            if any(
                gf2_transform_bipartite_signature(signature, generator)
                != signature
                for generator in child_generators
            ):
                raise RuntimeError(
                    "a fiber stabilizer left the child flag"
                )
            orbit_size = (
                primary_orbit.orbit_size * secondary_orbit.orbit_size
            )
            raw_weight = parent.raw_weight * orbit_size
            if (
                group_order % raw_weight
                or group_order // raw_weight != child_stabilizer_order
            ):
                raise RuntimeError("global orbit-stabilizer check failed")
            rows.append(
                GF2BipartiteFlagOrbit(
                    signature=signature,  # type: ignore[arg-type]
                    raw_weight=raw_weight,
                    stabilizer_order=child_stabilizer_order,
                    stabilizer_generators=child_generators,
                )
            )
            if progress is not None:
                progress.emit(
                    "ordinary-component-extensions",
                    len(rows),
                    None,
                    {
                        "degree": degree,
                        "parent_index": parent_index,
                        "parent_total": parent_total,
                        "primary_index": primary_index,
                        "primary_total": len(primary_orbits),
                        "secondary_index": secondary_index,
                        "secondary_total": len(secondary_orbits),
                    },
                )
    covered_raw_weight = sum(row.raw_weight for row in rows)
    full_raw_weight = parent.raw_weight * math.prod(choice_counts)
    if (
        covered_raw_weight > full_raw_weight
        or (
            required_next_dimensions is None
            and covered_raw_weight != full_raw_weight
        )
    ):
        raise RuntimeError("extension fiber weights do not reconstruct")
    if progress is not None and required_next_dimensions is not None:
        progress.emit(
            "ordinary-next-target-tests",
            lookahead_tests,
            lookahead_test_total,
            {
                "degree": degree,
                "parent_index": parent_index,
                "parent_total": parent_total,
                "compatible_choices": lookahead_compatible_choices,
            },
            force=True,
        )
    if progress is not None:
        progress.emit(
            "ordinary-component-extensions",
            len(rows),
            len(rows),
            {
                "degree": degree,
                "parent_index": parent_index,
                "parent_total": parent_total,
            },
            force=True,
        )
    return tuple(sorted(rows, key=lambda row: row.signature))


def _quadratic_rotation_columns(
    arrows: BipartiteArrowCounts,
    start: int,
) -> tuple[int, ...]:
    """Rotate degree-two path coordinates from ``start`` to ``1-start``."""

    source_words = bipartite_words(arrows, start, 2)
    target_words = bipartite_words(arrows, 1 - start, 2)
    target_index = {
        word: index for index, word in enumerate(target_words)
    }
    return tuple(
        1 << target_index[(word[1], word[0])]
        for word in source_words
    )


def _reduce_mod_binary_basis(
    vector: int,
    basis: GF2Basis,
) -> int:
    """Return the canonical residue modulo a reduced binary row basis."""

    for row in basis:
        if vector >> (row.bit_length() - 1) & 1:
            vector ^= row
    return vector


def _target_compatible_quadratic_graph_choices(
    *,
    arrows: BipartiteArrowCounts,
    primary_start: int,
    primary: GF2Basis,
    coordinate_columns: tuple[int, ...],
    quotient_subspace: GF2Basis,
    required_cubic_dimensions: tuple[int, int],
    progress: _ProgressReporter | None = None,
    progress_offset: int = 0,
    progress_detail: Mapping[str, object] | None = None,
) -> Iterator[tuple[int, GF2Basis]]:
    """Yield one graph fiber's cubic-compatible choices by quotient ranks.

    In either universal cubic intersection, one tensor-extension space is
    fixed by ``primary`` and the other varies with the graph. Reducing the
    variable extension vectors modulo the fixed space turns the required
    intersection dimension into a small binary-rank upper bound. Each
    possible graph-basis vector has only ``2**len(primary)`` variants, so
    their residual extension vectors are prepared once per fiber.
    """

    primary_dimension = len(primary)
    secondary_dimension = len(quotient_subspace)
    secondary_start = 1 - primary_start
    inverse_rotation = _quadratic_rotation_columns(arrows, 0)

    def actual_component_vector(start: int, common_vector: int) -> int:
        if start == 0:
            return common_vector
        return gf2_apply_linear_map(
            inverse_rotation,
            common_vector,
        )

    fixed_component = tuple(
        actual_component_vector(primary_start, vector)
        for vector in primary
    )
    primary_combinations = tuple(
        gf2_apply_linear_map(
            coordinate_columns,
            coordinates,
        )
        for coordinates in range(1 << primary_dimension)
    )
    graph_bases = tuple(
        gf2_apply_linear_map(
            coordinate_columns,
            quotient_vector << primary_dimension,
        )
        for quotient_vector in quotient_subspace
    )

    residual_tables: dict[
        int,
        tuple[tuple[tuple[int, ...], ...], ...],
    ] = {}
    maximum_ranks: dict[int, int] = {}
    preparation_total = sum(
        secondary_dimension * (1 << primary_dimension)
        for target in required_cubic_dimensions
        if target
    )
    prepared = 0
    if progress is not None:
        progress.emit(
            "quadratic-graph-rank-preparation",
            0,
            preparation_total,
            progress_detail,
            force=True,
        )
    for start, target in enumerate(required_cubic_dimensions):
        if target == 0:
            continue
        if primary_start == start:
            fixed_extension = gf2_extend_bipartite_right(
                fixed_component,
                arrows,
                start,
                2,
            )
        else:
            fixed_extension = gf2_extend_bipartite_left(
                fixed_component,
                arrows,
                start,
                2,
            )
        variable_dimension = secondary_dimension * arrows[start]
        maximum_rank = variable_dimension - target
        if maximum_rank < 0:
            if progress is not None:
                progress.emit(
                    "quadratic-graph-rank-preparation",
                    prepared,
                    prepared,
                    {
                        **dict(progress_detail or {}),
                        "capacity_rejected": True,
                    },
                    force=True,
                )
            return
        maximum_ranks[start] = maximum_rank
        tables = []
        for graph_base in graph_bases:
            variants = []
            for primary_combination in primary_combinations:
                prepared += 1
                if progress is not None:
                    progress.emit(
                        "quadratic-graph-rank-preparation",
                        prepared,
                        preparation_total,
                        {
                            **dict(progress_detail or {}),
                            "component": start,
                        },
                    )
                common_vector = graph_base ^ primary_combination
                variable_vector = actual_component_vector(
                    secondary_start,
                    common_vector,
                )
                if secondary_start == start:
                    extension = gf2_extend_bipartite_right(
                        (variable_vector,),
                        arrows,
                        start,
                        2,
                    )
                else:
                    extension = gf2_extend_bipartite_left(
                        (variable_vector,),
                        arrows,
                        start,
                        2,
                    )
                variants.append(
                    tuple(
                        _reduce_mod_binary_basis(
                            vector,
                            fixed_extension,
                        )
                        for vector in extension
                    )
                )
            tables.append(tuple(variants))
        residual_tables[start] = tuple(tables)
    if progress is not None:
        progress.emit(
            "quadratic-graph-rank-preparation",
            prepared,
            prepared,
            progress_detail,
            force=True,
        )

    constrained_starts = tuple(
        sorted(
            residual_tables,
            key=lambda start: (
                -required_cubic_dimensions[start],
                start,
            ),
        )
    )
    graph_map_count = 1 << (
        primary_dimension * secondary_dimension
    )
    coordinate_count = 1 << primary_dimension
    graph_coordinates = [0] * secondary_dimension
    pivots: dict[int, dict[int, int]] = {
        start: {} for start in constrained_starts
    }

    def push(
        start: int,
        vectors: Iterable[int],
    ) -> tuple[bool, tuple[int, ...]]:
        """Extend one echelon basis and record pivots for exact rollback."""

        state = pivots[start]
        inserted = []
        for vector in vectors:
            value = vector
            while value:
                pivot = value.bit_length() - 1
                row = state.get(pivot)
                if row is None:
                    state[pivot] = value
                    inserted.append(pivot)
                    if len(state) > maximum_ranks[start]:
                        return False, tuple(inserted)
                    break
                value ^= row
        return True, tuple(inserted)

    def rollback(start: int, inserted: tuple[int, ...]) -> None:
        state = pivots[start]
        for pivot in reversed(inserted):
            del state[pivot]

    def visit(
        index: int,
        graph_map_prefix: int,
    ) -> Iterator[tuple[int, GF2Basis]]:
        if index < 0:
            if progress is not None:
                progress.emit(
                    "quadratic-graph-map-tests",
                    progress_offset + graph_map_prefix + 1,
                    None,
                    {
                        **dict(progress_detail or {}),
                        "fiber_current": graph_map_prefix + 1,
                        "fiber_total": graph_map_count,
                    },
                )
            yield (
                graph_map_prefix + 1,
                gf2_canonical_basis(
                    graph_bases[row]
                    ^ primary_combinations[graph_coordinates[row]]
                    for row in range(secondary_dimension)
                ),
            )
            return

        shift = primary_dimension * index
        lower_block_size = 1 << shift
        for coordinates in range(coordinate_count):
            graph_coordinates[index] = coordinates
            inserted_by_start = []
            viable = True
            for start in constrained_starts:
                accepted, inserted = push(
                    start,
                    residual_tables[start][index][coordinates],
                )
                inserted_by_start.append((start, inserted))
                if not accepted:
                    viable = False
                    break
            child_prefix = (
                graph_map_prefix | (coordinates << shift)
            )
            if viable:
                yield from visit(index - 1, child_prefix)
            elif progress is not None:
                progress.emit(
                    "quadratic-graph-map-tests",
                    (
                        progress_offset
                        + child_prefix
                        + lower_block_size
                    ),
                    None,
                    {
                        **dict(progress_detail or {}),
                        "fiber_current": (
                            child_prefix + lower_block_size
                        ),
                        "fiber_total": graph_map_count,
                    },
                )
            for start, inserted in reversed(inserted_by_start):
                rollback(start, inserted)

    yield from visit(secondary_dimension - 1, 0)


def gf2_bipartite_quadratic_transverse_pair_counts(
    arrows: BipartiteArrowCounts,
    target_dimensions: tuple[int, int],
) -> tuple[int, int, int]:
    """Return full, transverse, and obstructed quadratic flag counts."""

    arrows = tuple(arrows)
    gf2_bipartite_arrow_change_order(arrows)
    target_dimensions = tuple(target_dimensions)
    ambient_dimension = arrows[0] * arrows[1]
    if (
        len(target_dimensions) != 2
        or any(
            not isinstance(value, int)
            or isinstance(value, bool)
            or not 0 <= value <= ambient_dimension
            for value in target_dimensions
        )
    ):
        raise ValueError(
            "quadratic target dimensions must lie in the path space"
        )
    ambient = math.prod(
        gf2_subspace_count(ambient_dimension, dimension)
        for dimension in target_dimensions
    )
    if sum(target_dimensions) > ambient_dimension:
        transverse = 0
    else:
        transverse = (
            gf2_subspace_count(
                ambient_dimension,
                target_dimensions[0],
            )
            * gf2_subspace_count(
                ambient_dimension - target_dimensions[0],
                target_dimensions[1],
            )
            * (1 << math.prod(target_dimensions))
        )
    return ambient, transverse, ambient - transverse


def _gf2_bipartite_transverse_quadratic_flag_orbit_stage(
    arrows: BipartiteArrowCounts,
    *,
    target_dimensions: tuple[int, int],
    required_cubic_dimensions: tuple[int, int] | None,
    work_limits: (
        GF2BipartiteTargetAwareQuadraticWorkLimits | None
    ) = None,
    progress: _ProgressReporter | None = None,
) -> (
    GF2BipartiteTransverseQuadraticFlagOrbitStage
    | GF2BipartiteTargetAwareQuadraticFlagOrbitStage
):
    """Build a transverse quadratic cover with optional cubic lookahead.

    After cyclically rotating the start-one component, Claim 45's quadratic
    ``HH_0`` condition says that the two quotient-dual subspaces must be
    disjoint.  The cover is constructed without enumerating their full
    Cartesian product: a primary subspace orbit is followed by quotient-space
    and graph-map stabilizer fibers. When a cubic target is supplied,
    incompatible graph choices are discarded inside the closed stabilizer
    fiber before graph orbiting.
    """

    reporter = progress or _ACTIVE_PROGRESS_REPORTER.get()
    arrows = tuple(arrows)
    group_order = gf2_bipartite_arrow_change_order(arrows)
    target_dimensions = tuple(target_dimensions)
    if work_limits is not None and required_cubic_dimensions is None:
        raise ValueError(
            "quadratic work limits require a prescribed cubic target"
        )
    if required_cubic_dimensions is not None:
        required_cubic_dimensions = tuple(
            required_cubic_dimensions
        )
        cubic_ambient_dimensions = tuple(
            len(bipartite_words(arrows, start, 3))
            for start in (0, 1)
        )
        if (
            len(required_cubic_dimensions) != 2
            or any(
                not isinstance(value, int)
                or isinstance(value, bool)
                or not 0 <= value <= cubic_ambient_dimensions[start]
                for start, value in enumerate(
                    required_cubic_dimensions
                )
            )
        ):
            raise ValueError(
                "required cubic dimensions must lie in the path spaces"
            )
    ambient_dimension = arrows[0] * arrows[1]
    initial = gf2_initial_bipartite_flag_orbit(arrows)
    (
        ambient_pair_count,
        expected_transverse_pair_count,
        obstructed_pair_count,
    ) = gf2_bipartite_quadratic_transverse_pair_counts(
        arrows,
        target_dimensions,
    )
    if sum(target_dimensions) > ambient_dimension:
        common = {
            "primary_start": 0,
            "ambient_pair_count": ambient_pair_count,
            "transverse_pair_count": 0,
            "obstructed_pair_count": obstructed_pair_count,
            "primary_subspace_count": gf2_subspace_count(
                ambient_dimension,
                target_dimensions[0],
            ),
            "primary_orbit_count": 0,
            "quotient_subspace_choices_on_primary_representatives": 0,
            "quotient_subspace_orbits_on_primary_representatives": 0,
            "graph_choices_on_quotient_representatives": 0,
            "orbits": (),
        }
        if required_cubic_dimensions is None:
            return GF2BipartiteTransverseQuadraticFlagOrbitStage(
                target_dimensions=target_dimensions,
                **common,
            )
        return GF2BipartiteTargetAwareQuadraticFlagOrbitStage(
            quadratic_target_dimensions=target_dimensions,
            required_cubic_dimensions=required_cubic_dimensions,
            cubic_compatible_pair_count=0,
            cubic_incompatible_pair_count=0,
            cubic_compatible_graph_choices_on_quotient_representatives=0,
            **common,
        )

    if (
        required_cubic_dimensions is not None
        and any(
            required_cubic_dimensions[start]
            > arrows[start] * min(target_dimensions)
            for start in (0, 1)
        )
    ):
        primary_start = min(
            (0, 1),
            key=lambda start: (
                gf2_subspace_count(
                    ambient_dimension,
                    target_dimensions[start],
                ),
                start,
            ),
        )
        return GF2BipartiteTargetAwareQuadraticFlagOrbitStage(
            quadratic_target_dimensions=target_dimensions,
            required_cubic_dimensions=required_cubic_dimensions,
            primary_start=primary_start,
            ambient_pair_count=ambient_pair_count,
            transverse_pair_count=expected_transverse_pair_count,
            obstructed_pair_count=obstructed_pair_count,
            cubic_compatible_pair_count=0,
            cubic_incompatible_pair_count=(
                expected_transverse_pair_count
            ),
            primary_subspace_count=gf2_subspace_count(
                ambient_dimension,
                target_dimensions[primary_start],
            ),
            primary_orbit_count=0,
            quotient_subspace_choices_on_primary_representatives=0,
            quotient_subspace_orbits_on_primary_representatives=0,
            graph_choices_on_quotient_representatives=0,
            cubic_compatible_graph_choices_on_quotient_representatives=0,
            orbits=(),
        )

    primary_start = min(
        (0, 1),
        key=lambda start: (
            gf2_subspace_count(
                ambient_dimension,
                target_dimensions[start],
            ),
            start,
        ),
    )
    secondary_start = 1 - primary_start
    primary_dimension = target_dimensions[primary_start]
    secondary_dimension = target_dimensions[secondary_start]
    primary_choice_count = gf2_subspace_count(
        ambient_dimension,
        primary_dimension,
    )
    if (
        work_limits is not None
        and work_limits.factorized_subspace_choices is not None
        and primary_choice_count
        > work_limits.factorized_subspace_choices
    ):
        raise GF2BipartiteTargetAwareQuadraticWorkLimitExceeded(
            phase="factorized-subspace-choice",
            count=primary_choice_count,
            limit=work_limits.factorized_subspace_choices,
            counts={
                "primary_subspace_choices": primary_choice_count,
                "primary_orbits": 0,
                "quotient_subspace_choices": 0,
                "quotient_subspace_orbits": 0,
                "graph_rank_tests": 0,
                "compatible_graph_choices": 0,
                "output_orbits": 0,
            },
        )
    primary_detail = {
        "ambient_dimension": ambient_dimension,
        "subspace_dimension": primary_dimension,
        "component": primary_start,
    }

    def primary_subspace_progress(current: int, total: int) -> None:
        if reporter is not None:
            reporter.emit(
                "quadratic-primary-subspaces",
                current,
                total,
                primary_detail,
                force=current in (0, total),
            )

    def dense_primary_subspace_progress(
        current: int,
        total: int,
    ) -> None:
        if reporter is not None:
            reporter.emit(
                "quadratic-primary-dense-subspaces",
                current,
                total,
                primary_detail,
                force=current in (0, total),
            )

    def common_space_action(
        subspace: GF2Basis,
        element: GF2BipartiteGroupElement,
    ) -> GF2Basis:
        return _repeated_linear_map_image_basis(
            _action_columns(*element, 0, 2),
            subspace,
        )

    primary_orbits = None
    if (
        arrows == (3, 3)
        and ambient_dimension == 9
        and primary_dimension in (3, 4)
        and group_order == 28_224
    ):
        try:
            cache_info = (
                _cached_dense_gl3_square_primary_subspace_orbits.cache_info()
            )
            primary_orbits = (
                _cached_dense_gl3_square_primary_subspace_orbits(
                    primary_dimension,
                    primary_start,
                )
            )
            if (
                reporter is not None
                and (
                    _cached_dense_gl3_square_primary_subspace_orbits.cache_info().hits
                    > cache_info.hits
                )
            ):
                reporter.emit(
                    "quadratic-primary-dense-cache-hit",
                    1,
                    1,
                    {
                        **primary_detail,
                        "output_orbits": len(primary_orbits),
                    },
                    force=True,
                )
        except MemoryError:
            # Dense arrays are an optimization only.  Releasing the failed
            # frame and taking the generic route preserves exact completion.
            if reporter is not None:
                reporter.emit(
                    "quadratic-primary-dense-fallback",
                    1,
                    1,
                    {
                        **primary_detail,
                        "status": "memory-error-fallback",
                    },
                    force=True,
                )
            primary_orbits = None
    elif (
        primary_choice_count >= _DENSE_COMPLETE_MIN_CHOICES
        and ambient_dimension <= 16
        and ambient_dimension * primary_dimension <= 64
        and primary_choice_count < (1 << 32) - 1
        and initial.stabilizer_generators
    ):
        # Do not redirect a dense allocation failure to the much larger
        # Python-object representation: the runner must stop loudly instead.
        primary_orbits = _dense_bipartite_complete_subspace_orbits(
            ambient_dimension,
            primary_dimension,
            initial.stabilizer_generators,
            group_order=group_order,
            arrows=arrows,
            action=common_space_action,
            universe_label="quadratic primary subspace",
            enumeration_progress=(
                dense_primary_subspace_progress
                if reporter is not None
                else None
            ),
            progress=reporter,
            progress_phase="quadratic-primary-dense",
            progress_detail={"component": primary_start},
        )
    if primary_orbits is None:
        primary_choices = gf2_subspaces(
            ambient_dimension,
            primary_dimension,
            progress=(
                primary_subspace_progress
                if reporter is not None
                else None
            ),
        )
        primary_orbits = _finite_subspace_orbits(
            primary_choices,
            initial.stabilizer_generators,
            group_order=group_order,
            arrows=arrows,
            action=common_space_action,
            universe_label="quadratic primary subspace",
            progress=reporter,
            progress_phase="quadratic-primary",
            progress_detail={"component": primary_start},
        )
    quotient_dimension = ambient_dimension - primary_dimension
    quotient_choice_count = gf2_subspace_count(
        quotient_dimension,
        secondary_dimension,
    )
    factorized_choice_count = (
        primary_choice_count
        + len(primary_orbits) * quotient_choice_count
    )
    if (
        work_limits is not None
        and work_limits.factorized_subspace_choices is not None
        and factorized_choice_count
        > work_limits.factorized_subspace_choices
    ):
        raise GF2BipartiteTargetAwareQuadraticWorkLimitExceeded(
            phase="factorized-subspace-choice",
            count=factorized_choice_count,
            limit=work_limits.factorized_subspace_choices,
            counts={
                "primary_subspace_choices": primary_choice_count,
                "primary_orbits": len(primary_orbits),
                "quotient_subspace_choices": 0,
                "quotient_subspace_orbits": 0,
                "graph_rank_tests": 0,
                "compatible_graph_choices": 0,
                "output_orbits": 0,
            },
        )
    quotient_detail = {
        "ambient_dimension": quotient_dimension,
        "subspace_dimension": secondary_dimension,
        "component": secondary_start,
    }

    def quotient_subspace_progress(current: int, total: int) -> None:
        if reporter is not None:
            reporter.emit(
                "quadratic-quotient-subspaces",
                current,
                total,
                quotient_detail,
                force=current in (0, total),
            )

    quotient_choices = gf2_subspaces(
        quotient_dimension,
        secondary_dimension,
        progress=(
            quotient_subspace_progress
            if reporter is not None
            else None
        ),
    )
    inverse_rotation = _quadratic_rotation_columns(arrows, 0)
    rows = []
    quotient_choice_total = 0
    quotient_orbit_total = 0
    graph_choice_total = 0
    compatible_graph_choice_total = 0
    graph_fiber_total = 0

    def work_counts(
        *,
        graph_rank_tests: int | None = None,
        compatible_graph_choices: int | None = None,
    ) -> dict[str, int]:
        return {
            "primary_subspace_choices": primary_choice_count,
            "primary_orbits": len(primary_orbits),
            "quotient_subspace_choices": quotient_choice_total,
            "quotient_subspace_orbits": quotient_orbit_total,
            "graph_rank_tests": (
                graph_choice_total
                if graph_rank_tests is None
                else graph_rank_tests
            ),
            "compatible_graph_choices": (
                compatible_graph_choice_total
                if compatible_graph_choices is None
                else compatible_graph_choices
            ),
            "output_orbits": len(rows),
        }

    if reporter is not None:
        reporter.emit(
            "quadratic-primary-fibers",
            0,
            len(primary_orbits),
            {"component": primary_start},
            force=True,
        )
        reporter.emit(
            "quadratic-quotient-fibers",
            0,
            None,
            {"component": secondary_start},
            force=True,
        )
        reporter.emit(
            "quadratic-graph-fibers",
            0,
            None,
            {},
            force=True,
        )
        reporter.emit(
            "quadratic-graph-map-tests",
            0,
            None,
            {},
            force=True,
        )
        reporter.emit(
            "quadratic-compatible-graph-choices",
            0,
            None,
            {},
            force=True,
        )

    for primary_index, primary_orbit in enumerate(
        primary_orbits,
        start=1,
    ):
        if reporter is not None:
            reporter.emit(
                "quadratic-primary-fibers",
                primary_index,
                len(primary_orbits),
                {"component": primary_start},
            )
        primary = primary_orbit.representative
        complement = gf2_complement_basis(
            gf2_standard_basis(ambient_dimension),
            primary,
        )
        coordinate_columns = (*primary, *complement)
        coordinate_inverse = gf2_inverse_columns(coordinate_columns)

        def quadratic_layer(
            secondary: GF2Basis,
        ) -> BipartiteDualLayer:
            layer: list[GF2Basis] = [(), ()]
            if primary_start == 0:
                layer[0] = primary
                layer[1] = _repeated_linear_map_image_basis(
                    inverse_rotation,
                    secondary,
                )
            else:
                layer[0] = secondary
                layer[1] = _repeated_linear_map_image_basis(
                    inverse_rotation,
                    primary,
                )
            return tuple(layer)  # type: ignore[return-value]

        quotient_column_cache: dict[
            GF2BipartiteGroupElement,
            tuple[int, ...],
        ] = {}

        def quotient_action_columns(
            element: GF2BipartiteGroupElement,
        ) -> tuple[int, ...]:
            cached = quotient_column_cache.get(element)
            if cached is not None:
                return cached
            ambient_action = _action_columns(*element, 0, 2)
            if any(
                gf2_apply_linear_map(
                    coordinate_inverse,
                    gf2_apply_linear_map(ambient_action, vector),
                )
                >> primary_dimension
                for vector in primary
            ):
                raise RuntimeError(
                    "a primary stabilizer did not preserve the primary space"
                )
            columns = tuple(
                gf2_apply_linear_map(
                    coordinate_inverse,
                    gf2_apply_linear_map(ambient_action, vector),
                )
                >> primary_dimension
                for vector in complement
            )
            gf2_inverse_columns(columns)
            quotient_column_cache[element] = columns
            return columns

        def quotient_action(
            subspace: GF2Basis,
            element: GF2BipartiteGroupElement,
        ) -> GF2Basis:
            return _repeated_linear_map_image_basis(
                quotient_action_columns(element),
                subspace,
            )

        quotient_orbits = _finite_subspace_orbits(
            quotient_choices,
            primary_orbit.stabilizer_generators,
            group_order=primary_orbit.stabilizer_order,
            arrows=arrows,
            action=quotient_action,
            universe_label="quadratic quotient subspace",
            progress=reporter,
            progress_phase="quadratic-quotient",
            progress_detail={
                "primary_index": primary_index,
                "primary_total": len(primary_orbits),
            },
        )
        quotient_choice_total += len(quotient_choices)
        quotient_orbit_total += len(quotient_orbits)
        if reporter is not None:
            reporter.emit(
                "quadratic-quotient-fibers",
                quotient_orbit_total,
                None,
                {
                    "primary_index": primary_index,
                    "primary_total": len(primary_orbits),
                },
            )

        for quotient_index, quotient_orbit in enumerate(
            quotient_orbits,
            start=1,
        ):
            graph_fiber_total += 1
            graph_detail = {
                "primary_index": primary_index,
                "primary_total": len(primary_orbits),
                "quotient_index": quotient_index,
                "quotient_total": len(quotient_orbits),
                "graph_fiber_index": graph_fiber_total,
            }
            if reporter is not None:
                reporter.emit(
                    "quadratic-graph-fibers",
                    graph_fiber_total,
                    None,
                    graph_detail,
                )
            quotient_subspace = quotient_orbit.representative
            graph_map_count = 1 << (
                primary_dimension * secondary_dimension
            )
            projected_graph_choices = (
                graph_choice_total + graph_map_count
            )
            if (
                work_limits is not None
                and work_limits.graph_rank_tests is not None
                and projected_graph_choices
                > work_limits.graph_rank_tests
            ):
                raise GF2BipartiteTargetAwareQuadraticWorkLimitExceeded(
                    phase="graph-rank-test",
                    count=projected_graph_choices,
                    limit=work_limits.graph_rank_tests,
                    counts=work_counts(),
                )
            if required_cubic_dimensions is not None:
                graph_choices = []
                for tested_count, graph in (
                    _target_compatible_quadratic_graph_choices(
                        arrows=arrows,
                        primary_start=primary_start,
                        primary=primary,
                        coordinate_columns=coordinate_columns,
                        quotient_subspace=quotient_subspace,
                        required_cubic_dimensions=(
                            required_cubic_dimensions
                        ),
                        progress=reporter,
                        progress_offset=graph_choice_total,
                        progress_detail=graph_detail,
                    )
                ):
                    projected_compatible_graph_choices = (
                        compatible_graph_choice_total
                        + len(graph_choices)
                        + 1
                    )
                    if (
                        work_limits is not None
                        and work_limits.compatible_graph_choices is not None
                        and projected_compatible_graph_choices
                        > work_limits.compatible_graph_choices
                    ):
                        raise (
                            GF2BipartiteTargetAwareQuadraticWorkLimitExceeded(
                                phase="compatible-graph-choice",
                                count=(
                                    projected_compatible_graph_choices
                                ),
                                limit=(
                                    work_limits.compatible_graph_choices
                                ),
                                counts=work_counts(
                                    graph_rank_tests=(
                                        graph_choice_total
                                        + tested_count
                                    ),
                                    compatible_graph_choices=(
                                        compatible_graph_choice_total
                                        + len(graph_choices)
                                    ),
                                ),
                            )
                        )
                    graph_choices.append(graph)
                    if reporter is not None:
                        reporter.emit(
                            "quadratic-compatible-graph-choices",
                            (
                                compatible_graph_choice_total
                                + len(graph_choices)
                            ),
                            None,
                            {
                                **graph_detail,
                                "tested_in_fiber": tested_count,
                                "fiber_total": graph_map_count,
                            },
                        )
                graph_choice_total = projected_graph_choices
            else:
                graph_choice_total = projected_graph_choices
                graph_choices = []
                for graph_map in range(graph_map_count):
                    if reporter is not None:
                        reporter.emit(
                            "quadratic-graph-map-tests",
                            (
                                graph_choice_total
                                - graph_map_count
                                + graph_map
                                + 1
                            ),
                            None,
                            {
                                **graph_detail,
                                "fiber_current": graph_map + 1,
                                "fiber_total": graph_map_count,
                            },
                        )
                    graph_basis = []
                    for index, quotient_vector in enumerate(
                        quotient_subspace
                    ):
                        primary_coordinates = (
                            graph_map >> (primary_dimension * index)
                        ) & ((1 << primary_dimension) - 1)
                        graph_basis.append(
                            gf2_apply_linear_map(
                                coordinate_columns,
                                primary_coordinates
                                | (
                                    quotient_vector
                                    << primary_dimension
                                ),
                            )
                        )
                    graph_choices.append(
                        gf2_canonical_basis(graph_basis)
                    )
            graph_choices = sorted(graph_choices)
            if len(set(graph_choices)) != len(graph_choices):
                raise RuntimeError("quadratic graph maps were duplicated")
            compatible_graph_choice_total += len(graph_choices)
            if not graph_choices:
                continue
            graph_orbits = None
            if (
                arrows == (3, 3)
                and len(graph_choices)
                >= _DENSE_GL3_SQUARE_CLOSED_MIN_CHOICES
                and quotient_orbit.stabilizer_generators
            ):
                try:
                    graph_orbits = (
                        _dense_gl3_square_closed_subspace_orbits(
                            graph_choices,
                            quotient_orbit.stabilizer_generators,
                            group_order=(
                                quotient_orbit.stabilizer_order
                            ),
                            action=common_space_action,
                            universe_label="quadratic graph fiber",
                            progress=reporter,
                            progress_phase="quadratic-graph-dense",
                            progress_detail=graph_detail,
                        )
                    )
                except MemoryError:
                    if reporter is not None:
                        reporter.emit(
                            "quadratic-graph-dense-fallback",
                            1,
                            1,
                            {
                                **graph_detail,
                                "status": "memory-error-fallback",
                            },
                            force=True,
                        )
                    graph_orbits = None
            if graph_orbits is None:
                graph_orbits = _finite_subspace_orbits(
                    graph_choices,
                    quotient_orbit.stabilizer_generators,
                    group_order=quotient_orbit.stabilizer_order,
                    arrows=arrows,
                    action=common_space_action,
                    universe_label="quadratic graph fiber",
                    progress=reporter,
                    progress_phase="quadratic-graph",
                    progress_detail=graph_detail,
                )
            projected_output_orbits = len(rows) + len(graph_orbits)
            if (
                work_limits is not None
                and work_limits.output_orbits is not None
                and projected_output_orbits
                > work_limits.output_orbits
            ):
                raise GF2BipartiteTargetAwareQuadraticWorkLimitExceeded(
                    phase="output-orbit",
                    count=projected_output_orbits,
                    limit=work_limits.output_orbits,
                    counts=work_counts(),
                )
            for graph_orbit in graph_orbits:
                secondary = graph_orbit.representative
                signature = (
                    *initial.signature,
                    quadratic_layer(secondary),
                )
                orbit_size = (
                    primary_orbit.orbit_size
                    * quotient_orbit.orbit_size
                    * graph_orbit.orbit_size
                )
                stabilizer_order = graph_orbit.stabilizer_order
                if (
                    group_order % orbit_size
                    or group_order // orbit_size != stabilizer_order
                ):
                    raise RuntimeError(
                        "quadratic transverse orbit-stabilizer check failed"
                    )
                if any(
                    gf2_transform_bipartite_signature(
                        signature,
                        generator,
                    )
                    != signature
                    for generator in graph_orbit.stabilizer_generators
                ):
                    raise RuntimeError(
                        "a quadratic transverse stabilizer moved its flag"
                    )
                rows.append(
                    GF2BipartiteFlagOrbit(
                        signature=signature,  # type: ignore[arg-type]
                        raw_weight=orbit_size,
                        stabilizer_order=stabilizer_order,
                        stabilizer_generators=(
                            graph_orbit.stabilizer_generators
                        ),
                    )
                )

    if reporter is not None:
        reporter.emit(
            "quadratic-primary-fibers",
            len(primary_orbits),
            len(primary_orbits),
            {"component": primary_start},
            force=True,
        )
        reporter.emit(
            "quadratic-quotient-fibers",
            quotient_orbit_total,
            quotient_orbit_total,
            {"component": secondary_start},
            force=True,
        )
        reporter.emit(
            "quadratic-graph-fibers",
            graph_fiber_total,
            graph_fiber_total,
            {},
            force=True,
        )
        reporter.emit(
            "quadratic-graph-map-tests",
            graph_choice_total,
            graph_choice_total,
            {},
            force=True,
        )
        reporter.emit(
            "quadratic-compatible-graph-choices",
            compatible_graph_choice_total,
            compatible_graph_choice_total,
            {},
            force=True,
        )

    signatures = tuple(row.signature for row in rows)
    if len(set(signatures)) != len(signatures):
        raise RuntimeError("quadratic transverse representatives are duplicated")
    ordered = tuple(sorted(rows, key=lambda row: row.signature))
    transverse_pair_count = expected_transverse_pair_count
    output_pair_count = sum(row.raw_weight for row in ordered)
    if (
        output_pair_count > transverse_pair_count
        or compatible_graph_choice_total > graph_choice_total
    ):
        raise RuntimeError(
            "quadratic cubic-target lookahead exceeded its full cover"
        )
    if (
        required_cubic_dimensions is None
        and output_pair_count != transverse_pair_count
    ):
        raise RuntimeError(
            "quadratic transverse orbit weights do not reconstruct"
        )
    common = {
        "primary_start": primary_start,
        "ambient_pair_count": ambient_pair_count,
        "transverse_pair_count": transverse_pair_count,
        "obstructed_pair_count": obstructed_pair_count,
        "primary_subspace_count": primary_choice_count,
        "primary_orbit_count": len(primary_orbits),
        "quotient_subspace_choices_on_primary_representatives": (
            quotient_choice_total
        ),
        "quotient_subspace_orbits_on_primary_representatives": (
            quotient_orbit_total
        ),
        "graph_choices_on_quotient_representatives": graph_choice_total,
        "orbits": ordered,
    }
    if required_cubic_dimensions is None:
        return GF2BipartiteTransverseQuadraticFlagOrbitStage(
            target_dimensions=target_dimensions,
            **common,
        )
    return GF2BipartiteTargetAwareQuadraticFlagOrbitStage(
        quadratic_target_dimensions=target_dimensions,
        required_cubic_dimensions=required_cubic_dimensions,
        cubic_compatible_pair_count=output_pair_count,
        cubic_incompatible_pair_count=(
            transverse_pair_count - output_pair_count
        ),
        cubic_compatible_graph_choices_on_quotient_representatives=(
            compatible_graph_choice_total
        ),
        **common,
    )


def gf2_bipartite_transverse_quadratic_flag_orbit_stage(
    arrows: BipartiteArrowCounts,
    *,
    target_dimensions: tuple[int, int],
    progress: GF2FlagOrbitProgressCallback | None = None,
) -> GF2BipartiteTransverseQuadraticFlagOrbitStage:
    """Enumerate exactly the degree-two flags passing quadratic ``HH_0``.

    ``progress``, when supplied, receives throttled structured events.
    """

    reporter = _ProgressReporter(progress) if progress is not None else None
    if reporter is not None:
        reporter.emit(
            "transverse-quadratic-stage",
            0,
            1,
            {},
            force=True,
        )
    token = _ACTIVE_PROGRESS_REPORTER.set(reporter)
    try:
        stage = _gf2_bipartite_transverse_quadratic_flag_orbit_stage(
            arrows,
            target_dimensions=target_dimensions,
            required_cubic_dimensions=None,
            progress=reporter,
        )
    finally:
        _ACTIVE_PROGRESS_REPORTER.reset(token)
    if not isinstance(
        stage,
        GF2BipartiteTransverseQuadraticFlagOrbitStage,
    ):
        raise RuntimeError("the transverse quadratic constructor changed type")
    if reporter is not None:
        reporter.emit(
            "transverse-quadratic-stage",
            1,
            1,
            {"output_orbits": len(stage.orbits)},
            force=True,
        )
    return stage


@lru_cache(maxsize=8)
def _cached_gf2_bipartite_target_aware_quadratic_flag_orbit_stage(
    arrows: BipartiteArrowCounts,
    *,
    quadratic_target_dimensions: tuple[int, int],
    required_cubic_dimensions: tuple[int, int],
    work_limits: (
        GF2BipartiteTargetAwareQuadraticWorkLimits | None
    ),
) -> GF2BipartiteTargetAwareQuadraticFlagOrbitStage:
    """Enumerate transverse quadratic flags able to reach a cubic target.

    ``progress``, when supplied, receives live events on a cache miss and one
    completed ``cache-hit`` event when the mathematical result is reused.
    """

    reporter = _ACTIVE_PROGRESS_REPORTER.get()
    if reporter is not None:
        reporter.emit(
            "target-aware-quadratic-stage",
            0,
            1,
            {},
            force=True,
        )
    stage = _gf2_bipartite_transverse_quadratic_flag_orbit_stage(
        arrows,
        target_dimensions=quadratic_target_dimensions,
        required_cubic_dimensions=required_cubic_dimensions,
        work_limits=work_limits,
        progress=reporter,
    )
    if not isinstance(
        stage,
        GF2BipartiteTargetAwareQuadraticFlagOrbitStage,
    ):
        raise RuntimeError(
            "the target-aware quadratic constructor changed type"
        )
    if reporter is not None:
        reporter.emit(
            "target-aware-quadratic-stage",
            1,
            1,
            {"output_orbits": len(stage.orbits)},
            force=True,
        )
    return stage


def gf2_bipartite_target_aware_quadratic_flag_orbit_stage(
    arrows: BipartiteArrowCounts,
    *,
    quadratic_target_dimensions: tuple[int, int],
    required_cubic_dimensions: tuple[int, int],
    work_limits: (
        GF2BipartiteTargetAwareQuadraticWorkLimits | None
    ) = None,
    progress: GF2FlagOrbitProgressCallback | None = None,
) -> GF2BipartiteTargetAwareQuadraticFlagOrbitStage:
    """Enumerate transverse quadratic flags able to reach a cubic target."""

    reporter = _ProgressReporter(progress) if progress is not None else None
    token = _ACTIVE_PROGRESS_REPORTER.set(reporter)
    try:
        stage = (
            _cached_gf2_bipartite_target_aware_quadratic_flag_orbit_stage(
                tuple(arrows),
                quadratic_target_dimensions=tuple(
                    quadratic_target_dimensions
                ),
                required_cubic_dimensions=tuple(
                    required_cubic_dimensions
                ),
                work_limits=work_limits,
            )
        )
    finally:
        _ACTIVE_PROGRESS_REPORTER.reset(token)
    if reporter is not None and not reporter.emitted:
        reporter.emit(
            "cache-hit",
            1,
            1,
            {
                "stage": "target-aware-quadratic",
                "output_orbits": len(stage.orbits),
            },
            force=True,
        )
    return stage


def gf2_bipartite_flag_orbit_stage(
    parents: Sequence[GF2BipartiteFlagOrbit],
    arrows: BipartiteArrowCounts,
    *,
    degree: int,
    target_dimensions: tuple[int, int],
    required_next_dimensions: tuple[int, int] | None = None,
    max_parent_subspace_choices: int | None = None,
    progress: GF2FlagOrbitProgressCallback | None = None,
) -> GF2BipartiteFlagOrbitStage:
    """Extend all parent flag orbits by one prescribed quotient layer.

    ``progress``, when supplied, receives throttled structured events.
    ``max_parent_subspace_choices``, when set, raises
    :class:`GF2BipartiteOrdinaryStageWorkLimitExceeded` before any single
    parent materializes a component subspace tier or extension product
    above the cap; the guard is operational only and never a closure.
    """

    reporter = _ProgressReporter(progress) if progress is not None else None
    if reporter is not None:
        reporter.emit(
            "ordinary-flag-stage",
            0,
            1,
            {"degree": degree},
            force=True,
        )
    parents = tuple(parents)
    if (
        not parents
        or not isinstance(degree, int)
        or isinstance(degree, bool)
        or degree < 2
        or any(len(parent.signature) != degree - 1 for parent in parents)
    ):
        raise ValueError("parents do not form one positive-degree stage")
    if len({parent.signature for parent in parents}) != len(parents):
        raise ValueError("parent flag-orbit representatives are duplicated")
    target_dimensions = tuple(target_dimensions)
    if (
        len(target_dimensions) != 2
        or any(
            not isinstance(value, int)
            or isinstance(value, bool)
            or value < 0
            for value in target_dimensions
        )
    ):
        raise ValueError("target dimensions must be a nonnegative pair")
    if required_next_dimensions is not None:
        required_next_dimensions = tuple(
            required_next_dimensions
        )
        if (
            len(required_next_dimensions) != 2
            or any(
                not isinstance(value, int)
                or isinstance(value, bool)
                or value < 0
                for value in required_next_dimensions
            )
        ):
            raise ValueError(
                "required next dimensions must be a nonnegative pair"
            )
    group_order = gf2_bipartite_arrow_change_order(arrows)
    children = []
    representative_extensions = 0
    raw_output_count = 0
    compatible_representative_extensions = 0
    compatible_raw_output_count = 0
    choice_distribution: collections.Counter[int] = collections.Counter()
    universal_distribution: collections.Counter[
        tuple[int, int]
    ] = collections.Counter()
    parent_stabilizer_distribution: collections.Counter[int] = (
        collections.Counter()
    )
    if reporter is not None:
        reporter.emit(
            "ordinary-parent-extensions",
            0,
            len(parents),
            {"degree": degree},
            force=True,
        )
    for parent_index, parent in enumerate(parents, start=1):
        for layer_degree, layer in enumerate(parent.signature, start=1):
            if len(layer) != 2:
                raise ValueError("a parent layer is not bipartite")
            for start in (0, 1):
                width = len(bipartite_words(arrows, start, layer_degree))
                if (
                    len(gf2_canonical_basis(layer[start]))
                    != len(layer[start])
                    or any(
                        value < 0 or value >= 1 << width
                        for value in layer[start]
                    )
                ):
                    raise ValueError("a parent layer has an invalid subspace")
        if (
            not isinstance(parent.raw_weight, int)
            or isinstance(parent.raw_weight, bool)
            or parent.raw_weight < 1
            or not isinstance(parent.stabilizer_order, int)
            or isinstance(parent.stabilizer_order, bool)
            or parent.stabilizer_order < 1
            or parent.raw_weight * parent.stabilizer_order
            != group_order
            or any(
                gf2_transform_bipartite_signature(
                    parent.signature,
                    generator,
                )
                != parent.signature
                for generator in parent.stabilizer_generators
            )
        ):
            raise ValueError("a parent orbit has inconsistent stabilizer data")
        universal = gf2_universal_bipartite_next(
            parent.signature[-1],
            arrows,
            degree - 1,
        )
        dimensions = (len(universal[0]), len(universal[1]))
        universal_distribution[dimensions] += 1
        choice_totals = tuple(
            gf2_subspace_count(
                len(universal[start]),
                target_dimensions[start],
            )
            if target_dimensions[start] <= len(universal[start])
            else 0
            for start in (0, 1)
        )
        choice_count = math.prod(choice_totals)
        choice_distribution[choice_count] += 1
        parent_stabilizer_distribution[parent.stabilizer_order] += 1
        representative_extensions += choice_count
        raw_output_count += parent.raw_weight * choice_count
        if choice_count and required_next_dimensions is not None:
            # Every admissible child layer lies inside the universal
            # layer componentwise, so the next universal capacities of
            # the universal layer bound those of every child.  A parent
            # whose universal layer already misses the required next
            # dimensions therefore has no lookahead-compatible child,
            # and its full subspace enumeration can be skipped exactly.
            universal_next = gf2_universal_bipartite_next_dimensions(
                universal,
                arrows,
                degree,
            )
            if any(
                universal_next[start]
                < required_next_dimensions[start]
                for start in (0, 1)
            ):
                if reporter is not None:
                    reporter.emit(
                        "ordinary-universal-lookahead-prune",
                        parent_index,
                        len(parents),
                        {
                            "degree": degree,
                            "parent_index": parent_index,
                            "parent_total": len(parents),
                            "skipped_choices": choice_count,
                        },
                    )
                    reporter.emit(
                        "ordinary-parent-extensions",
                        parent_index,
                        len(parents),
                        {
                            "degree": degree,
                            "output_orbits": len(children),
                        },
                    )
                continue
        if max_parent_subspace_choices is not None and (
            choice_count > max_parent_subspace_choices
            or any(
                total > max_parent_subspace_choices
                for total in choice_totals
            )
        ):
            raise GF2BipartiteOrdinaryStageWorkLimitExceeded(
                degree=degree,
                parent_index=parent_index,
                parent_total=len(parents),
                subspace_choices=choice_count,
                component_choice_totals=choice_totals,  # type: ignore[arg-type]
                limit=max_parent_subspace_choices,
            )
        choices = []
        for start in (0, 1):
            detail = {
                "degree": degree,
                "parent_index": parent_index,
                "parent_total": len(parents),
                "component": start,
            }
            if reporter is not None:
                reporter.emit(
                    "ordinary-subspace-generation",
                    0,
                    choice_totals[start],
                    detail,
                    force=True,
                )
            component_choices = gf2_subspaces_inside(
                universal[start],
                target_dimensions[start],
            )
            if len(component_choices) != choice_totals[start]:
                raise RuntimeError(
                    "subspace enumeration disagrees with the exact count"
                )
            if reporter is not None:
                reporter.emit(
                    "ordinary-subspace-generation",
                    len(component_choices),
                    len(component_choices),
                    detail,
                    force=True,
                )
            choices.append(component_choices)
        choices_by_start = tuple(choices)
        parent_children = _extension_orbits(
            choices_by_start,  # type: ignore[arg-type]
            parent,
            arrows=arrows,
            degree=degree,
            group_order=group_order,
            required_next_dimensions=required_next_dimensions,
            universal=universal,
            progress=reporter,
            parent_index=parent_index,
            parent_total=len(parents),
        )
        children.extend(parent_children)
        parent_compatible_raw = sum(
            child.raw_weight for child in parent_children
        )
        compatible_raw_output_count += parent_compatible_raw
        compatible_representative_extensions += (
            parent_compatible_raw // parent.raw_weight
        )
        if reporter is not None:
            reporter.emit(
                "ordinary-parent-extensions",
                parent_index,
                len(parents),
                {
                    "degree": degree,
                    "output_orbits": len(children),
                },
            )
    signatures = tuple(child.signature for child in children)
    if len(set(signatures)) != len(signatures):
        raise RuntimeError("extension representatives are duplicated")
    ordered = tuple(sorted(children, key=lambda row: row.signature))
    if (
        sum(row.raw_weight for row in ordered)
        != compatible_raw_output_count
        or compatible_raw_output_count > raw_output_count
        or compatible_representative_extensions
        > representative_extensions
        or (
            required_next_dimensions is None
            and (
                compatible_raw_output_count != raw_output_count
                or compatible_representative_extensions
                != representative_extensions
            )
        )
    ):
        raise RuntimeError("raw flag weights do not reconstruct")
    stage = GF2BipartiteFlagOrbitStage(
        degree=degree,
        target_dimensions=target_dimensions,
        required_next_dimensions=required_next_dimensions,
        input_orbit_count=len(parents),
        input_raw_flag_count=sum(parent.raw_weight for parent in parents),
        representative_extension_count=representative_extensions,
        raw_output_flag_count=raw_output_count,
        lookahead_compatible_representative_extension_count=(
            compatible_representative_extensions
        ),
        lookahead_compatible_raw_output_flag_count=(
            compatible_raw_output_count
        ),
        orbits=ordered,
        universal_dimension_distribution=tuple(
            sorted(universal_distribution.items())
        ),
        choice_count_distribution=tuple(sorted(choice_distribution.items())),
        parent_stabilizer_order_distribution=tuple(
            sorted(parent_stabilizer_distribution.items())
        ),
    )
    if reporter is not None:
        reporter.emit(
            "ordinary-parent-extensions",
            len(parents),
            len(parents),
            {
                "degree": degree,
                "output_orbits": len(stage.orbits),
            },
            force=True,
        )
        reporter.emit(
            "ordinary-flag-stage",
            1,
            1,
            {
                "degree": degree,
                "output_orbits": len(stage.orbits),
            },
            force=True,
        )
    return stage
