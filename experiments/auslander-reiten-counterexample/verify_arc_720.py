"""Check the three left generators, their socle relation, and the tip-arrow quotient."""

import argparse
import json
from fractions import Fraction as F
from pathlib import Path
from importlib.metadata import version
from itertools import product
import qpa


def freeze(z):
    return tuple(map(freeze, z)) if isinstance(z, list) else z


def build(seed, tilt):
    # G is the image of d2. The following 44 multiples lie in its right ep column.
    l2 = list(map(freeze, seed["resolution_basis"][2]))
    l1 = list(map(freeze, seed["resolution_basis"][1]))
    loc = {r: i for i, r in enumerate(l2)}
    d2 = {(i, j): F(v) for i, j, v in seed["differentials"][2]["entries"]}
    a = seed["A_basis"]

    def right(w):
        return "p" if w in ("p", "m", "xm") else "e"

    def multiple(i, first, second):
        # x v_i = 2^{-i} v_i x, and xy=(1/2)yx.
        left = "y" if first in ("y", "xy") else "e"
        right_word = "x" if first in ("x", "xy") else "e"
        scalar = F(1, 2 ** (i + int(first == "xy"))) if right_word == "x" else F(1)
        return loc[i, 2 - i, ("u", left, right_word), ("w", second)], scalar

    mult = [
        multiple(i, x, y)
        for i, x, y in product(range(3), a, a)
        if right(x) == "e" and right(y) == ("p" if i == 2 else "e")
    ]
    rows = [[d2.get((m, z), F(0)) * c for m in range(len(l1))] for z, c in mult]
    co = [j for j in range(len(l1)) if any(r[j] for r in rows)]
    f = qpa.Field.rational()
    point = qpa.PathAlgebra(f, qpa.Quiver(["v"], []))
    source = point.module_from_matrices([len(rows)], [])
    target = point.module_from_matrices([len(co)], [])
    matrix = [[f.element(r[j].numerator, r[j].denominator) for j in co] for r in rows]
    rank = source.homomorphism_to(target, [matrix]).image_module().dimension
    assert len(mult) == rank == 44
    cols = [(loc[1, 1, ("u", "e", "xy"), ("w", "e")], F(1))]
    cols.extend((z, 2 * c) for z, c in [multiple(1, "xy", "e"), multiple(2, "x", "m")])
    assert all(
        sum(c * d2.get((m, z), F(0)) for z, c in cols) == 0 for m in range(len(l1))
    )
    H = tilt["degree_zero_cartan"]
    assert H[3] == [0, 0, 0, 2, 0, 0, 0, 0]
    C = [r.copy() for r in H]
    for i in range(8):
        if i != 3:
            C[3][i], C[i][3] = H[i][3], 0
    assert sum(r[3] for r in C) == 2 and sum(C[5]) == 8 and C[3][5] == 48
    C[3][5] -= 16
    assert sum(map(sum, C)) == 720
    return {
        "field": "Q",
        "qpa_rust": version("qpa-rust"),
        "generator_domain_size": len(rows),
        "generator_rank": rank,
        "right_vertex": "ep",
        "socle_relation": "v (xy⊗p) = -2 (xy⊗e) v -2 (x⊗m) w",
        "reversed_tip": 3,
        "projective_ideal_endpoints": [3, 5],
        "ideal_dimension": 16,
        "degree_zero_cartan": C,
        "dimension": 720,
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--seed",
        type=Path,
        default=Path("data/auslander-reiten-counterexample/arc-1128.json"),
    )
    p.add_argument("--input", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    rec = build(json.loads(args.seed.read_text()), json.loads(args.input.read_text()))
    if args.check:
        old = json.loads(args.output.read_text())
        old.pop("qpa_rust")
        rec.pop("qpa_rust")
        assert old == rec
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(rec, indent=2) + "\n")
    print(
        "Verified 44 independent column generators and the socle relation; quotient dimension",
        rec["dimension"],
    )
