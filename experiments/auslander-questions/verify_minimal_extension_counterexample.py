"""Verify the Dynkin D4 counterexample to the minimal-extension question.

The all-field proof is in the linked research note. These QPA checks cover
exactly Q and F_2 and certify the finite data used by that proof.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path

import qpa


PRESENTATION = {
    "vertices": ["1", "2", "3", "4"],
    "arrows": [["1", "3", "a"], ["2", "3", "b"], ["3", "4", "c"]],
    "relations": [],
    "truncation_length": 3,
    "truncation_is_vacuous": True,
}
MODULES = {
    "C": {"dimensions": [1, 1, 2, 1],
          "arrows": [["a", [[1, 0]]], ["b", [[0, 1]]], ["c", [[1], [1]]]]},
    "V": {"dimensions": [1, 1, 1, 0],
          "arrows": [["a", [[1]]], ["b", [[1]]]]},
    "U1": {"dimensions": [1, 0, 1, 0], "arrows": [["a", [[1]]]]},
    "U2": {"dimensions": [0, 1, 1, 0], "arrows": [["b", [[1]]]]},
    "W": {"dimensions": [1, 1, 2, 0],
          "arrows": [["a", [[1, 0]]], ["b", [[0, 1]]]]},
}
# QPA uses a zero placeholder matrix when a source or target vertex is zero.
MAPS = {
    "C_to_V": [[[1]], [[1]], [[1], [1]], [[0]]],
    "W_to_V": [[[1]], [[1]], [[1], [1]], [[0]]],
    "U1_to_V": [[[1]], [[0]], [[1]], [[0]]],
    "U2_to_V": [[[0]], [[1]], [[1]], [[0]]],
    "U1_to_W": [[[1]], [[0]], [[1, 0]], [[0]]],
    "U2_to_W": [[[0]], [[1]], [[0, 1]], [[0]]],
}


def hom_dimension(source, target):
    return len(source.hom_basis_to(target) or [])


def compute(field, name):
    algebra = qpa.QuotientAlgebra.truncated(
        field, qpa.Quiver(PRESENTATION["vertices"],
                          [tuple(a) for a in PRESENTATION["arrows"]]), 3)
    assert int(algebra.dimension()) == 9
    modules = {
        key: algebra.module_from_integer_matrices(
            spec["dimensions"], [(a, m) for a, m in spec["arrows"]])
        for key, spec in MODULES.items()
    }
    projectives = algebra.indecomposable_projectives()
    simples = algebra.simple_modules()
    maps = {}
    for key, matrices in MAPS.items():
        source, target = key.split("_to_")
        scalars = [[[field.element(x) for x in row] for row in m]
                   for m in matrices]
        maps[key] = modules[source].homomorphism_to(modules[target], scalars)

    c, v, w = [modules[key] for key in ("C", "V", "W")]
    p3 = projectives[2]
    assert hom_dimension(c, c) == hom_dimension(v, v) == 1
    assert not c.is_projective
    assert c.d_tr().isomorphic_to(p3)
    assert not p3.is_injective
    resolution = c.projective_resolution()
    assert resolution.object(0).isomorphic_to(
        qpa.MatrixModule.direct_sum(projectives[:2]))
    assert resolution.object(1).isomorphic_to(projectives[3])
    assert resolution.object(2).is_zero
    quotient = maps["C_to_V"]
    assert quotient.cokernel().is_zero and not quotient.kernel().is_zero
    assert quotient.kernel().isomorphic_to(
        qpa.MatrixModule.direct_sum(simples[2:4]))

    assert w.isomorphic_to(qpa.MatrixModule.direct_sum(
        [modules["U1"], modules["U2"]]))
    cover = maps["W_to_V"]
    assert cover.cokernel().is_zero
    assert cover.kernel().isomorphic_to(simples[2])
    for key in ("U1", "U2"):
        inclusion = maps[f"{key}_to_V"]
        into_w = maps[f"{key}_to_W"]
        assert inclusion.kernel().is_zero
        assert not inclusion.cokernel().is_zero
        assert into_w.kernel().is_zero
        assert into_w.compose(cover).vertex_matrices == inclusion.vertex_matrices
    assert hom_dimension(cover.kernel(), p3) == 0
    ext_dimensions = {key: modules[key].ext1(p3).dimension
                      for key in ("V", "U1", "U2")}
    assert ext_dimensions == {"V": 2, "U1": 1, "U2": 1}
    assert v.first_syzygy().isomorphic_to(
        qpa.MatrixModule.direct_sum(projectives[2:4]))
    assert hom_dimension(projectives[0], p3) == 0
    assert hom_dimension(projectives[1], p3) == 0

    return {
        "field": name,
        "algebra_dimension": 9,
        "endomorphism_dimensions": {"C": 1, "V": 1},
        "C_is_projective": False,
        "tau_C_is_P3": True,
        "tau_C_dimension_vector": c.d_tr().dimension_vector,
        "C_resolution_dimensions": [resolution.object(i).dimension_vector
                                    for i in range(3)],
        "C_to_V_is_proper_epimorphism": True,
        "C_to_V_kernel_is_S3_plus_S4": True,
        "W_is_U1_plus_U2": True,
        "Ui_to_V_are_proper_monomorphisms": True,
        "W_to_V_is_epimorphism_with_kernel_S3": True,
        "cover_components_are_the_given_inclusions": True,
        "hom_cover_kernel_to_tau_C": 0,
        "ext1_to_tau_C_dimensions": ext_dimensions,
        "restriction_injectivity": "Follows from the long exact Ext sequence",
    }


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument("--output", type=Path, default=Path(
        "data/auslander-questions/minimal-extension-counterexample.json"))
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "/root",
        "engine": "Python binding of the source-faithful QPA Rust port",
        "engine_version": version("qpa-rust"),
        "conventions": "Right modules; row vectors; traversal-order path products",
        "presentation": PRESENTATION,
        "modules": MODULES,
        "maps": MAPS,
        "checks": [compute(field, name) for field, name in
                   [(qpa.Field.rational(), "Q"), (qpa.Field.prime(2), "F_2")]],
    }
    if args.verify:
        previous = json.loads(args.verify.read_text())
        for key in ("conventions", "presentation", "modules", "maps", "checks"):
            assert previous[key] == result[key], f"Certificate mismatch: {key}"
        print(f"Verified {args.verify}: D4 witness over Q and F_2")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(f"Wrote {args.output}: D4 witness over Q and F_2")


if __name__ == "__main__":
    main()
