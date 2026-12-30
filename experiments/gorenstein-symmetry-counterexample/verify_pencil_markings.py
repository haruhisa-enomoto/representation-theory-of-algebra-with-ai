"""Exact rational Cartan lattices and relative resolutions for marked point pencils."""

import argparse
import itertools
from itertools import combinations
import json
from dataclasses import dataclass
from functools import lru_cache
from math import isqrt
from pathlib import Path
from flint import fmpq, fmpq_mat, fmpz_mat
import qpa
from concurrent.futures import ProcessPoolExecutor


@dataclass(frozen=True)
class Arrow:
    start: str
    end: str
    name: str
    indices: tuple
    crosses: bool


def word_signature(word):
    """The basis label and scalar of a quadratic or cubic product."""
    linear_indices = [a.indices[0] for a in word if not a.crosses]
    quadratic = [a.indices for a in word if a.crosses]
    if not quadratic:
        return tuple(sorted(linear_indices)), 1
    remaining = list(quadratic[0])
    for index in linear_indices:
        if index not in remaining:
            return (), 0
        remaining.remove(index)
    coefficient = 1
    after_crossing = False
    for arrow in word:
        if arrow.crosses:
            after_crossing = True
        elif after_crossing:
            coefficient *= (1, 2, 3)[arrow.indices[0]]
    return tuple(remaining), coefficient


def algebra(period):
    field = qpa.Field.rational()
    vertices = [f"{i}.{s}" for s in range(period) for i in range(3)]
    groups = []
    for s in range(period):
        for i in range(2):
            groups.append(
                [
                    Arrow(f"{i}.{s}", f"{i + 1}.{s}", f"x{i}{j}.{s}", (j,), False)
                    for j in range(3)
                ]
            )
        groups.append(
            [
                Arrow(f"2.{s}", f"0.{(s + 1) % period}", f"u{i}{j}.{s}", (i, j), True)
                for i, j in itertools.combinations_with_replacement(range(3), 2)
            ]
        )
    quiver = qpa.Quiver(
        vertices, [(a.start, a.end, a.name) for group in groups for a in group]
    )
    paths = qpa.PathAlgebra(field, quiver)
    relations = []
    for start in range(len(groups)):
        for length in (2, 3):
            representatives = {}
            layers = [groups[(start + i) % len(groups)] for i in range(length)]
            for word in itertools.product(*layers):
                label, coefficient = word_signature(word)
                element = paths.element(quiver.path([a.name for a in word]))
                if coefficient == 0:
                    relations.append(element)
                elif label not in representatives:
                    representatives[label] = element, coefficient
                else:
                    other, factor = representatives[label]
                    relations.append(
                        element.scale_left(field.element(factor))
                        - other.scale_left(field.element(coefficient))
                    )
            if length == 3:
                socle, _ = representatives[()]
                relations.extend(
                    socle * paths.generator(a.name)
                    for a in groups[(start + 3) % len(groups)]
                )
    result = paths.quotient(relations)
    assert int(result.dimension()) == 30 * period
    return result, groups


def column_sum(maps):
    if len(maps) == 1:
        return maps[0]
    module = qpa.MatrixModule.direct_sum([f.source for f in maps])
    result = module.zero_map_to(maps[0].range)
    for projection, f in zip(module.direct_sum_projections(), maps, strict=True):
        result += projection.compose(f)
    return result


def dims(module):
    return [int(n) for n in module.dimension_vector]


def radical_table(marks):
    entries = {}
    for i, source in enumerate(marks):
        for j, target in enumerate(marks):
            if i == j:
                algebra = source.endomorphism_algebra()
                entries[i, j] = [
                    source.endomorphism_from_matrix(m)
                    for m in algebra.radical_basis_matrices
                ]
                assert len(entries[i, j]) + 1 == source.hom_dimension_to(source)
            else:
                assert not source.isomorphic_to(target)
                entries[i, j] = list(source.hom_basis_to(target))
    return entries


def approximation(target, marks, radical):
    hom = [m.hom_basis_with_coefficients_to(target) for m in marks]
    maps = []
    data = []
    for i, source in enumerate(marks):
        h = int(hom[i].dimension)
        multiplicity = 0
        radical_rank = 0
        if h:
            factors = list(source.hom_factoring_through_projectives_to(target))
            for j in range(len(marks)):
                factors.extend(
                    a.compose(f) for a in radical[i, j] for f in hom[j].basis
                )
            rows = [[fmpq(str(c)) for c in hom[i].coefficients(f)] for f in factors]
            rows.extend([int(s == j) for s in range(h)] for j in range(h))
            reduced, rank = fmpq_mat(rows).transpose().rref()
            pivots = [
                next(j for j in range(reduced.ncols()) if reduced[r, j])
                for r in range(rank)
            ]
            radical_rank = sum(j < len(factors) for j in pivots)
            chosen = [
                hom[i].basis[j - len(factors)] for j in pivots if j >= len(factors)
            ]
            multiplicity = len(chosen)
            assert multiplicity + radical_rank == h
            maps.extend(chosen)
        data.append([h, radical_rank, multiplicity])
    if maps:
        first = column_sum(maps)
        quotient = first.cokernel_projection()
        residual = quotient.range
        if sum(dims(residual)):
            lift = quotient.lift_from_projective(residual.projective_cover())
            assert lift is not None
            maps.append(lift)
    else:
        residual = target
        maps.append(target.projective_cover())
    projective_counts = dims(residual.top()) if sum(dims(residual)) else [0, 0, 0]
    cover = column_sum(maps)
    assert cover.is_surjective
    kernel = cover.kernel()
    assert dims(cover.source) == [a + b for a, b in zip(dims(target), dims(kernel))]
    return kernel, {
        "target": dims(target),
        "hom_radical_multiplicity": data,
        "projective_multiplicities": projective_counts,
        "source": dims(cover.source),
        "kernel": dims(kernel),
    }


def line_curve(host, groups, period, sheet, twist, axes):
    # Degree d has basis s^(d-k) t^k with 0<=k<=d; the arrows multiply by s or t.
    sizes = [max(0, twist - 1 + i) for i in range(3)]
    maps = []
    for i in range(2):
        if not sizes[i]:
            continue
        for a in groups[3 * sheet + i]:
            c0, c1 = axes[a.indices[0]]
            rows = [
                [
                    c0 * int(row == col) + c1 * int(row + 1 == col)
                    for col in range(sizes[i + 1])
                ]
                for row in range(sizes[i])
            ]
            maps.append((a.name, rows))
    return host.module_from_integer_matrices(
        [n * int(s == sheet) for s in range(period) for n in sizes], maps
    )


POINTS = [
    "S",
    "E1",
    "U1",
    "E2",
    "U2",
    "E3",
    "U3",
    "T0",
    "Tinf",
    "T2",
    "T3",
    "T1",
    "TN",
    "J0",
    "J1",
]

AXES = [((1, 0), (1, 0), (0, 1)), ((1, 0), (0, 1), (1, 0))] + [
    ((1, 0), (-k, k + 1), (0, 1)) for k in range(1, 6)
]

LINES = ["L" + str(s) + str(t) for s in range(len(AXES)) for t in (1, 2)]

NAMES = ["P0", "P1", "P2"] + POINTS + LINES


def point(A, gr, n, s, name):
    if name == "S":
        top, soc = 1, 0
    elif name[0] in "EU":
        q = int(name[1:])
        top, soc = (q + 1, q) if name[0] == "E" else (q, q + 1)
    else:
        top = soc = 2 if name[0] == "J" else 1
    d = top + soc
    mats = [[[int(i == j) for j in range(d)] for i in range(d)] for _ in range(3)]
    for i, j in itertools.product(range(top), range(soc)):
        if name[0] == "E":
            x, y = int(i == j), int(i == j + 1)
        elif name[0] == "U":
            x, y = int(i == j), int(i + 1 == j)
        elif name[0] == "J":
            x, y = int(i == j), int(i + 1 == j) + int(name[1:]) * int(i == j)
        else:
            x, y = {
                "T0": (0, 1),
                "Tinf": (1, 0),
                "T1": (1, 1),
                "TN": (-1, 1),
                "T2": (2, 1),
                "T3": (3, 1),
            }[name]
        mats[1][i][top + j] = x
        mats[2][i][top + j] = y
    return A.module_from_integer_matrices(
        [d * int(k == s) for k in range(n) for _ in range(3)],
        [(a.name, mats[a.indices[0]]) for g in gr[3 * s : 3 * s + 2] for a in g],
    )


@lru_cache(None)
def base(n):
    A, gr = algebra(n)
    return A, gr, A.indecomposable_projectives()


@lru_cache(None)
def mod(n, s, name):
    A, gr, P = base(n)
    if name[0] == "P":
        return P[3 * s + int(name[1:])]
    if name[0] == "L":
        return line_curve(A, gr, n, s, int(name[-1]), AXES[int(name[1])])
    return point(A, gr, n, s, name)


def orbit(t):
    A, gr, _ = base(1)
    coords = (1, 2**t, 3**t) if t >= 0 else (6 ** (-t), 3 ** (-t), 2 ** (-t))
    return A.module_from_integer_matrices(
        [1] * 3, [(a.name, [[coords[a.indices[0]]]]) for g in gr[:2] for a in g]
    )


def mult(Z, X):
    if any(z > x for z, x in zip(dims(Z), dims(X))):
        return 0
    aa = Z.hom_basis_to(X)
    if not aa:
        return 0
    bb = X.hom_basis_to(Z)
    if not bb:
        return 0
    v = next(i for i, z in enumerate(dims(Z)) if z)
    A = fmpq_mat(
        [[fmpq(str(c)) for row in f.vertex_matrices[v] for c in row] for f in aa]
    )
    B = fmpq_mat(
        [[fmpq(str(c)) for row in zip(*g.vertex_matrices[v]) for c in row] for g in bb]
    )
    return (A * B.transpose()).rank()


DIRECTIONS = {
    "T0": (0, 1),
    "Tinf": (1, 0),
    "T2": (2, 1),
    "T3": (3, 1),
    "T1": (1, 1),
    "TN": (-1, 1),
}
REGULAR_DIRECTION = {**{k: k for k in DIRECTIONS}, "J0": "Tinf", "J1": "T1"}


def generic_kernel(label):
    if label == "S" or label.startswith("T"):
        return 1
    if label.startswith("J"):
        return 2
    return 1 + int(label[1:])


def input_tables():
    host, gr, projectives = base(1)
    pts = [point(host, gr, 1, 0, n) for n in POINTS]
    for i, a in enumerate(pts):
        assert len(
            a.endomorphism_algebra().radical_basis_matrices
        ) + 1 == a.hom_dimension_to(a)
        assert all(not a.isomorphic_to(b) for b in pts[:i])
    axes = {
        name: ((1, 0), (1 - u, u), (1 - v, v))
        for name, (u, v) in {**DIRECTIONS, "generic": (11, 1)}.items()
    }

    def modules(period, sheet):
        a, g, p = base(period)
        return (
            list(p[3 * sheet : 3 * sheet + 3])
            + [point(a, g, period, sheet, n) for n in POINTS]
            + [
                line_curve(a, g, period, sheet, t, ls)
                for ls in axes.values()
                for t in (1, 2)
            ]
        )

    one = modules(1, 0)
    source = modules(5, 0)
    sheets = [modules(5, (-d) % 5) for d in (-1, 0, 1)]
    graded = [
        [[int(x.hom_dimension_to(sh[j])) for sh in sheets] for j in range(len(one))]
        for x in source
    ]
    ordinary = [[int(x.hom_dimension_to(y)) for y in one] for x in one]
    assert [[sum(x) for x in row] for row in graded] == ordinary
    names = ["P0", "P1", "P2"] + POINTS + [f"{s}.{t}" for s in axes for t in (1, 2)]

    def val(a, b):
        return ordinary[names.index(a)][names.index(b)]

    for s in axes:
        for p in POINTS:
            expect = generic_kernel(p) + int(REGULAR_DIRECTION.get(p) == s)
            assert [val(s + "." + str(t), p) for t in (1, 2)] == [expect, expect]
            assert all(val(p, s + "." + str(t)) == 0 for t in (1, 2))
        for t in (1, 2):
            n = s + "." + str(t)
            std = "generic." + str(t)
            assert all(
                val(q, n) == val(q, std) and val(n, q) == val(std, q) for q in names[:3]
            )
            for u in (1, 2):
                assert val(n, s + "." + str(u)) == val(std, "generic." + str(u))
                assert all(val(n, r + "." + str(u)) == 0 for r in axes if r != s)
    return names, ordinary, graded


def reduce_square(A, point_basis, rank):
    n = point_basis.nrows()
    sz = A.nrows()
    B = fmpq_mat([[int(i == j) for j in range(sz)] for i in range(sz)])
    for i, j in itertools.product(range(n), repeat=2):
        B[3 + i, 3 + j] = point_basis[i, j]
    transformed = B * A * B.transpose()
    ids = [j for j in range(sz) if not 3 + rank <= j < 3 + n]
    return fmpq_mat([[transformed[i, j] for j in ids] for i in ids])


def lattice_certificate():
    names, ordinary_table, graded = input_tables()
    ni = {a: i for i, a in enumerate(names)}

    def val(a, b):
        return ordinary_table[ni[a]][ni[b]]

    nonsingular = []
    singular = []
    singular_count = 0
    different_nulls = 0
    checked_radical_lengths = 0
    for n in range(1, len(POINTS) + 1):
        for pts in combinations(POINTS, n):
            G = fmpq_mat([[val(a, b) for b in pts] for a in pts])
            d = fmpq_mat([[val("P0", p)] for p in pts])
            B = None
            if G.det():
                a = G.inv() * d
            else:
                singular_count += 1
                R, r = G.rref()
                if R != G.transpose().rref()[0]:
                    different_nulls += 1
                    continue
                _, T = fmpz_mat([[val(a, b) for b in pts] for a in pts]).hnf(
                    transform=True
                )
                B = fmpq_mat(T)
                gt = B * G * B.transpose()
                dt = B * d
                assert all(dt[i, 0] == 0 for i in range(r, n))
                checked_radical_lengths += 1
                gr = fmpq_mat([[gt[i, j] for j in range(r)] for i in range(r)])
                ar = gr.inv() * fmpq_mat([[dt[i, 0]] for i in range(r)])
                a = B.transpose() * fmpq_mat(
                    [[ar[i, 0] if i < r else 0] for i in range(n)]
                )
            eff = (d.transpose() * a)[0, 0]
            disc = 1 + 8 * eff
            if disc < 0 or disc.denominator != 1:
                continue
            m = (isqrt(int(disc)) + 1) // 2
            if m * (m - 1) // 2 != eff:
                continue
            gen = fmpq_mat([[generic_kernel(p)] for p in pts])
            res = d + G.transpose() * a - m * gen
            incidents = {}
            ok = True
            for i, p in enumerate(pts):
                x = res[i, 0]
                s = REGULAR_DIRECTION.get(p)
                if s is None:
                    if x:
                        ok = False
                        break
                elif x not in (0, 1) or (s in incidents and incidents[s] != int(x)):
                    ok = False
                    break
                else:
                    incidents[s] = int(x)
            if not ok or sum(incidents.values()) > m:
                continue
            branches = [
                gen + fmpq_mat([[int(REGULAR_DIRECTION.get(p) == s)] for p in pts])
                for s, mark in incidents.items()
                if mark
            ]
            branches.extend([gen] * (m - len(branches)))
            if any((w.transpose() * a)[0, 0] != m - 1 for w in branches):
                continue
            if B is not None and any(
                any((B * w)[i, 0] for i in range(r, n)) for w in branches
            ):
                continue
            # Ordinary source rows from the computed input blocks. All branch
            # pairs have the same old and self blocks, including nonincident directions.
            basis = names[:3] + list(pts)
            size = len(basis) + 2 * m
            A = fmpq_mat(size, size)
            for i, u in enumerate(basis):
                for j, v in enumerate(basis):
                    A[i, j] = val(u, v)
            for branch_index, w in enumerate(branches):
                start = len(basis) + 2 * branch_index
                for j in range(2):
                    tag = "generic." + str(j + 1)
                    for i in range(3):
                        A[i, start + j] = val(basis[i], tag)
                        A[start + j, i] = val(tag, basis[i])
                    for i in range(n):
                        A[start + j, 3 + i] = w[i, 0]
                    for t in range(2):
                        A[start + j, start + t] = val(tag, "generic." + str(t + 1))
            if B is not None:
                A = reduce_square(A, B, r)
            if any(x.denominator != 1 for x in (A.transpose() * A.inv()).entries()):
                continue
            (singular if B is not None else nonsingular).append(
                [list(pts), m, incidents]
            )
    pattern = nonsingular + singular
    prefix = ["T0", "Tinf", "T2", "T3", "other4", "other5", "other6"]
    fixed = [
        (p, m)
        for p, m, flags in pattern
        if m <= 7 and all(int(k in prefix[:m]) == v for k, v in flags.items())
    ]
    counts = {
        str(k): sum(m == k for _, m, _ in pattern)
        for k in sorted(set(m for _, m, _ in pattern))
    }
    assert (
        len(nonsingular),
        len(singular),
        different_nulls,
        checked_radical_lengths,
    ) == (367, 40, 140, 120)
    assert (len(fixed), counts) == (57, {"2": 1, "3": 400, "4": 6})
    return {
        "summary": "407 exact incidence patterns, including 40 with singular point Cartan. The fixed seven-branch pencil gives 57.",
        "field": "Q",
        "labels": names,
        "return_degrees": [-1, 0, 1],
        "graded_hom": graded,
        "point_pool": POINTS,
        "rational_directions": {k: list(v) for k, v in DIRECTIONS.items()},
        "singular_point_subsets": singular_count,
        "unequal_radicals": different_nulls,
        "length_annihilates_common_radical": checked_radical_lengths,
        "matched_branch_counts": counts,
        "nonsingular_matches": nonsingular,
        "singular_matches": singular,
        "fixed_prefix_matches": [[p, m] for p, m in fixed],
    }


def quiver(gs):
    R = radical_table(gs)
    n = len(gs)
    edges = {}
    for i, j in itertools.product(range(n), repeat=2):
        if not R[i, j]:
            edges[i, j] = []
            continue
        H = gs[i].hom_basis_with_coefficients_to(gs[j])
        sq = [a.compose(b) for k in range(n) for a in R[i, k] for b in R[k, j]]
        re = fmpq_mat(
            [[fmpq(str(c)) for c in H.coefficients(f)] for f in sq + R[i, j]]
        ).transpose()
        rr, rk = re.rref()
        inds = [next(j for j in range(rr.ncols()) if rr[i, j]) for i in range(rk)]
        edges[i, j] = [R[i, j][p - len(sq)] for p in inds if p >= len(sq)]
    return edges


def left_simple_data(marks):
    """Represent the first four terms of each left simple projective resolution."""
    projectives = list(marks[0].right_acting_algebra.indecomposable_projectives())
    all_marks = marks + projectives
    arrows = quiver(all_marks)
    dual_marks = [z.dual() for z in marks]
    radical = radical_table(dual_marks)
    # The dual host's projectives become original-host injectives in its own native order.
    dual_projectives = [
        z.dual()
        for z in dual_marks[0].right_acting_algebra.indecomposable_projectives()
    ]

    def term(z):
        if not sum(dims(z)):
            return None, z
        k, rec = approximation(z, dual_marks, radical)
        counts = [h[2] for h in rec["hom_radical_multiplicity"]] + rec[
            "projective_multiplicities"
        ]
        factors = [
            (q, M) for q, M in zip(counts, marks + dual_projectives, strict=True) if q
        ]
        return (z.dual(), factors, k.dual()), k

    out = []
    for i in range(len(all_marks)):
        generators = [f for j in range(len(all_marks)) for f in arrows[i, j]]
        if not generators:
            out.append((None, None))
            continue
        Q = column_sum([f.dual() for f in generators]).kernel()
        first, Y = term(Q)
        second, _ = term(Y)
        out.append((first, second))
    return out


def case_certificate(arg):
    pts, m, side = arg
    labels = pts + LINES[: 2 * m]
    modules = [mod(1, 0, n) for n in labels]
    if side:
        modules = [z.dual() for z in modules]
    rad = radical_table(modules)
    testdata = None
    pds = []
    betti = []
    for mark in modules:
        x = mark.d_tr()
        if x.is_projective or any(
            dims(x) == dims(y) and x.isomorphic_to(y) for y in modules
        ):
            pds.append(2)
            betti.append(None)
            continue
        x, rec = approximation(x, modules, rad)
        if not sum(dims(x)):
            pds.append(2)
            betti.append(None)
            continue
        if testdata is None:
            testdata = left_simple_data(modules)

        def dim(z):
            return int(z.hom_dimension_to(x))

        def defect(z):
            if z is None:
                return 0
            a, f, b = z
            return dim(a) - sum(q * dim(y) for q, y in f) + dim(b)

        rows = [[defect(a), defect(b)] for a, b in testdata]
        assert all(first >= 0 and second == 0 for first, second in rows)
        pds.append(3 + int(any(first for first, _ in rows)))
        betti.append([dims(x), [first for first, _ in rows]])
    assert max(pds) == 4
    return {
        "point_labels": pts,
        "branches": m,
        "opposite": bool(side),
        "proper_labels": labels,
        "proper_injective_pd": pds,
        "third_target_and_first_betti": betti,
    }


P = (1, 1, 1)
Q = ((1, 2, 3), (5, 5, 8), (7, 4, 7))

P = (1, 1, 1)
Q = ((1, 2, 3), (5, 5, 8), (7, 4, 7))

BRANCHES = [
    ((1, 0), (1, 0), (0, 1)),
    ((1, 0), (0, 1), (1, 0)),
    ((1, 0), (0, 1), (-1, 2)),
    ((5, 0), (0, 5), (1, 7)),
]


def node(A, gr, n, s, xyz):
    return A.module_from_integer_matrices(
        [int(s == i) for i in range(n) for _ in range(3)],
        [(a.name, [[xyz[a.indices[0]]]]) for g in gr[3 * s : 3 * s + 2] for a in g],
    )


@lru_cache(None)
def transverse_family(side, kind):
    A, gr, P = base(1)
    pts = ["U1", "T0", "Tinf"] if kind == "U" else ["T0", "Tinf", "TC"]
    if kind == "UC":
        pts = ["U1", "T0", "TC"]
    if kind == "SC":
        pts = ["S", "E2", "T1"]
    labels = pts + ["C", "A", "B"] + LINES[:8]
    b = []
    for z in pts:
        if z == "TC":
            mats = [[[1, 0], [0, 1]], [[1, 1], [0, 1]], [[1, 2], [0, 1]]]
            b.append(
                A.module_from_integer_matrices(
                    [2, 2, 2],
                    [(ar.name, mats[ar.indices[0]]) for g in gr[:2] for ar in g],
                )
            )
        else:
            b.append(mod(1, 0, z))
    b.extend(node(A, gr, 1, 0, q) for q in Q)
    b.extend(line_curve(A, gr, 1, 0, t, axes) for axes in BRANCHES for t in (1, 2))
    return labels, ([z.dual() for z in b] if side else b)


def transverse_certificate():
    records = []
    for side, label, t, exponent, bound in [(0, "L21", 2, -1, 8), (1, "T0", -1, -2, 4)]:
        names, marks = transverse_family(side, "U")
        R = radical_table(marks)
        X = marks[names.index(label)].d_tr()
        target = orbit(t)
        if side:
            target = target.dual()
        target = target.dual().nth_syzygy(-exponent).dual()
        steps = []
        for degree in range(2, bound):
            X, step = approximation(X, marks, R)
            steps.append(step)
        multiplicity = mult(target, X)
        assert multiplicity == 1
        records.append(
            {
                "opposite": bool(side),
                "primitive": label,
                "point_orbit_exponent": t,
                "syzygy_exponent": exponent,
                "degree": bound,
                "target_dimension": dims(X),
                "summand_dimension": dims(target),
                "multiplicity": multiplicity,
                "approximation_steps": steps,
            }
        )
    names, marks = transverse_family(0, "U")
    projectives = list(base(1)[2])
    allmods = projectives + marks
    ordinary = [[int(a.hom_dimension_to(b)) for b in allmods] for a in allmods]
    return {
        "summary": "Both regular dimensions infinite: escaping summands at degrees 8 and 4.",
        "field": "Q",
        "labels": ["P0", "P1", "P2"] + names,
        "dimension": sum(map(sum, ordinary)),
        "ordinary_cartan": ordinary,
        "records": records,
    }


def escaping_cases():
    cases = [(["S", "E2", t], 4, "S", 5) for t in ("T1", "TN")]
    cases.extend(
        [
            (["U1", a, b], 3, a, 4)
            for a, b in itertools.combinations(("T0", "Tinf", "T2"), 2)
        ]
    )
    cases.append((["T0", "Tinf", "T2"], 3, "T0", 4))
    return cases


def escape_certificate():
    cases = escaping_cases()
    records = []
    for pts, m, idx, bound in cases:
        labels = pts + LINES[: 2 * m]
        for side in (0, 1):
            b = [mod(1, 0, n) for n in labels]
            if side:
                b = [z.dual() for z in b]
            X = b[labels.index(idx)].d_tr()
            r = radical_table(b)
            steps = []
            for j in range(2, bound):
                X, step = approximation(X, b, r)
                steps.append(step)
            t = -1 if side else 1
            p = orbit(t)
            p = p.dual() if side else p
            Z = p.dual().nth_syzygy(2).dual()
            hits = mult(Z, X)
            assert hits >= 1
            records.append(
                {
                    "point_labels": pts,
                    "number_of_branches": m,
                    "opposite": bool(side),
                    "primitive": idx,
                    "degree": bound,
                    "target_dimension": dims(X),
                    "orbit": t,
                    "syzygy_exponent": -2,
                    "multiplicity": hits,
                    "steps": steps,
                }
            )
    return {
        "summary": "A moving point escapes on each side of six nonstandard pencil algebras.",
        "records": records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    for name in ("lattice", "finite", "escape", "transverse"):
        command = sub.add_parser(name)
        files = command.add_mutually_exclusive_group(required=True)
        files.add_argument("--output", type=Path)
        files.add_argument("--verify", type=Path)
        if name == "finite":
            command.add_argument("--jobs", type=int, default=4)
            command.add_argument(
                "--only", type=int, help="Test one one-based configuration index."
            )
    args = parser.parse_args()
    if args.action == "lattice":
        result = lattice_certificate()
    elif args.action == "escape":
        result = escape_certificate()
    elif args.action == "transverse":
        result = transverse_certificate()
    else:
        # Regenerate the fixed graded-lattice survivors, then remove the six
        # escaping configurations. No other output file is needed as an input.
        lattice = lattice_certificate()
        excluded = {tuple(p) for p, m, mark, degree in escaping_cases()}
        cases = [
            (p, m)
            for p, m in lattice["fixed_prefix_matches"]
            if tuple(p) not in excluded
        ]
        assert len(cases) == 51
        if args.only is not None:
            cases = [cases[args.only - 1]]
        work = [(pts, m, side) for pts, m in cases for side in (0, 1)]
        with ProcessPoolExecutor(max_workers=args.jobs) as pool:
            records = list(pool.map(case_certificate, work))
        result = {
            "summary": f"{len(cases)} fixed-pencil configurations have both regular dimensions four.",
            "field": "Q",
            "old_injective_pd": [0, 0, 0],
            "second_betti_vanish_for_all_records": True,
            "records": records,
        }
    if args.output:
        args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    elif result != json.loads(args.verify.read_text()):
        raise ValueError("Certificate differs from replay")
    print(result["summary"])


if __name__ == "__main__":
    main()
