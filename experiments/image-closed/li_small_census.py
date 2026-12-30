#!/usr/bin/env python3
"""First-principles census of the image-closed lattice L_I for small algebras.

Machinery: subcat.gf2rep (promoted from this script 2026-07-12); conventions
are documented there and in the image-closed thread ledger. In brief: left
modules over GF(2) as quiver representations, hard-coded classical
indecomposable lists per case, Gen/Cogen computed honestly via trace/reject,
q(T)/s(T)/h(T) = ind Gen / ind Cogen / their intersection on subsets of ind,
L_I = Fix(h). Split projectivity of x in C is tested by the radical-trace epi
analysis (a non-split epi (add C) ->> x exists iff radtrace(x) +
trace_{C\\x}(x) = x, radtrace = images of rad End(x)); dually via radker.
Projectives/injectives are marked BY CONSTRUCTION in the builders.

Checks per case (heavy checks skipped in `light` mode, used for n = 15):
  C0 declared monomial relations act as zero on every encoded module.
  C1 h is a closure operator on all 2^n subsets (extensive + idempotent).
  C2 |L_I| against expected counts (median Genocchi A005439(n+1) for linear
     A_n per pretorsion-partner row 35; predicted Boolean/chain/looptrap
     values per the thread ledger).
  C3 anti-exchange of h at every closed set.
  C4 every nonempty closed set has an extreme point (accessibility).
  C5 [heavy] Lemma SP and dual (radical-trace epi/mono analysis vs Gen/Cogen).
  C6 [heavy] Theorem D: deletable iff split projective or split injective.
  C7 Theorem B: L_I Boolean iff every indecomposable projective or injective.
  C8 distributivity: direct triple check when |L_I| <= 256; pointwise
     decomposability; Lemma N; consistency.
  C9 End(X) local with every element nilpotent or invertible.
  C10 Theorem F1 predicate (nested cones + primeness per npi) matches
     pointwise decomposability (and direct distributivity where computed).
  C11 (#MI = n) iff pointwise, and mu >= 1 everywhere (Lemma CP/Theorem LOC).

Also emitted per case: rank profile of R_I(q), unimodality/palindromy flags,
mu_I profile and copoint types, npi cone details, and (for the companion
Sperner/BH probe) the closed-set masks.

Usage:  bash tools/uv-run python experiments/image-closed/li_small_census.py
"""

from __future__ import annotations

import json
from functools import reduce
from itertools import combinations
from pathlib import Path

from subcat.gf2rep import (
    GenCogenEngine,
    build_cyclic_nakayama,
    build_d4_subspace,
    build_loop,
    build_looptrap,
    build_two_socket_trap,
    build_type_a,
    columns,
    mat_apply,
    nullspace2,
    rank2,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = REPO_ROOT / "data/image-closed/li_small_census.json"
RESULTS_OUT = REPO_ROOT / "results/image-closed/li_small_census.md"

RUN_DATE = "2026-07-12"


def analyze(case: dict, expected_count: int | None, light: bool = False) -> dict:
    eng = GenCogenEngine(case)
    inds, n = eng.inds, eng.n
    report: dict = {"case": case["name"], "n_ind": n, "light_mode": light}

    report["C0_relations_hold"] = eng.relations_hold()

    # rad End(x): enumerate End elements; check local (nilpotent or invertible)
    radtrace: list[list[list[int]]] = []
    radker: list[list[list[int]]] = []
    end_local = True
    for x in range(n):
        basis, dims = eng.homs[x][x], inds[x].dims
        nil_mats = []
        for mask in range(1, 1 << len(basis)):
            mat = [[0] * dims[v] for v in range(len(dims))]
            for i in range(len(basis)):
                if (mask >> i) & 1:
                    for v in range(len(dims)):
                        for r in range(dims[v]):
                            mat[v][r] ^= basis[i][v][r]
            nil = inv = True
            for v in range(len(dims)):
                if dims[v] == 0:
                    continue
                power = mat[v]
                for _ in range(dims[v]):
                    power = mat_apply(power, mat[v])
                if any(power):
                    nil = False
                if rank2(list(mat[v])) != dims[v]:
                    inv = False
            if not (nil or inv):
                end_local = False
            if nil:
                nil_mats.append(mat)
        per_vertex_tr: list[list[int]] = [[] for _ in dims]
        per_vertex_rows: list[list[int]] = [[] for _ in dims]
        for mat in nil_mats:
            for v in range(len(dims)):
                per_vertex_tr[v].extend(columns(mat[v], dims[v]))
                per_vertex_rows[v].extend(mat[v])
        radtrace.append(per_vertex_tr)
        radker.append([nullspace2(per_vertex_rows[v], dims[v]) for v in range(len(dims))])
    report["C9_end_rings_local"] = end_local

    def members(T: int) -> list[int]:
        return [i for i in range(n) if (T >> i) & 1]

    q, s, h = eng.closures()

    report["C1_h_closure_operator"] = all(
        (T & ~h[T]) == 0 and h[h[T]] == h[T] for T in range(1 << n)
    )

    closed = [T for T in range(1 << n) if h[T] == T]
    closed_set = set(closed)
    report["LI_count"] = len(closed)
    report["expected_count"] = expected_count
    report["C2_count_matches"] = expected_count is None or len(closed) == expected_count

    c3 = True
    for C in closed:
        outside = [x for x in range(n) if not (C >> x) & 1]
        for x, y in combinations(outside, 2):
            if (h[C | (1 << y)] >> x) & 1 and (h[C | (1 << x)] >> y) & 1:
                c3 = False
    report["C3_anti_exchange"] = c3

    report["C4_accessible"] = all(
        any(h[C & ~(1 << x)] == C & ~(1 << x) for x in members(C))
        for C in closed
        if C
    )

    if not light:
        c5 = True
        for x in range(n):
            for S in range(1 << n):
                if (S >> x) & 1:
                    continue
                mem = members(S)
                if eng.trace_full(x, mem, extra=radtrace[x]) and not eng.trace_full(x, mem):
                    c5 = False
                if eng.reject_zero(x, mem, within=radker[x]) and not eng.reject_zero(x, mem):
                    c5 = False
        report["C5_lemma_sp_and_dual"] = c5

        c6 = True
        for C in closed:
            for x in members(C):
                rest = members(C & ~(1 << x))
                deletable = h[C & ~(1 << x)] == C & ~(1 << x)
                split_proj = not eng.trace_full(x, rest, extra=radtrace[x])
                split_inj = not eng.reject_zero(x, rest, within=radker[x])
                if deletable != (split_proj or split_inj):
                    c6 = False
        report["C6_theorem_d"] = c6

    proj_or_inj = all(i in case["proj"] or i in case["inj"] for i in range(n))
    report["all_ind_proj_or_inj"] = proj_or_inj
    report["boolean"] = len(closed) == (1 << n)
    report["C7_theorem_b"] = report["boolean"] == proj_or_inj

    pointwise = all(
        h[T] == reduce(lambda acc, y: acc | h[1 << y], members(T), 0)
        for T in range(1 << n)
    )
    report["pointwise_decomposable"] = pointwise
    npi = [i for i in range(n) if i not in case["proj"] and i not in case["inj"]]
    lemma_n = all(
        any((h[1 << y] >> x) & 1 for y in range(n) if y != x) for x in npi
    )
    report["lemma_n_condition"] = lemma_n
    distributive = None
    if len(closed) <= 256:
        join = {(a, b): h[a | b] for a in closed for b in closed}
        distributive = all(
            a & join[(b, c)] == join[(a & b, a & c)]
            for a in closed
            for b in closed
            for c in closed
        )
    report["distributive_direct"] = distributive
    if distributive is not None:
        report["C8_consistency"] = (distributive == pointwise) and (
            not distributive or lemma_n
        )
    else:
        report["C8_consistency"] = not pointwise or lemma_n

    # C10: Theorem F1 predicate per npi.
    npi_details = []
    f1 = True
    for x in npi:
        gset = {m for m in range(n) if eng.trace_full(x, [m])}
        cset = {m for m in range(n) if eng.reject_zero(x, [m])}
        gen_prime = not eng.trace_full(x, [m for m in range(n) if m not in gset])
        cogen_prime = not eng.reject_zero(x, [m for m in range(n) if m not in cset])
        ok = (gset <= cset and gen_prime) or (cset <= gset and cogen_prime)
        f1 = f1 and ok
        npi_details.append(
            {
                "x": inds[x].name,
                "G": sorted(inds[m].name for m in gset),
                "C": sorted(inds[m].name for m in cset),
                "gen_prime": gen_prime,
                "cogen_prime": cogen_prime,
                "f1_ok": ok,
            }
        )
    report["F1_predicate"] = f1
    report["npi_details"] = npi_details
    report["C10_f1_matches_pointwise"] = f1 == pointwise
    if distributive is not None:
        report["C10_f1_matches_pointwise"] = (
            report["C10_f1_matches_pointwise"] and f1 == distributive
        )

    # Rank profile, mu profile, copoint types (Theorem LOC data).
    profile = [0] * (n + 1)
    mi_count = 0
    mu = [0] * n
    type_counts = {"q_only": 0, "s_only": 0, "both": 0}
    for C in closed:
        profile[bin(C).count("1")] += 1
        covers = [x for x in range(n) if not (C >> x) & 1 and (C | (1 << x)) in closed_set]
        if len(covers) == 1:
            mi_count += 1
            x = covers[0]
            mu[x] += 1
            q_avoids = not (q[C] >> x) & 1
            s_avoids = not (s[C] >> x) & 1
            key = "both" if q_avoids and s_avoids else ("q_only" if q_avoids else "s_only")
            type_counts[key] += 1
    report["rank_profile"] = profile
    report["unimodal"] = all(
        profile[i] <= profile[i + 1] for i in range(profile.index(max(profile)))
    ) and all(
        profile[i] >= profile[i + 1]
        for i in range(profile.index(max(profile)), n)
    )
    report["palindromic"] = profile == profile[::-1]
    report["meet_irreducible_count"] = mi_count
    report["join_irreducible_count"] = n
    report["mu_profile"] = mu
    report["copoint_types"] = type_counts
    report["C11_mi_ji_distributive"] = ((mi_count == n) == pointwise) and all(
        m >= 1 for m in mu
    )
    report["closed_masks"] = closed

    return report


CASES: list[tuple[dict, int | None, bool]] = [
    (build_type_a("A1", 1, []), 2, False),
    (build_type_a("A2_linear", 2, [(0, 1)]), 8, False),
    (build_type_a("A3_linear", 3, [(0, 1), (1, 2)]), 56, False),
    (build_type_a("A3_sink", 3, [(0, 1), (2, 1)]), 64, False),
    (build_type_a("A3_source", 3, [(1, 0), (1, 2)]), 64, False),
    (build_type_a("A4_linear", 4, [(0, 1), (1, 2), (2, 3)]), 608, False),
    (build_type_a("A4_sink3", 4, [(0, 1), (1, 2), (3, 2)]), None, False),
    (build_type_a("A4_zigzag", 4, [(0, 1), (2, 1), (2, 3)]), None, False),
    (build_loop("loop_x2", 2), 3, False),
    (build_loop("loop_x3", 3), 4, False),
    (build_type_a("nakayama_lin_n3_r2", 3, [(0, 1), (1, 2)], max_len=2), None, False),
    (build_type_a("nakayama_lin_n4_r2", 4, [(0, 1), (1, 2), (2, 3)], max_len=2), None, False),
    (build_type_a("nakayama_lin_n4_r3", 4, [(0, 1), (1, 2), (2, 3)], max_len=3), None, False),
    (build_cyclic_nakayama("nakayama_cyc_n2_r2", 2, 2), None, False),
    (build_cyclic_nakayama("nakayama_cyc_n3_r2", 3, 2), None, False),
    (build_cyclic_nakayama("nakayama_cyc_n3_r3", 3, 3), None, False),
    (build_looptrap("looptrap_r2", 2), 20, False),
    (build_looptrap("looptrap_r3", 3), 40, False),
    (build_d4_subspace("d4_subspace"), None, False),
    (build_two_socket_trap("two_socket_trap"), None, False),
    (build_type_a("A5_linear", 5, [(0, 1), (1, 2), (2, 3), (3, 4)]), 9440, True),
    (build_type_a("A5_zigzag", 5, [(0, 1), (2, 1), (2, 3), (4, 3)]), None, True),
]


def main() -> None:
    reports, all_ok = [], True
    for case, expected, light in CASES:
        rep = analyze(case, expected, light=light)
        checks = [v for k, v in rep.items() if k.startswith("C") and isinstance(v, bool)]
        rep["all_checks_pass"] = all(checks)
        all_ok = all_ok and rep["all_checks_pass"]
        reports.append(rep)
        print(
            f"{rep['case']}: |L_I| = {rep['LI_count']} (expected {rep['expected_count']}) "
            f"boolean={rep['boolean']} distributive={rep['distributive_direct']} "
            f"F1={rep['F1_predicate']} unimodal={rep['unimodal']} "
            f"all_checks_pass={rep['all_checks_pass']}"
        )

    payload = {
        "schema": "image_closed_li_small_census_v4",
        "date": RUN_DATE,
        "command": "bash tools/uv-run python experiments/image-closed/li_small_census.py",
        "conventions": __doc__,
        "reports": reports,
        "all_cases_pass": all_ok,
    }
    DATA_OUT.parent.mkdir(parents=True, exist_ok=True)
    DATA_OUT.write_text(json.dumps(payload, indent=1))

    lines = [
        "# L_I small census: first-principles verification",
        "",
        f"Date: {RUN_DATE}. Script: `experiments/image-closed/li_small_census.py`",
        "(machinery: `lib/python/subcat/gf2rep.py`).",
        "",
        "Command: `bash tools/uv-run python experiments/image-closed/li_small_census.py`",
        "",
        "## Conventions and checks",
        "",
        "```",
        (__doc__ or "").strip(),
        "```",
        "",
        "## Results",
        "",
        "| case | #ind | L_I count | expected | Boolean | distributive (direct) | F1 predicate | unimodal | palindromic | #MI | all checks |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in reports:
        lines.append(
            f"| {r['case']} | {r['n_ind']} | {r['LI_count']} | {r['expected_count']} "
            f"| {r['boolean']} | {r['distributive_direct']} | {r['F1_predicate']} "
            f"| {r['unimodal']} | {r['palindromic']} | {r['meet_irreducible_count']} "
            f"| {r['all_checks_pass']} |"
        )
    lines += [
        "",
        "Light mode (A5 cases) skips the heavy C5/C6 checks, which are",
        "theorem-backed and verified on the other 19 cases.",
        "",
        f"All cases pass: **{all_ok}**",
    ]
    RESULTS_OUT.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_OUT.write_text("\n".join(lines) + "\n")
    print(f"all_cases_pass = {all_ok}")


if __name__ == "__main__":
    main()
