#!/usr/bin/env python3
"""Verify the three-vertex routing closures for the Extension front.

Three architectures glue the marked loop vertex x to the quantum exterior
corner L_q at y through a third vertex z (see the note of the same date).

Mirror-corner family: x --b--> y --c--> z --d--> x with corners L_q at y
and L_{q'} at z, transports u*c = c*tau1, v*c = c*tau2.  Quantum
commutation forces tau2*tau1 = q*tau1*tau2, giving the Moebius constraint
q' = (q - theta*phi)/(1 - theta*phi*q) for tau1 = s + theta*t,
tau2 = phi*s + t.  The diamonds force da = (tau1+tau2)d,
cdb = (1+q)uv, dbc = (1+theta)(1+phi)(1+q')st, with no kills.  The forced
transport match makes k1*a = k2*cd exactly, so the self-similar kernel
element (a, -cd) persists at every stage: the vertex-x Betti column is
constantly 1 and the total Betti tops are constantly (1,1,0) -- the
bounded-ladder outcome class.

Scatter family: kill u*c = 0, keep v*c = c*s; the kill removes the u-term
from both sides of the aaa diamond simultaneously, so the transports still
match and the same bounded class results, for every q'.

Sink family (closed full line): the two-vertex generic-t funnel plus a
sink arrow f: x -> z with P_z = k simple projective, coupled transport
a*f = b*c*f and the aaf-diamond-forced companion kill
b*(cf - u*cf - v*cf) = 0.  Kills into the sink are debt-free (spawned
kernel elements end at z and are covered by the simple projective), and
dim P_x becomes odd, but the funnel core is invariant: over all 1008
t in GF(1009)^*, 1005 values give the period-four class, t = 1 the
bounded ladder, t = q^{-1} the universal growth class with x-prefix
1,1,1,1,2,2,2,3,4,4,5,7,8,..., and t = -1 a dim-21 period-four variant.
"""

from __future__ import annotations

import json
import platform
from importlib.metadata import version

import qpa

PRIME = 1009
Q = 11
BOUND = 40

GROWTH_PREFIX = [1, 1, 1, 1, 2, 2, 2, 3, 4, 4, 5, 7, 8]


def _sc(field, x, k):
    return x.scale_left(field.element(k % PRIME))


def build_mirror(q: int, theta: int, phi: int):
    pi = (theta * phi) % PRIME
    den = (1 - pi * q) % PRIME
    if den == 0:
        return None
    qp = ((q - pi) * pow(den, PRIME - 2, PRIME)) % PRIME
    field = qpa.Field.prime(PRIME)
    quiver = qpa.Quiver.indexed(
        3,
        [
            (1, 1, "a"),
            (1, 2, "b"),
            (2, 2, "u"),
            (2, 2, "v"),
            (2, 3, "c"),
            (3, 3, "s"),
            (3, 3, "t"),
            (3, 1, "d"),
        ],
    )
    path = qpa.PathAlgebra(field, quiver)
    a = path.generator("a")
    b = path.generator("b")
    u = path.generator("u")
    v = path.generator("v")
    c = path.generator("c")
    s = path.generator("s")
    t = path.generator("t")
    d = path.generator("d")

    def lin(base_s, base_t, ks, kt):
        parts = []
        if ks % PRIME:
            parts.append(_sc(field, base_s, ks))
        if kt % PRIME:
            parts.append(_sc(field, base_t, kt))
        expr = parts[0]
        for p in parts[1:]:
            expr = expr + p
        return expr

    delta = ((1 + theta) * (1 + phi) * (1 + qp)) % PRIME
    return path.quotient(
        [
            u * u,
            v * v,
            v * u - _sc(field, u * v, q),
            s * s,
            t * t,
            t * s - _sc(field, s * t, qp),
            u * c - lin(c * s, c * t, 1, theta),
            v * c - lin(c * s, c * t, phi, 1),
            d * a - lin(s * d, t * d, 1 + phi, 1 + theta),
            a * b - b * u - b * v,
            a * a - b * c * d,
            c * d * b - _sc(field, u * v, 1 + q),
            d * b * c - _sc(field, s * t, delta) if delta else d * b * c,
        ]
    )


def build_scatter(qp: int):
    field = qpa.Field.prime(PRIME)
    quiver = qpa.Quiver.indexed(
        3,
        [
            (1, 1, "a"),
            (1, 2, "b"),
            (2, 2, "u"),
            (2, 2, "v"),
            (2, 3, "c"),
            (3, 3, "s"),
            (3, 3, "t"),
            (3, 1, "d"),
        ],
    )
    path = qpa.PathAlgebra(field, quiver)
    a = path.generator("a")
    b = path.generator("b")
    u = path.generator("u")
    v = path.generator("v")
    c = path.generator("c")
    s = path.generator("s")
    t = path.generator("t")
    d = path.generator("d")
    return path.quotient(
        [
            u * u,
            v * v,
            v * u - _sc(field, u * v, Q),
            s * s,
            t * t,
            t * s - _sc(field, s * t, qp),
            u * c,
            v * c - c * s,
            d * a - s * d,
            a * b - b * u - b * v,
            a * a - b * c * d,
            c * d * b - _sc(field, u * v, 1 + Q),
            d * b * c,
        ]
    )


def build_sink(t: int):
    field = qpa.Field.prime(PRIME)
    quiver = qpa.Quiver.indexed(
        3,
        [
            (1, 1, "a"),
            (1, 2, "b"),
            (2, 1, "c"),
            (2, 2, "u"),
            (2, 2, "v"),
            (1, 3, "f"),
        ],
    )
    path = qpa.PathAlgebra(field, quiver)
    a = path.generator("a")
    b = path.generator("b")
    c = path.generator("c")
    u = path.generator("u")
    v = path.generator("v")
    f = path.generator("f")
    tinv = pow(t, PRIME - 2, PRIME)
    return path.quotient(
        [
            u * u,
            v * v,
            v * u - _sc(field, u * v, Q),
            a * a - b * c,
            a * b - b * u - b * v,
            c * a - _sc(field, u * c, t) - _sc(field, v * c, tinv),
            c * b - _sc(field, u * v, 1 + Q),
            a * f - b * c * f,
            b * c * f - b * u * c * f - b * v * c * f,
        ]
    )


def profile(algebra, depth: int):
    current = algebra.simple_modules()[0]
    tops = []
    grew = False
    for _ in range(depth + 1):
        top = current.top().dimension_vector
        trip = (int(top[0]), int(top[1]), int(top[2]))
        tops.append(trip)
        if sum(trip) > BOUND:
            grew = True
            break
        current = current.first_syzygy()
    return int(algebra.dimension()), tops, grew


def check_bounded(algebra, depth: int) -> bool:
    dim, tops, grew = profile(algebra, depth)
    return (not grew) and all(p == (1, 1, 0) for p in tops[1:])


def mirror_and_scatter() -> dict[str, object]:
    rigid = [(q, th, ph) for q in (11, 2, 5) for (th, ph) in ((0, 0),)]
    twisted = [
        (Q, 1, 0),
        (Q, 1, 2),
        (Q, 1, 3),
        (Q, 1, 500),
        (Q, 2, 0),
        (Q, 2, 2),
        (Q, 2, 3),
        (Q, 1008, 2),
        (Q, 1, 1008),
    ]
    cases = rigid + twisted
    results = []
    for q, th, ph in cases:
        algebra = build_mirror(q, th, ph)
        ok = algebra is not None and check_bounded(algebra, 30)
        results.append({"q": q, "theta": th, "phi": ph, "bounded_110": ok})
    scatter = []
    for qp in (11, 92, 2, 5, 1008, 1, 500):
        scatter.append(
            {"q_prime": qp, "bounded_110": check_bounded(build_scatter(qp), 30)}
        )
    ok = all(r["bounded_110"] for r in results) and all(
        r["bounded_110"] for r in scatter
    )
    return {
        "scope": (
            "mirror: rigid (theta,phi)=(0,0) for q in {11,2,5} plus nine "
            "twisted (theta,phi) pilots at q=11; scatter: seven q' values"
        ),
        "mirror_cases": results,
        "scatter_cases": scatter,
        "verified": ok,
    }


def sink_line() -> dict[str, object]:
    period_x = (1, 1, 1, 0) * 6 + (1,)
    counts = {"period_four": 0, "bounded": [], "growth": [], "other": []}
    for t in range(1, PRIME):
        dim, tops, grew = profile(build_sink(t), 24)
        xs = tuple(p[0] for p in tops)
        if grew and xs[: len(GROWTH_PREFIX)] == tuple(GROWTH_PREFIX):
            counts["growth"].append(t)
        elif not grew and xs == (1,) * 25 and dim == 23:
            counts["bounded"].append(t)
        elif not grew and xs == period_x and dim in (20, 21):
            counts["period_four"] += 1
        else:
            counts["other"].append((t, dim, [list(p) for p in tops[:10]]))
    qinv = pow(Q, PRIME - 2, PRIME)
    ok = (
        counts["period_four"] == PRIME - 3
        and counts["bounded"] == [1]
        and counts["growth"] == [qinv]
        and not counts["other"]
    )
    return {
        "scope": f"all {PRIME - 1} values of t in GF({PRIME})^*",
        "period_four_count": counts["period_four"],
        "bounded_t": counts["bounded"],
        "growth_t": counts["growth"],
        "growth_x_prefix": GROWTH_PREFIX,
        "other": counts["other"],
        "verified": ok,
    }


def main() -> int:
    routing = mirror_and_scatter()
    sink = sink_line()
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
            "q": Q,
        },
        "mirror_and_scatter": routing,
        "coupled_sink_line": sink,
        "verified": bool(routing["verified"]) and bool(sink["verified"]),
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
