"""Rank-generic radical-layer and bounded-global-dimension screens."""

from __future__ import annotations

import itertools
from dataclasses import dataclass
from typing import Literal, Sequence


Matrix = tuple[tuple[int, ...], ...]
LayerProfile = tuple[Matrix, ...]
GldimThreeSideStatus = Literal[
    "betti_capacity",
    "maximal_loewy",
    "no_third_betti",
    "not_excluded",
]
GldimThreeTerminalTailStatus = Literal[
    "base_excluded",
    "terminal_tail",
    "not_excluded",
]
GldimThreeTerminalRelaySimpleStatus = Literal[
    "terminal_all_depth",
    "q2_peirce_injection",
    "not_excluded",
]
GldimThreeTerminalRelaySideStatus = Literal[
    "base_excluded",
    "terminal_all_depth",
    "q2_peirce_injection",
    "not_excluded",
]
GldimThreePairRelaySimpleStatus = Literal[
    "betti_capacity",
    "terminal_p01",
    "q2_relay_p01",
    "not_excluded",
]
GldimThreePairRelaySideStatus = Literal[
    "betti_capacity",
    "terminal_p01",
    "q2_relay_p01",
    "not_excluded",
]


def _matrix(
    name: str,
    rows: Sequence[Sequence[int]],
    *,
    size: int | None = None,
) -> Matrix:
    matrix = tuple(tuple(row) for row in rows)
    if size is None:
        size = len(matrix)
    if len(matrix) != size or any(len(row) != size for row in matrix):
        raise ValueError(f"{name} must be a square {size}-by-{size} matrix")
    if any(
        not isinstance(value, int) or isinstance(value, bool)
        for row in matrix
        for value in row
    ):
        raise TypeError(f"{name} entries must be integers")
    return matrix


def _nonnegative_matrix(
    name: str,
    rows: Sequence[Sequence[int]],
    *,
    size: int | None = None,
) -> Matrix:
    matrix = _matrix(name, rows, size=size)
    if any(value < 0 for row in matrix for value in row):
        raise ValueError(f"{name} entries must be nonnegative")
    return matrix


def _profile(
    layers: Sequence[Sequence[Sequence[int]]],
    *,
    size: int,
) -> LayerProfile:
    checked = tuple(
        _nonnegative_matrix(
            f"degree-{degree} layer",
            layer,
            size=size,
        )
        for degree, layer in enumerate(layers, start=1)
    )
    if not checked:
        raise ValueError("at least the degree-one layer is required")
    return checked


def matrix_transpose(matrix: Sequence[Sequence[int]]) -> Matrix:
    """Transpose a square integer matrix."""

    checked = _matrix("matrix", matrix)
    return tuple(tuple(row) for row in zip(*checked, strict=True))


def determinant(matrix: Sequence[Sequence[int]]) -> int:
    """Return the exact determinant of a small square integer matrix."""

    checked = _matrix("matrix", matrix)
    size = len(checked)
    if size == 0:
        return 1
    if size == 1:
        return checked[0][0]
    return sum(
        (-1) ** column
        * checked[0][column]
        * determinant(
            tuple(
                tuple(row[j] for j in range(size) if j != column)
                for row in checked[1:]
            )
        )
        for column in range(size)
    )


def inverse_transpose_unimodular(
    matrix: Sequence[Sequence[int]],
) -> Matrix:
    """Return ``matrix**(-T)`` for a square matrix of determinant ``+-1``."""

    checked = _matrix("matrix", matrix)
    size = len(checked)
    det = determinant(checked)
    if abs(det) != 1:
        raise ValueError("matrix must have determinant 1 or -1")
    if size == 1:
        return ((checked[0][0],),)
    return tuple(
        tuple(
            (
                (-1) ** (row + column)
                * determinant(
                    tuple(
                        tuple(
                            checked[i][j]
                            for j in range(size)
                            if j != column
                        )
                        for i in range(size)
                        if i != row
                    )
                )
                // det
            )
            for column in range(size)
        )
        for row in range(size)
    )


def _subtract(left: Matrix, right: Matrix) -> Matrix:
    return tuple(
        tuple(
            left[row][column] - right[row][column]
            for column in range(len(left))
        )
        for row in range(len(left))
    )


def radical_square_corner_budgets(
    cartan: Sequence[Sequence[int]],
    arrows: Sequence[Sequence[int]],
) -> Matrix:
    """Return the corner dimensions in ``J^2`` and higher.

    Cartan rows index terminal simples and columns projective sources.
    ``arrows[source][target]`` records the ordinary-quiver multiplicity.
    The returned matrix is target-by-source.
    """

    checked_cartan = _nonnegative_matrix("Cartan matrix", cartan)
    size = len(checked_cartan)
    checked_arrows = _nonnegative_matrix(
        "arrow matrix",
        arrows,
        size=size,
    )
    budgets = tuple(
        tuple(
            checked_cartan[target][source]
            - int(target == source)
            - checked_arrows[source][target]
            for source in range(size)
        )
        for target in range(size)
    )
    if any(value < 0 for row in budgets for value in row):
        raise ValueError(
            "Cartan entries cannot support the idempotent and arrow layers"
        )
    return budgets


def second_syzygy_composition_dimensions(
    cartan: Sequence[Sequence[int]],
    arrows: Sequence[Sequence[int]],
) -> Matrix:
    """Return composition dimensions of ``Omega^2`` of the left simples.

    Row ``s`` is the composition-dimension vector of ``Omega^2(S_s)``.
    """

    checked_cartan = _nonnegative_matrix("Cartan matrix", cartan)
    size = len(checked_cartan)
    checked_arrows = _nonnegative_matrix(
        "arrow matrix",
        arrows,
        size=size,
    )
    return tuple(
        tuple(
            int(simple == terminal)
            - checked_cartan[terminal][simple]
            + sum(
                checked_arrows[simple][middle]
                * checked_cartan[terminal][middle]
                for middle in range(size)
            )
            for terminal in range(size)
        )
        for simple in range(size)
    )


def _layer_product_upper(
    layers: LayerProfile,
    degree: int,
) -> Matrix:
    size = len(layers[0])
    upper = [[10**30] * size for _ in range(size)]
    for left_degree in range(1, degree):
        left = layers[left_degree - 1]
        right = layers[degree - left_degree - 1]
        for target in range(size):
            for source in range(size):
                bound = sum(
                    left[middle][source] * right[target][middle]
                    for middle in range(size)
                )
                upper[target][source] = min(
                    upper[target][source],
                    bound,
                )
    return tuple(tuple(row) for row in upper)


def _bounded_nonzero_matrices(bounds: Matrix):
    size = len(bounds)
    positions = tuple(itertools.product(range(size), repeat=2))
    ranges = tuple(
        range(bounds[target][source] + 1)
        for target, source in positions
    )
    for values in itertools.product(*ranges):
        if not any(values):
            continue
        matrix = [[0] * size for _ in range(size)]
        for (target, source), value in zip(
            positions,
            values,
            strict=True,
        ):
            matrix[target][source] = value
        yield tuple(tuple(row) for row in matrix)


def necessary_radical_layer_profiles(
    cartan: Sequence[Sequence[int]],
    arrows: Sequence[Sequence[int]],
) -> tuple[LayerProfile, ...]:
    """Enumerate every necessary target-by-source radical-layer profile.

    The enumeration exhausts the Cartan corner budgets after the arrow
    layer, forbids gaps, and imposes the dimension bound from every split
    of a product in the radical-graded algebra. Returned profiles are
    numerical necessary conditions, not realizability claims.
    """

    checked_cartan = _nonnegative_matrix("Cartan matrix", cartan)
    size = len(checked_cartan)
    checked_arrows = _nonnegative_matrix(
        "arrow matrix",
        arrows,
        size=size,
    )
    remaining = radical_square_corner_budgets(
        checked_cartan,
        checked_arrows,
    )
    degree_one = matrix_transpose(checked_arrows)
    profiles: list[LayerProfile] = []

    def visit(layers: LayerProfile, residual: Matrix) -> None:
        if not any(value for row in residual for value in row):
            if len(layers) >= 3:
                profiles.append(layers)
            return
        degree = len(layers) + 1
        upper = _layer_product_upper(layers, degree)
        bounds = tuple(
            tuple(
                min(residual[target][source], upper[target][source])
                for source in range(size)
            )
            for target in range(size)
        )
        for layer in _bounded_nonzero_matrices(bounds):
            visit((*layers, layer), _subtract(residual, layer))

    visit((degree_one,), remaining)
    return tuple(profiles)


def relation_capacity_matrix(
    arrows: Sequence[Sequence[int]],
    layers: Sequence[Sequence[Sequence[int]]],
) -> Matrix:
    """Upper-bound all minimal relations by first/last deletion.

    The result is indexed by relation source and target, hence by the two
    simple indices of ``Ext^2``.
    """

    checked_arrows = _nonnegative_matrix("arrow matrix", arrows)
    size = len(checked_arrows)
    checked_layers = _profile(layers, size=size)
    if checked_layers[0] != matrix_transpose(checked_arrows):
        raise ValueError("degree-one layer must be the arrow-matrix transpose")
    zero = tuple((0,) * size for _ in range(size))
    answer = [[0] * size for _ in range(size)]
    for degree in range(2, len(checked_layers) + 2):
        previous = checked_layers[degree - 2]
        current = (
            checked_layers[degree - 1]
            if degree <= len(checked_layers)
            else zero
        )
        for source in range(size):
            for target in range(size):
                first = sum(
                    checked_arrows[source][middle]
                    * previous[target][middle]
                    for middle in range(size)
                )
                last = sum(
                    previous[middle][source]
                    * checked_arrows[middle][target]
                    for middle in range(size)
                )
                capacity = min(first, last) - current[target][source]
                if capacity < 0:
                    raise ValueError(
                        "profile violates a first/last-deletion capacity"
                    )
                answer[source][target] += capacity
    return tuple(tuple(row) for row in answer)


def projective_loewy_lengths(
    layers: Sequence[Sequence[Sequence[int]]],
) -> tuple[int, ...]:
    """Return source-indexed projective Loewy lengths."""

    if not layers:
        raise ValueError("at least the degree-one layer is required")
    size = len(layers[0])
    checked = _profile(layers, size=size)
    return tuple(
        1
        + max(
            (
                degree
                for degree, layer in enumerate(checked, start=1)
                if any(layer[target][source] for target in range(size))
            ),
            default=0,
        )
        for source in range(size)
    )


@dataclass(frozen=True)
class GldimThreeSideScreen:
    """One module-side necessary screen for global dimension at most three."""

    status: GldimThreeSideStatus
    not_excluded: bool
    euler_matrix: Matrix
    second_syzygy_dimensions: Matrix
    relation_upper_bounds: Matrix
    betti_two_upper_bounds: Matrix
    betti_two_lower_bounds: Matrix
    betti_three_shifts: Matrix
    loewy_lengths: tuple[int, ...]
    maximal_loewy_vertices: tuple[int, ...]

    def to_dict(self) -> dict[str, object]:
        return {
            "status": self.status,
            "not_excluded": self.not_excluded,
            "euler_matrix": [list(row) for row in self.euler_matrix],
            "second_syzygy_dimensions": [
                list(row) for row in self.second_syzygy_dimensions
            ],
            "relation_upper_bounds": [
                list(row) for row in self.relation_upper_bounds
            ],
            "betti_two_upper_bounds": [
                list(row) for row in self.betti_two_upper_bounds
            ],
            "betti_two_lower_bounds": [
                list(row) for row in self.betti_two_lower_bounds
            ],
            "betti_three_shifts": [
                list(row) for row in self.betti_three_shifts
            ],
            "loewy_lengths": list(self.loewy_lengths),
            "maximal_loewy_vertices": list(
                self.maximal_loewy_vertices
            ),
        }


def gldim_three_side_screen(
    cartan: Sequence[Sequence[int]],
    arrows: Sequence[Sequence[int]],
    layers: Sequence[Sequence[Sequence[int]]],
) -> GldimThreeSideScreen:
    """Apply Euler, relation-capacity, and terminal-Loewy constraints."""

    checked_cartan = _nonnegative_matrix("Cartan matrix", cartan)
    size = len(checked_cartan)
    checked_arrows = _nonnegative_matrix(
        "arrow matrix",
        arrows,
        size=size,
    )
    checked_layers = _profile(layers, size=size)
    euler = inverse_transpose_unimodular(checked_cartan)
    omega_two = second_syzygy_composition_dimensions(
        checked_cartan,
        checked_arrows,
    )
    if any(value < 0 for row in omega_two for value in row):
        raise ValueError("second-syzygy composition dimensions are negative")
    relation_upper = relation_capacity_matrix(
        checked_arrows,
        checked_layers,
    )
    upper = tuple(
        tuple(
            min(omega_two[row][column], relation_upper[row][column])
            for column in range(size)
        )
        for row in range(size)
    )
    shifts = tuple(
        tuple(
            int(row == column)
            - checked_arrows[row][column]
            - euler[row][column]
            for column in range(size)
        )
        for row in range(size)
    )
    lower = tuple(
        tuple(max(0, -shifts[row][column]) for column in range(size))
        for row in range(size)
    )
    lengths = projective_loewy_lengths(checked_layers)
    maximum = max(lengths)
    maximum_vertices = tuple(
        vertex
        for vertex, length in enumerate(lengths)
        if length == maximum
    )

    status: GldimThreeSideStatus = "not_excluded"
    if any(
        lower[row][column] > upper[row][column]
        for row in range(size)
        for column in range(size)
    ):
        status = "betti_capacity"
    elif any(
        shifts[row][column] > 0
        or -shifts[row][column] > upper[row][column]
        for column in maximum_vertices
        for row in range(size)
    ):
        status = "maximal_loewy"
    elif not any(
        upper[row][column] + shifts[row][column] > 0
        for row in range(size)
        for column in range(size)
        if column not in maximum_vertices
    ):
        status = "no_third_betti"

    return GldimThreeSideScreen(
        status=status,
        not_excluded=status == "not_excluded",
        euler_matrix=euler,
        second_syzygy_dimensions=omega_two,
        relation_upper_bounds=relation_upper,
        betti_two_upper_bounds=upper,
        betti_two_lower_bounds=lower,
        betti_three_shifts=shifts,
        loewy_lengths=lengths,
        maximal_loewy_vertices=maximum_vertices,
    )


@dataclass(frozen=True)
class GldimThreeProfileScreen:
    """Two-sided necessary screen for global dimension at most three."""

    left: GldimThreeSideScreen
    right: GldimThreeSideScreen | None
    status: str
    not_excluded: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "left": self.left.to_dict(),
            "right": None if self.right is None else self.right.to_dict(),
            "status": self.status,
            "not_excluded": self.not_excluded,
        }


def gldim_three_profile_screen(
    cartan: Sequence[Sequence[int]],
    arrows: Sequence[Sequence[int]],
    layers: Sequence[Sequence[Sequence[int]]],
) -> GldimThreeProfileScreen:
    """Apply the rank-generic screen to the algebra and its opposite."""

    left = gldim_three_side_screen(cartan, arrows, layers)
    if not left.not_excluded:
        return GldimThreeProfileScreen(
            left=left,
            right=None,
            status=f"left_{left.status}",
            not_excluded=False,
        )
    right = gldim_three_side_screen(
        matrix_transpose(cartan),
        matrix_transpose(arrows),
        tuple(matrix_transpose(layer) for layer in layers),
    )
    return GldimThreeProfileScreen(
        left=left,
        right=right,
        status=(
            "not_excluded"
            if right.not_excluded
            else f"right_{right.status}"
        ),
        not_excluded=right.not_excluded,
    )


def _radical_power_composition_matrix(
    layers: LayerProfile,
    power: int,
) -> Matrix:
    """Return composition multiplicities in ``J^power P_source``."""

    if power < 1:
        raise ValueError("radical power must be positive")
    size = len(layers[0])
    return tuple(
        tuple(
            sum(
                layer[target][source]
                for layer in layers[power - 1 :]
            )
            for source in range(size)
        )
        for target in range(size)
    )


@dataclass(frozen=True)
class GldimThreeTerminalSimpleScreen:
    """Depth-one terminal-tail test for one simple resolution."""

    simple_index: int
    betti_two_lower_bounds: tuple[int, ...]
    betti_two_upper_bounds: tuple[int, ...]
    betti_three_shifts: tuple[int, ...]
    candidate_count: int
    extremal_betti_two: tuple[int, ...]
    extremal_betti_three: tuple[int, ...]
    composition_slacks: tuple[int, ...]
    failed_composition_indices: tuple[int, ...]

    @property
    def not_excluded(self) -> bool:
        return not self.failed_composition_indices

    def to_dict(self) -> dict[str, object]:
        return {
            "simple_index": self.simple_index,
            "betti_two_lower_bounds": list(
                self.betti_two_lower_bounds
            ),
            "betti_two_upper_bounds": list(
                self.betti_two_upper_bounds
            ),
            "betti_three_shifts": list(self.betti_three_shifts),
            "candidate_count": self.candidate_count,
            "extremal_betti_two": list(self.extremal_betti_two),
            "extremal_betti_three": list(self.extremal_betti_three),
            "composition_slacks": list(self.composition_slacks),
            "failed_composition_indices": list(
                self.failed_composition_indices
            ),
            "not_excluded": self.not_excluded,
        }


@dataclass(frozen=True)
class GldimThreeTerminalTailSideScreen:
    """One-sided terminal-tail refinement of the global-dimension-three screen."""

    status: GldimThreeTerminalTailStatus
    not_excluded: bool
    base_screen: GldimThreeSideScreen
    radical_one_composition_matrix: Matrix
    radical_two_composition_matrix: Matrix
    simple_screens: tuple[GldimThreeTerminalSimpleScreen, ...]
    failed_simple_indices: tuple[int, ...]

    def to_dict(self) -> dict[str, object]:
        return {
            "status": self.status,
            "not_excluded": self.not_excluded,
            "base_screen": self.base_screen.to_dict(),
            "radical_one_composition_matrix": [
                list(row) for row in self.radical_one_composition_matrix
            ],
            "radical_two_composition_matrix": [
                list(row) for row in self.radical_two_composition_matrix
            ],
            "simple_screens": [
                screen.to_dict() for screen in self.simple_screens
            ],
            "failed_simple_indices": list(self.failed_simple_indices),
        }


def gldim_three_terminal_tail_side_screen(
    cartan: Sequence[Sequence[int]],
    arrows: Sequence[Sequence[int]],
    layers: Sequence[Sequence[Sequence[int]]],
) -> GldimThreeTerminalTailSideScreen:
    """Refine the one-sided screen using ``J Q_3 -> J^2 Q_2``.

    If a simple has projective Betti rows ``b_2`` and
    ``b_3=b_2+I-R-C^(-T)``, global dimension at most three makes the
    terminal minimal differential an injection ``Q_3 -> J Q_2``.
    Its restriction injects ``J Q_3`` into ``J^2 Q_2``.  This function
    compares composition multiplicities in those two radical tails.

    If ``x`` is the second Betti row, the slack in a simple coordinate is
    ``[J^2 Q_2]-[J Q_3]``.  Increasing ``x_v`` decreases that slack by the
    nonnegative multiplicity of the simple in ``JP_v/J^2P_v``.  Hence the
    entrywise lower-bound vector simultaneously maximizes every slack, and
    one extremal test decides whether the entire existing Betti box fails.
    """

    checked_cartan = _nonnegative_matrix("Cartan matrix", cartan)
    size = len(checked_cartan)
    checked_arrows = _nonnegative_matrix(
        "arrow matrix",
        arrows,
        size=size,
    )
    checked_layers = _profile(layers, size=size)
    base = gldim_three_side_screen(
        checked_cartan,
        checked_arrows,
        checked_layers,
    )
    radical_one = _radical_power_composition_matrix(
        checked_layers,
        1,
    )
    radical_two = _radical_power_composition_matrix(
        checked_layers,
        2,
    )
    expected_radical_one = tuple(
        tuple(
            checked_cartan[target][source] - int(target == source)
            for source in range(size)
        )
        for target in range(size)
    )
    if radical_one != expected_radical_one:
        raise ValueError(
            "radical layers do not exhaust the Cartan radical"
        )
    if not base.not_excluded:
        return GldimThreeTerminalTailSideScreen(
            status="base_excluded",
            not_excluded=False,
            base_screen=base,
            radical_one_composition_matrix=radical_one,
            radical_two_composition_matrix=radical_two,
            simple_screens=(),
            failed_simple_indices=(),
        )

    simple_screens: list[GldimThreeTerminalSimpleScreen] = []
    for simple in range(size):
        lower = base.betti_two_lower_bounds[simple]
        upper = base.betti_two_upper_bounds[simple]
        shifts = base.betti_three_shifts[simple]
        candidate_count = 1
        for vertex in range(size):
            candidate_count *= upper[vertex] - lower[vertex] + 1
        betti_three = tuple(
            lower[vertex] + shifts[vertex]
            for vertex in range(size)
        )
        if any(value < 0 for value in betti_three):
            raise AssertionError(
                "Betti lower bounds did not ensure nonnegative "
                "third Betti numbers"
            )
        slacks = tuple(
            (
                sum(
                    lower[vertex] * radical_two[target][vertex]
                    for vertex in range(size)
                )
                - sum(
                    betti_three[vertex] * radical_one[target][vertex]
                    for vertex in range(size)
                )
            )
            for target in range(size)
        )
        failed_compositions = tuple(
            target for target, slack in enumerate(slacks) if slack < 0
        )
        simple_screens.append(
            GldimThreeTerminalSimpleScreen(
                simple_index=simple,
                betti_two_lower_bounds=lower,
                betti_two_upper_bounds=upper,
                betti_three_shifts=shifts,
                candidate_count=candidate_count,
                extremal_betti_two=lower,
                extremal_betti_three=betti_three,
                composition_slacks=slacks,
                failed_composition_indices=failed_compositions,
            )
        )

    failed = tuple(
        screen.simple_index
        for screen in simple_screens
        if not screen.not_excluded
    )
    status: GldimThreeTerminalTailStatus = (
        "terminal_tail" if failed else "not_excluded"
    )
    return GldimThreeTerminalTailSideScreen(
        status=status,
        not_excluded=not failed,
        base_screen=base,
        radical_one_composition_matrix=radical_one,
        radical_two_composition_matrix=radical_two,
        simple_screens=tuple(simple_screens),
        failed_simple_indices=failed,
    )


@dataclass(frozen=True)
class GldimThreeTerminalTailProfileScreen:
    """Two-sided depth-one terminal-tail screen."""

    left: GldimThreeTerminalTailSideScreen
    right: GldimThreeTerminalTailSideScreen | None
    status: str
    not_excluded: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "left": self.left.to_dict(),
            "right": None if self.right is None else self.right.to_dict(),
            "status": self.status,
            "not_excluded": self.not_excluded,
        }


def gldim_three_terminal_tail_profile_screen(
    cartan: Sequence[Sequence[int]],
    arrows: Sequence[Sequence[int]],
    layers: Sequence[Sequence[Sequence[int]]],
) -> GldimThreeTerminalTailProfileScreen:
    """Apply the depth-one terminal-tail refinement on both module sides."""

    left = gldim_three_terminal_tail_side_screen(
        cartan,
        arrows,
        layers,
    )
    if not left.not_excluded:
        return GldimThreeTerminalTailProfileScreen(
            left=left,
            right=None,
            status=f"left_{left.status}",
            not_excluded=False,
        )
    right = gldim_three_terminal_tail_side_screen(
        matrix_transpose(cartan),
        matrix_transpose(arrows),
        tuple(matrix_transpose(layer) for layer in layers),
    )
    return GldimThreeTerminalTailProfileScreen(
        left=left,
        right=right,
        status=(
            "not_excluded"
            if right.not_excluded
            else f"right_{right.status}"
        ),
        not_excluded=right.not_excluded,
    )


@dataclass(frozen=True)
class GldimThreeTerminalRelayWitness:
    """One failed Peirce-coordinate inequality in a radical tail."""

    relay: Literal["q3_into_q2", "q2_into_q1"]
    radical_power: int
    target_simple: int
    slack: int

    def to_dict(self) -> dict[str, object]:
        return {
            "relay": self.relay,
            "radical_power": self.radical_power,
            "target_simple": self.target_simple,
            "slack": self.slack,
        }


@dataclass(frozen=True)
class GldimThreePairRelaySimpleScreen:
    """Pair-level terminal feasibility test for one simple."""

    simple_index: int
    betti_two_lower_bounds: tuple[int, ...]
    betti_two_upper_bounds: tuple[int, ...]
    lower_betti_three: tuple[int, ...]
    tested_unit_vertices: tuple[int, ...]
    passing_unit_vertices: tuple[int, ...]
    witness: GldimThreeTerminalRelayWitness | None
    status: GldimThreePairRelaySimpleStatus
    not_excluded: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "simple_index": self.simple_index,
            "betti_two_lower_bounds": list(self.betti_two_lower_bounds),
            "betti_two_upper_bounds": list(self.betti_two_upper_bounds),
            "lower_betti_three": list(self.lower_betti_three),
            "tested_unit_vertices": list(self.tested_unit_vertices),
            "passing_unit_vertices": list(self.passing_unit_vertices),
            "witness": None if self.witness is None else self.witness.to_dict(),
            "status": self.status,
            "not_excluded": self.not_excluded,
        }


@dataclass(frozen=True)
class GldimThreePairRelaySideScreen:
    """One-sided pair-level ``p=0,1`` terminal-relay screen."""

    status: GldimThreePairRelaySideStatus
    not_excluded: bool
    euler_matrix: Matrix
    second_syzygy_dimensions: Matrix
    radical_tails: tuple[Matrix, Matrix, Matrix]
    simple_screens: tuple[GldimThreePairRelaySimpleScreen, ...]
    failed_simple_indices: tuple[int, ...]

    def to_dict(self) -> dict[str, object]:
        return {
            "status": self.status,
            "not_excluded": self.not_excluded,
            "euler_matrix": [list(row) for row in self.euler_matrix],
            "second_syzygy_dimensions": [
                list(row) for row in self.second_syzygy_dimensions
            ],
            "radical_tails": [
                [list(row) for row in tail] for tail in self.radical_tails
            ],
            "simple_screens": [
                screen.to_dict() for screen in self.simple_screens
            ],
            "failed_simple_indices": list(self.failed_simple_indices),
        }


@dataclass(frozen=True)
class GldimThreePairRelayProfileScreen:
    """Two-sided pair-level ``p=0,1`` terminal-relay screen."""

    left: GldimThreePairRelaySideScreen
    right: GldimThreePairRelaySideScreen | None
    status: str
    not_excluded: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "left": self.left.to_dict(),
            "right": None if self.right is None else self.right.to_dict(),
            "status": self.status,
            "not_excluded": self.not_excluded,
        }


@dataclass(frozen=True)
class GldimThreeTerminalRelaySimpleScreen:
    """All-depth terminal-relay feasibility test for one simple."""

    simple_index: int
    lower_betti_two: tuple[int, ...]
    lower_betti_three: tuple[int, ...]
    tested_unit_vertices: tuple[int, ...]
    passing_unit_vertices: tuple[int, ...]
    selected_betti_two: tuple[int, ...] | None
    selected_betti_three: tuple[int, ...] | None
    witness: GldimThreeTerminalRelayWitness | None
    status: GldimThreeTerminalRelaySimpleStatus
    not_excluded: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "simple_index": self.simple_index,
            "lower_betti_two": list(self.lower_betti_two),
            "lower_betti_three": list(self.lower_betti_three),
            "tested_unit_vertices": list(self.tested_unit_vertices),
            "passing_unit_vertices": list(self.passing_unit_vertices),
            "selected_betti_two": (
                None
                if self.selected_betti_two is None
                else list(self.selected_betti_two)
            ),
            "selected_betti_three": (
                None
                if self.selected_betti_three is None
                else list(self.selected_betti_three)
            ),
            "witness": None if self.witness is None else self.witness.to_dict(),
            "status": self.status,
            "not_excluded": self.not_excluded,
        }


@dataclass(frozen=True)
class GldimThreeTerminalRelaySideScreen:
    """One-sided all-depth terminal-relay screen."""

    status: GldimThreeTerminalRelaySideStatus
    not_excluded: bool
    base_screen: GldimThreeSideScreen
    simple_screens: tuple[GldimThreeTerminalRelaySimpleScreen, ...]
    failed_simple_indices: tuple[int, ...]

    def to_dict(self) -> dict[str, object]:
        return {
            "status": self.status,
            "not_excluded": self.not_excluded,
            "base_screen": self.base_screen.to_dict(),
            "simple_screens": [
                screen.to_dict() for screen in self.simple_screens
            ],
            "failed_simple_indices": list(self.failed_simple_indices),
        }


def _all_radical_power_composition_matrices(
    cartan: Matrix,
    layers: LayerProfile,
) -> tuple[Matrix, ...]:
    """Return ``T_p(t,v)=[J^pP_v:S_t]`` through the zero tail."""

    size = len(cartan)
    zero = tuple((0,) * size for _ in range(size))
    return (
        cartan,
        *(
            _radical_power_composition_matrix(layers, power)
            for power in range(1, len(layers) + 1)
        ),
        zero,
    )


def _first_terminal_relay_failure(
    *,
    relay: Literal["q3_into_q2", "q2_into_q1"],
    domain_betti: tuple[int, ...],
    target_betti: tuple[int, ...],
    tails: tuple[Matrix, ...],
) -> GldimThreeTerminalRelayWitness | None:
    """Find the first failure of ``J^pQ -> J^(p+1)Q'``."""

    size = len(domain_betti)
    for power in range(len(tails) - 1):
        for target in range(size):
            slack = sum(
                target_betti[vertex] * tails[power + 1][target][vertex]
                - domain_betti[vertex] * tails[power][target][vertex]
                for vertex in range(size)
            )
            if slack < 0:
                return GldimThreeTerminalRelayWitness(
                    relay=relay,
                    radical_power=power,
                    target_simple=target,
                    slack=slack,
                )
    return None


def _gldim_three_pair_relay_simple_screen(
    *,
    simple: int,
    arrows: Matrix,
    euler: Matrix,
    omega_two: Matrix,
    tails: tuple[Matrix, Matrix, Matrix],
) -> GldimThreePairRelaySimpleScreen:
    size = len(arrows)
    shifts = tuple(
        int(simple == vertex)
        - arrows[simple][vertex]
        - euler[simple][vertex]
        for vertex in range(size)
    )
    lower = tuple(max(0, -shift) for shift in shifts)
    upper = omega_two[simple]
    lower_betti_three = tuple(
        value + shift
        for value, shift in zip(lower, shifts, strict=True)
    )
    if any(value < 0 for value in lower_betti_three):
        raise AssertionError(
            "Betti lower bounds did not ensure nonnegative "
            "third Betti numbers"
        )
    if any(
        low > high for low, high in zip(lower, upper, strict=True)
    ):
        return GldimThreePairRelaySimpleScreen(
            simple_index=simple,
            betti_two_lower_bounds=lower,
            betti_two_upper_bounds=upper,
            lower_betti_three=lower_betti_three,
            tested_unit_vertices=(),
            passing_unit_vertices=(),
            witness=None,
            status="betti_capacity",
            not_excluded=False,
        )

    lower_failure = _first_terminal_relay_failure(
        relay="q3_into_q2",
        domain_betti=lower_betti_three,
        target_betti=lower,
        tails=tails,
    )
    if lower_failure is not None:
        return GldimThreePairRelaySimpleScreen(
            simple_index=simple,
            betti_two_lower_bounds=lower,
            betti_two_upper_bounds=upper,
            lower_betti_three=lower_betti_three,
            tested_unit_vertices=(),
            passing_unit_vertices=(),
            witness=lower_failure,
            status="terminal_p01",
            not_excluded=False,
        )
    if any(lower_betti_three):
        return GldimThreePairRelaySimpleScreen(
            simple_index=simple,
            betti_two_lower_bounds=lower,
            betti_two_upper_bounds=upper,
            lower_betti_three=lower_betti_three,
            tested_unit_vertices=(),
            passing_unit_vertices=(),
            witness=None,
            status="not_excluded",
            not_excluded=True,
        )

    tested_units = []
    passing_units = []
    for vertex in range(size):
        if lower[vertex] == upper[vertex]:
            continue
        tested_units.append(vertex)
        betti_two = tuple(
            value + int(index == vertex)
            for index, value in enumerate(lower)
        )
        betti_three = tuple(
            value + shift
            for value, shift in zip(betti_two, shifts, strict=True)
        )
        if (
            _first_terminal_relay_failure(
                relay="q3_into_q2",
                domain_betti=betti_three,
                target_betti=betti_two,
                tails=tails,
            )
            is None
        ):
            passing_units.append(vertex)
    if passing_units:
        return GldimThreePairRelaySimpleScreen(
            simple_index=simple,
            betti_two_lower_bounds=lower,
            betti_two_upper_bounds=upper,
            lower_betti_three=lower_betti_three,
            tested_unit_vertices=tuple(tested_units),
            passing_unit_vertices=tuple(passing_units),
            witness=None,
            status="not_excluded",
            not_excluded=True,
        )

    q2_failure = _first_terminal_relay_failure(
        relay="q2_into_q1",
        domain_betti=lower,
        target_betti=arrows[simple],
        tails=tails,
    )
    return GldimThreePairRelaySimpleScreen(
        simple_index=simple,
        betti_two_lower_bounds=lower,
        betti_two_upper_bounds=upper,
        lower_betti_three=lower_betti_three,
        tested_unit_vertices=tuple(tested_units),
        passing_unit_vertices=(),
        witness=q2_failure,
        status=(
            "q2_relay_p01"
            if q2_failure is not None
            else "not_excluded"
        ),
        not_excluded=q2_failure is None,
    )


def gldim_three_pair_relay_side_screen(
    cartan: Sequence[Sequence[int]],
    arrows: Sequence[Sequence[int]],
) -> GldimThreePairRelaySideScreen:
    """Apply the profile-independent ``p=0,1`` terminal relay.

    Pair data determine

    ``T_0=C``, ``T_1=C-I``, and ``T_2=C-I-R^T``.

    The coarse upper bound for the second Betti row is the composition
    vector of ``Omega^2``. The terminal slacks are coordinatewise
    nonincreasing in that row, so the lower vector, its allowed unit
    increments when the third Betti row vanishes, and the ensuing
    ``Q_2 -> JQ_1`` relay give a necessary profile-independent screen.
    Passing this screen asserts neither profile realizability nor finite
    global dimension.
    """

    checked_cartan = _nonnegative_matrix("Cartan matrix", cartan)
    size = len(checked_cartan)
    checked_arrows = _nonnegative_matrix(
        "arrow matrix",
        arrows,
        size=size,
    )
    euler = inverse_transpose_unimodular(checked_cartan)
    omega_two = second_syzygy_composition_dimensions(
        checked_cartan,
        checked_arrows,
    )
    if any(value < 0 for row in omega_two for value in row):
        raise ValueError("second-syzygy composition dimensions are negative")
    radical_one = tuple(
        tuple(
            checked_cartan[target][source] - int(target == source)
            for source in range(size)
        )
        for target in range(size)
    )
    tails = (
        checked_cartan,
        radical_one,
        radical_square_corner_budgets(
            checked_cartan,
            checked_arrows,
        ),
    )
    simple_screens = tuple(
        _gldim_three_pair_relay_simple_screen(
            simple=simple,
            arrows=checked_arrows,
            euler=euler,
            omega_two=omega_two,
            tails=tails,
        )
        for simple in range(size)
    )
    failed = tuple(
        screen.simple_index
        for screen in simple_screens
        if not screen.not_excluded
    )
    status: GldimThreePairRelaySideStatus = "not_excluded"
    for route in ("betti_capacity", "terminal_p01", "q2_relay_p01"):
        if any(screen.status == route for screen in simple_screens):
            status = route
            break
    return GldimThreePairRelaySideScreen(
        status=status,
        not_excluded=not failed,
        euler_matrix=euler,
        second_syzygy_dimensions=omega_two,
        radical_tails=tails,
        simple_screens=simple_screens,
        failed_simple_indices=failed,
    )


def gldim_three_pair_relay_profile_screen(
    cartan: Sequence[Sequence[int]],
    arrows: Sequence[Sequence[int]],
) -> GldimThreePairRelayProfileScreen:
    """Apply the pair-level terminal relay to the algebra and its opposite."""

    left = gldim_three_pair_relay_side_screen(cartan, arrows)
    if not left.not_excluded:
        return GldimThreePairRelayProfileScreen(
            left=left,
            right=None,
            status=f"left_{left.status}",
            not_excluded=False,
        )
    right = gldim_three_pair_relay_side_screen(
        matrix_transpose(cartan),
        matrix_transpose(arrows),
    )
    return GldimThreePairRelayProfileScreen(
        left=left,
        right=right,
        status=(
            "not_excluded"
            if right.not_excluded
            else f"right_{right.status}"
        ),
        not_excluded=right.not_excluded,
    )


def _gldim_three_terminal_relay_simple_screen(
    *,
    simple: int,
    base: GldimThreeSideScreen,
    arrows: Matrix,
    tails: tuple[Matrix, ...],
) -> GldimThreeTerminalRelaySimpleScreen:
    lower = base.betti_two_lower_bounds[simple]
    upper = base.betti_two_upper_bounds[simple]
    shifts = base.betti_three_shifts[simple]
    lower_betti_three = tuple(
        value + shift
        for value, shift in zip(lower, shifts, strict=True)
    )
    if any(value < 0 for value in lower_betti_three):
        raise AssertionError(
            "Betti lower bounds did not ensure nonnegative "
            "third Betti numbers"
        )

    lower_failure = _first_terminal_relay_failure(
        relay="q3_into_q2",
        domain_betti=lower_betti_three,
        target_betti=lower,
        tails=tails,
    )
    if lower_failure is not None:
        return GldimThreeTerminalRelaySimpleScreen(
            simple_index=simple,
            lower_betti_two=lower,
            lower_betti_three=lower_betti_three,
            tested_unit_vertices=(),
            passing_unit_vertices=(),
            selected_betti_two=None,
            selected_betti_three=None,
            witness=lower_failure,
            status="terminal_all_depth",
            not_excluded=False,
        )

    if any(lower_betti_three):
        return GldimThreeTerminalRelaySimpleScreen(
            simple_index=simple,
            lower_betti_two=lower,
            lower_betti_three=lower_betti_three,
            tested_unit_vertices=(),
            passing_unit_vertices=(),
            selected_betti_two=lower,
            selected_betti_three=lower_betti_three,
            witness=None,
            status="not_excluded",
            not_excluded=True,
        )

    tested_units = []
    passing_units = []
    for vertex in range(len(lower)):
        if lower[vertex] == upper[vertex]:
            continue
        tested_units.append(vertex)
        betti_two = tuple(
            value + int(index == vertex)
            for index, value in enumerate(lower)
        )
        betti_three = tuple(
            value + shift
            for value, shift in zip(betti_two, shifts, strict=True)
        )
        failure = _first_terminal_relay_failure(
            relay="q3_into_q2",
            domain_betti=betti_three,
            target_betti=betti_two,
            tails=tails,
        )
        if failure is None:
            passing_units.append(vertex)
    if passing_units:
        selected_vertex = passing_units[0]
        selected_betti_two = tuple(
            value + int(index == selected_vertex)
            for index, value in enumerate(lower)
        )
        selected_betti_three = tuple(
            value + shift
            for value, shift in zip(
                selected_betti_two,
                shifts,
                strict=True,
            )
        )
        return GldimThreeTerminalRelaySimpleScreen(
            simple_index=simple,
            lower_betti_two=lower,
            lower_betti_three=lower_betti_three,
            tested_unit_vertices=tuple(tested_units),
            passing_unit_vertices=tuple(passing_units),
            selected_betti_two=selected_betti_two,
            selected_betti_three=selected_betti_three,
            witness=None,
            status="not_excluded",
            not_excluded=True,
        )

    q2_failure = _first_terminal_relay_failure(
        relay="q2_into_q1",
        domain_betti=lower,
        target_betti=arrows[simple],
        tails=tails,
    )
    return GldimThreeTerminalRelaySimpleScreen(
        simple_index=simple,
        lower_betti_two=lower,
        lower_betti_three=lower_betti_three,
        tested_unit_vertices=tuple(tested_units),
        passing_unit_vertices=(),
        selected_betti_two=None if q2_failure is not None else lower,
        selected_betti_three=(
            None if q2_failure is not None else lower_betti_three
        ),
        witness=q2_failure,
        status=(
            "q2_peirce_injection"
            if q2_failure is not None
            else "not_excluded"
        ),
        not_excluded=q2_failure is None,
    )


def gldim_three_terminal_relay_side_screen(
    cartan: Sequence[Sequence[int]],
    arrows: Sequence[Sequence[int]],
    layers: Sequence[Sequence[Sequence[int]]],
) -> GldimThreeTerminalRelaySideScreen:
    """Apply every terminal-tail inequality and the zero-``Q_3`` relay.

    For a length-three minimal resolution, injectivity and minimality give

    ``J^p Q_3 -> J^(p+1) Q_2``

    for every radical power ``p``.  If ``Q_3=0``, exactness also gives

    ``J^p Q_2 -> J^(p+1) Q_1``.

    The first family is coordinatewise monotone decreasing in ``b_2``.
    Therefore its exact feasibility over the existing Betti box is decided
    by the lower vector and, only when its ``b_3`` vanishes, the allowed
    one-coordinate increments.  If no increment passes, the lower vector is
    the sole remaining candidate and the second family decides it.
    """

    checked_cartan = _nonnegative_matrix("Cartan matrix", cartan)
    size = len(checked_cartan)
    checked_arrows = _nonnegative_matrix(
        "arrow matrix",
        arrows,
        size=size,
    )
    checked_layers = _profile(layers, size=size)
    base = gldim_three_side_screen(
        checked_cartan,
        checked_arrows,
        checked_layers,
    )
    radical_one = _radical_power_composition_matrix(checked_layers, 1)
    expected_radical_one = tuple(
        tuple(
            checked_cartan[target][source] - int(target == source)
            for source in range(size)
        )
        for target in range(size)
    )
    if radical_one != expected_radical_one:
        raise ValueError(
            "radical layers do not exhaust the Cartan radical"
        )
    if not base.not_excluded:
        return GldimThreeTerminalRelaySideScreen(
            status="base_excluded",
            not_excluded=False,
            base_screen=base,
            simple_screens=(),
            failed_simple_indices=(),
        )

    tails = _all_radical_power_composition_matrices(
        checked_cartan,
        checked_layers,
    )
    simple_screens = tuple(
        _gldim_three_terminal_relay_simple_screen(
            simple=simple,
            base=base,
            arrows=checked_arrows,
            tails=tails,
        )
        for simple in range(size)
    )
    failed = tuple(
        screen.simple_index
        for screen in simple_screens
        if not screen.not_excluded
    )
    if any(
        screen.status == "terminal_all_depth"
        for screen in simple_screens
    ):
        status: GldimThreeTerminalRelaySideStatus = "terminal_all_depth"
    elif failed:
        status = "q2_peirce_injection"
    else:
        status = "not_excluded"
    return GldimThreeTerminalRelaySideScreen(
        status=status,
        not_excluded=not failed,
        base_screen=base,
        simple_screens=simple_screens,
        failed_simple_indices=failed,
    )


@dataclass(frozen=True)
class GldimThreeTerminalRelayProfileScreen:
    """Two-sided all-depth terminal-relay screen."""

    left: GldimThreeTerminalRelaySideScreen
    right: GldimThreeTerminalRelaySideScreen | None
    status: str
    not_excluded: bool

    def to_dict(self) -> dict[str, object]:
        return {
            "left": self.left.to_dict(),
            "right": None if self.right is None else self.right.to_dict(),
            "status": self.status,
            "not_excluded": self.not_excluded,
        }


def gldim_three_terminal_relay_profile_screen(
    cartan: Sequence[Sequence[int]],
    arrows: Sequence[Sequence[int]],
    layers: Sequence[Sequence[Sequence[int]]],
) -> GldimThreeTerminalRelayProfileScreen:
    """Apply the all-depth terminal relay on the algebra and its opposite."""

    left = gldim_three_terminal_relay_side_screen(
        cartan,
        arrows,
        layers,
    )
    if not left.not_excluded:
        return GldimThreeTerminalRelayProfileScreen(
            left=left,
            right=None,
            status=f"left_{left.status}",
            not_excluded=False,
        )
    right = gldim_three_terminal_relay_side_screen(
        matrix_transpose(cartan),
        matrix_transpose(arrows),
        tuple(matrix_transpose(layer) for layer in layers),
    )
    return GldimThreeTerminalRelayProfileScreen(
        left=left,
        right=right,
        status=(
            "not_excluded"
            if right.not_excluded
            else f"right_{right.status}"
        ),
        not_excluded=right.not_excluded,
    )
