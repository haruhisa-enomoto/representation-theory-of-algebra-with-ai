"""Search the full automorphism orbit of Claude's local rigid module over GF(2)."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import mutually_orthogonal, self_orthogonal_closure  # noqa: E402


def add(prime, *matrices):
    rows = len(matrices[0])
    columns = len(matrices[0][0])
    return [
        [
            sum(matrix[row][column] for matrix in matrices) % prime
            for column in range(columns)
        ]
        for row in range(rows)
    ]


def scale(prime, coefficient, matrix):
    return [[coefficient * entry % prime for entry in row] for row in matrix]


def multiply(prime, left, right):
    return [
        [
            sum(left[row][middle] * right[middle][column] for middle in range(len(right)))
            % prime
            for column in range(len(right[0]))
        ]
        for row in range(len(left))
    ]


def transpose(matrix):
    return [list(column) for column in zip(*matrix)]


def all_words(generators, length):
    words = []

    def extend(element, depth):
        if depth == length:
            words.append(element)
            return
        for generator in generators:
            extend(generator if element is None else element * generator, depth + 1)

    extend(None, 0)
    return words


def build(prime):
    field = qpa.Field.prime(prime)
    parent = qpa.PathAlgebra(field, qpa.Quiver(["v"], [("v", "v", "x"), ("v", "v", "y")]))
    x = parent.generator("x")
    y = parent.generator("y")
    quotient = parent.quotient([x * x - y * y, x * y, *all_words((x, y), 4)])
    if int(quotient.dimension()) != 5:
        raise RuntimeError(f"unexpected algebra dimension {quotient.dimension()}")
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    return field, quotient, algebra


X = [
    [0, 1, 0, 0, 0],
    [0, 0, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
]
Y = [
    [0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 0, 0, 0],
]


def linear_parts(prime):
    for a, b, c, d in itertools.product(range(prime), repeat=4):
        if (a * d - b * c) % prime == 0:
            continue
        if b * c % prime != 0:
            continue
        if (a * c + b * d) % prime != 0:
            continue
        if (a * a + b * b - c * c - d * d) % prime != 0:
            continue
        if (a * b - c * d) % prime != 0:
            continue
        yield a, b, c, d


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=2)
    args = parser.parse_args()
    prime = args.prime
    field, quotient, algebra = build(prime)
    z = multiply(prime, X, X)
    w = multiply(prime, Y, X)
    modules = []
    labels = []
    automorphisms = 0
    for linear in linear_parts(prime):
        a, b, c, d = linear
        for p, q, r, s in itertools.product(range(prime), repeat=4):
            automorphisms += 1
            x_action = add(
                prime,
                scale(prime, a, X),
                scale(prime, b, Y),
                scale(prime, p, z),
                scale(prime, q, w),
            )
            y_action = add(
                prime,
                scale(prime, c, X),
                scale(prime, d, Y),
                scale(prime, r, z),
                scale(prime, s, w),
            )
            module = algebra.right_module_over_path_algebra_with_dimensions(
                [5],
                [
                    ("x", [[field.element(entry, 1) for entry in row] for row in x_action]),
                    ("y", [[field.element(entry, 1) for entry in row] for row in y_action]),
                ],
            )
            if module is None:
                raise RuntimeError((linear, p, q, r, s, "twist violates relations"))
            if not module.is_indecomposable:
                raise RuntimeError((linear, p, q, r, s, "twist became decomposable"))
            if any(module.isomorphic_to(old) for old in modules):
                continue
            modules.append(module)
            labels.append((linear, p, q, r, s))

    closures = []
    for label, module in zip(labels, modules):
        closure = self_orthogonal_closure(module, 400, 2048)
        if closure.status != "certified":
            raise RuntimeError((label, closure.status))
        closures.append(closure)

    dual = algebra.right_module_over_path_algebra_with_dimensions(
        [5],
        [
            (
                "x",
                [
                    [field.element(entry, 1) for entry in row]
                    for row in transpose(Y)
                ],
            ),
            (
                "y",
                [
                    [field.element(entry, 1) for entry in row]
                    for row in transpose(X)
                ],
            ),
        ],
    )
    if dual is None or not dual.is_indecomposable:
        raise RuntimeError("failed to construct the canonical dual")
    dual_closure = self_orthogonal_closure(dual, 400, 2048)
    if dual_closure.status != "certified":
        raise RuntimeError(("dual", dual_closure.status))
    module = modules[0]
    module_closure = closures[0]

    directional_ext1 = []
    compatible_pairs = []
    for left, right in itertools.combinations(range(len(modules)), 2):
        forward = modules[left].ext1(modules[right]).dimension
        backward = modules[right].ext1(modules[left]).dimension
        directional_ext1.append((forward, backward))
        if forward == backward == 0 and mutually_orthogonal(
            modules[left], closures[left], modules[right], closures[right]
        ):
            compatible_pairs.append((left, right))

    result = {
        "field": f"GF({prime})",
        "algebra_dimension": int(quotient.dimension()),
        "rank": len(quotient.simple_modules()),
        "linear_parts": list(linear_parts(prime)),
        "automorphisms": automorphisms,
        "twist_isomorphism_types": len(modules),
        "labels": labels,
        "directional_ext1_distribution": {
            str(pair): directional_ext1.count(pair) for pair in sorted(set(directional_ext1))
        },
        "compatible_pairs": compatible_pairs,
        "dual": {
            "module_is_projective": module.is_projective,
            "module_is_injective": module.is_injective,
            "dual_is_projective": dual.is_projective,
            "dual_is_injective": dual.is_injective,
            "module_isomorphic_to_injective": any(
                module.isomorphic_to(injective)
                for injective in quotient.indecomposable_injectives()
            ),
            "dual_isomorphic_to_projective": any(
                dual.isomorphic_to(projective)
                for projective in quotient.indecomposable_projectives()
            ),
            "isomorphic_to_module": dual.isomorphic_to(module),
            "hom_module_to_dual": len(module.hom_basis_to(dual)),
            "hom_dual_to_module": len(dual.hom_basis_to(module)),
            "ext1_module_to_dual": module.ext1(dual).dimension,
            "ext1_dual_to_module": dual.ext1(module).dimension,
            "module_closure_ext1_to_dual": [
                part.ext1(dual).dimension for part in module_closure.types
            ],
            "dual_closure_ext1_to_module": [
                part.ext1(module).dimension for part in dual_closure.types
            ],
        },
        "witness": bool(compatible_pairs),
    }
    print(json.dumps(result), flush=True)
    if compatible_pairs:
        left, right = compatible_pairs[0]
        total = qpa.MatrixModule.direct_sum([modules[left], modules[right]])
        if total is None:
            raise RuntimeError("failed to form direct sum")
        closure = self_orthogonal_closure(total, 1200, 8192)
        print(json.dumps({"direct_sum_closure": closure.status}), flush=True)
        if closure.status == "certified":
            print("CERTIFIED-WITNESS", flush=True)


if __name__ == "__main__":
    main()
