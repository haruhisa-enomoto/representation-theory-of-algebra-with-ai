#!/usr/bin/env python3
"""Verify the radical-square-zero star-quiver cliques and the m = n wall.

Over A_k = kQ/rad^2 with Q the star quiver (loop u at vertex 1, arrows
b_i: i -> 1 for i = 2..k+1), every syzygy of a non-projective module is
semisimple, so all-degree self-orthogonality reduces to socle-covering
combinatorics (see the note of the same date).  The string letters

    N_i = (x --u--> y <--b_i-- z_i),   Omega N_i = S_1,

are discrete, of infinite projective dimension, and all-degree
self-orthogonal, and U = P_1 + N_2 + ... + N_{k+1} is an exact n-clique
(n = k+1) of pairwise all-degree-orthogonal indecomposables with
infinite-pd members.  The natural (n+1)-st letter, the injective
envelope I_1 of S_1, is blocked by branch counting: its k syzygy
branches (u, -b_i) are covered only diagonally by Hom(P_1, -), giving
dim Ext^1(I_1, P_1) = k - 1; at k = 1 the letter collapses (I_1 = N_2).

The theta-family (two arrows b, b' from one leaf, M(theta) with
b' = theta * b) reproduces the drift-wall signature: diagonal Ext
profile [1, 0, ..., 0], cross profiles identically zero -- the
one-dimensional diagonal class is the Kodaira-Spencer tangent of the
family.  Discrete letters cap at m = n in every stratum closed here.
"""

from __future__ import annotations

import json
import platform
from importlib.metadata import version

import qpa

PRIME = 1009
DEPTH = 12


def _field():
    return qpa.Field.prime(PRIME)


def build_star(k: int):
    arrows = [(1, 1, "u")] + [(i, 1, f"b{i}") for i in range(2, k + 2)]
    quiver = qpa.Quiver.indexed(k + 1, arrows)
    path = qpa.PathAlgebra(_field(), quiver)
    u = path.generator("u")
    rels = [u * u] + [path.generator(f"b{i}") * u for i in range(2, k + 2)]
    return path.quotient(rels)


def n_letter(algebra, k: int, i: int):
    dims = [2] + [0] * k
    dims[i - 1] = 1
    mats = [("u", [[0, 1], [0, 0]]), (f"b{i}", [[0, 1]])]
    return algebra.module_from_integer_matrices(dims, mats)


def i1_letter(algebra, k: int):
    dims = [2] + [1] * k
    mats = [("u", [[0, 1], [0, 0]])] + [
        (f"b{i}", [[0, 1]]) for i in range(2, k + 2)
    ]
    return algebra.module_from_integer_matrices(dims, mats)


def ext_profile(src, tgt, depth: int = DEPTH) -> list[int]:
    out = []
    current = src
    for _ in range(depth):
        out.append(int(current.ext1(tgt).dimension))
        current = current.first_syzygy()
    return out


def close_star(k: int) -> dict[str, object]:
    algebra = build_star(k)
    n = k + 1
    p1 = list(algebra.indecomposable_projectives())[0]
    letters = [("P1", p1)] + [
        (f"N{i}", n_letter(algebra, k, i)) for i in range(2, k + 2)
    ]
    failures = []
    pairs = 0
    for name_s, mod_s in letters:
        if name_s == "P1":
            continue
        for name_t, mod_t in letters:
            profile = ext_profile(mod_s, mod_t)
            pairs += 1
            if any(profile):
                failures.append({"pair": f"{name_s}->{name_t}", "profile": profile})
    indecomposable = all(
        mod.is_indecomposable() if callable(mod.is_indecomposable) else mod.is_indecomposable
        for _, mod in letters
    )
    i1 = i1_letter(algebra, k)
    i1_p1 = int(i1.ext1(p1).dimension)
    i1_blocked = i1_p1 == k - 1
    collapse = None
    if k == 1:
        n2 = n_letter(algebra, 1, 2)
        collapse = bool(n2.isomorphic_to(i1))
    return {
        "n": n,
        "algebra_dimension": int(algebra.dimension()),
        "clique_size": len(letters),
        "profiles_checked": pairs,
        "profile_depth": DEPTH,
        "failures": failures,
        "letters_indecomposable": indecomposable,
        "ext1_I1_P1": i1_p1,
        "i1_blocked_as_predicted": i1_blocked,
        "k1_collapse_N_equals_I1": collapse,
        "verified": (not failures)
        and indecomposable
        and i1_blocked
        and (collapse is not False),
    }


def close_theta_family() -> dict[str, object]:
    quiver = qpa.Quiver.indexed(2, [(1, 1, "u"), (2, 1, "b"), (2, 1, "bp")])
    path = qpa.PathAlgebra(_field(), quiver)
    u = path.generator("u")
    algebra = path.quotient(
        [u * u, path.generator("b") * u, path.generator("bp") * u]
    )

    def letter(theta: int):
        return algebra.module_from_integer_matrices(
            [2, 1],
            [("u", [[0, 1], [0, 0]]), ("b", [[0, 1]]), ("bp", [[0, theta % PRIME]])],
        )

    thetas = list(range(6))
    mods = {t: letter(t) for t in thetas}
    wall = [1] + [0] * (DEPTH - 1)
    diag_ok = all(ext_profile(m, m) == wall for m in mods.values())
    cross_ok = all(
        not any(ext_profile(mods[s], mods[t]))
        for s in thetas
        for t in thetas
        if s != t
    )
    return {
        "scope": f"all ordered pairs of M(theta), theta in {{0..5}}, depth {DEPTH}",
        "algebra_dimension": int(algebra.dimension()),
        "diagonal_is_wall": diag_ok,
        "cross_all_zero": cross_ok,
        "verified": diag_ok and cross_ok,
    }


def main() -> int:
    stars = {f"k{k}": close_star(k) for k in (1, 2, 3)}
    theta = close_theta_family()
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
        "star_cliques": stars,
        "theta_family": theta,
        "verified": all(s["verified"] for s in stars.values())
        and bool(theta["verified"]),
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
