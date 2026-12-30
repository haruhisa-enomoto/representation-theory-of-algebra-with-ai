"""Test a specified 20-brick pool for bicompact canonical boundaries.

Generate exact Hom/Ext matrices with QPA over Q, or check the finite search
against the saved matrices. The latter mode does not recertify those matrices.
The accompanying note excludes every surviving pair as a counterexample; it
does not assert that every survivor defines a torsion pair.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import datetime
from pathlib import Path

DEFAULT_OUTPUT = Path("data/brick-semibrick-bicompact/weyl-boundary-pool.json")
BASE_NAMES = ["S1", "S2", "S3", "S4", "P1", "P2", "P3", "I2", "I3", "I4"]
TRANSLATES = [
    ("S1", "d_tr"), ("S2", "d_tr"), ("S2", "tr_d"),
    ("S3", "d_tr"), ("S3", "tr_d"), ("S4", "tr_d"),
    ("P2", "tr_d"), ("P3", "tr_d"),
    ("I2", "d_tr"), ("I3", "d_tr"),
]
NAMES = BASE_NAMES + [f"{name}-{method}" for name, method in TRANSLATES]
DIMENSIONS = [
    [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1],
    [1, 2, 4, 6], [0, 1, 2, 4], [0, 0, 1, 2],
    [2, 1, 0, 0], [4, 2, 1, 0], [6, 4, 2, 1],
    [3, 2, 0, 0], [6, 3, 2, 0], [2, 3, 6, 8],
    [8, 6, 3, 2], [0, 2, 3, 6], [0, 0, 2, 3],
    [0, 3, 12, 20], [0, 2, 7, 12],
    [12, 7, 2, 0], [20, 12, 3, 0],
]


def generate() -> dict:
    import qpa

    quiver = qpa.Quiver.indexed(4, [
        (1, 2, "e1"), (1, 2, "x1"), (2, 3, "e2"),
        (2, 3, "y2"), (3, 4, "e3"), (3, 4, "x3"),
    ])
    path_algebra = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    e1, x1, e2, y2, e3, x3 = [
        path_algebra.generator(a) for a in ("e1", "x1", "e2", "y2", "e3", "x3")
    ]
    algebra = path_algebra.quotient([
        x1 * e2 * e3 - e1 * e2 * x3,
        x1 * y2 * e3 - e1 * y2 * x3 - e1 * e2 * e3,
    ])
    standard = {}
    for letter, family in (
        ("S", algebra.simple_modules()),
        ("P", algebra.indecomposable_projectives()),
        ("I", algebra.indecomposable_injectives()),
    ):
        standard.update({f"{letter}{i}": module for i, module in enumerate(family, 1)})
    modules = [standard[name] for name in BASE_NAMES]
    for name, method in TRANSLATES:
        print(f"Construct {method}({name})", flush=True)
        modules.append(getattr(standard[name], method)())
    assert algebra.dimension() == "24"
    assert [module.dimension_vector for module in modules] == DIMENSIONS
    hom = [[len(x.hom_basis_to(y)) for y in modules] for x in modules]
    ext = []
    for name, x in zip(NAMES, modules):
        print(f"Compute Ext row {name}", flush=True)
        ext.append([x.ext1(y).dimension for y in modules])
    return {
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "backend": "qpa-rust 0.1.0 through Python qpa",
        "field": "Q",
        "conventions": "right modules, traversal-order paths, row matrices",
        "dimension": "24",
        "names": NAMES,
        "dimensions": DIMENSIONS,
        "hom": hom,
        "ext": ext,
    }


def classify(certificate: dict) -> dict:
    assert certificate["dimension"] == "24"
    assert certificate["names"] == NAMES
    assert certificate["dimensions"] == DIMENSIONS
    hom, ext = certificate["hom"], certificate["ext"]
    n = len(NAMES)
    for matrix in (hom, ext):
        assert len(matrix) == n and all(len(row) == n for row in matrix)
        assert all(type(v) is int and v >= 0 for row in matrix for v in row)
    assert all(hom[i][i] == 1 and ext[i][i] == 0 for i in range(n))

    semibricks: list[tuple[int, ...]] = []

    def extend(chosen: tuple[int, ...], remaining: list[int]) -> None:
        semibricks.append(chosen)
        for position, i in enumerate(remaining):
            extend(chosen + (i,), [
                j for j in remaining[position + 1:]
                if hom[i][j] == hom[j][i] == 0
            ])

    extend((), list(range(n)))
    compatible = 0
    rejected = []
    survivors = []
    for lower in semibricks:
        for upper in semibricks:
            if any(hom[d][u] or ext[d][u] for d in lower for u in upper):
                continue
            compatible += 1
            witnesses = [i for i in range(n)
                         if all(hom[d][i] == 0 for d in lower)
                         and all(hom[i][u] == 0 for u in upper)]
            pair = {
                "lower": [NAMES[i] for i in lower],
                "upper": [NAMES[i] for i in upper],
            }
            if witnesses:
                rejected.append({**pair, "witness": NAMES[witnesses[0]]})
            else:
                common_support = [j + 1 for j in range(4)
                                  if any(DIMENSIONS[i][j] for i in lower)
                                  and any(DIMENSIONS[i][j] for i in upper)]
                survivors.append({**pair, "common_support": common_support})

    distribution = dict(sorted(Counter(map(len, semibricks)).items()))
    sincere = [p for p in survivors if p["common_support"] == [1, 2, 3, 4]]
    assert distribution == {0: 1, 1: 20, 2: 48, 3: 26, 4: 1}
    assert compatible == 698 and len(rejected) == 659 and len(survivors) == 39
    assert sincere == [{
        "lower": ["I2", "S4-tr_d"],
        "upper": ["P3", "S1-d_tr"],
        "common_support": [1, 2, 3, 4],
    }]

    # Exhaustive necessary dimension bounds for the four small Kronecker
    # modules. The note proves these bounds for all submodules/quotients.
    theta = [3, -5, 5, -3]
    lower_vectors = (
        [[a, 0, 0, 0] for a in (1, 2)] + [[2, 1, 0, 0]]
        + [[0, 0, 1, b] for b in (0, 1)]
        + [[0, 0, 2, b] for b in range(4)]
    )
    upper_vectors = (
        [[a, 1, 0, 0] for a in (0, 1)]
        + [[a, 2, 0, 0] for a in range(4)]
        + [[0, 0, 0, b] for b in (1, 2)] + [[0, 0, 1, 2]]
    )
    assert all(sum(a * b for a, b in zip(theta, v)) > 0 for v in lower_vectors)
    assert all(sum(a * b for a, b in zip(theta, v)) < 0 for v in upper_vectors)
    return {
        "semibrick_size_distribution": distribution,
        "cross_compatible_pairs": compatible,
        "rejected_with_finite_witness": rejected,
        "survivors": survivors,
        "survivors_with_proper_common_support": 38,
        "sincere_survivor_weight": theta,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true",
                        help="recompute the module-theoretic matrices with QPA")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    certificate = generate() if args.generate else json.loads(args.output.read_text())
    classification = classify(certificate)
    if args.generate:
        certificate["classification"] = classification
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    elif "classification" in certificate:
        assert json.loads(json.dumps(classification)) == certificate["classification"]
    print("Verified: 20 bricks; 96 semibricks; 698 cross-compatible pairs;")
    print("659 have displayed common-orthogonal witnesses; 39 survive.")
    print("38 survivors have proper common support; the last has separator (3,-5,5,-3).")
    print("The mathematical note supplies the unrestricted exclusion of these 39 pairs.")


if __name__ == "__main__":
    main()
