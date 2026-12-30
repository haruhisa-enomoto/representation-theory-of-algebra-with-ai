"""Bounded QPA verification of the six-dimensional FAC counterexample.

Author: /root/fresh_arc_route; certificate comparison added by /root.

Paper LEFT A-modules are encoded as RIGHT modules over A^op.  QPA does
every algebra, module, projective-cover, kernel, isomorphism and Ext
calculation; Python only specifies inputs and checks the predicted data.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
from itertools import product
import json
from pathlib import Path
import platform
import sys

import qpa


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--certificate", type=Path, help="Compare the regenerated mathematical fields with an existing certificate")
    parser.add_argument("--agent", default="/root")
    args = parser.parse_args()
    field = qpa.Field.prime(17)
    quiver = qpa.Quiver(["v"], [("v", "v", name) for name in "abc"])
    path_algebra = qpa.PathAlgebra(field, quiver)
    a, b, c = [path_algebra.generator(name) for name in "abc"]
    # Original A: ac=ba=w0, bc=ca=w1, other quadratic products zero.
    # Opposite presentation: ca=ab, cb=ac; aa=ba=bb=bc=cc=0.
    relations = [a*a, b*a, b*b, b*c, c*c, c*a-a*b, c*b-a*c]
    generators = {"a": a, "b": b, "c": c}
    relations.extend(
        generators[x] * generators[y] * generators[z]
        for x, y, z in product("abc", repeat=3)
    )
    algebra = path_algebra.quotient(relations)
    assert algebra.dimension() == "6", algebra.dimension()
    regular = algebra.indecomposable_projectives()[0]
    assert regular.dimension == 6

    def module(t: int):
        return algebra.module_from_integer_matrices(
            [3],
            [
                ("a", [[0, t, 0], [0, 0, 0], [0, 0, 0]]),
                ("b", [[0, 1, t], [0, 0, 0], [0, 0, 0]]),
                ("c", [[0, 0, 1], [0, 0, 0], [0, 0, 0]]),
            ],
        )

    target = algebra.module_from_integer_matrices(
        [2],
        [("a", [[0, -1], [0, 0]]),
         ("b", [[0, 1], [0, 0]]),
         ("c", [[0, 0], [0, 0]])],
    )
    cases = []
    for h, t in [(1, 16), (2, 4), (3, 2), (4, 3)]:
        assert pow(t, 2**h, 17) == 1
        assert pow(t, 2**(h-1), 17) == 16
        current = module(t)
        syzygies, ext_rows = [], []
        for q in range(h + 3):
            parameter = pow(t, 2**q, 17)
            expected = module(parameter)
            isomorphic = current.isomorphic_to(expected)
            assert isomorphic, (h, q, parameter)
            syzygies.append({
                "degree": q,
                "parameter": parameter,
                "dimension": current.dimension,
                "isomorphic_to_predicted_module": bool(isomorphic),
            })
            if q == h + 2:
                break
            degree = q + 1
            ext_l = current.ext1(target).dimension
            ext_regular = current.ext1(regular).dimension
            expected_l = int(degree == h or (h >= 2 and degree == h - 1))
            assert ext_l == expected_l, (h, degree, ext_l, expected_l)
            assert ext_regular == 2, (h, degree, ext_regular)
            cover = current.projective_cover()
            assert cover.source.dimension == 6, (h, q, cover.source.dimension)
            ext_rows.append({
                "degree": degree,
                "ext_to_fixed_L": ext_l,
                "ext_to_left_regular_A": ext_regular,
                "minimal_projective_cover_dimension": cover.source.dimension,
            })
            current = cover.kernel()
        cases.append({
            "h": h,
            "t": t,
            "multiplicative_order": 2**h,
            "syzygies_through": h + 2,
            "syzygies": syzygies,
            "ext": ext_rows,
            "passed": True,
        })

    result = {
        "date": datetime.now().astimezone().isoformat(),
        "agent": args.agent,
        "command": "uv run python " + " ".join(sys.argv),
        "engine": "qpa-rust Python bindings",
        "engine_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "preflight_command": "uv run python tools/research_preflight.py --profile qpa",
        "field": "GF(17)",
        "module_side": "paper LEFT A; encoded RIGHT A^op",
        "qpa_conventions": "paths in traversal order; row-vector arrow actions",
        "algebra_dimension": int(algebra.dimension()),
        "original_products": {"ac": "w0", "ba": "w0", "bc": "w1", "ca": "w1"},
        "other_products_of_radical_basis_elements": "zero",
        "opposite_relations": ["aa", "ba", "bb", "bc", "cc", "ca-ab", "cb-ac", "all cubic paths"],
        "source_matrix_rows": {"a": [0, "t", 0], "b": [0, 1, "t"], "c": [0, 0, 1]},
        "source_other_matrix_rows": "zero",
        "target_L_matrices": {"a": [[0, -1], [0, 0]], "b": [[0, 1], [0, 0]], "c": [[0, 0], [0, 0]]},
        "scope": "four parameters of orders 2,4,8,16; minimal syzygies and Ext through h+2",
        "all_degree_theorem": "not inferred from this bounded verification; supplied by separate symbolic proof",
        "cases": cases,
        "passed": True,
    }
    if args.certificate is not None:
        certificate = json.loads(args.certificate.read_text())
        for key in ("field", "module_side", "qpa_conventions", "algebra_dimension",
                    "original_products", "other_products_of_radical_basis_elements",
                    "opposite_relations", "source_matrix_rows", "source_other_matrix_rows",
                    "target_L_matrices", "scope", "cases", "passed"):
            assert certificate.get(key) == result[key], f"Certificate mismatch: {key}"
        result["verified_certificate"] = str(args.certificate)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"passed": True, "engine_version": result["engine_version"],
                      "algebra_dimension": result["algebra_dimension"],
                      "cases": [{"h": c["h"], "t": c["t"], "ext_L": [e["ext_to_fixed_L"] for e in c["ext"]],
                                 "ext_A": [e["ext_to_left_regular_A"] for e in c["ext"]]} for c in cases],
                      "output": str(args.out)}, indent=2))


if __name__ == "__main__":
    main()
