"""Verify three specified finite Gorenstein crossed contexts over GF(5).

This checks complete minimal resolutions of every indecomposable injective
on both sides. It performs no search and asserts no result over other fields.
"""
from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa


VERTICES = ["e0", "e1", "e2", "f0", "f1", "f2"]
EXPECTED = {
    "one": (34, [0, 0, 1, 0, 1, 2], [0, 2, 1, 0, 1, 0]),
    "left": (35, [0, 0, 4, 0, 1, 2], [0, 2, 1, 0, 0, 4]),
    "three": (36, [0, 0, 0, 0, 1, 2], [0, 2, 1, 0, 0, 0]),
}


def algebra(shape: str):
    field = qpa.Field.prime(5)
    arrows = [
        ("e0", "e1", "a"), ("e1", "e2", "b"), ("e2", "e0", "c"),
        ("f0", "f1", "A"), ("f1", "f2", "B"), ("f2", "f0", "C"),
        ("e0", "f0", "g0"), ("e1", "f1", "g1"), ("e2", "f2", "g2"),
        ("f0", "e0", "x"),
    ]
    path = qpa.PathAlgebra(field, qpa.Quiver(VERTICES, arrows))
    a, b, c, aa, bb, cc = [path.generator(n) for n in ("a", "b", "c", "A", "B", "C")]
    g0, g1, g2 = [path.generator(f"g{i}") for i in range(3)]
    x = path.generator("x")
    relations = [
        c*a, cc*aa, g0*aa-a*g1, g1*bb-b*g2, g2*cc-c*g0,
        g0*x-a*b*c, x*g0-aa*bb*cc,
    ]
    if shape == "one":
        relations.extend([bb*cc*x*a, cc*x*a*b])
    elif shape == "left":
        relations.append(cc*x*a*b)
    elif shape == "three":
        relations.append(bb*cc*x*a*b)
    else:
        raise ValueError(f"Unknown specified case: {shape}")
    return path.quotient(relations)


def complete_profile(module) -> dict:
    vectors = []
    for degree in range(5):
        vectors.append(module.dimension_vector)
        if module.is_projective:
            return {"pd": degree, "syzygy_dimension_vectors": vectors}
        if degree < 4:
            module = module.first_syzygy()
    raise AssertionError("The prescribed injective resolution did not terminate by degree four")


def verify_case(shape: str) -> dict:
    expected_dimension, expected_right, expected_opposite = EXPECTED[shape]
    A = algebra(shape)
    dimension = int(A.dimension())
    assert dimension == expected_dimension, (shape, dimension)
    right = [complete_profile(I) for I in A.indecomposable_injectives()]
    opposite = [complete_profile(I) for I in A.opposite().indecomposable_injectives()]
    assert [r["pd"] for r in right] == expected_right, (shape, right)
    assert [r["pd"] for r in opposite] == expected_opposite, (shape, opposite)
    return {
        "shape": shape,
        "dimension": dimension,
        "projective_dimension_vectors": [P.dimension_vector for P in A.indecomposable_projectives()],
        "right_injectives": right,
        "opposite_injectives": opposite,
        "left_regular_injective_dimension": max(expected_right),
        "right_regular_injective_dimension": max(expected_opposite),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write the checked finite-scope record")
    parser.add_argument("--verify", type=Path, help="Compare the reconstructed cases with a saved record")
    args = parser.parse_args()
    cases = [verify_case(shape) for shape in EXPECTED]
    record = {
        "schema_version": 1,
        "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(5)",
        "engine": "qpa-rust",
        "engine_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "conventions": "Traversal-order paths; right modules; displayed vertex order on both sides",
        "vertices": VERTICES,
        "cases": cases,
    }
    if args.verify:
        old = json.loads(args.verify.read_text())
        for key in ("schema_version", "field", "vertices", "cases"):
            assert old[key] == record[key], f"Saved record differs in {key}"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    for case in cases:
        print(json.dumps({key: case[key] for key in (
            "shape", "dimension", "left_regular_injective_dimension", "right_regular_injective_dimension"
        )}))


if __name__ == "__main__":
    main()
