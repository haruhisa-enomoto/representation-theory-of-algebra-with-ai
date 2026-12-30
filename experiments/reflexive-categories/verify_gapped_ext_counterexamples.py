"""Verify the Ext-{1,4} idempotence and Ext-{1,3} coherence counterexamples.

PYTHONPATH=. uv run python experiments/reflexive-categories/verify_gapped_ext_counterexamples.py --write
Omit --write to compare against the saved invariant certificate.
"""

from __future__ import annotations

import argparse
from importlib.metadata import version
import json
from pathlib import Path

import qpa

from lib.ar_knitting_qpa import knit_indecomposables
from lib.relative_generator_ext_qpa import RelativeGeneratorExt


CERTIFICATE = Path("data/reflexive-categories/gapped-ext-counterexamples.json")
INITIAL = {"P0", "P1", "P2", "P3", "S0", "S1", "S2"}
FIRST = INITIAL | {"U23"}
SECOND = FIRST | {"U03"}
# Right approximation source, kernel, and degree-one Ext dimension.
TABLE_M = {
    "S3": (["P3"], "U03", 1),
    "U02": (["P0", "S1"], "U13", 0),
    "U03": (["P0", "S2"], "U22", 0),
    "U12": (["P1", "S2"], "U23", 0),
    "U13": (["P1"], "S0", 1),
    "U22": (["P2"], "U02", 1),
    "U23": (["P2", "S0"], "U02", 0),
    "U32": (["P3", "S0"], "U03", 0),
    "U33": (["P3", "S1"], "U12", 0),
}
TABLE_G = {name: row for name, row in TABLE_M.items() if name != "U23"}
TABLE_G.update({"U12": (["P1", "S2"], "U23", 1),
                "U13": (["P1"], "S0", 2),
                "U22": (["U23"], "S0", 1)})
RIGHT_M = {
    "S3": [1, 0, 1, 0], "U02": [0, 1, 0, 0], "U03": [0, 1, 0, 1],
    "U12": [0, 0, 0, 1], "U13": [1, 0, 0, 0], "U22": [1, 0, 1, 0],
    "U23": [0, 0, 1, 0], "U32": [0, 0, 1, 0], "U33": [0, 0, 0, 0],
}
RIGHT_G = {
    "S3": [1, 0, 1, 0], "U02": [0, 2, 0, 0], "U03": [0, 1, 0, 0],
    "U12": [1, 0, 0, 0], "U13": [2, 0, 0, 0], "U22": [1, 0, 0, 0],
    "U32": [0, 0, 1, 0], "U33": [0, 1, 0, 0],
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def label(module):
    top = module.top().dimension_vector
    require(sum(top) == 1, "Purported indecomposable has nonsimple top")
    i = top.index(1)
    length = module.dimension
    if length == 1:
        return f"S{i}"
    if length == 4:
        return f"P{i}"
    require(length in (2, 3), "Unexpected indecomposable length")
    return f"U{i}{length}"


def summands(module):
    return [] if module.is_zero else sorted(label(x) for x in module.decompose())


def reflected_label(module):
    i = module.top().dimension_vector.index(1)
    length = module.dimension
    j = (2 - i - length + 1) % 4
    return f"S{j}" if length == 1 else f"P{j}" if length == 4 else f"U{j}{length}"


def stage(modules, selected, table, expected_right):
    names = sorted(selected)
    generator_summands = [modules[name] for name in names]
    right = RelativeGeneratorExt(generator_summands)
    left = RelativeGeneratorExt([x.dual() for x in generator_summands])
    records = {}
    admitted = set(selected)
    for name in sorted(set(modules) - selected):
        x = modules[name]
        step = right.step(x)
        require(step.approximation.is_right_minimal, f"Nonminimal map for {name}")
        observed = (summands(step.approximation.source),
                    summands(step.kernel_inclusion.source), step.dimension)
        source, kernel, dimension = table[name]
        require(observed == (source, [kernel], dimension),
                f"Incorrect approximation or Ext dimension for {name}: {observed}")
        r = list(right.dimensions(x, 4))
        l = list(left.dimensions(x.dual(), 4))
        require(r == expected_right[name], f"Incorrect right Ext profile for {name}")
        require(l == expected_right[reflected_label(x)],
                f"Dual profile violates the reflection identity for {name}")
        passes = all(r[d - 1] == l[d - 1] == 0 for d in (1, 4))
        if passes:
            admitted.add(name)
        records[name] = {
            "right_approximation_source": observed[0],
            "right_approximation_kernel": observed[1],
            "right_ext1_by_summand": dict(zip(names, step.ext1_by_summand)),
            "right_ext_dimensions_1_to_4": r,
            "dual_ext_dimensions_1_to_4": l,
            "passes": passes,
        }
    return {"selected": names, "admitted": sorted(admitted), "modules": records}


def mathematical_certificate():
    root = qpa.QuotientAlgebra.truncated(
        qpa.Field.prime(5),
        qpa.Quiver([str(i) for i in range(4)],
                   [(str(i), str((i + 1) % 4), f"a{i}") for i in range(4)]),
        4,
    )
    census = knit_indecomposables(root, expected_count=16)
    require(census.complete, "Root census did not exhaust")
    modules = {label(x): x for x in census.modules}
    require(len(modules) == 16, "Incorrect root indecomposables")
    require(all(modules[f"P{i}"].is_projective and modules[f"P{i}"].is_injective
                for i in range(4)), "Projectives are not injective")
    first = stage(modules, INITIAL, TABLE_M, RIGHT_M)
    second = stage(modules, FIRST, TABLE_G, RIGHT_G)
    require(set(first["admitted"]) == FIRST, "Wrong first category")
    require(set(second["admitted"]) == SECOND, "Wrong second category")
    generator = qpa.MatrixModule.direct_sum([modules[x] for x in sorted(INITIAL)])
    enlarged = qpa.MatrixModule.direct_sum([modules[x] for x in sorted(FIRST)])
    dimensions = [generator.hom_basis_with_coefficients_to(generator).dimension,
                  enlarged.hom_basis_with_coefficients_to(enlarged).dimension]
    require(dimensions == [25, 34], "Unexpected endomorphism algebra dimensions")
    coherence_summands = [modules[x] for x in sorted(INITIAL | {"U03"})]
    coherence = RelativeGeneratorExt(coherence_summands)
    coherence_dual = RelativeGeneratorExt([x.dual() for x in coherence_summands])
    period_table = {
        "U23": (["P2", "S0"], "U02"),
        "U02": (["S1", "U03"], "U12"),
        "U12": (["P1", "S2"], "U23"),
    }
    period_records = {}
    for name, (source, kernel) in period_table.items():
        step = coherence.step(modules[name])
        require(summands(step.approximation.source) == source and
                summands(step.kernel_inclusion.source) == [kernel],
                f"Incorrect periodic approximation for {name}")
        require(step.dimension == 0 and step.approximation.is_right_minimal,
                f"Periodic step is not minimal and Ext-acyclic for {name}")
        period_records[name] = {"source": source, "kernel": kernel,
                               "ext1_by_summand": list(step.ext1_by_summand)}
    require(coherence.dimensions(modules["U23"], 6) == (0,) * 6 and
            coherence_dual.dimensions(modules["U23"].dual(), 6) == (0,) * 6,
            "Incorrect periodic module or dual Ext calculation")
    return {"root": "GF(5)(0->1->2->3->0)/rad^4", "root_dimension": 16,
            "root_indecomposables": sorted(modules),
            "endomorphism_algebra_dimensions": dimensions,
            "first": first, "second": second,
            "first_indecomposable_count": 8, "second_indecomposable_count": 9,
            "coherence_counterexample": {
                "initial_selected": sorted(INITIAL), "adjoined": "U03",
                "newly_allowed": "U23", "periodic_approximations": period_records,
                "checked_ext_dimensions_1_to_6_on_both_sides": [0] * 6}}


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
    print("Verified Ext-{1,4}: 8 -> 9 indecomposables; Ext-{1,3}: periodic coherence witness")
    print(f"{'Wrote' if args.write else 'Verified'} {args.certificate}")


if __name__ == "__main__":
    main()
