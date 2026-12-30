"""Verify the degree-four disk Cartan of the moving point and its extension fibre."""

import argparse
from importlib.metadata import version
import json
from math import comb
from pathlib import Path

import sympy as sp


def cartan(t, z, with_bundles):
    B = sp.Matrix(
        [
            [
                sum(t**j * comb(target - i - j + 2, 2) for j in range(target - i + 1))
                if target >= i
                else 0
                for target in range(4)
            ]
            for i in range(4)
        ]
    )
    v = sp.ones(4, 1)
    tangent = 2 + 1 / t
    ext_two = 1 + 2 / t
    ext_two_dual = 1 + 2 * t
    points = sp.Matrix(
        [[1, tangent - 1], [ext_two_dual, 1 + ext_two_dual * (tangent - 1)]]
    )
    U = v.row_join((ext_two - 1) * v)
    H = points
    if with_bundles:
        U = B[:, :3].row_join(U)
        H = (
            B[:3, :3]
            .row_join(sp.ones(3, 1))
            .row_join((ext_two - 1) * sp.ones(3, 1))
            .col_join(sp.zeros(2, 3).row_join(points))
        )
    K = (B.inv() * U).applyfunc(sp.cancel)
    n = 16 + H.rows
    C = sp.zeros(n)
    for i in range(4):
        C[4 * i : 4 * i + 4, 4 * i : 4 * i + 4] = B
        j = (i - 1) % 4
        C[4 * i : 4 * i + 4, 4 * j : 4 * j + 4] = (z if i == 0 else 1) * B
    C[:4, 16:] = U
    C[16:, 12:16] = z * K.subs(t, 1 / t).T * B
    C[16:, 16:] = H
    return C


def disk_corrections(factors):
    """Actual summand minus its virtual degree-zero stalk."""
    sums = [sp.zeros(4, 1) for _ in range(4)]
    point = sp.Matrix([-1, 3, -3, 1])
    chi = sum(v * (-1) ** j for v, j in factors)
    previous = sp.zeros(4, 1)
    for i in range(-5, 1):
        term = sp.zeros(4, 1)
        for mult, j in factors:
            if -3 <= i + j <= 0:
                term[3 + i + j] = term[3 + i + j] + mult * comb(3, -i - j)
        previous = term - previous - (chi * point if i == 0 else sp.zeros(4, 1))
        sums[i % 4] += previous
    assert previous == sp.zeros(4, 1)
    return list(sp.Matrix.vstack(*sums))


def verify():
    t, z = sp.symbols("t z")
    results = {"sympy": version("sympy"), "field": "Q"}
    for with_bundles in (False, True):
        equiv = cartan(t, z, with_bundles)
        C = equiv.subs(t, 1)
        Cs = C.subs(z, 1 / z).T
        inv = C.inv()
        X = (Cs * inv).applyfunc(sp.cancel)
        Y = (inv * Cs).applyfunc(sp.cancel)
        row = [int(sp.cancel((z - 1) * X[i, 0]).subs(z, 1)) for i in range(16, C.rows)]
        col = [int(sp.cancel((z - 1) * Y[0, i]).subs(z, 1)) for i in range(16, C.rows)]
        data = {
            "determinant": str(sp.factor(C.det(method="domain-ge"))),
            "old_0_row_residues": row,
            "old_0_column_residues": col,
        }
        if not with_bundles:
            assert row == [-1, -3]
            assert col[0] == 0 and abs(col[1]) == 1
            P = sp.eye(18)
            P[16, :16] = sp.Matrix([disk_corrections([(1, 0)])])
            P[17, :16] = sp.Matrix([disk_corrections([(3, 0), (1, 1)])])
            ordinary = P * C.subs(z, 1) * P.T
            data["host_dimension"] = int(sum(ordinary[:16, :16]))
            data["endomorphism_algebra_dimension"] = int(sum(ordinary))
            data["new_Hom_block"] = [
                [int(v) for v in r] for r in ordinary[16:, 16:].tolist()
            ]
            assert (
                data["host_dimension"] == 448
                and data["endomorphism_algebra_dimension"] == 1581
            )
            assert data["new_Hom_block"] == [[1, 22], [23, 127]]
        else:
            assert data["determinant"] == "1"
            for x in list(X) + list(Y):
                num, den = sp.fraction(x)
                assert sp.Poly(num, z).domain == sp.ZZ and den in (1, z)
            actual = equiv.subs({t: 3, z: 2})
            reciprocal = equiv.subs({t: sp.Rational(1, 3), z: sp.Rational(1, 2)}).T
            det = actual.det()
            det_star = reciprocal.det()
            assert det == sp.Rational(7, 3) and det_star == 0
            data["commuting_torus_at_3_return_at_2"] = [str(det), str(det_star)]
        results["three_ambient_bundles" if with_bundles else "two_point_marks"] = data
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--output", type=Path)
    action.add_argument("--verify", type=Path)
    args = parser.parse_args()
    text = json.dumps(verify(), indent=2) + "\n"
    if args.verify:
        if json.loads(args.verify.read_text()) != json.loads(text):
            raise SystemExit(
                "Threefold point certificate differs from the computed result."
            )
        print("Threefold point certificate verified.")
    elif args.output:
        args.output.write_text(text)
    else:
        print(text, end="")
