"""Test the regular/injective pair across the active local dimension-six lists."""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import orthogonal_using_closure, self_orthogonal_closure  # noqa: E402


def load(name: str, relative: str):
    path = ROOT / relative
    specification = importlib.util.spec_from_file_location(name, path)
    if specification is None or specification.loader is None:
        raise RuntimeError(path)
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def check(algebra):
    quotient = algebra.quotient_algebra
    projective = quotient.indecomposable_projectives()[0]
    injective = quotient.indecomposable_injectives()[0]
    if projective.isomorphic_to(injective):
        return {
            "isomorphic": True,
            "ext1_injective_to_projective": 0,
            "ext2_injective_to_projective": 0,
            "closure": "not-needed",
            "witness": False,
        }
    ext1_dimension = injective.ext1(projective).dimension
    if ext1_dimension != 0:
        return {
            "isomorphic": False,
            "ext1_injective_to_projective": ext1_dimension,
            "ext2_injective_to_projective": None,
            "closure": "rejected-in-degree-1",
            "witness": False,
        }
    closure = self_orthogonal_closure(injective, 256, 2048)
    ext2_dimension = injective.first_syzygy().ext1(projective).dimension
    witness = closure.status == "certified" and orthogonal_using_closure(
        injective, closure, projective
    )
    return {
        "isomorphic": False,
        "ext1_injective_to_projective": 0,
        "ext2_injective_to_projective": ext2_dimension,
        "closure": closure.status,
        "closure_types": len(closure.types),
        "obstruction_dimension": closure.obstruction_dimension,
        "witness": witness,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    layer_221 = load(
        "local_layer_221",
        "experiments/boundedness-counterexample/local-dimension6-layer-221-python-qpa.py",
    )
    layer_311 = load(
        "local_layer_311",
        "experiments/boundedness-counterexample/local-dimension6-layer-311-python-qpa.py",
    )
    layer_2111 = load(
        "local_layer_2111",
        "experiments/boundedness-counterexample/local-dimension6-layer-2111-python-qpa.py",
    )
    rows = []
    for case_index, (plane, functional, hyperplane) in enumerate(
        layer_221.presentations()
    ):
        for tail_mask in range(4):
            result = check(
                layer_221.build(plane, functional, hyperplane, tail_mask)
            )
            row = {
                "family": "221",
                "case": case_index,
                "tail_mask": tail_mask,
                **result,
            }
            rows.append(row)
            if result["witness"]:
                print("WITNESS", json.dumps(row, sort_keys=True), flush=True)
                break
        if rows[-1]["witness"]:
            break
        if case_index % 10 == 9:
            print(f"221={case_index + 1}/63", flush=True)
    if not rows[-1]["witness"]:
        for mask in range(64):
            result = check(layer_311.build(mask))
            row = {"family": "311", "mask": mask, **result}
            rows.append(row)
            if result["witness"]:
                print("WITNESS", json.dumps(row, sort_keys=True), flush=True)
                break
            if mask % 16 == 15:
                print(f"311={mask + 1}/64", flush=True)
    if not rows[-1]["witness"]:
        for mask in range(64):
            quotient, algebra = layer_2111.build(mask)
            if quotient.dimension() != "6":
                continue
            result = check(algebra)
            row = {"family": "2111", "mask": mask, **result}
            rows.append(row)
            if result["witness"]:
                print("WITNESS", json.dumps(row, sort_keys=True), flush=True)
                break
        print("2111=complete", flush=True)
    totals = {
        "presentations": len(rows),
        "selfinjective": sum(bool(row["isomorphic"]) for row in rows),
        "ext1_obstructed": sum(
            (row["ext1_injective_to_projective"] or 0) > 0 for row in rows
        ),
        "ext2_obstructed_after_ext1_vanishing": sum(
            not bool(row["isomorphic"])
            and row["ext1_injective_to_projective"] == 0
            and (row["ext2_injective_to_projective"] or 0) > 0
            for row in rows
        ),
        "certified_nonselfinjective": sum(
            not bool(row["isomorphic"]) and row["closure"] == "certified"
            for row in rows
        ),
        "unresolved": sum(row["closure"] == "unresolved" for row in rows),
        "witnesses": sum(bool(row["witness"]) for row in rows),
    }
    print(json.dumps(totals, sort_keys=True))
    if args.output:
        args.output.write_text(
            json.dumps({"rows": rows, "totals": totals}, indent=2) + "\n"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
