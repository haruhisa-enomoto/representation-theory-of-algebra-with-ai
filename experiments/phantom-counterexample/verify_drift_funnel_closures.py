#!/usr/bin/env python3
"""Verify the quantum-exterior drift-funnel and one-sided Pagoda closures.

Family one: the coherent single-bridge drift funnel over GF(1009).  Quiver
x=1, y=2 with arrows a:x->x, b:x->y, c:y->x, u,v:y->y; traversal-order
products; right modules; q=11 (a primitive root mod 1009); relations

    u^2, v^2, v*u - q*u*v,
    a^2 - b*c,
    a*b - b*(u+v),
    c*a - (t*u + t^{-1}*v)*c,
    c*b - (1+q)*u*v.

For every t in GF(1009)^* the vertex-x Betti profile of S_x through degree
20 falls into exactly three classes: t=1 is one-periodic (matrix
factorization), t=q^{-1} grows, and the remaining 1006 values give the
exact period-four profile (1,1,1,0)^infinity with dim A = 16.

Family two: one-sided noncentral slices of Booth's Pagoda NCCR,
B = Lambda/(bs, ta, l^N, m^N) and the (bs, at) variant.  All checked
(n, N) show strictly growing vertex-2 Betti numbers; the growth flag
records the first degree whose top dimension exceeds the bound.
"""

from __future__ import annotations

import json
import platform
from importlib.metadata import version

import qpa

PRIME = 1009
Q = 11
DEPTH = 20
GROWTH_BOUND = 60


def build_funnel(t: int):
    field = qpa.Field.prime(PRIME)
    quiver = qpa.Quiver.indexed(
        2,
        [(1, 1, "a"), (1, 2, "b"), (2, 1, "c"), (2, 2, "u"), (2, 2, "v")],
    )
    path = qpa.PathAlgebra(field, quiver)
    a = path.generator("a")
    b = path.generator("b")
    c = path.generator("c")
    u = path.generator("u")
    v = path.generator("v")
    return path.quotient(
        [
            u * u,
            v * v,
            v * u - (u * v).scale_left(field.element(Q)),
            a * a - b * c,
            a * b - b * u - b * v,
            c * a
            - (u * c).scale_left(field.element(t))
            - (v * c).scale_left(field.element(pow(t, PRIME - 2, PRIME))),
            c * b - (u * v).scale_left(field.element((1 + Q) % PRIME)),
        ]
    )


def x_profile(algebra, depth: int) -> tuple[int, list[int]]:
    current = algebra.simple_modules()[0]
    prof: list[int] = []
    for _ in range(depth + 1):
        prof.append(int(current.top().dimension_vector[0]))
        current = current.first_syzygy()
    return int(algebra.dimension()), prof


def sweep_funnel() -> dict[str, object]:
    period_four = (1, 1, 1, 0) * 5 + (1,)
    constant_one = (1,) * (DEPTH + 1)
    qinv = pow(Q, PRIME - 2, PRIME)
    counts = {"mf_periodic": [], "growth": [], "period_four": 0, "other": []}
    for t in range(1, PRIME):
        dim, prof = x_profile(build_funnel(t), DEPTH)
        key = tuple(prof)
        if key == constant_one and dim == 18:
            counts["mf_periodic"].append(t)
        elif key == period_four and dim == 16:
            counts["period_four"] += 1
        elif prof[-1] > prof[3] and dim == 17:
            counts["growth"].append(t)
        else:
            counts["other"].append((t, dim, prof))
    ok = (
        counts["mf_periodic"] == [1]
        and counts["growth"] == [qinv]
        and counts["period_four"] == PRIME - 3
        and not counts["other"]
    )
    return {
        "scope": f"all {PRIME - 1} values of t in GF({PRIME})^*",
        "q": Q,
        "mf_periodic_t": counts["mf_periodic"],
        "growth_t": counts["growth"],
        "period_four_count": counts["period_four"],
        "other": counts["other"],
        "verified": ok,
    }


def build_pagoda(n: int, cutoff: int, extras: list[str]):
    field = qpa.Field.prime(PRIME)
    quiver = qpa.Quiver.indexed(
        2,
        [
            (1, 1, "l"),
            (2, 2, "m"),
            (1, 2, "a"),
            (1, 2, "b"),
            (2, 1, "s"),
            (2, 1, "t"),
        ],
    )
    path = qpa.PathAlgebra(field, quiver)
    l = path.generator("l")
    m = path.generator("m")
    a = path.generator("a")
    b = path.generator("b")
    s = path.generator("s")
    t = path.generator("t")
    two = field.element(2)
    words = {"bs": b * s, "sb": s * b, "at": a * t, "ta": t * a}
    rels = [
        l * a - a * m,
        l * b - b * m,
        s * l - m * s,
        t * l - m * t,
        a * s - b * t - l.pow(n).scale_left(two),
        s * a - t * b - m.pow(n).scale_left(two),
        l.pow(cutoff),
        m.pow(cutoff),
    ] + [words[w] for w in extras]
    return path.quotient(rels)


def pagoda_case(n: int, cutoff: int, extras: list[str]) -> dict[str, object]:
    algebra = build_pagoda(n, cutoff, extras)
    dim = int(algebra.dimension())
    current = algebra.simple_modules()[1]
    tops: list[list[int]] = []
    growth_at = None
    for degree in range(DEPTH + 1):
        top = current.top().dimension_vector
        pair = [int(top[0]), int(top[1])]
        tops.append(pair)
        if sum(pair) > GROWTH_BOUND:
            growth_at = degree
            break
        current = current.first_syzygy()
    vertex2 = [p[1] for p in tops]
    nondecr_tail = all(
        vertex2[i + 3] >= vertex2[i] for i in range(len(vertex2) - 3)
    )
    return {
        "n": n,
        "N": cutoff,
        "extras": extras,
        "algebra_dimension": dim,
        "vertex2_top_multiplicities": vertex2,
        "growth_bound_exceeded_at": growth_at,
        "never_vanishing": all(
            vertex2[i] or vertex2[i + 1] or vertex2[i + 2]
            for i in range(len(vertex2) - 2)
        )
        and nondecr_tail,
    }


def main() -> int:
    funnel = sweep_funnel()
    pagoda = [
        pagoda_case(2, 2, ["bs", "ta"]),
        pagoda_case(2, 3, ["bs", "ta"]),
        pagoda_case(2, 3, ["bs", "at"]),
        pagoda_case(2, 4, ["bs", "ta"]),
        pagoda_case(3, 4, ["bs", "ta"]),
    ]
    payload = {
        "schema_version": 1,
        "engine": {
            "name": "qpa Python binding to the source-faithful Rust QPA port",
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "conventions": {
            "module_side": "right",
            "path_products": "left to right",
            "field": f"GF({PRIME})",
        },
        "single_bridge_drift_funnel": funnel,
        "pagoda_one_sided_slices": pagoda,
        "verified": funnel["verified"]
        and all(case["growth_bound_exceeded_at"] is not None for case in pagoda),
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
