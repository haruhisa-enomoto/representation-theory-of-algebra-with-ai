"""Closed QPA certificate for one local length-five framing, plus family fixtures.

Run: uv run python experiments/brick-semibrick-bicompact/verify_local5_framing_fan.py

There is no search or retry: the seed specifies ten fixed integer path matrices.
The output contains those matrices so the fixed input is available explicitly.
All algebra/module/Hom operations are delegated to QPA and maintained helpers.
"""
from __future__ import annotations

import importlib.metadata
import json
import random
import sys
from datetime import datetime
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import qpa
from lib.two_term_complexes_qpa import two_term_shifted_hom_dimension

OUTPUT = ROOT / "data/brick-semibrick-bicompact/local5-framing-fan.json"
RAYS = [(1, 0), (0, 1), (-1, 0), (0, -1), (1, -1), (3, -2),
        (2, -1), (7, -3), (5, -2), (8, -3), (3, -1), (7, -2),
        (4, -1), (5, -1)]
SEED = 20261017


def algebra(characteristic: int, parameter: int):
    field = qpa.Field.rational() if characteristic == 0 else qpa.Field.prime(characteristic)
    parent = qpa.PathAlgebra(field, qpa.Quiver(
        ["s", "r"], [("s", "r", "a"), ("r", "r", "t"), ("r", "r", "z")]))
    a, t, z = [parent.generator(name) for name in ["a", "t", "z"]]
    # QPA right modules over the opposite of the paper-left triangular algebra.
    quotient = parent.quotient([
        t.pow(5), z*z, z*t*t,
        t*z-t.pow(3)-(z*t).scale_left(field.element(parameter-1)), a*z,
    ])
    assert int(quotient.dimension()) == 13
    assert [p.dimension_vector for p in quotient.indecomposable_projectives()] == [[1, 5], [0, 7]]
    return quotient, field


def fixed_fan():
    alg, field = algebra(0, 2)
    p, q = alg.indecomposable_projectives()
    zero = alg.zero_module()
    complexes = [zero.zero_map_to(p), zero.zero_map_to(q),
                 p.zero_map_to(zero), q.zero_map_to(zero)]
    arrow = alg.homomorphism_of_projectives_from_matrix([[alg.generator("a")]], [2], [1])
    loop = alg.homomorphism_of_projectives_from_matrix([[alg.generator("t")]], [2], [2])
    paths = [arrow]
    for _ in range(4):
        paths.append(loop.compose(paths[-1]))
    rng = random.Random(SEED)
    matrices = []
    for u, negative_v in RAYS[4:]:
        v = -negative_v
        coefficients = [[[rng.randrange(101) for _ in range(5)]
                         for _ in range(v)] for _ in range(u)]
        source = qpa.MatrixModule.direct_sum([q]*v)
        target = qpa.MatrixModule.direct_sum([p]*u)
        projections = source.direct_sum_projections()
        inclusions = target.direct_sum_inclusions()
        differential = source.zero_map_to(target)
        for i in range(u):
            for j in range(v):
                entry = q.zero_map_to(p)
                for coefficient, path_map in zip(coefficients[i][j], paths):
                    if coefficient:
                        entry = entry + path_map.scale(field.element(coefficient))
                differential = differential + projections[j].compose(entry).compose(inclusions[i])
        complexes.append(differential)
        matrices.append({"g": [u, negative_v], "coefficients_of_a_t_power_0_to_4": coefficients})
    assert len(complexes) == len(RAYS) == 14
    assert [Fraction(u, -v) for u, v in RAYS[4:]] == sorted(Fraction(u, -v) for u, v in RAYS[4:])
    for i, (u, v) in enumerate(RAYS):
        x, y = RAYS[(i+1) % len(RAYS)]
        assert u*y-v*x == 1
        observed = tuple(a-b for a, b in zip(complexes[i].range.top().dimension_vector,
                                             complexes[i].source.top().dimension_vector))
        assert observed == (u, v), (i, observed)
    self_hom = []
    for g, differential in zip(RAYS, complexes):
        value = two_term_shifted_hom_dimension(differential, differential)
        assert value == 0, ("self", g, value)
        self_hom.append(value)
        print(f"PASS self {g}", flush=True)
    adjacent = []
    for i, differential in enumerate(complexes):
        other = complexes[(i+1) % len(complexes)]
        forward = two_term_shifted_hom_dimension(differential, other)
        backward = two_term_shifted_hom_dimension(other, differential)
        assert forward == backward == 0, ("adjacent", i, forward, backward)
        adjacent.append([forward, backward])
    return {"field": "Q", "parameter": 2, "dimension": 13,
            "g_vectors": RAYS, "fixed_seed": SEED, "path_matrices": matrices,
            "self_shifted_hom": self_hom, "adjacent_shifted_hom": adjacent,
            "finite_cone_cover": True}


def family_module(alg, parameter: int, lam: int):
    old_dim = 5 if parameter == 0 else 6
    t = [[0]*old_dim for _ in range(old_dim)]
    for i in range(4):
        t[i][i+1] = 1
    z = [[0]*old_dim for _ in range(old_dim)]
    z[1][3] = 1
    first = [0]*old_dim
    first[0] = 1
    second = [0]*old_dim
    if parameter == 0:
        second[2], second[3] = 1, lam
    else:
        z[2][4], z[5][3] = 1, -1
        second[5], second[1], second[3] = 1, 1, lam
    return alg.module_from_integer_matrices([2, old_dim], [("a", [first, second]), ("t", t), ("z", z)])


def family_fixtures():
    checks = []
    for characteristic in [0, 2, 3]:
        for parameter in [0, 1]:
            alg, _ = algebra(characteristic, parameter)
            modules = [family_module(alg, parameter, lam) for lam in [0, 1]]
            hom = [[x.hom_dimension_to(y) for y in modules] for x in modules]
            assert hom == [[1, 0], [0, 1]], (characteristic, parameter, hom)
            checks.append({"field": "Q" if characteristic == 0 else f"F{characteristic}",
                           "parameter": parameter, "lambda_values": [0, 1],
                           "dimension_vector": modules[0].dimension_vector, "hom_matrix": hom})
    return checks


def main():
    fan = fixed_fan()
    fixtures = family_fixtures()
    payload = {"generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
               "engine": "qpa-rust", "engine_version": importlib.metadata.version("qpa-rust"),
               "python_version": sys.version.split()[0],
               "conventions": "right modules over the opposite algebra; row actions; traversal-order paths; complexes in degrees -1,0",
               "scope": "one rational 14-cone cover: 14 self and 28 directed adjacent shifted-Hom vanishings; six two-module family fixtures",
               "fan": fan, "family_fixtures": fixtures, "all_checks_passed": True,
               "counterexample_claimed": False}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2)+"\n")
    print(f"PASS: finite cover and family fixtures; wrote {OUTPUT.relative_to(ROOT)}", flush=True)


if __name__ == "__main__":
    main()
