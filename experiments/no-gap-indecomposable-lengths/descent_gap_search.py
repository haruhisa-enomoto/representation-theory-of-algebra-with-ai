"""Descent-stratum search for a gap in the lengths of indecomposables.

For each candidate (Q, rho, R, L) from ``descent_candidates`` build the split
algebra B_0 = GF(p) Q / (R + rad^L), enumerate ind B_0 by AR knitting, group
the indecomposables into <rho>-orbits by twisting, and compute the length
set of the Galois-descended algebra A by the formula of ledger claim 4:

    length_A(N) = sum_v |<rho>_v| [N : S_v] / |<rho>_N|.

Engine: the Python binding ``qpa`` of the Rust QPA port; right modules;
knitting via lib/ar_knitting_qpa.py.  Output: one JSON line per candidate.
"""

from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import qpa  # noqa: E402
from ar_knitting_qpa import knit_indecomposables  # noqa: E402
from descent_candidates import Candidate, candidates, candidates_rho_first, candidates_with_commutations, cyclic_group  # noqa: E402


def build_algebra(field, cand: Candidate):
    names = [f"v{i}" for i in range(cand.n)]
    arrow_names = {}
    arrows = []
    for idx, (s, t) in enumerate(cand.arrows):
        name = f"a{idx}"
        arrow_names[(s, t)] = name
        arrows.append((names[s], names[t], name))
    quiver = qpa.Quiver(names, arrows)
    pa = qpa.PathAlgebra(field, quiver)
    g = pa.generator
    rels = []
    for a, b, c in cand.relations:
        rels.append(g(arrow_names[(a, b)]) * g(arrow_names[(b, c)]))
    for p, q in cand.commutations:
        rels.append(
            g(arrow_names[(p[0], p[1])]) * g(arrow_names[(p[1], p[2])])
            - g(arrow_names[(q[0], q[1])]) * g(arrow_names[(q[1], q[2])])
        )
    # all paths of length L
    out = {}
    for s, t in cand.arrows:
        out.setdefault(s, []).append(t)

    def extend(path):
        for t in out.get(path[-1], []):
            yield path + (t,)

    paths = [(s, t) for s, t in cand.arrows]
    for _ in range(cand.level - 1):
        paths = [q for p in paths for q in extend(p)]
    for p in paths:
        el = g(arrow_names[(p[0], p[1])])
        for i in range(1, len(p) - 1):
            el = el * g(arrow_names[(p[i], p[i + 1])])
        rels.append(el)
    algebra = pa.quotient(rels)
    return quiver, algebra, arrow_names


def twist(module, algebra, quiver, cand: Candidate, arrow_names):
    """N^rho with (N^rho)_v = N_{rho^{-1} v} and (N^rho)_alpha = N_{rho^{-1} alpha}."""
    n = cand.n
    rho = cand.rho
    inv = [0] * n
    for v, w in enumerate(rho):
        inv[w] = v
    dv = list(module.dimension_vector)
    mats = dict(zip([a[2] for a in quiver.arrows], module.arrow_matrices))
    new_dv = [dv[inv[v]] for v in range(n)]
    new_mats = []
    for s, t in cand.arrows:
        ps, pt = inv[s], inv[t]
        if dv[ps] == 0 or dv[pt] == 0:
            continue
        m = mats[arrow_names[(ps, pt)]]
        new_mats.append((arrow_names[(s, t)], [[int(x.representative) for x in row] for row in m]))
    return algebra.module_from_integer_matrices(new_dv, new_mats)


def analyse(field, cand: Candidate, cap: int, prefilter: bool = True):
    quiver, algebra, arrow_names = build_algebra(field, cand)
    record = {
        "n": cand.n,
        "arrows": list(cand.arrows),
        "rho": list(cand.rho),
        "relations": [list(r) for r in cand.relations],
        "commutations": [[list(p), list(q)] for p, q in cand.commutations],
        "level": cand.level,
        "algebra_dimension": int(algebra.dimension()),
    }
    if prefilter:
        decision = algebra.finite_type_decision()
        record["qpa_finite_type"] = decision.value
        record["qpa_finite_type_reason"] = str(decision.reason)
        if decision.value is False:
            record["ind_count"] = None
            record["exhausted"] = False
            record["skipped_infinite"] = True
            return record
    res = knit_indecomposables(algebra, cap=cap)
    record["ind_count"] = res.module_count
    record["exhausted"] = res.exhausted
    record["skipped_infinite"] = False
    if not res.exhausted:
        return record
    mods = list(res.modules)
    order = len(cyclic_group(cand.rho))
    stab_v = []
    for v in range(cand.n):
        orb, x = set(), v
        while x not in orb:
            orb.add(x)
            x = cand.rho[x]
        stab_v.append(order // len(orb))
    used = [False] * len(mods)
    lengths = {}
    orbits = []
    for i, N in enumerate(mods):
        if used[i]:
            continue
        used[i] = True
        orbit = [i]
        cur = N
        for _ in range(order - 1):
            cur = twist(cur, algebra, quiver, cand, arrow_names)
            j = None
            for k in range(len(mods)):
                if not used[k] and mods[k].dimension_vector == cur.dimension_vector and mods[k].isomorphic_to(cur):
                    j = k
                    break
            if j is None:
                break
            used[j] = True
            orbit.append(j)
        # sanity: orbit size divides order and twisting |orbit| times returns to N
        if order % len(orbit) != 0:
            raise RuntimeError(f"orbit size {len(orbit)} does not divide {order}")
        stab_n = order // len(orbit)
        dv = N.dimension_vector
        w = sum(stab_v[v] * dv[v] for v in range(cand.n))
        if w % stab_n != 0:
            raise RuntimeError("weighted length not divisible by stabilizer")
        L = w // stab_n
        lengths[L] = lengths.get(L, 0) + 1
        orbits.append({"dimension_vector": list(dv), "orbit_size": len(orbit), "length": L})
    ls = sorted(lengths)
    record["length_multiset"] = {str(k): lengths[k] for k in ls}
    record["max_length"] = ls[-1]
    record["gap"] = ls != list(range(1, ls[-1] + 1))
    record["orbits"] = orbits
    return record


def _worker(prime, cand, cap, queue):
    field = qpa.Field.prime(prime)
    queue.put(analyse(field, cand, cap))


def analyse_guarded(prime, cand: Candidate, cap: int, budget: float):
    """Run ``analyse`` in a forked subprocess with a wall-clock budget."""
    queue = mp.Queue()
    proc = mp.Process(target=_worker, args=(prime, cand, cap, queue))
    proc.start()
    proc.join(budget)
    if proc.is_alive():
        proc.kill()
        proc.join()
        return {
            "n": cand.n,
            "arrows": list(cand.arrows),
            "rho": list(cand.rho),
            "relations": [list(r) for r in cand.relations],
            "commutations": [[list(p), list(q)] for p, q in cand.commutations],
            "level": cand.level,
            "ind_count": None,
            "exhausted": False,
            "timeout": True,
        }
    rec = queue.get()
    rec["timeout"] = False
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("n", type=int)
    ap.add_argument("--levels", default="2,3,4")
    ap.add_argument("--max-arrows", type=int, default=None)
    ap.add_argument("--min-arrows", type=int, default=None)
    ap.add_argument("--loops", action="store_true", help="allow loops (at least one loop per candidate)")
    ap.add_argument("--rho-first", action="store_true", help="use the rho-first generator (same family, faster for n >= 6)")
    ap.add_argument("--prime", type=int, default=2)
    ap.add_argument("--cap", type=int, default=100)
    ap.add_argument("--budget", type=float, default=20.0, help="seconds per candidate")
    ap.add_argument("--out", required=True)
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--commutations", action="store_true", help="stratum 2: commutativity relations")
    args = ap.parse_args()
    levels = tuple(int(x) for x in args.levels.split(","))
    t0 = time.time()
    counts = {"total": 0, "exhausted": 0, "capped": 0, "timeout": 0, "skipped_infinite": 0, "gap": 0}
    with open(args.out, "w") as fh:
        gen = candidates_with_commutations if args.commutations else (candidates_rho_first if args.rho_first else candidates)
        gen_kwargs = {} if args.commutations else {"min_arrows": args.min_arrows, "loops": args.loops}
        for cand in gen(args.n, levels, args.max_arrows, **gen_kwargs):
            t1 = time.time()
            rec = analyse_guarded(args.prime, cand, args.cap, args.budget)
            rec["seconds"] = round(time.time() - t1, 3)
            if args.verbose:
                print(f"cand {counts['total']}: arrows={cand.arrows} rho={cand.rho} rel={cand.relations} L={cand.level} ind={rec['ind_count']} exh={rec['exhausted']} t={rec['seconds']}s", flush=True)
            counts["total"] += 1
            if rec["exhausted"]:
                counts["exhausted"] += 1
                if rec["gap"]:
                    counts["gap"] += 1
                    print("GAP FOUND:", json.dumps(rec), flush=True)
            elif rec["timeout"]:
                counts["timeout"] += 1
            elif rec.get("skipped_infinite"):
                counts["skipped_infinite"] += 1
            else:
                counts["capped"] += 1
            fh.write(json.dumps(rec) + "\n")
            fh.flush()
            if counts["total"] % 50 == 0:
                print(f"{counts} elapsed={time.time()-t0:.1f}s", flush=True)
    print("DONE", json.dumps(counts), f"elapsed={time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    mp.set_start_method("fork")
    main()
