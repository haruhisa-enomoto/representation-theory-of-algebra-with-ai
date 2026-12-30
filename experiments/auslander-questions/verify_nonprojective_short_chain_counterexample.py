"""Check the nonprojective AUS-041 and AUS-042 witnesses with Python QPA.

The proof uses left modules with composition-order products; QPA right
modules with traversal-order products encode the same arrow representations.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path

import qpa

from lib.ar_knitting_qpa import knit_indecomposables


def presentation(framed):
    vertices = [str(i) for i in range(1, 7 if framed else 5)]
    arrows = [("1", "2", "a"), ("2", "1", "b"),
              ("1", "3", "c"), ("2", "4", "d")]
    if framed:
        arrows += [("5", "1", "u"), ("6", "2", "v")]
    return {"vertices": vertices, "arrows": [list(a) for a in arrows],
            "all_paths_of_length": 2}


def hom_dimension(source, target):
    return len(source.hom_basis_to(target) or [])


def compute(field, name, framed):
    spec = presentation(framed)
    algebra = qpa.QuotientAlgebra.truncated(
        field, qpa.Quiver(spec["vertices"], [tuple(a) for a in spec["arrows"]]), 2)
    size = len(spec["vertices"])
    dim = [1, 1] + [0] * (size - 2)
    modules = [algebra.module_from_integer_matrices(dim, [(a, [[1]])])
               for a in ("a", "b")]
    simples = algebra.simple_modules()
    projectives = algebra.indecomposable_projectives()
    expected_dimension = 12 if framed else 8
    assert int(algebra.dimension()) == expected_dimension
    assert not modules[0].isomorphic_to(modules[1])
    rows = []
    for i, module in enumerate(modules):
        tau = module.d_tr()
        assert hom_dimension(module, module) == 1
        assert not module.is_projective
        assert module.is_injective == (not framed)
        assert module.projective_dimension(2) == 1
        assert tau.isomorphic_to(simples[i + 2])
        assert tau.is_projective
        assert module.first_syzygy().isomorphic_to(simples[i + 2])
        resolution = module.projective_resolution()
        assert resolution.object(0).isomorphic_to(projectives[i])
        assert resolution.object(1).isomorphic_to(projectives[i + 2])
        assert resolution.object(2).is_zero
        assert hom_dimension(module, tau) == 0
        rows.append({"name": ["M", "N"][i],
                     "dimension_vector": module.dimension_vector,
                     "top_dimension_vector": module.top().dimension_vector,
                     "endomorphism_dimension": 1,
                     "is_projective": False,
                     "is_injective": module.is_injective,
                     "projective_dimension": 1,
                     "tau_dimension_vector": tau.dimension_vector,
                     "tau_is_simple_projective": True})

    census_rows = None
    if name == "F_2":
        expected_count = 18 if framed else 10
        census = knit_indecomposables(algebra, expected_count=expected_count)
        assert census.exhausted and census.module_count == expected_count
        census_rows = []
        for x in census.modules:
            homs, to_tau = [], []
            for i, module in enumerate(modules):
                homs.append(hom_dimension(module, x))
                to_tau.append(hom_dimension(x, module.d_tr()))
                assert homs[-1] * to_tau[-1] == 0
                assert homs[-1] == max(
                    0, x.dimension_vector[i] - x.dimension_vector[i + 2])
            census_rows.append({"dimension_vector": x.dimension_vector,
                                "top_dimension_vector": x.top().dimension_vector,
                                "hom_from_M_N": homs,
                                "hom_to_tau_M_N": to_tau})
        census_rows.sort(key=lambda row: (
            row["dimension_vector"], row["top_dimension_vector"]))
    return {"field": name, "framed": framed, "presentation": spec,
            "algebra_dimension": expected_dimension, "witnesses": rows,
            "ar_queue_exhausted": True if census_rows is not None else None,
            "complete_census": census_rows}


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument("--output", type=Path, default=Path(
        "data/auslander-questions/nonprojective-short-chain-counterexample.json"))
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "/root",
        "engine": "Python binding of the source-faithful QPA Rust port",
        "engine_version": version("qpa-rust"),
        "conventions": "Right modules; row vectors; traversal-order path products",
        "checks": [compute(field, name, framed)
                   for field, name in [(qpa.Field.rational(), "Q"),
                                       (qpa.Field.prime(2), "F_2")]
                   for framed in [False, True]],
    }
    if args.verify:
        previous = json.loads(args.verify.read_text())
        for key in ("conventions", "checks"):
            assert previous[key] == result[key], f"Certificate mismatch: {key}"
        print(f"Verified {args.verify}: both examples over Q and F_2")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(f"Wrote {args.output}: both examples over Q and F_2")


if __name__ == "__main__":
    main()
