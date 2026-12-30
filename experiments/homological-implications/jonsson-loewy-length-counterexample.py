#!/usr/bin/env python3
"""Generate or verify the fixed F_3 line/star Brauer-tree certificate.

Run from the repository root using uv run. QPA owns quotient-algebra and
module operations. This program does not compute a derived equivalence or
its bimodules; the accompanying mathematical proof supplies that step.
"""

import argparse
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa


PRESENTATIONS = {
    "line": {
        "vertices": ["1", "2", "3"],
        "arrows": [["1", "2", "a"], ["2", "1", "b"],
                   ["2", "3", "c"], ["3", "2", "d"]],
        "relations": ["ac", "db", "ba-cd", "aba", "dcd"],
    },
    "star": {
        "vertices": ["1", "2", "3"],
        "arrows": [["1", "2", "x"], ["2", "3", "y"], ["3", "1", "z"]],
        "relations": ["xyzx", "yzxy", "zxyz"],
    },
}

EXPECTED = {
    "line": {
        "dimension": 10,
        "loewy_length": 3,
        "radical_layer_dimensions": [3, 4, 3],
        "projective_dimension_vectors": [[2, 1, 0], [1, 2, 1], [0, 1, 2]],
        "projective_radical_layers": [
            [[1, 0, 0], [0, 1, 0], [1, 0, 0]],
            [[0, 1, 0], [1, 0, 1], [0, 1, 0]],
            [[0, 0, 1], [0, 1, 0], [0, 0, 1]],
        ],
        "injective_dimension_vectors": [[2, 1, 0], [1, 2, 1], [0, 1, 2]],
    },
    "star": {
        "dimension": 12,
        "loewy_length": 4,
        "radical_layer_dimensions": [3, 3, 3, 3],
        "projective_dimension_vectors": [[2, 1, 1], [1, 2, 1], [1, 1, 2]],
        "projective_radical_layers": [
            [[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 0, 0]],
            [[0, 1, 0], [0, 0, 1], [1, 0, 0], [0, 1, 0]],
            [[0, 0, 1], [1, 0, 0], [0, 1, 0], [0, 0, 1]],
        ],
        "injective_dimension_vectors": [[2, 1, 1], [1, 2, 1], [1, 1, 2]],
    },
}


def construct():
    field = qpa.Field.prime(3)
    quiver = qpa.Quiver(PRESENTATIONS["line"]["vertices"], [tuple(arrow) for arrow in PRESENTATIONS["line"]["arrows"]])
    path_algebra = qpa.PathAlgebra(field, quiver)
    a, b, c, d = [path_algebra.generator(name) for name in "abcd"]
    line = path_algebra.quotient([a*c, d*b, b*a-c*d, a*b*a, d*c*d])
    star_quiver = qpa.Quiver(PRESENTATIONS["star"]["vertices"], [tuple(arrow) for arrow in PRESENTATIONS["star"]["arrows"]])
    star = qpa.QuotientAlgebra.truncated(field, star_quiver, 4)
    return {"line": line, "star": star}


def compute():
    result = {}
    for name, algebra in construct().items():
        projectives = algebra.indecomposable_projectives()
        layers = [module.radical_series() for module in projectives]
        ll = algebra.loewy_length
        result[name] = {
            "dimension": int(algebra.dimension()),
            "loewy_length": ll,
            "radical_layer_dimensions": [
                sum(sum(series[i]) if i < len(series) else 0 for series in layers)
                for i in range(ll)
            ],
            "projective_dimension_vectors": [module.dimension_vector for module in projectives],
            "projective_radical_layers": layers,
            "injective_dimension_vectors": [module.dimension_vector for module in algebra.indecomposable_injectives()],
        }
    if result != EXPECTED:
        raise RuntimeError("The fixed witness does not have the expected exact QPA invariants: " + repr(result))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["generate", "check"])
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    result = compute()
    if args.mode == "generate":
        record = {
            "schema": "jonsson-loewy-counterexample-v1",
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "constructing_agent": "/root/fresh_candidates",
            "backend": "QPA source-faithful Rust Python binding",
            "qpa_rust_version": version("qpa-rust"),
            "python_version": platform.python_version(),
            "field": "GF(3)",
            "module_side": "right",
            "path_product": "left-to-right traversal",
            "scope": "The two fixed quotient algebras and the displayed projective radical layers over GF(3); the equivalence and algebraically closed field statement are proved separately.",
            "presentations": PRESENTATIONS,
            "invariants": result,
        }
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(record, indent=2) + "\n")
    else:
        record = json.loads(args.certificate.read_text())
        required = {
            "schema": "jonsson-loewy-counterexample-v1",
            "field": "GF(3)",
            "module_side": "right",
            "path_product": "left-to-right traversal",
            "presentations": PRESENTATIONS,
            "invariants": result,
        }
        for key, value in required.items():
            if record.get(key) != value:
                raise RuntimeError(f"Certificate mismatch at {key}")
    digest = hashlib.sha256(args.certificate.read_bytes()).hexdigest()
    print(f"PASS {args.mode}: line dim=10 LL=3; star dim=12 LL=4; all projective layers checked over GF(3)")
    print(f"QPA qpa-rust {version('qpa-rust')}; certificate {args.certificate}; SHA256 {digest}")


if __name__ == "__main__":
    main()
