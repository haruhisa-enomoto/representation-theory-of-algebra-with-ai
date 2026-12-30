"""Check a fixed Dynkin D4 kernel leaving the projective/injective Hom core.

Run without arguments to generate the local certificate; pass --verify to
check its fixed mathematical contents. No enumeration or search is performed.
"""
from __future__ import annotations

import argparse
import importlib.metadata
import json
from datetime import datetime
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "data/brick-semibrick-bicompact/torsion-boundary-core.json"
INPUT = {
    "vertices": ["1", "2", "3", "0"],
    "arrows": [["1", "0", "a"], ["2", "0", "b"], ["3", "0", "c"]],
    "relations": [],
    "X": {"dimension": [1, 1, 1, 2],
          "arrows": [["a", [[1, 0]]], ["b", [[0, 1]]], ["c", [[1, 1]]]]},
    "Y": {"dimension": [1, 1, 0, 1],
          "arrows": [["a", [[1]]], ["b", [[1]]]]},
    "map_X_to_Y": [[[1]], [[-1]], [[0]], [[1], [-1]]],
}


def check(field, label):
    algebra = qpa.PathAlgebra(field, qpa.Quiver(
        INPUT["vertices"], [tuple(a) for a in INPUT["arrows"]])).quotient([])
    assert int(algebra.dimension()) == 7
    modules = [algebra.module_from_integer_matrices(
        INPUT[name]["dimension"], [(a, matrix) for a, matrix in INPUT[name]["arrows"]])
        for name in ["X", "Y"]]
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    records = []
    for name, module in zip(["X", "Y"], modules):
        end = module.hom_dimension_to(module)
        to_projectives = [module.hom_dimension_to(p) for p in projectives]
        from_injectives = [i.hom_dimension_to(module) for i in injectives]
        assert end == 1, (label, name, "endomorphisms", end)
        assert to_projectives == [0]*4, (label, name, to_projectives)
        assert from_injectives == [0]*4, (label, name, from_injectives)
        records.append({"name": name, "endomorphism_dimension": end,
                        "hom_to_projectives": to_projectives,
                        "hom_from_injectives": from_injectives,
                        "annihilator_dimension": len(module.annihilator())})
    assert records[0]["annihilator_dimension"] == 0
    morphism = modules[0].homomorphism_to(modules[1], INPUT["map_X_to_Y"])
    kernel = morphism.kernel()
    assert morphism.cokernel().is_zero
    assert kernel.isomorphic_to(projectives[2])
    assert kernel.dimension_vector == [0, 0, 1, 1]
    hom_to_projectives = [kernel.hom_dimension_to(p) for p in projectives]
    assert hom_to_projectives[2] == 1
    return {"field": label, "algebra_dimension": 7, "modules": records,
            "map_is_epimorphism": True, "kernel_dimension": kernel.dimension_vector,
            "kernel_is_P3": True, "kernel_hom_to_projectives": hom_to_projectives}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, default=DEFAULT)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    body = {
        "schema": "torsion-boundary-core-v1", "input": INPUT,
        "conventions": "right modules; row matrices; traversal-order paths",
        "scope": "one fixed D4 map over Q, F2 and F5; no census",
        "checks": [check(qpa.Field.rational(), "Q"),
                   check(qpa.Field.prime(2), "F2"), check(qpa.Field.prime(5), "F5")],
        "all_checks_passed": True,
    }
    if args.verify:
        stored = json.loads(args.certificate.read_text())
        assert stored["mathematics"] == body, "Certificate differs from exact checks"
    else:
        payload = {"date": datetime.now().astimezone().isoformat(timespec="seconds"),
                   "agent": "OpenAI coding assistant (/root)", "engine": "qpa-rust",
                   "engine_version": importlib.metadata.version("qpa-rust"),
                   "mathematics": body}
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(payload, indent=2) + "\n")
    print("PASS over Q, F2 and F5: X,Y lie in the Hom core, but ker(X->Y)=P3 does not.")
    print(args.certificate.relative_to(ROOT))


if __name__ == "__main__":
    main()
