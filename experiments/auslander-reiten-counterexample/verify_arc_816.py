"""Two-term projective Hom complexes of the 816 and 896 rational corners."""

import argparse
import json
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from importlib.metadata import version
from itertools import product
from pathlib import Path

import qpa


VERTICES = ("ee", "ep", "pe", "pp")


def word_ends(w):
    return ("p" if w == "p" else "e", "p" if w in ("p", "m", "xm") else "e")


def pair_ends(entry):
    (a, b), (c, d) = map(word_ends, entry)
    return a + c, b + d


def relative_ends(entry):
    def one(entry):
        kind, a, *right = entry
        return ("e", word_ends(right[0])[1]) if kind == "u" else (word_ends(a)[0], "p")

    i, _, first, second = entry
    a, b = word_ends(first) if i < 0 else one(first)
    c, d = one(second)
    return a + c, b + d


def build(record, quotient_right=False):
    # The endpoint ranks of G follow from the certified short exact sequences
    # of L1,L0,B. J is split endpointwise as T plus lifts of the basis of G.
    B = [tuple(row) for row in record["B_basis"]]
    T = [tuple(row) for row in record["quotient_basis"]]
    G = Counter(map(relative_ends, record["resolution_basis"][1]))
    G.subtract(map(relative_ends, record["resolution_basis"][0]))
    G.update(map(pair_ends, B))
    assert min(G.values()) >= 0 and sum(G.values()) == 112
    if quotient_right:
        G = Counter({pair: dim for pair, dim in G.items() if pair[1] != "pp"})
        assert sum(G.values()) == 72
    tsize = Counter(map(pair_ends, T))
    k = qpa.Field.rational()
    line = qpa.PathAlgebra(k, qpa.Quiver(["v"], []))

    @cache
    def vector_space(n):
        return line.module_from_matrices([n], [])

    @cache
    def scalar(z):
        return k.element(z.numerator, z.denominator)

    @cache
    def hom(start, end):
        layer, a = start
        target, b = end
        if layer == target or (layer, target) in ((2, 1), (3, 1)):
            zs = (
                range(2)
                if layer == target and layer in (1, 3) or layer != target
                else range(1)
            )
            tags = ("b", "s") if (layer, target) == (3, 1) else ("b",)
            return [
                (tag, z, v)
                for tag in tags
                for z in zs
                for v in B
                if pair_ends(v) == (a, b)
            ]
        if layer == 4 and target == 2:
            return [("g", 0, j) for j in range(G[a, b])] + [
                ("t", 0, j) for j in range(tsize[a, b])
            ]
        if layer == 4 and target in (1, 3):
            return [("g", z, j) for z in range(2) for j in range(G[a, b])]
        return []

    def after(source, middle, h, edge):
        """Compose h with one fixed 12 or 13 arrow on its right."""
        tag, deg, value = h
        typ, z = edge
        if middle == 2:
            if source == 4 and tag == "t":
                return None  # h:J→G vanishes on T.
            return (tag, z, value), Fraction(1)
        assert middle == 3
        if source == 4:
            coeff = -Fraction(1, 2**deg) if typ == "s" else Fraction(1)
            return (tag, deg, value), coeff
        return (typ, deg, value), Fraction(1)

    def before(edge, h):
        """Compose one fixed arrow with an endomorphism of the first E on its right."""
        typ, z = edge
        _, deg, value = h
        if z + deg >= 2:
            return None
        return (typ, z + deg, value), Fraction(2**deg if typ == "s" else 1)

    # Q has two B2 terms mapping by 1,z to one E1 term. The reflected
    # complex adds P3 mapping by the two 13 branches to two copies of Q.
    def summand(kind, vertex):
        if kind == "Q":
            return (
                {-1: [(2, vertex)] * 2, 0: [(1, vertex)]},
                [(0, 0, ("b", 0)), (1, 0, ("b", 1))],
            )
        if kind == "P":
            return ({-1: [(4, vertex)], 0: []}, [])
        return (
            {-1: [(2, vertex)] * 4 + [(3, vertex)], 0: [(1, vertex)] * 2},
            [
                (0, 0, ("b", 0)),
                (1, 0, ("b", 1)),
                (2, 1, ("b", 0)),
                (3, 1, ("b", 1)),
                (4, 0, ("b", 0)),
                (4, 1, ("s", 0)),
            ],
        )

    def fractions_rank(source_dim, target_dim, entries):
        if not entries or not source_dim or not target_dim:
            return 0
        # Zero coordinate rows play no role in this vector-space image.
        ii = sorted({i for i, _ in entries})
        jj = sorted({j for _, j in entries})
        rows = [[scalar(entries.get((i, j), Fraction(0))) for j in jj] for i in ii]
        return (
            vector_space(len(ii))
            .homomorphism_to(vector_space(len(jj)), [rows])
            .image_module()
            .dimension
        )

    def cohom(U, V):
        u, du = U
        v, dv = V
        h = {}
        for n in (-1, 0, 1):
            h[n] = [
                (d, i, j, x)
                for d in (-1, 0)
                if d + n in v
                for i, a in enumerate(u[d])
                for j, b in enumerate(v[d + n])
                for x in hom(a, b)
            ]
        ranks = []
        for n in (-1, 0):
            dest = {alpha: i for i, alpha in enumerate(h[n + 1])}
            mat = defaultdict(Fraction)
            for col, (d, i, j, x) in enumerate(h[n]):
                if d + n == -1:
                    for vs, ve, edge in dv:
                        if vs != j:
                            continue
                        comp = after(u[d][i][0], v[-1][j][0], x, edge)
                        if comp:
                            y, coeff = comp
                            mat[col, dest[d, i, ve, y]] += coeff
                if d == 0:
                    for us, ue, edge in du:
                        if ue != i:
                            continue
                        comp = before(edge, x)
                        if comp:
                            y, coeff = comp
                            mat[col, dest[-1, us, j, y]] += coeff if n == -1 else -coeff
            ranks.append(
                fractions_rank(
                    len(h[n]),
                    len(h[n + 1]),
                    {alpha: c for alpha, c in mat.items() if c},
                )
            )
        return [
            len(h[-1]) - ranks[0],
            len(h[0]) - sum(ranks),
            len(h[1]) - ranks[1],
        ], ranks

    marks = [(kind, v) for kind in ("Q", "C", "P") for v in VERTICES]
    complexes = [summand(*label) for label in marks]
    groups = [[cohom(u, v) for v in complexes] for u in complexes]
    assert all(r[0] == r[2] == 0 for row in groups for r, _ in row)
    H = [[r[1] for r, _ in row] for row in groups]
    p = marks.index(("P", "pp"))
    assert sum(H[p]) == H[p][p] == 1
    total = sum(map(sum, H))
    corner = sum(
        H[i][j] for i, j in product(range(len(H)), repeat=2) if i != p and j != p
    )
    expected = (825, 816) if quotient_right else (905, 896)
    assert (total, corner) == expected
    return {
        "field": "Q",
        "qpa_rust": version("qpa-rust"),
        "right_quotient": quotient_right,
        "labels": marks,
        "degree_zero_cartan": H,
        "differential_ranks": [[rr for _, rr in row] for row in groups],
        "range_tested": [-1, 1],
        "all_other_degrees_zero_by_two_term_support": True,
        "dimension": total,
        "corner_dimension": corner,
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--input",
        type=Path,
        default=Path("data/auslander-reiten-counterexample/arc-1128.json"),
    )
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument(
        "--larger-variant",
        action="store_true",
        help="Use the original 112-dimensional coefficient instead of its 72-dimensional quotient.",
    )
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    result = build(json.loads(args.input.read_text()), not args.larger_variant)
    if args.check:
        old = json.loads(args.output.read_text())
        old.pop("qpa_rust")
        result.pop("qpa_rust")
        if old != json.loads(json.dumps(result)):
            raise ValueError("certificate mismatch")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        "Hom concentrated in degree zero, dimension",
        result["dimension"],
        "corner",
        result["corner_dimension"],
    )
