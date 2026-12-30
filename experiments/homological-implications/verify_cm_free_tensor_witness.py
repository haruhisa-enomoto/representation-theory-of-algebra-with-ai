"""Check the two-periodic CM-free tensor witness with the Rust QPA binding.

The proof note supplies CM-freeness and the all-field argument. This verifies
one period and its algebra dual over Q and F_2, with no search.
"""

import argparse
import importlib.metadata
import json
from pathlib import Path

import qpa


def check(field, label):
    a = qpa.QuotientAlgebra.truncated(
        field, qpa.Quiver(["1", "2"], [("1", "1", "a"), ("1", "2", "b")]), 2
    )
    opposite = qpa.QuotientAlgebra.truncated(
        field, qpa.Quiver(["1", "2"], [("1", "1", "a"), ("2", "1", "b")]), 2
    )
    # Right modules over A^op tensor A encode left modules over A tensor A^op.
    tensor = qpa.QuiverAlgebra.from_quotient_algebra(opposite).tensor_product(
        qpa.QuiverAlgebra.from_quotient_algebra(a)
    )
    algebra = tensor.quotient
    assert a.dimension() == opposite.dimension() == "4"
    assert algebra.dimension() == "16"
    projective = algebra.indecomposable_projectives()[0]
    assert projective.dimension_vector == [4, 2, 0, 0]
    generator = projective.basis_elements()[0]
    # Confirm that the chosen vector is a top generator at (1,1).
    assert (generator.act_by_quotient_element(algebra.generator("1_1")) - generator).is_zero
    x, y = algebra.generator("a_1"), algebra.generator("1_a")
    plus = generator.act_by_quotient_element(x + y).hom_from_projective()
    minus = generator.act_by_quotient_element(x - y).hom_from_projective()
    plus_star = plus.star_between_projectives([1], [1])
    minus_star = minus.star_between_projectives([1], [1])

    records = []
    for name, first, second, expected in [
        ("original", plus, minus, [2, 1, 0, 0]),
        ("algebra_dual", plus_star, minus_star, [2, 0, 1, 0]),
    ]:
        assert first.compose(second).is_zero and second.compose(first).is_zero
        # Zero composites give containment; equal dimensions give equality.
        assert first.kernel().dimension_vector == second.image_module().dimension_vector == expected
        assert second.kernel().dimension_vector == first.image_module().dimension_vector == expected
        records.append({
            "complex": name,
            "term": first.source.dimension_vector,
            "kernel_plus": first.kernel().dimension_vector,
            "image_minus": second.image_module().dimension_vector,
            "kernel_minus": second.kernel().dimension_vector,
            "image_plus": first.image_module().dimension_vector,
            "both_composites_zero": True,
        })

    witness = plus.cokernel()
    assert witness.dimension == 3 and not witness.is_projective
    assert witness.top().dimension_vector == [1, 0, 0, 0]
    factor_ext = []
    for factor in (a, opposite):
        projectives = factor.indecomposable_projectives()
        regular = qpa.MatrixModule.direct_sum(projectives)
        factor_ext.append(factor.simple_modules()[0].ext1(regular).dimension)
    assert factor_ext == [2, 1]
    return {
        "field": label,
        "factor_dimensions": [4, 4],
        "tensor_dimension": 16,
        "right_factor_simple_Ext1_into_regular": factor_ext,
        "periodic_complexes": records,
        "witness_dimension_vector": witness.dimension_vector,
        "witness_top": witness.top().dimension_vector,
        "witness_projective": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify", type=Path, help="Compare with a saved certificate.")
    args = parser.parse_args()
    result = {
        "engine": "Rust QPA via Python",
        "version": importlib.metadata.version("qpa-rust"),
        "module_side": "right over A^op tensor A; left over Lambda=A tensor A^op",
        "paths": "traversal order",
        "scope": "exact single periods and algebra duals over Q and F_2",
        "cases": [check(qpa.Field.rational(), "Q"), check(qpa.Field.prime(2), "F_2")],
    }
    if args.verify:
        saved = json.loads(args.verify.read_text())
        assert saved["cases"] == result["cases"], "Certificate invariants differ"
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered)
    print(rendered, end="")


if __name__ == "__main__":
    main()
