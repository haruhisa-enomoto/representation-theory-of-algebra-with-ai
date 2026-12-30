"""Independently verify the saved P80 rational Euler certificates.

Original verifier: /root/fresh_arc_route, 2026-09-10. Uses rational
polynomial products, not the discovery routine or a QPA algebra rebuild.
"""

import argparse
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

import sympy as sp

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--input", type=Path, required=True)
args = parser.parse_args()
payload = json.loads(args.input.read_text())
assert payload["scope"]["field"] == "GF(2)"
assert payload["scope"]["graded_euler_only"]
assert payload["scope"]["limit"] == 0


def poly(xs):
    return {i: Fraction(x) for i, x in enumerate(xs) if Fraction(x)}


def plus(a, b):
    result = dict(a)
    for k, v in b.items():
        result[k] = result.get(k, Fraction(0)) + v
    return {k: v for k, v in result.items() if v}


def times(a, b):
    result = {}
    for i, x in a.items():
        for j, y in b.items():
            result[i + j] = result.get(i + j, Fraction(0)) + x * y
    return {k: v for k, v in result.items() if v}


z = sp.Symbol("z")


def read_fraction(record):
    num, den = poly(record["numerator"]), poly(record["denominator"])
    assert den
    nsp = sp.Poly(sum(sp.Rational(v.numerator, v.denominator) * z**k for k, v in num.items()), z)
    dsp = sp.Poly(sum(sp.Rational(v.numerator, v.denominator) * z**k for k, v in den.items()), z)
    assert sp.gcd(nsp, dsp).degree() == 0, "uncancelled polynomial factor"
    integral = len(den) == 1 and all((v / next(iter(den.values()))).denominator == 1 for v in num.values())
    assert record["integral_laurent"] is integral
    return num, den


seen = {}
profiles = Counter()
for row in payload["rows"]:
    layers, certificate = row["graded_cartan_layers"], row["graded_euler"]
    assert sum(sum(line) for layer in layers for line in layer) == row["dimension"]
    assert [[sum(layer[i][j] for layer in layers) for j in range(2)] for i in range(2)] == row["cartan"]
    profiles[row["graded_euler_profile"]] += 1
    flags = tuple(certificate[f"{side}_finite_not_obstructed"] for side in ("left", "right"))
    assert row["graded_euler_profile"] == {(False, False): "both-infinite", (False, True): "left-infinite-only", (True, False): "right-infinite-only", (True, True): "unobstructed"}[flags]
    key = json.dumps(layers)
    if key in seen:
        assert certificate == seen[key]
        continue
    seen[key] = certificate
    size = len(layers[0])
    assert size == 2
    c = [[{d: Fraction(layer[i][j]) for d, layer in enumerate(layers) if layer[i][j]} for j in range(size)] for i in range(size)]
    rev = [[{-d: v for d, v in c[i][j].items()} for j in range(size)] for i in range(size)]
    det = plus(times(c[0][0], c[1][1]), {d: -v for d, v in times(c[0][1], c[1][0]).items()})
    assert det == poly(certificate["determinant_coefficients"])
    passes = []
    for side in ("left", "right"):
        matrix = [[read_fraction(record) for record in line] for line in certificate[f"{side}_euler"]]
        multiplier = rev if side == "left" else list(map(list, zip(*rev)))
        target = list(map(list, zip(*c))) if side == "left" else c
        for i in range(size):
            for j in range(size):
                n0, d0 = matrix[i][0]
                n1, d1 = matrix[i][1]
                lhs = plus(times(times(n0, multiplier[0][j]), d1), times(times(n1, multiplier[1][j]), d0))
                rhs = times(target[i][j], times(d0, d1))
                assert lhs == rhs, (side, i, j, key)
        passed = all(record["integral_laurent"] for line in certificate[f"{side}_euler"] for record in line)
        assert certificate[f"{side}_finite_not_obstructed"] is passed
        passes.append(passed)
    expected = {(False, False): "both-infinite", (False, True): "left-infinite-only", (True, False): "right-infinite-only", (True, True): "unobstructed"}[tuple(passes)]
    assert row["graded_euler_profile"] == expected

assert len(payload["rows"]) == 777
assert profiles == Counter({"both-infinite": 766, "unobstructed": 11})
print(json.dumps({"rows": len(payload["rows"]), "distinct_layer_matrices": len(seen), "profiles": dict(profiles), "certificate_check": "all passed"}, indent=2))
