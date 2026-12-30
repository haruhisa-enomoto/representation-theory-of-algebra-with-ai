"""Verify seven fixed finite presentation-fan covers, using QPA.

This is a closed certificate verifier, not a search. All complexes are
specified by path matrices below. The accompanying note proves that the
certified eight-cone cover implies brick-finiteness after scalar extension.
No Demonet counterexample is claimed.

Run from the repository root:
  uv run python experiments/brick-semibrick-bicompact/verify_skew_extension_presentation_fans.py
"""
from __future__ import annotations

import importlib.metadata
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import qpa
from lib.two_term_complexes_qpa import two_term_shifted_hom_dimension

OUTPUT = ROOT / "data/brick-semibrick-bicompact/skew-extension-presentation-fans.json"

# Cyclic order, with each neighboring determinant equal to one.
G_VECTORS = [(1, 0), (0, 1), (-1, 0), (0, -1),
             (1, -1), (3, -2), (2, -1), (3, -1)]
PATH_MATRICES = {
    "(1,-1)": [["a"]],
    "(3,-2)": [["ay", "ayy"], ["a", "0"], ["0", "a"]],
    "(2,-1)": [["ay"], ["a"]],
    "(3,-1)": [["ayy"], ["ay"], ["a"]],
}


def make_algebra(characteristic: int, power: int | None,
                 quantum: int = 1, jordan: int = 0):
    field = (qpa.Field.prime(characteristic) if characteristic
             else qpa.Field.rational())
    if power is None:
        parent = qpa.PathAlgebra(field, qpa.Quiver(
            ["s", "r"], [("s", "r", "a"), ("r", "r", "y")]))
        return parent.quotient([parent.generator("y").pow(3)])
    parent = qpa.PathAlgebra(field, qpa.Quiver(
        ["s", "r"], [("s", "s", "z"), ("s", "r", "a"),
                     ("r", "r", "x"), ("r", "r", "y")]))
    z, a, x, y = [parent.generator(name) for name in ["z", "a", "x", "y"]]
    return parent.quotient([
        z.pow(power), x.pow(power), y.pow(3), z*a-a*x,
        x*y-(y*x).scale_left(field.element(quantum))
           -(y*y).scale_left(field.element(jordan)),
    ])


def fixed_complexes(algebra):
    p0, p1 = algebra.indecomposable_projectives()
    zero = algebra.zero_module()
    result = [zero.zero_map_to(p0), zero.zero_map_to(p1),
              p0.zero_map_to(zero), p1.zero_map_to(zero)]
    arrow = algebra.homomorphism_of_projectives_from_matrix(
        [[algebra.generator("a")]], [2], [1])
    loop = algebra.homomorphism_of_projectives_from_matrix(
        [[algebra.generator("y")]], [2], [2])
    # Compose primitive-arrow maps in QPA. In a nonmonomial quotient a path
    # may reduce to a polynomial; no coefficient-bearing projective tip is
    # passed through the convenience path-matrix constructor.
    values = {"a": arrow, "ay": loop.compose(arrow),
              "ayy": loop.compose(loop).compose(arrow)}
    for (m, negative_n), matrix in zip(G_VECTORS[4:], PATH_MATRICES.values()):
        source = qpa.MatrixModule.direct_sum([p1] * (-negative_n))
        target = qpa.MatrixModule.direct_sum([p0] * m)
        projections = source.direct_sum_projections()
        inclusions = target.direct_sum_inclusions()
        differential = source.zero_map_to(target)
        for i, row in enumerate(matrix):
            for j, entry in enumerate(row):
                if entry != "0":
                    differential = differential + projections[j].compose(
                        values[entry]).compose(inclusions[i])
        result.append(differential)
    return result


def check_case(name, characteristic, power, quantum, jordan, dimension):
    algebra = make_algebra(characteristic, power, quantum, jordan)
    actual_dimension = int(algebra.dimension())
    assert actual_dimension == dimension, (name, actual_dimension, dimension)
    maps = fixed_complexes(algebra)
    # All 64 entries, including nonzero nonadjacent tests, use the same engine API.
    shifted_hom = [[two_term_shifted_hom_dimension(f, g) for g in maps]
                   for f in maps]
    for i in range(len(maps)):
        assert shifted_hom[i][i] == 0, (name, "self", i, shifted_hom[i][i])
        j = (i + 1) % len(maps)
        assert shifted_hom[i][j] == shifted_hom[j][i] == 0, (name, "adjacent", i, j)
        previous = (i - 1) % len(maps)
        assert shifted_hom[previous][j] + shifted_hom[j][previous] > 0, (
            name, "neighbors must be incompatible", previous, j)
        observed_g = tuple(a-b for a, b in zip(
            maps[i].range.top().dimension_vector,
            maps[i].source.top().dimension_vector))
        assert observed_g == G_VECTORS[i], (name, "g-vector", observed_g)
    return {
        "name": name,
        "field": "Q" if not characteristic else f"F{characteristic}",
        "algebraically_closed_extension": "C" if not characteristic
                                           else f"algebraic closure of F{characteristic}",
        "parameters": {"power": power, "quantum": quantum, "jordan": jordan},
        "algebra_dimension": actual_dimension,
        "projective_dimension_vectors": [p.dimension_vector
                                         for p in algebra.indecomposable_projectives()],
        "shifted_hom_matrix": shifted_hom,
        "verified_self_vanishings": 8,
        "verified_directed_adjacent_vanishings": 16,
        "verified_incompatible_neighbor_pairs": 8,
        "finite_cover_cones": 8,
    }


def main():
    for i, (x, y) in enumerate(G_VECTORS):
        u, v = G_VECTORS[(i+1) % len(G_VECTORS)]
        assert x*v-y*u == 1
    specifications = [
        ("base-Q", 0, None, 1, 0, 7),
        ("base-F2", 2, None, 1, 0, 7),
        ("base-F3", 3, None, 1, 0, 7),
        ("quantum-Q", 0, 2, 2, 0, 14),
        ("Jordan-Q", 0, 2, 1, 1, 12),
        ("Jordan-F2", 2, 2, 1, 1, 14),
        ("Jordan-F3", 3, 3, 1, 1, 21),
    ]
    cases = []
    for specification in specifications:
        cases.append(check_case(*specification))
        print(f"PASS {specification[0]}: 8 self and 16 directed adjacent vanishings; 8 neighbor incompatibilities", flush=True)
    base, quantum_case = cases[0]["shifted_hom_matrix"], cases[3]["shifted_hom_matrix"]
    assert quantum_case == [[2 * entry for entry in row] for row in base]
    payload = {
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "qpa-rust",
        "engine_version": importlib.metadata.version("qpa-rust"),
        "conventions": "right modules, row action, traversal-order path products; complexes in degrees -1 and 0",
        "scope": "seven specified algebras and 448 exact shifted Hom dimensions; finite fan-cover inference is proved in the note",
        "g_vectors": G_VECTORS,
        "nonstalk_path_matrices": PATH_MATRICES,
        "cases": cases,
        "quantum_shifted_hom_scaling_verified": 2,
        "all_checks_passed": True,
        "counterexample_claimed": False,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}", flush=True)


if __name__ == "__main__":
    main()
