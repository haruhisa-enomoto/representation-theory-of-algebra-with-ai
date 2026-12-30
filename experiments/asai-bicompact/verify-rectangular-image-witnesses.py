"""Check finite witnesses for two incompatible direct-sum decompositions over Q."""

import json
from functools import reduce
from importlib.metadata import version
from operator import add

import qpa


VERTICES = ["o", "h", "z"]


def quivers(p, q):
    first = [f"a{j}" for j in range(1, p + 1)] + ["astar"]
    last = [f"b{i}" for i in range(q + 1)]
    arrows = [("o", "h", a) for a in first] + [("h", "z", b) for b in last]
    zero_paths = [("astar", "b0")] + [(a, b) for a in first[:-1] for b in last[1:]]
    field = qpa.Field.rational()
    parent = qpa.PathAlgebra(field, qpa.Quiver(VERTICES, arrows))
    gen = parent.generator
    base = parent.quotient([gen(a) * gen(b) for a, b in zero_paths])

    doubled_vertices = [layer + v for layer in ("x", "y") for v in VERTICES]
    doubled_arrows = [(layer + u, layer + v, layer + a)
                      for layer in ("x", "y") for u, v, a in arrows]
    doubled_arrows += [("x" + v, "y" + v, "f" + v) for v in VERTICES]
    parent = qpa.PathAlgebra(field, qpa.Quiver(doubled_vertices, doubled_arrows))
    gen = parent.generator
    relations = [gen(layer + a) * gen(layer + b)
                 for layer in ("x", "y") for a, b in zero_paths]
    relations += [gen("x" + a) * gen("f" + v) - gen("f" + u) * gen("y" + a)
                  for u, v, a in arrows]
    doubled = parent.quotient(relations)
    assert int(base.dimension()) == 2 * p + 2 * q + 5
    assert int(doubled.dimension()) == 3 * int(base.dimension())
    return base.as_quiver_algebra(), doubled.as_quiver_algebra(), first, last


def base_tests(base, first, last):
    projective_o, projective_h, _ = base.indecomposable_projectives()
    _, injective_h, injective_z = base.indecomposable_injectives()
    first_basis = projective_h.hom_basis_to(projective_o)
    last_basis = injective_z.hom_basis_to(injective_h)
    assert len(first_basis) == len(first) and len(last_basis) == len(last)
    target = qpa.MatrixModule.direct_sum([projective_o] * len(first))
    source = qpa.MatrixModule.direct_sum([injective_z] * len(last))
    column = [a.compose(i) for a, i in zip(first_basis, target.direct_sum_inclusions(), strict=True)]
    row = [r.compose(b) for r, b in zip(source.direct_sum_projections(), last_basis, strict=True)]
    middle_simple = base.module_from_integer_matrices([0, 1, 0], [])
    return ([reduce(add, column).cokernel(), middle_simple],
            [middle_simple, reduce(add, row).kernel()])


def unit_row(size, position):
    return [int(i == position) for i in range(size)]


def finite_modules(base, first, last):
    p, q = len(first) - 1, len(last) - 1
    inclusions = [(a, [unit_row(p + 1, j)]) for j, a in enumerate(first)]
    projections = [(b, [[v] for v in unit_row(q + 1, i)]) for i, b in enumerate(last)]
    make = base.module_from_integer_matrices
    truncated_source = make([1, p + 1, 0], inclusions)
    truncated_sink = make([0, q + 1, 1], projections)

    # For the source witness the d_i are the q coordinate forms, c_1=d_1.
    top_actions = projections + [
        ("a1", [[int(i == 0)] + [0] * q for i in range(q)]),
        ("astar", [unit_row(q + 1, i + 1) for i in range(q)]),
    ]
    # For the target witness the c_j are the p coordinate vectors, d_1=c_1.
    bottom_actions = inclusions + [
        ("b0", [unit_row(p, j) for j in range(p)] + [[0] * p]),
        ("b1", [[0] * p for _ in range(p)] + [unit_row(p, 0)]),
    ]
    return (truncated_source, truncated_sink, make([q, q + 1, 1], top_actions),
            make([1, p + 1, p], bottom_actions))


def verify(p, q):
    base, doubled, first, last = quivers(p, q)
    lower_tests, upper_tests = base_tests(base, first, last)
    truncated_source, truncated_sink, top, bottom = finite_modules(base, first, last)

    def pure(module, layer):
        dims = module.dimension_vector
        dimensions = dims + [0] * 3 if layer == "x" else [0] * 3 + dims
        blocks = []
        for name, matrix in zip(first + last, module.arrow_matrices, strict=True):
            source, target = (0, 1) if name in first else (1, 2)
            if dims[source] and dims[target]:
                blocks.append((layer + name, matrix))
        return doubled.module_from_matrices(dimensions, blocks)

    lower = [pure(m, "y") for m in lower_tests] + [pure(truncated_source, "x")]
    upper = [pure(n, "x") for n in upper_tests] + [pure(truncated_sink, "y")]
    top, bottom = pure(top, "x"), pure(bottom, "y")

    def hom(sources, targets):
        return sum(m.hom_dimension_to(n) for m in sources for n in targets)

    dimensions = {"cross": hom(lower, upper), "lower_to_top": hom(lower, [top]),
                  "top_to_upper": hom([top], upper), "lower_to_bottom": hom(lower, [bottom]),
                  "bottom_to_upper": hom([bottom], upper)}
    assert all(d == 0 for d in dimensions.values())
    return {"p": p, "q": q, "algebra_dimension": 3 * (2 * p + 2 * q + 5),
            "source_witness": top.dimension_vector, "target_witness": bottom.dimension_vector,
            "hom_dimensions": dimensions}


if __name__ == "__main__":
    print(json.dumps({"qpa_rust": version("qpa-rust"), "field": "Q",
                      "vertex_order": ["xo", "xh", "xz", "yo", "yh", "yz"],
                      "cases": [verify(p, q) for p, q in [(1, 2), (2, 1), (2, 2), (2, 3)]]},
                     indent=2))
