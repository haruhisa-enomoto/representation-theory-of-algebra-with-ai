"""Verify the rational sign-twisted seed and its six-relation presentation.

Only the 20-dimensional auxiliary algebra is computed. The large indexed
Tachikawa constructions and their all-degree Ext statements are not computed.
All algebra multiplication, quotient reduction and ranks use Python QPA.
"""

import argparse
from datetime import datetime
from fractions import Fraction
from importlib.metadata import version
from itertools import product
import json
from pathlib import Path
import platform

import qpa


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    field = qpa.Field.rational()
    letters = "exyzuvtjfn"
    index = {a: j for j, a in enumerate(letters)}
    corners = [(0, 0)] * 4 + [(0, 1)] * 2 + [(1, 0)] * 2 + [(1, 1)] * 2
    signs = [1, -1, -1, 1, 1, -1, -1, 1, 1, -1]
    ctable = [[[0] * 10 for _ in letters] for _ in letters]

    def put(a, b, c, coefficient=1):
        ctable[index[a]][index[b]][index[c]] += coefficient

    for a, (left, right) in zip(letters, corners):
        put("ef"[left], a, a)
        if a not in "ef":
            put(a, "ef"[right], a)
    for a, b, c, coefficient in [
        ("x", "y", "z", 2), ("y", "x", "z", 1),
        ("x", "u", "v", 1), ("y", "u", "v", 1),
        ("t", "x", "j", 1), ("t", "y", "j", 4),
        ("u", "t", "y", 1), ("u", "t", "x", 2),
        ("v", "t", "z", 2), ("u", "j", "z", 1),
        ("t", "u", "n", 3), ("n", "t", "j", 2),
        ("u", "n", "v", 1),
    ]:
        put(a, b, c, coefficient)

    table = [[[0] * 20 for _ in range(20)] for _ in range(20)]
    for a, b, c in product(range(10), repeat=3):
        table[a][b][c] = ctable[a][b][c]
        table[a][b + 10][c + 10] = ctable[c][a][b]
        table[b + 10][a][c + 10] = signs[a] * ctable[a][c][b]
        if ctable[a][b][c]:
            assert signs[c] == signs[a] * signs[b], ("sign automorphism", a, b, c)

    algebra = qpa.StructureConstantsAlgebra(
        field, [[[field.element(v) for v in row] for row in plane] for plane in table]
    )
    basis = algebra.basis_elements
    multiplied = [[a * b for b in basis] for a in basis]
    for a, b, c in product(range(20), repeat=3):
        assert multiplied[a][b] * basis[c] == basis[a] * multiplied[b][c], (
            "associativity", a, b, c
        )
    unit = algebra.element([field.element(int(j in [0, 8])) for j in range(20)])
    assert algebra.find_multiplicative_identity() == unit

    vectors = qpa.PathAlgebra(field, qpa.Quiver(["V"], [])).module_from_integer_matrices([20], [])
    nu_matrix = [[field.element((signs * 2)[a] if a == b else 0) for b in range(20)] for a in range(20)]
    nu = vectors.homomorphism_to(vectors, [nu_matrix])
    assert nu.compose(nu).vertex_matrices == vectors.identity().vertex_matrices

    def apply_nu(a):
        return algebra.element(nu.image(vectors.element([a.coordinates])).basis_coefficients)

    def rational(scalar):
        return Fraction(int(scalar.numerator), int(scalar.denominator))

    def trace(a):
        return sum(rational(a.coordinates[j]) for j in [10, 18])

    nu_basis = [apply_nu(a) for a in basis]
    gram = []
    for a in range(20):
        gram.append([])
        for b in range(20):
            assert apply_nu(multiplied[a][b]) == nu_basis[a] * nu_basis[b], ("nu product", a, b)
            value = trace(multiplied[a][b])
            assert value == trace(basis[b] * nu_basis[a]), ("Frobenius identity", a, b)
            gram[-1].append(field.element(value.numerator, value.denominator))
    assert vectors.homomorphism_to(vectors, [gram]).kernel().dimension == 0
    corner_traces = [sum(signs[j] for j, c in enumerate(corners) if c == corner)
                     for corner in product(range(2), repeat=2)]
    assert corner_traces == [0, 0, 0, 0]

    quiver = qpa.Quiver(["e", "f"], [("e", "e", "x"), ("e", "f", "u"),
                                      ("f", "e", "t"), ("e", "e", "w")])
    paths = qpa.PathAlgebra(field, quiver)
    x, u, t, w = [paths.generator(a) for a in ["x", "u", "t", "w"]]
    relations = [x * x, w * w, w * x + (x * w).scale_left(field.element(2)),
                 u * t * u - (x * u).scale_left(field.element(3)),
                 t * u * t - (t * x).scale_left(field.element(6)),
                 u * t * w + (w * u * t).scale_left(field.element(2))
                 + (x * w).scale_left(field.element(6))]
    quotient = paths.quotient(relations)
    assert int(quotient.dimension()) == 20
    images = {a: basis[index[a]] for a in ["e", "f", "x", "u", "t"]}
    images["w"] = basis[13]  # z dual

    def evaluate_path(path):
        image = unit
        for generator in path.walk_or_vertex():
            image = image * images[generator.name]
        return image

    def evaluate_polynomial(polynomial):
        # Scalar vector-space combination only; products are taken by QPA.
        coordinates = [Fraction(0)] * 20
        for path, coefficient in polynomial.terms:
            image = evaluate_path(path)
            for j, scalar in enumerate(image.coordinates):
                coordinates[j] += rational(coefficient) * rational(scalar)
        return algebra.element([field.element(v.numerator, v.denominator) for v in coordinates])

    for j, relation in enumerate(relations):
        assert evaluate_polynomial(relation) == algebra.zero(), ("defining relation", j)
    normal_basis = quotient.canonical_basis()
    assert normal_basis is not None and len(normal_basis) == 20
    image_rows = [evaluate_polynomial(a.representative).coordinates for a in normal_basis]
    assert vectors.homomorphism_to(vectors, [image_rows]).kernel().dimension == 0

    output = {
        "schema": 1, "date": datetime.now().astimezone().isoformat(), "agent": "/root",
        "backend": {"name": "qpa-rust", "version": version("qpa-rust"),
                    "python": platform.python_version()},
        "field": "Q", "q": 2, "basis": list(letters) + [a + "*" for a in letters],
        "path_convention": "traversal order, left to right",
        "dimension": 20, "loewy_length": quotient.loewy_length,
        "associativity_triples": 8000, "frobenius_pairs": 400,
        "frobenius_pairing_rank": 20, "nakayama_square_identity": True,
        "beta_diagonal": signs, "weighted_corner_traces": corner_traces,
        "relations": [str(r) for r in relations],
        "normal_basis": [str(a) for a in normal_basis],
        "normal_basis_images": [[str(rational(v)) for v in row] for row in image_rows],
        "presentation_map_rank": 20,
        "structure_constants": [[a, b, c, v] for a in range(20) for b in range(20)
                                for c, v in enumerate(table[a][b]) if v],
        "scope": "20-dimensional seed only; no computation of the final algebras, modules or Ext groups",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"output": str(args.output), "passed": True, "dimension": 20,
                      "loewy_length": quotient.loewy_length, "presentation_map_rank": 20,
                      "normal_basis": output["normal_basis"]}))


if __name__ == "__main__":
    main()
