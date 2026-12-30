import argparse
import json
from importlib.metadata import version
import sympy as sp
from pathlib import Path
from itertools import product
from fractions import Fraction
from flint import fmpq_mat
import qpa


def truncate(m, h, record, full=False):
    q = qpa.Quiver(["p"], [("p", "p", "x"), ("p", "p", "y")])
    field = qpa.Field.rational()
    P = qpa.PathAlgebra(field, q)
    x, y = [P.generator(z) for z in ["x", "y"]]
    A = P.quotient(
        [x * y - y * x] + [P.element(q.path(list(w))) for w in product("xy", repeat=h)]
    )
    gens = A.indecomposable_projectives()[0]
    c = record["W_dimensions"][-1]
    d = record["W_dimensions"][-2]
    # Each row is affine-linear over the local ring; eliminate scalar units by Schur complement before encoding.
    mats = [
        fmpq_mat([[str(a) for a in r] for r in rows])
        for rows in record["W_arrows"][3:6]
    ]
    const = fmpq_mat((mats[1] - mats[0]).tolist() + (mats[2] - mats[0]).tolist())
    zeros = fmpq_mat(d, c)
    linx = fmpq_mat((-mats[0]).tolist() + zeros.tolist())
    liny = fmpq_mat(zeros.tolist() + (-mats[0]).tolist())
    # Constant changes of source and target put the constant matrix in pivot normal form.
    _, rank = const.rref()
    rows = const.transpose().rref()[0]
    ii = [next(j for j in range(rows.ncols()) if rows[i, j]) for i in range(rank)]
    cols = const.rref()[0]
    jj = [next(j for j in range(cols.ncols()) if cols[i, j]) for i in range(rank)]

    def submat(Z, ix, jx):
        return fmpq_mat([[Z[i, j] for j in jx] for i in ix])

    ii = ii + [j for j in range(2 * d) if j not in ii]
    jj = jj + [j for j in range(c) if j not in jj]
    # Tensors over each local variable, computed coefficientwise; unit block has geometric series inverse.
    coeff = {
        (0, 0): submat(const, ii, jj),
        (1, 0): submat(linx, ii, jj),
        (0, 1): submat(liny, ii, jj),
    }
    lo, ro = list(range(rank)), list(range(rank, c))
    bot = list(range(rank, 2 * d))
    inv0 = submat(coeff[0, 0], lo, lo).inv()
    coeffs = [(i, n - i) for n in range(h) for i in range(n + 1)]

    def prod(A, B):
        acc = {}
        for (i, j), u in A.items():
            for (k, second), v in B.items():
                if i + j + k + second >= h:
                    continue
                key = (i + k, j + second)
                w = u * v
                acc[key] = w if key not in acc else acc[key] + w
        return acc

    def bl(rows, cols):
        return {k: submat(a, rows, cols) for k, a in coeff.items()}

    top = bl(lo, lo)
    keys = [(1, 0), (0, 1)]
    inv = {(0, 0): inv0}
    for i, j in coeffs[1:]:
        s = fmpq_mat(rank, rank)
        for k, second in keys:
            if i >= k and j >= second:
                s += top[k, second] * inv[i - k, j - second]
        inv[i, j] = -inv0 * s
    corr = prod(prod(bl(bot, lo), inv), bl(lo, ro))
    last = bl(bot, ro)
    entries = {
        k: last.get(k, fmpq_mat(len(bot), len(ro)))
        - corr.get(k, fmpq_mat(len(bot), len(ro)))
        for k in coeffs
    }
    free = gens.direct_sum([gens] * len(ro))
    base = free.minimal_generating_set()
    xs = A.path(q.path(["x"]))
    ys = A.path(q.path(["y"]))
    mon = {(0, 0): base}
    for i, j in coeffs[1:]:
        a = (i - 1, j) if i else (i, j - 1)
        mon[i, j] = [e.act_by(xs if i else ys) for e in mon[a]]
    rel = []
    for row in range(len(bot)):
        r = base[0].scale_left(field.element(0))
        for k, mat in entries.items():
            for col in range(len(ro)):
                term = mat[row, col]
                if term:
                    r += mon[k][col].scale_left(
                        field.element(int(term.numerator))
                        / field.element(int(term.denominator))
                    )
        rel.append(r)
    Wlocal = free.subrepresentation_inclusion(rel).cokernel()
    branches = []
    for a, b in [(0, 1), (1, 0)] + [(i + 1, 1) for i in range(1, m - 1)]:
        J = [[int(j == i + 1) for j in range(h)] for i in range(h)]
        branches.append(
            A.module_from_integer_matrices(
                [h],
                [
                    ("x", [[a * e for e in r] for r in J]),
                    ("y", [[b * e for e in r] for r in J]),
                ],
            )
        )
    reg = A.indecomposable_projectives()[0]
    simple = A.module_from_integer_matrices([1], [])
    expected = reg.direct_sum([reg] + branches + [simple] * (m - 3))
    if full:
        residual = normalization_residual(A, m, h)
        expected = reg.direct_sum([residual] + branches)
    assert Wlocal.dimension_vector == expected.dimension_vector
    assert Wlocal.isomorphic_to(expected)
    return Wlocal.dimension_vector[0]


def normalization_residual(A, m, h):
    dirs = [(0, 1), (1, 0)] + [(i + 1, 1) for i in range(1, m - 1)]
    dirs = [(Fraction(a, a + b), Fraction(b, a + b)) for a, b in dirs]

    # In degree d use the ordinary curve coordinate sections, adjoining all
    # degree-two branch values in the four-line case.
    def vec(p, q):
        return [a**p * b**q for a, b in dirs]

    def ind(rows):
        if not rows:
            return []
        a = fmpq_mat([[str(q) for q in r] for r in rows])
        mat, n = a.transpose().rref()
        return [
            rows[next(j for j in range(mat.ncols()) if mat[i, j])] for i in range(n)
        ]

    def Rdegree(k):
        if m == 4 and k >= 2:
            return [[Fraction(int(i == j)) for j in range(m)] for i in range(m)]
        return ind([vec(i, k - i) for i in range(k + 1)])

    levels = []
    lower = []
    for d in range(h + 2):
        V = Rdegree(d)
        rels = []
        if d >= h:
            rels = ind(
                [
                    [c * b for c, b in zip(vec(i, h - i), v)]
                    for i in range(h + 1)
                    for v in Rdegree(d - h)
                ]
            )
        basis = ind(rels + V)
        levels.append(basis[len(rels) :])
        lower.append(rels)
    sizes = list(map(len, levels))
    total = sum(sizes)
    xy = []
    for j in range(2):
        arr = [[Fraction(0) for _ in range(total)] for _ in range(total)]
        for d in range(len(levels) - 1):
            if not levels[d] or not levels[d + 1]:
                continue
            B = fmpq_mat([[str(a) for a in v] for v in lower[d + 1] + levels[d + 1]])
            piv = B.rref()[0]
            ix = [next(c for c in range(m) if piv[i, c]) for i in range(B.nrows())]
            inv = fmpq_mat([[B[i, c] for c in ix] for i in range(B.nrows())]).inv()
            for ii, v in enumerate(levels[d]):
                vec1 = fmpq_mat([[str(v[c] * dirs[c][j]) for c in ix]]) * inv
                for jj in range(sizes[d + 1]):
                    arr[sum(sizes[:d]) + ii][sum(sizes[: d + 1]) + jj] = Fraction(
                        str(vec1[0, len(lower[d + 1]) + jj])
                    )
        xy.append(arr)
    return A.module_from_matrices([total], list(zip("xy", xy)))


def ordinary_presentation(record, m):
    a = [sp.Matrix(t) for t in record["W_arrows"]]
    x, y = sp.symbols("x y")
    relations = (a[4] - (1 + x) * a[3]).col_join(a[5] - (1 + y) * a[3])
    syzygies = (a[2] - (1 + y) * a[0]).row_join((1 + x) * a[0] - a[1])
    assert (syzygies * relations).applyfunc(sp.expand) == sp.zeros(
        syzygies.rows, relations.cols
    )
    piv = syzygies.subs({x: 0, y: 0}).rref()[1]
    assert len(piv) == syzygies.rows
    minor = syzygies[:, piv].det()
    assert minor.subs({x: 0, y: 0}) != 0
    rows = [i for i in range(relations.rows) if i not in piv]
    square = relations[rows, :]
    directions = [(0, 1), (1, 0)] + [(i + 1, 1) for i in range(1, m - 1)]
    curve = sp.prod(v * x - u * y for u, v in directions)
    determinant = sp.factor(square.det(method="domain-ge"))
    ratio = sp.cancel(determinant / (curve**2 * minor))
    assert ratio.is_Rational and ratio
    # A minor of size n−1 along a branch has degree at most n−1.
    # Evaluating at n distinct rational parameters certifies its identical vanishing.
    coeff = [
        fmpq_mat([[str(v) for v in r] for r in matrix.tolist()])
        for matrix in [square.subs({x: 0, y: 0}), square.diff(x), square.diff(y)]
    ]
    for u, v in directions:
        for t in range(1, square.rows + 1):
            assert (
                coeff[0] + u * t * coeff[1] + v * t * coeff[2]
            ).rank() == square.rows - 2
    return {
        "size": square.rows,
        "determinant": str(determinant),
        "eliminated_unit": str(sp.factor(minor)),
        "generic_branch_corank": 2,
    }


def run(records):
    results = {
        "field": "Q",
        "qpa-rust": version("qpa-rust"),
        "python-flint": version("python-flint"),
        "examples": {},
    }
    for m in (3, 4):
        record = records[str(m)]
        out = ordinary_presentation(record, m)
        out["Loewy_three_dimension"] = truncate(m, 3, record)
        out["conductor_reconstruction_jet"] = 2 * (m - 1)
        out["reconstruction_dimension"] = truncate(m, 2 * (m - 1), record, True)
        z = sp.Symbol("z")
        U = sp.Matrix(record["base_dims"]).T
        H = sp.Matrix(record["base_hom"])
        B = sp.Matrix([[1, 0, 0], [3, 1, 0], [6, 3, 1]])
        C = (B + z * B.T).row_join(U).col_join((z * U.T).row_join(H))
        star = C.subs(z, 1 / z).T
        inv = C.inv()
        X = (star * inv).applyfunc(sp.cancel)
        Y = (inv * star).applyfunc(sp.cancel)
        rx = X.applyfunc(lambda a: sp.cancel((1 + z) * a).subs(z, -1))
        ry = Y.applyfunc(lambda a: sp.cancel((1 + z) * a).subs(z, -1))
        labels = ["old0", "old1", "old2"] + record["base"]
        out["dimension"] = int(sum(C.subs(z, 1)))
        out["determinant_of_cartan"] = str(sp.factor(C.det(method="domain-ge")))
        out["pole_rows"] = {
            label: [int(t) for t in rx.row(i)[:3]]
            for i, label in enumerate(labels)
            if any(rx.row(i))
        }
        out["pole_columns"] = {
            label: [int(t) for t in ry.col(i)[:3]]
            for i, label in enumerate(labels)
            if any(ry.col(i))
        }
        assert out["pole_rows"] == {"W": [1, -2, 1]}
        assert out["pole_columns"] == {f"E{m - 2}": [-1, 2, -1]}
        results["examples"][str(m)] = out
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("certificates", nargs=2, type=Path)
    dest = parser.add_mutually_exclusive_group(required=True)
    dest.add_argument("--output", type=Path)
    dest.add_argument("--verify", type=Path)
    args = parser.parse_args()
    cases = [json.loads(p.read_text()) for p in args.certificates]
    records = {str(case["branches"]): case["stalk_input"] for case in cases}
    result = run(records)
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    elif result != json.loads(args.verify.read_text()):
        raise ValueError("The jet comparison or the Cartan residues differ.")
