"""Hom and Ext-one forms for the eight primary marked cones over the six-vertex window."""

import argparse
from collections import defaultdict
from functools import lru_cache
from dataclasses import dataclass
from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path
from hashlib import sha256
import platform
import qpa
import sympy as sp

input_path = Path(
    "data/auslander-reiten-counterexample/six-vertex-odd-cycle-windows.json"
)
spec = json.loads(input_path.read_text())["charts"]["full"]
field = qpa.Field.rational()
paths = qpa.PathAlgebra(
    field, qpa.Quiver(spec["vertices"], list(map(tuple, spec["arrows"])))
)
relations = []
for terms in spec["relations"]:
    value = paths.zero()
    for coefficient, word in terms:
        term = paths.generator(word[0]) * paths.generator(word[1])
        value += term.scale_left(field.element(coefficient))
    relations.append(value)
algebra = paths.quotient(relations)
assert int(algebra.dimension()) == 651
a = algebra.generator
basis = defaultdict(list)
for vector in algebra.canonical_basis():
    path = vector.leading_monomial
    basis[str(path.source), str(path.target)].append(vector)
zero = algebra.zero()


@dataclass
class Mark:
    label: str
    source: list
    target: list
    matrix: list


def single(label, src, tgt, x):
    return Mark(label, [src], [tgt], [[x]])


marks = [
    single("p01", "P0", "P1", a("linkP0")),
    single("b01", "B0", "B1", a("linkB0")),
    Mark("T", ["P0", "B0"], ["P1", "B1"], [[a("a_0"), a("b_0")], [a("c_0"), a("d_0")]]),
    Mark("D", ["B0", "B0"], ["B1", "B1"], [[a("e_0"), a("f_0")], [a("j_0"), a("k_0")]]),
    single("K-", "P0", "P1", a("linkP0") - a("m0_0")),
    single(
        "K+",
        "P0",
        "P2",
        (a("linkP0") - a("m0_0") - a("b0_0")) * a("linkP1")
        - a("lo_0") * (a("tau_1") + a("beta_1"))
        - a("li_0") * a("mi_1"),
    ),
    single("p12", "P1", "P2", a("linkP1")),
    single("b12", "B1", "B2", a("linkB1")),
]


def matrix_basis(src, tgt):
    for row, t in enumerate(tgt):
        for col, s in enumerate(src):
            for elt in basis[s, t]:
                yield row, col, elt


def mat_dimension(src, tgt):
    return sum(len(basis[s, t]) for s in src for t in tgt)


def coordinates(terms):
    out = {}
    for i, j, v in terms:
        for path, coefficient in v.representative.terms:
            key = (i, j, str(path))
            out[key] = out.get(key, Fraction(0)) + Fraction(
                int(coefficient.numerator), int(coefficient.denominator)
            )
    return {k: v for k, v in out.items() if v}


def rank(columns):
    pivots = {}
    for col in columns:
        while col:
            k = min(col)
            x = col[k]
            if k not in pivots:
                pivots[k] = {a: b / x for a, b in col.items()}
                break
            for key, val in pivots[k].items():
                newval = col.get(key, 0) - x * val
                if newval:
                    col[key] = newval
                elif key in col:
                    del col[key]
    return len(pivots)


def pair(f, g):
    cols = []
    # (a,b) -> g a - b f, in QPA chronological path order.
    for q, j, v in matrix_basis(f.source, g.source):
        cols.append(
            coordinates((i, j, v * g.matrix[i][q]) for i in range(len(g.target)))
        )
    for i, q, v in matrix_basis(f.target, g.target):
        cols.append(
            coordinates((i, j, -(f.matrix[q][j] * v)) for j in range(len(f.source)))
        )
    r = rank(cols)
    incoming = []
    for i, j, v in matrix_basis(f.target, g.source):
        entries = [(i, t, f.matrix[j][t] * v) for t in range(len(f.source))]
        entries += [
            (len(g.source) + t, j, v * g.matrix[t][i]) for t in range(len(g.target))
        ]
        incoming.append(coordinates(entries))
    inner_rank = rank(incoming)
    assert inner_rank == len(incoming)
    return len(cols) - r - inner_rank, mat_dimension(f.source, g.target) - r


def extension_dimensions():
    n = len(marks)
    H = sp.zeros(n)
    W = sp.zeros(n)
    for i, f in enumerate(marks):
        for j, g in enumerate(marks):
            H[i, j], W[i, j] = pair(f, g)
    parameter = sp.symbols("t")
    determinant = sp.Poly((H + parameter * W).det(method="domain-ge"), parameter)
    result = {
        "field": "Q",
        "input": str(input_path),
        "input_sha256": sha256(input_path.read_bytes()).hexdigest(),
        "window_dimension": int(algebra.dimension()),
        "backend": "qpa-rust",
        "backend_version": version("qpa-rust"),
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "labels": [mark.label for mark in marks],
        "hom": [[int(entry) for entry in row] for row in H.tolist()],
        "ext_one": [[int(entry) for entry in row] for row in W.tolist()],
        "determinant_descending": [int(entry) for entry in determinant.all_coeffs()],
    }
    output = Path(
        "data/gorenstein-symmetry-counterexample/primary_cone_extensions.json"
    )
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"{output}: {n * n} pairs, determinant {sp.factor(determinant.as_expr())}")


def add_multiple(dst, src, x):
    if not x:
        return
    for key, value in src.items():
        v = dst.get(key, 0) + x * value
        if v:
            dst[key] = v
        elif key in dst:
            del dst[key]


def coefficient(v):
    if isinstance(v, int):
        return field.element(v)
    result = field.element(v.numerator)
    if v.denominator != 1:
        result = result / field.element(v.denominator)
    return result


def empty(r, c):
    return [[zero for j in range(c)] for i in range(r)]


def multiply(a, b):
    # Composition a after b, with QPA chronological paths.
    return [
        [
            sum((b[k][j] * a[i][k] for k in range(len(b))), zero)
            for j in range(len(b[0]))
        ]
        for i in range(len(a))
    ]


def plus(a, b):
    return [[v + w for v, w in zip(row, other)] for row, other in zip(a, b)]


def scale(a, v):
    return [[x.scale_left(coefficient(v)) for x in row] for row in a]


def coord(a):
    return coordinates(
        (i, j, z) for i, row in enumerate(a) for j, z in enumerate(row) if not z.is_zero
    )


def mat_from_bases(bs, expr, r, c):
    result = empty(r, c)
    for p, v in expr.items():
        i, j, z = bs[p]
        result[i][j] += z.scale_left(coefficient(v))
    return result


def shift_coords(d, offset):
    return {p - offset: x for p, x in d.items() if p >= offset}


class ArrowHomComplex:
    def __init__(self, f, g):
        self.f, self.g = f, g
        self.s = tuple(matrix_basis(f.source, g.source))
        self.t = tuple(matrix_basis(f.target, g.target))
        self.h = tuple(matrix_basis(f.source, g.target))
        columns = []
        for q, j, v in self.s:
            columns.append(
                coordinates((i, j, v * g.matrix[i][q]) for i in range(len(g.target)))
            )
        for i, q, v in self.t:
            columns.append(
                coordinates((i, j, -(f.matrix[q][j] * v)) for j in range(len(f.source)))
            )
        self.piv = {}
        self.H0 = []
        for ix, col in enumerate(columns):
            pre = {ix: Fraction(1)}
            while col:
                k = min(col)
                a = col[k]
                if k not in self.piv:
                    self.piv[k] = (
                        {l: v / a for l, v in col.items()},
                        {l: v / a for l, v in pre.items()},
                    )
                    break
                pv, pp = self.piv[k]
                add_multiple(col, pv, -a)
                add_multiple(pre, pp, -a)
            if not col:
                self.H0.append(self.dmat(pre))
        self.H1 = []
        for i, j, v in self.h:
            key = (i, j, str(v.leading_monomial))
            if key not in self.piv:
                m = empty(len(g.target), len(f.source))
                m[i][j] = v
                self.H1.append(m)

    def dmat(self, expr):
        return (
            mat_from_bases(
                self.s,
                {i: v for i, v in expr.items() if i < len(self.s)},
                len(self.g.source),
                len(self.f.source),
            ),
            mat_from_bases(
                self.t,
                shift_coords(expr, len(self.s)),
                len(self.g.target),
                len(self.f.target),
            ),
        )

    def reduce(self, col, pre_needed):
        pre = {}
        # Pivots in ascending lex order have no smaller terms, so traverse once.
        for k, (pv, pp) in self.ordered:
            a = col.get(k)
            if a:
                add_multiple(col, pv, -a)
                if pre_needed:
                    add_multiple(pre, pp, a)
        return col, pre

    @property
    def ordered(self):
        if not hasattr(self, "_ordered"):
            self._ordered = sorted(self.piv.items())
        return self._ordered

    def ht(self, x):
        return self.dmat(self.reduce(coord(x), True)[1])

    def pi(self, x):
        return self.reduce(coord(x), False)[0]


@lru_cache(maxsize=None)
def hom(i, j):
    return ArrowHomComplex(marks[i], marks[j])


class Span:
    def __init__(self):
        self.piv = {}

    def add(self, v):
        v = v.copy()
        while v:
            k = min(v)
            a = v[k]
            if k not in self.piv:
                self.piv[k] = {j: y / a for j, y in v.items()}
                return
            add_multiple(v, self.piv[k], -a)

    def extend(self, other):
        for row in other.piv.values():
            self.add(row)

    def __len__(self):
        return len(self.piv)


def middle_ternaries(i, j, k):
    ws = hom(i, j).H1
    aa = hom(j, k).H0
    vs = hom(k, i).H1
    seed = Span()
    for a, b in aa:
        left = [hom(i, k).ht(multiply(b, w))[0] for w in ws]
        right = [hom(j, i).ht(multiply(v, a))[1] for v in vs]
        for wi, w in enumerate(ws):
            for vi, v in enumerate(vs):
                out = plus(multiply(v, left[wi]), multiply(right[vi], w))
                seed.add(hom(i, i).pi(out))
    return seed


def quadratic_mark_ternaries():
    i = next(index for index, mark in enumerate(marks) if mark.label == "K+")
    for other in range(len(marks)):
        if other != i:
            assert not hom(i, other).H0 and not hom(other, i).H0
        else:
            assert len(hom(i, i).H0) == 1

    components = {}
    for j in range(len(marks)):
        for k in range(len(marks)):
            if j == k:
                # Only scalar identity inputs remain on equal labels.
                assert len(hom(j, j).H0) == 1
                continue
            if i in (j, k) or not hom(j, k).H0:
                continue
            span = middle_ternaries(i, j, k)
            if len(span):
                components[j, k] = span

    total = Span()
    for span in components.values():
        total.extend(span)
    parity_ranks = {}
    for mask in range(1 << len(marks)):
        if mask & (1 << i):
            continue
        span = Span()
        for (j, k), component in components.items():
            if mask & (1 << j) and mask & (1 << k):
                span.extend(component)
        parity_ranks[str(mask)] = len(span)
    result = {
        "field": "Q",
        "input": str(input_path),
        "input_sha256": sha256(input_path.read_bytes()).hexdigest(),
        "window_dimension": int(algebra.dimension()),
        "backend": "qpa-rust",
        "backend_version": version("qpa-rust"),
        "python": platform.python_version(),
        "labels": [mark.label for mark in marks],
        "output_label": marks[i].label,
        "output_dimension": len(hom(i, i).H1),
        "nonzero_components": [
            [marks[j].label, marks[k].label, len(span)]
            for (j, k), span in components.items()
        ],
        "combined_rank": len(total),
        "relative_parity_ranks": parity_ranks,
    }
    output = Path("data/gorenstein-symmetry-counterexample/primary_cone_ternaries.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"{output}: span of dimension {len(total)} in dimension {len(hom(i, i).H1)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--ternaries",
        action="store_true",
        help="compute the transferred cubic products at the quadratic mark",
    )
    args = parser.parse_args()
    if args.ternaries:
        quadratic_mark_ternaries()
    else:
        extension_dimensions()
