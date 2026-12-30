"""Check fixed noncommutative examples of the split-annihilator theorem."""

import argparse
import importlib.metadata
import json
from datetime import datetime
from pathlib import Path

import qpa


def construct(field, exponent, enlarged):
    arrows = [("p", "p", "x"), ("p", "q", "a"), ("q", "p", "b")]
    if enlarged:
        arrows += [("q", "q", "z"), ("q", "q", "w")]
    path = qpa.PathAlgebra(field, qpa.Quiver(["p", "q"], arrows))
    x, a, b = [path.generator(name) for name in ["x", "a", "b"]]
    length = exponent - 2
    relations = [x*x-a*b, x.pow(length)*a, b*x.pow(length),
                 b*x.pow(length-2)*a, b*x.pow(length-1)*a]
    if enlarged:
        z, w = [path.generator(name) for name in ["z", "w"]]
        relations += [z*z, w*w, w*z, a*z, a*w, z*b, w*b]
    return path.quotient(relations)


def check(field, field_name, exponent):
    core = construct(field, exponent, False)
    algebra = construct(field, exponent, True)
    length = exponent - 2
    assert int(core.dimension()) == 4*exponent-7
    assert int(algebra.dimension()) == 4*exponent-4
    x, a, b, z, w = [algebra.generator(name) for name in ["x", "a", "b", "z", "w"]]
    assert x.pow(exponent).is_zero and not x.pow(exponent-1).is_zero
    assert (x.pow(length)*a).is_zero and not (x.pow(length-1)*a).is_zero
    assert (b*x.pow(length)).is_zero and not (b*x.pow(length-1)).is_zero
    assert (w*z).is_zero and not (z*w).is_zero
    assert (z*z).is_zero and (w*w).is_zero
    for kernel_generator in [z, w, z*w]:
        assert (a*kernel_generator).is_zero and (kernel_generator*b).is_zero
        for index in range(length):
            reverse = b*x.pow(index)*a
            assert (reverse*kernel_generator).is_zero
            assert (kernel_generator*reverse).is_zero
    rows = [s.projective_resolution_complex().object(0).dimension_vector
            for s in algebra.simple_modules()]
    assert rows == [[exponent, length], [length, length+2]], rows
    core_resolution = core.simple_modules()[0].projective_resolution_complex()
    resolution = algebra.simple_modules()[0].projective_resolution_complex()
    core_tops = [core_resolution.object(i).top().dimension_vector for i in range(6)]
    tops = [resolution.object(i).top().dimension_vector for i in range(6)]
    assert all(tops[i][0] >= core_tops[i][0] for i in range(6))
    return {
        "field": field_name, "N": exponent, "L": length,
        "algebra_dimension": int(algebra.dimension()),
        "core_dimension": int(core.dimension()), "corner_dimension_rows": rows,
        "noncommutativity_witness": "wz=0 and zw!=0",
        "action_kernel_basis_from_normal_form": ["z", "w", "zw"],
        "core_projective_top_vectors_degrees_0_to_5": core_tops,
        "projective_top_vectors_degrees_0_to_5": tops,
        "scope": "fixed presentations and finite prefixes; retraction and infinite returns have separate proofs",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    fields = [(qpa.Field.rational(), "Q"), (qpa.Field.prime(2), "GF(2)"),
              (qpa.Field.prime(5), "GF(5)")]
    record = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex", "engine": "QPA Rust port through Python bindings",
        "qpa_version": importlib.metadata.version("qpa-rust"),
        "module_side": "right", "path_product": "traversal order",
        "vertices": ["p", "q"],
        "relations": ["xx-ab", "x^L a", "b x^L", "b x^(L-2) a", "b x^(L-1) a",
                      "zz", "ww", "wz", "az", "aw", "zb", "wb"],
        "checks": [check(field, name, n) for field, name in fields for n in [4,5,6]],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps({"output": str(args.output), "checks": len(record["checks"]), "passed": True}))


if __name__ == "__main__":
    main()
