"""Verify the AUS-055 finite-type boundary example with Python QPA."""

from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path

import qpa

from lib.ar_knitting_qpa import knit_indecomposables


def compute():
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(["1", "2"], [("1", "1", "x"), ("1", "2", "b")])
    path_algebra = qpa.PathAlgebra(field, quiver)
    algebra = path_algebra.quotient([path_algebra.generator("x").pow(2)])
    jordan = [[0, 1], [0, 0]]
    module = algebra.module_from_integer_matrices(
        [2, 2], [("x", jordan), ("b", [[1, 0], [0, 1]])]
    )
    endomorphism = module.homomorphism_to(module, [
        [[field.element(entry) for entry in row] for row in jordan]
        for _ in range(2)
    ])
    assert algebra.dimension() == "5"
    assert module.isomorphic_to(algebra.indecomposable_projectives()[0])
    assert module.endomorphism_algebra().dimension == 2
    assert not endomorphism.is_zero
    assert endomorphism.compose(endomorphism).is_zero
    assert module.socle().dimension_vector == [0, 2]
    assert not module.socle_inclusion().compose(endomorphism).is_zero
    source = algebra.module_from_integer_matrices([2, 0], [("x", jordan)])
    assert source.isomorphic_to(module.tr_d())
    assert source.d_tr().isomorphic_to(module)
    assert source.ext1(algebra.simple_modules()[1]).dimension == 2
    census = knit_indecomposables(algebra, expected_count=7)
    assert census.exhausted
    rows = sorted(
        [[*item.dimension_vector, item.endomorphism_algebra().dimension]
         for item in census.modules]
    )
    assert rows == [[0, 1, 1], [1, 0, 1], [1, 1, 1], [2, 0, 2],
                    [2, 1, 1], [2, 1, 2], [2, 2, 2]]
    return {
        "field": "F_2",
        "presentation": {"vertices": ["1", "2"],
                         "arrows": [["1", "1", "x"], ["1", "2", "b"]],
                         "relations": ["x*x"]},
        "algebra_dimension": 5,
        "module": {"dimension_vector": [2, 2], "x": jordan,
                   "b": [[1, 0], [0, 1]], "socle_dimension_vector": [0, 2]},
        "endomorphism_vertex_matrices": [jordan, jordan],
        "endomorphism_square_zero": True,
        "endomorphism_nonzero_on_socle": True,
        "tau_inverse_dimension_vector": [2, 0],
        "ext1_to_simple_2_dimension": 2,
        "complete_ar_census": rows,
        "ar_queue_exhausted": True,
    }


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument("--output", type=Path, default=Path(
        "data/auslander-questions/ext-semisimplicity/finite-type-counterexample.json"))
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "engine": "Python binding of the source-faithful QPA Rust port",
        "engine_version": version("qpa-rust"),
        "conventions": "Right modules, row vectors, traversal-order products",
        "checks": compute(),
    }
    if args.verify:
        previous = json.loads(args.verify.read_text())
        for key in ("conventions", "checks"):
            assert previous[key] == result[key], f"Certificate mismatch: {key}"
        print(f"Verified {args.verify}")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
