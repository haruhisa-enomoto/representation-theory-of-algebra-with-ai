"""Replay the existing exact nine-pair A25 Hom/Ext1 certificate over Q.

Standalone input, copied from the source-faithful original computation.
No experiment is imported and no module operation is implemented here.
"""
import argparse
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import time

import qpa


RELATIONS = [
    [(-1, 1, 1), (2, 1, 2), (1, 2, 1), (-2, 2, 2), (2, 3, 3), (2, 4, 3)],
    [(2, 1, 2), (1, 2, 1), (-3, 2, 2), (-2, 3, 3)],
    [(-1, 1, 3), (2, 2, 3)],
    [(-2, 1, 4), (-2, 3, 1), (1, 3, 2), (1, 4, 2), (-2, 5, 3)],
    [(1, 1, 4), (-1, 2, 4), (-2, 3, 1), (1, 3, 2), (-2, 5, 3)],
    [(1, 1, 4), (-2, 3, 1), (-2, 4, 1), (1, 4, 2)],
    [(2, 3, 4), (-1, 4, 4), (1, 5, 1), (1, 5, 2)],
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    field = qpa.Field.rational()
    quiver = qpa.Quiver(["1", "2", "3"],
        [("1", "2", f"a{i}") for i in range(1, 5)] +
        [("2", "3", f"b{j}") for j in range(1, 6)])
    path = qpa.PathAlgebra(field, quiver)
    relations = []
    for terms in RELATIONS:
        summands = [(path.generator(f"a{i}") * path.generator(f"b{j}")).scale_left(field.element(c))
                    for c, j, i in terms]
        relation = summands[0]
        for term in summands[1:]:
            relation = relation + term
        relations.append(relation)
    algebra = path.quotient(relations)
    assert algebra.dimension() == "25"
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    records = []
    for i, source in enumerate(injectives):
        for j, target in enumerate(projectives):
            row = {"injective": i, "projective": j,
                   "hom": len(source.hom_basis_to(target) or []),
                   "ext1": int(source.ext1(target).dimension)}
            records.append(row)
            print(json.dumps(row), flush=True)
    result = {
        "field": "Q", "engine": "qpa-rust", "version": version("qpa-rust"),
        "convention": "QPA right row modules; paths multiply in traversal order",
        "source": "Liu-Shen arXiv:2609.27191v1, draft5.tex lines167-298",
        "scope": "Ext0 and Ext1 of the nine injective-projective pairs",
        "algebra_dimension": 25, "relations": RELATIONS,
        "relation_sha256": hashlib.sha256(json.dumps(RELATIONS, separators=(",", ":")).encode()).hexdigest(),
        "projective_dimension_vectors": [m.dimension_vector for m in projectives],
        "injective_dimension_vectors": [m.dimension_vector for m in injectives],
        "records": records, "elapsed_seconds": time.monotonic() - start,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    assert all(row["hom"] == row["ext1"] == 0 for row in records)


if __name__ == "__main__":
    main()
