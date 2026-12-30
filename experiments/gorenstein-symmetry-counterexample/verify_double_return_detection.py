"""Certify detection of every nonzero sub-bimodule of the old double return over Q."""

import argparse
import hashlib
import json
import platform
from collections import defaultdict
from fractions import Fraction
from importlib.metadata import version
from itertools import combinations
from math import comb
from pathlib import Path

import qpa
from sympy import Matrix, Rational, eye, kronecker_product, zeros


LETTERS = "EFHts"
ORIGINAL = Path(
    "data/openai-homological-counterexample-audit/gamma336-verification.json"
)


def label(sheet, name):
    return f"a{sheet}{name}"


def return_degree(name):
    return int(name[0] in "uv")


def path_key(path):
    return tuple(map(str, path.walk))


def make_quotient(field, vertices, arrows, relations):
    quiver = qpa.Quiver(list(map(str, vertices)), arrows)
    path_algebra = qpa.PathAlgebra(field, quiver)
    elements = []
    for terms in relations:
        element = path_algebra.zero()
        for coefficient, word in terms:
            element += path_algebra.element(quiver.path(word)).scale_left(
                field.element(coefficient)
            )
        elements.append(element)
    return path_algebra.quotient(elements)


def three_sheet_algebra(field, presentation):
    arrows, relations = [], []
    for sheet in range(3):
        for i, j, name in presentation["arrows"]:
            end = sheet + return_degree(name)
            if end < 3:
                arrows.append(
                    (str(5 * sheet + int(i)), str(5 * end + int(j)), label(sheet, name))
                )
        for relation in presentation["relations"]:
            degree = sum(map(return_degree, relation[0][1]))
            if degree > 1 or sheet + degree > 2:
                continue
            lifted = []
            for coefficient, word in relation:
                index = sheet
                letters = []
                for name in word:
                    letters.append(label(index, name))
                    index += return_degree(name)
                assert index == sheet + degree
                lifted.append((coefficient, letters))
            relations.append(lifted)
    return make_quotient(field, range(15), arrows, relations)


def opposite_old_algebra(field, presentation):
    arrows = [(j, i, s) for i, j, s in presentation["arrows"] if not return_degree(s)]
    relations = [
        [(c, w[::-1]) for c, w in relation]
        for relation in presentation["relations"]
        if not any(return_degree(s) for _, w in relation for s in w)
    ]
    return make_quotient(field, range(5), arrows, relations)


def arrow_matrix(source, target, arrow, left):
    keys = {path_key(b.leading_monomial): i for i, b in enumerate(target)}
    matrix = zeros(len(target), len(source))
    for j, b in enumerate(source):
        product = arrow * b if left else b * arrow
        for path, coefficient in product.representative.terms:
            matrix[keys[path_key(path)], j] += Rational(str(coefficient))
    return matrix


def null_basis(matrix):
    vectors = matrix.nullspace()
    return Matrix.hstack(*vectors) if vectors else zeros(matrix.cols, 0)


def in_basis(basis, images):
    rows = list(basis.T.rref()[1])
    result = basis[rows, :].inv() * images[rows, :]
    assert basis * result == images
    return result


def rational_array(matrix):
    return [[Fraction(int(c.p), int(c.q)) for c in row] for row in matrix.tolist()]


def ce_terms(form, j, m):
    derivations = (((2, 0), -2), ((2, 1), 2), ((0, 1), -1), ((), 0))
    for i, letter in enumerate(form):
        pair, c = derivations[letter]
        if c:
            yield form[:i] + pair + form[i + 1 :], j, (-1) ** i * c
    for letter, k, c in (
        (0, j - 1, j),
        (1, j + 1, m - j),
        (2, j, m - 2 * j),
        (3, j, -m),
    ):
        if c:
            yield (letter,) + form, k, c


def dual_lower(gamma_op, m):
    forms = [list(combinations(range(4), 4 - i)) for i in range(5)]
    size = m + 1
    shape = [size * len(f) for f in forms]
    actions = []
    for i in range(4):
        for letter in LETTERS:
            matrix = [[0] * shape[i + 1] for _ in range(shape[i])]
            for a, form in enumerate(forms[i + 1]):
                for j in range(size):
                    terms = (
                        ce_terms(form, j, m)
                        if letter == "s"
                        else [(("EFHt".index(letter),) + form, j, 1)]
                    )
                    for word, k, c in terms:
                        if len(set(word)) != len(word):
                            continue
                        sign = (-1) ** sum(x > y for x, y in combinations(word, 2))
                        b = forms[i].index(tuple(sorted(word)))
                        matrix[size * b + k][size * a + j] += sign * c
            actions.append((letter + str(i), matrix))
    return gamma_op.module_from_matrices(shape, actions)


def possible_last_vectors(maps):
    raising, lowering = zeros(3), zeros(3)
    raising[0, 1], raising[1, 2] = 1, 2
    lowering[1, 0], lowering[2, 1] = 2, 1
    differential = (
        kronecker_product(maps["s"], eye(3))
        - kronecker_product(maps["E"], raising)
        - kronecker_product(maps["F"], lowering)
        - kronecker_product(maps["H"], Matrix.diag(2, 0, -2))
        + 2 * kronecker_product(maps["t"], eye(3))
    )
    cokernel_dual = null_basis(differential.T).T
    rows = Matrix.vstack(
        *[cokernel_dual[:, list(range(b, cokernel_dual.cols, 3))] for b in range(3)]
    )
    return [
        int(differential.rank()),
        cokernel_dual.rows,
        maps["s"].rows - int(rows.rank()),
    ]


def verify(source):
    raw = source.read_bytes()
    presentation = json.loads(raw)
    field = qpa.Field.rational()
    ring = three_sheet_algebra(field, presentation)
    gamma_op = opposite_old_algebra(field, presentation)
    assert int(ring.dimension()) == 1520 and int(gamma_op.dimension()) == 80
    corners = defaultdict(list)
    for b in ring.canonical_basis():
        path = b.leading_monomial
        i, j = int(path.source), int(path.target)
        if i < 5 and j >= 10:
            corners[i, j - 10].append(b)
    base = Matrix(5, 5, lambda i, j: comb(5, i - j) if i >= j else 0)
    ideal = Matrix(
        [
            [2, 2, 0, 0, 0],
            [10, 12, 2, 0, 0],
            [20, 30, 12, 2, 0],
            [20, 40, 30, 12, 2],
            [8, 20, 20, 10, 2],
        ]
    )
    dims = Matrix(5, 5, lambda i, j: len(corners[i, j]))
    assert dims == ideal * base.inv() * ideal and sum(dims) == 768

    def left_actions(j):
        return {
            (i, q): arrow_matrix(
                corners[i, j],
                corners[i + 1, j],
                ring.generator(label(0, q + str(i))),
                True,
            )
            for i in range(4)
            for q in LETTERS
        }

    actions0 = left_actions(0)
    column = gamma_op.module_from_matrices(
        [int(x) for x in dims[:, 0]],
        [
            (q + str(i), rational_array(actions0[i, q].T))
            for i in range(4)
            for q in LETTERS
        ],
    )
    constraints = [[] for _ in range(5)]
    common = []
    hom_ranks = []
    for m in (2, 3):
        maps = column.hom_basis_to(dual_lower(gamma_op, m))
        hom_ranks.append(len(maps))
        for f in maps:
            for i, array in enumerate(f.vertex_matrices):
                constraints[i].append(
                    Matrix([[Rational(str(c)) for c in row] for row in array]).T
                )
        spaces = [null_basis(Matrix.vstack(*items)) for items in constraints]
        common.append([v.cols for v in spaces])
    assert hom_ranks == [1, 2] and common == [[1, 8, 22, 24, 9], [1, 5, 10, 7, 1]]
    assert (actions0[3, "s"] * spaces[3]).is_zero_matrix
    spaces[4] = zeros(spaces[4].rows, 0)
    for i in range(3, -1, -1):
        quotient_dual = null_basis(spaces[i + 1].T).T
        restriction = Matrix.vstack(
            *[quotient_dual * actions0[i, q] * spaces[i] for q in LETTERS]
        )
        spaces[i] = spaces[i] * null_basis(restriction)
    reduced = [v.cols for v in spaces]
    assert reduced == [0, 1, 4, 3, 0] and (actions0[1, "s"] * spaces[1]).is_zero_matrix
    residual = [
        possible_last_vectors(
            {q: in_basis(spaces[3], actions0[2, q] * spaces[2]) for q in LETTERS}
        )
    ]

    socles = []
    for j in range(1, 5):
        spaces = []
        for i in range(5):
            matrices = [
                arrow_matrix(
                    corners[i, j],
                    corners[i, j - 1],
                    ring.generator(label(2, q + str(j - 1))),
                    False,
                )
                for q in LETTERS
            ]
            spaces.append(null_basis(Matrix.vstack(*matrices)))
        socles.append([v.cols for v in spaces])
        if j == 1:
            actions1 = left_actions(1)
            assert (actions1[2, "s"] * spaces[2]).is_zero_matrix
            residual.append(
                possible_last_vectors(
                    {
                        q: in_basis(spaces[4], actions1[3, q] * spaces[3])
                        for q in LETTERS
                    }
                )
            )
    assert socles == [[0, 0, 1, 4, 3]] + [[0] * 5] * 3 and residual == [
        [8, 1, 0],
        [8, 1, 0],
    ]
    return dict(
        field="Q",
        python=platform.python_version(),
        qpa_rust=version("qpa-rust"),
        sympy=version("sympy"),
        source=str(source),
        source_sha256=hashlib.sha256(raw).hexdigest(),
        three_sheet_dimension=1520,
        square_corners=[[int(n) for n in row] for row in dims.tolist()],
        hom_dimensions=hom_ranks,
        common_kernels=common,
        last_s_rank=0,
        reduced_column=reduced,
        first_reduced_s_rank=0,
        higher_right_socles=socles,
        first_second_column_s_rank=0,
        residual_rank_cokernel_annihilator=residual,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ORIGINAL)
    print(json.dumps(verify(parser.parse_args().source), indent=2))
