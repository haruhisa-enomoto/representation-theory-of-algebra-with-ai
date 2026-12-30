"""Verify a nonfaithful cyclic bridge and its exact periodic Tor certificate."""

import argparse
import importlib.metadata
import json
from datetime import datetime
from pathlib import Path

import qpa


def verify(field, name):
    quiver = qpa.Quiver(["p", "q"], [("p", "p", "x"), ("p", "q", "a"), ("q", "p", "b")])
    path_algebra = qpa.PathAlgebra(field, quiver)
    x, a, b = [path_algebra.generator(s) for s in ["x", "a", "b"]]
    algebra = path_algebra.quotient([x*x-a*b, b*x*x*a])
    assert int(algebra.dimension()) == 18
    x, a, b = [algebra.generator(s) for s in ["x", "a", "b"]]
    s, t = b*a, b*x*a
    assert s*s == t*t == algebra.zero()
    assert s*t == t*s and not (s*t).is_zero
    assert x.pow(6).is_zero and not x.pow(5).is_zero
    assert (x.pow(4)*a).is_zero and not (x.pow(3)*a).is_zero
    assert (b*x.pow(4)).is_zero and not (b*x.pow(3)).is_zero
    assert (s*t*b).is_zero
    simples = algebra.simple_modules()
    corner_rows = [module.projective_resolution_complex().object(0).dimension_vector
                   for module in simples]
    assert corner_rows == [[6, 4], [4, 4]], corner_rows
    simple = simples[0]
    resolution = simple.projective_resolution_complex()
    tops = [resolution.object(i).top().dimension_vector for i in range(4)]
    assert tops == [[1,0], [1,1], [1,0], [1,0]], tops
    assert resolution.differential(2).kernel().dimension_vector == [1,0]

    gamma_quiver = qpa.Quiver(["q"], [("q", "q", "s"), ("q", "q", "t")])
    gamma_path = qpa.PathAlgebra(field, gamma_quiver)
    gs, gt = [gamma_path.generator(v) for v in ["s", "t"]]
    gamma = gamma_path.quotient([gs*gs, gt*gt, gs*gt-gt*gs])
    assert int(gamma.dimension()) == 4
    # The regular module in basis 1,s,t,st. Matrices act on row vectors.
    regular_s = [[0,1,0,0], [0,0,0,0], [0,0,0,1], [0,0,0,0]]
    regular_t = [[0,0,1,0], [0,0,0,1], [0,0,0,0], [0,0,0,0]]
    regular = gamma.module_from_integer_matrices([4], [("s", regular_s), ("t", regular_t)])
    assert regular.top().dimension_vector == [1]
    regular_map = regular.homomorphism_to(
        regular, [[[field.element(value) for value in row] for row in regular_s]]
    )
    assert regular_map.compose(regular_map).is_zero
    assert regular_map.kernel().dimension == regular_map.image_module().dimension == 2
    assert regular_map.cokernel().dimension == 2
    # V=R_4, with s acting by x^2 and t by x^3.
    bridge_s = [[0,0,1,0], [0,0,0,1], [0,0,0,0], [0,0,0,0]]
    bridge_t = [[0,0,0,1], [0,0,0,0], [0,0,0,0], [0,0,0,0]]
    bridge = gamma.module_from_integer_matrices([4], [("s", bridge_s), ("t", bridge_t)])
    bridge_map = bridge.homomorphism_to(
        bridge, [[[field.element(value) for value in row] for row in bridge_s]]
    )
    assert bridge_map.compose(bridge_map).is_zero
    assert bridge_map.kernel().dimension == bridge_map.image_module().dimension == 2
    return {
        "field": name, "algebra_dimension": 18, "corner_dimension": 4,
        "corner_dimension_rows": corner_rows,
        "loop_nilpotency_index": 6, "cyclic_bridge_length": 4,
        "nonzero_action_kernel_element": "st=b x^3 a",
        "projective_top_vectors_degrees_0_to_3": tops,
        "third_syzygy_is_marked_simple": True,
        "periodic_corner_resolution": "... -> Gamma --s--> Gamma --s--> Gamma -> Gamma/(s) -> 0",
        "regular_s_kernel_and_image_dimensions": [2, 2],
        "bridge_s_kernel_and_image_dimensions": [2, 2],
        "uniform_consequence": "pd_Gamma(Gamma/(s))=infinity and Tor_i(Gamma/(s),V)=0 for all i>0",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    record = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "QPA Rust port through Python bindings",
        "qpa_version": importlib.metadata.version("qpa-rust"),
        "module_side": "right; the commutative Gamma identifies left and right bridge actions",
        "path_product": "traversal order",
        "presentation": {"vertices": ["p", "q"], "arrows": [["p","p","x"], ["p","q","a"], ["q","p","b"]],
                         "relations": ["xx-ab", "bx^2a"]},
        "checks": [verify(field, name) for field, name in
                   [(qpa.Field.rational(), "Q"), (qpa.Field.prime(2), "GF(2)"), (qpa.Field.prime(5), "GF(5)")]],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
