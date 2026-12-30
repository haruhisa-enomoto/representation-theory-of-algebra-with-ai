"""Compute the two-block Cartan and endpoint surjection ranks from arc-1128.json."""

import argparse
from collections import Counter
from itertools import product
import json
from pathlib import Path
from importlib.metadata import version

from sympy import Matrix, zeros
import qpa


def build(data, right_quotient=True):
    vertices = ["ee", "ep", "pe", "pp"]

    def ends(a):
        return ("p" if a == "p" else "e", "p" if a in ("p", "m", "xm") else "e")

    def ordinary(pair):
        (a, b), (c, d) = map(ends, pair)
        return a + c, b + d

    def rel(entry):
        def one(c):
            return ("e", ends(c[2])[1]) if c[0] == "u" else (ends(c[1])[0], "p")

        i, j, c, d = entry
        a, b = ends(c) if i < 0 else one(c)
        x, y = one(d)
        return a + x, b + y

    def table(it):
        count = Counter(it)
        return Matrix([[count[a, b] for b in vertices] for a in vertices])

    b = table(map(ordinary, data["B_basis"]))
    t = table(map(ordinary, data["quotient_basis"]))
    g = (
        table(map(rel, data["resolution_basis"][1]))
        - table(map(rel, data["resolution_basis"][0]))
        + b
    )
    if right_quotient:
        g[:, 3] = zeros(4, 1)
    r = 2 * g
    k = 2 * t
    e = 2 * b
    n = b.inv() * r
    assert all(x.is_integer and x >= 0 for x in n)
    field = qpa.Field.rational()
    point = qpa.PathAlgebra(field, qpa.Quiver(["v"], []))
    # On a fixed pair of endpoints h_D is the projection K ⊕ R -> R after
    # choosing a linear splitting. Hom_B(R e_i,h_D) is its direct sum over
    # the projective summands. Compute the endpoint kernels and ranks in QPA.
    ker = zeros(4)
    ranks = zeros(4)
    for s, j in product(range(4), repeat=2):
        ds, dt = int(k[s, j]), int(r[s, j])
        source = point.module_from_matrices([ds + dt], [])
        target = point.module_from_matrices([dt], [])
        mat = [
            [field.element(int(u == ds + v)) for v in range(dt)] for u in range(ds + dt)
        ]
        proj = (
            source.homomorphism_to(target, [mat]) if dt else source.zero_map_to(target)
        )
        ker[s, j] = proj.kernel_inclusion().source.dimension
        ranks[s, j] = proj.image_module().dimension
    assert ker == k and ranks == r
    h = n.T * ker
    w = 2 * e + h
    cartan = zeros(8)
    cartan[:4, :4] = e
    cartan[4:, 4:] = e
    cartan[4:, :4] = w
    total = int(sum(cartan))
    assert total == (808 if right_quotient else 968)
    return {
        "field": "Q",
        "qpa_rust": version("qpa-rust"),
        "right_quotient": right_quotient,
        "underlying_vertices": vertices,
        "multiplicities": n.tolist(),
        "cross_kernel": h.tolist(),
        "degree_zero_cartan": cartan.tolist(),
        "dimension": total,
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--input",
        type=Path,
        default=Path("data/auslander-reiten-counterexample/arc-1128.json"),
    )
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--original-coefficients", action="store_true")
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    data = build(json.loads(args.input.read_text()), not args.original_coefficients)
    rec = json.loads(json.dumps(data, default=int))
    if args.check:
        old = json.loads(args.output.read_text())
        old.pop("qpa_rust")
        rec.pop("qpa_rust")
        assert old == rec
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(rec, indent=2) + "\n")
    print("Two-block dimension", rec["dimension"])
