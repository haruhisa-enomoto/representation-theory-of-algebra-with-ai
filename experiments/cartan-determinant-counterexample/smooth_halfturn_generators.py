"""Certify minimal resolutions and rational Euler forms of two GF(2) generators."""

import json
import sys
from importlib.metadata import version
from math import gcd
from pathlib import Path

from sympy import Matrix, Poly, eye, symbols, zeros

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.four_axis_qpa import (
    conjugate,
    exceptional_pullback_pair,
    make_cover_function,
    prepare_pullbacks,
)

EXCHANGE = [0, 1, 2, 4, 3, 6, 5, 8, 7, 10, 9, 12, 11, 13, 15, 14]


def euler_form(homs, primes):
    H = Matrix(homs)
    G = zeros(len(homs))
    for i, j in enumerate(EXCHANGE):
        G[j, i] = 1
    assert H.det() == 1 and G.T * H * G == H
    T = H.inv() * H.T
    z = symbols("z")
    sectors = {}
    for sign, prime in zip((1, -1), primes, strict=True):
        basis = Matrix.hstack(*(G - sign * eye(G.rows)).nullspace())
        action = (basis.T * basis).inv() * basis.T * T * basis
        assert basis * action == T * basis
        gram = basis.T * H * basis
        polynomial = Poly(action.charpoly(z).as_expr(), z)
        assert polynomial.set_modulus(prime).is_irreducible
        assert gram.det() == 64
        sectors[str(sign)] = {
            "asymmetry_charpoly": [int(c) for c in polynomial.all_coeffs()],
            "irreducible_modulo": prime,
            "gram_determinant": int(gram.det()),
        }
    return {"asymmetry_trace": int(T.trace()), "sectors": sectors}


def verify_host(names, modules, primes, expected):
    assert all(
        conjugate(m).isomorphic_to(modules[j]) for m, j in zip(modules, EXCHANGE)
    )
    for i, m in enumerate(modules):
        assert m.is_indecomposable
        assert not any(
            m.isomorphic_to(n) for n in modules[:i] if n.dimension == m.dimension
        )
        assert gcd(m.hom_dimension_to(m), *(v[0] for v in m.radical_series())) == 1
    homs = [[m.hom_dimension_to(n) for n in modules] for m in modules]
    cover = make_cover_function(names, modules)
    rows = {}
    for i, name in enumerate(names):
        if i > EXCHANGE[i]:
            continue
        kernel, profile = cover(modules[i], radical_index=i)
        steps = [profile]
        while not kernel.is_zero:
            assert len(steps) < expected[i]
            kernel, profile = cover(kernel)
            steps.append(profile)
        assert len(steps) == expected[i] == expected[EXCHANGE[i]]
        rows[name] = steps
    return {
        "labels": names,
        "hom_source_rows": homs,
        "simple_pd": expected,
        "global_dimension": max(expected),
        "radical_and_successive_covers": rows,
        "euler": euler_form(homs, primes),
    }


def main():
    names, modules, simple, residual, mirror, _ = prepare_pullbacks()
    pair = exceptional_pullback_pair(modules, simple, residual, mirror)
    cases = [
        (
            "returning_pair",
            ["Y", "gY"],
            [residual, mirror],
            (19, 11),
            [2, 6, 5, 5, 5, 5, 5, 3, 3, 5, 5, 3, 3, 5, 6, 6],
        ),
        (
            "exceptional_pullback",
            ["W1", "W2"],
            pair,
            (13, 2),
            [2, 5, 4, 8, 8, 8, 8, 6, 6, 6, 6, 3, 3, 7, 7, 7],
        ),
    ]
    hosts = {
        key: verify_host(names + labels, modules + parts, primes, pd)
        for key, labels, parts, primes, pd in cases
    }
    assert [h["euler"]["asymmetry_trace"] for h in hosts.values()] == [-15, -9]
    print(
        json.dumps(
            {
                "field": "GF(2)",
                "qpa_rust": version("qpa-rust"),
                "exchange": EXCHANGE,
                "hosts": hosts,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
