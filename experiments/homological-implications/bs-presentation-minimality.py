#!/usr/bin/env python3
"""Generate/check the fixed GF(3) arrow-transvection algebra certificate.

This checks finite quotient data only. The accompanying proof establishes
geometric irreducibility in all dimensions and fixed-presentation minimality.
Both command-line arguments are required; no default output path is used.
"""

import argparse
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa


PRESENTATION = {
    "vertices": ["1", "2", "3"],
    "arrows": [["1", "1", "x"], ["2", "2", "y"],
               ["1", "2", "c"], ["1", "3", "a"], ["3", "2", "b"]],
    "untwisted_relations": ["x*x", "y*y", "x*c-c*y"],
    "twisted_relations": ["x*x", "y*y", "x*c-c*y+x*a*b-a*b*y"],
    "forward_arrow_image": "c -> c+a*b",
    "inverse_arrow_image": "c -> c-a*b",
}

EXPECTED_ALGEBRA = {
    "dimension": 15,
    "loewy_length": 5,
    "projective_dimension_vectors": [[2, 6, 2], [0, 2, 0], [0, 2, 1]],
    "projective_radical_layers": [
        [[1, 0, 0], [1, 1, 1], [0, 2, 1], [0, 2, 0], [0, 1, 0]],
        [[0, 1, 0], [0, 1, 0]],
        [[0, 0, 1], [0, 1, 0], [0, 1, 0]],
    ],
    "xaby_nonzero": True,
    "substituted_relations_zero": [True, True, True],
}


def compute():
    field = qpa.Field.prime(3)
    quiver = qpa.Quiver(PRESENTATION["vertices"],
                        [tuple(a) for a in PRESENTATION["arrows"]])
    path_algebra = qpa.PathAlgebra(field, quiver)
    x, y, c, a, b = [path_algebra.generator(t) for t in ["x", "y", "c", "a", "b"]]
    algebras = {
        "untwisted": path_algebra.quotient([x*x, y*y, x*c-c*y]),
        "twisted": path_algebra.quotient([x*x, y*y, x*c-c*y+x*a*b-a*b*y]),
    }
    result = {}
    for name, algebra in algebras.items():
        projectives = algebra.indecomposable_projectives()
        x, y, c, a, b = [algebra.generator(t) for t in ["x", "y", "c", "a", "b"]]
        if name == "twisted":
            # Images of the untwisted defining relations under c -> c+ab.
            changed_c = c+a*b
            mapped = [x*x, y*y, x*changed_c-changed_c*y]
        else:
            # Images of the twisted defining relations under c -> c-ab.
            changed_c = c-a*b
            mapped = [x*x, y*y, x*changed_c-changed_c*y+x*a*b-a*b*y]
        result[name] = {
            "dimension": int(algebra.dimension()),
            "loewy_length": algebra.loewy_length,
            "projective_dimension_vectors": [p.dimension_vector for p in projectives],
            "projective_radical_layers": [p.radical_series() for p in projectives],
            "xaby_nonzero": not (x*a*b*y).is_zero,
            "substituted_relations_zero": [r.is_zero for r in mapped],
        }
        if result[name] != EXPECTED_ALGEBRA:
            raise RuntimeError(f"Unexpected exact QPA data for {name}: {result[name]!r}")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["generate", "check"])
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    invariants = compute()
    fixed = {
        "schema": "geometric-irreducibility-fixed-presentation-v1",
        "field": "GF(3)",
        "module_side": "right",
        "path_product": "left-to-right traversal",
        "presentation": PRESENTATION,
        "invariants": invariants,
    }
    if args.mode == "generate":
        record = {
            **fixed,
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "constructing_agent": "/root/fresh_candidates",
            "backend": "QPA source-faithful Rust Python binding",
            "qpa_rust_version": version("qpa-rust"),
            "python_version": platform.python_version(),
            "scope": "Two fixed quotient algebras over GF(3), displayed projective layers, and defining relations under the arrow substitutions. No computational claim of geometric irreducibility or universally quantified minimality.",
        }
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(record, indent=2) + "\n")
    else:
        record = json.loads(args.certificate.read_text())
        for key, value in fixed.items():
            if record.get(key) != value:
                raise RuntimeError(f"Certificate mismatch at {key}")
    digest = hashlib.sha256(args.certificate.read_bytes()).hexdigest()
    print(f"PASS {args.mode}: both dimensions 15, Loewy lengths 5; projective layers and substitutions checked over GF(3)")
    print(f"QPA qpa-rust {version('qpa-rust')}; SHA256 {digest}; {args.certificate}")


if __name__ == "__main__":
    main()
