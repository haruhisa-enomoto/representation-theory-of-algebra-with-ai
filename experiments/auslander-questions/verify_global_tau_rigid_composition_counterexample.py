"""Verify the complete four-vertex AUS-044 example with Python QPA.

The proof uses left modules and composition-order products. QPA right modules
with traversal-order products encode the same arrow representations.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path

import qpa

from lib.ar_knitting_qpa import knit_indecomposables


VERTICES = [str(i) for i in range(1, 5)]
ARROWS = [(str(i), str(i + 1), f"a{i}") for i in range(1, 4)] + [
    (str(i + 1), str(i), f"b{i}") for i in range(1, 4)
]


def hom_dimension(source, target):
    return len(source.hom_basis_to(target) or [])


def compute(field, name):
    algebra = qpa.QuotientAlgebra.truncated(field, qpa.Quiver(VERTICES, ARROWS), 2)
    assert algebra.dimension() == "10"
    modules, rows = [], []
    witnesses = {}
    for start in range(1, 5):
        for end in range(start, 5):
            for parity in ([None] if start == end else [0, 1]):
                dimension_vector = [int(start <= i <= end) for i in range(1, 5)]
                active = [f"{'a' if i % 2 == parity else 'b'}{i}"
                          for i in range(start, end)]
                module = algebra.module_from_integer_matrices(
                    dimension_vector, [(arrow, [[1]]) for arrow in active]
                )
                translate = module.d_tr()
                assert hom_dimension(module, module) == 1
                assert hom_dimension(module, translate) == 0
                assert all(not module.isomorphic_to(other) for other in modules)
                modules.append(module)
                rows.append({
                    "interval": [start, end],
                    "source_parity": parity,
                    "dimension_vector": dimension_vector,
                    "nonzero_arrows": active,
                    "endomorphism_dimension": 1,
                    "hom_to_tau_dimension": 0,
                    "is_projective": module.is_projective,
                    "is_injective": module.is_injective,
                    "tau_dimension_vector": translate.dimension_vector,
                })
                if (start, end) == (1, 4):
                    witnesses[parity] = module
    assert len(modules) == 16
    # The knitting backend's decomposition operation requires a finite field.
    census = None
    if name == "F_2":
        census = knit_indecomposables(algebra, expected_count=16)
        assert census.exhausted
        assert len(census.modules) == 16
        assert all(sum(module.isomorphic_to(x) for x in modules) == 1
                   for module in census.modules)
    pair = [witnesses[1], witnesses[0]]
    assert all(not x.is_projective and not x.is_injective for x in pair)
    assert pair[0].d_tr().isomorphic_to(algebra.simple_modules()[1])
    assert pair[1].d_tr().isomorphic_to(algebra.simple_modules()[2])
    tau_hom = [[hom_dimension(x, y.d_tr()) for y in pair] for x in pair]
    assert tau_hom == [[0, 1], [1, 0]]
    assert sum(r["is_projective"] for r in rows) == 4
    assert sum(r["is_injective"] for r in rows) == 4
    return {
        "field": name,
        "algebra_dimension": 10,
        "indecomposables": rows,
        "ar_queue_exhausted": True if census else None,
        "ar_census_count": 16 if census else None,
        "ar_census_matches_explicit_list": True if census else None,
        "witnesses_nonprojective_and_noninjective": True,
        "witness_hom_to_tau_matrix": tau_hom,
    }


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument("--output", type=Path, default=Path(
        "data/auslander-questions/global-tau-rigid-composition-counterexample.json"))
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "engine": "Python binding of the source-faithful QPA Rust port",
        "engine_version": version("qpa-rust"),
        "conventions": "Right modules, row vectors, traversal-order path products",
        "presentation": {"vertices": VERTICES, "arrows": [list(a) for a in ARROWS],
                         "all_paths_of_length": 2},
        "checks": [compute(qpa.Field.rational(), "Q"),
                   compute(qpa.Field.prime(2), "F_2")],
    }
    if args.verify:
        previous = json.loads(args.verify.read_text())
        for key in ("conventions", "presentation", "checks"):
            assert previous[key] == result[key], f"Certificate mismatch: {key}"
        print(f"Verified {args.verify}: 16 explicit modules over Q and F_2; F_2 census")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(f"Wrote {args.output}: 16 explicit modules over Q and F_2; F_2 census")


if __name__ == "__main__":
    main()
