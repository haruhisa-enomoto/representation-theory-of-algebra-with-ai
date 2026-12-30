#!/usr/bin/env python3
"""Order theory of the poset PT(A) of pretorsion theories, from stored censuses.

Input: census JSON files produced by pretorsion_residual_qpa.py (masks over
the canonical QPA module ordering; conventions as in the thread ledger:
T in L_Q, F in L_S, order (T,F) <= (T',F') iff T <= T' and F >= F').

Per case this probe records:

  meets     -- does every pair of elements of PT(A) have a meet?  Full
               O(n^2) check via down-set bitsets in a linear extension for
               n <= FULL_LIMIT, else a fixed-seed random sample.  Also: how
               often the meet equals the componentwise candidate
               (T cap T', L_S-join of F,F').
  mprime    -- Lemma M': for every meet-realizable configuration
               (T-hat = T cap T' with T,T' each owning a partner inside
               F''', and some partner T'' of F''' inside T-hat), the pair
               (T-hat, F''') is again pretorsion.  This is the one open
               ingredient of the meet formula
               meet = (T cap T', min partner of T cap T' above F v F').
  join_cand -- the join candidate (min T-side partner of F cap F' above
               T v T', F cap F') is pretorsion for every pair.
  antitone  -- the naive antitonicity of G |-> min partner of T above G in
               T is FALSE; counts failures (kept as a recorded negative).
  zprofile  -- realized Z = T cap F: how many lie in L_Q, L_S, both,
               neither; distribution of |Z|; check #(Z=0) = #stable&PT
               (torsion pairs, by residual rigidity).
  fibers    -- (T,Z) |-> F is injective (fiber sizes all 1; the
               determination statement, cf. FFG Prop 2.7 / Proposition R).
  profile   -- is the joint multiset {(|T|,|F|)} swap-symmetric?  (Expected
               iff A iso A^op; recorded as a negative for the others.)
"""

from __future__ import annotations

import argparse
import json
import random
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

from subcat.qpa_pipeline_lib import REPO_ROOT

FULL_LIMIT = 4000
SAMPLE = 6_000_000


def popcount(x: int) -> int:
    return bin(x).count("1")


class CaseData:
    def __init__(self, blob: dict[str, Any]):
        self.name = blob["case"]
        self.n_mod = blob["module_count"]
        self.full = (1 << self.n_mod) - 1
        self.LQ = sorted(int(k) for k in blob["partner_relation"]["phi_masks"])
        self.LS = sorted(int(k) for k in blob["partner_relation"]["psi_masks"])
        self.pairs = [(p["T_mask"], p["F_mask"]) for p in blob["pretorsion_pairs"]]
        self.pair_keys = set(self.pairs)
        self.partners_T = defaultdict(set)
        self.partners_F = defaultdict(set)
        for t, f in self.pairs:
            self.partners_T[t].add(f)
            self.partners_F[f].add(t)
        self._joinS: dict[int, int] = {}

    def joinS(self, u: int) -> int:
        r = self._joinS.get(u)
        if r is None:
            r = self.full
            for m in self.LS:
                if m & u == u:
                    r &= m
            self._joinS[u] = r
        return r


def check_meets(c: CaseData) -> dict[str, Any]:
    pairs = sorted(c.pairs, key=lambda tf: popcount(tf[0]) - popcount(tf[1]))
    n = len(pairs)
    T = [t for t, _ in pairs]
    F = [f for _, f in pairs]
    down = []
    for i in range(n):
        acc = 0
        ti, fi = T[i], F[i]
        for k in range(i + 1):
            if T[k] & ~ti == 0 and fi & ~F[k] == 0:
                acc |= 1 << k
        down.append(acc)
    full_check = n * (n - 1) // 2 <= SAMPLE and n <= FULL_LIMIT
    if full_check:
        iterator = ((i, j) for i in range(n) for j in range(i + 1, n))
    else:
        rng = random.Random(2026)
        iterator = (
            (rng.randrange(n), rng.randrange(n)) for _ in range(SAMPLE)
        )
    missing = checked = componentwise = 0
    witness = None
    for i, j in iterator:
        if i == j:
            continue
        checked += 1
        lb = down[i] & down[j]
        k = lb.bit_length() - 1
        if down[k] & lb != lb:
            missing += 1
            if witness is None:
                witness = [[T[i], F[i]], [T[j], F[j]]]
            continue
        if T[k] == T[i] & T[j] and F[k] == c.joinS(F[i] | F[j]):
            componentwise += 1
    return {
        "mode": "full" if full_check else f"sampled_{checked}",
        "pairs_checked": checked,
        "meets_missing": missing,
        "witness": witness,
        "meet_equals_componentwise": componentwise,
    }


def check_mprime(c: CaseData) -> dict[str, Any]:
    configs = violations = 0
    witness = None
    for fppp, Tprimes in c.partners_F.items():
        W = [
            t
            for t in c.LQ
            if any(f & ~fppp == 0 for f in c.partners_T[t])
        ]
        hats = {t1 & t2 for t1 in W for t2 in W}
        for that in hats:
            if not any(tpp & ~that == 0 for tpp in Tprimes):
                continue
            configs += 1
            if (that, fppp) not in c.pair_keys:
                violations += 1
                if witness is None:
                    witness = [that, fppp]
    return {"configurations": configs, "violations": violations, "witness": witness}


def check_join_candidate(c: CaseData) -> dict[str, Any]:
    n = len(c.pairs)
    fails = 0
    witness = None
    for i in range(n):
        t1, f1 = c.pairs[i]
        for j in range(i, n):
            t2, f2 = c.pairs[j]
            fcap = f1 & f2
            acc = c.full
            found = False
            for t in c.partners_F[fcap]:
                if t & (t1 | t2) == (t1 | t2):
                    acc &= t
                    found = True
            if not found or (acc, fcap) not in c.pair_keys:
                fails += 1
                if witness is None:
                    witness = [[t1, f1], [t2, f2]]
    return {"failures": fails, "witness": witness}


def check_antitone(c: CaseData) -> dict[str, Any]:
    def mp(t: int, g: int) -> int | None:
        acc = c.full
        for f in c.partners_T[t]:
            if f & g == g:
                acc &= f
        return acc if (t, acc) in c.pair_keys else None

    failures = mp_not_partner = 0
    witness = None
    for t2 in c.LQ:
        for t1 in c.LQ:
            if t2 & ~t1:
                continue
            for g in c.LS:
                a, b = mp(t1, g), mp(t2, g)
                if a is None or b is None:
                    mp_not_partner += 1
                    continue
                if a & ~b:
                    failures += 1
                    if witness is None:
                        witness = [t2, t1, g, b, a]
    return {
        "failures": failures,
        "mp_not_partner": mp_not_partner,
        "witness": witness,
    }


def check_zprofile(c: CaseData, blob: dict[str, Any]) -> dict[str, Any]:
    zs = {t & f for t, f in c.pairs}
    inQ, inS = set(c.LQ), set(c.LS)
    neither = [z for z in zs if z not in inQ and z not in inS]
    by_card = Counter(popcount(t & f) for t, f in c.pairs)
    stable_pt = blob["statistics"]["stable_and_pretorsion_count"]
    return {
        "distinct_Z": len(zs),
        "in_both": sum(1 for z in zs if z in inQ and z in inS),
        "only_LQ": sum(1 for z in zs if z in inQ and z not in inS),
        "only_LS": sum(1 for z in zs if z not in inQ and z in inS),
        "neither": len(neither),
        "neither_examples": sorted(neither)[:5],
        "card_distribution": {str(k): v for k, v in sorted(by_card.items())},
        "zero_Z_count": by_card.get(0, 0),
        "zero_Z_equals_torsion_count": by_card.get(0, 0) == stable_pt,
    }


def check_fibers(c: CaseData) -> dict[str, Any]:
    sizes = Counter()
    for t, fs in c.partners_T.items():
        fibers = Counter(t & f for f in fs)
        sizes.update(fibers.values())
    return {
        "fiber_sizes": {str(k): v for k, v in sorted(sizes.items())},
        "all_singletons": set(sizes) <= {1},
    }


def check_profile(c: CaseData) -> dict[str, Any]:
    joint = Counter((popcount(t), popcount(f)) for t, f in c.pairs)
    swapped = Counter((b, a) for a, b in joint.elements())
    return {
        "swap_symmetric": joint == swapped,
        "l1_difference": sum(
            abs(joint[k] - swapped[k]) for k in set(joint) | set(swapped)
        ),
    }


def run_case(blob: dict[str, Any]) -> dict[str, Any]:
    c = CaseData(blob)
    big = len(c.pairs) > FULL_LIMIT          # O(n^2) with inner partner scans
    # M' scales with |L_S| * |W|^2, affordable well past FULL_LIMIT
    mprime_big = len(c.LQ) * len(c.LQ) * len(c.LS) > 20_000_000
    return {
        "case": c.name,
        "pretorsion_count": len(c.pairs),
        "meets": check_meets(c),
        "mprime": None if mprime_big else check_mprime(c),
        "join_candidate": None if big else check_join_candidate(c),
        "antitone": None if big else check_antitone(c),
        "zprofile": check_zprofile(c, blob),
        "fibers": check_fibers(c),
        "profile": check_profile(c),
    }


def render_markdown(payload: dict[str, Any]) -> str:
    lines = [
        "# Pair-poset order theory of pretorsion theories (from stored censuses)",
        "",
        f"Generated: {payload['generated_at']}",
        f"Inputs: {', '.join(payload['inputs'])}",
        "",
        "See the script docstring for definitions.  'cw' = componentwise.",
        "",
        "| case | #PT | meets missing (mode) | meet=cw | M' viol/conf |"
        " join-cand fails | antitone fails | Z neither | fibers all 1 |"
        " Z=0 = torsion | swap-sym |",
        "|---|---:|---|---:|---|---:|---:|---:|---|---|---|",
    ]
    for r in payload["cases"]:
        m = r["meets"]
        mp = r["mprime"]
        jc = r["join_candidate"]
        an = r["antitone"]
        lines.append(
            "| {case} | {n} | {miss} ({mode}) | {cw} | {mp} | {jc} | {an} "
            "| {zn} | {fib} | {z0} | {sym} |".format(
                case=r["case"],
                n=r["pretorsion_count"],
                miss=m["meets_missing"],
                mode=m["mode"],
                cw=m["meet_equals_componentwise"],
                mp="-" if mp is None else f"{mp['violations']}/{mp['configurations']}",
                jc="-" if jc is None else jc["failures"],
                an="-" if an is None else an["failures"],
                zn=r["zprofile"]["neither"],
                fib="yes" if r["fibers"]["all_singletons"] else "NO",
                z0="yes" if r["zprofile"]["zero_Z_equals_torsion_count"] else "NO",
                sym="yes" if r["profile"]["swap_symmetric"] else "no",
            )
        )
    lines += [
        "",
        "Full witnesses and distributions:",
        f"`{payload['output_path']}`.",
    ]
    return "\n".join(lines) + "\n"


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
    parser.add_argument(
        "--output",
        type=Path,
        default=REPO_ROOT
        / "data"
        / "pretorsion-partner"
        / "pretorsion_pair_lattice_probe.json",
    )
    parser.add_argument(
        "--markdown",
        type=Path,
        default=REPO_ROOT
        / "results"
        / "pretorsion-partner"
        / "pretorsion_pair_lattice_probe.md",
    )
    args = parser.parse_args()

    rows = []
    inputs = []
    for path in args.inputs:
        path = path if path.is_absolute() else REPO_ROOT / path
        blob = json.load(open(path))
        inputs.append(str(path.resolve().relative_to(REPO_ROOT)))
        for cb in blob["cases"]:
            rows.append(run_case(cb))
    payload = {
        "schema": "pretorsion_pair_lattice_probe_v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "inputs": inputs,
        "order_convention": "(T,F) <= (T',F') iff T subseteq T' and F superseteq F'",
        "output_path": str(args.output.resolve().relative_to(REPO_ROOT)),
        "cases": rows,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.write_text(render_markdown(payload), encoding="utf-8")
    print(render_markdown(payload), end="")


if __name__ == "__main__":
    main()
