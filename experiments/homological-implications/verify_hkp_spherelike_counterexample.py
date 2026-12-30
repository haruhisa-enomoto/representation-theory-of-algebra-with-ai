"""Exact finite certificate for the HKP gentle-algebra counterexample.

Run from the repository root with:
    uv run python experiments/homological-implications/verify_hkp_spherelike_counterexample.py

QPA owns quotient, module, and gentle-surface calculations. SymPy checks only
integer matrix identities. The categorical Serre-orbit proof is separate.
"""

from __future__ import annotations

import argparse
import json
from importlib.metadata import version
from pathlib import Path

import qpa
import sympy as sp


COMMON = [(1, 2, 5), (1, 6, 5), (7, 6, 2)]
TAILS = [
    [(4, 8, 9), (9, 10, 3), (10, 3, 4)],
    [(8, 9, 4), (3, 9, 10), (3, 4, 10)],
]
EXPECTED_WINDINGS = [[[0, -2], [0, 0]], [[0, 0], [0, 0]]]


def make_algebra(which: int):
    triples = COMMON + TAILS[which]
    arrows = [(str(a), str(b), f"t{i}a") for i, (a, b, _) in enumerate(triples)]
    arrows += [(str(b), str(c), f"t{i}b") for i, (_, b, c) in enumerate(triples)]
    arrows += [("7", "8", "z")]
    quiver = qpa.Quiver([str(i) for i in range(1, 11)], arrows)
    path_algebra = qpa.PathAlgebra(qpa.Field.prime(2), quiver)
    relations = [[f"t{i}a", f"t{i}b"] for i in range(6)]
    algebra = path_algebra.quotient(
        [path_algebra.generator(a) * path_algebra.generator(b) for a, b in relations]
    )
    return algebra, triples, arrows, relations


def integer_rows(matrix: sp.Matrix) -> list[list[int]]:
    assert all(entry.is_Integer for entry in matrix)
    return [[int(entry) for entry in row] for row in matrix.tolist()]


def euler_isometry() -> sp.Matrix:
    unit = sp.eye(10)
    transform = unit.copy()
    transform[:, 2] = unit[:, 3] - unit[:, 9]
    transform[:, 3] = unit[:, 9]
    transform[:, 7] = unit[:, 2] + unit[:, 3] + unit[:, 7] + unit[:, 9]
    transform[:, 8] = -unit[:, 2] - 2 * unit[:, 3] + unit[:, 8]
    transform[:, 9] = unit[:, 2] + unit[:, 3]
    return transform


def verify() -> dict:
    records = []
    for which in (0, 1):
        algebra, triples, arrows, relations = make_algebra(which)
        common = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
        assert algebra.is_gentle
        dimension = int(algebra.dimension())
        assert dimension == (36, 33)[which]
        global_dimension = int(algebra.global_dimension_bounded(3))
        assert global_dimension == 2
        cartan = sp.Matrix(common.cartan_matrix())
        euler = sp.eye(10)
        for source, target, _ in arrows:
            euler[int(source) - 1, int(target) - 1] -= 1
        for source, _, target in triples:
            euler[source - 1, target - 1] += 1
        assert cartan * euler == sp.eye(10)

        ribbon = common.combinatorial_map_of_gentle_algebra
        assert str(ribbon.genus) == "2"
        assert len(ribbon.faces) == 1
        assert [marks for _, marks in ribbon.marked_boundaries] == [7]
        # QPA returns the opposite boundary orientation to the APS convention
        # in which the surface lies on the right and w(boundary)=2*chi(surface).
        boundary = [
            {
                "qpa_curve": curve,
                "qpa_winding": ribbon.winding_number(curve),
                "curve": list(reversed(curve)),
                "marks": marks,
                "winding": ribbon.winding_number(list(reversed(curve))),
            }
            for curve, marks in ribbon.boundary_curves
        ]
        assert len(boundary) == 1 and boundary[0]["winding"] == -6
        basis = ribbon.homology_basis
        windings = [
            [ribbon.winding_number(first), ribbon.winding_number(second)]
            for first, second in basis
        ]
        assert windings == EXPECTED_WINDINGS[which]
        assert all(value % 2 == 0 for pair in windings for value in pair)
        arf = sum((a // 2 + 1) * (b // 2 + 1) for a, b in windings) % 2
        assert arf == (1, 0)[which]
        records.append(
            {
                "name": f"A_{which}",
                "vertices": list(range(1, 11)),
                "arrows": arrows,
                "zero_relations": relations,
                "zero_vertex_triples": triples,
                "dimension": dimension,
                "gentle": True,
                "global_dimension": global_dimension,
                "cartan": integer_rows(cartan),
                "euler": integer_rows(euler),
                "ribbon": {
                    "size": ribbon.size,
                    "ordering": ribbon.ordering,
                    "pairing": ribbon.pairing,
                    "marked_edges": ribbon.marked_edges,
                    "faces": ribbon.faces,
                    "genus": 2,
                    "marked_boundaries": ribbon.marked_boundaries,
                    "boundary": boundary,
                    "symplectic_basis": basis,
                    "basis_windings": windings,
                    "arf": arf,
                },
            }
        )
    transform = euler_isometry()
    assert transform.det() == 1
    assert transform.T * sp.Matrix(records[0]["euler"]) * transform == sp.Matrix(
        records[1]["euler"]
    )
    return {
        "schema_version": 1,
        "scope": "Two fixed F_2 gentle algebras; finite presentation, homological, ribbon, and integer Euler data",
        "engine": {"package": "qpa-rust", "version": version("qpa-rust")},
        "field": "F_2",
        "conventions": {
            "modules": "right",
            "paths": "traversal order",
            "cartan_rows": "dimension vectors of indecomposable right projectives",
            "euler_basis": "right simple modules",
            "surface_permutations": "one-based image lists",
            "boundary_orientation": "QPA boundary word reversed, to put the surface on the right as in the APS Poincare-Hopf formula",
        },
        "records": records,
        "euler_isometry": {
            "matrix": integer_rows(transform),
            "determinant": 1,
            "identity": "U^t E_0 U = E_1",
        },
        "finite_checks_passed": True,
        "categorical_scope": "Extension to algebraic closure and Serre-orbit bijections require the accompanying mathematical proof",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/homological-implications/hkp-spherelike-counterexample/certificate.json"),
    )
    args = parser.parse_args()
    certificate = verify()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
    print(f"Passed: dimensions36/33, global dimensions2/2, Arf1/0, determinant-one Euler congruence. {args.output}")


if __name__ == "__main__":
    main()
