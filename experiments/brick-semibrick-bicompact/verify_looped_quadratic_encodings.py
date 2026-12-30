"""Verify higher-endpoint looped quadratic encodings and their quotient obstruction.

Fixed fixtures, not a counterexample search. QPA performs all algebra and
module operations; the unrestricted claims have a separate mathematical proof.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from importlib.metadata import version
from pathlib import Path

import qpa


def specifications():
    return [
        ("one-free-generator", 1, []),
        ("dual-numbers", 1, [[(1, 0, 0)]]),
        ("two-free-generators", 2, []),
        ("commutative-two-generator", 2, [[(1, 0, 1), (-1, 1, 0)]]),
        ("two-generator-square-zero", 2, [[(1, i, j)] for i in range(2) for j in range(2)]),
        ("sklyanin-coefficients-1-2-3", 3, [
            [(1, 1, 2), (2, 2, 1), (3, 0, 0)],
            [(1, 2, 0), (2, 0, 2), (3, 1, 1)],
            [(1, 0, 1), (2, 1, 0), (3, 2, 2)],
        ]),
    ]


def zeros(rows, columns):
    return [[0] * columns for _ in range(rows)]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def presentation(field, m, quadratics):
    loops = ["j"] + [f"x{i}" for i in range(m)]
    quiver = qpa.Quiver(["source", "middle", "sink"],
                       [("source", "middle", "a")]
                       + [("middle", "middle", x) for x in loops]
                       + [("middle", "sink", "c")])
    path = qpa.PathAlgebra(field, quiver)
    relations = [path.generator(x) * path.generator(y) * path.generator(z)
                 for x in loops for y in loops for z in loops]
    relations += [path.generator("j") * path.generator(x) - path.generator(x) * path.generator("j")
                  for x in loops[1:]]
    for quadratic in quadratics:
        rel = path.zero()
        for coefficient, i, j in quadratic:
            rel = rel + (path.generator(f"x{i}") * path.generator(f"x{j}")).scale_left(field.element(coefficient))
        relations.append(rel)
    relations += [path.generator("a") * path.generator(x) * path.generator("c") for x in loops]
    algebra = path.quotient(relations)
    expected = 4*m*m + 7*m + 13 - 4*len(quadratics)
    assert int(algebra.dimension()) == expected
    return algebra


def encode(algebra, operators):
    n = len(operators[0])
    a = zeros(2*n, 3*n)
    c = zeros(3*n, n)
    j = zeros(3*n, 3*n)
    for i in range(n):
        a[i][i] = a[n+i][2*n+i] = c[2*n+i][i] = 1
        j[i][n+i] = j[n+i][2*n+i] = 1
    actions = [("a", a), ("j", j), ("c", c)]
    for h, operator in enumerate(operators):
        matrix = zeros(3*n, 3*n)
        for u in range(n):
            for v in range(n):
                matrix[u][n+v] = matrix[n+u][2*n+v] = operator[u][v]
        actions.append((f"x{h}", matrix))
    return algebra.module_from_integer_matrices([2*n, 3*n, n], actions)


def corner_quotient(field, m):
    loops = ["j"] + [f"x{i}" for i in range(m)]
    path = qpa.PathAlgebra(field, qpa.Quiver(["source", "middle"],
        [("source", "middle", "a")] + [("middle", "middle", x) for x in loops]))
    algebra = path.quotient([path.generator(x) * path.generator(y) for x in loops for y in loops])
    assert int(algebra.dimension()) == 2*m + 5
    return algebra


def quotient_upper(algebra, operators):
    m, n = len(operators), len(operators[0])
    a = zeros(m*n, (m+1)*n)
    j = zeros((m+1)*n, (m+1)*n)
    actions = []
    for i in range(m*n):
        a[i][i] = 1
    for h, operator in enumerate(operators):
        x = zeros((m+1)*n, (m+1)*n)
        for i in range(n):
            x[h*n+i][m*n+i] = 1
            for v in range(n):
                j[h*n+i][m*n+v] = operator[i][v]
        actions.append((f"x{h}", x))
    actions += [("a", a), ("j", j)]
    return algebra.module_from_integer_matrices([m*n, (m+1)*n], actions)


def payload(module):
    return {"dimension_vector": module.dimension_vector,
            "arrow_matrices_in_quiver_order": [
                [[str(x) for x in row] for row in matrix] for matrix in module.arrow_matrices]}


def run(field_name, field, spec):
    name, m, quadratics = spec
    algebra = presentation(field, m, quadratics)
    brick = encode(algebra, [[[0]]] * m)
    assert brick.hom_dimension_to(brick) == 1
    assert brick.ext1_dimension(brick) == m
    s0, sm, st = algebra.simple_modules()
    assert brick.top().isomorphic_to(qpa.MatrixModule.direct_sum([s0, s0]))
    assert brick.socle().isomorphic_to(st)
    assert brick.ext1_dimension(st) == 1
    quotient = algebra.module_from_integer_matrices([2, 2, 0],
        [("a", [[1, 0], [0, 0]]), ("j", [[0, 1], [0, 0]])])
    projection = brick.homomorphism_to(quotient,
        [identity(2), [[1, 0], [0, 1], [0, 0]], [[0]]])
    assert projection.cokernel().is_zero
    expected_kernel = algebra.module_from_integer_matrices([0, 1, 1], [("c", [[1]])])
    assert projection.kernel().isomorphic_to(expected_kernel)
    c_inflated = algebra.module_from_integer_matrices([1, 2, 0],
        [("a", [[1, 0]]), ("j", [[0, 1], [0, 0]])])
    assert quotient.isomorphic_to(qpa.MatrixModule.direct_sum([c_inflated, s0]))
    extension_checks = []
    nilpotent = [[0, 1], [0, 0]]
    for h in range(m):
        operators = [zeros(2, 2) for _ in range(m)]
        operators[h] = nilpotent
        extension = encode(algebra, operators)
        assert extension.hom_dimension_to(extension) == 2
        assert brick.hom_dimension_to(extension) == 1
        assert extension.hom_dimension_to(brick) == 1
        extension_checks.append({"nonzero_operator": h, **payload(extension)})
    noncommutative_check = None
    if name == "two-free-generators":
        module = encode(algebra, [[[0, 1], [0, 0]], [[0, 0], [1, 0]]])
        assert module.hom_dimension_to(module) == 1
        assert module.ext1_dimension(module) == 5
        noncommutative_check = {**payload(module), "end": 1, "self_ext1": 5}
    quotient_algebra = corner_quotient(field, m)
    c_brick = quotient_algebra.module_from_integer_matrices([1, 2],
        [("a", [[1, 0]]), ("j", [[0, 1], [0, 0]])])
    assert c_brick.hom_dimension_to(c_brick) == 1
    qs0, qsm = quotient_algebra.simple_modules()
    arrow_brick = quotient_algebra.module_from_integer_matrices([1, 1], [("a", [[1]])])
    assert c_brick.socle_inclusion().cokernel().isomorphic_to(arrow_brick)
    samples, modules = [], []
    for h in range(-1, m):
        parameter = [int(i == h) for i in range(m)]
        module = quotient_upper(quotient_algebra, [[[x]] for x in parameter])
        assert c_brick.hom_dimension_to(module) == 0
        assert c_brick.ext1_dimension(module) == 0
        assert module.hom_dimension_to(module) == 1
        assert module.ext1_dimension(module) == m
        assert module.socle().isomorphic_to(qsm)
        assert module.socle_inclusion().cokernel().isomorphic_to(qpa.MatrixModule.direct_sum([arrow_brick] * m))
        modules.append(module)
        samples.append({"parameters": parameter, "end": 1, "self_ext1": m,
                        "Hom_C_U": 0, "Ext1_C_U": 0, "socle_quotient_is_arrow_brick_power": True,
                        **payload(module)})
    linear_coefficient = 0 if field_name == "F3" else 1
    operators = [zeros(2, 2) for _ in range(m)]
    operators[0] = [[0, 1], [-1, -linear_coefficient]]
    module = quotient_upper(quotient_algebra, operators)
    assert c_brick.hom_dimension_to(module) == c_brick.ext1_dimension(module) == 0
    assert module.hom_dimension_to(module) == 2
    assert module.ext1_dimension(module) == 4*(m-1) + 2
    modules.append(module)
    hom = [[x.hom_dimension_to(y) for y in modules] for x in modules]
    assert hom == [[(2 if i == len(modules)-1 else 1) if i == j else 0
                   for j in range(len(modules))] for i in range(len(modules))]
    print(f"{field_name}: {name}, dim A={int(algebra.dimension())}, "
          f"self-Ext(B)={m}, {len(modules)} quotient upper modules", flush=True)
    return {"case": name, "m": m, "quadratic_relations": quadratics,
            "algebra_dimension": int(algebra.dimension()), "brick": payload(brick),
            "B_end": 1, "B_self_ext1": m, "B_top_is_two_source_simples": True,
            "B_socle_is_sink_simple": True, "Ext1_B_sink": 1,
            "quotient_module": payload(quotient), "quotient_is_C_plus_source_simple": True,
            "quotient_kernel": payload(expected_kernel), "extension_checks": extension_checks,
            "noncommutative_encoding_check": noncommutative_check,
            "quotient_algebra_dimension": int(quotient_algebra.dimension()),
            "scalar_uppers": samples,
            "degree_two_upper": {"polynomial_coefficients_ascending": [1, linear_coefficient, 1],
                                 "end": 2, "self_ext1": 4*(m-1)+2, **payload(module)},
            "upper_hom_matrix": hom}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--pilot", action="store_true")
    args = parser.parse_args()
    fields = [("Q", qpa.Field.rational()), ("F2", qpa.Field.prime(2)), ("F3", qpa.Field.prime(3))]
    specs = specifications()
    if args.pilot:
        fields, specs = fields[:1], specs[1:2]
    result = {"backend": "qpa-rust", "version": version("qpa-rust"),
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "module_side": "right", "path_order": "traversal", "pilot": args.pilot,
              "fields": {}}
    for field_name, field in fields:
        result["fields"][field_name] = [run(field_name, field, spec) for spec in specs]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
