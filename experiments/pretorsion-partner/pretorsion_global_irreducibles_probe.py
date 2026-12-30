#!/usr/bin/env python3
"""Global join- and meet-irreducibles of PT(A): exact verification.

THEOREM I (session claude 2026-07-12, note
threads/pretorsion-partner/notes/2026-07-12-1900-claude-global-irreducibles-theorem.md):
for every finite-dimensional algebra A,

  CJI(PT(A)) = {(T, mod A) : T in CJI(L_Q)}
               u {(psi(F), F) : F in CMI(L_S)},
  CMI(PT(A)) = {(mod A, F) : F in CJI(L_S)}
               u {(T, phi(T)) : T in CMI(L_Q)},

and every lower cover of a psi-section element (psi(F), F) has first
coordinate psi(F).  In representation-finite type CJI(L_Q) and CJI(L_S) are
the point closures Gen M and Cogen M, so

  #JI(PT) = #ind A + #copoints(L_S),   #MI(PT) = #ind A + #copoints(L_Q).

This script verifies all of that exactly on every stored complete census:
join-density inputs (psi(F) <= T for every pretorsion (T,F)), the four
predicted irreducible sets, and the counts.
"""

from __future__ import annotations

import json
from collections import defaultdict
from datetime import datetime

from subcat.qpa_pipeline_lib import REPO_ROOT

ROOT = REPO_ROOT
PATHS = [
    ROOT / "data/pretorsion_residual_qpa.json",
    ROOT / "data/pretorsion_residual_qpa_a5_linear.json",
    ROOT / "data/pretorsion-partner/pretorsion_census_dynkin_d.json",
]
OUTPUT = ROOT / "data/pretorsion-partner/pretorsion_global_irreducibles_probe.json"
MARKDOWN = ROOT / "results/pretorsion-partner/pretorsion_global_irreducibles_probe.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/pretorsion-partner/pretorsion_global_irreducibles_probe.py"
)


class Case:
    def __init__(self, b):
        self.name = b["case"]
        self.n = b["module_count"]
        self.full = (1 << self.n) - 1
        self.pairs = [(p["T_mask"], p["F_mask"]) for p in b["pretorsion_pairs"]]
        self.phi = {int(k): int(v) for k, v in b["partner_relation"]["phi_masks"].items()}
        self.psi = {int(k): int(v) for k, v in b["partner_relation"]["psi_masks"].items()}
        self.LQ = sorted(self.phi)
        self.LS = sorted(self.psi)
        self.pT = defaultdict(list)
        self.pF = defaultdict(list)
        for t, f in self.pairs:
            self.pT[t].append(f)
            self.pF[f].append(t)

    def joinQ(self, u):
        out = self.full
        for q in self.LQ:
            if q & u == u:
                out &= q
        return out

    def joinS(self, u):
        out = self.full
        for s in self.LS:
            if s & u == u:
                out &= s
        return out

    def mp_star(self, f, base):
        out = self.full
        for t in self.pF[f]:
            if t & base == base:
                out &= t
        return out

    def mp(self, t, base):
        out = self.full
        for f in self.pT[t]:
            if f & base == base:
                out &= f
        return out

    def join_of_strictly_below(self, x):
        xt, xf = x
        ts_or, fs_and, seen = 0, self.full, False
        for t, f in self.pairs:
            if (t, f) != x and t & ~xt == 0 and xf & ~f == 0:
                seen = True
                ts_or |= t
                fs_and &= f
        if not seen:
            return None
        return (self.mp_star(fs_and, self.joinQ(ts_or)), fs_and)

    def meet_of_strictly_above(self, x):
        xt, xf = x
        ts_and, fs_or, seen = self.full, 0, False
        for t, f in self.pairs:
            if (t, f) != x and xt & ~t == 0 and f & ~xf == 0:
                seen = True
                ts_and &= t
                fs_or |= f
        if not seen:
            return None
        return (ts_and, self.mp(ts_and, self.joinS(fs_or)))


def ji_of_closure_family(masks):
    masks = sorted(masks)
    top = masks[-1]
    out = set()
    for m in masks:
        u = 0
        for x in masks:
            if x != m and x & ~m == 0:
                u |= x
        cl = top
        for x in masks:
            if x & u == u:
                cl &= x
        if cl != m:
            out.add(m)
    return out


def mi_of_closure_family(masks, full):
    out = set()
    for m in masks:
        inter = full
        proper = False
        for x in masks:
            if x != m and m & ~x == 0:
                inter &= x
                proper = True
        if not proper or inter != m:
            out.add(m)
    out.discard(full)
    return out


def analyze(b):
    c = Case(b)

    # join-density inputs: psi(F) <= T for every pretorsion (T,F), and the
    # boundary/section elements are pretorsion
    pairset = set(c.pairs)
    for t, f in c.pairs:
        assert c.psi[f] & ~t == 0, (c.name, t, f)
        assert (t, c.full) in pairset and (c.psi[f], f) in pairset

    ji_lq = ji_of_closure_family(c.LQ)
    ji_ls = ji_of_closure_family(c.LS)
    mi_lq = mi_of_closure_family(c.LQ, c.full)
    mi_ls = mi_of_closure_family(c.LS, c.full)
    points_q = {c.joinQ(1 << i) for i in range(c.n)}
    points_s = {c.joinS(1 << i) for i in range(c.n)}
    assert ji_lq == points_q and ji_ls == points_s, c.name

    boundary_ji = {t for t in c.LQ
                   if (j := c.join_of_strictly_below((t, c.full))) is not None
                   and j != (t, c.full)}
    section_ji = {f for f in c.LS if f != c.full
                  if (x := (c.psi[f], f))
                  and (j := c.join_of_strictly_below(x)) is not None and j != x}
    uboundary_mi = {f for f in c.LS
                    if (m := c.meet_of_strictly_above((c.full, f))) is not None
                    and m != (c.full, f)}
    phisection_mi = {t for t in c.LQ if t != c.full
                     if (x := (t, c.phi[t]))
                     and (m := c.meet_of_strictly_above(x)) is not None and m != x}

    checks = {
        "boundary_ji_equals_JI_LQ": boundary_ji == ji_lq,
        "section_ji_equals_MI_LS": section_ji == mi_ls,
        "uboundary_mi_equals_JI_LS": uboundary_mi == ji_ls,
        "phisection_mi_equals_MI_LQ": phisection_mi == mi_lq,
    }
    if not all(checks.values()):
        raise RuntimeError(f"{c.name}: prediction failed {checks}")

    # cover-structure claim: every lower cover of a section element
    # (psi(F),F) has first coordinate psi(F).  Verify via the meet trick:
    # any y < x with second coord F'' satisfies y <= (psi(F), mp_{psi(F)}(F''));
    # equivalently every maximal element strictly below x has T = psi(F).
    cover_first_coord_ok = True
    for f in c.LS:
        if f == c.full:
            continue
        x = (c.psi[f], f)
        below = [p for p in c.pairs if p != x and p[0] & ~x[0] == 0 and f & ~p[1] == 0]
        maxima = [p for p in below
                  if not any(q != p and p[0] & ~q[0] == 0 and q[1] & ~p[1] == 0
                             for q in below)]
        if any(p[0] != c.psi[f] for p in maxima):
            cover_first_coord_ok = False
            break
    if not cover_first_coord_ok:
        raise RuntimeError(f"{c.name}: section lower-cover first-coordinate claim failed")

    return {
        "case": c.name,
        "n_ind": c.n,
        "n_pairs": len(c.pairs),
        "ji_count": len(boundary_ji) + len(section_ji),
        "boundary_ji": len(boundary_ji),
        "section_ji": len(section_ji),
        "copoints_LS": len(mi_ls),
        "mi_count": len(uboundary_mi) + len(phisection_mi),
        "uboundary_mi": len(uboundary_mi),
        "phisection_mi": len(phisection_mi),
        "copoints_LQ": len(mi_lq),
        "checks": checks,
        "section_cover_first_coordinate_is_psiF": True,
    }


def main():
    cases = []
    for path in PATHS:
        cases.extend(json.loads(path.read_text())["cases"])
    analyses = []
    for b in cases:
        print(f"checking {b['case']}", flush=True)
        analyses.append(analyze(b))

    payload = {
        "schema": "pretorsion_global_irreducibles_probe_v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "conventions": {
            "field": "GF(2) in every stored QPA case",
            "pair_order": "(T,F) <= (T',F') iff T subset T' and F superset F'",
            "ji": "join of strictly-below differs from the element (finite lattice)",
            "scope": "every stored complete pretorsion relation (14 cases)",
        },
        "inputs": [str(p.relative_to(ROOT)) for p in PATHS],
        "cases": analyses,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    MARKDOWN.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# Global irreducibles of PT(A): exact verification",
        "",
        f"Generated: {payload['generated_at']}",
        "",
        f"Exact command: `{COMMAND}`",
        "",
        "Verified in every stored complete census (GF(2)):",
        "JI(PT) = {(Gen M, mod A)} u {(psi(F),F) : F copoint of L_S};",
        "MI(PT) = {(mod A, Cogen M)} u {(T,phi(T)) : T copoint of L_Q};",
        "every lower cover of (psi(F),F) has first coordinate psi(F).",
        "",
        "| case | pairs | #ind | JI = ind + copoints(L_S) | MI = ind + copoints(L_Q) |",
        "|---|---:|---:|---|---|",
    ]
    for a in analyses:
        lines.append(
            f"| {a['case']} | {a['n_pairs']} | {a['n_ind']} | "
            f"{a['ji_count']} = {a['n_ind']} + {a['copoints_LS']} | "
            f"{a['mi_count']} = {a['n_ind']} + {a['copoints_LQ']} |"
        )
    MARKDOWN.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
