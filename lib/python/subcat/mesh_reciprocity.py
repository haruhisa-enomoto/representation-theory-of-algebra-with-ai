"""Exact integer-matrix utilities for OP mesh-reciprocity experiments."""

from __future__ import annotations

from collections import Counter
from collections import defaultdict
from fractions import Fraction


def inverse_exact(matrix: list[list[int | Fraction]]):
    """Return the exact inverse, or ``None`` when ``matrix`` is singular."""
    n = len(matrix)
    if not n:
        return []
    work = [
        [Fraction(value) for value in row]
        + [Fraction(i == j) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for column in range(n):
        pivot = next(
            (row for row in range(column, n) if work[row][column]), None
        )
        if pivot is None:
            return None
        work[column], work[pivot] = work[pivot], work[column]
        value = work[column][column]
        work[column] = [entry / value for entry in work[column]]
        for row in range(n):
            if row == column or not work[row][column]:
                continue
            value = work[row][column]
            work[row] = [
                entry - value * pivot_entry
                for entry, pivot_entry in zip(work[row], work[column])
            ]
    return [row[n:] for row in work]


def determinant_bareiss(matrix: list[list[int]]) -> int:
    """Compute an integer determinant by fraction-free elimination."""
    n = len(matrix)
    if not n:
        return 1
    if n == 1:
        return matrix[0][0]
    work = [row[:] for row in matrix]
    sign = 1
    previous = 1
    for column in range(n - 1):
        pivot = next(
            (row for row in range(column, n) if work[row][column]), None
        )
        if pivot is None:
            return 0
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            sign = -sign
        pivot_value = work[column][column]
        for row in range(column + 1, n):
            row_value = work[row][column]
            for target in range(column + 1, n):
                work[row][target] = (
                    work[row][target] * pivot_value
                    - row_value * work[column][target]
                ) // previous
            work[row][column] = 0
        previous = pivot_value
    return sign * work[n - 1][n - 1]


def unvalued_mesh_matrix(tq: dict) -> list[list[int]]:
    """Build ``K=H^{-1}`` from a legacy unvalued translation quiver."""
    n = tq["n"]
    matrix = [[int(row == column) for column in range(n)] for row in range(n)]
    tau = {int(vertex): int(image) for vertex, image in tq["tau"].items()}
    for target in range(n):
        if target in tau:
            matrix[tau[target]][target] += 1
    for source, target in tq["arrows"]:
        matrix[source][target] -= 1
    return matrix


def valued_translation_data(tq: dict):
    """Normalize legacy or valued translation-quiver data."""
    n = tq["n"]
    weights = list(tq.get("vertex_weights", [1] * n))
    if "valued_arrows" in tq:
        arrows = [tuple(row) for row in tq["valued_arrows"]]
    else:
        arrows = [tuple(row) + (1, 1) for row in tq.get("arrows", [])]
    tau = {int(vertex): int(image) for vertex, image in tq["tau"].items()}
    return n, weights, arrows, tau


def validate_valued_translation_quiver(tq: dict):
    """Validate the finite valued translation-quiver incidence axioms."""
    try:
        n, weights, arrows, tau = valued_translation_data(tq)
    except (AttributeError, KeyError, TypeError, ValueError) as error:
        return False, f"malformed valued data: {error}"
    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        return False, "vertex set must be finite and nonempty"
    vertices = set(range(n))
    if len(weights) != n or any(
        not isinstance(value, int) or isinstance(value, bool) or value <= 0
        for value in weights
    ):
        return False, "vertex weights must be positive integers"
    if any(
        vertex not in vertices or image not in vertices
        for vertex, image in tau.items()
    ):
        return False, "tau has a vertex outside 0..n-1"
    if len(set(tau.values())) != len(tau):
        return False, "tau is not injective"
    by_pair = {}
    for row in arrows:
        if len(row) != 4:
            return False, f"valued arrow must have four entries: {row}"
        source, target, d, dprime = row
        if any(
            not isinstance(value, int) or isinstance(value, bool)
            for value in (source, target)
        ):
            return False, f"arrow endpoints must be integer vertices: {row}"
        if source not in vertices or target not in vertices:
            return False, f"arrow outside 0..n-1: {row}"
        if (source, target) in by_pair:
            return False, f"multiple arrows at {source}->{target}"
        if any(
            not isinstance(value, int) or isinstance(value, bool) or value <= 0
            for value in (d, dprime)
        ):
            return False, f"invalid valuation at {source}->{target}"
        if weights[source] * dprime != d * weights[target]:
            return False, f"symmetrizer fails at {source}->{target}"
        by_pair[source, target] = (d, dprime)
    for vertex, translated in tau.items():
        if weights[vertex] != weights[translated]:
            return False, f"tau weight fails at {vertex}->{translated}"
        for predecessor in range(n):
            left = by_pair.get((predecessor, vertex), (0, 0))[1]
            right = by_pair.get((translated, predecessor), (0, 0))[0]
            if left != right:
                return False, (
                    "translation valuation fails at "
                    f"x={vertex}, tau(x)={translated}, y={predecessor}"
                )
    return True, "ok"


def knit_valued_translation_quiver(rng, cap: int):
    """Generate one structurally valid finite valued translation quiver."""
    weights = []
    valued_arrows = []
    tau = {}
    outgoing = defaultdict(list)
    open_vertices = set()
    weight_choices = (1, 1, 1, 2, 3, 6)

    def compatible_valuation(source_weight, target_weight):
        if source_weight == target_weight:
            return 1, 1
        if target_weight % source_weight == 0:
            ratio = target_weight // source_weight
            if ratio in (2, 3):
                return 1, ratio
        if source_weight % target_weight == 0:
            ratio = source_weight // target_weight
            if ratio in (2, 3):
                return ratio, 1
        return None

    def new_vertex(weight):
        vertex = len(weights)
        weights.append(weight)
        open_vertices.add(vertex)
        return vertex

    for _ in range(rng.randint(1, 3)):
        new_vertex(rng.choice(weight_choices))
    stalls = 0
    while len(weights) < cap and open_vertices and stalls < 20:
        legal_translates = [
            vertex
            for vertex in sorted(open_vertices)
            if outgoing[vertex]
            and all(
                successor in open_vertices
                for successor, _d, _dprime in outgoing[vertex]
            )
        ]
        coin = rng.random()
        if legal_translates and coin < 0.55:
            translated = rng.choice(legal_translates)
            vertex = new_vertex(weights[translated])
            tau[vertex] = translated
            for successor, d, dprime in list(outgoing[translated]):
                valued_arrows.append((successor, vertex, dprime, d))
                outgoing[successor].append((vertex, dprime, d))
            open_vertices.remove(translated)
            if rng.random() < 0.15:
                open_vertices.remove(vertex)
            stalls = 0
        elif coin < 0.92:
            weight = rng.choice(weight_choices)
            compatible = [
                vertex
                for vertex in sorted(open_vertices)
                if compatible_valuation(weights[vertex], weight) is not None
            ]
            parents = rng.sample(
                compatible, rng.randint(0, min(3, len(compatible)))
            )
            vertex = new_vertex(weight)
            for parent in parents:
                d, dprime = compatible_valuation(weights[parent], weight)
                valued_arrows.append((parent, vertex, d, dprime))
                outgoing[parent].append((vertex, d, dprime))
            stalls = 0
        else:
            open_vertices.remove(rng.choice(sorted(open_vertices)))
            stalls += 1
    tq = {
        "n": len(weights),
        "vertex_weights": weights,
        "valued_arrows": valued_arrows,
        "tau": tau,
    }
    valid, reason = validate_valued_translation_quiver(tq)
    if not valid:
        raise AssertionError(reason)
    return tq


def ladder_profile(tq: dict, *, reverse: bool = False, cap: int = 200):
    """Compute the deleted-ladder kept-size profile and nontermination count.

    Formal reversal uses the old ``d`` valuation as the new incoming
    multiplicity and inverts ``tau``.
    """
    n, _weights, arrows, tau = valued_translation_data(tq)
    if reverse:
        in_neighbours = defaultdict(list)
        for source, target, d, _dprime in arrows:
            in_neighbours[source].extend([target] * d)
        tau = {image: vertex for vertex, image in tau.items()}
    else:
        in_neighbours = defaultdict(list)
        for source, target, _d, dprime in arrows:
            in_neighbours[target].extend([source] * dprime)
    projective_mask = sum(1 << vertex for vertex in range(n) if vertex not in tau)
    profile = [0] * (n + 1)
    nonterminating = 0
    for deleted_mask in range(1 << n):
        deleted = [vertex for vertex in range(n) if deleted_mask >> vertex & 1]
        if not deleted:
            profile[n] += 1
            continue
        index = {vertex: position for position, vertex in enumerate(deleted)}
        deleted_set = set(deleted)
        theta_rows = []
        tau_rows = []
        for vertex in deleted:
            row = Counter(
                index[source]
                for source in in_neighbours[vertex]
                if source in deleted_set
            )
            theta_rows.append(sorted(row.items()))
            translated = tau.get(vertex)
            tau_rows.append(
                index[translated]
                if translated in deleted_set and row
                else None
            )
        deleted_projectives = {
            index[vertex]
            for vertex in deleted
            if projective_mask >> vertex & 1
        }

        def theta(vector):
            result = [0] * len(deleted)
            for position, coefficient in enumerate(vector):
                for target, multiplicity in theta_rows[position]:
                    result[target] += coefficient * multiplicity
            return result

        def translate(vector):
            result = [0] * len(deleted)
            for position, coefficient in enumerate(vector):
                target = tau_rows[position]
                if target is not None:
                    result[target] += coefficient
            return result

        good = True
        terminated = True
        for start in range(len(deleted)):
            if start in deleted_projectives:
                continue
            previous = [int(position == start) for position in range(len(deleted))]
            current = theta(previous)
            reached = any(current[position] for position in deleted_projectives)
            steps = 0
            while not reached and any(current):
                steps += 1
                if steps > cap:
                    terminated = False
                    good = False
                    break
                following = [
                    max(0, left - right)
                    for left, right in zip(theta(current), translate(previous))
                ]
                previous, current = current, following
                reached = any(current[position] for position in deleted_projectives)
            if not terminated or not reached:
                good = False
                break
        if not terminated:
            nonterminating += 1
        elif good:
            profile[n - deleted_mask.bit_count()] += 1
    return profile, nonterminating


def _solve(matrix, rhs):
    n = len(matrix)
    work = [
        [Fraction(value) for value in row] + list(rhs_row)
        for row, rhs_row in zip(matrix, rhs)
    ]
    determinant = Fraction(1)
    for column in range(n):
        pivot = next(
            (row for row in range(column, n) if work[row][column]), None
        )
        if pivot is None:
            return None, None
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            determinant = -determinant
        determinant *= work[column][column]
        value = work[column][column]
        work[column] = [entry / value for entry in work[column]]
        for row in range(n):
            if row == column or not work[row][column]:
                continue
            value = work[row][column]
            work[row] = [
                entry - value * pivot_entry
                for entry, pivot_entry in zip(work[row], work[column])
            ]
    return determinant, [row[n:] for row in work]


def numerical_closure_polynomials(hom: list[list[int | Fraction]]):
    """Return the numerical Q/S kept-size profiles from the Hom matrix."""
    n = len(hom)
    q_profile = Counter()
    s_profile = Counter()
    for mask in range(1 << n):
        selected = [vertex for vertex in range(n) if mask >> vertex & 1]
        free = [vertex for vertex in range(n) if not (mask >> vertex & 1)]
        if not selected:
            q_profile[0] += 1
            s_profile[0] += 1
            continue
        principal = [[hom[i][j] for j in selected] for i in selected]
        upper = [[Fraction(hom[i][j]) for j in free] for i in selected]
        determinant, upper_division = _solve(principal, upper)
        if determinant is None or abs(determinant) != 1:
            continue
        transpose = [list(row) for row in zip(*principal)]
        lower_transpose = [
            [Fraction(hom[row][column]) for row in free]
            for column in selected
        ]
        _, lower_solution = _solve(transpose, lower_transpose)
        lower_division = [
            [lower_solution[column][row] for column in range(len(selected))]
            for row in range(len(free))
        ]
        schur_nonnegative = all(
            Fraction(hom[row_vertex][column_vertex])
            - sum(
                lower_division[row][inner] * upper[inner][column]
                for inner in range(len(selected))
            ) >= 0
            for row, row_vertex in enumerate(free)
            for column, column_vertex in enumerate(free)
        )
        if not schur_nonnegative:
            continue
        if all(entry >= 0 for row in upper_division for entry in row):
            q_profile[len(selected)] += 1
        if all(entry >= 0 for row in lower_division for entry in row):
            s_profile[len(selected)] += 1
    return (
        [q_profile[degree] for degree in range(n + 1)],
        [s_profile[degree] for degree in range(n + 1)],
    )


def complementary_basis_profile(matrix: list[list[int | Fraction]]):
    """Count inverse-positive complementary bases by kept-set size.

    For deleted set ``D``, the complementary matrix has column ``K e_j``
    for ``j in D`` and ``e_j`` otherwise.  Singular complementary matrices
    are counted separately.
    """
    n = len(matrix)
    profile = [0] * (n + 1)
    singular = 0
    for deleted_mask in range(1 << n):
        complementary = [
            [
                Fraction(matrix[row][column])
                if deleted_mask >> column & 1
                else Fraction(row == column)
                for column in range(n)
            ]
            for row in range(n)
        ]
        inverse = inverse_exact(complementary)
        if inverse is None:
            singular += 1
            continue
        if all(entry >= 0 for row in inverse for entry in row):
            kept_size = n - deleted_mask.bit_count()
            profile[kept_size] += 1
    return profile, singular
