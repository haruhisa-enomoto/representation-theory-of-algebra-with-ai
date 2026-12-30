"""Check the four adjacent intervals and their projective-cover exchanges over the rationals."""

import argparse
from datetime import datetime, timezone
from importlib.metadata import version
import json
import platform
from pathlib import Path

import qpa
import sympy as sp


def endpoint_syzygy(projectives, last_simple, interval):
    kernel = interval.projective_cover().kernel()
    maps = kernel.hom_basis_to(kernel)
    matrices = [
        sp.Matrix([[sp.Rational(str(c)) for c in row] for row in f.endomorphism_matrix()]).todok()
        for f in maps
    ]
    pairing = sp.Matrix(len(matrices), len(matrices), lambda i, j:
                        sum(c * matrices[j].get((b, a), 0) for (a, b), c in matrices[i].items()))
    assert len(matrices) == 41 and pairing.rank() == 1
    summands = [*projectives, last_simple, kernel]
    cartan = sp.Matrix([[u.hom_dimension_to(v) for v in summands] for u in summands])
    assert sum(cartan) == 749 and cartan.det() == 19
    products = [cartan.inv() * cartan.T, cartan.T.inv() * cartan]
    for product in products:
        assert all(any(x.q != 1 for x in product.col(j)) for j in range(product.cols))
    return {"syzygy": kernel.dimension_vector, "endomorphism_dimension": 41, "trace_rank": 1,
            "cartan": [[int(x) for x in row] for row in cartan.tolist()], "dimension": 749, "determinant": 19,
            "first_entries": [str(product[0, 0]) for product in products]}


def check_intervals(opposite):
    """Input is the canonical travel-order Gamma336 presentation R^op."""
    assert int(opposite.dimension()) == 336
    algebra = opposite.opposite()
    projectives = algebra.indecomposable_projectives()
    assert len(projectives) == 5
    last_simple = algebra.simple_modules()[4]
    by_interval = []
    for i in range(1, 5):
        dimensions = [int(v in (i - 1, i)) for v in range(5)]
        interval = opposite.module_from_matrices(dimensions, [(f"s{i-1}", [[1]])])
        dual = interval.dual()
        assert dual.dimension_vector == dimensions
        row = [dual.hom_dimension_to(projective) for projective in projectives]
        assert row == [0] * 5, (i, row)
        ext = [dual.ext1_dimension(module) for module in [*projectives, last_simple]]
        from_simple = last_simple.hom_dimension_to(dual)
        assert ext == ([0] * 6 if i < 4 else [13, 41, 50, 28, 6, 4])
        assert from_simple == int(i == 4)
        by_interval.append({"index": i, "hom_to_projectives": row,
                            "ext1_to_projectives_and_last_simple": ext,
                            "hom_from_last_simple": from_simple})
        if i == 4:
            by_interval[-1]["endpoint_syzygy"] = endpoint_syzygy(projectives, last_simple, dual)
    return by_interval


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path(
        "data/openai-homological-counterexample-audit/gamma336-verification.json"
    ))
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    source = json.loads(args.source.read_text())
    quiver = qpa.Quiver([str(v) for v in source["vertices"]], [tuple(a) for a in source["arrows"]])
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = []
    for terms in source["relations"]:
        element = path.zero()
        for coefficient, word in terms:
            element += path.element(quiver.path(word)).scale_left(path.field.element(coefficient))
        relations.append(element)
    opposite = path.quotient(relations)
    rows = check_intervals(opposite)
    if args.verify:
        assert rows == json.loads(args.verify.read_text())["intervals"]
    else:
        record = {"qpa_rust": version("qpa-rust"), "field": "Q", "sympy": sp.__version__, "python": platform.python_version(),
                  "platform": platform.platform(), "utc": datetime.now(timezone.utc).isoformat(),
                  "presentation": str(args.source), "intervals": rows}
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    print("Verified the four intervals over the rational 336-dimensional algebra.")


if __name__ == "__main__":
    main()
