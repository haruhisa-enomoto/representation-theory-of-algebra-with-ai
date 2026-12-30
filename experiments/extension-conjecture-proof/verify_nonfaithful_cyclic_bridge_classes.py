"""Check fixed examples for uniform nonfaithful cyclic-bridge theorems."""

import argparse
import importlib.metadata
import json
from datetime import datetime
from pathlib import Path

import qpa


def check_algebra(field, name, parameters, extra_loop=False):
    arrows = [("p", "p", "x"), ("p", "q", "a"), ("q", "p", "b")]
    if extra_loop:
        arrows.append(("q", "q", "z"))
    quiver = qpa.Quiver(["p", "q"], arrows)
    path = qpa.PathAlgebra(field, quiver)
    x, a, b = [path.generator(v) for v in ["x", "a", "b"]]
    if extra_loop:
        r = parameters["r"]
        z = path.generator("z")
        relations = [x*x-a*b, b*x*x*a, a*z, z*b, z.pow(r)-b*x.pow(3)*a]
        n, left_length, right_length, gamma_dimension = 6, 4, 4, r+3
    else:
        n, left_length, right_length = [parameters[v] for v in ["N", "l", "m"]]
        relations = [x*x-a*b, x.pow(n), x.pow(left_length)*a, b*x.pow(right_length)]
        gamma_dimension = min(left_length, right_length)+1
    algebra = path.quotient(relations)
    dimension = int(algebra.dimension())
    assert dimension == n+left_length+right_length+gamma_dimension
    x, a, b = [algebra.generator(v) for v in ["x", "a", "b"]]
    assert x.pow(n).is_zero and not x.pow(n-1).is_zero
    assert (x.pow(left_length)*a).is_zero and not (x.pow(left_length-1)*a).is_zero
    assert (b*x.pow(right_length)).is_zero and not (b*x.pow(right_length-1)).is_zero
    s, t = b*a, b*x*a
    assert s*t == t*s
    assert t*t == s.pow(3)
    simples = algebra.simple_modules()
    rows = [module.projective_resolution_complex().object(0).dimension_vector for module in simples]
    assert rows == [[n, left_length], [right_length, gamma_dimension]], rows
    resolution = simples[0].projective_resolution_complex()
    tops = [resolution.object(i).top().dimension_vector for i in range(4)]
    assert tops[1] == [1, 1]
    if extra_loop:
        z = algebra.generator("z")
        assert z.pow(r) == s*t and not z.pow(r).is_zero
        assert z.pow(r+1).is_zero
        assert (z*s).is_zero and (s*z).is_zero
        assert (z*t).is_zero and (t*z).is_zero
        assert (a*z).is_zero and (z*b).is_zero
        assert tops == [[1,0], [1,1], [1,1], [1,1]]
        kernel_dimensions = [r, r]
    else:
        kernel_dimensions = [gamma_dimension-max(1, length-1)
                             for length in [left_length, right_length]]
    return {
        "field": name,
        "family": "extra_complementary_loop" if extra_loop else "three_arrow_quiver",
        "parameters": parameters,
        "algebra_dimension": dimension,
        "corner_dimension_rows": rows,
        "complementary_corner_commutative": True,
        "bridge_action_kernel_dimensions_from_normal_forms": kernel_dimensions,
        "projective_top_vectors_degrees_0_to_3": tops,
        "scope": "presentation and finite prefix only; infinite return is proved in the linked note",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    checks = []
    for field, name in [(qpa.Field.rational(), "Q"), (qpa.Field.prime(2), "GF(2)"),
                        (qpa.Field.prime(5), "GF(5)")]:
        for n, left_length, right_length in [(4,2,3), (5,3,4), (6,4,5), (6,4,4), (6,4,6), (6,6,6)]:
            checks.append(check_algebra(field, name, {"N": n, "l": left_length, "m": right_length}))
        for r in [2,3,5]:
            checks.append(check_algebra(field, name, {"r": r}, extra_loop=True))
    record = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "engine": "QPA Rust port through Python bindings",
        "qpa_version": importlib.metadata.version("qpa-rust"),
        "module_side": "right",
        "path_product": "traversal order",
        "relations_three_arrow": ["xx-ab", "x^N", "x^l a", "b x^m"],
        "relations_extra_loop": ["xx-ab", "bx^2a", "az", "zb", "z^r-bx^3a"],
        "checks": checks,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps({"output": str(args.output), "checks": len(checks),
                      "fields": ["Q", "GF(2)", "GF(5)"], "passed": True}))


if __name__ == "__main__":
    main()
