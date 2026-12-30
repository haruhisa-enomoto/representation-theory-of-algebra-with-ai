"""Compute the finite primitive resolutions in three rational moving-point markings."""

import argparse
from fractions import Fraction
from importlib.metadata import version
from itertools import combinations_with_replacement, product
import json
from math import comb
from pathlib import Path

import qpa
from sympy import Matrix


def twisted_beilinson():
    """Present B plus its twisted dual, using path multiplication in traversal order."""
    names = [str(i) for i in range(3)]
    weights = (1, 2, 3)
    descriptors = {f"a{i}{j}": (i, i + 1, (j,)) for i in (0, 1) for j in range(3)}
    descriptors.update(
        {
            f"d{i}{j}": (2, 0, (i, j))
            for i, j in combinations_with_replacement(range(3), 2)
        }
    )
    arrows = [
        (names[start], names[end], name)
        for name, (start, end, _) in descriptors.items()
    ]
    at = [
        [name for name, (start, _, _) in descriptors.items() if start == i]
        for i in range(3)
    ]
    quiver = qpa.Quiver(names, arrows)
    paths = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = []
    representatives = {}
    for length in range(2, 5):
        for start in range(3):
            for word in product(*(at[(start + i) % 3] for i in range(length))):
                element = paths.element(quiver.path(word))
                dual_positions = [i for i, a in enumerate(word) if a.startswith("d")]
                if len(dual_positions) > 1 or length == 4:
                    relations.append(element)
                    continue
                if not dual_positions:
                    monomial = sorted(descriptors[a][2][0] for a in word)
                    scalar = 1
                else:
                    (dual_index,) = dual_positions
                    monomial = list(descriptors[word[dual_index]][2])
                    scalar = 1
                    for i, a in enumerate(word):
                        if i == dual_index:
                            continue
                        (variable,) = descriptors[a][2]
                        if variable not in monomial:
                            scalar = 0
                            break
                        monomial.remove(variable)
                        if i > dual_index:
                            scalar *= weights[variable]
                    if scalar == 0:
                        relations.append(element)
                        continue
                key = (start, length, tuple(monomial))
                if key in representatives:
                    pivot, weight = representatives[key]
                    ratio = Fraction(scalar, weight)
                    relations.append(
                        element
                        - pivot.scale_left(
                            paths.field.element(ratio.numerator, ratio.denominator)
                        )
                    )
                else:
                    representatives[key] = (element, scalar)
    algebra = paths.quotient(relations)
    assert int(algebra.dimension()) == 30 and algebra.is_selfinjective_algebra()
    return algebra


def mark(algebra, a):
    basis = [(i, degree - i) for degree in range(a) for i in range(degree + 1)]
    dim = len(basis)
    actions = []
    for level in (0, 1):
        for variable, step in enumerate((None, (1, 0), (0, 1))):
            mat = [[int(i == j) for j in range(dim)] for i in range(dim)]
            if step is not None:
                for source, (i, j) in enumerate(basis):
                    target = (i - step[0], j - step[1])
                    if target in basis:
                        mat[source][basis.index(target)] = 1
            actions.append((f"a{level}{variable}", mat))
    return algebra.module_from_matrices([dim] * 3, actions)


def calculate():
    algebra = twisted_beilinson()
    regular = algebra.indecomposable_projectives()
    proper = [mark(algebra, i) for i in (1, 2, 3)]
    records = []
    for h in range(1, 4):
        marks = list(regular) + proper[:h]
        matrix = [[m.hom_dimension_to(n) for n in marks] for m in marks]
        dimension = sum(map(sum, matrix))
        assert dimension == 30 + (h + 6) * comb(h + 2, 3) - comb(h + 2, 4)
        steps = []
        for i in range(h - 1):
            target = proper[i].transpose().dual()
            assert not any(target.isomorphic_to(m) for m in marks)
            cover = target.projective_cover()
            point = proper[0]
            hom = point.hom_basis_with_coefficients_to(target)
            factoring = point.hom_factoring_through_projectives_to(target)
            rows = [[str(c) for c in hom.coefficients(f)] for f in factoring]
            rows += [
                [int(a == b) for b in range(hom.dimension)]
                for a in range(hom.dimension)
            ]
            pivots = Matrix(rows).T.rref()[1]
            complement = [
                hom.basis[j - len(factoring)] for j in pivots if j >= len(factoring)
            ]
            assert len(complement) == i + 2
            maps = [cover, *complement]
            source = qpa.MatrixModule.direct_sum([f.source for f in maps])
            approximation = source.zero_map_to(target)
            for projection, f in zip(
                source.direct_sum_projections(), maps, strict=True
            ):
                approximation = approximation + projection.compose(f)
            assert approximation.is_surjective
            kernel = approximation.kernel()
            assert kernel.isomorphic_to(proper[i + 1])
            ranks = [
                m.hom_dimension_to(source) - m.hom_dimension_to(kernel) for m in marks
            ]
            assert ranks == [m.hom_dimension_to(target) for m in marks]
            steps.append(
                {
                    "a": i + 1,
                    "translate": list(target.dimension_vector),
                    "approximation_source": list(source.dimension_vector),
                    "hom_ranks": ranks,
                    "kernel": list(kernel.dimension_vector),
                }
            )
        records.append(
            {
                "h": h,
                "dimension": dimension,
                "hom": matrix,
                "proper_finite_steps": steps,
            }
        )
    return {
        "field": "Q",
        "qpa-rust": version("qpa-rust"),
        "F_dimension": 30,
        "F_quiver": "0->1->2 coordinate arrows, dual quadratic monomials 2->0, right twist weights (1,2,3)",
        "scope": "Marked Hom matrices at h=1,2,3 and all claimed finite proper right injectives at these values. Infinite dimensions and all-h results use the proofs.",
        "cases": records,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    out = parser.add_mutually_exclusive_group(required=True)
    out.add_argument("--output", type=Path)
    out.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = calculate()
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    elif result != json.loads(args.verify.read_text()):
        raise ValueError("Finite point-tower certificate differs.")
    print(
        [
            (c["h"], c["dimension"], len(c["proper_finite_steps"]))
            for c in result["cases"]
        ]
    )
