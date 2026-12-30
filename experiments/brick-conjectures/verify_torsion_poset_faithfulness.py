"""Verify two pentagonal torsion lattices with different faithful elements.

The accompanying proof is valid over every field. These finite checks use
QPA over Q, F2 and F3, including an exhaustive AR knitting certificate.
"""

import argparse
from datetime import datetime, timezone
from importlib.metadata import version
import json
from pathlib import Path

import qpa

from lib.ar_knitting_qpa import knit_indecomposables
from lib.finite_semibrick_completion import finite_completion_from_hom

BASE = Path("data/brick-conjectures/torsion-poset-faithfulness")


def certificate():
    return {
        "vertices": ["0", "1"],
        "arrows": [["0", "1", "a"], ["1", "1", "x"]],
        "relations_B": ["xx", "ax"],
        "A": "B/(x)",
        "modules_B": {
            "S0": {"dimension": [1, 0], "matrices": []},
            "S1": {"dimension": [0, 1], "matrices": [["x", [[0]]]]},
            "P": {"dimension": [1, 1], "matrices": [["a", [[1]]], ["x", [[0]]]]},
            "J": {"dimension": [0, 2], "matrices": [["x", [[0, 1], [0, 0]]]]},
            "M": {"dimension": [1, 2], "matrices": [
                ["a", [[0, 1]]], ["x", [[0, 1], [0, 0]]]]},
        },
        "modules_A": ["S0", "S1", "P"],
        "torsion_A": [[], ["S0"], ["S1"], ["S0", "P"], ["S0", "S1", "P"]],
        "torsion_B": [[], ["S0"], ["S1", "J"], ["S0", "P"],
                      ["S0", "S1", "P", "J", "M"]],
        "covers": [[0, 1], [0, 2], [1, 3], [2, 4], [3, 4]],
        "faithful_A": [3, 4],
        "faithful_B": [4],
    }


def check(c, field, algebra_name, field_name):
    arrows = c["arrows"][:1] if algebra_name == "A" else c["arrows"]
    p = qpa.PathAlgebra(field, qpa.Quiver(c["vertices"], [tuple(a) for a in arrows]))
    if algebra_name == "A":
        algebra = p.quotient([])
    else:
        a, x = p.generator("a"), p.generator("x")
        algebra = p.quotient([x*x, a*x])
    assert int(algebra.dimension()) == (3 if algebra_name == "A" else 4)
    names = c["modules_A"] if algebra_name == "A" else list(c["modules_B"])
    modules = [algebra.module_from_integer_matrices(
        c["modules_B"][n]["dimension"],
        [(a, m) for a, m in c["modules_B"][n]["matrices"]
         if algebra_name == "B" or a != "x"]) for n in names]
    # QPA's decomposition algorithm used by knitting requires a finite field.
    # Over Q, completeness instead uses the all-field normal form in the note.
    if field_name != "Q":
        knitted = knit_indecomposables(algebra, expected_count=len(modules))
        assert knitted.complete and knitted.expected_count_matches
        assert all(sum(m.isomorphic_to(k) for k in knitted.modules) == 1 for m in modules)
    H = [[len(m.hom_basis_to(n)) for n in modules] for m in modules]
    bricks = {i for i in range(len(modules)) if H[i][i] == 1}
    assert {names[i] for i in bricks} == {"S0", "S1", "P"}
    result = finite_completion_from_hom(H, bricks, 2)
    classes = c["torsion_" + algebra_name]
    masks = [sum(1 << names.index(n) for n in cl) for cl in classes]
    assert set(result["torsion_classes"]) == set(masks)
    covers = sorted([masks.index(T), masks.index(U)]
                    for T, edges in result["covers"].items() for U, label in edges)
    assert covers == c["covers"]
    annihilators = []
    for cl in classes:
        if not cl:
            annihilators.append(int(algebra.dimension()))
            continue
        total = qpa.MatrixModule.direct_sum([modules[names.index(n)] for n in cl])
        annihilators.append(len(total.annihilator()))
    faithful = [i for i, d in enumerate(annihilators) if d == 0]
    assert faithful == c["faithful_" + algebra_name]
    return {"algebra_dimension": int(algebra.dimension()), "indecomposables": names,
            "ar_knitting_exhausted": field_name != "Q", "hom": H, "torsion_classes": classes,
            "covers": covers, "annihilator_dimensions": annihilators,
            "faithful_classes": faithful}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    BASE.parent.mkdir(parents=True, exist_ok=True)
    cert_path = BASE.with_suffix(".certificate.json")
    if args.generate:
        cert_path.write_text(json.dumps(certificate(), indent=2) + "\n")
    c = json.loads(cert_path.read_text())
    assert c == certificate(), "Certificate does not match the stated witness"
    output = {"date": datetime.now(timezone.utc).isoformat(), "agent": "/root",
              "engine": "qpa-rust", "engine_version": version("qpa-rust"),
              "side": "right", "path_order": "traversal", "fields": {}}
    for label, field in [("Q", qpa.Field.rational()), ("F2", qpa.Field.prime(2)),
                         ("F3", qpa.Field.prime(3))]:
        output["fields"][label] = {n: check(c, field, n, label) for n in ("A", "B")}
    output["status"] = "verified"
    BASE.with_suffix(".verification.json").write_text(json.dumps(output, indent=2) + "\n")
    print("Verified over Q, F2, F3: identical pentagons; faithful-class counts 2 and 1.")


if __name__ == "__main__":
    main()
