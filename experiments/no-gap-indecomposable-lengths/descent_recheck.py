"""Re-analyse undecided records (capped or timed out) of a descent search.

Reads a search output file, selects records that are neither exhausted nor
skipped as representation-infinite, and re-runs ``analyse`` with a larger
knitting cap and wall-clock budget, bypassing the finite-type prefilter.
Writes one JSON record per rechecked candidate.
"""

from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import descent_gap_search as search  # noqa: E402
from descent_candidates import Candidate  # noqa: E402


def undecided(record):
    return not record.get("exhausted") and not record.get("skipped_infinite")


def to_candidate(record):
    return Candidate(
        record["n"],
        tuple(tuple(a) for a in record["arrows"]),
        tuple(record["rho"]),
        tuple(tuple(r) for r in record["relations"]),
        record["level"],
        tuple((tuple(p), tuple(q)) for p, q in record.get("commutations", [])),
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("--out", required=True)
    ap.add_argument("--prime", type=int, default=2)
    ap.add_argument("--cap", type=int, default=400)
    ap.add_argument("--budget", type=float, default=90.0)
    args = ap.parse_args()
    records = [json.loads(line) for line in open(args.inp)]
    todo = [r for r in records if undecided(r)]
    print(f"{len(todo)} undecided records of {len(records)}", flush=True)
    original = search.analyse

    def no_prefilter(field, cand, cap, prefilter=True):
        return original(field, cand, cap, prefilter=False)

    search.analyse = no_prefilter
    counts = {"total": 0, "exhausted": 0, "gap": 0, "capped": 0, "timeout": 0}
    with open(args.out, "w") as fh:
        for rec in todo:
            cand = to_candidate(rec)
            t0 = time.time()
            new = search.analyse_guarded(args.prime, cand, args.cap, args.budget)
            new["seconds"] = round(time.time() - t0, 1)
            counts["total"] += 1
            if new["exhausted"]:
                counts["exhausted"] += 1
                if new["gap"]:
                    counts["gap"] += 1
                    print("GAP FOUND:", json.dumps(new), flush=True)
            elif new["timeout"]:
                counts["timeout"] += 1
            else:
                counts["capped"] += 1
            print(f"recheck: arrows={cand.arrows} rel={cand.relations} com={cand.commutations} L={cand.level} -> ind={new.get('ind_count')} exh={new['exhausted']} timeout={new['timeout']} gap={new.get('gap')} t={new['seconds']}s", flush=True)
            fh.write(json.dumps(new) + "\n")
            fh.flush()
    print("DONE", json.dumps(counts), flush=True)


if __name__ == "__main__":
    mp.set_start_method("fork")
    main()
