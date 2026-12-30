"""Verify the rational five-vertex deformation and its opposite in QPA."""

import argparse
import json
from importlib.metadata import version
from itertools import combinations
from pathlib import Path

import qpa


OLD_CERTIFICATE = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")
OUTPUT = Path("data/gorenstein-symmetry-counterexample/nonsplit-368.json")
EXPECTED_CARTAN = [
    [3, 2, 0, 0, 0],
    [16, 17, 8, 4, 1],
    [31, 39, 19, 6, 1],
    [30, 50, 35, 13, 2],
    [13, 30, 30, 15, 3],
]


def presentation(source):
    arrows = [*source["arrows"], ["1", "4", "w"]]
    relations = list(source["relations"])
    assert relations[10] == [[1, ["s1", "s0"]]]
    relations[10] = [*relations[10], [-1, ["s1", "w", "E3", "F2", "H1", "t0"]]]
    relations.extend([
        [[1, ["w", "s3"]], [-2, ["w", "t3"]]],
        [[1, ["s1", "w"]], [-2, ["t1", "w"]]],
    ])
    for arrow in ("E1", "F1", "H1", "u0", "v0"):
        relations.append([[1, [arrow, "w"]]])
    for arrow in ("E2", "F2", "H2", "s2", "t2", "u1", "v1"):
        relations.append([[1, [arrow, "s1", "w"]]])

    for degree in range(1, 5):
        endpoint = 4 - degree
        for letters in combinations("EFHt", degree):
            word = ["w", *(f"{letter}{3-index}" for index, letter in enumerate(letters))]
            for arrow in (f"u{endpoint}", f"v{endpoint}"):
                relations.append([[1, [*word, arrow]]])
            if endpoint == 1:
                relations.append([[1, [*word, "w"]]])
    return arrows, relations


def quotient_invariants(arrows, relations):
    quiver = qpa.Quiver([str(i) for i in range(5)], [tuple(arrow) for arrow in arrows])
    field = qpa.Field.rational()
    paths = qpa.PathAlgebra(field, quiver)
    generators = []
    for relation in relations:
        value = paths.zero()
        for coefficient, word in relation:
            term = paths.element(quiver.path(word))
            value += term.scale_left(field.element(coefficient))
        generators.append(value)
    algebra = paths.quotient(generators)
    return {
        "dimension": int(algebra.dimension()),
        "cartan": [list(row) for row in algebra.cartan_matrix()],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=OLD_CERTIFICATE)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    arrows, relations = presentation(json.loads(args.source.read_text()))
    direct = quotient_invariants(arrows, relations)
    opposite = quotient_invariants(
        [[target, source, name] for source, target, name in arrows],
        [[[value, word[::-1]] for value, word in relation] for relation in relations],
    )
    assert direct == {"dimension": 368, "cartan": EXPECTED_CARTAN}
    assert opposite == {"dimension": 368, "cartan": [list(col) for col in zip(*EXPECTED_CARTAN)]}
    certificate = {
        "field": "Q", "qpa-rust": version("qpa-rust"),
        "vertices": list(range(5)), "arrows": arrows, "relations": relations,
        "direct": direct, "opposite": opposite,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(f"Checked {len(arrows)} arrows and {len(relations)} relations in both orientations.")
    print(f"Dimension 368. Cartan and transpose agree with the specified rows. Wrote {args.output}")


if __name__ == "__main__":
    main()
