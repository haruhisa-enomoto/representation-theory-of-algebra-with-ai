"""Verify one fixed trace obstruction over QQ; no candidate search.

Run with --write to regenerate the local certificate, then without arguments
to compare a fresh QPA calculation against it. Paths multiply left to right.
"""

import argparse
import importlib.metadata
import json
from datetime import datetime
from pathlib import Path

import qpa


CERTIFICATE = Path(
    "data/cartan-determinant-proof/minimal-trace-nonvanishing.json"
)


def resolution_tops(module, length):
    resolution = module.projective_resolution()
    return [resolution.object(i).top().dimension_vector for i in range(length)]


def check():
    quiver = qpa.Quiver(
        ["0", "1"],
        [("0", "1", "a"), ("0", "1", "b"),
         ("1", "0", "c"), ("1", "0", "d")],
    )
    parent = qpa.PathAlgebra(qpa.Field.rational(), quiver)

    def word(path):
        return parent.element(quiver.path(list(path)))

    relations = [word("ac"), word("ad"), word("bc"), word("ca") + word("db")]
    algebra = parent.quotient(relations)
    projectives = algebra.indecomposable_projectives()
    simples = algebra.simple_modules()
    module = algebra.module_from_integer_matrices(
        [1, 1], [(arrow, [[int(arrow == "a")]]) for arrow in "abcd"]
    )
    opposite = algebra.opposite()
    # Identified with Hom(H,A) by the explicit path calculation in the note.
    dual = opposite.module_from_integer_matrices(
        [1, 1], [(arrow + "_op", [[int(arrow == "c")]]) for arrow in "abcd"]
    )
    hom_bases = [module.hom_basis_to(p) or [] for p in projectives]
    assert all(len(basis) == 1 for basis in hom_bases)
    assert all(basis[0].kernel().is_zero for basis in hom_bases)
    quotient = parent.quotient(relations + [word("bd")])
    record = {
        "field": "QQ",
        "module_side": "right; L is right over the opposite algebra",
        "vertices": ["0", "1"],
        "arrows": [["0", "1", "a"], ["0", "1", "b"],
                   ["1", "0", "c"], ["1", "0", "d"]],
        "relations": ["ac", "ad", "bc", "ca+db"],
        "dimension": int(algebra.dimension()),
        "cartan": [p.dimension_vector for p in projectives],
        "simple_pd": [s.projective_dimension(5) for s in simples],
        "simple_resolution_tops": [resolution_tops(s, 6) for s in simples],
        "projective_layers": [p.radical_series() for p in projectives],
        "H_dimension": module.dimension_vector,
        "H_arrow_scalars": [1, 0, 0, 0],
        "H_pd": module.projective_dimension(3),
        "H_resolution_tops": resolution_tops(module, 4),
        "H_end_dimension": len(module.hom_basis_to(module) or []),
        "H_dual_dimension": [len(basis) for basis in hom_bases],
        "H_embeddings_in_projectives": [True, True],
        "L_opposite_arrow_scalars": [0, 0, 1, 0],
        "L_pd": dual.projective_dimension(3),
        "tensor_dimension": module.tensor_product(dual).dimension,
        "trace_quotient_dimension": int(quotient.dimension()),
        "trace_quotient_cartan": [
            p.dimension_vector for p in quotient.indecomposable_projectives()
        ],
    }
    assert record["dimension"] == 13
    assert record["cartan"] == [[2, 3], [3, 5]]
    assert record["simple_pd"] == [4, 3]
    assert record["simple_resolution_tops"] == [
        [[1, 0], [0, 2], [3, 0], [0, 1], [1, 0], [0, 0]],
        [[0, 1], [2, 0], [0, 1], [1, 0], [0, 0], [0, 0]],
    ]
    assert record["H_pd"] == record["L_pd"] == 2
    assert record["H_resolution_tops"] == [[1, 0], [0, 1], [1, 0], [0, 0]]
    assert record["H_end_dimension"] == 1
    assert record["tensor_dimension"] == 1
    assert record["trace_quotient_dimension"] == 9
    assert record["trace_quotient_cartan"] == [[1, 2], [2, 4]]
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    record = check()
    if args.write:
        CERTIFICATE.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "schema": 1,
            "date": datetime.now().astimezone().isoformat(),
            "agent": "/root",
            "engine": "qpa-rust Python binding",
            "engine_version": importlib.metadata.version("qpa-rust"),
            "scope": "one specified rational algebra and its specified modules",
            "witness": record,
        }
        CERTIFICATE.write_text(json.dumps(payload, indent=2) + "\n")
        print(f"Wrote {CERTIFICATE}")
    else:
        payload = json.loads(CERTIFICATE.read_text())
        assert payload["schema"] == 1
        assert payload["witness"] == record, "Certificate differs from QPA calculation"
        print("Verified: dim A=13, gl.dim A=4, det C=1, tensor dimension=1,")
        print("and the trace quotient has singular Cartan matrix [[1,2],[2,4]].")


if __name__ == "__main__":
    main()
