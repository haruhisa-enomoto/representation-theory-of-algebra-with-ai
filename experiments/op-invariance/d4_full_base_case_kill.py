"""Complete base-case kill test for the (D4, 1, 1) family representative.

Same method as d3m_survivor_base_case_kill (which closed the D6 m=2
core), applied to the frequency-1 type (D4, 1, 1): stable quiver
ZD4/tau^5 (20 vertices), rank K_0 = 4 projectives.  This closes the
PROJECTIVE-mass trace gap left open by the refutation of Conjecture P
(note 161028): the freq1_full_trace_sweep covers stable-supported
traces synthetically; here the FULL Hom matrix (projectives included)
is built for every valid configuration, and every trace vector obeying
the base case's dimension equality is enumerated — projective mass
included — followed by the complete E-layer search.

Configurations: all C(20,4) 4-subsets of stable vertices, filtered by
det K_full = +-1 and H = K_full^{-1} >= 0 with positive diagonal.
Every survivor of the filter is treated as a candidate algebra model
(spurious candidates only strengthen the kill).

Artifacts:
  data/op-invariance/d4_full_base_case_kill.json
  results/op-invariance/d4_full_base_case_kill.md
"""

from __future__ import annotations

import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)

from folded_cartan_mobius_verification import (  # noqa: E402
    Quotient, det_bareiss, matinv)
from d3m_survivor_base_case_kill import (  # noqa: E402
    build_extended, base_case_search, e_layer_search)

DATA = os.path.join(ROOT, "data", "op-invariance",
                    "d4_full_base_case_kill.json")
RESULTS = os.path.join(ROOT, "results", "op-invariance",
                       "d4_full_base_case_kill.md")

E_LAYER_CAP = 18   # zero-locus size cap for complete E enumeration


def candidate_configurations_k(q, k):
    out = []
    verts = list(q.vertices)
    for ws in itertools.combinations(verts, k):
        labels, K = build_extended(q, list(ws))
        det = det_bareiss([r[:] for r in K])
        if det not in (1, -1):
            continue
        H = matinv(K)
        N = len(K)
        if all(H[i][j] >= 0 for i in range(N) for j in range(N)) and \
           all(H[i][i] >= 1 for i in range(N)):
            out.append({"config": [list(w) for w in ws],
                        "labels": labels,
                        "H": [[int(x) for x in row] for row in H]})
    return out


def main():
    q = Quotient("D4", 5, "id")
    cands = candidate_configurations_k(q, 4)
    print(f"valid configuration candidates: {len(cands)}", flush=True)
    report = {"candidates": len(cands), "cases": []}
    any_full = False
    for cand in cands:
        passing, checked = base_case_search(cand["labels"], cand["H"])
        labels = [tuple(lab) for lab in cand["labels"]]
        big = [p for p in passing
               if sum(1 for j, d in enumerate(p["delta"])
                      if d == 0 and tuple(p["Y"]) != labels[j])
               > E_LAYER_CAP]
        ok = [p for p in passing if p not in big]
        elayer = e_layer_search(labels, cand["H"], ok)
        n_real = sum(1 for e in elayer if e["criterion_E_count"])
        if n_real:
            any_full = True
        report["cases"].append(
            {"config": cand["config"], "u_vectors_checked": checked,
             "residue_passing": len(passing),
             "skipped_large_zero_locus": len(big),
             "e_layer": elayer, "full_pass": n_real})
        print(f"config {cand['config']}: {checked} traces, "
              f"{len(passing)} residue-passing "
              f"({len(big)} skipped: zero-locus > {E_LAYER_CAP}), "
              f"{n_real} with criterion-passing E", flush=True)

    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with open(DATA, "w") as fh:
        json.dump(report, fh, indent=1)
    lines = ["# Complete base-case kill: (D4, 1, 1) at n = 5", ""]
    lines.append(f"Valid configurations: {report['candidates']}")
    for c in report["cases"]:
        lines.append(
            f"- config {c['config']}: {c['u_vectors_checked']} traces, "
            f"{c['residue_passing']} residue-passing, "
            f"{c['skipped_large_zero_locus']} skipped (zero-locus cap), "
            f"{c['full_pass']} full passes")
        for e in c["e_layer"]:
            if e["criterion_E_count"]:
                lines.append(f"    - SURVIVOR Y={e['Y']} u={e['u']}: "
                             f"{e['examples']}")
    lines.append("")
    if any_full:
        lines.append("VERDICT: full criterion passes exist — corner NOT "
                     "closed numerically here; module-level input needed.")
    else:
        skipped = sum(c["skipped_large_zero_locus"]
                      for c in report["cases"])
        if skipped:
            lines.append(f"VERDICT: no full pass among enumerated E; "
                         f"{skipped} residue survivors skipped by the "
                         f"zero-locus cap — TRUNCATED, not a complete "
                         f"kill until those are decided.")
        else:
            lines.append("VERDICT: COMPLETE KILL — base case empty "
                         "(all traces, projective mass included) on "
                         "every configuration of (D4, 1, 1) at n=5.")
    with open(RESULTS, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines[-6:]))


if __name__ == "__main__":
    main()
