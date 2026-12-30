"""Check the two oppositions on the ten-dimensional q-exterior endomorphism seed.

QPA builds the seed, performs its products, and constructs the two basic skew
quiver algebras and their diagonal modules. The ambient vector calculation
uses (a,b,g) for (a^op tensor b) g in the crossed product. Both choices run
over Q. --output writes a replayable result including the folded presentations.
"""

import argparse
from collections import defaultdict
from datetime import datetime
from fractions import Fraction
from functools import cache
from importlib.metadata import version
from itertools import product
import json
from pathlib import Path
import platform
import time

import qpa


FIELD = qpa.Field.rational()
ONE_HALF = Fraction(1, 2)


def native(value):
    value = Fraction(value)
    return FIELD.element(value.numerator, value.denominator)


def rational(element):
    return Fraction(int(element.numerator), int(element.denominator))


def add_scaled(target, source, scalar):
    for key, value in source.items():
        total = target.get(key, 0) + scalar * value
        if total:
            target[key] = total
        elif key in target:
            del target[key]


class Span:
    """Exact coordinates in an incrementally chosen basis."""

    def __init__(self):
        self.rows = {}

    def reduce(self, vector):
        remainder = vector.copy()
        coefficients = {}
        for pivot, (row, expression) in self.rows.items():
            if pivot in remainder:
                scale = remainder[pivot]
                add_scaled(remainder, row, -scale)
                add_scaled(coefficients, expression, scale)
        return remainder, coefficients

    def add(self, vector, label):
        remainder, coefficients = self.reduce(vector)
        if not remainder:
            return False, coefficients
        pivot = min(remainder)
        scale = Fraction(1, remainder[pivot])
        expression = {label: 1}
        add_scaled(expression, coefficients, -1)
        self.rows[pivot] = (
            {key: scale * value for key, value in remainder.items()},
            {key: scale * value for key, value in expression.items()},
        )
        return True, {}


def seed():
    quiver = qpa.Quiver(['e', 'f'], [('e', 'e', 'x'), ('e', 'f', 'u'), ('f', 'e', 't')])
    paths = qpa.PathAlgebra(FIELD, quiver)
    x, u, t = [paths.generator(arrow) for arrow in ['x', 'u', 't']]
    algebra = paths.quotient([
        x*x,
        u*t*u - (x*u).scale_left(native(3)),
        t*u*t - (t*x).scale_left(native(6)),
    ])
    assert int(algebra.dimension()) == 10
    return algebra


class OppositeFold:
    def __init__(self, algebra, sign):
        self.sign = sign
        self.algebra = algebra
        self.basis = algebra.canonical_basis()
        self.words = [tuple(b.external_representation[0][0]) for b in self.basis]
        self.canonical = algebra.canonical_basis_object()
        self.products = {
            (i, j): self.coordinates(a*b)
            for i, a in enumerate(self.basis) for j, b in enumerate(self.basis)
        }
        e, f, x, u, t = [algebra.generator(name) for name in ['e', 'f', 'x', 'u', 't']]
        images = [e, f, ((u*t).scale_left(native(ONE_HALF))-x).scale_left(native(sign)), t, u.scale_left(native(sign))]
        self.reverse = {}
        for i, word in enumerate(self.words):
            value = algebra.one()
            for letter in reversed(word):
                value = value * images[letter-1]
            self.reverse[i] = self.coordinates(value)
        self.inner = {0: 1, 1: sign}
        self.inverse_reverse = {
            i: self.multiply_seed(self.multiply_seed(self.inner, value), self.inner)
            for i, value in self.reverse.items()
        }
        for i, j in product(range(10), repeat=2):
            assert self.reverse_vector(self.products[i, j]) == self.multiply_seed(self.reverse[j], self.reverse[i])
        for i in range(10):
            assert self.reverse_vector(self.inverse_reverse[i]) == {i: 1}
        self.labels = ['eep', 'eem', 'ef', 'ffp', 'ffm']
        self.idempotents = [self.fixed(0, 1), self.fixed(0, -1), {(0, 1, 0): 1}, self.fixed(1, 1), self.fixed(1, -1)]
        self.arrows = []
        self.arrow_vectors = []
        self.arrow_indices = []
        self.find_arrows()
        self.algebra_and_relations()

    @staticmethod
    def fixed(vertex, character):
        return {(vertex, vertex, 0): ONE_HALF, (vertex, vertex, 1): character*ONE_HALF}

    def coordinates(self, element):
        return {i: rational(c) for i, c in enumerate(self.canonical.coefficients(element)) if not c.is_zero}

    def multiply_seed(self, left, right):
        result = {}
        for i, a in left.items():
            for j, b in right.items():
                add_scaled(result, self.products[i, j], a*b)
        return result

    def reverse_vector(self, vector):
        result = {}
        for i, value in vector.items():
            add_scaled(result, self.reverse[i], value)
        return result

    @cache
    def basis_product(self, lhs, rhs):
        i, j, g = lhs
        k, l, h = rhs
        c = self.reverse[l] if g else {k: 1}
        d = self.inverse_reverse[k] if g else {l: 1}
        left = self.multiply_seed(c, {i: 1})
        right = self.multiply_seed({j: 1}, d)
        return {(a, b, g ^ h): x*y for a, x in left.items() for b, y in right.items()}

    def multiply(self, left, right):
        result = {}
        for i, a in left.items():
            for j, b in right.items():
                add_scaled(result, self.basis_product(i, j), a*b)
        return result

    def act(self, vector, crossed):
        result = {}
        for (i, j, group_element), scalar in crossed.items():
            value = self.multiply_seed(self.multiply_seed({i: 1}, vector), {j: 1})
            if group_element:
                value = self.multiply_seed(self.reverse_vector(value), self.inner)
            add_scaled(result, value, scalar)
        return result

    def find_arrows(self):
        # In the QPA basis of C every path of length at least two lies in rad^2.
        lengths = [0 if word[0] <= 2 else len(word) for word in self.words]
        assert lengths == [0, 0, 1, 1, 1, 2, 2, 2, 2, 3]
        for s, left in enumerate(self.idempotents):
            for t, right in enumerate(self.idempotents):
                radical_square = Span()
                candidates = []
                for i, j, g in product(range(10), range(10), range(2)):
                    length = lengths[i] + lengths[j]
                    if length:
                        vector = self.multiply(self.multiply(left, {(i, j, g): 1}), right)
                        if length >= 2:
                            radical_square.add(vector, (i, j, g))
                        elif vector:
                            candidates.append(vector)
                for vector in candidates:
                    index = len(self.arrows)
                    if radical_square.add(vector, ('arrow', index))[0]:
                        self.arrows.append((self.labels[s], self.labels[t], f'b{index}'))
                        self.arrow_vectors.append(vector)
                        self.arrow_indices.append((s, t))

    def algebra_and_relations(self):
        algebra = qpa.PathAlgebra(FIELD, qpa.Quiver(self.labels, self.arrows))
        arrows = [algebra.generator(name) for _, _, name in self.arrows]
        spaces = defaultdict(Span)
        forbidden = []
        relations = []
        self.relations = []
        dimension = 0
        level = [(i, i, (), p) for i, p in enumerate(self.idempotents)]
        while level:
            next_level = []
            for source, target, word, vector in level:
                if any(word[-len(tip):] == tip for tip in forbidden):
                    continue
                independent, expression = spaces[source, target].add(vector, word)
                if independent:
                    dimension += 1
                    for index, (s, t) in enumerate(self.arrow_indices):
                        if s == target:
                            image = self.multiply(vector, self.arrow_vectors[index])
                            next_level.append((source, t, (*word, index), image))
                else:
                    forbidden.append(word)
                    coefficients = {word: 1}
                    add_scaled(coefficients, expression, -1)
                    relation = algebra.zero()
                    record = []
                    for path, coefficient in coefficients.items():
                        value = algebra.generator(self.labels[source])
                        for index in path:
                            value = value * arrows[index]
                        relation += value.scale_left(native(coefficient))
                        record.append([str(coefficient), [self.arrows[i][2] for i in path]])
                    relations.append(relation)
                    self.relations.append(record)
            level = next_level
        self.quotient = algebra.quotient(relations)
        assert int(self.quotient.dimension()) == dimension == 116

    def diagonal(self):
        spaces = []
        bases = []
        for idempotent in self.idempotents:
            space = Span()
            basis = []
            for i in range(10):
                vector = self.act({i: 1}, idempotent)
                if space.add(vector, len(basis))[0]:
                    basis.append(vector)
            spaces.append(space)
            bases.append(basis)
        dimensions = [len(basis) for basis in bases]
        actions = []
        for index, (s, t) in enumerate(self.arrow_indices):
            if not dimensions[s] or not dimensions[t]:
                continue
            matrix = []
            for vector in bases[s]:
                image = self.act(vector, self.arrow_vectors[index])
                remainder, coefficients = spaces[t].reduce(image)
                assert not remainder
                matrix.append([native(coefficients.get(i, 0)) for i in range(dimensions[t])])
            actions.append((self.arrows[index][2], matrix))
        return self.quotient.module_from_matrices(dimensions, actions)


def ext_rows(module, projectives, degrees):
    syzygy = module
    rows = []
    for _ in range(degrees):
        rows.append(syzygy.ext1_dimensions([module, *projectives]))
        syzygy = syzygy.first_syzygy()
    return rows


def verify_fold(algebra, sign):
    fold = OppositeFold(algebra, sign)
    mark = fold.diagonal()
    projectives = fold.quotient.indecomposable_projectives()
    initial = ext_rows(mark, projectives, 8)
    expected = [[0]*6 for _ in range(8)]
    expected[1][4 if sign == 1 else 5] = 1
    assert initial == expected
    witness = mark.nth_syzygy(2)
    shifted = ext_rows(witness, projectives, 8)
    assert shifted == [[1, 0, 0, 0, 0, 0], *[[0]*6 for _ in range(7)]]
    end = witness.endomorphism_algebra()
    radical_dimension = len(end.radical_basis_matrices)
    stable_dimension = witness.hom_dimension_to(witness) - len(witness.hom_factoring_through_projectives_to(witness))
    assert (end.dimension, radical_dimension) == ((10, 9) if sign == 1 else (12, 11))
    assert stable_dimension == 1 and not witness.is_projective
    # The scalar semisimple quotient makes the endomorphism algebra local.
    assert end.dimension - radical_dimension == 1
    expected_dimensions = [8, 8, 10, 3, 3] if sign == 1 else [6, 10, 10, 2, 4]
    assert witness.dimension_vector == expected_dimensions
    return {
        'sign': sign, 'dimension': 116, 'vertices': fold.labels, 'arrows': fold.arrows,
        'relations': fold.relations, 'mark_dimensions': mark.dimension_vector,
        'mark_matrices': [[[str(rational(x)) for x in row] for row in m] for m in mark.arrow_matrices],
        'mark_ext_self_and_projectives': initial, 'second_syzygy_dimensions': witness.dimension_vector,
        'second_syzygy_ext_self_and_projectives': shifted, 'endomorphism_dimension': end.dimension,
        'radical_dimension': radical_dimension, 'stable_endomorphism_dimension': stable_dimension,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    algebra = seed()
    enveloping = qpa.QuiverAlgebra.from_quotient_algebra(algebra).enveloping_algebra().quotient
    original = qpa.QuiverAlgebra.from_quotient_algebra(algebra).algebra_as_module_over_enveloping_algebra()
    actions = list(zip([a for _, _, a in enveloping.quiver.arrows], original.arrow_matrices, strict=True))
    diagonal = enveloping.module_from_matrices(original.dimension_vector, actions)
    original_rows = ext_rows(diagonal, enveloping.indecomposable_projectives(), 8)
    assert original_rows == [[1, 0, 0, 0, 0], [1, 0, 0, 0, 1], *[[0]*5 for _ in range(6)]]
    folds = [verify_fold(algebra, sign) for sign in [1, -1]]
    result = {
        'date': datetime.now().astimezone().isoformat(), 'field': 'QQ',
        'qpa_rust': version('qpa-rust'), 'python': platform.python_version(),
        'conventions': 'QPA right modules, row actions and paths in traversal order. Ext columns are self, then vertex projectives in vertex order.',
        'tested_degrees': list(range(1, 9)), 'seed_enveloping_diagonal_ext_rows': original_rows,
        'folds': folds, 'elapsed_seconds': round(time.monotonic()-start, 3),
    }
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'passed': True, 'dimensions': [f['dimension'] for f in folds], 'seconds': result['elapsed_seconds']}))


if __name__ == '__main__':
    main()
