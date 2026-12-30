"""Check the perfect-reflexive minimum and enlargement counterexamples.

uv run python experiments/reflexive-categories/verify_perfect_reflexive_minima.py --write
Omit --write to check the saved invariant certificate. All module operations
use QPA; the three specified generators are checked without a search.
"""

from __future__ import annotations

import argparse
from importlib.metadata import version
import json
from pathlib import Path

import qpa


CERTIFICATE = Path("data/reflexive-categories/perfect-reflexive-minima.json")
STAGES = {
    "simple": {
        "selected": ["P0", "P1", "S0"],
        "dimension": 9,
        "table": {
            "S1": (["P1"], ["L0"]),
            "L0": (["P0"], ["S0"]),
            "L1": (["P1", "S0"], ["L0"]),
        },
    },
    "length_two": {
        "selected": ["P0", "P1", "L1"],
        "dimension": 11,
        "table": {
            "S0": (["P0"], ["L1"]),
            "S1": (["L1"], ["S0"]),
            "L0": (["P0"], ["S0"]),
        },
    },
    "both_simples": {
        "selected": ["P0", "P1", "S0", "S1"],
        "dimension": 12,
        "table": {
            "L0": (["P0", "S1"], ["L1"]),
            "L1": (["P1", "S0"], ["L0"]),
        },
    },
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def summands(module, catalog):
    if module.is_zero:
        return []
    result = []
    for part in module.decompose():
        matches = [name for name, obj in catalog.items() if part.isomorphic_to(obj)]
        require(len(matches) == 1, f"Unidentified summand: {part.dimension_vector}")
        result.append(matches[0])
    return sorted(result)


def check_step(generator, target, catalog, expected):
    approximation = generator.minimal_right_add_approximation(target)
    require(approximation.is_surjective, "Approximation is not surjective")
    require(approximation.is_right_minimal, "Approximation is not right minimal")
    source = summands(approximation.source, catalog)
    kernel = summands(approximation.kernel(), catalog)
    require((source, kernel) == expected,
            f"Incorrect approximation: {(source, kernel)} != {expected}")
    return {"source": source, "kernel": kernel,
            "surjective": True, "right_minimal": True}


def mathematics():
    root = qpa.QuotientAlgebra.truncated(
        qpa.Field.prime(5),
        qpa.Quiver(["0", "1"], [("0", "1", "a"), ("1", "0", "b")]),
        3,
    )
    projectives = root.indecomposable_projectives()
    simples = root.simple_modules()
    modules = {"P0": projectives[0], "P1": projectives[1],
               "S0": simples[0], "S1": simples[1],
               "L0": projectives[1].radical(),
               "L1": projectives[0].radical()}
    require(all(p.is_projective and p.is_injective for p in projectives),
            "Root projectives must also be injective")
    records = {}
    for name, specification in STAGES.items():
        selected = [modules[x] for x in specification["selected"]]
        generator = qpa.MatrixModule.direct_sum(selected)
        require(generator is not None, "Missing generator")
        dimension = generator.endomorphism_algebra().dimension
        require(dimension == specification["dimension"], "Wrong endomorphism dimension")
        rows = {
            target: check_step(generator, modules[target], modules, expected)
            for target, expected in specification["table"].items()
        }
        record = {"selected": specification["selected"], "dimension": dimension,
                  "right_approximations": rows}
        if name != "both_simples":
            end = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(selected)
            require(not end.relations_may_be_incomplete, "Incomplete endomorphism presentation")
            algebra = end.quotient_algebra
            require(algebra is not None, "Expected a quotient algebra")
            require(int(algebra.dimension()) == dimension, "Endomorphism dimensions disagree")
            global_dimension = algebra.global_dimension_bounded(4)
            require(global_dimension == "4", f"Unexpected global dimension {global_dimension}")
            record["global_dimension"] = 4
            record["quiver_adjacency"] = end.quiver.adjacency_matrix
        else:
            # This closed nonprojective period proves infinite relative pd;
            # no inference from a truncated resolution is used.
            record["nonprojective_period"] = ["L0", "L1", "L0"]
            duals = {label: obj.dual() for label, obj in modules.items()}
            dual_generator = qpa.MatrixModule.direct_sum(
                [duals[x] for x in specification["selected"]]
            )
            record["dual_approximations"] = {
                "L0": check_step(dual_generator, duals["L0"], duals,
                                 (["P1", "S0"], ["L1"])),
                "L1": check_step(dual_generator, duals["L1"], duals,
                                 (["P0", "S1"], ["L0"])),
            }
        records[name] = record
    return {"root_dimension": int(root.dimension()),
            "root_modules": {name: {"dimension_vector": obj.dimension_vector,
                                    "radical_layers": obj.radical_series()}
                             for name, obj in modules.items()},
            "stages": records,
            "theta_indecomposable_counts": {"simple": 6, "length_two": 6,
                                             "both_simples": 4}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--certificate", type=Path, default=CERTIFICATE)
    args = parser.parse_args()
    computed = mathematics()
    if args.write:
        payload = {"engine": "qpa-rust", "version": version("qpa-rust"),
                   "field": "GF(5)", "module_side": "right",
                   "path_convention": "traversal order",
                   "endomorphism_convention": "ordinary composition in the proof",
                   "mathematics": computed}
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(payload, indent=2) + "\n")
    else:
        payload = json.loads(args.certificate.read_text())
        require(payload["field"] == "GF(5)" and payload["module_side"] == "right",
                "Certificate conventions differ")
        require(payload["mathematics"] == computed, "Certificate invariants differ")
    print("Checked dimensions 9 and 11, global dimensions 4, and the two-sided period after enlargement")
    print(f"{'Wrote' if args.write else 'Verified'} {args.certificate}")


if __name__ == "__main__":
    main()
