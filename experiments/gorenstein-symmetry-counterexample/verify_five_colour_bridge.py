"""Regular dimensions of a five-colour PBW algebra with three vertices."""

import argparse
import json
from itertools import product
from math import prod
from pathlib import Path
from importlib.metadata import version

import qpa
from sympy import Matrix, eye, factor, symbols, zeros

VERTICES = ["A", "B", "C"]
ARROWS = [
    ("C", "B", "p", 1),
    ("A", "A", "xA", 2),
    ("B", "B", "xB", 2),
    ("A", "B", "u", 3),
    ("B", "C", "v", 3),
    ("B", "B", "zB", 4),
    ("C", "C", "zC", 4),
    ("B", "A", "l", 5),
]
CROSSINGS = [("u", "xB"), ("zB", "v"), ("zC", "p"), ("l", "xA"), ("zB", "xB")]
LOOPS = [(0, "xA"), (1, "xB"), (1, "zB"), (2, "zC")]
CARTAN = Matrix([[6, 4, 0], [4, 4, 4], [4, 4, 6]])


def algebra(coefficients):
    quiver = qpa.Quiver(VERTICES, [(a, b, n) for a, b, n, i in ARROWS])
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    g = path.generator
    scalars = dict(zip(CROSSINGS, coefficients, strict=True))
    relations = []
    for a, b, n, i in ARROWS:
        for c, d, m, j in ARROWS:
            if b != c or i < j:
                continue
            relation = g(n) * g(m)
            ordered = [
                (f, h)
                for v, w, f, k in ARROWS
                for y, z, h, colour in ARROWS
                if (v, w, z, k, colour) == (a, y, d, j, i) and i != j
            ]
            if ordered:
                ((f, h),) = ordered
                factor = path.field.element(scalars[n, m])
                relation -= (g(f) * g(h)).scale_left(factor)
            relations.append(relation)
    result = path.quotient(relations)
    assert int(result.dimension()) == 36
    return result


def graded_cartan():
    variables = symbols("a b c d e")
    adjacent = [zeros(3) for _ in variables]
    for a, b, name, colour in ARROWS:
        adjacent[colour - 1][VERTICES.index(a), VERTICES.index(b)] += 1
    H = prod((eye(3) + t * m for t, m in zip(variables, adjacent)), start=eye(3))
    assert H.subs(dict.fromkeys(variables, 1)) == CARTAN
    reverse = H.subs({t: 1 / t for t in variables}, simultaneous=True).T
    denominators = [factor(v).as_numer_denom()[1] for v in H.inv() * reverse]
    assert all(d.is_Mul or d.is_Symbol or d == 1 for d in denominators)
    assert all(factor(d).as_poly(*variables).is_monomial for d in denominators)
    return [str(d) for d in denominators]


def loop_image(ring, projective, arrow):
    (generator,) = projective.minimal_generating_set()
    return projective.subrepresentation_inclusion(
        [generator.act_by(ring.generator(arrow))]
    ).source


def regular_dimension(ring, opposite, suffix, op_suffix):
    """Compute the injective dimension of the left regular module."""
    ps = ring.indecomposable_projectives()
    op_ps = opposite.indecomposable_projectives()
    cartan = Matrix([p.dimension_vector for p in ps])
    assert cartan == (CARTAN.T if suffix else CARTAN)
    inverse = cartan.inv()
    candidates = list(zip(VERTICES, ring.simple_modules()))
    for i, name in LOOPS:
        left = loop_image(ring, ps[i], name + suffix)
        right = loop_image(opposite, op_ps[i], name + op_suffix)
        left_size = sum(ps[i].dimension_vector)
        right_size = sum(op_ps[i].dimension_vector)
        left_rank = sum(left.dimension_vector)
        right_rank = sum(right.dimension_vector)
        if 2 * right_rank == right_size and 2 * left_rank < left_size:
            return {
                "dimension": "infinity",
                "method": "restriction",
                "loop": name,
                "left_rank_and_size": [left_rank, left_size],
                "right_rank_and_size": [right_rank, right_size],
            }
        candidates.append((name + "_image", left))
    probes = [
        (name, x)
        for name, x in candidates
        if any(not a.is_Integer for a in Matrix([x.dimension_vector]) * inverse)
    ]
    lengths = []
    projective_heads = []
    for i, injective in enumerate(ring.indecomposable_injectives()):
        module = injective
        heads = []
        for depth in range(5):
            heads.append(module.top().dimension_vector)
            if module.is_projective:
                lengths.append(depth)
                projective_heads.append(heads)
                break
            if depth:
                for name, x in probes:
                    if x.is_direct_summand_of(module):
                        coordinates = Matrix([x.dimension_vector]) * inverse
                        return {
                            "dimension": "infinity",
                            "method": "summand",
                            "injective": VERTICES[i],
                            "syzygy": depth,
                            "summand": name,
                            "dimension_vector": x.dimension_vector,
                            "projective_coordinates": [str(v) for v in coordinates],
                        }
            if depth == 4:
                raise AssertionError("unresolved injective")
            module = module.first_syzygy()
    return {
        "dimension": max(lengths),
        "method": "resolution",
        "lengths": lengths,
        "projective_heads": projective_heads,
    }


def compute():
    rows = {}
    for parameters in product([0, 1], repeat=5):
        ring = algebra(parameters)
        opposite = ring.opposite()
        left = regular_dimension(ring, opposite, "", "_op")
        right = regular_dimension(opposite, ring, "_op", "")
        expected = 4 if all(parameters) else "infinity"
        assert left["dimension"] == right["dimension"] == expected
        rows["".join(map(str, parameters))] = {"left": left, "right": right}
    return {
        "qpa_rust": version("qpa-rust"),
        "field": "rational",
        "ordinary_right_projective_rows": CARTAN.tolist(),
        "graded_comparison_denominators": graded_cartan(),
        "strata": rows,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    record = compute()
    if args.verify:
        assert record == json.loads(args.verify.read_text())
    if args.output:
        args.output.write_text(json.dumps(record, indent=2, default=int) + "\n")
    print(f"Verified {len(record['strata'])} coefficient strata over the rationals.")
