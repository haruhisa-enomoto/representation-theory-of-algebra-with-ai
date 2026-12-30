"""Check the seven-dimensional eventual-regular-Ext witness over Q.

This is a bounded check through Ext degree six. The proof note establishes
the infinite tail and both infinite regular injective dimensions symbolically.
"""

import argparse
import importlib.metadata
import json
from pathlib import Path

import qpa


def check():
    field = qpa.Field.rational()
    quiver = qpa.Quiver(
        ["old", "new"],
        [("old", "old", "x"), ("old", "old", "y"), ("new", "old", "c")],
    )
    paths = qpa.PathAlgebra(field, quiver)
    x, y, c = [paths.generator(name) for name in ("x", "y", "c")]
    # Lambda=B^op; traversal-order paths encode paper-left B-modules.
    algebra = paths.quotient(
        [x * x, y * y, y * x + (x * y).scale_left(field.element(2)), c * x - c * y]
    )
    assert algebra.dimension() == "7"
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    assert [m.dimension_vector for m in projectives] == [[4, 0], [2, 1]]
    assert [m.dimension_vector for m in injectives] == [[4, 2], [0, 1]]
    regular = qpa.MatrixModule.direct_sum(projectives)
    dual_regular = qpa.MatrixModule.direct_sum(injectives)
    assert regular.socle().dimension_vector == [2, 0]

    rows = []
    current = dual_regular
    for degree in range(1, 7):
        dimension = current.ext1(regular).dimension
        rows.append({
            "degree": degree,
            "source_syzygy_dimension_vector": current.dimension_vector,
            "regular_Ext_dimension": dimension,
        })
        current = current.first_syzygy()
    assert [row["regular_Ext_dimension"] for row in rows] == [6, 3, 0, 0, 0, 0]
    assert [row["source_syzygy_dimension_vector"] for row in rows] == [[4, 3]] + [[6, 0]] * 5

    contributions = []
    for injective in injectives:
        first = injective.first_syzygy()
        contributions.append({
            "injective_dimension_vector": injective.dimension_vector,
            "first_syzygy_dimension_vector": first.dimension_vector,
            "Ext2_into_regular": first.ext1(regular).dimension,
        })
    assert [row["Ext2_into_regular"] for row in contributions] == [2, 1]
    return {
        "field": "Q",
        "parameters": {"q": 2, "t": 1},
        "algebra_dimension": 7,
        "right_projective_dimension_vectors": [m.dimension_vector for m in projectives],
        "right_injective_dimension_vectors": [m.dimension_vector for m in injectives],
        "right_regular_socle_dimension_vector": regular.socle().dimension_vector,
        "regular_Ext": rows,
        "injective_Ext2_contributions": contributions,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = {
        "engine": "Rust QPA via Python",
        "version": importlib.metadata.version("qpa-rust"),
        "module_side": "right over Lambda=B^op, encoding left B-modules",
        "path_convention": "traversal order",
        "relations": ["x*x", "y*y", "y*x+2*x*y", "c*x-c*y"],
        "scope": "exact rational Ext degrees 1 through 6 and listed module invariants",
        "case": check(),
    }
    if args.verify:
        saved = json.loads(args.verify.read_text())
        for key in ("module_side", "path_convention", "relations", "scope", "case"):
            assert saved[key] == result[key], f"Certificate mismatch: {key}"
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered)
    print(rendered, end="")


if __name__ == "__main__":
    main()
