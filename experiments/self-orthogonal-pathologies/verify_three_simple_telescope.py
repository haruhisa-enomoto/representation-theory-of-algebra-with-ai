"""Machine checks for the three-simple telescope counterexample (SOP-046).

Supplementary to the audit of
threads/self-orthogonal-pathologies/notes/
2026-12-04-111204-three-simple-telescope-counterexample-over-every-field.md.
The theorem rests on the written proof; these checks guard against slips in
its finite computations.

Run from the repository root:

    uv run python experiments/self-orthogonal-pathologies/verify_three_simple_telescope.py

Checks
  A. (QPA, over Q, GF(2), GF(3), GF(5))  dim A = 18, the simples have
     projective dimensions 2, 1, 0, and the syzygies of S_0 have dimension
     vectors (0,4,8) and (0,0,4).
  B. (exact integer arithmetic)  the maps f and g respect the four relations.
  C. (exact arithmetic over Z[u^±1, v^±1])  the (0,0) corner of the full
     normalized bar complex for J (x)^L_A J, built from the multiplication
     table of A, reduces by cancelling pivots equal to ± a monomial to
     0 -> W --±(u-v)--> W, with the surviving degree-zero generator
     augmenting to 1.  All pivots are units over Z, so the reduction is
     valid after base change to every field.

Conventions: paths multiply in traversal order; modules are right modules;
vertices 0, 1, 2; arrows h0, x0, t0, y0 : 0 -> 1 and h1, x1, t1 : 1 -> 2.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from importlib.metadata import version
from itertools import product

import qpa

ARROWS0 = ["h0", "x0", "t0", "y0"]
ARROWS1 = ["h1", "x1", "t1"]
# Each relation is a list of (coefficient, first arrow, second arrow).
RELATIONS = [
    [(1, "x0", "h1"), (-1, "h0", "x1")],
    [(1, "t0", "h1"), (-1, "h0", "t1")],
    [(1, "y0", "h1"), (-1, "x0", "x1")],
    [(1, "t0", "x1"), (-1, "y0", "t1")],
]


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)


# ---------------------------------------------------------------- check A


def check_algebra(field: qpa.Field, label: str) -> None:
    quiver = qpa.Quiver(
        ["0", "1", "2"],
        [("0", "1", a) for a in ARROWS0] + [("1", "2", a) for a in ARROWS1],
    )
    parent = qpa.PathAlgebra(field, quiver)
    gen = {a: parent.generator(a) for a in ARROWS0 + ARROWS1}
    relations = []
    for relation in RELATIONS:
        (_, a, b), (_, c, d) = relation
        relations.append(gen[a] * gen[b] - gen[c] * gen[d])
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(parent.quotient(relations))

    projectives = algebra.indecomposable_projectives()
    dimension = sum(p.dimension for p in projectives)
    if dimension != 18:
        fail(f"{label}: dim A = {dimension}, expected 18")
    vectors = [list(p.dimension_vector) for p in projectives]
    if vectors != [[1, 4, 8], [0, 1, 3], [0, 0, 1]]:
        fail(f"{label}: projective dimension vectors {vectors}")

    simples = algebra.simple_modules()
    pds = [s.projective_dimension(5) for s in simples]
    if pds != [2, 1, 0]:
        fail(f"{label}: projective dimensions of simples {pds}")
    omega1 = simples[0].nth_syzygy(1)
    omega2 = simples[0].nth_syzygy(2)
    if list(omega1.dimension_vector) != [0, 4, 8]:
        fail(f"{label}: first syzygy of S_0 has {omega1.dimension_vector}")
    if list(omega2.dimension_vector) != [0, 0, 4] or not omega2.is_projective:
        fail(f"{label}: second syzygy of S_0 has {omega2.dimension_vector}")
    print(f"A [{label}]: dim 18, pd(S_0,S_1,S_2) = {pds}, "
          f"syzygies of S_0: (0,4,8), (0,0,4) projective")


# ---------------------------------------------------------------- check B
#
# Elements of k[z^(1/2^n) : n][t, t^-1; sigma] in the normal form
# sum c * z^q * t^n, stored as {(q, n): c} with q a dyadic rational.
# The rule t z = z^2 t gives (z^q t^n)(z^r t^m) = z^(q + 2^n r) t^(n+m).


def skew_mul(a: dict, b: dict) -> dict:
    out: dict = {}
    for ((q, n), c), ((r, m), d) in product(a.items(), b.items()):
        key = (q + Fraction(2) ** n * r, n + m)
        out[key] = out.get(key, 0) + c * d
    return {k: c for k, c in out.items() if c != 0}


def skew_sub(a: dict, b: dict) -> dict:
    out = dict(a)
    for k, c in b.items():
        out[k] = out.get(k, 0) - c
    return {k: c for k, c in out.items() if c != 0}


ONE = {(Fraction(0), 0): 1}
T = {(Fraction(0), 1): 1}
Z = {(Fraction(1), 0): 1}
Z2 = {(Fraction(2), 0): 1}
ZERO: dict = {}

G_VALUES = {"h0": ONE, "h1": ONE, "t0": T, "t1": T, "x0": Z, "x1": Z, "y0": Z2}
F_VALUES = {"h0": ONE, "h1": ONE, "t0": T, "t1": T, "x0": ZERO, "x1": ZERO,
            "y0": ZERO}


def check_relations() -> None:
    # An arrow i -> i+1 goes to its value times E_{i,i+1}, so a length-two
    # path goes to the product of the two values times E_{0,2}.
    for name, values in (("f", F_VALUES), ("g", G_VALUES)):
        for index, relation in enumerate(RELATIONS, start=1):
            total: dict = {}
            for coefficient, a, b in relation:
                term = skew_mul(values[a], values[b])
                if coefficient == 1:
                    total = skew_sub(total, {k: -c for k, c in term.items()})
                else:
                    total = skew_sub(total, term)
            if total:
                fail(f"{name} does not satisfy relation {index}: {total}")
    print("B: f and g satisfy the four relations")


# ---------------------------------------------------------------- check C
#
# Laurent polynomials in u, v with integer coefficients: {(a, b): c}.

Poly = dict


def p_add(a: Poly, b: Poly) -> Poly:
    out = dict(a)
    for k, c in b.items():
        out[k] = out.get(k, 0) + c
    return {k: c for k, c in out.items() if c != 0}


def p_mul(a: Poly, b: Poly) -> Poly:
    out: Poly = {}
    for ((i, j), c), ((k, l), d) in product(a.items(), b.items()):
        out[(i + k, j + l)] = out.get((i + k, j + l), 0) + c * d
    return {k: c for k, c in out.items() if c != 0}


def p_neg(a: Poly) -> Poly:
    return {k: -c for k, c in a.items()}


def is_unit(a: Poly) -> bool:
    return len(a) == 1 and next(iter(a.values())) in (1, -1)


def p_inv(a: Poly) -> Poly:
    ((i, j), c), = a.items()
    return {(-i, -j): c}


P_ONE: Poly = {(0, 0): 1}

# f-value of an arrow as a power of t (None means the value is zero).
F_EXPONENT = {"h0": 0, "h1": 0, "t0": 1, "t1": 1, "x0": None, "x1": None,
              "y0": None}


def left(exponent):  # value acting through the left factor: t -> u
    return {} if exponent is None else {(exponent, 0): 1}


def right(exponent):  # value acting through the right factor: t -> v
    return {} if exponent is None else {(0, exponent): 1}


def integer_kernel_complement():
    """Basis of k^12 / (relations) over Z, by exhibiting a unimodular split.

    Each relation has the form p - q with all eight paths distinct, so the
    twelve paths split as: four eliminated paths (the first path of each
    relation), and eight surviving classes.  The class of an eliminated path
    equals the class of its partner.
    """
    paths = [(a, b) for a in ARROWS0 for b in ARROWS1]
    eliminated = {}
    for relation in RELATIONS:
        (c1, a, b), (c2, c, d) = relation
        if (c1, c2) != (1, -1):
            fail("unexpected relation shape")
        eliminated[(a, b)] = (c, d)
    touched = list(eliminated) + list(eliminated.values())
    if len(set(touched)) != 8:
        fail("relations do not have disjoint supports")
    classes = [p for p in paths if p not in eliminated]
    if len(classes) != 8:
        fail("expected eight length-two classes")
    class_of = {p: eliminated.get(p, p) for p in paths}
    return paths, classes, class_of


def exponent_of_path(path):
    a, b = path
    if F_EXPONENT[a] is None or F_EXPONENT[b] is None:
        return None
    return F_EXPONENT[a] + F_EXPONENT[b]


def build_bar_corner():
    paths, classes, class_of = integer_kernel_complement()
    # f must be constant on classes.
    for p in paths:
        if exponent_of_path(p) != exponent_of_path(class_of[p]):
            fail(f"f not well defined on the class of {p}")

    deg1 = [("arrow", a) for a in ARROWS0 + ARROWS1] + [("class", c) for c in classes]
    deg2 = paths
    deg0 = [0, 1, 2]
    source = {a: 0 for a in ARROWS0} | {a: 1 for a in ARROWS1}

    # d2 [a|b] = f(a)[b] - [ab] + [a]f(b)
    d2 = [[{} for _ in deg2] for _ in deg1]
    for col, (a, b) in enumerate(deg2):
        entries = [
            (("arrow", b), left(F_EXPONENT[a])),
            (("class", class_of[(a, b)]), p_neg(P_ONE)),
            (("arrow", a), right(F_EXPONENT[b])),
        ]
        for gen, coefficient in entries:
            row = deg1.index(gen)
            d2[row][col] = p_add(d2[row][col], coefficient)

    # d1 [p] = f(p) v_target - v_source f(p)
    d1 = [[{} for _ in deg1] for _ in deg0]
    for col, (kind, item) in enumerate(deg1):
        if kind == "arrow":
            exponent, s, t = F_EXPONENT[item], source[item], source[item] + 1
        else:
            exponent, s, t = exponent_of_path(item), 0, 2
        d1[t][col] = p_add(d1[t][col], left(exponent))
        d1[s][col] = p_add(d1[s][col], p_neg(right(exponent)))
    return d2, d1, deg2, deg1, deg0


def mat_mul(a, b):
    rows, inner, cols = len(a), len(b), len(b[0]) if b else 0
    out = [[{} for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            total: Poly = {}
            for k in range(inner):
                if a[i][k] and b[k][j]:
                    total = p_add(total, p_mul(a[i][k], b[k][j]))
            out[i][j] = total
    return out


def cancel(upper, lower, row, col):
    """Cancel the unit pivot upper[row][col].

    `upper` maps X -> Y and `lower` maps Y -> Z (or is None).  Removes the
    generator `col` of X and `row` of Y.
    """
    inverse = p_inv(upper[row][col])
    new_upper = []
    for r, line in enumerate(upper):
        if r == row:
            continue
        new_line = []
        for c, entry in enumerate(line):
            if c == col:
                continue
            correction = p_mul(p_mul(line[col], inverse), upper[row][c])
            new_line.append(p_add(entry, p_neg(correction)))
        new_upper.append(new_line)
    new_lower = None
    if lower is not None:
        new_lower = [[e for c, e in enumerate(line) if c != row] for line in lower]
    return new_upper, new_lower


def find_unit(matrix):
    for r, line in enumerate(matrix):
        for c, entry in enumerate(line):
            if is_unit(entry):
                return r, c
    return None


def check_bar_complex() -> None:
    d2, d1, deg2, deg1, deg0 = build_bar_corner()
    if (len(deg2), len(deg1), len(deg0)) != (12, 15, 3):
        fail("unexpected ranks of the bar complex")
    if any(entry for line in mat_mul(d1, d2) for entry in line):
        fail("d1 d2 is not zero")
    # Augmentation: every vertex generator goes to 1 and u, v go to t.
    for col in range(len(deg1)):
        total = 0
        for row in range(len(deg0)):
            total += sum(d1[row][col].values())
        if total != 0:
            fail("augmentation does not vanish on the image of d1")

    labels0 = list(deg0)
    cancelled2 = 0
    while (pivot := find_unit(d2)) is not None:
        d2, d1 = cancel(d2, d1, *pivot)
        cancelled2 += 1
    if cancelled2 != 12 or any(line for line in d2):
        fail(f"degree two did not cancel completely ({cancelled2} of 12)")
    # d2 is now the zero map from 0, so d1 : W^3 -> W^3 is all that is left.
    if len(d1) != 3 or any(len(line) != 3 for line in d1):
        fail("unexpected shape after cancelling degree two")
    cancelled1 = 0
    while (pivot := find_unit(d1)) is not None:
        row, col = pivot
        d1, _ = cancel(d1, None, row, col)
        del labels0[row]
        cancelled1 += 1
    if cancelled1 != 2 or len(d1) != 1 or len(d1[0]) != 1:
        fail("degree one did not reduce to a single generator")
    last = d1[0][0]
    # Expect a unit multiple of u - v.
    monomials = sorted(last.items())
    ok = False
    if len(monomials) == 2:
        ((a1, b1), c1), ((a2, b2), c2) = monomials
        # sorted order puts the smaller u-exponent first: m*v and m*u
        ok = (c1 == -c2 and abs(c1) == 1 and (a2 - a1, b2 - b1) == (1, -1))
    if not ok:
        fail(f"remaining differential is {last}, not a unit multiple of u - v")
    print("C: bar complex W^12 -> W^15 -> W^3 reduces over Z, by 12 + 2 unit "
          f"pivots, to 0 -> W --±m(u-v)--> W on the generator at vertex "
          f"{labels0[0]}; hence Tor_n = 0 for n > 0 and Tor_0 = L")


def main() -> None:
    print(f"qpa-rust {version('qpa-rust')}")
    fields = [("Q", qpa.Field.rational())]
    for p in (2, 3, 5):
        fields.append((f"GF({p})", qpa.Field.prime(p)))
    for label, field in fields:
        check_algebra(field, label)
    check_relations()
    check_bar_complex()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
