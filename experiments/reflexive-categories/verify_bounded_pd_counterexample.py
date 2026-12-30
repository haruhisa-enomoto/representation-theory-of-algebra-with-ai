"""Check the two-sided projective-dimension-one counterexample with QPA.

PYTHONPATH=. uv run python experiments/reflexive-categories/verify_bounded_pd_counterexample.py --write
Omit --write to verify the saved invariant certificate.
"""

from __future__ import annotations

import argparse
from importlib.metadata import version
import json
from pathlib import Path

import qpa

from lib.ar_knitting_qpa import knit_indecomposables


CERTIFICATE = Path("data/reflexive-categories/bounded-pd-counterexample.json")
INITIAL = {"P1", "P2", "P3", "S2", "L2"}
FIRST = INITIAL | {"S1", "L3"}
ALL = FIRST | {"S3", "L1"}
# right domain, right kernel, left range, left cokernel
EXPECTED_INITIAL = {
    "S1": (["P1"], ["L2"], ["P2"], ["L2"]),
    "L3": (["P3"], ["S2"], ["P2"], ["S2"]),
    "S3": (["P3"], ["L1"], ["L2"], ["S2"]),
    "L1": (["P1", "S2"], ["L2"], ["P3"], ["S3"]),
}
EXPECTED_FIRST = {
    "S3": (["L3"], ["S1"], ["L2"], ["S2"]),
    "L1": (["P1", "S2"], ["L2"], ["P3", "S1"], ["L3"]),
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def label(module):
    top = module.top().dimension_vector
    require(sum(top) == 1, "A purported indecomposable has nonsimple top")
    names = {1: "S", 2: "L", 3: "P"}
    require(module.dimension in names, "Unexpected indecomposable length")
    return names[module.dimension] + str(top.index(1) + 1)


def summand_labels(module):
    return sorted(label(x) for x in module.decompose() if not x.is_zero)


def check_stage(modules, selected, expected):
    generator = qpa.MatrixModule.direct_sum([modules[x] for x in sorted(selected)])
    admitted = set(selected)
    records = {}
    for name in sorted(set(modules) - selected):
        x = modules[name]
        right = generator.minimal_right_add_approximation(x)
        left = x.minimal_left_add_approximation(generator)
        require(right.is_surjective and left.is_injective, "Approximation not exact")
        require(right.is_right_minimal and left.is_left_minimal,
                "The chosen approximation is not minimal")
        actual = [summand_labels(right.source), summand_labels(right.kernel()),
                  summand_labels(left.range), summand_labels(left.cokernel())]
        require(actual == list(expected[name]), f"Wrong approximation data for {name}")
        passing = set(actual[1]) <= selected and set(actual[3]) <= selected
        if passing:
            admitted.add(name)
        records[name] = {
            "right_domain": actual[0], "right_kernel": actual[1],
            "left_range": actual[2], "left_cokernel": actual[3],
            "right_minimal_surjection": True, "left_minimal_injection": True,
            "both_projective_dimensions_at_most_one": passing,
        }
    return {"selected": sorted(selected), "admitted": sorted(admitted),
            "approximations": records}


def mathematical_certificate():
    root = qpa.QuotientAlgebra.truncated(
        qpa.Field.prime(5),
        qpa.Quiver(["1", "2", "3"],
                   [("1", "2", "a"), ("2", "3", "b"), ("3", "1", "c")]),
        3,
    )
    census = knit_indecomposables(root, expected_count=9)
    require(census.complete, "The root module census did not exhaust")
    modules = {label(x): x for x in census.modules}
    require(set(modules) == ALL, "Incorrect root indecomposables")
    require(all(modules[f"P{i}"].is_projective and modules[f"P{i}"].is_injective
                for i in range(1, 4)), "Root is not the expected self-injective algebra")
    first = check_stage(modules, INITIAL, EXPECTED_INITIAL)
    second = check_stage(modules, FIRST, EXPECTED_FIRST)
    require(set(first["admitted"]) == FIRST, "Wrong first category")
    require(set(second["admitted"]) == ALL, "Wrong second category")
    return {"root": "GF(5)(1->2->3->1)/J^3", "root_dimension": int(root.dimension()),
            "root_indecomposables": sorted(modules), "first": first, "second": second,
            "first_indecomposable_count": 7, "second_indecomposable_count": 9}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--certificate", type=Path, default=CERTIFICATE)
    args = parser.parse_args()
    mathematics = mathematical_certificate()
    if args.write:
        payload = {"engine": "qpa-rust", "version": version("qpa-rust"),
                   "field": "GF(5)", "module_side": "right",
                   "path_convention": "traversal order",
                   "endomorphism_convention": "ordinary composition in the proof",
                   "mathematics": mathematics}
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(payload, indent=2) + "\n")
    else:
        saved = json.loads(args.certificate.read_text())
        require(saved["field"] == "GF(5)" and saved["module_side"] == "right",
                "Certificate conventions differ")
        require(saved["mathematics"] == mathematics, "Certificate invariants differ")
    print("QPA checked both minimal-approximation tables: 7 -> 9 indecomposables")
    print(f"{'Wrote' if args.write else 'Verified'} {args.certificate}")


if __name__ == "__main__":
    main()
