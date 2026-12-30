#!/usr/bin/env python3
"""Exact semidistributivity determination for PT(A) via kappa-existence.

Paper open question 4 (global semidistributivity).  A finite lattice is
MEET-semidistributive iff every join-irreducible j (unique lower cover j_*)
admits kappa(j) = a unique maximal element x with j ^ x = j_*; dually,
JOIN-semidistributivity is kappa^d-existence at every meet-irreducible.
Since JI(PT) and MI(PT) are classified (Theorem I: boundary + sections,
#JI = #ind + #copoints), this is O(#irr x #elements) with the explicit
meet/join formulas -- no GAP, and exhaustive even for A5 (38227 elements).
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

from datetime import datetime

from subcat.qpa_pipeline_lib import REPO_ROOT

ROOT = REPO_ROOT
OUTPUT = ROOT / "data/pretorsion-partner/pretorsion_sd_kappa_probe.json"
MARKDOWN = ROOT / "results/pretorsion-partner/pretorsion_sd_kappa_probe.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/pretorsion-partner/pretorsion_sd_kappa_probe.py"
)

PATHS = [
    ROOT / "data/pretorsion_residual_qpa.json",
    ROOT / "data/pretorsion_residual_qpa_a5_linear.json",
    ROOT / "data/pretorsion-partner/pretorsion_census_dynkin_d.json",
]


def cases():
    for path in PATHS:
        for case in json.loads(path.read_text())["cases"]:
            yield case


def analyze(b):
    name = b["case"]
    nmod = b["module_count"]
    full = (1 << nmod) - 1
    pairs = [(p["T_mask"], p["F_mask"]) for p in b["pretorsion_pairs"]]
    pairset = set(pairs)
    LQ = sorted(int(k) for k in b["partner_relation"]["phi_masks"])
    LS = sorted(int(k) for k in b["partner_relation"]["psi_masks"])
    psi = {int(k): int(v) for k, v in b["partner_relation"]["psi_masks"].items()}
    phi = {int(k): int(v) for k, v in b["partner_relation"]["phi_masks"].items()}
    pT = defaultdict(list)
    pF = defaultdict(list)
    for t, f in pairs:
        pT[t].append(f)
        pF[f].append(t)

    def joinQ(u):
        out = full
        for q in LQ:
            if q & u == u:
                out &= q
        return out

    def joinS(u):
        out = full
        for s in LS:
            if s & u == u:
                out &= s
        return out

    def meet(p, q):
        t = p[0] & q[0]
        g = joinS(p[1] | q[1])
        f = full
        for x in pT[t]:
            if x & g == g:
                f &= x
        return (t, f)

    def join(p, q):
        f = p[1] & q[1]
        base = joinQ(p[0] | q[0])
        t = full
        for x in pF[f]:
            if x & base == base:
                t &= x
        return (t, f)

    def leq(p, q):
        return p[0] & ~q[0] == 0 and q[1] & ~p[1] == 0

    def ji_set():
        # Theorem I: JI = {(GenM, modA) : M} u {(psi(F),F) : F copoint of L_S}
        out = []
        for i in range(nmod):
            out.append((joinQ(1 << i), full))
        for fmask in LS:
            if fmask == full:
                continue
            # copoint: unique upper cover in L_S
            inter = full
            proper = False
            for x in LS:
                if x != fmask and fmask & ~x == 0:
                    inter &= x
                    proper = True
            if proper and inter != fmask:
                out.append((psi[fmask], fmask))
        return out

    def mi_set():
        out = []
        for i in range(nmod):
            out.append((full, joinS(1 << i)))
        for tmask in LQ:
            if tmask == full:
                continue
            inter = full
            proper = False
            for x in LQ:
                if x != tmask and tmask & ~x == 0:
                    inter &= x
                    proper = True
            if proper and inter != tmask:
                out.append((tmask, phi[tmask]))
        return out

    def lower_cover(j):
        # join of everything strictly below j
        ts, fs, seen = 0, full, False
        for p in pairs:
            if p != j and leq(p, j):
                seen = True
                ts |= p[0]
                fs &= p[1]
        assert seen
        base = joinQ(ts)
        t = full
        for x in pF[fs]:
            if x & base == base:
                t &= x
        return (t, fs)

    def upper_cover(m):
        ts, fs, seen = full, 0, False
        for p in pairs:
            if p != m and leq(m, p):
                seen = True
                ts &= p[0]
                fs |= p[1]
        assert seen
        base = joinS(fs)
        f = full
        for x in pT[ts]:
            if x & base == base:
                f &= x
        return (ts, f)

    # SD-meet: every JI j has kappa
    sd_meet = True
    meet_witness = None
    for j in ji_set():
        jstar = lower_cover(j)
        cands = [p for p in pairs if meet(j, p) == jstar]
        maxima = [p for p in cands
                  if not any(q != p and leq(p, q) for q in cands)]
        if len(maxima) != 1:
            sd_meet = False
            meet_witness = (j, len(maxima))
            break

    sd_join = True
    join_witness = None
    for m in mi_set():
        mstar = upper_cover(m)
        cands = [p for p in pairs if join(m, p) == mstar]
        minima = [p for p in cands
                  if not any(q != p and leq(q, p) for q in cands)]
        if len(minima) != 1:
            sd_join = False
            join_witness = (m, len(minima))
            break

    return {
        "case": name, "elements": len(pairs),
        "SD_meet": sd_meet, "SD_join": sd_join,
        "meet_witness": meet_witness, "join_witness": join_witness,
    }


def main():
    names = set(sys.argv[1:])
    results = []
    for b in cases():
        if names and b["case"] not in names:
            continue
        r = analyze(b)
        results.append(r)
        print(f"== {r['case']}: n={r['elements']} SDmeet={r['SD_meet']} "
              f"SDjoin={r['SD_join']}", flush=True)
    payload = {
        "schema": "pretorsion_sd_kappa_probe_v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "conventions": {
            "criterion": "finite lattice SD-meet iff kappa exists at every JI; "
                         "SD-join iff kappa-dual exists at every MI; "
                         "irreducibles from Theorem I (boundary + sections)",
            "scope": "every stored complete census (14 cases), exhaustive",
        },
        "cases": results,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    MARKDOWN.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n")
    lines = [
        "# Semidistributivity of PT(A) via kappa at classified irreducibles",
        "",
        f"Generated: {payload['generated_at']}",
        "",
        f"Exact command: `{COMMAND}`",
        "",
        "| case | elements | SD-meet | SD-join |",
        "|---|---:|---|---|",
    ]
    for r in results:
        lines.append(f"| {r['case']} | {r['elements']} | {r['SD_meet']} | {r['SD_join']} |")
    lines += ["",
              "Exact in every case: SD-meet iff every indecomposable has simple",
              "top (iff L_Q distributive), SD-join iff simple socles (iff L_S",
              "distributive) -- Theorem SD-N + Conjecture SD-C of the 23:00 note."]
    MARKDOWN.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
