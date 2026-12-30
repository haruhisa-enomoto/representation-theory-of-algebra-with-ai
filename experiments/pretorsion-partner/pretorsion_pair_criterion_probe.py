#!/usr/bin/env python3
"""Pair criterion, ORT permutation dictionaries, and Genocchi counts.

Everything is for A = k(1 -> 2 -> ... -> n), linear A_n. Coordinates:
T in L_Q <-> row-prefix vector beta (M[a,b] in T iff b <= beta_a);
F in L_S <-> column vector alpha (M[a,b] in F iff a >= alpha_b).

PAIR CRITERION (corollary of Theorem T1, ledger row 30, derivation in
the session note of 2026-07-11 evening): (T_beta, F_alpha) is pretorsion
iff for every d: alpha_d = 1, or e := alpha_d - 1 satisfies
[beta_e >= d and no a' < e has beta_{a'} = d-1].

ORT DICTIONARIES (empirical closed forms for the repo's c-sorting ORT
bijections, as implemented in the archived residual_cambrian_fibers.py
and copied into pretorsion_partner_poset_probe.py; T side = direct
orientation "R"*(n-1), F side = opposite orientation "L"*(n-1)):
  beta_a(w) = n + 1 - rho_a(w),
    rho_a(w) = position of the value a in the subword of w on values >= a;
  alpha_d(u) = position FROM THE RIGHT of the value d+1 in the subword
    of u on values <= d+1  (equivalently rho_{n+1-d}(w0*u*w0)).

This probe records:
 1. pair criterion vs the stored censuses, every (T,F) in L_Q x L_S
    (36 + 576 + 14,400 + 518,400 pairs);
 2. both dictionaries vs the stored masks (all 870 + 870 classes);
 3. the end-to-end permutation-pair criterion (dictionaries + criterion,
    no module data) vs the censuses;
 4. total pretorsion counts of linear A_n from the T1 sum formula
    #PT = sum_beta prod_d (1 + c_d(beta)), c_d = #{a in E_d : a <= s_d},
    for n <= MAXN, against the census values (n <= 5) and the unsigned
    Genocchi numbers |G_{2n+4}| (OEIS A110501).
"""

from __future__ import annotations

import argparse
import itertools
import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

from subcat.qpa_pipeline_lib import REPO_ROOT

from subcat.ort_linear_a import ort_slots, sink_first_order, sorting_positions

GENOCCHI = {1: 3, 2: 17, 3: 155, 4: 2073, 5: 38227, 6: 929569,
            7: 28820619, 8: 1109652905}
CENSUS = {2: 17, 3: 155, 4: 2073, 5: 38227}


def rho(w: tuple[int, ...], a: int) -> int:
    sub = [v for v in w if v >= a]
    return sub.index(a) + 1


def beta_of_w(w: tuple[int, ...], n: int) -> dict[int, int]:
    return {a: n + 1 - rho(w, a) for a in range(1, n + 1)}


def alpha_of_u(u: tuple[int, ...], n: int) -> list[int]:
    out = []
    for d in range(1, n + 1):
        sub = [v for v in u if v <= d + 1]
        out.append(len(sub) - sub.index(d + 1))
    return out


def pair_ok(beta: dict[int, int], alpha: list[int], n: int) -> bool:
    for d in range(1, n + 1):
        e = alpha[d - 1] - 1
        if e == 0:
            continue
        if beta[e] < d:
            return False
        if any(beta[ap] == d - 1 for ap in range(1, e)):
            return False
    return True


def check_case(cb: dict[str, Any]) -> dict[str, Any] | None:
    name = cb["case"]
    n = len(cb["modules"][0]["dimension_vector"])
    if name not in {f"A{n}_linear_hereditary", "A2_hereditary"}:
        return None
    names = [(a, b) for a in range(1, n + 1) for b in range(a, n + 1)]
    iidx = {ab: i for i, ab in enumerate(names)}
    interval = {}
    for m in cb["modules"]:
        sup = [v + 1 for v, dd in enumerate(m["dimension_vector"]) if dd]
        interval[m["index"] - 1] = (min(sup), max(sup))
    nmod = cb["module_count"]
    sup2w: dict[str, dict[int, tuple[int, ...]]] = {}
    for orient in ("R", "L"):
        order = sink_first_order(n, orient * (n - 1))
        slots = ort_slots(n, order)
        allpos = set(slots)
        m2 = {}
        for w in itertools.permutations(range(1, n + 2)):
            pres = allpos - sorting_positions(w, order)
            m2[sum(1 << iidx[slots[p]] for p in pres)] = w
        sup2w[orient] = m2

    def to_im(mask: int) -> int:
        im = 0
        for i in range(nmod):
            if mask >> i & 1:
                im |= 1 << iidx[interval[i]]
        return im

    LQ = sorted(int(k) for k in cb["partner_relation"]["phi_masks"])
    LS = sorted(int(k) for k in cb["partner_relation"]["psi_masks"])
    pt = {(p["T_mask"], p["F_mask"]) for p in cb["pretorsion_pairs"]}

    def beta_from_mask(t: int) -> dict[int, int]:
        b = {a: a - 1 for a in range(1, n + 1)}
        for i, (a, bb) in interval.items():
            if t >> i & 1:
                b[a] = max(b[a], bb)
        return b

    def alpha_from_mask(f: int) -> list[int]:
        al = [d + 1 for d in range(1, n + 1)]
        for i, (a, d) in interval.items():
            if f >> i & 1:
                al[d - 1] = min(al[d - 1], a)
        return al

    beta_dict_ok = sum(
        1
        for t in LQ
        if beta_of_w(sup2w["R"][to_im(t)], n) == beta_from_mask(t)
    )
    alpha_dict_ok = sum(
        1
        for f in LS
        if alpha_of_u(sup2w["L"][to_im(f)], n) == alpha_from_mask(f)
    )
    crit_ok = perm_ok = 0
    total = 0
    for t in LQ:
        b_mask = beta_from_mask(t)
        b_perm = beta_of_w(sup2w["R"][to_im(t)], n)
        for f in LS:
            total += 1
            actual = (t, f) in pt
            if pair_ok(b_mask, alpha_from_mask(f), n) == actual:
                crit_ok += 1
            if pair_ok(b_perm, alpha_of_u(sup2w["L"][to_im(f)], n), n) == actual:
                perm_ok += 1
    return {
        "case": name,
        "pairs": total,
        "criterion_ok": crit_ok,
        "beta_dictionary_ok": f"{beta_dict_ok}/{len(LQ)}",
        "alpha_dictionary_ok": f"{alpha_dict_ok}/{len(LS)}",
        "permutation_criterion_ok": perm_ok,
    }


def totals(max_n: int) -> list[dict[str, Any]]:
    rows = []
    for n in range(1, max_n + 1):
        tot = 0
        for vec in itertools.product(*[range(a - 1, n + 1) for a in range(1, n + 1)]):
            beta = {a: vec[a - 1] for a in range(1, n + 1)}
            prod = 1
            for d in range(1, n + 1):
                s = min(
                    (a for a in range(1, n + 1) if beta[a] == d - 1),
                    default=n + 1,
                )
                c = sum(1 for a in range(1, d + 1) if beta[a] >= d and a <= s)
                prod *= c + 1
            tot += prod
        rows.append(
            {
                "n": n,
                "total": tot,
                "census": CENSUS.get(n),
                "genocchi_G_2n_plus_4": GENOCCHI.get(n),
                "genocchi_match": tot == GENOCCHI.get(n),
            }
        )
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--inputs",
        nargs="+",
        type=Path,
        default=[
            REPO_ROOT / "data" / "pretorsion_residual_qpa.json",
            REPO_ROOT / "data" / "pretorsion_residual_qpa_a5_linear.json",
        ],
    )
    parser.add_argument("--max-n", type=int, default=8)
    parser.add_argument(
        "--output",
        type=Path,
        default=REPO_ROOT / "data" / "pretorsion-partner" / "pretorsion_pair_criterion_probe.json",
    )
    parser.add_argument(
        "--markdown",
        type=Path,
        default=REPO_ROOT / "results" / "pretorsion-partner" / "pretorsion_pair_criterion_probe.md",
    )
    args = parser.parse_args()
    case_rows = []
    inputs = []
    for path in args.inputs:
        path = path if path.is_absolute() else REPO_ROOT / path
        blob = json.load(open(path))
        inputs.append(str(path.resolve().relative_to(REPO_ROOT)))
        for cb in blob["cases"]:
            row = check_case(cb)
            if row:
                case_rows.append(row)
                print(f"done {row['case']}", flush=True)
    total_rows = totals(args.max_n)
    payload = {
        "schema": "pretorsion_pair_criterion_probe_v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "inputs": inputs,
        "cases": case_rows,
        "totals": total_rows,
    }
    lines = [
        "# Pair criterion, ORT dictionaries, Genocchi counts (linear A_n)",
        "",
        f"Generated: {payload['generated_at']}",
        "",
        "| case | pairs | criterion ok | beta dict | alpha dict | perm criterion ok |",
        "|---|---:|---:|---|---|---:|",
    ]
    for r in case_rows:
        lines.append(
            f"| {r['case']} | {r['pairs']} | {r['criterion_ok']} "
            f"| {r['beta_dictionary_ok']} | {r['alpha_dictionary_ok']} "
            f"| {r['permutation_criterion_ok']} |"
        )
    lines += [
        "",
        "| n | #PT (T1 sum formula) | census | Genocchi \\|G_{2n+4}\\| | match |",
        "|---:|---:|---:|---:|---|",
    ]
    for r in total_rows:
        lines.append(
            f"| {r['n']} | {r['total']} | {r['census'] or '-'} "
            f"| {r['genocchi_G_2n_plus_4']} | {'yes' if r['genocchi_match'] else 'NO'} |"
        )
    lines += ["", "Data: `data/pretorsion-partner/pretorsion_pair_criterion_probe.json`."]
    markdown = "\n".join(lines) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.write_text(markdown, encoding="utf-8")
    print(markdown, end="")


if __name__ == "__main__":
    main()
