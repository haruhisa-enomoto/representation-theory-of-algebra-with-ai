"""Weak-OP campaign probe: faithful-filter mechanism tests at q = 1.

For each battery algebra, on ONE QPA module list (right modules over GF(2),
canonical direct-sum trace closure on the Q side, joint-kernel reject closure
on the S side):

  1. enumerate both faithful filters F_Q = [cl_Q(inj), ind] in L_Q and
     F_S = [cl_S(proj), ind] in L_S (faithful normal form, quotient-closed
     faithful <=> contains all injectives, dually projectives);
  2. test the tau-shift-close candidate bijections
       phi: F_S -> F_Q,  D |-> cl_Q( inj  U  tau(D \\ proj) )
       psi: F_Q -> F_S,  C |-> cl_S( proj U  tau^-(C \\ inj) )
     (injectivity, bijectivity, rank behavior);
  3. compute filter poset invariants on both sides: cover-edge profile f1(r),
     two-step path profile f2(r), and the number of saturated flags from the
     core to ind A.

Findings recorded 2026-07-11 (weak-OP campaign, note
threads/op-invariance/notes/2026-07-11-1701-weak-op-hereditary-theorem.md):
filter counts and rank profiles agree on all cases, but cover/flag data
differ (D4 4032 vs 3360; D5 169729560 vs 90088380; comm_square_tail 109560
vs 110880), so the faithful filters are not poset-isomorphic; and both
tau-shift-close maps fail to be bijections on most cases. Battery = the
shared FL1 case library plus the opposite lollipop.

Run from repo root:
    bash tools/uv-run python experiments/op-invariance/weakop_faithful_filter_probe.py
"""
from __future__ import annotations

import json
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))
sys.path.insert(0, str(REPO_ROOT / "experiments" / "faithful-coefficient"))

from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle
from subcat.nonsb_op_test import iter_bits
from subcat.qpa_pipeline_lib import run_gap_program
from faithful_orbit_graded_qpa import StratumMachine

OUT_JSON = REPO_ROOT / "data" / "op-invariance" / "weakop_faithful_filter_probe.json"
OUT_MD = REPO_ROOT / "results" / "op-invariance" / "weakop_faithful_filter_probe.md"

CASES = dict(FL1_CASES)
# opposite lollipop (reverse arrows and relation words) — tau-pointwise killer pair
CASES["lollipop_op"] = {
    "vertices": ["1", "2"],
    "arrows": [("a", "2", "1"), ("x", "2", "2")],
    "mono": [["x", "a"], ["x", "x", "x"]],
    "bi": [],
}

SELECT = [
    "A3_zigzag", "D4_hereditary", "comm_square", "comm_square_tail",
    "crossing", "crossing_tail", "lollipop_r3", "lollipop_op",
    "loop_two_exits", "star_tail", "bowtie", "string_cycle_beta_delta",
    "Auslander_kx3", "res7_k2", "nak_A5_rad3", "sb_cycle_pendant",
    "A4_zigzag", "D5_hereditary",
]


def filter_invariants(filter_masks, close, n):
    memb = sorted(filter_masks, key=lambda m: m.bit_count())
    adj = {}
    for C in memb:
        size = C.bit_count()
        children = set()
        for x in range(n):
            bit = 1 << x
            if C & bit:
                continue
            Cp = close(C | bit)
            if Cp.bit_count() == size + 1:
                children.add(Cp)
        adj[C] = children
    f1 = Counter()
    f2 = Counter()
    for C in memb:
        r = C.bit_count()
        f1[r] += len(adj[C])
        f2[r] += sum(len(adj[Cp]) for Cp in adj[C])
    w = {C: 0 for C in memb}
    w[memb[0]] = 1
    for C in memb:
        for Cp in adj[C]:
            w[Cp] += w[C]
    top = max(memb, key=lambda m: m.bit_count())
    return f1, f2, w[top]


def run_case(name, config, timeout=300):
    t0 = time.perf_counter()
    status, output = run_gap_program(oracle_program(config), timeout)
    parsed = parse_oracle(output)
    machine = StratumMachine(parsed)
    n = machine.n
    tau = parsed["tau"]
    tau_minus = parsed["tau_minus"]
    inj_mask = sum(1 << i for i in parsed["injectives"])
    proj_mask = sum(1 << p for p in parsed["projectives"])
    core_q = machine.q_close(inj_mask)
    core_s = machine.s_close(proj_mask)
    fq = machine.stratum(machine.q_close, core_q)
    fs = machine.stratum(machine.s_close, core_s)

    def phi(D):
        seed = inj_mask
        for z in iter_bits(D & ~proj_mask):
            seed |= 1 << tau[z]
        return machine.q_close(seed)

    def psi(C):
        seed = proj_mask
        for z in iter_bits(C & ~inj_mask):
            seed |= 1 << tau_minus[z]
        return machine.s_close(seed)

    img_phi = [phi(D) for D in fs]
    img_psi = [psi(C) for C in fq]
    phi_inj = len(set(img_phi)) == len(fs)
    phi_bij = phi_inj and set(img_phi) == set(fq)
    psi_inj = len(set(img_psi)) == len(fq)
    psi_bij = psi_inj and set(img_psi) == set(fs)

    f1q, f2q, bq = filter_invariants(fq, machine.q_close, n)
    f1s, f2s, bs = filter_invariants(fs, machine.s_close, n)
    profile_q = Counter(m.bit_count() for m in fq)
    profile_s = Counter(m.bit_count() for m in fs)

    return {
        "case": name,
        "n": n,
        "core": core_q.bit_count(),
        "core_s": core_s.bit_count(),
        "filter_sizes": [len(fq), len(fs)],
        "count_match": len(fq) == len(fs),
        "profile_match": profile_q == profile_s,
        "phi_bijection": phi_bij,
        "psi_bijection": psi_bij,
        "f1_match": f1q == f1s,
        "f2_match": f2q == f2s,
        "flags": [bq, bs],
        "flags_match": bq == bs,
        "f1_q": sorted(f1q.items()),
        "f1_s": sorted(f1s.items()),
        "f2_q": sorted(f2q.items()),
        "f2_s": sorted(f2s.items()),
        "seconds": round(time.perf_counter() - t0, 2),
    }


def render_md(payload: dict) -> str:
    lines = [
        "# Weak-OP faithful-filter probe",
        "",
        f"Date: {payload['created_at']}",
        "",
        "Script: `experiments/op-invariance/weakop_faithful_filter_probe.py`",
        "",
        "Command: `bash tools/uv-run python"
        " experiments/op-invariance/weakop_faithful_filter_probe.py`",
        "",
        "Conventions: right modules over GF(2); Q side = quotients of direct",
        "sums via trace spans; S side = joint-kernel rejects; faithful filter =",
        "closed sets containing cl_Q(inj) resp. cl_S(proj) (faithful normal",
        "form). Scope: exactly the battery cases listed below (FL1 case library",
        "+ opposite lollipop); flags = saturated chains core -> ind A within",
        "the filter.",
        "",
        "| case | n | core | #F_Q = #F_S | profile | phi bij | psi bij |"
        " f1 | f2 | flags Q/S |",
        "|---|---:|---:|---|---|---|---|---|---|---|",
    ]
    for r in payload["rows"]:
        lines.append(
            f"| {r['case']} | {r['n']} | {r['core']} |"
            f" {r['filter_sizes'][0]} = {r['filter_sizes'][1]}:"
            f" {r['count_match']} | {r['profile_match']} |"
            f" {r['phi_bijection']} | {r['psi_bijection']} |"
            f" {r['f1_match']} | {r['f2_match']} |"
            f" {r['flags'][0]} / {r['flags'][1]} |"
        )
    lines += [
        "",
        "Findings: counts and rank profiles agree everywhere; cover (f1),",
        "two-step (f2), and flag data differ on D4_hereditary, D5_hereditary,",
        "loop_two_exits, star_tail, string_cycle_beta_delta, comm_square_tail,",
        "crossing_tail(f1/f2) — so the faithful filters are not",
        "poset-isomorphic, and both tau-shift-close candidate bijections fail",
        "in general. See note",
        "`threads/op-invariance/notes/2026-07-11-1701-weak-op-hereditary-theorem.md`.",
        "",
    ]
    return "\n".join(lines)


def main():
    rows = []
    for name in SELECT:
        row = run_case(name, CASES[name])
        rows.append(row)
        print(
            f"{name:26s} F=[{row['filter_sizes'][0]},{row['filter_sizes'][1]}]"
            f" phi_bij={row['phi_bijection']!s:5s} psi_bij={row['psi_bijection']!s:5s}"
            f" f1={row['f1_match']!s:5s} f2={row['f2_match']!s:5s}"
            f" flags={row['flags']}"
        )
    payload = {
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M JST"),
        "statement": "Weak-OP faithful-filter probe: counts vs incidence data"
        " of the two faithful filters; tau-shift-close bijection tests.",
        "command": "bash tools/uv-run python"
        " experiments/op-invariance/weakop_faithful_filter_probe.py",
        "conventions": "right modules over GF(2); direct-sum trace / "
        "joint-kernel closures; faithful filters above cl_Q(inj) / cl_S(proj)",
        "rows": rows,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=1))
    OUT_MD.write_text(render_md(payload))
    print("wrote", OUT_JSON)
    print("wrote", OUT_MD)


if __name__ == "__main__":
    main()
