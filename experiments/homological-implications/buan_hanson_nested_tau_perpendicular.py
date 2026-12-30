"""Check the fixed Buan--Hanson counterexample certificate over F_2.

All algebra/module operations use the source-faithful Python QPA engine.
The infinite exclusion of internal tau-perpendicular descriptions is symbolic,
not a bounded module enumeration. This is the constructing agent's verifier.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "data/homological-implications/buan-hanson-nested-tau-perpendicular/certificate.json"

WITNESS = {
    "field": 2,
    "module_side": "right",
    "path_products": "traversal order",
    "A": {
        "vertices": ["1", "2", "3", "4"],
        "arrows": [["1", "2", "a"], ["1", "3", "b"],
                   ["2", "3", "g"], ["3", "4", "c"], ["2", "4", "d"]],
        "relations": [["a", "d"], ["b", "c"]],
        "modules": {
            "X": {"dimensions": [1, 0, 1, 0], "matrices": [["b", [[1]]]]},
            "S": {"dimensions": [0, 0, 1, 0], "matrices": []},
            "Y": {"dimensions": [0, 1, 0, 1], "matrices": [["d", [[1]]]]},
            "M": {"dimensions": [1, 1, 1, 1],
                  "matrices": [["a", [[1]]], ["b", [[0]]], ["g", [[1]]],
                               ["c", [[1]]], ["d", [[0]]]]},
        },
    },
    "B": {
        "vertices": ["1", "2", "3"],
        "arrows": [["1", "2", "a"], ["1", "2", "b"],
                   ["2", "3", "c"], ["2", "3", "d"]],
        "relations": [["a", "d"], ["b", "c"]],
        "modules": {
            "N": {"dimensions": [1, 1, 1],
                  "matrices": [["a", [[1]]], ["b", [[0]]],
                               ["c", [[1]]], ["d", [[0]]]]},
        },
    },
    "H": {
        "vertices": ["1", "2"],
        "arrows": [["1", "2", "g"]],
        "relations": [],
        "modules": {
            "R": {"dimensions": [1, 0], "matrices": []},
            "I": {"dimensions": [1, 1], "matrices": [["g", [[1]]]]},
        },
    },
}

EXPECTED = {
    "A_dimension": 12,
    "A_projective_dimension_vectors": [[1, 1, 2, 1], [0, 1, 1, 2],
                                        [0, 0, 1, 1], [0, 0, 0, 1]],
    "A_module_order": ["X", "S", "Y", "M"],
    "A_presentation_betti": [
        [[1, 0, 0, 0], [0, 1, 0, 0]],
        [[0, 0, 1, 0], [0, 0, 0, 1]],
        [[0, 1, 0, 0], [0, 0, 1, 0]],
        [[1, 0, 0, 0], [0, 0, 1, 0]],
    ],
    "A_arrow_presentation_cokernels": [True, True, True],
    "A_tau_dimension_vectors": [[0, 1, 0, 0], [0, 1, 0, 1],
                                 [1, 0, 1, 0], [1, 1, 1, 0]],
    "A_tau_hom_dimensions": [[0, 0, 1, 0], [0, 0, 1, 1],
                              [1, 1, 0, 0], [0, 0, 0, 1]],
    "A_hom_to_M": [0, 0, 0, 1],
    "A_ext1_M_M": 0,
    "B_dimension": 9,
    "B_projective_dimension_vectors": [[1, 2, 2], [0, 1, 2], [0, 0, 1]],
    "B_hom_projectives_N": [1, 1, 1],
    "B_end_N": 1,
    "B_ext1_N_N": 0,
    "H_dimension": 3,
    "H_tau_R_dimension": [0, 1],
    "H_tau_hom_R_R": 0,
    "H_hom_R_I": 0,
    "H_hom_I_tau_R": 0,
    "H_end_I": 1,
}


def hom(source, target):
    return len(source.hom_basis_to(target) or [])


def build(spec, field):
    quiver = qpa.Quiver(spec["vertices"], [tuple(a) for a in spec["arrows"]])
    path_algebra = qpa.PathAlgebra(field, quiver)
    relations = []
    for word in spec["relations"]:
        value = path_algebra.generator(word[0])
        for arrow in word[1:]:
            value = value * path_algebra.generator(arrow)
        relations.append(value)
    algebra = path_algebra.quotient(relations) if relations else path_algebra
    modules = {
        name: algebra.module_from_integer_matrices(
            item["dimensions"], [(a, matrix) for a, matrix in item["matrices"]]
        )
        for name, item in spec["modules"].items()
    }
    return algebra, modules


def compute(witness):
    if witness != WITNESS:
        raise ValueError("Certificate does not encode the fixed witness")
    field = qpa.Field.prime(witness["field"])
    A, am = build(witness["A"], field)
    B, bm = build(witness["B"], field)
    H, hm = build(witness["H"], field)
    aps = A.indecomposable_projectives()
    bps = B.indecomposable_projectives()
    order = ["X", "S", "Y", "M"]
    modules = [am[name] for name in order]
    taus = [m.d_tr() for m in modules]
    presentation_checks = []
    for source, target, name in [(1, 0, "X"), (3, 2, "S"), (2, 1, "Y")]:
        basis = aps[source].hom_basis_to(aps[target]) or []
        if len(basis) != 1:
            raise AssertionError(f"The {name} arrow Hom space is not one-dimensional")
        presentation_checks.append(basis[0].cokernel().isomorphic_to(am[name]))
    r, interval = hm["R"], hm["I"]
    tau_r = r.d_tr()
    return {
        "A_dimension": int(A.dimension()),
        "A_projective_dimension_vectors": [p.dimension_vector for p in aps],
        "A_module_order": order,
        "A_presentation_betti": [[m.top().dimension_vector,
                                  m.first_syzygy().top().dimension_vector]
                                 for m in modules],
        "A_arrow_presentation_cokernels": presentation_checks,
        "A_tau_dimension_vectors": [t.dimension_vector for t in taus],
        "A_tau_hom_dimensions": [[hom(m, t) for t in taus] for m in modules],
        "A_hom_to_M": [hom(m, am["M"]) for m in modules],
        "A_ext1_M_M": am["M"].ext1(am["M"]).dimension,
        "B_dimension": int(B.dimension()),
        "B_projective_dimension_vectors": [p.dimension_vector for p in bps],
        "B_hom_projectives_N": [hom(p, bm["N"]) for p in bps],
        "B_end_N": hom(bm["N"], bm["N"]),
        "B_ext1_N_N": bm["N"].ext1(bm["N"]).dimension,
        "H_dimension": sum(sum(p.dimension_vector) for p in H.indecomposable_projectives()),
        "H_tau_R_dimension": tau_r.dimension_vector,
        "H_tau_hom_R_R": hom(r, tau_r),
        "H_hom_R_I": hom(r, interval),
        "H_hom_I_tau_R": hom(interval, tau_r),
        "H_end_I": hom(interval, interval),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, default=DEFAULT)
    parser.add_argument("--write-certificate", action="store_true")
    args = parser.parse_args()
    if args.write_certificate:
        document = {
            "schema": "buan-hanson-nested-tau-perpendicular-v1",
            "author": "/root/paper_candidates",
            "engine": "source-faithful qpa-rust 0.1.0 Python binding",
            "scope": "fixed algebra and module fixtures over F_2; no exhaustive tau-rigid enumeration",
            "witness": WITNESS,
            "checks": compute(WITNESS),
        }
    else:
        document = json.loads(args.certificate.read_text())
    actual = compute(document["witness"]) if not args.write_certificate else document["checks"]
    if actual != EXPECTED or document["checks"] != EXPECTED:
        differences = {key: {"expected": value, "actual": actual.get(key),
                             "certificate": document["checks"].get(key)}
                       for key, value in EXPECTED.items()
                       if actual.get(key) != value or document["checks"].get(key) != value}
        raise AssertionError(json.dumps(differences, indent=2))
    if args.write_certificate:
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(document, indent=2) + "\n")
    print(f"PASS: fixed Buan–Hanson witness over F_2 ({len(EXPECTED)} checks)")
    print(args.certificate)


if __name__ == "__main__":
    main()
