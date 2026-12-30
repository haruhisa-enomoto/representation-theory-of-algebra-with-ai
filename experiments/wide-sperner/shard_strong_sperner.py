"""Exact strong-Sperner verdicts for Coxeter shard orders, including Psi(H4).

Thread: wide-sperner (campaign 2026-07-11). Controls: Psi(B3), Psi(H3),
Psi(D4), Psi(B4), Psi(F4) — all have exactly-verified SBDs (ledger row 4),
so d_k must equal the cumulative sorted Whitney sums. Target: Psi(H4)
(14400 elements), where SBD search timed out (row 4: UNDECIDED) and no
published result exists (literature sweep 2026-07-11): a direct
Greene-Kleitman verdict here is new either way.

Method: weak order + extended-kappa shard order (Enomoto arXiv:2201.00595,
kappa order = shard/core label order for finite Coxeter weak orders);
d_k = max union of k antichains via min-cost flow (Greene-Kleitman duality,
Frank 1980); strongly Sperner iff d_k <= sum of k largest Whitney numbers
for all k (>= holds via rank levels, so pass = equality).

Certificates: for each k the optimal disjoint chain family (all |C| > k)
is re-verified independently against the kappa-order comparability bitsets:
chains valid, pairwise disjoint, and d_k = m - sum(|C| - k). This makes the
verdict self-certifying: UPPER bound by the explicit chain family (weak
duality: any k-family meets each chain in <= min(|C|,k) elements), LOWER
bound by the k largest rank levels. Neither direction trusts the flow code.

Usage (repo root):
  uv run python experiments/wide-sperner/shard_strong_sperner.py \
      --groups B3,H3,D4,B4,F4,H4 \
      --out data/wide-sperner/shard_strong_sperner.json \
      --result-out results/wide-sperner/shard_strong_sperner.md
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from subcat.paths import REPO_ROOT
from subcat.shard_orders import extended_kappa, kappa_order_covers, weak_order
from subcat.sperner import dk_flow

CONVENTIONS = """\
Conventions: Psi(W) = shard intersection order = core label order of the
right weak order of W, constructed as the kappa order (x <= y and
exk(x) >= exk(y), extended kappa map of Barnard-Todorov-Zhu) per Enomoto
arXiv:2201.00595; elements = all of W; rank(x) = #weak-order lower covers
= |CJR(x)|; Whitney numbers = W-Eulerian numbers. d_k = maximum size of a
union of k antichains (Greene-Kleitman); strongly Sperner iff for all k,
d_k <= sum of the k largest Whitney numbers; with rank symmetry +
unimodality (known) this is Peck. SBD = symmetric Boolean decomposition in
the subposet sense (SBD => SCD => Peck => strongly Sperner)."""


def verify_chain_certificate(m, kdown, chains, k, dk):
    """Independent re-verification of the dual certificate."""
    seen = set()
    excess = 0
    for c in chains:
        assert len(c) > 0
        for v in c:
            assert v not in seen, "chains not disjoint"
            seen.add(v)
        for a, b in zip(c, c[1:]):
            assert (kdown[b] >> a) & 1, "not a chain in the kappa order"
        excess += max(len(c) - k, 0)
    assert dk == m - excess, (dk, m, excess)
    return excess


def run_group(group: str, log):
    t0 = time.time()
    W = weak_order(group)
    m = W["m"]
    log(f"[{group}] weak order built: m={m} ({time.time()-t0:.1f}s)")
    exk = extended_kappa(W)
    log(f"[{group}] extended kappa done ({time.time()-t0:.1f}s)")
    covers, kdown = kappa_order_covers(W, exk)
    log(f"[{group}] kappa-order covers: {len(covers)} ({time.time()-t0:.1f}s)")
    rank = [len(W["dnc"][i]) for i in range(m)]
    nlev = max(rank) + 1
    whitney = [0] * nlev
    for r in rank:
        whitney[r] += 1
    srt = sorted(whitney, reverse=True)
    rows = []
    ok = True
    for k in range(1, nlev + 1):
        tk = time.time()
        dk, chains = dk_flow(m, covers, k, return_chains=True)
        excess = verify_chain_certificate(m, kdown, chains, k, dk)
        bound = sum(srt[:k])
        rows.append({"k": k, "d_k": dk, "bound": bound,
                     "chains_in_certificate": len(chains),
                     "certified_excess": excess,
                     "pass": dk <= bound, "seconds": round(time.time() - tk, 1)})
        ok = ok and dk <= bound
        log(f"[{group}] k={k}: d_k={dk} bound={bound} "
            f"{'PASS' if dk <= bound else '*** FAIL ***'} "
            f"({len(chains)} chains, {time.time()-tk:.1f}s)")
    return {
        "group": group, "m": m, "whitney": whitney,
        "kappa_cover_count": len(covers),
        "rows": rows, "strongly_sperner": ok,
        "seconds_total": round(time.time() - t0, 1),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--groups", default="B3,H3,D4,B4,F4,H4")
    ap.add_argument("--out", default="data/wide-sperner/shard_strong_sperner.json")
    ap.add_argument("--result-out",
                    default="results/wide-sperner/shard_strong_sperner.md")
    args = ap.parse_args()

    out_path = Path(REPO_ROOT) / args.out
    res_path = Path(REPO_ROOT) / args.result_out
    out_path.parent.mkdir(parents=True, exist_ok=True)
    res_path.parent.mkdir(parents=True, exist_ok=True)

    print(CONVENTIONS)
    results = {"date": "2026-07-11", "agent": "claude",
               "script": "experiments/wide-sperner/shard_strong_sperner.py",
               "command": f"--groups {args.groups}",
               "conventions": CONVENTIONS, "groups": []}

    def log(msg):
        print(msg, flush=True)

    for g in args.groups.split(","):
        res = run_group(g.strip(), log)
        results["groups"].append(res)
        out_path.write_text(json.dumps(results, indent=1))  # checkpoint
        log(f"[{g}] checkpointed to {out_path}")

    lines = ["# Shard orders: exact strong-Sperner verdicts (Greene-Kleitman)",
             "", f"Date: 2026-07-11. Script: `{results['script']}`.",
             f"Command: `uv run python {results['script']} --groups {args.groups}`",
             "", "```", CONVENTIONS, "```", "",
             "Certificates: per k, an explicit disjoint chain family (re-verified",
             "against the kappa-order bitsets) proves d_k <= m - sum(|C|-k); the k",
             "largest rank levels prove d_k >= the Whitney bound. Stored in the",
             "paired JSON (counts; families reproducible by rerunning).", "",
             "| group | m | Whitney | strongly Sperner | d_k (k=1..) | bounds |",
             "|---|---|---|---|---|---|"]
    for res in results["groups"]:
        dks = ",".join(str(r["d_k"]) for r in res["rows"])
        bds = ",".join(str(r["bound"]) for r in res["rows"])
        lines.append(
            f"| {res['group']} | {res['m']} | {res['whitney']} | "
            f"{'YES' if res['strongly_sperner'] else 'NO'} | {dks} | {bds} |")
    lines += ["", "Controls B3/H3/D4/B4/F4 have exactly-verified SBDs (ledger",
              "row 4), so equality d_k = bound is forced there; H4 is the open",
              "target (SBD undecided, no published result)."]
    res_path.write_text("\n".join(lines) + "\n")
    print(f"written: {out_path}\n         {res_path}")


if __name__ == "__main__":
    main()
