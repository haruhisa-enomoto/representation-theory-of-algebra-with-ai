"""Compare five AR translates with five syzygies over the two-loop algebra."""

import argparse
import importlib.metadata
import json
from pathlib import Path

import qpa


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    algebra = qpa.QuotientAlgebra.truncated(
        qpa.Field.rational(),
        qpa.Quiver(["v"], [("v", "v", "x"), ("v", "v", "y")]),
        2,
    )
    forward = backward = syzygy = algebra.simple_modules()[0]
    rows = []
    for n in range(5):
        row = {
            "n": n,
            "tau_length": forward.dimension,
            "tau_inverse_length": backward.dimension,
            "syzygy_length": syzygy.dimension,
        }
        assert row["tau_length"] == row["tau_inverse_length"] == 4 * n + 1
        assert row["syzygy_length"] == 2**n
        rows.append(row)
        if n < 4:
            forward = forward.d_tr()
            backward = backward.tr_d()
            syzygy = syzygy.first_syzygy()
    result = {
        "engine": "qpa-rust Python binding",
        "version": importlib.metadata.version("qpa-rust"),
        "field": "Q",
        "side": "right",
        "presentation": "one vertex, loops x,y, all length-two paths zero",
        "path_convention": "traversal order",
        "algebra_dimension": algebra.dimension(),
        "scope": "n=0,...,4 only",
        "rows": rows,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
