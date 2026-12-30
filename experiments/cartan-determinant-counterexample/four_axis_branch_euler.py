"""Read the integral certificate and compute Euler restrictions for all smooth branch choices."""

import json
import sys
from itertools import combinations
from pathlib import Path

from sympy import Matrix, Poly, eye, symbols, zeros


def primary_spaces(hom, variable):
    asymmetry = hom.inv() * hom.T
    polynomial = Poly(asymmetry.charpoly(variable).as_expr(), variable)
    factors = polynomial.factor_list()[1]
    output = []
    bases = []
    for factor, exponent in factors:
        value = zeros(hom.rows)
        for c in factor.all_coeffs():
            value = value * asymmetry + c * eye(hom.rows)
        basis = Matrix.hstack(*((value**exponent).nullspace()))
        restricted = basis.T * hom * basis
        for other in bases:
            assert (other.T * hom * basis).is_zero_matrix
            assert (basis.T * hom * other).is_zero_matrix
        determinant = restricted.det(method="domain-ge")
        assert determinant > 0
        record = {
            "factor": [int(a) for a in factor.all_coeffs()],
            "multiplicity": exponent,
            "rank": basis.cols,
            "gram_determinant": str(determinant),
        }
        if exponent > 1:
            assert factor.as_expr() == variable - 1 and (
                asymmetry - eye(hom.rows)
            ) * basis == zeros(hom.rows, basis.cols)
            assert restricted.is_symmetric() and restricted.is_positive_definite
            record["gram_matrix"] = [
                [str(v) for v in row] for row in restricted.tolist()
            ]
        bases.append(basis)
        output.append(record)
    assert sum(b.cols for b in bases) == hom.rows
    return output


def main():
    data = json.loads(Path(sys.argv[1]).read_text())
    names = data["hom_order"]
    assert names[-4:] == ["Y", "gY", "W", "gW"]  # W = W2, gW = W1.
    h = Matrix(data["hom_dimensions"])
    old = list(range(14))
    z = symbols("z")
    cases = []
    for size in range(5):
        for added in combinations(range(14, 18), size):
            indices = old + list(added)
            corner = h.extract(indices, indices)
            ordinary = int(corner.det(method="domain-ge"))
            covered = bool(set(added) & {14, 16}) and bool(set(added) & {15, 17})
            assert ordinary == (1 if covered or not added else -1)
            record = {
                "added": [names[i] for i in added],
                "ordinary": ordinary,
                "meets_both_pairs": covered,
            }
            if covered:
                record["asymmetry_primary_spaces"] = primary_spaces(corner, z)
            cases.append(record)
    boundary = {}
    for key in ("Y", "W"):
        end = [key, "g" + key]
        for resolution in data["hosts"][key]["resolutions"][-2:]:
            label = resolution["target"]
            terms = [
                s["degree"]
                for s in resolution["steps"]
                for p in s["projectives"]
                if p in end
            ]
            assert terms == [3, 5]
            assert all(
                p == label
                for s in resolution["steps"]
                for p in s["projectives"]
                if p in end
            )
        for resolution in data["relative"][key]:
            label = resolution["target"]
            surviving = [
                (i, p)
                for i, row in enumerate(resolution["steps"])
                for p in row["projectives"]
                if p in end
            ]
            expected = {"W": "Y", "gW": "gY", "Y": "W", "gY": "gW"}[label]
            assert surviving == (
                [(2, expected)] if key == "Y" else [(0, expected), (2, expected)]
            )
            boundary[f"{label}_over_{key}"] = surviving
    print(
        json.dumps(
            {
                "universal_hom_order": names,
                "cases": cases,
                "branch_terms_after_removing_old_projectives": boundary,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
