"""Betti-number capacity tests for split basic rank-two algebras."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence


DimensionPair = tuple[int, int]
Matrix2 = tuple[DimensionPair, DimensionPair]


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


def inverse_transpose_cartan(matrix: Sequence[Sequence[int]]) -> Matrix2:
    """Return ``matrix**(-T)`` for a unimodular 2-by-2 Cartan matrix."""

    ((a, b), (c, d)) = _matrix("matrix", matrix)
    determinant = a * d - b * c
    if abs(determinant) != 1:
        raise ValueError("matrix must have determinant 1 or -1")
    return (
        (d // determinant, -c // determinant),
        (-b // determinant, a // determinant),
    )


def repository_cartan_from_bipartite_layers(
    layers: Sequence[Sequence[int]],
) -> Matrix2:
    """Recover the repository Cartan matrix from source-indexed layers.

    ``layers[d-1][i]`` is the dimension of the degree-``d`` radical layer
    represented by paths starting at vertex ``i``.  Repository Cartan rows
    index the terminal simple and columns index the projective source.
    """

    checked = tuple(
        _pair(f"degree-{degree} layer", layer)
        for degree, layer in enumerate(layers, start=1)
    )
    if not checked:
        raise ValueError("at least the arrow layer is required")

    cartan = [[1, 0], [0, 1]]
    for degree, layer in enumerate(checked, start=1):
        for source, dimension in enumerate(layer):
            target = (source + degree) % 2
            cartan[target][source] += dimension
    return tuple(tuple(row) for row in cartan)  # type: ignore[return-value]


@dataclass(frozen=True)
class OddRelationCapacity:
    """One upper bound for odd minimal relations in the graded algebra."""

    relation_degree: int
    preceding_even_layer: DimensionPair
    relation_layer: DimensionPair
    upper_bounds: DimensionPair

    def to_dict(self) -> dict[str, object]:
        return {
            "relation_degree": self.relation_degree,
            "preceding_even_layer": list(self.preceding_even_layer),
            "relation_layer": list(self.relation_layer),
            "upper_bounds": list(self.upper_bounds),
        }


def odd_relation_capacity_terms(
    layers: Sequence[Sequence[int]],
) -> tuple[OddRelationCapacity, ...]:
    """Bound off-diagonal minimal relations from radical-layer dimensions.

    For arrow counts ``(m,n)`` and every even degree ``e``, first/last
    deletion in quotient-dual path spaces gives

    ``rho[e+1,0] <= m min(h[e,0],h[e,1]) - h[e+1,0]``

    and the analogous bound with ``n`` at source 1.  A missing terminal odd
    layer is read as zero, so truncating relations are included.
    """

    checked = tuple(
        _pair(f"degree-{degree} layer", layer)
        for degree, layer in enumerate(layers, start=1)
    )
    if len(checked) < 2:
        raise ValueError("arrow and degree-two layers are required")
    arrow_counts = checked[0]
    terms = []
    for even_degree in range(2, len(checked) + 1, 2):
        even_layer = checked[even_degree - 1]
        odd_layer = (
            checked[even_degree]
            if even_degree < len(checked)
            else (0, 0)
        )
        common_dimension = min(even_layer)
        upper_bounds = (
            arrow_counts[0] * common_dimension - odd_layer[0],
            arrow_counts[1] * common_dimension - odd_layer[1],
        )
        if any(value < 0 for value in upper_bounds):
            raise ValueError(
                "profile violates quotient-dual first/last-deletion capacity "
                f"at degree {even_degree + 1}"
            )
        terms.append(
            OddRelationCapacity(
                relation_degree=even_degree + 1,
                preceding_even_layer=even_layer,
                relation_layer=odd_layer,
                upper_bounds=upper_bounds,
            )
        )
    return tuple(terms)


@dataclass(frozen=True)
class OddRelationOverlapProductCapacity:
    """A relation bound sharpened by the tensor-overlap product lemma."""

    relation_degree: int
    preceding_even_layer: DimensionPair
    relation_layer: DimensionPair
    deletion_upper_bounds: DimensionPair
    overlap_intersection_upper_bound: int
    upper_bounds: DimensionPair
    profile_feasible: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "relation_degree": self.relation_degree,
            "preceding_even_layer": list(self.preceding_even_layer),
            "relation_layer": list(self.relation_layer),
            "deletion_upper_bounds": list(self.deletion_upper_bounds),
            "overlap_intersection_upper_bound": (
                self.overlap_intersection_upper_bound
            ),
            "upper_bounds": list(self.upper_bounds),
            "profile_feasible": self.profile_feasible,
        }


def odd_relation_overlap_product_capacity_terms(
    layers: Sequence[Sequence[int]],
) -> tuple[OddRelationOverlapProductCapacity, ...]:
    """Sharpen odd relation bounds by a general overlap inequality.

    If ``E <= A tensor B`` and ``F <= B tensor C``, a jointly detecting
    family of at most ``dim(E)`` contractions gives

    ``dim((E tensor C) intersect (A tensor F)) <= dim(E) dim(F)``.

    Combining this with first/last deletion replaces the universal
    intersection bound by

    ``min(q_i min(h[e,0],h[e,1]), h[e,0] h[e,1])``.

    A negative resulting relation bound means that the proposed radical
    layers themselves violate the overlap inequality.
    """

    checked = tuple(
        _pair(f"degree-{degree} layer", layer)
        for degree, layer in enumerate(layers, start=1)
    )
    deletion_terms = odd_relation_capacity_terms(checked)
    terms = []
    for term in deletion_terms:
        even_layer = term.preceding_even_layer
        odd_layer = term.relation_layer
        overlap_bound = even_layer[0] * even_layer[1]
        upper_bounds = tuple(
            min(
                term.upper_bounds[source] + odd_layer[source],
                overlap_bound,
            )
            - odd_layer[source]
            for source in (0, 1)
        )
        terms.append(
            OddRelationOverlapProductCapacity(
                relation_degree=term.relation_degree,
                preceding_even_layer=even_layer,
                relation_layer=odd_layer,
                deletion_upper_bounds=term.upper_bounds,
                overlap_intersection_upper_bound=overlap_bound,
                upper_bounds=upper_bounds,  # type: ignore[arg-type]
                profile_feasible=all(value >= 0 for value in upper_bounds),
            )
        )
    return tuple(terms)


@dataclass(frozen=True)
class RelationOverlapProductCapacity:
    """A tensor-overlap relation bound at an arbitrary degree."""

    relation_degree: int
    preceding_layer: DimensionPair
    relation_layer: DimensionPair
    deletion_upper_bounds: DimensionPair
    overlap_intersection_upper_bound: int
    upper_bounds: DimensionPair
    profile_feasible: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "relation_degree": self.relation_degree,
            "preceding_layer": list(self.preceding_layer),
            "relation_layer": list(self.relation_layer),
            "deletion_upper_bounds": list(self.deletion_upper_bounds),
            "overlap_intersection_upper_bound": (
                self.overlap_intersection_upper_bound
            ),
            "upper_bounds": list(self.upper_bounds),
            "profile_feasible": self.profile_feasible,
        }


def all_relation_overlap_product_capacity_terms(
    layers: Sequence[Sequence[int]],
) -> tuple[RelationOverlapProductCapacity, ...]:
    """Apply first/last deletion and the overlap product bound at all degrees.

    If the degree-``d-1`` source-indexed layer has dimensions ``h_0,h_1``,
    then the degree-``d`` layer starting at ``s`` has dimension at most

    ``min(q_s h_(1-s), h_s q_(s+d-1), h_0 h_1)``.

    Subtracting the prescribed degree-``d`` quotient dimension gives the
    capacity for new minimal degree-``d`` relations.  A negative capacity
    means that the radical-layer profile itself is impossible.
    """

    checked = tuple(
        _pair(f"degree-{degree} layer", layer)
        for degree, layer in enumerate(layers, start=1)
    )
    if not checked:
        raise ValueError("at least the arrow layer is required")
    arrows = checked[0]
    zero = (0, 0)
    terms = []
    for degree in range(2, len(checked) + 2):
        preceding = checked[degree - 2]
        relation_layer = (
            checked[degree - 1] if degree <= len(checked) else zero
        )
        deletion = tuple(
            min(
                arrows[source] * preceding[1 - source],
                preceding[source] * arrows[(source + degree - 1) % 2],
            )
            for source in (0, 1)
        )
        overlap_bound = preceding[0] * preceding[1]
        upper_bounds = tuple(
            min(deletion[source], overlap_bound) - relation_layer[source]
            for source in (0, 1)
        )
        terms.append(
            RelationOverlapProductCapacity(
                relation_degree=degree,
                preceding_layer=preceding,
                relation_layer=relation_layer,
                deletion_upper_bounds=deletion,  # type: ignore[arg-type]
                overlap_intersection_upper_bound=overlap_bound,
                upper_bounds=upper_bounds,  # type: ignore[arg-type]
                profile_feasible=all(value >= 0 for value in upper_bounds),
            )
        )
    return tuple(terms)


@dataclass(frozen=True)
class BipartiteWindowOverlapViolation:
    """One failed overlapping-window dimension bound."""

    degree: int
    source: int
    left_length: int
    overlap_length: int
    right_length: int
    layer_dimension: int
    first_window_dimension: int
    second_window_dimension: int
    product_upper_bound: int

    def to_dict(self) -> dict[str, int]:
        return {
            "degree": self.degree,
            "source": self.source,
            "left_length": self.left_length,
            "overlap_length": self.overlap_length,
            "right_length": self.right_length,
            "layer_dimension": self.layer_dimension,
            "first_window_dimension": self.first_window_dimension,
            "second_window_dimension": self.second_window_dimension,
            "product_upper_bound": self.product_upper_bound,
        }


def bipartite_window_overlap_violations(
    layers: Sequence[Sequence[int]],
) -> tuple[BipartiteWindowOverlapViolation, ...]:
    """Return failures of all positive two-window tensor-overlap bounds.

    For ``d=a+b+c`` with ``a,b,c>0``, the degree-``d`` quotient-dual layer
    starting at ``s`` lies in the overlap determined by the degree-``a+b``
    window starting at ``s`` and the degree-``b+c`` window starting at
    ``s+a``.  Its dimension is therefore at most the product of those two
    window dimensions.
    """

    checked = tuple(
        _pair(f"degree-{degree} layer", layer)
        for degree, layer in enumerate(layers, start=1)
    )
    violations = []
    for degree in range(3, len(checked) + 1):
        for source in (0, 1):
            layer_dimension = checked[degree - 1][source]
            for left_length in range(1, degree - 1):
                for overlap_length in range(1, degree - left_length):
                    right_length = degree - left_length - overlap_length
                    if right_length < 1:
                        continue
                    first = checked[left_length + overlap_length - 1][source]
                    second_source = (source + left_length) % 2
                    second = checked[overlap_length + right_length - 1][
                        second_source
                    ]
                    upper = first * second
                    if layer_dimension > upper:
                        violations.append(
                            BipartiteWindowOverlapViolation(
                                degree=degree,
                                source=source,
                                left_length=left_length,
                                overlap_length=overlap_length,
                                right_length=right_length,
                                layer_dimension=layer_dimension,
                                first_window_dimension=first,
                                second_window_dimension=second,
                                product_upper_bound=upper,
                            )
                        )
    return tuple(violations)


@dataclass(frozen=True)
class GldimThreeBettiScreen:
    """Necessary off-diagonal Betti test for ``gldim <= 3``."""

    repository_cartan: Matrix2
    projective_row_composition_matrix: Matrix2
    inverse_transpose_cartan: Matrix2
    arrow_counts: DimensionPair
    required_b2_off_diagonal: DimensionPair
    graded_odd_relation_upper_bounds: DimensionPair
    off_diagonal_slack: DimensionPair
    capacity_terms: tuple[OddRelationCapacity, ...]
    not_excluded: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "repository_cartan": [list(row) for row in self.repository_cartan],
            "projective_row_composition_matrix": [
                list(row) for row in self.projective_row_composition_matrix
            ],
            "inverse_transpose_cartan": [
                list(row) for row in self.inverse_transpose_cartan
            ],
            "arrow_counts": list(self.arrow_counts),
            "required_b2_off_diagonal": list(
                self.required_b2_off_diagonal
            ),
            "graded_odd_relation_upper_bounds": list(
                self.graded_odd_relation_upper_bounds
            ),
            "off_diagonal_slack": list(self.off_diagonal_slack),
            "capacity_terms": [
                term.to_dict() for term in self.capacity_terms
            ],
            "not_excluded": self.not_excluded,
        }


@dataclass(frozen=True)
class GldimThreeCoarseBettiScreen:
    """Profile-free Betti test using only Cartan and arrow dimensions."""

    repository_cartan: Matrix2
    inverse_transpose_cartan: Matrix2
    arrow_counts: DimensionPair
    diagonal_radical_budgets: DimensionPair
    off_diagonal_budgets: DimensionPair
    common_even_layer_budget: int
    higher_odd_layer_budgets: DimensionPair
    required_b2_off_diagonal: DimensionPair
    coarse_relation_upper_bounds: DimensionPair
    off_diagonal_slack: DimensionPair
    not_excluded: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "repository_cartan": [list(row) for row in self.repository_cartan],
            "inverse_transpose_cartan": [
                list(row) for row in self.inverse_transpose_cartan
            ],
            "arrow_counts": list(self.arrow_counts),
            "diagonal_radical_budgets": list(
                self.diagonal_radical_budgets
            ),
            "off_diagonal_budgets": list(self.off_diagonal_budgets),
            "common_even_layer_budget": self.common_even_layer_budget,
            "higher_odd_layer_budgets": list(
                self.higher_odd_layer_budgets
            ),
            "required_b2_off_diagonal": list(
                self.required_b2_off_diagonal
            ),
            "coarse_relation_upper_bounds": list(
                self.coarse_relation_upper_bounds
            ),
            "off_diagonal_slack": list(self.off_diagonal_slack),
            "not_excluded": self.not_excluded,
        }


def gldim_three_coarse_betti_screen(
    repository_cartan: Sequence[Sequence[int]],
    arrow_counts: Sequence[int],
) -> GldimThreeCoarseBettiScreen:
    """Apply the summed odd-relation capacity before profile enumeration.

    This assumes a split basic two-vertex algebra with loopless bipartite
    ordinary quiver.  For ``C=[[a,b],[c,d]]``, the source-indexed diagonal
    radical budgets are ``(a-1,d-1)`` and the off-diagonal budgets are
    ``(c,b)``.  If the arrow counts are ``(m,n)``, summing the
    first/last-deletion bounds over all even radical layers gives

    ``B2_01 <= m min(a-1,d-1) - (c-m)``

    and the analogous source-one bound.  The result is a necessary, not
    sufficient, test for global dimension at most three.
    """

    cartan = _matrix("repository Cartan matrix", repository_cartan)
    arrows = _pair("arrow counts", arrow_counts)
    (a, b), (c, d) = cartan
    off_diagonal = (c, b)
    if any(
        arrow > budget for arrow, budget in zip(arrows, off_diagonal)
    ):
        raise ValueError("arrow counts exceed off-diagonal Cartan budgets")

    inverse_transpose = inverse_transpose_cartan(cartan)
    diagonal = (a - 1, d - 1)
    common_even = min(diagonal)
    higher_odd = tuple(
        off_diagonal[source] - arrows[source] for source in (0, 1)
    )
    required = (
        max(0, arrows[0] + inverse_transpose[0][1]),
        max(0, arrows[1] + inverse_transpose[1][0]),
    )
    upper = tuple(
        arrows[source] * common_even - higher_odd[source]
        for source in (0, 1)
    )
    slack = tuple(upper[source] - required[source] for source in (0, 1))
    return GldimThreeCoarseBettiScreen(
        repository_cartan=cartan,
        inverse_transpose_cartan=inverse_transpose,
        arrow_counts=arrows,
        diagonal_radical_budgets=diagonal,
        off_diagonal_budgets=off_diagonal,
        common_even_layer_budget=common_even,
        higher_odd_layer_budgets=higher_odd,  # type: ignore[arg-type]
        required_b2_off_diagonal=required,
        coarse_relation_upper_bounds=upper,  # type: ignore[arg-type]
        off_diagonal_slack=slack,  # type: ignore[arg-type]
        not_excluded=all(value >= 0 for value in slack),
    )


def gldim_three_betti_screen(
    repository_cartan: Sequence[Sequence[int]],
    layers: Sequence[Sequence[int]],
) -> GldimThreeBettiScreen:
    """Apply the off-diagonal Euler/relation-capacity obstruction.

    The test assumes a finite-dimensional split basic algebra on a loopless
    bipartite two-vertex quiver.  It is necessary, not sufficient, for
    global dimension at most three.
    """

    cartan = _matrix("repository Cartan matrix", repository_cartan)
    checked_layers = tuple(
        _pair(f"degree-{degree} layer", layer)
        for degree, layer in enumerate(layers, start=1)
    )
    actual_cartan = repository_cartan_from_bipartite_layers(checked_layers)
    if actual_cartan != cartan:
        raise ValueError(
            "radical layers have repository Cartan matrix "
            f"{actual_cartan}, not {cartan}"
        )

    inverse_transpose = inverse_transpose_cartan(cartan)
    arrows = checked_layers[0]
    required = (
        max(0, arrows[0] + inverse_transpose[0][1]),
        max(0, arrows[1] + inverse_transpose[1][0]),
    )
    terms = odd_relation_capacity_terms(checked_layers)
    upper = tuple(
        sum(term.upper_bounds[source] for term in terms)
        for source in (0, 1)
    )
    slack = tuple(upper[index] - required[index] for index in (0, 1))
    projective_row_matrix = (
        (cartan[0][0], cartan[1][0]),
        (cartan[0][1], cartan[1][1]),
    )
    return GldimThreeBettiScreen(
        repository_cartan=cartan,
        projective_row_composition_matrix=projective_row_matrix,
        inverse_transpose_cartan=inverse_transpose,
        arrow_counts=arrows,
        required_b2_off_diagonal=required,
        graded_odd_relation_upper_bounds=upper,  # type: ignore[arg-type]
        off_diagonal_slack=slack,  # type: ignore[arg-type]
        capacity_terms=terms,
        not_excluded=all(value >= 0 for value in slack),
    )


@dataclass(frozen=True)
class GldimThreeOverlapProductScreen:
    """The ``gldim <= 3`` screen with overlap-product capacities."""

    required_b2_off_diagonal: DimensionPair
    graded_odd_relation_upper_bounds: DimensionPair
    off_diagonal_slack: DimensionPair
    capacity_terms: tuple[OddRelationOverlapProductCapacity, ...]
    profile_feasible: bool
    not_excluded: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "required_b2_off_diagonal": list(
                self.required_b2_off_diagonal
            ),
            "graded_odd_relation_upper_bounds": list(
                self.graded_odd_relation_upper_bounds
            ),
            "off_diagonal_slack": list(self.off_diagonal_slack),
            "capacity_terms": [
                term.to_dict() for term in self.capacity_terms
            ],
            "profile_feasible": self.profile_feasible,
            "not_excluded": self.not_excluded,
        }


@dataclass(frozen=True)
class CubicIntersectionForcing:
    """Raw cubic overlap forced by the remaining odd-relation budget."""

    required_b2_off_diagonal: DimensionPair
    cubic_layer: DimensionPair
    later_odd_relation_upper_bounds: DimensionPair
    lower_bounds: DimensionPair

    def to_dict(self) -> dict[str, object]:
        return {
            "required_b2_off_diagonal": list(self.required_b2_off_diagonal),
            "cubic_layer": list(self.cubic_layer),
            "later_odd_relation_upper_bounds": list(
                self.later_odd_relation_upper_bounds
            ),
            "lower_bounds": list(self.lower_bounds),
        }


def gldim_three_overlap_product_screen(
    repository_cartan: Sequence[Sequence[int]],
    layers: Sequence[Sequence[int]],
) -> GldimThreeOverlapProductScreen:
    """Apply the overlap-product refinement to the Betti screen."""

    base = gldim_three_betti_screen(repository_cartan, layers)
    terms = odd_relation_overlap_product_capacity_terms(layers)
    upper = tuple(
        sum(term.upper_bounds[source] for term in terms)
        for source in (0, 1)
    )
    slack = tuple(
        upper[index] - base.required_b2_off_diagonal[index]
        for index in (0, 1)
    )
    feasible = all(term.profile_feasible for term in terms)
    return GldimThreeOverlapProductScreen(
        required_b2_off_diagonal=base.required_b2_off_diagonal,
        graded_odd_relation_upper_bounds=upper,  # type: ignore[arg-type]
        off_diagonal_slack=slack,  # type: ignore[arg-type]
        capacity_terms=terms,
        profile_feasible=feasible,
        not_excluded=feasible and all(value >= 0 for value in slack),
    )


def gldim_three_cubic_intersection_forcing(
    repository_cartan: Sequence[Sequence[int]],
    layers: Sequence[Sequence[int]],
) -> CubicIntersectionForcing:
    """Lower-bound the raw cubic overlaps in a ``gldim <= 3`` residual.

    If the later odd-degree relation capacities sum to ``L_i`` and the
    Euler identity requires at least ``R_i`` off-diagonal second Betti
    generators, then the raw cubic first/last-deletion intersection obeys

    ``dim K_(3,i) >= h_(3,i) + max(0, R_i-L_i)``.

    This is useful after the ordinary and overlap-product screens leave a
    numerical residual.  It remains a necessary condition, not a
    realizability test.
    """

    checked_layers = tuple(
        _pair(f"degree-{degree} layer", layer)
        for degree, layer in enumerate(layers, start=1)
    )
    if len(checked_layers) < 3:
        raise ValueError("arrow, quadratic, and cubic layers are required")
    overlap_screen = gldim_three_overlap_product_screen(
        repository_cartan,
        checked_layers,
    )
    if not overlap_screen.not_excluded:
        raise ValueError(
            "profile must survive the gldim-three overlap-product screen"
        )
    if not overlap_screen.capacity_terms:
        raise ValueError("the overlap screen has no odd-relation terms")
    if overlap_screen.capacity_terms[0].relation_degree != 3:
        raise ValueError("the first overlap term must be cubic")

    cubic_layer = checked_layers[2]
    later = tuple(
        sum(term.upper_bounds[source] for term in overlap_screen.capacity_terms[1:])
        for source in (0, 1)
    )
    lower = tuple(
        cubic_layer[source]
        + max(
            0,
            overlap_screen.required_b2_off_diagonal[source] - later[source],
        )
        for source in (0, 1)
    )
    return CubicIntersectionForcing(
        required_b2_off_diagonal=(overlap_screen.required_b2_off_diagonal),
        cubic_layer=cubic_layer,
        later_odd_relation_upper_bounds=later,  # type: ignore[arg-type]
        lower_bounds=lower,  # type: ignore[arg-type]
    )


def overlap_quotient_contraction_rank_upper_bound(
    *,
    quadratic_dimension: int,
    opposite_quadratic_dimension: int,
    arrow_dimension: int,
    cubic_intersection_lower_bound: int,
) -> int:
    """Bound contraction rank from a large cubic tensor intersection.

    Let ``E <= X tensor Y`` have dimension ``a``, let
    ``F <= Y tensor Z`` have dimension ``f``, put ``dim Z=q``, and suppose

    ``dim((E tensor Z) intersect (X tensor F)) >= k``.

    A rank-``r`` contraction of ``E`` into ``Y`` has quotient image at
    least ``q*r-f``, while the full quotient map has rank at most
    ``a*q-k``.  Hence

    ``r <= floor((a*q-k+f)/q)``.
    """

    values = {
        "quadratic_dimension": quadratic_dimension,
        "opposite_quadratic_dimension": opposite_quadratic_dimension,
        "arrow_dimension": arrow_dimension,
        "cubic_intersection_lower_bound": (cubic_intersection_lower_bound),
    }
    for name, value in values.items():
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError(f"{name} must be an integer")
        if value < 0:
            raise ValueError(f"{name} must be nonnegative")
    if arrow_dimension == 0:
        raise ValueError("arrow_dimension must be positive")
    if cubic_intersection_lower_bound > quadratic_dimension * arrow_dimension:
        raise ValueError("cubic intersection lower bound exceeds its tensor space")

    return min(
        quadratic_dimension,
        (
            quadratic_dimension * arrow_dimension
            - cubic_intersection_lower_bound
            + opposite_quadratic_dimension
        )
        // arrow_dimension,
    )
