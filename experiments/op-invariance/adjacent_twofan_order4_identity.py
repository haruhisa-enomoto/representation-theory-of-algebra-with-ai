#!/usr/bin/env python3
"""Exact certificate for the adjacent two-fan order-four identity.

The symbolic part treats rho^h, rho^lambda, rho^mu, rho^c, rho^d as
independent Laurent indeterminates and proves divisibility of the formal
swap difference by rho-1-t.  The finite part independently reconstructs the
Horn clauses vertex by vertex and compares every coefficient with the closed
formula on a fixed hostile scope.
"""

from __future__ import annotations

from collections import Counter
from itertools import product
import json
import time

import sympy as sp


CONVENTIONS = (
    "deleted-set grading; right-module Q factor ladders; "
    "rho=1+t; L=inner nonprojective-tail rails; "
    "R=outer noninjective-successor rails"
)


def choose(x, k):
    """Falling-factorial binomial, valid for symbolic x and fixed small k."""
    if k < 0:
        return sp.Integer(0)
    ans = sp.Integer(1)
    for j in range(k):
        ans *= x - j
    return sp.expand(ans / sp.factorial(k))


def closed_formula(h, lam, mu, om, hp, lp, mp, cp, dp, rho, t):
    """Equations (3.2)--(4.2) of the proof note.

    hp,lp,mp,cp,dp stand for rho^h,rho^lam,rho^mu,rho^c,rho^d.
    Keeping them independent makes the symbolic certificate stronger than
    substitution at particular integer counts.
    """

    a_lam = 1 + t * lp
    a_h = 1 + t * hp
    a_mu = 1 + t * mp

    g_lam = (
        lp * rho
        + h * t**2 * lp
        + lam * (h - lam) * t**4 * lp / rho
        + choose(lam, 2) * t**4 * (1 + rho) * lp / rho**2
    )
    p1 = hp / lp * (cp * a_lam * a_h - t * g_lam)

    def mu_power(shift):
        return mp * rho ** (-shift)

    def pair_loss(g, u):
        return t**2 * (
            choose(g, 2) * mp
            - choose(g - u, 2) * mp
            - u * (g - u) * mu_power(1)
            - choose(u, 2) * mu_power(2)
        )

    def base(g, u):
        return mp * (1 + g * t) + pair_loss(g, u)

    def bad_pair(q):
        return t**2 * mu_power(q)

    def triple_loss(q):
        return t**3 * (mp - mu_power(q))

    base_all = base(h, mu)
    upstream = hp / lp - 1 + t * (hp - 1 - lam * t)

    eligibility = (t * rho + lam * t**3) * (
        (mu - om) * (base(h - 1, mu - 1) - base_all)
        + (h - lam - mu + om) * (base(h - 1, mu) - base_all)
    )
    eligibility += t**3 * sum(
        choose(om, q)
        * choose(lam - om, 2 - q)
        * (base(h - 2, mu - q) - base_all)
        for q in range(3)
    )

    endpoint = sp.Integer(0)

    # Row M: w=0,k=3,Y a two-subset of K, and successor triples over it.
    for q in range(4):
        multiplicity = choose(om, q) * choose(lam - om, 3 - q)
        pair_sum = sum(
            choose(q, u) * choose(3 - q, 2 - u) * bad_pair(u)
            for u in range(3)
        )
        endpoint += multiplicity * t**4 * (
            pair_sum + triple_loss(q) + 3 * (mu - q) * triple_loss(1)
        )

    # Row A: w=2,k<=1,Y=W.
    r_only = mu - om
    neither = h - lam - mu + om
    for q in range(3):
        multiplicity = choose(r_only, q) * choose(neither, 2 - q)
        endpoint += multiplicity * (t**2 * rho + lam * t**4) * (
            bad_pair(q) + (mu - q) * triple_loss(1)
        )

    # Row B: w=1,k=2,Y={W, one K}.
    for q_w in range(2):
        wall_mult = choose(r_only, q_w) * choose(neither, 1 - q_w)
        for q_k in range(3):
            nonwall_mult = choose(om, q_k) * choose(lam - om, 2 - q_k)
            pair_sum = q_k * bad_pair(q_w + 1) + (2 - q_k) * bad_pair(q_w)
            endpoint += wall_mult * nonwall_mult * t**4 * (
                pair_sum
                + triple_loss(q_k)
                + 2 * (mu - q_w - q_k) * triple_loss(1)
            )

    all_upstream = hp / lp * (1 + t * lp)
    rejected = mp * cp * all_upstream
    rejected += t * (
        ((cp - 1) * all_upstream + upstream) * base_all
        + eligibility
        + endpoint
    )

    return lp * (dp * a_mu * p1 - t * rejected)


def symbolic_certificate():
    h, lam, mu, om = sp.symbols("h lambda mu omega")
    hp, lp, mp, cp, dp = sp.symbols(
        "Hpow Lpow Mpow Cpow Dpow", nonzero=True
    )
    rho, t = sp.symbols("rho t", nonzero=True)

    forward = closed_formula(h, lam, mu, om, hp, lp, mp, cp, dp, rho, t)
    reverse = closed_formula(h, mu, lam, om, hp, mp, lp, dp, cp, rho, t)
    numerator, denominator = sp.together(forward - reverse).as_numer_denom()

    quotient, remainder = sp.div(sp.Poly(numerator, rho), sp.Poly(rho - 1 - t, rho))
    remainder_expr = sp.expand(remainder.as_expr())
    specialized = sp.expand(numerator.subs(rho, 1 + t))

    if remainder_expr != 0 or specialized != 0:
        raise AssertionError("formal swap difference is not divisible by rho-1-t")

    return {
        "status": "PASS",
        "formal_counts": ["h", "lambda", "mu", "omega", "c", "d"],
        "independent_power_symbols": [
            "rho^h",
            "rho^lambda",
            "rho^mu",
            "rho^c",
            "rho^d",
        ],
        "divisor": "rho-1-t",
        "remainder": "0",
        "specialization_numerator_at_rho_1_plus_t": "0",
        "numerator_operations": int(sp.count_ops(numerator)),
        "quotient_operations": int(sp.count_ops(quotient.as_expr())),
        "denominator_operations": int(sp.count_ops(denominator)),
    }


def q_poly(types, c=0, d=0):
    """Independent vertex-level Horn enumerator for Delta(J;L,R;c,d).

    types[j]=(alpha,beta), with alpha=1 iff x_j is projective and beta=1
    iff y_j is injective.  Thus j is in L iff alpha=0 and in R iff beta=0.
    """

    h = len(types)
    labels = ["a"] + [f"x{j}" for j in range(h)]
    labels += [f"c{i}" for i in range(c)] + ["m"]
    labels += [f"y{j}" for j in range(h)]
    labels += [f"d{i}" for i in range(d)] + ["z"]
    labels += [f"s{j}" for j, (_, beta) in enumerate(types) if not beta]
    labels += [f"p{j}" for j, (alpha, _) in enumerate(types) if not alpha]
    out = Counter()

    def endpoint_good(selected, inner, first_stubs, outer, second_stubs):
        if second_stubs:
            return True
        ell = len(outer)
        if "m" not in selected or ell < 2:
            return False
        if first_stubs:
            return True
        for j in inner:
            alpha, _ = types[j]
            if alpha and ell - 1 - (j in outer) > 0:
                return True
        nonprojective = {j for j in inner if not types[j][0]}
        overlap = len(nonprojective & outer)
        flux = (ell - 1) * (len(nonprojective) - 1) - overlap
        return "a" in selected and flux > 0

    for bits in product((0, 1), repeat=len(labels)):
        selected = {labels[j] for j, bit in enumerate(bits) if bit}
        inner = {j for j in range(h) if f"x{j}" in selected}
        first_stubs = {j for j in range(c) if f"c{j}" in selected}
        outer = {j for j in range(h) if f"y{j}" in selected}
        second_stubs = {j for j in range(d) if f"d{j}" in selected}

        if any(not types[j][0] and "a" not in selected for j in inner):
            continue

        first_good = bool(
            first_stubs
            or any(types[j][0] for j in inner)
            or (
                "a" in selected
                and sum(not types[j][0] for j in inner) >= 2
            )
        )
        if "m" in selected and not first_good:
            continue

        invalid = False
        for j in outer:
            reduced = inner - {j}
            arm_good = bool(
                first_stubs
                or any(types[k][0] for k in reduced)
                or (
                    "a" in selected
                    and sum(not types[k][0] for k in reduced) >= 2
                )
            )
            if "m" not in selected or not arm_good:
                invalid = True
                break
        if invalid:
            continue

        z_good = endpoint_good(
            selected, inner, first_stubs, outer, second_stubs
        )
        if "z" in selected and not z_good:
            continue

        for j, (_, beta) in enumerate(types):
            if not beta and f"s{j}" in selected:
                if "z" not in selected or not endpoint_good(
                    selected,
                    inner,
                    first_stubs,
                    outer - {j},
                    second_stubs,
                ):
                    invalid = True
                    break
        if invalid:
            continue

        out[sum(bits)] += 1

    return out


def numeric_closed_poly(types, c, d, t):
    h = len(types)
    lam = sum(not alpha for alpha, _ in types)
    mu = sum(not beta for _, beta in types)
    om = sum((not alpha) and (not beta) for alpha, beta in types)
    rho = 1 + t
    return sp.cancel(
        closed_formula(
            h,
            lam,
            mu,
            om,
            rho**h,
            rho**lam,
            rho**mu,
            rho**c,
            rho**d,
            rho,
            t,
        )
    )


def coefficients(expr, t):
    poly = sp.Poly(sp.cancel(expr), t)
    return [int(poly.nth(j)) for j in range(poly.degree() + 1)]


def enumerator_certificate():
    t = sp.symbols("t")
    rail_types = tuple(product((0, 1), repeat=2))
    cases = []

    # Exhaustive ordered four-type assignments, including every c,d<=1.
    for h in range(1, 4):
        for types in product(rail_types, repeat=h):
            for c, d in product(range(2), repeat=2):
                cases.append((f"all_small_h{h}", types, c, d))

    hostile = [
        ("d4", ((0, 1),) * 3, 0, 0),
        ("sixteen_vertex", ((0, 1),) * 3 + ((0, 0),), 0, 0),
        ("all_tail_all_successor_h4", ((0, 0),) * 4, 0, 0),
        ("one_each_four_types", ((0, 0), (0, 1), (1, 0), (1, 1)), 1, 2),
        ("all_tail_h5", ((0, 1),) * 5, 0, 0),
        ("all_tail_one_successor_h5", ((0, 1),) * 4 + ((0, 0),), 0, 0),
        ("mixed_h5_left_stub", ((1, 1),) * 3 + ((0, 0), (1, 0)), 1, 0),
        ("all_tail_successor_h4_stubs", ((0, 0),) * 4, 1, 1),
    ]
    cases.extend(hostile)

    mandatory = {}
    total_subsets = 0
    max_vertices = 0
    start = time.perf_counter()

    for label, types, c, d in cases:
        exact = q_poly(types, c, d)
        exact_coeffs = [exact[j] for j in range(max(exact, default=-1) + 1)]
        formula_coeffs = coefficients(numeric_closed_poly(types, c, d, t), t)
        if exact_coeffs != formula_coeffs:
            raise AssertionError(
                f"coefficient mismatch: {label}, types={types}, c={c}, d={d}"
            )

        n_vertices = 3 + 2 * len(types) + sum(not a for a, _ in types)
        n_vertices += sum(not b for _, b in types) + c + d
        total_subsets += 2**n_vertices
        max_vertices = max(max_vertices, n_vertices)

        if label in {"d4", "sixteen_vertex"}:
            mandatory[label] = exact_coeffs
        if label == "all_small_h1" and types == ((1, 1),) and c == d == 1:
            mandatory["st1_c1_d1"] = exact_coeffs

    elapsed = time.perf_counter() - start
    return {
        "status": "PASS",
        "cases": len(cases),
        "exhaustive_small_scope": (
            "every ordered four-type rail assignment for 1<=h<=3 and "
            "every 0<=c,d<=1"
        ),
        "exhaustive_small_cases": sum(4 * 4**h for h in range(1, 4)),
        "hostile_cases": len(hostile),
        "maximum_vertices": max_vertices,
        "vertex_subsets_checked_with_multiplicity": total_subsets,
        "coefficient_comparison": "exact equality at every degree",
        "runtime_seconds": round(elapsed, 6),
        "mandatory_profiles_deleted_grading": mandatory,
    }


def main():
    total_start = time.perf_counter()
    symbolic = symbolic_certificate()
    enumerator = enumerator_certificate()
    result = {
        "experiment": "adjacent_twofan_order4_identity",
        "date": "2026-07-13",
        "conventions": CONVENTIONS,
        "command": "bash tools/uv-run python experiments/op-invariance/adjacent_twofan_order4_identity.py",
        "symbolic_certificate": symbolic,
        "enumerator_certificate": enumerator,
        "total_runtime_seconds": round(time.perf_counter() - total_start, 6),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
