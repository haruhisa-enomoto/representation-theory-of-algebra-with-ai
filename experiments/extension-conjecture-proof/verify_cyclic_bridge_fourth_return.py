"""Check three sharp cyclic-bridge examples through self-Ext degree four."""

import argparse
import importlib.metadata
import json
from datetime import datetime
from pathlib import Path

import qpa


def verify(field, field_name, exponent):
    length = exponent - 2
    quiver = qpa.Quiver(
        ["p", "q"], [("p", "p", "x"), ("p", "q", "a"), ("q", "p", "b")]
    )
    path_algebra = qpa.PathAlgebra(field, quiver)
    x, a, b = [path_algebra.generator(name) for name in ["x", "a", "b"]]
    algebra = path_algebra.quotient(
        [
            x * x - a * b,
            x.pow(length) * a,
            b * x.pow(length),
            b * x.pow(length - 2) * a,
            b * x.pow(length - 1) * a,
        ]
    )
    assert int(algebra.dimension()) == 4 * exponent - 7
    loop = algebra.generator("x")
    assert loop.pow(exponent).is_zero
    assert not loop.pow(exponent - 1).is_zero
    a_image, b_image = [algebra.generator(name) for name in ["a", "b"]]
    assert (loop.pow(length) * a_image).is_zero
    assert not (loop.pow(length - 1) * a_image).is_zero
    assert (b_image * loop.pow(length)).is_zero
    assert not (b_image * loop.pow(length - 1)).is_zero
    simples = algebra.simple_modules()
    corner_rows = [s.projective_resolution_complex().object(0).dimension_vector for s in simples]
    assert corner_rows == [[exponent, length], [length, length - 1]], corner_rows
    resolution = simples[0].projective_resolution_complex()
    tops = [resolution.object(i).top().dimension_vector for i in range(5)]
    expected = [[1, 0], [1, 1], [1, 0], [0, 1], [1, int(length >= 3)]]
    assert tops == expected, tops
    return {
        "field": field_name,
        "loop_nilpotency_index": exponent,
        "bridge_length": length,
        "algebra_dimension": int(algebra.dimension()),
        "corner_dimension_rows": corner_rows,
        "projective_top_vectors_degrees_0_to_4": tops,
        "self_ext_dimensions_degrees_0_to_4": [row[0] for row in tops],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    record = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "QPA Rust port through Python bindings",
        "qpa_version": importlib.metadata.version("qpa-rust"),
        "module_side": "right",
        "path_product": "traversal order",
        "vertices": ["p", "q"],
        "arrows": [["p", "p", "x"], ["p", "q", "a"], ["q", "p", "b"]],
        "relations": ["xx-ab", "x^L a", "b x^L", "b x^(L-2) a", "b x^(L-1) a"],
        "parameter_convention": "L=N-2; N in {4,5,6}",
        "checks": [
            verify(field, name, exponent)
            for field, name in [(qpa.Field.rational(), "Q"), (qpa.Field.prime(5), "GF(5)")]
            for exponent in [4, 5, 6]
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
