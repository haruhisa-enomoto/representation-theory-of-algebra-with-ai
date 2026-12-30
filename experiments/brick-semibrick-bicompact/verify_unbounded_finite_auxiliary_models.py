"""Check the matrix certificates for unbounded brick-finite auxiliary models.

QPA performs all algebra, module, Hom, Ext and cokernel computations.
The all-length brick classification and characteristic-free arguments are
in the accompanying note; this audit has the explicit finite scope below.
"""

from __future__ import annotations

import argparse
import json
from importlib.metadata import version
from pathlib import Path

import qpa


def hom_dim(source, target):
    return len(source.hom_basis_to(target) or [])


def units(length, dimension):
    matrices = []
    for i in range(length - 1):
        matrix = [[0] * dimension for _ in range(dimension)]
        if i + 1 < dimension:
            matrix[i][i + 1] = 1
        matrices.append(matrix)
    return matrices


def local_algebra(field, length):
    parent = qpa.PathAlgebra(field, qpa.Quiver(
        ["v"], [("v", "v", f"x{i}") for i in range(length - 1)]))
    x = [parent.generator(f"x{i}") for i in range(length - 1)]
    return parent.quotient([
        x[i] * x[j] for i in range(length - 1)
        for j in range(length - 1) if j != i + 1])


def auxiliary_algebra(field, length):
    parent = qpa.PathAlgebra(field, qpa.Quiver(
        ["s", "v"], [("s", "v", "q")]
        + [("v", "v", f"x{i}") for i in range(length - 1)]))
    x = [parent.generator(f"x{i}") for i in range(length - 1)]
    q = parent.generator("q")
    return parent.quotient([
        x[i] * x[j] for i in range(length - 1)
        for j in range(length - 1) if j != i + 1]
        + [q * x[i] for i in range(1, length - 1)])


def ambient_algebra(field, length):
    parent = qpa.PathAlgebra(field, qpa.Quiver(
        ["v", "u"], [("v", "v", "y"), ("v", "u", "a")]
        + [("u", "v", f"b{i}") for i in range(1, length - 1)]))
    a, y = parent.generator("a"), parent.generator("y")
    b = [parent.generator(f"b{i}") for i in range(1, length - 1)]
    x = [y] + [a * arrow for arrow in b]
    # Multiplication is in traversal order throughout.
    relations = [y * x[j] for j in range(length - 1) if j != 1]
    relations += [b[i - 1] * x[j] for i in range(1, length - 1)
                  for j in range(length - 1) if j != i + 1]
    return parent.quotient(relations)


def audit_length(field, length):
    gamma = local_algebra(field, length)
    assert int(gamma.dimension()) == 1 + length * (length - 1) // 2
    simple = gamma.simple_modules()[0]
    quotients = [gamma.module_from_integer_matrices(
        [i], [(f"x{j}", matrix)
              for j, matrix in enumerate(units(length, i))])
        for i in range(1, length + 1)]
    end_dims = [hom_dim(module, module) for module in quotients]
    assert end_dims == [1] + [2] * (length - 1)
    target = quotients[-1]
    relation_count = target.ext1(simple).dimension
    assert relation_count == length - 2
    assert target.radical_series() == [[1]] * length

    auxiliary = auxiliary_algebra(field, length)
    assert int(auxiliary.dimension()) == 2 + length * (length + 1) // 2
    source_simple, old_simple = auxiliary.simple_modules()
    bricks = [old_simple, source_simple]
    for i in range(1, length + 1):
        bricks.append(auxiliary.module_from_integer_matrices(
            [1, i], [("q", [[1] + [0] * (i - 1)])]
            + [(f"x{j}", matrix)
               for j, matrix in enumerate(units(length, i))]))
    hom = [[hom_dim(m, n) for n in bricks] for m in bricks]
    expected = [[int(i == j) if j < 2 else 1
                 for j in range(length + 2)] if i == 0 else
                [0] + [int(i >= j) for j in range(1, length + 2)]
                for i in range(length + 2)]
    assert hom == expected
    assert auxiliary.indecomposable_projectives()[0].dimension_vector == [1, length]

    ambient = ambient_algebra(field, length)
    assert int(ambient.dimension()) == 3 + 2 * (length - 1) ** 2
    z, upper = ambient.simple_modules()
    lower = ambient.module_from_integer_matrices(
        [1, 1], [("y", [[0]]), ("a", [[1]])]
        + [(f"b{i}", [[0]]) for i in range(1, length - 1)])
    identity = [[int(i == j) for j in range(length)]
                for i in range(length)]
    x = units(length, length)
    approximation = ambient.module_from_integer_matrices(
        [length, length], [("y", x[0]), ("a", identity)]
        + [(f"b{i}", x[i]) for i in range(1, length - 1)])
    g = upper.homomorphism_to(approximation, [
        [[field.element(0)] * length],
        [[field.element(1)] + [field.element(0)] * (length - 1)]])
    assert g.is_injective
    assert hom_dim(g.cokernel(), g.cokernel()) == 1
    assert hom_dim(approximation, approximation) == 2
    assert hom_dim(upper, approximation) == 2
    assert hom_dim(upper, lower) == 1
    assert hom_dim(lower, upper) == 0
    assert lower.ext1(upper).dimension == 0
    assert upper.ext1(upper).dimension == 0
    assert upper.ext1(z).dimension == relation_count

    parameter_hom = None
    if length >= 4:
        family = [ambient.module_from_integer_matrices(
            [1, 1], [("y", [[0]]), ("a", [[0]])]
            + [(f"b{i}", [[1 if i == 1 else parameter if i == 2 else 0]])
               for i in range(1, length - 1)]) for parameter in (0, 1)]
        parameter_hom = [[hom_dim(m, n) for n in family] for m in family]
        assert parameter_hom == [[1, 0], [0, 1]]

    return {"length": length, "gamma_dimension": int(gamma.dimension()),
            "auxiliary_dimension": int(auxiliary.dimension()),
            "ambient_dimension": int(ambient.dimension()),
            "quotient_endomorphism_dimensions": end_dims,
            "target_relation_count": relation_count,
            "brick_order": ["old_simple", "source_simple"]
                           + [f"M{i}" for i in range(1, length + 1)],
            "displayed_brick_hom_matrix": hom,
            "ambient_approximation_dimension": approximation.dimension_vector,
            "ambient_upper_to_quotient_ext1_dimension": upper.ext1(z).dimension,
            "parameter_values": [0, 1] if length >= 4 else [],
            "parameter_family_hom_matrix": parameter_hom}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    result = {"engine": "QPA Rust Python binding", "package": "qpa-rust",
              "version": version("qpa-rust"), "module_side": "right",
              "path_product": "traversal order",
              "scope": "Lengths 2 through 6 over GF(2) and GF(5); all-length proofs are separate",
              "fields": [{"characteristic": p,
                          "lengths": [audit_length(qpa.Field.prime(p), a)
                                      for a in range(2, 7)]} for p in (2, 5)]}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Passed lengths 2 through 6 over GF(2) and GF(5); wrote {args.output}")


if __name__ == "__main__":
    main()
