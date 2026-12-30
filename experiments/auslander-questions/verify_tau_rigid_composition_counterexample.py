"""Verify the seven-dimensional AUS-043 counterexample with Python QPA.

QPA right modules use traversal-order products. They encode the same quiver
representations as the proof's left modules with composition-order products.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path

import qpa


VERTICES = ["v1", "v2", "v3"]
ARROWS = [("v1", "v2", "a"), ("v2", "v1", "b"),
          ("v1", "v3", "c"), ("v2", "v3", "d")]


def hom_dimension(source, target):
    return len(source.hom_basis_to(target) or [])


def check_field(field, name):
    quiver = qpa.Quiver(VERTICES, ARROWS)
    algebra = qpa.QuotientAlgebra.truncated(field, quiver, 2)
    make = algebra.module_from_integer_matrices
    modules = [
        make([1, 1, 0], [("a", [[1]]), ("b", [[0]])]),
        make([1, 1, 0], [("a", [[0]]), ("b", [[1]])]),
    ]
    expected_translates = [
        make([0, 1, 1], [("d", [[1]])]),
        make([1, 0, 1], [("c", [[1]])]),
    ]
    projectives = algebra.indecomposable_projectives()
    assert algebra.dimension() == "7"
    assert [p.dimension_vector for p in projectives] == [
        [1, 1, 1], [1, 1, 1], [0, 0, 1]
    ]
    translates = [module.d_tr() for module in modules]
    rows = []
    for index, (module, translate, expected) in enumerate(
        zip(modules, translates, expected_translates, strict=True)
    ):
        assert module.dimension_vector == [1, 1, 0]
        assert hom_dimension(module, module) == 1
        assert translate.isomorphic_to(expected)
        assert module.projective_dimension(2) == 1
        assert module.first_syzygy().isomorphic_to(projectives[2])
        resolution = module.projective_resolution()
        assert resolution.object(0).isomorphic_to(projectives[index])
        assert resolution.object(1).isomorphic_to(projectives[2])
        assert resolution.object(2).is_zero
        rows.append({
            "name": ["M", "N"][index],
            "dimension_vector": module.dimension_vector,
            "radical_series": module.radical_series(),
            "endomorphism_dimension": hom_dimension(module, module),
            "projective_dimension": module.projective_dimension(2),
            "tau_dimension_vector": translate.dimension_vector,
            "tau_matches_explicit_module": True,
            "syzygy_is_simple_projective_v3": True,
        })
    assert not modules[0].isomorphic_to(modules[1])
    tau_hom = [[hom_dimension(x, y) for y in translates] for x in modules]
    ext = [[x.ext1(y).dimension for y in modules] for x in modules]
    assert tau_hom == [[0, 0], [0, 0]]
    assert ext == [[0, 0], [0, 0]]
    return {
        "field": name,
        "algebra_dimension": 7,
        "modules": rows,
        "pair_is_nonisomorphic": True,
        "hom_to_tau_matrix": tau_hom,
        "ext1_matrix": ext,
    }


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path("data/auslander-questions/tau-rigid-composition-counterexample.json"))
    parser.add_argument("--verify", type=Path, help="Check an existing certificate against QPA")
    args = parser.parse_args()
    result = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "engine": "Python binding of the source-faithful QPA Rust port",
        "engine_version": version("qpa-rust"),
        "conventions": "Right modules; row vectors; traversal-order path products",
        "presentation": {"vertices": VERTICES, "arrows": [list(a) for a in ARROWS], "all_paths_of_length": 2},
        "checks": [check_field(qpa.Field.rational(), "Q"),
                   check_field(qpa.Field.prime(2), "F_2")],
    }
    if args.verify:
        previous = json.loads(args.verify.read_text())
        for key in ("presentation", "conventions", "checks"):
            assert previous[key] == result[key], f"Certificate mismatch: {key}"
        print(f"Verified {args.verify}: Q and F_2, all stated invariants passed")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(f"Wrote {args.output}: Q and F_2, all stated invariants passed")


if __name__ == "__main__":
    main()
