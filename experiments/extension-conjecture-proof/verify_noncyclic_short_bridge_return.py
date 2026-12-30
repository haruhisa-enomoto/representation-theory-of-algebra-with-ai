"""Check noncyclic short bridges with radical actions in the second loop layer."""

import argparse
import importlib.metadata
import json
from datetime import datetime
from pathlib import Path

import qpa


def verify(field, name, extra_length):
    quiver = qpa.Quiver(
        ["p", "q", "r"],
        [("p", "p", "x"), ("p", "q", "a"), ("q", "p", "b"),
         ("p", "r", "c"), ("r", "q", "d")],
    )
    path_algebra = qpa.PathAlgebra(field, quiver)
    x, a, b, c, d = [path_algebra.generator(s) for s in ["x", "a", "b", "c", "d"]]
    algebra = path_algebra.quotient(
        [x*x-a*b, x.pow(3)*a, b*x.pow(3), b*x*a, b*x*x*a,
         x.pow(extra_length)*c, c*d, d*b]
    )
    x, a, b, c, d = [algebra.generator(s) for s in ["x", "a", "b", "c", "d"]]
    assert int(algebra.dimension()) == 15 + 2*extra_length
    assert x.pow(5).is_zero and not x.pow(4).is_zero
    left_bridge = [a, x*a, x*x*a] + [x.pow(i)*c for i in range(extra_length)]
    right_bridge = [b, b*x, b*x*x]
    corner_radical = [b*a, d] + [b*x.pow(i)*c for i in range(extra_length)]
    assert all(not u.is_zero for u in left_bridge + right_bridge + corner_radical)
    assert all((x.pow(3)*u).is_zero for u in left_bridge)
    assert all((v*x.pow(3)).is_zero for v in right_bridge)
    # The proof note identifies these bases. Every product is either zero
    # or the one displayed generator of the second loop layer.
    for u in left_bridge:
        for gamma in corner_radical:
            product = u*gamma
            assert product.is_zero or product == x*x*a
    for gamma in corner_radical:
        for v in right_bridge:
            product = gamma*v
            assert product.is_zero or product == b*x*x
    simples = algebra.simple_modules()
    corners = [s.projective_resolution_complex().object(0).dimension_vector for s in simples]
    assert corners == [[5, 3, extra_length], [3, 2, extra_length], [0, 1, 1]], corners
    resolution = simples[0].projective_resolution_complex()
    tops = [resolution.object(i).top().dimension_vector for i in range(5)]
    assert tops == [[1,0,0], [1,1,1], [1,1,1], [1,2,0], [2,3,1]], tops
    return {
        "field": name, "extra_bridge_length": extra_length,
        "algebra_dimension": int(algebra.dimension()), "corner_dimension_rows": corners,
        "left_bridge_cyclic_summand_lengths": [3, extra_length],
        "right_bridge_cyclic_summand_lengths": [3],
        "bridge_annihilation_by_x_cubed": True,
        "complementary_radical_actions_in_second_loop_layer": True,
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
        "module_side": "right", "path_product": "traversal order",
        "vertices": ["p", "q", "r"],
        "arrows": [["p","p","x"], ["p","q","a"], ["q","p","b"],
                   ["p","r","c"], ["r","q","d"]],
        "relations": ["xx-ab", "x^3 a", "b x^3", "bxa", "bx^2a", "x^ell c", "cd", "db"],
        "checks": [verify(field, name, length)
                   for field, name in [(qpa.Field.rational(), "Q"),
                                       (qpa.Field.prime(2), "GF(2)"),
                                       (qpa.Field.prime(5), "GF(5)")]
                   for length in [1, 2]],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
