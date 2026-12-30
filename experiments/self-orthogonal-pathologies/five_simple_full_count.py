"""Certify the integral coefficient triples for the 35- and 42-dimensional full-count constructions."""

import argparse
import itertools
import json
from importlib.metadata import version
from pathlib import Path

import numpy as np
import qpa
from sympy import Matrix, factorint
from sympy.polys.domains import GF
from sympy.polys.matrices import DomainMatrix

DIMENSIONS = [(2, 4, 1), (1, 3, 1), (1, 4, 2)]
BINARY = [
    (["00111001", "01011111", "11101010", "11001001", "01100001"],
     ["1011", "1100", "1010", "0011", "1001"]),
    (["101", "101", "100", "110", "010"], ["110", "010", "001", "000", "111"]),
    (["0011", "0001", "0010", "1100", "0110"],
     ["00101011", "11111001", "11001110", "00010010", "00000111"]),
]
SIGNED = [
    (["0m1mm000", "m11m00m0", "m0110mmm", "0mmm000m", "010m0111"],
     ["mm11", "0000", "1m00", "0m00", "m01m"]),
    (["101", "000", "101", "1m1", "0mm"], ["m11", "110", "11m", "011", "111"]),
    (["1000", "01m0", "0100", "00mm", "10mm"],
     ["011m00mm", "mm000m10", "001m0010", "10m1010m", "m110mm11"]),
]
SIGNED_PRIMES = {3, 5, 7, 11, 29}
UNIFORM = [
    (["m0000000", "0000000m", "0001m000", "00000000", "00000mm0"],
     ["0m00", "00m0", "m000", "0001", "0100"]),
    (["0m0", "000", "001", "100", "m00"], ["100", "0m0", "000", "000", "011"]),
    (["00m0", "00m0", "0001", "0m00", "m000"],
     ["000m0100", "0000m000", "m00000m0", "00000000", "10100000"]),
]
EXPECTED = [
    [(1, 0, 0), (0, 0, 5), (0, 0, 20)],
    [(0, 0, 0), (1, 0, 0), (0, 0, 5)],
    [(0, 0, 0), (0, 0, 0), (1, 0, 0)],
]


def unpack(rows, height, width):
    alphabet = {"0": 0, "1": 1, "m": -1}
    return [np.array([alphabet[c] for c in row]).reshape(height, width) for row in rows]


def representations(description):
    return [(unpack(a, middle, source), unpack(b, target, middle))
            for (a, b), (source, middle, target) in zip(description, DIMENSIONS)]


def path_actions(marks):
    return np.vstack([np.stack([(b @ a).ravel() for a in first for b in second], axis=1)
                      for first, second in marks])


def binary_pivots(matrix):
    reduced = matrix.copy() % 2
    pivots = []
    for col in range(reduced.shape[1]):
        row = len(pivots)
        nonzero = np.flatnonzero(reduced[row:, col])
        if not len(nonzero):
            continue
        other = row + nonzero[0]
        reduced[[row, other]] = reduced[[other, row]]
        active = np.flatnonzero(reduced[row + 1:, col]) + row + 1
        reduced[active] ^= reduced[row]
        pivots.append(col)
        if len(pivots) == reduced.shape[0]:
            break
    return pivots


def minor(matrix, *, reverse_rows=False):
    columns = binary_pivots(matrix)
    row_order = list(range(matrix.shape[0]))
    if reverse_rows:
        row_order.reverse()
    rows = [row_order[i] for i in binary_pivots(matrix[np.ix_(row_order, columns)].T)]
    selected = Matrix(matrix[np.ix_(rows, columns)].tolist())
    determinant = int(DomainMatrix.from_Matrix(selected).det()) if columns else 1
    return {"rank": len(columns), "rows": rows, "columns": columns, "determinant": determinant}


def integral_relations(actions, pivots=range(5)):
    # The chosen columns give an integral basis of the length-two actions.
    basis = Matrix(actions[:, pivots].tolist())
    assert abs(basis.det()) == 1
    result = []
    for column in range(actions.shape[1]):
        if column in pivots:
            continue
        coefficients = basis.inv() * Matrix(actions[:, column].tolist())
        row = [0] * actions.shape[1]
        row[column] = 1
        for pivot, value in zip(pivots, coefficients):
            row[pivot] = -int(value)
        result.append(row)
    return result


def differentials(marks, relations, source, target):
    # Vertex, arrow, and relation terms in the explicit two-step bimodule resolution.
    ax, bx = marks[source]
    ay, by = marks[target]
    x2, x1 = ax[0].shape
    x3 = bx[0].shape[0]
    y2, y1 = ay[0].shape
    y3 = by[0].shape[0]
    arrows = len(ax)
    zero = np.zeros((arrows * x1 * y2 + arrows * x2 * y3, x1 * y1 + x2 * y2 + x3 * y3), dtype=int)
    one = np.zeros((len(relations) * x1 * y3, zero.shape[0]), dtype=int)
    mid = slice(x1 * y1, x1 * y1 + x2 * y2)
    at_end = slice(mid.stop, None)
    for i in range(arrows):
        a = slice(i * x1 * y2, (i + 1) * x1 * y2)
        start = arrows * x1 * y2 + i * x2 * y3
        b = slice(start, start + x2 * y3)
        zero[a, :mid.start] = np.kron(ay[i], np.eye(x1, dtype=int))
        zero[a, mid] = -np.kron(np.eye(y2, dtype=int), ax[i].T)
        zero[b, mid] = np.kron(by[i], np.eye(x2, dtype=int))
        zero[b, at_end] = -np.kron(np.eye(y3, dtype=int), bx[i].T)
        for index, relation in enumerate(relations):
            rows = slice(index * x1 * y3, (index + 1) * x1 * y3)
            left = sum(relation[arrows * i + j] * by[j] for j in range(arrows))
            right = sum(relation[arrows * j + i] * ax[j] for j in range(arrows))
            one[rows, a] = np.kron(left, np.eye(x1, dtype=int))
            one[rows, b] = np.kron(np.eye(y3, dtype=int), right.T)
    assert not np.any(one @ zero)
    return zero, one


def qpa_groups(prime, marks, relations, dimensions=DIMENSIONS, expected=EXPECTED):
    arrows = len(marks[0][0])
    field = qpa.Field.prime(prime) if prime else qpa.Field.rational()
    first = [("1", "2", f"a{i}") for i in range(arrows)]
    second = [("2", "3", f"b{i}") for i in range(arrows)]
    path = qpa.PathAlgebra(field, qpa.Quiver(["1", "2", "3"], first + second))
    words = [path.generator(a) * path.generator(b) for _, _, a in first for _, _, b in second]
    equations = []
    for row in relations:
        equation = path.zero()
        for scalar, word in zip(row, words):
            if scalar:
                equation += word.scale_left(field.element(int(scalar)))
        equations.append(equation)
    algebra = path.quotient(equations)
    assert int(algebra.dimension()) == 3 + 2 * arrows + arrows**2 - len(relations)
    modules = []
    for dimension, (a, b) in zip(dimensions, marks):
        data = [(name, matrix.T.tolist()) for (_, _, name), matrix in zip(first + second, a + b)]
        modules.append(algebra.module_from_integer_matrices(list(dimension), data))
    simples = qpa.QuiverAlgebra.from_quotient_algebra(algebra).simple_modules()
    top = [modules[0].hom_dimension_to(simple) for simple in simples]
    socle = [simple.hom_dimension_to(modules[2]) for simple in simples]
    groups = []
    for x in modules:
        syzygy = x.first_syzygy()
        groups.append([(x.hom_dimension_to(y), x.ext1(y).dimension, syzygy.ext1(y).dimension)
                       for y in modules])
    assert (top, socle, groups) == ([dimensions[0][0], 0, 0], [0, 0, dimensions[-1][-1]], expected)
    return {"top_of_E": top, "socle_of_G": socle, "hom_ext1_ext2": groups}


def paired_certificate():
    binary = representations(BINARY)
    relations = integral_relations(path_actions(binary))
    rows = {}
    exceptional = set()
    for i, j in itertools.product(range(3), repeat=2):
        tests = [minor(m) for m in differentials(binary, relations, i, j)]
        rows[f"{i},{j}"] = tests
        for test in tests:
            exceptional.update(factorint(abs(test["determinant"])))
    assert exceptional == {3, 5, 7, 11, 13, 29, 113, 25057}
    first_e, second_e = binary[0]
    first_g, second_g = binary[2]
    raw = [np.hstack(first_e), np.hstack(second_e), np.vstack(first_g), np.vstack(second_g)]
    endpoints = [minor(m) for m in raw]
    assert [(r["rank"], r["determinant"]) for r in endpoints] == [(4, 1), (1, 1), (1, 1), (4, -1)]
    checks = {}
    signed = representations(SIGNED)
    signed_actions = DomainMatrix.from_Matrix(Matrix(path_actions(signed).tolist()))
    for prime in sorted({0, 2} | exceptional):
        if prime in SIGNED_PRIMES:
            kernel = signed_actions.convert_to(GF(prime)).nullspace().to_Matrix().tolist()
            checks[prime] = qpa_groups(prime, signed, kernel)
        else:
            checks[prime] = qpa_groups(prime, binary, relations)
    return {"differential_minors": rows, "endpoint_minors": endpoints,
            "signed_primes": sorted(SIGNED_PRIMES), "field_checks": checks}


def uniform_certificate():
    marks = representations(UNIFORM)
    actions = path_actions(marks)
    pivots = binary_pivots(actions)
    assert pivots == [1, 2, 4, 7, 8]
    relations = integral_relations(actions, pivots)
    pairs = {}
    for i, j in itertools.product(range(3), repeat=2):
        matrices = differentials(marks, relations, i, j)
        tests = [minor(matrix) for matrix in matrices]
        assert all(abs(test["determinant"]) == 1 for test in tests)
        hom, ext1, ext2 = EXPECTED[i][j]
        rank0, rank1 = (test["rank"] for test in tests)
        assert matrices[0].shape[1] - rank0 == hom
        assert matrices[1].shape[1] - rank0 - rank1 == ext1
        assert matrices[1].shape[0] - rank1 == ext2
        pairs[f"{i},{j}"] = tests
    first_e, second_e = marks[0]
    first_g, second_g = marks[2]
    endpoints = [minor(m) for m in (np.hstack(first_e), np.hstack(second_e),
                                    np.vstack(first_g), np.vstack(second_g))]
    assert [(x["rank"], x["determinant"]) for x in endpoints] == [(4, 1), (1, -1), (1, -1), (4, -1)]
    return {"path_basis": pivots, "path_determinant": int(Matrix(actions[:, pivots].tolist()).det()),
            "relations": relations, "differential_minors": pairs, "endpoint_minors": endpoints,
            "field_checks": {p: qpa_groups(p, marks, relations) for p in (0, 2)}}


def four_arrow_certificate():
    # Each length-two multiplication is a coefficient of a tensor on three
    # four-dimensional spaces. The three marks use different endpoint maps.
    tensor = unpack(["1000000000100100", "0000100000010010",
                     "1000000100100000", "1010100001100010"], 4, 4)
    endpoints = [
        unpack(["100001", "000000", "000000", "010100"], 2, 3),
        unpack(["0001", "0100", "1000", "0010"], 2, 2),
        unpack(["001000", "100000", "010001", "001110"], 3, 2),
    ]
    dimensions = [(3, 6, 2), (2, 5, 2), (2, 6, 3)]
    expected = [[(1, 0, 0), (0, 0, 4), (0, 0, 12)],
                [(0, 0, 0), (1, 0, 0), (0, 0, 4)],
                [(0, 0, 0), (0, 0, 0), (1, 0, 0)]]
    actions = np.array(tensor).reshape(4, 16)
    pivots = binary_pivots(actions)
    assert pivots == [0, 2, 4, 7]
    relations = integral_relations(actions, pivots)
    marks, factorizations = [], []
    for maps, (x, y, z) in zip(endpoints, dimensions):
        h = sum(np.kron(t.T, m) for t, m in zip(tensor, maps))
        test = minor(h)
        assert test["rank"] == y and abs(test["determinant"]) == 1
        cols, rows = test["columns"], test["rows"]
        left = h[:, cols]
        pivot = Matrix(h[np.ix_(rows, cols)].tolist())
        right = np.array(pivot.inv() * Matrix(h[rows, :].tolist()), dtype=int)
        assert np.array_equal(left @ right, h)
        marks.append(([right[:, i*x:(i+1)*x] for i in range(4)],
                      [left[j*z:(j+1)*z, :] for j in range(4)]))
        factorizations.append(test)
    pairs = {}
    for i, j in itertools.product(range(3), repeat=2):
        d0, d1 = differentials(marks, relations, i, j)
        first, last = minor(d0), minor(d1, reverse_rows=(i, j) == (0, 2))
        assert abs(first["determinant"]) == abs(last["determinant"]) == 1
        r0, r1 = first["rank"], last["rank"]
        assert (d0.shape[1] - r0, d0.shape[0] - r0 - r1, d1.shape[0] - r1) == expected[i][j]
        pairs[f"{i},{j}"] = [first, last]
    return {"path_basis": pivots, "path_determinant": int(Matrix(actions[:, pivots].tolist()).det()),
            "relations": relations, "middle_factorizations": factorizations,
            "differential_minors": pairs,
            "field_checks": {p: qpa_groups(p, marks, relations, dimensions, expected) for p in (0, 2, 3)}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--four-arrows", action="store_true", help="certify the 35-dimensional example")
    choice.add_argument("--uniform", action="store_true",
                        help="certify the single integral triple with unit minors in every characteristic")
    options = parser.parse_args()
    result = {"versions": {name: version(name) for name in ["qpa-rust", "numpy", "sympy"]}}
    if options.four_arrows:
        result.update(four_arrow_certificate())
    elif options.uniform:
        result.update(uniform_certificate())
    else:
        result.update(paired_certificate())
    options.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
