"""Euler pairings and cyclic Serre ranks of the ordinary signed ARC window."""

import argparse
import json
import platform

import numpy as np
import sympy as sp


class Window:
    """Apply the upper triangular Euler form in the projective basis."""

    def __init__(self, ordinary, prime):
        self.ordinary = ordinary
        self.prime = prime
        self.root = 28
        self.sink = 0
        paths = np.eye(6, dtype=np.int64)
        arrows = np.array([[6, 7], [10, 13]])
        relations = np.array([[10, 14], [20, 23]])
        paths[2:4, :2] = arrows.T
        paths[4:6, 2:4] = arrows.T
        paths[4:6, :2] = relations.T
        full = np.kron(paths, paths)
        punctured = full.copy()
        punctured[self.root, self.sink] -= 1
        self.paths = punctured
        self.full = full.T % prime
        self.punctured = punctured.T % prime
        self.inverse_full = self.integer_inverse(full.T)
        self.inverse_punctured = self.integer_inverse(punctured.T)

    def integer_inverse(self, matrix):
        inverse = sp.Matrix(matrix.tolist()).inv()
        assert all(value.is_Integer for value in inverse)
        return np.array(inverse.applyfunc(lambda x: int(x) % self.prime), dtype=np.int64)

    def endpoint_map(self, vector, transpose):
        p = self.root
        paths = self.paths.T if transpose else self.paths
        image = np.zeros_like(vector)
        image[:, p] = paths @ vector[:, p]
        if not self.ordinary:
            image[:, p] -= paths.T @ vector[:, p]
            image[p, :] -= paths.T @ vector[p, :]
        return image % self.prime

    def across_middle(self, endpoints, middle, transpose):
        p = self.root
        paths = self.paths if transpose else self.paths.T
        first, second = middle
        image = np.zeros_like(endpoints)
        image[:, p] = paths @ first
        image[p, :] += paths @ second
        return image % self.prime

    def into_middle(self, endpoints, transpose):
        p = self.root
        paths = self.paths if transpose else self.paths.T
        return paths @ endpoints[:, p] % self.prime, paths @ endpoints[p, :] % self.prime

    def gram(self, vector, transpose=False, inverse=False):
        prime = self.prime
        full = self.inverse_full if inverse else self.full
        punctured = self.inverse_punctured if inverse else self.punctured
        if transpose:
            full, punctured = full.T, punctured.T
        first, last, *middle = vector
        if transpose:
            first, last = last, first
        left, right = (punctured, full) if transpose else (full, punctured)

        def first_diagonal(value):
            return left @ value @ right.T % prime

        def last_diagonal(value):
            return right @ value @ left.T % prime

        if inverse:
            last_image = last_diagonal(last)
            first = first - self.endpoint_map(last_image, transpose)
            if self.ordinary:
                correction = self.into_middle(last_image, transpose)
                middle_image = tuple(
                    punctured @ (term - delta) % prime for term, delta in zip(middle, correction)
                )
                first = first - self.across_middle(first, middle_image, transpose)
            else:
                middle_image = ()
            first_image = first_diagonal(first)
        else:
            first_image = first_diagonal(first) + self.endpoint_map(last, transpose)
            if self.ordinary:
                first_image += self.across_middle(first, middle, transpose)
                correction = self.into_middle(last, transpose)
                middle_image = tuple(
                    (punctured @ term + delta) % prime for term, delta in zip(middle, correction)
                )
            else:
                middle_image = ()
            first_image %= prime
            last_image = last_diagonal(last)

        if transpose:
            first_image, last_image = last_image, first_image
        return first_image, last_image, *middle_image

    def mark(self, height):
        n = height
        dimensions = np.array([5 + 7*n, 10 + 11*n, 5 + 7*n, 10 + 12*n, 1, n], dtype=np.int64)
        product = np.kron(dimensions, dimensions)
        punctured = product.copy()
        punctured[self.sink] -= 1
        first = self.inverse_full @ product % self.prime
        second = self.inverse_punctured @ punctured % self.prime
        left = np.outer(first, second) % self.prime
        right = np.outer(second, first) % self.prime
        if self.ordinary:
            return left, right, -right[:, self.root], -right[self.root, :]
        return left, right

    def serre(self, vector):
        return self.gram(self.gram(vector, transpose=True), inverse=True)

    def secondary_pairing(self, mark):
        dual = self.gram(mark)
        return int(sum(np.sum(x*y) for x, y in zip(self.serre(mark), dual)) % self.prime)

    def cyclic_rank(self, mark):
        pivots = {}
        current = mark
        for degree in range(1 + sum(term.size for term in mark)):
            row = np.concatenate([term.ravel() % self.prime for term in current])
            while row.any():
                column = int(np.flatnonzero(row)[0])
                coefficient = int(row[column])
                if column not in pivots:
                    pivots[column] = row * pow(coefficient, -1, self.prime) % self.prime
                    break
                row[column:] = (row[column:] - coefficient * pivots[column][column:]) % self.prime
            else:
                return degree
            current = self.serre(current)
        raise AssertionError("Cyclic span exceeded the ambient dimension")


def pivot_columns(matrix, prime):
    matrix = matrix.copy() % prime
    pivots = []
    for column in range(matrix.shape[1]):
        row = len(pivots)
        choices = np.flatnonzero(matrix[row:, column])
        if not len(choices):
            continue
        selected = row + choices[0]
        matrix[[row, selected]] = matrix[[selected, row]]
        matrix[row] = matrix[row] * pow(int(matrix[row, column]), -1, prime) % prime
        coefficients = matrix[:, column].copy()
        coefficients[row] = 0
        matrix = (matrix - np.outer(coefficients, matrix[row])) % prime
        pivots.append(column)
        if len(pivots) == matrix.shape[0]:
            break
    return pivots


def admissible_quotients():
    prime = 101
    window = Window(False, prime)
    side = window.paths.shape[0]
    size = 2 * side**2
    deleted = [window.root * side + j for j in range(side) if j != window.root]
    kept = np.ones(size, dtype=bool)
    kept[deleted] = False

    def flatten(parts):
        return np.concatenate([part.ravel() for part in parts])

    def gram(vector, transpose=False, inverse=False):
        parts = tuple(part.reshape(side, side) for part in np.split(vector, 2))
        return flatten(window.gram(parts, transpose=transpose, inverse=inverse))

    unit_vectors = np.zeros((len(deleted), size), dtype=np.int64)
    unit_vectors[np.arange(len(deleted)), deleted] = 1
    to_cut = np.column_stack([gram(v) for v in unit_vectors])
    from_cut = np.column_stack([gram(v, transpose=True) for v in unit_vectors])
    block = to_cut[deleted, :]
    block_inverse = np.array(sp.Matrix(block.tolist()).inv_mod(prime), dtype=np.int64)

    def quotient_gram(vector, transpose=False, inverse=False):
        padded = np.zeros(size, dtype=np.int64)
        padded[kept] = vector
        result = gram(padded, transpose=transpose, inverse=inverse)
        if not inverse:
            rows = from_cut if transpose else to_cut
            middle = block_inverse.T if transpose else block_inverse
            result = (result - rows @ (middle @ result[deleted] % prime)) % prime
        return result[kept]

    marks = [flatten(window.mark(n)) for n in range(1, 6)]
    quotient_moments = []
    for mark in marks:
        vector = mark[kept]
        direct = quotient_gram(vector)
        assert np.array_equal(quotient_gram(direct, inverse=True), vector)
        dual = quotient_gram(quotient_gram(vector, transpose=True), inverse=True)
        quotient_moments.append(int(dual @ direct % prime))
    assert quotient_moments == [16, 21, 77, 81, 98]

    serre = [gram(gram(v, transpose=True), inverse=True) for v in marks]
    inverse_serre = [gram(gram(v), transpose=True, inverse=True) for v in marks]
    moments = np.array([[v @ gram(w) % prime for w in marks] for v in serre])
    left = np.array([gram(v, transpose=True)[deleted] for v in marks])
    right = np.array([gram(v)[deleted] for v in inverse_serre])
    left_indices = pivot_columns(left, prime)
    right_indices = pivot_columns(right, prime)

    def difference(values):
        return (values[1:, 1:] - values[:-1, :-1]).ravel() % prime

    columns = [difference(np.outer(left[:, i], right[:, j]))
               for i in left_indices for j in right_indices]
    constraint = np.column_stack(columns)
    target = difference(moments)
    witness = np.array([0, 1, 0, 0, 40, 43, 94, 63,
                        11, 41, 53, 46, 57, 52, 85, 56])
    assert np.all(witness @ constraint % prime == 0)
    evaluation = int(witness @ target % prime)
    assert evaluation == 97
    ranks = [len(pivot_columns(matrix, prime)) for matrix in
             (left, right, constraint, np.column_stack((constraint, target)))]
    assert ranks == [3, 4, 12, 13]
    return {"prime": prime, "deleted_vertices": len(deleted), "heights": list(range(1, 6)),
            "quotient_secondary_pairings": quotient_moments,
            "factor_constraint_and_augmented_ranks": ranks,
            "row_witness": witness.tolist(), "witness_evaluation": evaluation,
            "python": platform.python_version(), "numpy": np.__version__, "sympy": sp.__version__}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--admissible-quotients", action="store_true")
    if parser.parse_args().admissible_quotients:
        print(json.dumps(admissible_quotients(), indent=2))
        return
    output = {"python": platform.python_version(), "numpy": np.__version__, "sympy": sp.__version__}
    for ordinary, name in [(False, "signed"), (True, "ordinary")]:
        window = Window(ordinary, 101)
        for transpose in [False, True]:
            mark = window.mark(2)
            recovered = window.gram(window.gram(mark, transpose), transpose, inverse=True)
            assert all(np.array_equal((a-b) % 101, np.zeros_like(a)) for a, b in zip(mark, recovered))
        pairings = [window.secondary_pairing(window.mark(n)) for n in range(6)]
        window = Window(ordinary, 3)
        ranks = [window.cyclic_rank(window.mark(n)) for n in [1, 2]]
        assert pairings == [31, 100, 95, 37, 79, 41]
        assert ranks == ([259, 241] if ordinary else [231, 225])
        output[name] = {"secondary_mod_101_at_0_to_5": pairings, "cyclic_rank_mod_3_at_1_and_2": ranks}
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
