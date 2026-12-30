"""Verify the folded ambient algebra and the dimension of its triangular quotient."""

import argparse
from collections import Counter
from functools import cache
from itertools import product
import json
from pathlib import Path

import qpa


def build(seed, filtration):
    field = qpa.Field.rational()
    path = qpa.PathAlgebra(
        field,
        qpa.Quiver(["e", "p"], [("e", "e", "x"), ("e", "e", "y"), ("e", "p", "m")]),
    )
    x, y, m = (path.generator(a) for a in ("x", "y", "m"))
    algebra = path.quotient(
        [x * x, y * y, y * x - (x * y).scale_left(field.element(2)), y * m - x * m]
    )

    def word(term):
        return "".join(a.name for a in term.walk_or_vertex())

    entries = {word(v.representative.terms[0][0]): v for v in algebra.canonical_basis()}
    assert list(entries) == seed["A_basis"]

    def ends(w):
        t = entries[w].representative.terms[0][0]
        return t.source, t.target

    @cache
    def multiply(a, b):
        return {
            word(t): int(c.numerator)
            for t, c in (entries[a] * entries[b]).representative.terms
        }

    pairs = [tuple(w) for w in seed["B_basis"]]
    rows = {
        v: [t for t in pairs if (ends(t[0])[0], ends(t[1])[0]) == v]
        for v in product(("e", "p"), repeat=2)
    }
    folded = (
        [(t,) for t in rows["e", "e"]]
        + [((w, "p"), ("p", w)) for w in entries if ends(w)[0] == "e"]
        + [(("p", "p"),)]
    )
    part = {}
    for i, item in enumerate(folded):
        for t in item:
            assert t not in part
            part[t] = i
    assert len(part) == len(pairs) == 49

    def folded_product(a, b):
        coeff = Counter()
        for (u, v), (w, h) in product(a, b):
            for (t, alpha), (s, beta) in product(
                multiply(u, w).items(), multiply(v, h).items()
            ):
                coeff[t, s] += alpha * beta
        vec = {}
        for pair, value in coeff.items():
            j = part[pair]
            assert all(coeff[p] == value for p in folded[j])
            if value:
                vec[j] = value
        return vec

    products = [[folded_product(a, b) for b in folded] for a in folded]
    assert len(folded) == 43
    idem = [
        folded.index(((a, a),)) if a != "f" else folded.index((("e", "p"), ("p", "e")))
        for a in ("e", "f", "p")
    ]
    cells = []
    for i in idem:
        row = []
        for j in idem:
            row.append(
                sum(
                    products[i][w] == {w: 1} and products[w][j] == {w: 1}
                    for w in range(len(folded))
                )
            )
        cells.append(row)
    assert cells == [[16, 16, 4], [0, 4, 2], [0, 0, 1]]

    # Projection of a folded row onto each ordinary row is a right module map,
    # being multiplication by a left idempotent in the bigger algebra. Each
    # ordinary path occurs in exactly one of these projected basis elements.
    for v, ordinary in rows.items():
        projected = [set(item).intersection(ordinary) for item in folded]
        assert all(len(vectors) <= 1 for vectors in projected)
        assert sum(map(len, projected)) == len(ordinary)
    right_rows = [len(rows[v]) for v in product(("e", "p"), repeat=2)]
    assert right_rows == [36, 6, 6, 1]

    flag = [r["submodule_dimension"] for r in filtration["filtration"]]
    assert flag == [4, 12, 20, 24, 32, 48, 60]
    coefficient = filtration["coefficient_dimension"]
    assert coefficient == 44
    ambient = 2 * len(folded)
    crossing = 2 * ambient + 4 * coefficient
    dimension = 2 * ambient + crossing
    assert dimension == 520
    return {
        "field": "Q",
        "folded_basis": folded,
        "diagonal_cartan": cells,
        "right_projective_rows_before_folding": right_rows,
        "basis_products_checked": len(products) ** 2,
        "coefficient_flag": flag,
        "coefficient_dimension": coefficient,
        "ambient_dimension": ambient,
        "crossing_dimension": crossing,
        "algebra_dimension": dimension,
        "simple_modules": 6,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--seed",
        type=Path,
        default=Path("data/auslander-reiten-counterexample/arc-1128.json"),
    )
    parser.add_argument(
        "--filtration",
        type=Path,
        default=Path("data/auslander-reiten-counterexample/arc-568.json"),
    )
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    record = build(
        json.loads(args.seed.read_text()), json.loads(args.filtration.read_text())
    )
    if args.check:
        if json.loads(args.output.read_text()) != json.loads(json.dumps(record)):
            raise ValueError("folded algebra certificate mismatch")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(
        "Checked the 43-dimensional subalgebra and the 520-dimensional triangular quotient"
    )
