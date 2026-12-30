"""Check the two-layer algebra built from the transpose of the rational terminal module."""

import argparse
import json
from pathlib import Path

import qpa
from sympy import Matrix, Symbol, factor

SOURCE = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")


def compute(source):
    record = json.loads(source.read_text())
    quiver = qpa.Quiver(
        [str(i) for i in record["vertices"]], list(map(tuple, record["arrows"]))
    )
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = []
    for terms in record["relations"]:
        relation = path.zero()
        for coefficient, word in terms:
            relation += path.element(quiver.path(word)).scale_left(
                path.field.element(coefficient)
            )
        relations.append(relation)
    algebra = path.quotient(relations).opposite()
    projectives = algebra.indecomposable_projectives()
    first, second = [
        algebra.homomorphism_of_projectives_from_matrix(
            [[algebra.generator(name)]], [5], [4]
        )
        for name in ("s3_op", "t3_op")
    ]
    presentation = first.add(second.scale(algebra.field.element(-2)))
    assert presentation.is_injective
    module = presentation.cokernel()
    old = Matrix([p.dimension_vector for p in projectives])
    dual = Matrix([module.hom_dimension_to(p) for p in projectives])
    big = old.row_join(dual).col_join(
        Matrix([module.dimension_vector + [module.hom_dimension_to(module)]])
    )
    z = Symbol("z", nonzero=True)
    cartan = old.row_join(z * big[:, :5].T).col_join((z * big[:5, :].T).row_join(big))
    witness = []
    for block in (cartan, cartan.T):
        column = block.inv() * block.T.subs(z, 1 / z)[:, 10:11]
        witness.append(factor(column[0]))
    expected = [-3 * (z**2 + 1) / (z * (z**2 - 1)), 6 * z / (z**2 - 1)]
    assert all(
        (actual - target).cancel() == 0 for actual, target in zip(witness, expected)
    )
    # Reduce the determinant to the five-dimensional Schur complement.
    gram = old.inv() * big[:, :5].T * big.inv() * big[:5, :].T
    polynomial = gram.charpoly()
    determinant = factor(
        old.det()
        * big.det()
        * z**10
        * polynomial.as_expr().subs(polynomial.gen, 1 / z**2)
    )
    assert (determinant - (1 - z**2) ** 5).expand() == 0
    assert sum(cartan.subs(z, 1)) == 1577
    return {
        "field": "Q",
        "dimension": 1577,
        "old_right_projective_rows": [list(map(int, row)) for row in old.tolist()],
        "big_right_projective_rows": [list(map(int, row)) for row in big.tolist()],
        "crossing_determinant": str(determinant),
        "column_10_at_row_0": [str(v) for v in witness],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    record = compute(args.source)
    if args.verify:
        if json.loads(args.verify.read_text()) != record:
            raise ValueError(
                "The two-layer calculation differs from the stored certificate."
            )
    else:
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(
        "Verified the projective presentation, dimension 1577 and both crossing-degree obstructions."
    )


if __name__ == "__main__":
    main()
