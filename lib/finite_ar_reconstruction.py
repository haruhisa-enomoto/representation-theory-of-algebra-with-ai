"""Approximations and extension closure from a finite valued AR graph.

The input must be the actual graph of a representation-finite Artin algebra.
This module performs integer/rational graph calculations, not algebra or
module computations. Columns of theta_right and theta_left are the actual
right and left almost-split middles, including the projective/injective
boundary maps. Translation columns are zero at the corresponding boundary.
Proof: threads/enomoto-questions/notes/
2026-09-14-075808-eno018-minimal-approximation-reconstruction.md
Extension closure: the same notes directory,
2026-09-14-083527-eno011-extension-closure-mesh-weights.md
"""

from dataclasses import dataclass
from fractions import Fraction
from math import gcd

Vector = tuple[int, ...]
Matrix = tuple[Vector, ...]


def _apply(matrix: Matrix, vector: Vector) -> Vector:
    return tuple(sum(a * b for a, b in zip(row, vector)) for row in matrix)


def _unit(n: int, vertex: int) -> Vector:
    return tuple(int(i == vertex) for i in range(n))


def _ladder_sum(theta: Matrix, tau: Matrix, first: Vector,
                domain: Vector | None = None) -> Vector:
    """Iyama 7.1; domain changes only the first subtraction.

Nilpotence guarantees termination for the stated input. A repeated nonzero
state is an error, never a truncated answer. There is no coverage cutoff.
"""
    previous = (0,) * len(first)
    current = first
    total = previous
    seen = set()
    initial = True
    while any(current):
        state = (previous, current, initial)
        if state in seen:
            raise ValueError("nonterminating ladder: check the AR input")
        seen.add(state)
        total = tuple(a + b for a, b in zip(total, current))
        subtract = domain if initial and domain is not None else _apply(tau, previous)
        following = tuple(max(0, a - b) for a, b in zip(_apply(theta, current), subtract))
        previous, current, initial = current, following, False
    return total


@dataclass(frozen=True)
class Approximation:
    source: Vector
    kernel: Vector


@dataclass(frozen=True)
class ExtensionClosureCertificate:
    """Exactly one certificate is present: weights, or a mesh obstruction.

    Weights vanish precisely on the chosen support and are subadditive on
    every nonprojective mesh. An obstruction is a nonnegative combination of
    those meshes whose complementary coordinates are nonpositive and nonzero.
    Mesh coefficients use all vertices, with zero at projectives.
    """

    closed: bool
    weights: tuple[Fraction, ...] | None = None
    mesh_coefficients: tuple[Fraction, ...] | None = None


@dataclass(frozen=True)
class MeshEliminationCertificate:
    """Integer elimination result; a rejection certifies every forced vertex."""

    closed: bool
    forced: frozenset[int] = frozenset()
    mesh_coefficients: Vector | None = None
    eliminated: tuple[int, ...] = ()


@dataclass(frozen=True)
class _MeshRow:
    coefficients: Vector
    meshes: Vector
    positive_vertices: Vector

    @property
    def strict(self) -> bool:
        return any(self.positive_vertices)

    def combine(self, other: "_MeshRow", first: int, second: int) -> "_MeshRow":
        return _MeshRow(*(tuple(first * a + second * b for a, b in zip(x, y))
                          for x, y in ((self.coefficients, other.coefficients),
                                       (self.meshes, other.meshes),
                                       (self.positive_vertices, other.positive_vertices))))


@dataclass(frozen=True)
class FiniteARGraph:
    theta_right: Matrix
    theta_left: Matrix
    tau_right: Matrix
    tau_left: Matrix

    def __post_init__(self):
        n = self.size
        for matrix in (self.theta_right, self.theta_left, self.tau_right, self.tau_left):
            if len(matrix) != n or any(len(row) != n for row in matrix):
                raise ValueError("AR matrices must be square of the same size")
            if any(not isinstance(v, int) or v < 0 for row in matrix for v in row):
                raise ValueError("AR multiplicities must be nonnegative integers")
        if self.tau_left != tuple(zip(*self.tau_right)):
            raise ValueError("the two translations must be partial inverses")
        if any(sum(row) > 1 for row in self.tau_right + self.tau_left):
            raise ValueError("translation must be a partial permutation")

    @property
    def size(self) -> int:
        return len(self.theta_right)

    def extension_closure_elimination_test(self, kept: frozenset[int]) -> MeshEliminationCertificate:
        """Recognize extension closure by integer mesh cancellation.

        Fourier--Motzkin elimination with implicit strictly positive surviving
        coordinates. No rational solver, determinants, or circuit enumeration.
        Requires the AR graph of a representation-finite Artin algebra.
        """
        n = self.size
        if any(i < 0 or i >= n for i in kept):
            raise ValueError("unknown kept vertex")
        outside = frozenset(range(n)) - kept
        remaining = set(outside)
        zero = (0,) * n
        mesh = tuple(tuple(int(i == j) - self.theta_right[i][j] + self.tau_right[i][j]
                           for j in range(n)) for i in range(n))
        rows = [_MeshRow(tuple(mesh[i][j] if i in outside else 0 for i in range(n)),
                         _unit(n, j), zero)
                for j in range(n) if any(row[j] for row in self.tau_right)]
        eliminated = []
        while True:
            unique = {}
            for row in rows:
                c = row.coefficients
                if all(v <= 0 for v in c) and (any(c) or row.strict):
                    z = _apply(mesh, row.meshes)
                    forced = frozenset(i for i in outside if z[i] < 0)
                    assert forced and all(z[i] <= 0 for i in outside)
                    return MeshEliminationCertificate(False, forced, row.meshes, tuple(eliminated))
                if all(v >= 0 for v in c):
                    # Strict positivity of all remaining variables makes
                    # nonzero nonnegative rows automatic; weak zero is harmless.
                    continue
                divisor = gcd(*c)
                key = tuple(v // divisor for v in c)
                previous = unique.get(key)
                if previous is None or (row.strict and not previous.strict):
                    unique[key] = row
            rows = list(unique.values())
            if not rows:
                return MeshEliminationCertificate(True, eliminated=tuple(eliminated))
            assert remaining
            vertex = min(remaining, key=lambda i: (
                sum(r.coefficients[i] < 0 for r in rows)
                * (1 + sum(r.coefficients[i] > 0 for r in rows)), i))
            positive = [r for r in rows if r.coefficients[vertex] > 0]
            negative = [r for r in rows if r.coefficients[vertex] < 0]
            following = [r for r in rows if r.coefficients[vertex] == 0]
            unit = _MeshRow(_unit(n, vertex), zero, _unit(n, vertex))
            for negative_row in negative:
                # Its upper bound on w_vertex must also exceed zero.
                following.append(negative_row.combine(unit, 1, -negative_row.coefficients[vertex]))
                for positive_row in positive:
                    following.append(positive_row.combine(
                        negative_row, -negative_row.coefficients[vertex], positive_row.coefficients[vertex]))
            rows = following
            remaining.remove(vertex)
            eliminated.append(vertex)

    def extension_closure_support(self, kept: frozenset[int]) -> frozenset[int]:
        """Add forced vertices from elimination certificates until closed."""
        while True:
            certificate = self.extension_closure_elimination_test(kept)
            if certificate.closed:
                return kept
            assert certificate.forced - kept
            kept = kept | certificate.forced

    def extension_closure_test(self, kept: frozenset[int]) -> ExtensionClosureCertificate:
        """Decide extension closure by exact rational linear arithmetic.

        Requires the actual marked valued AR graph of a representation-finite
        Artin algebra. Uses only right mesh multiplicities and translation.
        """
        import z3

        n = self.size
        if any(i < 0 or i >= n for i in kept):
            raise ValueError("unknown kept vertex")
        outside = tuple(i for i in range(n) if i not in kept)
        nonprojective = tuple(j for j in range(n) if any(row[j] for row in self.tau_right))
        mesh = tuple(tuple(int(i == j) - self.theta_right[i][j] + self.tau_right[i][j]
                           for j in range(n)) for i in range(n))

        def solve(variables, constraints):
            solver = z3.SolverFor("QF_LRA")
            solver.add(*constraints)
            status = solver.check()
            if status == z3.unsat:
                return None
            if status != z3.sat:
                raise RuntimeError(f"exact linear solver did not decide: {solver.reason_unknown()}")
            model = solver.model()
            values = [model.eval(v, model_completion=True) for v in variables]
            return tuple(Fraction(v.numerator_as_long(), v.denominator_as_long()) for v in values)

        w = [z3.Real(f"weight_{i}") for i in range(n)]
        weights = solve(w, [w[i] == 0 if i in kept else w[i] >= 1 for i in range(n)]
                        + [z3.Sum([mesh[i][j] * w[i] for i in range(n)]) >= 0
                           for j in nonprojective])
        if weights is not None:
            assert all(weights[i] == 0 if i in kept else weights[i] >= 1 for i in range(n))
            assert all(sum(weights[i] * mesh[i][j] for i in range(n)) >= 0
                       for j in nonprojective)
            return ExtensionClosureCertificate(True, weights=weights)

        a = [z3.Real(f"mesh_{j}") for j in range(n)]
        defect = [z3.Sum([mesh[i][j] * a[j] for j in range(n)]) for i in outside]
        coefficients = solve(a, [a[j] >= 0 if j in nonprojective else a[j] == 0 for j in range(n)]
                             + [v <= 0 for v in defect] + [z3.Sum(defect) <= -1])
        if coefficients is None:
            raise RuntimeError("neither certificate exists: inconsistent linear solver results")
        actual = tuple(sum(mesh[i][j] * coefficients[j] for j in range(n)) for i in outside)
        assert all(v <= 0 for v in actual) and sum(actual) <= -1
        assert all(coefficients[j] >= 0 if j in nonprojective else coefficients[j] == 0
                   for j in range(n))
        return ExtensionClosureCertificate(False, mesh_coefficients=coefficients)

    def residue_weights(self) -> tuple[Fraction, ...]:
        """Relative lengths of residue division rings, one scale per component."""
        weights = [None] * self.size
        for root in range(self.size):
            if weights[root] is not None:
                continue
            weights[root] = Fraction(1)
            queue = [root]
            for u in queue:
                for v in range(self.size):
                    pairs = (
                        (self.theta_right[u][v], self.theta_left[v][u]),
                        (self.theta_left[u][v], self.theta_right[v][u]),
                    )
                    for numerator, denominator in pairs:
                        if bool(numerator) != bool(denominator):
                            raise ValueError("inconsistent two-sided arrow supports")
                        if not numerator:
                            continue
                        candidate = weights[u] * Fraction(numerator, denominator)
                        if weights[v] is None:
                            weights[v] = candidate
                            queue.append(v)
                        elif weights[v] != candidate:
                            raise ValueError("inconsistent residue division-ring weights")
        return tuple(weights)

    def quotient(self, kept: frozenset[int]) -> "FiniteARGraph":
        if any(i < 0 or i >= self.size for i in kept):
            raise ValueError("unknown kept vertex")
        def restrict(theta, tau):
            middle = tuple(tuple(v if i not in kept and j not in kept else 0
                                 for j, v in enumerate(row))
                           for i, row in enumerate(theta))
            translation = tuple(tuple(v if i not in kept and j not in kept
                                      and any(middle[z][j] for z in range(self.size)) else 0
                                      for j, v in enumerate(row))
                                for i, row in enumerate(tau))
            return middle, translation
        right, tr = restrict(self.theta_right, self.tau_right)
        left, tl = restrict(self.theta_left, self.tau_left)
        return FiniteARGraph(right, left, tr, tl)

    def approximations(self, kept: frozenset[int]) -> tuple[Approximation, ...]:
        """Return the minimal right add(kept)-approximation for each vertex."""
        n = self.size
        quotient = self.quotient(kept)
        weights = self.residue_weights()
        right, left = quotient.theta_right, quotient.theta_left
        tr, tl = quotient.tau_right, quotient.tau_left
        zero = (0,) * n
        # F[x][z] = length over End(z) of quotient Hom(z,x).
        # G[y][x] = length over End(x) of quotient Hom(y,x).
        F = tuple(zero if x in kept else _ladder_sum(right, tr, _unit(n, x)) for x in range(n))
        G = tuple(zero if y in kept else _ladder_sum(left, tl, _unit(n, y)) for y in range(n))
        transpose = tuple(zero if y in kept else _ladder_sum(
            left, tl, tuple(right[z][y] for z in range(n)), _unit(n, y)) for y in range(n))
        mesh = tuple(tuple(int(i == j) - self.theta_right[i][j] + self.tau_right[i][j]
                           for j in range(n)) for i in range(n))
        results = []
        for x in range(n):
            kernel = [0] * n
            for t in range(n):
                for y in range(n):
                    if not self.tau_right[t][y] or y in kept:
                        continue
                    socle = G[y][x] - sum(right[z][y] * G[z][x] for z in range(n)) + transpose[y][x]
                    multiplicity = socle * weights[x] / weights[t]
                    if multiplicity < 0 or multiplicity.denominator != 1:
                        raise ValueError("invalid kernel multiplicity: check the AR input")
                    kernel[t] += int(multiplicity)
            source = tuple(int(i == x) + kernel[i] - v for i, v in enumerate(_apply(mesh, F[x])))
            if any(v < 0 or (v and i not in kept) for i, v in enumerate(source)):
                raise ValueError("computed approximation source is not supported on kept vertices")
            results.append(Approximation(source, tuple(kernel)))
        return tuple(results)
