"""Test eight small local replacements for a length-two intersection jet over Q."""

import argparse
from importlib.metadata import version
from itertools import combinations, product
import json
from pathlib import Path

from flint import fmpq_mat
import qpa


SPECS = [
    ("k", 1, 0, "injective", None),
    ("P1", 1, 2, "projective", None),
    ("I1", 2, 1, "injective", None),
    ("P2", 2, 3, "projective", None),
    ("I2", 3, 2, "injective", None),
    ("R1(1)", 1, 1, "regular", 1),
    ("R2(1)", 2, 2, "regular", 1),
    ("R2(0)", 2, 2, "regular", 0),
]


def local_modules():
    quiver = qpa.Quiver(["p"], [("p", "p", name) for name in ["x", "y"]])
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    local = path.quotient(
        [path.generator(i) * path.generator(j) for i, j in product("xy", repeat=2)]
    )
    modules, lengths, annihilator_dims = [], [], []
    for _, top, socle, family, parameter in SPECS:
        length = top + socle
        x = [[0] * length for _ in range(length)]
        y = [[0] * length for _ in range(length)]
        for i in range(min(top, socle)):
            x[i][top + i] = 1
        if family == "projective":
            for i in range(top):
                y[i][top + i + 1] = 1
        elif family == "injective":
            for i in range(socle):
                y[i + 1][top + i] = 1
        else:
            for i in range(top):
                y[i][top + i] = parameter
                if i + 1 < socle:
                    y[i][top + i + 1] = 1
        modules.append(
            local.module_from_integer_matrices([length], [("x", x), ("y", y)])
        )
        lengths.append(length)
        annihilator_dims.append(length - fmpq_mat(y).rank())
    hom = [[len(m.hom_basis_to(n)) for n in modules] for m in modules]
    return hom, lengths, annihilator_dims


def raw_cartan(hom, lengths, annihilator_dims, sub):
    size = 7 + len(sub)
    zero = [[0] * size for _ in range(size)]
    one = [[0] * size for _ in range(size)]
    old = [[1, 3, 6], [0, 1, 3], [0, 0, 1]]
    proper_cols = [[2, 1, 0], [3, 2, 1], [4, 2, 0], [5, 3, 1]]
    proper_cols += [[lengths[i]] * 3 for i in sub]
    for i, j in product(range(3), repeat=2):
        zero[i][j] = old[i][j]
        one[i][j] = old[j][i]
    for j, column in enumerate(proper_cols, start=3):
        for i, value in enumerate(column):
            zero[i][j] = one[j][i] = value
    for j in (3, 5):
        zero[j][j] = zero[j + 1][j + 1] = 1
        zero[j][j + 1] = 2
    for j, idx in enumerate(sub, start=7):
        for i in range(3, 7):
            zero[i][j] = annihilator_dims[idx]
        for i, other in enumerate(sub, start=7):
            zero[i][j] = hom[other][idx]
    return fmpq_mat(zero), fmpq_mat(one)


def jet(matrix, derivative, order):
    if order == 1:
        return matrix
    size = matrix.nrows()
    result = fmpq_mat(2 * size, 2 * size)
    for i, j in product(range(size), repeat=2):
        result[i, j] = result[i + size, j + size] = matrix[i, j]
        result[i, j + size] = derivative[i, j]
    return result


def stacked_rank(left, right):
    return fmpq_mat(left.tolist() + right.tolist()).rank()


def run():
    hom, lengths, annihilator_dims = local_modules()
    ordinary_failures, singular_tests, survivors = 0, [], []
    for count in range(1, len(SPECS) + 1):
        for sub in combinations(range(len(SPECS)), count):
            G = fmpq_mat([[hom[i][j] for j in sub] for i in sub])
            if G.det():
                d = fmpq_mat([[lengths[i]] for i in sub])
                s = fmpq_mat([[annihilator_dims[i]] for i in sub])
                w = G.inv() * d
                if d + G.transpose() * w != 2 * s or (s.transpose() * w)[0, 0] != 2:
                    ordinary_failures += 1
                    continue
            else:
                zero, one = raw_cartan(hom, lengths, annihilator_dims, sub)
                value = zero - one
                for order in (1, 2):
                    a = jet(value, one, order)
                    b = jet(value.transpose(), -one.transpose(), order)
                    ranks = [a.rank(), b.rank(), stacked_rank(a, b)]
                    if ranks[2] > max(ranks[:2]):
                        singular_tests.append(
                            {
                                "names": [SPECS[i][0] for i in sub],
                                "order": order,
                                "ranks": ranks,
                            }
                        )
                        break
                else:
                    survivors.append(sub)
                continue
            survivors.append(sub)
    assert ordinary_failures == 252 and len(singular_tests) == 3 and not survivors
    return {
        "qpa-rust": version("qpa-rust"),
        "python-flint": version("python-flint"),
        "field": "Q",
        "modules": [s[0] for s in SPECS],
        "hom": hom,
        "lengths": lengths,
        "annihilator_dims": annihilator_dims,
        "regular_G_failures": ordinary_failures,
        "singular_G_failures": singular_tests,
        "surviving_subsets": survivors,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = json.dumps(run(), indent=2) + "\n"
    if args.output:
        args.output.write_text(result)
    else:
        print(result, end="")
