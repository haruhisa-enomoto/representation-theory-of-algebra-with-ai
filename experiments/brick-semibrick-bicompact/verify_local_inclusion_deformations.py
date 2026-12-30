"""Closed checks for local-inclusion deformations; no Demonet refutation.

Verify the explicit stable families in A_0 and H_3,H_4, and a complete
finite presentation fan for A_1. General parameter and integer-power
statements are proved separately in the accompanying note.
"""
from __future__ import annotations

import importlib.metadata
import json
import sys
from datetime import datetime
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import qpa
from lib.two_term_complexes_qpa import two_term_shifted_hom_dimension as E

OUTPUT = ROOT / "data/brick-semibrick-bicompact/local-inclusion-deformations.json"


def parent(field):
    return qpa.PathAlgebra(field, qpa.Quiver(
        ["s", "r"], [("s", "s", "z"), ("s", "r", "a"),
                     ("r", "r", "x"), ("r", "r", "y")]))


def flat_fibre(field, parameter):
    p = parent(field)
    z, a, x, y = [p.generator(name) for name in ["z", "a", "x", "y"]]
    return p.quotient([z*z, x*x, z*a-a*x, y*x*y,
                       y*y-(x*y*x).scale_left(field.element(parameter))])


def differential_extension(field, power):
    p = parent(field)
    z, a, x, y = [p.generator(name) for name in ["z", "a", "x", "y"]]
    b = x*y-y*x
    return p.quotient([z.pow(power), x.pow(power), z*a-a*x,
                       y.pow(3), x*b-b*x+(y*y).scale_left(field.element(2)),
                       y*b, b*y, b*b])


def faithful_family(algebra, parameter):
    x = [[0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1], [0, 0, 0, 0]]
    y = [[0, 0, 0, -parameter], [0, 0, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    return algebra.module_from_integer_matrices([2, 4], [
        ("z", [[0, 1], [0, 0]]),
        ("a", [[1, 0, 0, 0], [0, 1, 0, 0]]), ("x", x), ("y", y),
    ])


def differential_family(algebra, parameter):
    assert parameter != 1
    x = [[0]*5 for _ in range(5)]
    x[0][1], x[2][3], x[3][4] = 1, -parameter, 1
    y = [[0]*5 for _ in range(5)]
    y[0][2], y[1][3], y[2][4] = 1, 1-parameter, Fraction(2-parameter, 2)
    return algebra.module_from_matrices([2, 5], [
        ("z", [[0, 1], [0, 0]]),
        ("a", [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0]]), ("x", x), ("y", y),
    ])


def check_family(name, algebra, parameters, constructor, faithful):
    modules = [constructor(algebra, parameter) for parameter in parameters]
    hom = [[source.hom_dimension_to(target) for target in modules]
           for source in modules]
    assert hom == [[int(i == j) for j in range(len(modules))]
                   for i in range(len(modules))], (name, hom)
    flag_checks = []
    annihilator_dimensions = []
    for module in modules:
        k = module.field
        dim = module.dimension_vector[1]
        generators = [module.element([
            [k.element(int(i == j)) for i in range(2)],
            [k.element(0)]*dim,
        ]) for j in range(2)]
        generated = [module.subrepresentation([v]).dimension_vector for v in generators]
        assert generated == [[2, dim], [1, 3]], (name, generated)
        flag_checks.append(generated)
        annihilator_dimensions.append(len(module.annihilator()))
    if faithful:
        assert annihilator_dimensions == [0]*len(modules)
    return {
        "name": name,
        "algebra_dimension": int(algebra.dimension()),
        "parameters": parameters,
        "module_dimension_vector": modules[0].dimension_vector,
        "hom_dimensions": hom,
        "annihilator_dimensions": annihilator_dimensions,
        "source_flag_generated_dimension_vectors": flag_checks,
    }


# Nonstalk path matrices, rows = range copies, columns = source copies.
FAN_MATRICES = [
    ((1, -1), [["a"]]),
    ((3, -2), [["ay", "axy"], ["a", "0"], ["0", "a"]]),
    ((5, -3), [["a", "0", "ay"], ["ay", "0", "0"],
               ["0", "ay", "axy"], ["0", "a", "0"], ["0", "0", "a"]]),
    ((2, -1), [["a"], ["ay"]]),
    ((5, -2), [["a", "0"], ["ay", "0"], ["ayx", "axyx"],
               ["0", "a"], ["0", "ay"]]),
    ((3, -1), [["a"], ["ay"], ["ayx"]]),
]


def check_finite_fan(algebra):
    ps, pr = algebra.indecomposable_projectives()
    zero = algebra.zero_module()
    maps = [zero.zero_map_to(ps), zero.zero_map_to(pr),
            ps.zero_map_to(zero), pr.zero_map_to(zero)]
    vectors = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    fa = algebra.homomorphism_of_projectives_from_matrix(
        [[algebra.generator("a")]], [2], [1])
    loops = {name: algebra.homomorphism_of_projectives_from_matrix(
        [[algebra.generator(name)]], [2], [2]) for name in ["x", "y"]}
    paths = {}
    for _, matrix in FAN_MATRICES:
        for row in matrix:
            for word in row:
                if word == "0" or word in paths:
                    continue
                # A right-projective map for a word acts by left multiplication.
                h = pr.identity()
                for letter in reversed(word[1:]):
                    h = h.compose(loops[letter])
                paths[word] = h.compose(fa)
    for (m, minus_n), matrix in FAN_MATRICES:
        source = qpa.MatrixModule.direct_sum([pr]*(-minus_n))
        target = qpa.MatrixModule.direct_sum([ps]*m)
        projections = source.direct_sum_projections()
        inclusions = target.direct_sum_inclusions()
        f = source.zero_map_to(target)
        for i, row in enumerate(matrix):
            for j, word in enumerate(row):
                if word != "0":
                    f = f + projections[j].compose(paths[word]).compose(inclusions[i])
        maps.append(f)
        vectors.append((m, minus_n))
    hom = [[E(source, target) for target in maps] for source in maps]
    for i, (g, f) in enumerate(zip(vectors, maps)):
        before, after = (i-1) % 10, (i+1) % 10
        assert hom[i][i] == hom[i][after] == hom[after][i] == 0
        assert hom[before][after] + hom[after][before] > 0
        assert g[0]*vectors[after][1]-g[1]*vectors[after][0] == 1
        observed = tuple(a-b for a, b in zip(
            f.range.top().dimension_vector, f.source.top().dimension_vector))
        assert observed == g
    return {"g_vectors": vectors, "shifted_hom_dimensions": hom,
            "nonstalk_path_matrices": FAN_MATRICES,
            "self_vanishings": 10, "directed_adjacent_vanishings": 20,
            "incompatible_neighbor_pairs": 10}


def main():
    field = qpa.Field.rational()
    zero_fibre = flat_fibre(field, 0)
    one_fibre = flat_fibre(field, 1)
    assert int(zero_fibre.dimension()) == int(one_fibre.dimension()) == 14
    family0 = check_family("A_0", zero_fibre, [-2, -1, 0, 1, 2, 3],
                           faithful_family, True)
    print("PASS A_0: six faithful brick samples, 36 Hom dimensions and source flags", flush=True)
    finite = check_finite_fan(one_fibre)
    print("PASS A_1: 100 shifted Hom dimensions and ten-cone fan certificate", flush=True)
    longer = []
    for n in [3, 4]:
        algebra = differential_extension(field, n)
        assert int(algebra.dimension()) == 9*n-4
        longer.append(check_family(f"H_{n}", algebra, [-2, -1, 0, 2, 3],
                                   differential_family, False))
        print(f"PASS H_{n}: five brick samples, 25 Hom dimensions and source flags", flush=True)
    payload = {
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "qpa-rust", "engine_version": importlib.metadata.version("qpa-rust"),
        "field": "Q", "geometric_field_in_note": "C",
        "conventions": "right modules, row action, traversal-order products, complexes in degrees -1 and 0",
        "scope": "four exact presentations; 16 fixed modules, 86 module Hom dimensions, 100 shifted Hom dimensions; general families proved separately",
        "faithful_stable_family": family0,
        "finite_fibre_fan": finite,
        "differential_families": longer,
        "all_checks_passed": True,
        "demonet_counterexample_claimed": False,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}", flush=True)


if __name__ == "__main__":
    main()
