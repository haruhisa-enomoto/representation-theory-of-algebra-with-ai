"""Check the explicit endpoints of the FDA23-044 counterexample with QPA.

The proof that all derived representatives have even global dimension is
mathematical, in the linked thread note; this verifier checks the presentations
and minimal resolutions of the two endpoint algebras only.
"""

import argparse
import importlib.metadata
import json
import platform
from datetime import datetime
from pathlib import Path

import qpa


def check_endpoint(field, field_name, order, expected_dimensions):
    vertices = [str(i) for i in range(1, 6)]
    arrows = [(str(i), str(i + 1), f"a{i}") for i in range(1, 5)]
    arrows += [(str(order[i]), str(order[i + 1]), f"b{i+1}") for i in range(4)]
    path_algebra = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    relation_names = [
        [a[2], b[2]] for a in arrows for b in arrows
        if a[1] == b[0] and a[2][0] != b[2][0]
    ]
    algebra = path_algebra.quotient([
        path_algebra.generator(a) * path_algebra.generator(b)
        for a, b in relation_names
    ])
    assert algebra.dimension() == "25"
    rows = []
    for simple, expected in zip(algebra.simple_modules(), expected_dimensions, strict=True):
        resolution = simple.projective_resolution()
        terms = [resolution.object(i).dimension_vector for i in range(expected + 2)]
        assert any(terms[expected]), (order, terms)
        assert not any(terms[expected + 1]), (order, terms)
        actual = simple.projective_dimension(9)
        assert actual == expected, (order, actual, expected)
        rows.append({
            "simple": simple.dimension_vector,
            "projective_dimension": actual,
            "projective_resolution_dimension_vectors": terms,
        })
    actual_global_dimension = algebra.global_dimension_bounded(9)
    assert actual_global_dimension == str(max(expected_dimensions))
    return {
        "field": field_name,
        "second_order": order,
        "arrows": arrows,
        "zero_relations": relation_names,
        "algebra_dimension": 25,
        "global_dimension": int(actual_global_dimension),
        "simples": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    rows = []
    for name, field in [("Q", qpa.Field.rational()), ("F_2", qpa.Field.prime(2))]:
        rows.append(check_endpoint(field, name, [1, 2, 3, 4, 5], [4, 3, 2, 1, 0]))
        rows.append(check_endpoint(field, name, [5, 1, 2, 3, 4], [8, 7, 6, 5, 4]))
    report = {
        "generated_at": datetime.now().astimezone().isoformat(),
        "engine": "QPA Rust port through Python bindings",
        "engine_version": importlib.metadata.version("qpa-rust"),
        "python_version": platform.python_version(),
        "module_side": "right",
        "path_products": "traversal order",
        "scope": "two explicit presentations over Q and F_2; no derived-equivalence computation",
        "checks": rows,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2) + "\n")
    print("PASS: four endpoint checks, algebra dimensions 25, global dimensions 4 and 8")
    print(args.out)


if __name__ == "__main__":
    main()
