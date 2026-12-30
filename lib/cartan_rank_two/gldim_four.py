"""Terminal-Loewy necessary conditions for rank-two global dimension four."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Sequence

from .betti import repository_cartan_from_bipartite_layers


DimensionPair = tuple[int, int]
Matrix2 = tuple[DimensionPair, DimensionPair]
GldimFourProfileStatus = Literal[
    "equal_left_loewy_lengths",
    "equal_right_loewy_lengths",
    "same_left_and_right_long_projective",
    "quadratic_shift_bound_failed",
    "not_excluded",
]
GldimFourTerminalTailStatus = Literal[
    "profile_screen_failed",
    "left_terminal_tail_failed",
    "right_terminal_tail_failed",
    "both_terminal_tails_failed",
    "not_excluded",
]


def _pair(name: str, values: Sequence[int]) -> DimensionPair:
    if len(values) != 2:
        raise ValueError(f"{name} must have exactly two entries")
    pair = tuple(values)
    if any(not isinstance(value, int) or isinstance(value, bool) for value in pair):
        raise TypeError(f"{name} entries must be integers")
    if any(value < 0 for value in pair):
        raise ValueError(f"{name} entries must be nonnegative")
    return pair  # type: ignore[return-value]


def _matrix(name: str, rows: Sequence[Sequence[int]]) -> Matrix2:
    if len(rows) != 2:
        raise ValueError(f"{name} must have exactly two rows")
    matrix = tuple(_pair(f"{name} row", row) for row in rows)
    return matrix  # type: ignore[return-value]


def _transpose(matrix: Matrix2) -> Matrix2:
    return (
        (matrix[0][0], matrix[1][0]),
        (matrix[0][1], matrix[1][1]),
    )


def opposite_bipartite_layers(
    layers: Sequence[Sequence[int]],
) -> tuple[DimensionPair, ...]:
    """Transpose source-indexed radical layers for the opposite algebra."""

    checked = tuple(
        _pair(f"degree-{degree} layer", layer)
        for degree, layer in enumerate(layers, start=1)
    )
    return tuple(
        layer if degree % 2 == 0 else (layer[1], layer[0])
        for degree, layer in enumerate(checked, start=1)
    )


def bipartite_projective_loewy_lengths(
    layers: Sequence[Sequence[int]],
) -> DimensionPair:
    """Return the Loewy lengths of the two source-indexed projectives."""

    checked = tuple(
        _pair(f"degree-{degree} layer", layer)
        for degree, layer in enumerate(layers, start=1)
    )
    if not checked:
        raise ValueError("at least the arrow layer is required")
    return tuple(
        1
        + max(
            (
                degree
                for degree, layer in enumerate(checked, start=1)
                if layer[source] > 0
            ),
            default=0,
        )
        for source in (0, 1)
    )  # type: ignore[return-value]


@dataclass(frozen=True)
class GldimFourQuadraticSide:
    """One module-side quadratic consequence of the terminal injection."""

    module_side: Literal["left", "right"]
    long_projective: int
    short_projective: int
    long_diagonal_cartan_entry: int
    short_to_long_cartan_entry: int
    short_to_long_arrow_count: int
    short_quadratic_layer_dimension: int
    quadratic_self_relation_floor: int
    auxiliary_b2_upper_bound: int
    slack: int
    not_excluded: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "module_side": self.module_side,
            "long_projective": self.long_projective,
            "short_projective": self.short_projective,
            "long_diagonal_cartan_entry": (
                self.long_diagonal_cartan_entry
            ),
            "short_to_long_cartan_entry": self.short_to_long_cartan_entry,
            "short_to_long_arrow_count": self.short_to_long_arrow_count,
            "short_quadratic_layer_dimension": (
                self.short_quadratic_layer_dimension
            ),
            "quadratic_self_relation_floor": (
                self.quadratic_self_relation_floor
            ),
            "auxiliary_b2_upper_bound": self.auxiliary_b2_upper_bound,
            "slack": self.slack,
            "not_excluded": self.not_excluded,
        }


@dataclass(frozen=True)
class GldimFourTerminalTailConstraint:
    """One composition-multiplicity consequence of a terminal injection."""

    radical_power: int
    simple_vertex: int
    domain_tail_multiplicity: int
    long_target_tail_multiplicity: int
    short_target_tail_multiplicity: int
    relation_multiplicity_coefficient: int
    constant_upper_bound: int

    def to_dict(self) -> dict[str, int]:
        return {
            "radical_power": self.radical_power,
            "simple_vertex": self.simple_vertex,
            "domain_tail_multiplicity": self.domain_tail_multiplicity,
            "long_target_tail_multiplicity": (
                self.long_target_tail_multiplicity
            ),
            "short_target_tail_multiplicity": (
                self.short_target_tail_multiplicity
            ),
            "relation_multiplicity_coefficient": (
                self.relation_multiplicity_coefficient
            ),
            "constant_upper_bound": self.constant_upper_bound,
        }


@dataclass(frozen=True)
class GldimFourTerminalTailSide:
    """Feasibility interval forced by all radical tails on one module side."""

    module_side: Literal["left", "right"]
    long_projective: int
    short_projective: int
    terminal_q2_long_multiplicity: int
    terminal_q3_constant_multiplicity: int
    relation_multiplicity_floor: int
    feasible_relation_multiplicity_lower_bound: int
    feasible_relation_multiplicity_upper_bound: int | None
    zero_coefficient_obstruction: bool
    constraints: tuple[GldimFourTerminalTailConstraint, ...]
    feasible: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "module_side": self.module_side,
            "long_projective": self.long_projective,
            "short_projective": self.short_projective,
            "terminal_q2_long_multiplicity": (
                self.terminal_q2_long_multiplicity
            ),
            "terminal_q3_constant_multiplicity": (
                self.terminal_q3_constant_multiplicity
            ),
            "relation_multiplicity_floor": self.relation_multiplicity_floor,
            "feasible_relation_multiplicity_lower_bound": (
                self.feasible_relation_multiplicity_lower_bound
            ),
            "feasible_relation_multiplicity_upper_bound": (
                self.feasible_relation_multiplicity_upper_bound
            ),
            "zero_coefficient_obstruction": (
                self.zero_coefficient_obstruction
            ),
            "constraints": [
                constraint.to_dict() for constraint in self.constraints
            ],
            "feasible": self.feasible,
        }


def _quadratic_side(
    *,
    module_side: Literal["left", "right"],
    cartan: Matrix2,
    layers: tuple[DimensionPair, ...],
    long_projective: int,
) -> GldimFourQuadraticSide:
    short_projective = 1 - long_projective
    arrow_counts = layers[0]
    arrow_product_dimension = arrow_counts[0] * arrow_counts[1]
    short_quadratic_layer = layers[1][short_projective]
    relation_floor = arrow_product_dimension - short_quadratic_layer
    if relation_floor < 0:
        raise ValueError(
            "degree-two layer exceeds the alternating-arrow product space"
        )

    diagonal = cartan[long_projective][long_projective]
    corner = cartan[long_projective][short_projective]
    arrows = arrow_counts[short_projective]
    if arrows <= 0:
        raise ValueError(
            "the short-to-long arrow count must be positive"
        )
    upper = diagonal - 1 - (2 * corner + arrows - 1) // arrows
    slack = upper - relation_floor
    return GldimFourQuadraticSide(
        module_side=module_side,
        long_projective=long_projective,
        short_projective=short_projective,
        long_diagonal_cartan_entry=diagonal,
        short_to_long_cartan_entry=corner,
        short_to_long_arrow_count=arrows,
        short_quadratic_layer_dimension=short_quadratic_layer,
        quadratic_self_relation_floor=relation_floor,
        auxiliary_b2_upper_bound=upper,
        slack=slack,
        not_excluded=slack >= 0,
    )


@dataclass(frozen=True)
class GldimFourProfileScreen:
    """Necessary profile test for a rank-two determinant-minus-one algebra."""

    repository_cartan: Matrix2
    arrow_counts: DimensionPair
    left_loewy_lengths: DimensionPair
    right_loewy_lengths: DimensionPair
    left_long_projective: int | None
    right_long_projective: int | None
    ext4_support: tuple[int, int] | None
    left_quadratic_side: GldimFourQuadraticSide | None
    right_quadratic_side: GldimFourQuadraticSide | None
    status: GldimFourProfileStatus
    not_excluded: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "repository_cartan": [
                list(row) for row in self.repository_cartan
            ],
            "arrow_counts": list(self.arrow_counts),
            "left_loewy_lengths": list(self.left_loewy_lengths),
            "right_loewy_lengths": list(self.right_loewy_lengths),
            "left_long_projective": self.left_long_projective,
            "right_long_projective": self.right_long_projective,
            "ext4_support": (
                None if self.ext4_support is None else list(self.ext4_support)
            ),
            "left_quadratic_side": (
                None
                if self.left_quadratic_side is None
                else self.left_quadratic_side.to_dict()
            ),
            "right_quadratic_side": (
                None
                if self.right_quadratic_side is None
                else self.right_quadratic_side.to_dict()
            ),
            "status": self.status,
            "not_excluded": self.not_excluded,
        }


@dataclass(frozen=True)
class GldimFourTerminalTailScreen:
    """Refine the global-dimension-four profile test by all radical tails."""

    profile_screen: GldimFourProfileScreen
    left_terminal_tail_side: GldimFourTerminalTailSide | None
    right_terminal_tail_side: GldimFourTerminalTailSide | None
    status: GldimFourTerminalTailStatus
    not_excluded: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "profile_screen": self.profile_screen.to_dict(),
            "left_terminal_tail_side": (
                None
                if self.left_terminal_tail_side is None
                else self.left_terminal_tail_side.to_dict()
            ),
            "right_terminal_tail_side": (
                None
                if self.right_terminal_tail_side is None
                else self.right_terminal_tail_side.to_dict()
            ),
            "status": self.status,
            "not_excluded": self.not_excluded,
        }


@dataclass(frozen=True)
class RankTwoTerminalLoewySupport:
    """Short-projective indices controlling the terminal Ext diamond."""

    left_loewy_lengths: DimensionPair
    right_loewy_lengths: DimensionPair
    left_short_projective: int
    right_short_projective: int
    left_global_maximum_simple: int
    right_global_maximum_simple: int
    top_ext_support: tuple[int, int]

    def to_dict(self) -> dict[str, object]:
        return {
            "left_loewy_lengths": list(self.left_loewy_lengths),
            "right_loewy_lengths": list(self.right_loewy_lengths),
            "left_short_projective": self.left_short_projective,
            "right_short_projective": self.right_short_projective,
            "left_global_maximum_simple": (
                self.left_global_maximum_simple
            ),
            "right_global_maximum_simple": (
                self.right_global_maximum_simple
            ),
            "top_ext_support": list(self.top_ext_support),
        }


@dataclass(frozen=True)
class RankTwoDegreeOneSimpleFreeInequality:
    """One oriented degree-one simple-free necessary inequality."""

    module_side: Literal["left", "right"]
    profile_orientation: Literal["source-indexed", "opposite"]
    opposite_side_short_projective: int
    maximal_pd_simple: int
    smaller_pd_simple: int
    syzygy_top_multiplicity: int
    landing_arrow_count: int
    landing_radical_dimension: int

    @property
    def left_hand_side(self) -> int:
        """Return the excluded-simple multiplicity at the syzygy top."""

        return self.syzygy_top_multiplicity

    @property
    def right_hand_side(self) -> int:
        """Return the available radical landing capacity."""

        return self.landing_arrow_count * self.landing_radical_dimension

    @property
    def satisfied(self) -> bool:
        """Return whether this necessary inequality holds."""

        return self.left_hand_side <= self.right_hand_side

    def to_dict(self) -> dict[str, object]:
        """Return the exact oriented inequality in JSON-friendly form."""

        return {
            "module_side": self.module_side,
            "profile_orientation": self.profile_orientation,
            "opposite_side_short_projective": (
                self.opposite_side_short_projective
            ),
            "maximal_pd_simple": self.maximal_pd_simple,
            "smaller_pd_simple": self.smaller_pd_simple,
            "degree_one_syzygy_simple": self.smaller_pd_simple,
            "excluded_summand_simple": self.maximal_pd_simple,
            "syzygy_top_multiplicity": self.syzygy_top_multiplicity,
            "landing_arrow_count": self.landing_arrow_count,
            "landing_radical_dimension": self.landing_radical_dimension,
            "inequality": (
                "syzygy_top_multiplicity <= "
                "landing_arrow_count * landing_radical_dimension"
            ),
            "left_hand_side": self.left_hand_side,
            "right_hand_side": self.right_hand_side,
            "satisfied": self.satisfied,
        }


@dataclass(frozen=True)
class RankTwoDegreeOneSimpleFreeCertificate:
    """Degree-one simple-free profile inequalities on both module sides."""

    repository_cartan: Matrix2
    source_indexed_layers: tuple[DimensionPair, ...]
    terminal_loewy_support: RankTwoTerminalLoewySupport
    left_inequality: RankTwoDegreeOneSimpleFreeInequality
    right_inequality: RankTwoDegreeOneSimpleFreeInequality

    @property
    def closes_profile(self) -> bool:
        """Return whether either necessary inequality excludes the profile."""

        return not (
            self.left_inequality.satisfied
            and self.right_inequality.satisfied
        )

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-friendly exact certificate."""

        return {
            "applicability": (
                "rank-two finite-global-dimension necessary condition"
            ),
            "repository_cartan": [
                list(row) for row in self.repository_cartan
            ],
            "source_indexed_layers": [
                list(layer) for layer in self.source_indexed_layers
            ],
            "profile_convention": {
                "source_indexed_layers": "right projectives",
                "opposite_profile": "left projectives",
            },
            "short_projectives": {
                "left": (
                    self.terminal_loewy_support.right_short_projective
                ),
                "right": (
                    self.terminal_loewy_support.left_short_projective
                ),
            },
            "left_inequality": self.left_inequality.to_dict(),
            "right_inequality": self.right_inequality.to_dict(),
            "closes_profile": self.closes_profile,
        }


def rank_two_terminal_loewy_support(
    layers: Sequence[Sequence[int]],
) -> RankTwoTerminalLoewySupport:
    """Return the indices controlling Claim 43's terminal Ext diamond."""

    left_lengths = bipartite_projective_loewy_lengths(layers)
    right_lengths = bipartite_projective_loewy_lengths(
        opposite_bipartite_layers(layers)
    )
    if left_lengths[0] == left_lengths[1]:
        raise ValueError("left projective Loewy lengths must be distinct")
    if right_lengths[0] == right_lengths[1]:
        raise ValueError("right projective Loewy lengths must be distinct")
    left_short = 0 if left_lengths[0] < left_lengths[1] else 1
    right_short = 0 if right_lengths[0] < right_lengths[1] else 1
    return RankTwoTerminalLoewySupport(
        left_loewy_lengths=left_lengths,
        right_loewy_lengths=right_lengths,
        left_short_projective=left_short,
        right_short_projective=right_short,
        left_global_maximum_simple=right_short,
        right_global_maximum_simple=left_short,
        top_ext_support=(right_short, left_short),
    )


def _degree_one_simple_free_inequality(
    *,
    module_side: Literal["left", "right"],
    profile_orientation: Literal["source-indexed", "opposite"],
    cartan: Matrix2,
    arrow_counts: DimensionPair,
    opposite_side_short_projective: int,
) -> RankTwoDegreeOneSimpleFreeInequality:
    maximal_pd_simple = opposite_side_short_projective
    smaller_pd_simple = 1 - maximal_pd_simple
    return RankTwoDegreeOneSimpleFreeInequality(
        module_side=module_side,
        profile_orientation=profile_orientation,
        opposite_side_short_projective=opposite_side_short_projective,
        maximal_pd_simple=maximal_pd_simple,
        smaller_pd_simple=smaller_pd_simple,
        syzygy_top_multiplicity=arrow_counts[smaller_pd_simple],
        landing_arrow_count=arrow_counts[maximal_pd_simple],
        landing_radical_dimension=(
            cartan[smaller_pd_simple][smaller_pd_simple] - 1
        ),
    )


def rank_two_degree_one_simple_free_certificate(
    repository_cartan: Sequence[Sequence[int]],
    layers: Sequence[Sequence[int]],
) -> RankTwoDegreeOneSimpleFreeCertificate:
    """Certify the degree-one simple-free inequalities on both sides.

    The layers are source-indexed radical-layer dimensions, with the
    degree-one pair giving the two alternating arrow counts.  Let ``l`` and
    ``r`` index the shorter left and right projectives and put
    ``t=1-l``, ``s=1-r``.  Claim 43 identifies ``S_r`` and ``T_l`` as the
    simples of maximal projective dimension.  Simple-freeness of
    ``Omega(S_s)`` and ``Omega(T_t)`` therefore forces

    ``a_r <= a_s * (C[s,s]-1)`` and
    ``a_t <= a_l * (C[t,t]-1)``,

    where ``a_i`` counts original arrows from ``i`` to ``1-i``.  Failure of
    either inequality excludes finite global dimension.  Source-indexed
    layers describe right projectives; the left inequality is therefore
    computed from the opposite profile.
    """

    cartan = _matrix("repository Cartan matrix", repository_cartan)
    checked_layers = tuple(
        _pair(f"degree-{degree} layer", layer)
        for degree, layer in enumerate(layers, start=1)
    )
    if not checked_layers:
        raise ValueError("at least the arrow layer is required")
    actual_cartan = repository_cartan_from_bipartite_layers(checked_layers)
    if actual_cartan != cartan:
        raise ValueError(
            "radical layers have repository Cartan matrix "
            f"{actual_cartan}, not {cartan}"
        )

    support = rank_two_terminal_loewy_support(checked_layers)
    opposite_layers = opposite_bipartite_layers(checked_layers)
    return RankTwoDegreeOneSimpleFreeCertificate(
        repository_cartan=cartan,
        source_indexed_layers=checked_layers,
        terminal_loewy_support=support,
        left_inequality=_degree_one_simple_free_inequality(
            module_side="left",
            profile_orientation="opposite",
            cartan=_transpose(cartan),
            arrow_counts=opposite_layers[0],
            opposite_side_short_projective=(
                support.left_short_projective
            ),
        ),
        right_inequality=_degree_one_simple_free_inequality(
            module_side="right",
            profile_orientation="source-indexed",
            cartan=cartan,
            arrow_counts=checked_layers[0],
            opposite_side_short_projective=(
                support.right_short_projective
            ),
        ),
    )


def gldim_four_profile_screen(
    repository_cartan: Sequence[Sequence[int]],
    layers: Sequence[Sequence[int]],
) -> GldimFourProfileScreen:
    """Apply the terminal-Loewy and quadratic-shift obstruction.

    The input is a source-indexed radical-layer profile for a split basic
    two-vertex algebra with loopless bipartite quiver and Cartan determinant
    ``-1``.  Passing the screen is necessary, not sufficient, for global
    dimension four.

    If the left-long projective is ``P_u`` and the short vertex is ``v``,
    the left and right projective Loewy orders must be opposite.  Put

    ``A=C[u,u]``, ``B=C[u,v]``, ``r=Ext^1(S_v,S_u)``,
    and ``kappa_v=r*s-h_2(v)``.  The forced terminal injection gives

    ``kappa_v <= A-1-ceil(2B/r)``.

    The same inequality is required for the opposite algebra.
    """

    cartan = _matrix("repository Cartan matrix", repository_cartan)
    if cartan[0][0] * cartan[1][1] - cartan[0][1] * cartan[1][0] != -1:
        raise ValueError("repository Cartan matrix must have determinant -1")
    checked_layers = tuple(
        _pair(f"degree-{degree} layer", layer)
        for degree, layer in enumerate(layers, start=1)
    )
    if len(checked_layers) < 2:
        raise ValueError("arrow and degree-two layers are required")
    actual_cartan = repository_cartan_from_bipartite_layers(checked_layers)
    if actual_cartan != cartan:
        raise ValueError(
            "radical layers have repository Cartan matrix "
            f"{actual_cartan}, not {cartan}"
        )
    if any(arrow <= 0 for arrow in checked_layers[0]):
        raise ValueError("both alternating arrow counts must be positive")

    left_lengths = bipartite_projective_loewy_lengths(checked_layers)
    opposite_layers = opposite_bipartite_layers(checked_layers)
    right_lengths = bipartite_projective_loewy_lengths(opposite_layers)

    if left_lengths[0] == left_lengths[1]:
        return GldimFourProfileScreen(
            repository_cartan=cartan,
            arrow_counts=checked_layers[0],
            left_loewy_lengths=left_lengths,
            right_loewy_lengths=right_lengths,
            left_long_projective=None,
            right_long_projective=None,
            ext4_support=None,
            left_quadratic_side=None,
            right_quadratic_side=None,
            status="equal_left_loewy_lengths",
            not_excluded=False,
        )
    left_long = 0 if left_lengths[0] > left_lengths[1] else 1

    if right_lengths[0] == right_lengths[1]:
        return GldimFourProfileScreen(
            repository_cartan=cartan,
            arrow_counts=checked_layers[0],
            left_loewy_lengths=left_lengths,
            right_loewy_lengths=right_lengths,
            left_long_projective=left_long,
            right_long_projective=None,
            ext4_support=None,
            left_quadratic_side=None,
            right_quadratic_side=None,
            status="equal_right_loewy_lengths",
            not_excluded=False,
        )
    right_long = 0 if right_lengths[0] > right_lengths[1] else 1

    if left_long == right_long:
        return GldimFourProfileScreen(
            repository_cartan=cartan,
            arrow_counts=checked_layers[0],
            left_loewy_lengths=left_lengths,
            right_loewy_lengths=right_lengths,
            left_long_projective=left_long,
            right_long_projective=right_long,
            ext4_support=None,
            left_quadratic_side=None,
            right_quadratic_side=None,
            status="same_left_and_right_long_projective",
            not_excluded=False,
        )

    left_side = _quadratic_side(
        module_side="left",
        cartan=cartan,
        layers=checked_layers,
        long_projective=left_long,
    )
    right_side = _quadratic_side(
        module_side="right",
        cartan=_transpose(cartan),
        layers=opposite_layers,
        long_projective=right_long,
    )
    not_excluded = left_side.not_excluded and right_side.not_excluded
    return GldimFourProfileScreen(
        repository_cartan=cartan,
        arrow_counts=checked_layers[0],
        left_loewy_lengths=left_lengths,
        right_loewy_lengths=right_lengths,
        left_long_projective=left_long,
        right_long_projective=right_long,
        ext4_support=(left_long, 1 - left_long),
        left_quadratic_side=left_side,
        right_quadratic_side=right_side,
        status=(
            "not_excluded"
            if not_excluded
            else "quadratic_shift_bound_failed"
        ),
        not_excluded=not_excluded,
    )


def _tail_simple_multiplicity(
    layers: tuple[DimensionPair, ...],
    *,
    projective_source: int,
    radical_power: int,
    simple_vertex: int,
) -> int:
    multiplicity = int(
        radical_power == 0 and projective_source == simple_vertex
    )
    return multiplicity + sum(
        layer[projective_source]
        for degree, layer in enumerate(layers, start=1)
        if (
            degree >= radical_power
            and (projective_source + degree) % 2 == simple_vertex
        )
    )


def _ceil_div(numerator: int, denominator: int) -> int:
    if denominator == 0:
        raise ZeroDivisionError("ceil division requires a nonzero denominator")
    return -((-numerator) // denominator)


def _terminal_tail_side(
    *,
    module_side: Literal["left", "right"],
    cartan: Matrix2,
    layers: tuple[DimensionPair, ...],
    long_projective: int,
) -> GldimFourTerminalTailSide:
    short_projective = 1 - long_projective
    arrow_product_dimension = layers[0][0] * layers[0][1]
    relation_floor = (
        arrow_product_dimension - layers[1][short_projective]
    )
    if relation_floor < 0:
        raise ValueError(
            "degree-two layer exceeds the alternating-arrow product space"
        )

    short_to_long_arrows = layers[0][short_projective]
    q2_long_multiplicity = (
        cartan[long_projective][short_projective]
        + short_to_long_arrows
    )
    q3_constant_multiplicity = (
        cartan[long_projective][long_projective] + 1
    )

    lower_bound = relation_floor
    upper_bound: int | None = None
    zero_coefficient_obstruction = False
    constraints = []
    for radical_power in range(len(layers) + 1):
        for simple_vertex in (0, 1):
            domain_tail = _tail_simple_multiplicity(
                layers,
                projective_source=short_projective,
                radical_power=radical_power,
                simple_vertex=simple_vertex,
            )
            long_target_tail = _tail_simple_multiplicity(
                layers,
                projective_source=long_projective,
                radical_power=radical_power + 1,
                simple_vertex=simple_vertex,
            )
            short_target_tail = _tail_simple_multiplicity(
                layers,
                projective_source=short_projective,
                radical_power=radical_power + 1,
                simple_vertex=simple_vertex,
            )
            coefficient = domain_tail - short_target_tail
            constant = (
                q2_long_multiplicity * long_target_tail
                - q3_constant_multiplicity * domain_tail
            )
            constraints.append(
                GldimFourTerminalTailConstraint(
                    radical_power=radical_power,
                    simple_vertex=simple_vertex,
                    domain_tail_multiplicity=domain_tail,
                    long_target_tail_multiplicity=long_target_tail,
                    short_target_tail_multiplicity=short_target_tail,
                    relation_multiplicity_coefficient=coefficient,
                    constant_upper_bound=constant,
                )
            )
            if coefficient > 0:
                candidate_upper = constant // coefficient
                upper_bound = (
                    candidate_upper
                    if upper_bound is None
                    else min(upper_bound, candidate_upper)
                )
            elif coefficient < 0:
                lower_bound = max(
                    lower_bound,
                    _ceil_div(constant, coefficient),
                )
            elif constant < 0:
                zero_coefficient_obstruction = True

    feasible = (
        not zero_coefficient_obstruction
        and (upper_bound is None or lower_bound <= upper_bound)
    )
    return GldimFourTerminalTailSide(
        module_side=module_side,
        long_projective=long_projective,
        short_projective=short_projective,
        terminal_q2_long_multiplicity=q2_long_multiplicity,
        terminal_q3_constant_multiplicity=q3_constant_multiplicity,
        relation_multiplicity_floor=relation_floor,
        feasible_relation_multiplicity_lower_bound=lower_bound,
        feasible_relation_multiplicity_upper_bound=upper_bound,
        zero_coefficient_obstruction=zero_coefficient_obstruction,
        constraints=tuple(constraints),
        feasible=feasible,
    )


def gldim_four_terminal_tail_screen(
    repository_cartan: Sequence[Sequence[int]],
    layers: Sequence[Sequence[int]],
) -> GldimFourTerminalTailScreen:
    """Apply every radical-tail inequality from the terminal injections.

    Once :func:`gldim_four_profile_screen` fixes opposite left/right Loewy
    orders, the short simple has terminal terms

    ``Q_2=P_u^(C[u,v]+r) direct-sum P_v^z`` and
    ``Q_3=P_v^(C[u,u]+1+z)``,

    where ``u`` is the long vertex, ``v`` is the short vertex, and ``z`` is
    the diagonal second-Ext multiplicity.  An injection ``Q_3 -> JQ_2``
    restricts to ``J^t Q_3 -> J^(t+1) Q_2`` for every ``t``.  Comparing both
    simple composition multiplicities gives an exact interval of possible
    integers ``z``, further restricted by the initial quadratic-relation
    floor.  The same test is applied to the opposite algebra.
    """

    profile_screen = gldim_four_profile_screen(repository_cartan, layers)
    if not profile_screen.not_excluded:
        return GldimFourTerminalTailScreen(
            profile_screen=profile_screen,
            left_terminal_tail_side=None,
            right_terminal_tail_side=None,
            status="profile_screen_failed",
            not_excluded=False,
        )

    cartan = profile_screen.repository_cartan
    checked_layers = tuple(
        _pair(f"degree-{degree} layer", layer)
        for degree, layer in enumerate(layers, start=1)
    )
    left_long = profile_screen.left_long_projective
    right_long = profile_screen.right_long_projective
    if left_long is None or right_long is None:
        raise RuntimeError("passing profile screen lacks strict Loewy orders")

    left_side = _terminal_tail_side(
        module_side="left",
        cartan=cartan,
        layers=checked_layers,
        long_projective=left_long,
    )
    opposite_layers = opposite_bipartite_layers(checked_layers)
    right_side = _terminal_tail_side(
        module_side="right",
        cartan=_transpose(cartan),
        layers=opposite_layers,
        long_projective=right_long,
    )
    if left_side.feasible and right_side.feasible:
        status: GldimFourTerminalTailStatus = "not_excluded"
    elif not left_side.feasible and not right_side.feasible:
        status = "both_terminal_tails_failed"
    elif not left_side.feasible:
        status = "left_terminal_tail_failed"
    else:
        status = "right_terminal_tail_failed"
    return GldimFourTerminalTailScreen(
        profile_screen=profile_screen,
        left_terminal_tail_side=left_side,
        right_terminal_tail_side=right_side,
        status=status,
        not_excluded=left_side.feasible and right_side.feasible,
    )
