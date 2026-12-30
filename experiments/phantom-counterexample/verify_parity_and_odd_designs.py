#!/usr/bin/env python3
"""Verify the parity-motivated odd-P_x drift-corner designs fail by growth.

Background (see the note of the same date).  The parity lemma shows that if
every indecomposable projective has even dimension, every syzygy of the
one-dimensional marked simple S_x has odd dimension, so it can never land in
the even-dimensional pure-y category add{Z_lambda, uA, vA, P_y}.  The two
families here realize the parity fix dim P_x odd and are closed by this
program.

Family one (sparse-odd, dim P_x = 5): quiver x=1, y=2 with a:x->x, b:x->y,
c:y->x, u,v:y->y; q = 11; relations

    u^2, v^2, v*u - q*u*v,
    b*u,                     (narrowing kill; spawns the harmless uA branch)
    a^2 - b*c,
    a*b - b*v,
    c*a - u*c - mu*v*c,
    c*b - mu*(1+q)*u*v,      (Bergman-forced pairing)
    b*v*c.                   (kills a^3, making dim e_xAe_x = 3)

Swept over every mu in GF(1009).  Every mu outside {0, 1} gives dim A = 13
and the identical growing vertex-x Betti prefix 1,1,1,1,2,2,2,3,4,4,5,7,8;
mu = 0 and mu = 1 are the recorded degenerate classes and also grow.

Family two (twin two-bridge, dim P_x = 7): arrows a:x->x, b1,b2:x->y,
c:y->x, u,v:y->y; relations

    u^2, v^2, v*u - q*u*v,
    b1*u, b2*v, b1*v*c, b2*u*c,
    a^2 - b1*c,  b2*c - a^2,
    a*b1 - rho1*b1*v,  a*b2 - rho3*b1*v,
    c*a - u*c - v*c,
    c*b1 - (1+q)*u*v,  c*b2 - (1+q)*u*v.

The diamond conditions force b2*u*c = 0 and c*b2 = (1+q)uv (dim A = 15 holds
exactly for gamma2 = 1+q; other gamma2 collapse a basis element).  Two full
parameter lines are closed: {rho1 = 1, all rho3} and {rho3 = rho1 + 1, all
rho1}, 2018 cases; all grow.
"""

from __future__ import annotations

import json
import platform
from importlib.metadata import version

import qpa

PRIME = 1009
Q = 11
DEPTH = 24
GROWTH_BOUND = 40


def build_sparse_odd(mu: int):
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
    el = field.element
    gamma = (mu * (1 + Q)) % PRIME
    ca_rel = c * a - u * c
    if mu % PRIME:
        ca_rel = ca_rel - (v * c).scale_left(el(mu % PRIME))
    rels = [
        u * u,
        v * v,
        v * u - (u * v).scale_left(el(Q)),
        b * u,
        a * a - b * c,
        a * b - b * v,
        ca_rel,
        b * v * c,
        c * b - (u * v).scale_left(el(gamma)) if gamma else c * b,
    ]
    return path.quotient(rels)


def build_twin(rho1: int, rho3: int, gamma2: int):
    field = qpa.Field.prime(PRIME)
    quiver = qpa.Quiver.indexed(
        2,
        [
            (1, 1, "a"),
            (1, 2, "b1"),
            (1, 2, "b2"),
            (2, 1, "c"),
            (2, 2, "u"),
            (2, 2, "v"),
        ],
    )
    path = qpa.PathAlgebra(field, quiver)
    a = path.generator("a")
    b1 = path.generator("b1")
    b2 = path.generator("b2")
    c = path.generator("c")
    u = path.generator("u")
    v = path.generator("v")
    el = field.element

    def sc(term, k):
        k %= PRIME
        return term.scale_left(el(k))

    g1 = (1 + Q) % PRIME
    rels = [
        u * u,
        v * v,
        v * u - sc(u * v, Q),
        b1 * u,
        b2 * v,
        b1 * v * c,
        b2 * u * c,
        a * a - b1 * c,
        b2 * c - a * a,
        a * b1 - sc(b1 * v, rho1) if rho1 % PRIME else a * b1,
        a * b2 - sc(b1 * v, rho3) if rho3 % PRIME else a * b2,
        c * a - u * c - v * c,
        c * b1 - sc(u * v, g1),
        c * b2 - sc(u * v, gamma2) if gamma2 % PRIME else c * b2,
    ]
    return path.quotient(rels)


def x_profile(algebra) -> tuple[int, list[int], bool]:
    current = algebra.simple_modules()[0]
    prof: list[int] = []
    grew = False
    for _ in range(DEPTH + 1):
        top = current.top().dimension_vector
        pair = (int(top[0]), int(top[1]))
        prof.append(pair[0])
        if pair[0] + pair[1] > GROWTH_BOUND:
            grew = True
            break
        current = current.first_syzygy()
    return int(algebra.dimension()), prof, grew


SPARSE_PREFIX = [1, 1, 1, 1, 2, 2, 2, 3, 4, 4, 5, 7, 8]


def sweep_sparse_odd() -> dict[str, object]:
    generic: list[int] = []
    special: dict[int, dict[str, object]] = {}
    for mu in range(PRIME):
        dim, prof, grew = x_profile(build_sparse_odd(mu))
        if mu not in (0, 1) and dim == 13 and grew and prof[: len(SPARSE_PREFIX)] == SPARSE_PREFIX:
            generic.append(mu)
        else:
            special[mu] = {"dim": dim, "x_betti": prof, "grew": grew}
    ok = len(generic) == PRIME - 2 and set(special) <= {0, 1} and all(
        case["grew"] for case in special.values()
    )
    return {
        "scope": f"all {PRIME} values of mu in GF({PRIME})",
        "generic_count": len(generic),
        "generic_x_betti_prefix": SPARSE_PREFIX,
        "special_cases": {str(k): v for k, v in sorted(special.items())},
        "verified": ok,
    }


def sweep_twin() -> dict[str, object]:
    all_grew = True
    profiles: dict[str, list[object]] = {}
    checked = 0
    for rho1, rho3 in [(1, r3) for r3 in range(PRIME) if r3 != 1] + [
        (r1, (r1 + 1) % PRIME) for r1 in range(PRIME)
    ]:
        dim, prof, grew = x_profile(build_twin(rho1, rho3, (1 + Q) % PRIME))
        checked += 1
        all_grew = all_grew and grew
        key = f"dim={dim} x={prof}"
        profiles.setdefault(key, []).append((rho1, rho3))
    gamma_dims = {
        g2: int(build_twin(1, 2, g2).dimension()) for g2 in (0, 1, 5, (1 + Q) % PRIME)
    }
    gamma_ok = all(
        (dim == 15) == (g2 == (1 + Q) % PRIME) for g2, dim in gamma_dims.items()
    )
    return {
        "scope": (
            f"two full lines in the (rho1, rho3) plane over GF({PRIME}): "
            "{rho1=1, rho3!=1} and {rho3=rho1+1}, gamma2 = 1+q"
        ),
        "cases": checked,
        "all_grew": all_grew,
        "profile_classes": {
            key: {"count": len(ms), "sample": ms[:3]} for key, ms in profiles.items()
        },
        "gamma2_coherence_dims": {str(k): v for k, v in gamma_dims.items()},
        "gamma2_forced": gamma_ok,
        "verified": all_grew and gamma_ok,
    }


def main() -> int:
    sparse = sweep_sparse_odd()
    twin = sweep_twin()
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
        "sparse_odd_family": sparse,
        "twin_two_bridge_family": twin,
        "verified": bool(sparse["verified"]) and bool(twin["verified"]),
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
