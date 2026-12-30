"""Check three socle-bypass bricks and one residual self-extension example.

Run: uv run python experiments/brick-semibrick-bicompact/verify_socle_bypass_bricks.py
The parameter-uniform proof is in the linked research note.
"""
from __future__ import annotations

import importlib.metadata
import json
from datetime import datetime
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/brick-semibrick-bicompact/socle-bypass-bricks.json"


def verify():
    parent = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(
        ["1", "2"], [("1", "1", "x"), ("1", "2", "a"),
                     ("2", "1", "b"), ("2", "2", "y")]))
    x, a, b, y = [parent.generator(name) for name in ["x", "a", "b", "y"]]
    algebra = parent.quotient([x*x, y*y, b*x, y*b, b*a*b, x*a*y])
    assert int(algebra.dimension()) == 16
    parameters = [0, 1, 2]
    modules = []
    records = []
    for parameter in parameters:
        matrices = [
            ("x", [[0, 1, 0], [0, 0, 0], [0, 0, 0]]),
            ("a", [[0, 0, parameter], [1, 0, 0], [0, 1, 0]]),
            ("b", [[0, 0, 1], [0, 0, 0], [0, 0, 0]]),
            ("y", [[0, 0, 0], [0, 0, 1], [0, 0, 0]]),
        ]
        module = algebra.module_from_integer_matrices([3, 3], matrices)
        annihilator = module.annihilator()
        ext1 = module.ext1_dimension(module)
        assert not annihilator, (parameter, annihilator)
        assert ext1 == 1, (parameter, ext1)
        modules.append(module)
        records.append({"parameter": parameter, "dimension_vector": [3, 3],
                        "arrow_matrices": matrices, "annihilator_dimension": 0,
                        "self_ext1_dimension": ext1})
    hom = [[source.hom_dimension_to(target) for target in modules] for source in modules]
    assert hom == [[1, 0, 0], [0, 1, 0], [0, 0, 1]], hom
    other_parent = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(
        ["1", "2"], [("1", "1", "x"), ("1", "2", "a"), ("2", "2", "y")]))
    other_x, other_y = [other_parent.generator(name) for name in ["x", "y"]]
    other_algebra = other_parent.quotient([other_x*other_x, other_y*other_y])
    other_matrices = [
        ("x", [[0, 1], [0, 0]]),
        ("a", [[1, 0, 0], [1, 0, 1]]),
        ("y", [[0, 1, 0], [0, 0, 0], [0, 0, 0]]),
    ]
    other = other_algebra.module_from_integer_matrices([2, 3], other_matrices)
    assert int(other_algebra.dimension()) == 8
    assert other.hom_dimension_to(other) == 1
    assert other.ext1_dimension(other) == 1
    assert not other.annihilator()
    payload = {
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "qpa-rust", "engine_version": importlib.metadata.version("qpa-rust"),
        "field": "Q", "conventions": "right modules; row matrices; traversal-order paths",
        "relations": ["x^2", "y^2", "b x", "y b", "b a b", "x a y"],
        "algebra_dimension": 16, "modules": records, "hom_dimensions": hom,
        "residual_example": {
            "relations": ["x^2", "y^2"], "algebra_dimension": 8,
            "dimension_vector": [2, 3], "arrow_matrices": other_matrices,
            "endomorphism_dimension": 1, "self_ext1_dimension": 1,
            "annihilator_dimension": 0,
        },
        "scope": "parameters 0,1,2 over Q and one residual module over Q; no parameter-exhaustive computation or derivation calculation",
        "all_checks_passed": True,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n")
    print("PASS: three faithful bricks; Hom matrix is the identity; self-Ext1 dimensions are 1.")
    print("PASS: the eight-dimensional residual algebra has the displayed faithful nonrigid brick.")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    verify()
