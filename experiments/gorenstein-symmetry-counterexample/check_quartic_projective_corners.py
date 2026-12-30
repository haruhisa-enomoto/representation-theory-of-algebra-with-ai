"""Check the rational obstructions for projective corner coefficients on the quartic product."""

import hashlib
import json
import platform
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path

import numpy as np
import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/gorenstein-symmetry-counterexample/quartic-projective-corners.json"
T = sp.Symbol("t")


def as_integer_array(matrix):
    return np.array(matrix.tolist(), dtype=object)


def old_matrices():
    quartic = sp.Matrix([[1, 0, 0], [4, 1, 0], [8, 3, 1]])
    affine = sp.Matrix([[1, 0, 0], [1, 1, 0], [2, 1, 1]])
    point = sp.ones(3, 1)
    middle = sp.eye(3)[:, 1]
    cartan = sp.eye(10)
    cartan[:9, :9] = sp.kronecker_product(quartic, affine)
    cartan[9, :9] = 2 * sp.kronecker_product(point, middle).T
    sink = sp.eye(10)[:, 9]
    quotient = sp.kronecker_product(point, middle).col_join(sp.ones(1, 1))
    source = 2 * quotient - sink
    radical_columns = sp.kronecker_product(sp.eye(3), point).col_join(sp.zeros(1, 3))
    serre = quartic.T * quartic.inv()
    cyclic_determinants = [int(sp.Matrix.vstack(*[(serre**(2*j))[i, :] for j in range(3)]).det())
                           for i in range(3)]
    assert cyclic_determinants == [-4752, -9108, -9108]
    return cartan, sink, quotient, source, radical_columns, cyclic_determinants


def characteristic_without_source(cartan, euler, correction, chosen):
    residual_euler = euler.copy()
    if chosen:
        square = np.ix_(chosen, chosen)
        small = sp.Matrix(cartan[square].tolist())
        residual_euler[square] -= as_integer_array(small.T.inv())
    return cartan @ residual_euler - correction, residual_euler


def possible_quotient_polynomials(old, required, cartan):
    powers = [old**j for j in range(10)]
    seed_orbit = sp.Matrix.hstack(*(power * required for power in powers))
    basis = sp.Matrix.hstack(*seed_orbit.columnspace())
    assert basis.cols == 7
    restricted, _ = basis.gauss_jordan_solve(old * basis)
    polynomial = old.charpoly(T).as_poly().exquo(restricted.charpoly(T).as_poly())
    linear = sp.Poly(T + 1, T)
    quadratic = sp.Poly(T**2 + 9*T + 1, T)
    assert polynomial == linear * quadratic and quadratic.is_irreducible
    for i in range(9):
        with_projective = basis.row_join(sp.Matrix.hstack(*(power * cartan[:, i] for power in powers)))
        assert with_projective.rank() == 10
    return [sp.Poly(1, T), linear, quadratic, polynomial]


def characteristic_equations(old, residual_euler, radical_columns):
    coefficients = list(map(int, sp.Matrix(old.tolist()).charpoly().all_coeffs()))
    identity = np.eye(10, dtype=object)
    adjugate = identity
    rows = []
    for coefficient in coefficients[1:]:
        form = radical_columns.T @ residual_euler @ adjugate @ radical_columns
        rows.append([form[0, 0], form[1, 1], form[2, 2],
                     form[0, 1] + form[1, 0], form[0, 2] + form[2, 0], form[1, 2] + form[2, 1]])
        adjugate = old @ adjugate + coefficient * identity
    assert not np.any(adjugate)
    return sp.Matrix(rows), sp.Matrix(coefficients[1:])


def rank_one_test(matrix, rhs):
    solutions = sp.linsolve((matrix, rhs))
    if not solutions:
        return "inconsistent linear system"
    a, b, c, d, e, f = next(iter(solutions))
    minors = [a*b - d*d, a*c - e*e, b*c - f*f, a*f - d*e, b*e - d*f, c*d - e*f]
    parameters = set().union(*(entry.free_symbols for entry in (a, b, c, d, e, f)))
    if not parameters:
        assert any(minors), "a constant rank-at-most-one solution survived"
        return "constant matrix of rank at least two"
    assert len(parameters) == 1
    parameter = parameters.pop()
    polynomials = [sp.Poly(value, parameter, domain=sp.QQ) for value in minors]
    divisor = polynomials[0]
    for polynomial in polynomials[1:]:
        divisor = divisor.gcd(polynomial)
    assert divisor.degree() == 0, "the minors have a common zero"
    return "affine line with no rank-at-most-one matrix"


def symmetric_minors(entries):
    a, b, c, d, e, f = entries
    return [a, b, c, d, e, f, b*c-f*f, a*c-e*e, a*b-d*d,
            e*f-c*d, d*f-b*e, d*e-a*f, a*b*c+2*d*e*f-a*f*f-b*e*e-c*d*d]


def interpolation_basis():
    inputs = list(product((0, 1), repeat=6))
    values = sp.Matrix([[1, *symmetric_minors(x)] for x in inputs])
    pivots = list(values.T.rref()[1])
    assert len(pivots) == 14
    return [inputs[i] for i in pivots], values[pivots, :].inv()


def multi_source_polynomial(old, residual_euler, columns, sample, inverse):
    values = []
    for a, b, c, d, e, f in sample:
        gram = np.array([[a, d, e], [d, b, f], [e, f, c]], dtype=object)
        changed = old - columns @ gram @ columns.T @ residual_euler
        values.append(sp.Matrix(changed.tolist()).charpoly(T).all_coeffs()[1:])
    coefficients = inverse * sp.Matrix(values)
    assert all(v.is_Integer and abs(v) < 2**50 for v in coefficients)
    return np.array(coefficients.tolist(), dtype=np.int64)


def features(entries, prime):
    return np.column_stack([np.ones(len(entries), dtype=np.int64),
                            *(v % prime for v in symmetric_minors(entries.T))])


@lru_cache(maxsize=4)
def small_residues(prime):
    entries = np.indices((prime,)*6, dtype=np.int64).reshape(6, -1).T
    return features(entries, prime)


def matches_all(rows, coefficients, prime):
    for equation in coefficients.T:
        if np.any(equation):
            rows = rows[(rows @ equation) % prime == 0]
            if not len(rows):
                return False
    return True


def has_residue(coefficients, prime):
    reduced = coefficients % prime
    if prime <= 7:
        return matches_all(small_residues(prime), reduced, prime)
    trace = reduced[:, 0]
    assert not np.any(trace[7:])
    pivot = next(j for j in range(6) if trace[j+1])
    other = [j for j in range(6) if j != pivot]
    factor = -pow(int(trace[pivot+1]), -1, prime)
    grid = np.indices((prime,)*4, dtype=np.int64).reshape(4, -1).T
    for constant in range(prime):
        entries = np.zeros((len(grid), 6), dtype=np.int64)
        entries[:, other[0]] = constant
        entries[:, other[1:]] = grid
        entries[:, pivot] = factor * (entries @ trace[1:7] + trace[0]) % prime
        if matches_all(features(entries, prime), reduced[:, 1:], prime):
            return True
    return False


def obstruction_prime(coefficients, primes):
    return next(p for p in primes if not has_residue(coefficients, p))


def main():
    cartan_q, sink, quotient, source, columns, determinants = old_matrices()
    euler_q = cartan_q.T.inv()
    correction_q = quotient * source.T * euler_q
    quotient_options = possible_quotient_polynomials(cartan_q * euler_q - correction_q,
                                                     quotient.row_join(sink), cartan_q)
    cartan, euler, correction, columns = map(as_integer_array, (cartan_q, euler_q, correction_q, columns))
    structural = 0
    counts = Counter()
    injective_counts = Counter()
    tested = []
    multi_source = []
    sample, inverse = interpolation_basis()
    endpoints = (0, 2, 3, 5, 6, 8)
    for size in range(11):
        for chosen in combinations(range(10), size):
            old, residual_euler = characteristic_without_source(cartan, euler, correction, chosen)
            for vertex in endpoints:
                if vertex in chosen:
                    radical = cartan.T[:, [vertex]]
                    modified = old - radical @ radical.T @ residual_euler
                    image = as_integer_array(quotient)
                    for _ in range(10):
                        image = modified @ image
                    assert np.any(image), (vertex, chosen)
                    injective_counts[vertex] += 1
            contains_pair = any({3*i, 3*i + 2}.issubset(chosen) for i in range(3))
            contains_slice = any({j, j+3, j+6}.issubset(chosen) for j in range(3))
            if contains_pair or contains_slice:
                structural += 1
                continue
            if any(v < 9 for v in chosen):
                polynomial = multi_source_polynomial(old, residual_euler, columns, sample, inverse)
                prime = obstruction_prime(polynomial, (2, 3, 5, 7, 11, 13, 17, 31))
                record = {"chosen": chosen, "constant_affine_radicals": prime}
                used = [v for v in chosen if v in endpoints]
                if used:
                    injectives = np.zeros((10, 3), dtype=object)
                    injectives[:, :len(used)] = cartan.T[:, used]
                    polynomial = multi_source_polynomial(old, residual_euler, injectives, sample, inverse)
                    record["endpoint_injective_sums"] = obstruction_prime(polynomial, (2, 3))
                multi_source.append(record)
            else:
                quartic = sp.Matrix([[1, 0, 0], [4, 1, 0], [8, 3, 1]])
                assert np.array_equal(old @ columns, -columns @ as_integer_array(quartic * quartic.T.inv()))
                assert not np.any(columns.T @ residual_euler @ columns)
                assert np.any(np.linalg.matrix_power(old, 10) @ as_integer_array(quotient))
            matrix, previous = characteristic_equations(old, residual_euler, columns)
            options = quotient_options[:1] if any(i < 9 for i in chosen) else quotient_options
            for polynomial in options:
                target = polynomial * sp.Poly(T**(10 - polynomial.degree()), T)
                verdict = rank_one_test(matrix, sp.Matrix(target.all_coeffs()[1:]) - previous)
                counts[verdict] += 1
                tested.append({"old_vertices_zero_based": chosen, "quotient_polynomial": str(polynomial.as_expr()),
                               "obstruction": verdict})
    assert structural == 674 and len(tested) == 356
    assert counts == {"inconsistent linear system": 260, "constant matrix of rank at least two": 78,
                      "affine line with no rank-at-most-one matrix": 18}
    assert injective_counts == {vertex: 512 for vertex in endpoints}
    assert len(multi_source) == 348 and sum("endpoint_injective_sums" in r for r in multi_source) == 336
    certificate = {"field": "Q", "coordinates": "nine product vertices in quartic-major order, then s",
                   "python": platform.python_version(), "numpy": np.__version__, "sympy": sp.__version__,
                   "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   "cartan_before_source": [list(map(int, row)) for row in cartan_q.tolist()],
                   "quartic_even_orbit_determinants": determinants,
                   "structurally_excluded_corners": structural, "linear_systems": dict(counts),
                   "nonvanishing_tenth_powers_on_original_quotient_for_injective_radicals": dict(injective_counts),
                   "polynomial_checks": tested, "multiple_source_obstruction_primes": multi_source}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(certificate, indent=2) + "\n")
    print(OUTPUT)


if __name__ == "__main__":
    main()
