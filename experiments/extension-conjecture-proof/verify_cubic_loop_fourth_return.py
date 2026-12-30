"""Verify the fixed 12-dimensional sharpness example for the cubic-loop bound.

All algebra and resolution operations use QPA. The proof note supplies the
explicit four-periodic resolution over every field of characteristic zero.
"""

import argparse
import importlib.metadata
import json
from datetime import datetime
from pathlib import Path

import qpa


def verify(field, name):
    quiver = qpa.Quiver(
        ["p", "f"],
        [("p", "p", "x"), ("f", "f", "t"), ("p", "f", "a"), ("f", "p", "b")],
    )
    path_algebra = qpa.PathAlgebra(field, quiver)
    x, t, a, b = [path_algebra.generator(s) for s in ["x", "t", "a", "b"]]
    algebra = path_algebra.quotient(
        [x * x - a * b, x * a - a * t, b * x + t * b, b * a - t * t, t * t * t]
    )
    assert int(algebra.dimension()) == 12
    loop = algebra.generator("x")
    assert not (loop * loop).is_zero
    assert (loop * loop * loop).is_zero
    simple = algebra.simple_modules()[0]
    resolution = simple.projective_resolution_complex()
    tops = [resolution.object(i).top().dimension_vector for i in range(5)]
    syzygies = [resolution.differential(i).kernel().dimension_vector for i in range(4)]
    assert tops == [[1, 0], [1, 1], [1, 1], [0, 1], [1, 0]], tops
    assert syzygies == [[2, 3], [4, 3], [2, 3], [1, 0]], syzygies
    # A one-dimensional module supported at p is S_p: the radical acts by zero.
    assert len(resolution.differential(3).kernel().hom_basis_to(simple)) == 1
    return {
        "field": name,
        "algebra_dimension": 12,
        "loop_nilpotency_index": 3,
        "projective_top_vectors_degrees_0_to_4": tops,
        "syzygy_dimension_vectors_orders_1_to_4": syzygies,
        "self_ext_dimensions_degrees_0_to_4": [top[0] for top in tops],
        "fourth_syzygy_is_marked_simple": True,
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
        "vertices": ["p", "f"],
        "arrows": [["p", "p", "x"], ["f", "f", "t"], ["p", "f", "a"], ["f", "p", "b"]],
        "relations": ["xx-ab", "xa-at", "bx+tb", "ba-tt", "ttt"],
        "checks": [verify(qpa.Field.rational(), "Q"), verify(qpa.Field.prime(5), "GF(5)")],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
