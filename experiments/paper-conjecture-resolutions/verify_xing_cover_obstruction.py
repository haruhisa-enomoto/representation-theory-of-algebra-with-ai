"""QPA certificate check for a cyclic Nakayama cover outside special biserials."""

import argparse
import json
import platform
from datetime import datetime, timezone
from functools import reduce
from importlib.metadata import version
from operator import mul
from pathlib import Path

import qpa


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--write-example", action="store_true")
    args = parser.parse_args()
    example = {
        "vertices": ["0", "1"],
        "arrows": [["0", "0", "u0"], ["1", "1", "u1"],
                   ["0", "1", "v0"], ["1", "0", "v1"]],
        "relations": [rel for i in range(2) for rel in [
            {"positive": [f"u{i}", f"u{i}"], "negative": [f"v{i}", f"v{1-i}"]},
            {"positive": [f"u{i}", f"v{i}"], "negative": [f"v{i}", f"u{1-i}"]},
            {"positive": [f"u{i}"] * 3, "negative": None},
        ]],
        "fields": ["Q", "GF(3)", "GF(5)"],
        "dimension": 12,
        "projective_layers": [[[1, 0], [1, 1], [1, 1], [0, 1]],
                              [[0, 1], [1, 1], [1, 1], [1, 0]]],
    }
    if args.write_example:
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(example, indent=2) + "\n")
    cert = json.loads(args.certificate.read_text())
    assert cert == example, "This verifier has the fixed witness scope stated in its note."
    results = []
    for name, field in [("Q", qpa.Field.rational()), ("GF(3)", qpa.Field.prime(3)),
                        ("GF(5)", qpa.Field.prime(5))]:
        Q = qpa.Quiver(cert["vertices"], [tuple(a) for a in cert["arrows"]])
        P = qpa.PathAlgebra(field, Q)

        def word(algebra, path):
            return reduce(mul, [algebra.generator(a) for a in path])

        relations = []
        for rel in cert["relations"]:
            value = word(P, rel["positive"])
            if rel["negative"] is not None:
                value = value - word(P, rel["negative"])
            relations.append(value)
        B = P.quotient(relations)
        assert int(B.dimension()) == cert["dimension"]
        projectives = B.indecomposable_projectives()
        assert [M.radical_series() for M in projectives] == cert["projective_layers"]
        assert all(M.is_injective for M in projectives)
        assert [M.socle().dimension_vector for M in projectives] == [[0, 1], [1, 0]]
        for i in range(2):
            # Both continuations of u_i survive modulo the socle: each has
            # a nonzero extension of length three. No parallel arrows allow
            # a change of arrow basis to remove this obstruction modulo rad^3.
            assert not word(B, [f"u{i}", f"u{i}", f"v{i}"]).is_zero
            assert not word(B, [f"u{i}", f"v{i}", f"u{1-i}"]).is_zero
        results.append({"field": name, "dimension": 12,
                        "projective_layers": [M.radical_series() for M in projectives],
                        "self_injective": True, "socles": [[0, 1], [1, 0]],
                        "both_continuations_survive_modulo_socle": True})
    print(json.dumps({"status": "passed", "date": datetime.now(timezone.utc).isoformat(),
                      "agent": "/root", "engine": "qpa Python bindings",
                      "qpa-rust": version("qpa-rust"), "python": platform.python_version(),
                      "conventions": "right modules; paths multiply in traversal order",
                      "certificate": str(args.certificate), "results": results,
                      "xing_conjecture_refuted": False}, indent=2))


if __name__ == "__main__":
    main()
