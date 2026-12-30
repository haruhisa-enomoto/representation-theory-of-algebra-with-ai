"""Verify the quantum exterior tip and its outer dual-number quotient using QPA."""

import argparse
from importlib.metadata import version
import json
from pathlib import Path

import qpa


def build(parent):
    field = qpa.Field.rational()
    quiver = qpa.Quiver(
        ["p", "m"],
        [("p", "p", "a"), ("m", "m", "b"), ("m", "p", "u"), ("m", "p", "v")],
    )
    paths = qpa.PathAlgebra(field, quiver)
    a, b, u, v = [paths.generator(name) for name in ("a", "b", "u", "v")]
    half = field.element(1, 2)
    tip = paths.quotient([a * a, b * b, b * u - u * a, b * v - (v * a).scale_left(half)])
    basis = list(tip.canonical_basis())

    def name(path):
        return "".join(vertex.name for vertex in path.walk_or_vertex())

    names = [name(element.representative.terms[0][0]) for element in basis]
    word = dict(zip(names, basis, strict=True))
    point = qpa.PathAlgebra(field, qpa.Quiver(["v"], []))
    target = point.module_from_matrices([len(names)], [])

    def rank(elements):
        rows = []
        for element in elements:
            coeffs = {name(path): value for path, value in element.representative.terms}
            rows.append([coeffs.get(label, field.element(0)) for label in names])
        source = point.module_from_matrices([len(rows)], [])
        return source.homomorphism_to(target, [rows]).image_module().dimension

    one = word["p"] + word["m"]
    x = word["v"]
    d = word["a"] - word["b"] + word["u"]
    zero = d - d
    assert d * d == zero and x * x == zero and d * x == (x * d).scale_left(-half)
    ring = [one, d, x, x * d]
    assert rank(ring) == rank(ring + [left * right for left in ring for right in ring]) == 4
    g = word["p"]
    outer = [g, d * g, g * d, d * g * d]
    assert rank(ring + outer) == len(names) == 8
    assert rank(ring + [x * entry for entry in outer] + [entry * x for entry in outer]) == 4
    assert rank(ring + [d * entry for entry in outer]) - 4 == 2
    assert rank(ring + [entry * d for entry in outer]) - 4 == 2
    dimension = parent["algebra_dimension"] - len(names) + len(ring)
    return {
        "field": "Q",
        "qpa_rust": version("qpa-rust"),
        "parent_dimension": parent["algebra_dimension"],
        "tip_basis": names,
        "rho": "1/2",
        "subalgebra_basis": ["1", "d", "x", "xd"],
        "subalgebra_dimension": len(ring),
        "quotient_basis": ["p", "dp", "pd", "dpd"],
        "quotient_left_and_right_d_ranks": [2, 2],
        "simple_modules": parent["simple_modules"] - 1,
        "algebra_dimension": dimension,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parent", type=Path, default=Path("data/auslander-reiten-counterexample/arc-520.json"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    record = build(json.loads(args.parent.read_text()))
    if args.check:
        old = json.loads(args.output.read_text())
        old.pop("qpa_rust")
        record.pop("qpa_rust")
        assert old == record
    else:
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    print("Quantum exterior tip dimension", record["subalgebra_dimension"], "and total dimension", record["algebra_dimension"])
