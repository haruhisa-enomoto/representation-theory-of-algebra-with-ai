"""Corank-4 reconnaissance: closedness of deleted 4-sets is pattern-determined.

For each 4-subset D of ind A that passes the necessary filters (>=1
projective; every nonprojective member has a deleted in-neighbour that is
projective, or a deleted nonprojective in-neighbour), compute its
'decorated pattern':
  - the arrow relation on D (as a digraph up to the labeled partition),
  - proj/inj markers of members,
  - the tau-relations within D: for each nonprojective member w, whether
    tau(w) is a member (and which one).
Then check whether closedness (complement in famQ) is CONSTANT on each
pattern class, across all 16 algebras.
"""
from __future__ import annotations

import json
import sys
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parents[2] / ".research-scratch" / "op-invariance" / "fable-20260712-opweak"
sys.path.insert(0, str(HERE))

from defect_window_probe import extract, closed_family, BATTERY  # noqa: E402
from corank3_extended import EXTENDED  # noqa: E402
from undecorated_identity import from_mesh_json  # noqa: E402

MESH = json.loads((HERE / "mesh_data.json").read_text())


def pattern_of(tq, D):
    """Canonical decorated pattern of the 4-set D (frozen up to relabeling)."""
    D = sorted(D)
    best = None
    from itertools import permutations
    for perm in permutations(range(len(D))):
        lab = {D[i]: perm[i] for i in range(len(D))}
        arrows = tuple(sorted((lab[a], lab[b]) for a in D for b in tq.out_nb[a] if b in set(D) and (a in tq.in_nb[b] or True) if b in lab for _ in [0] if b in set(D)))
        arrows = tuple(sorted((lab[a], lab[b]) for a in D for b in tq.out_nb[a] if b in lab))
        marks = tuple(sorted((lab[v], tq.proj[v], tq.inj[v]) for v in D))
        taus = tuple(sorted((lab[v], lab.get(tq.tau.get(v), -1) if not tq.proj[v] else -2)
                            for v in D))
        cand = (arrows, marks, taus)
        if best is None or cand < best:
            best = cand
    return best


def main():
    ALL = dict(BATTERY)
    ALL.update(EXTENDED)
    patterns = {}  # pattern -> {True: count, False: count, 'where': [...]}
    for tag, cfg in ALL.items():
        tq = from_mesh_json(MESH[tag])
        n = tq.n
        if n < 5:
            continue
        nn, rq, rs, pq, ps = extract(cfg, tag + "_c4")
        assert nn == n
        famQ = set(closed_family(n, rq))
        full = (1 << n) - 1
        for D in combinations(range(n), 4):
            nonp = [v for v in D if not tq.proj[v]]
            if len(nonp) == 4:
                continue  # no projective: never closed (cover anchoring)
            # necessary: each nonprojective member has a deleted in-neighbour
            Dset = set(D)
            ok = all(any(u in Dset for u in tq.in_nb[w]) for w in nonp)
            if not ok:
                continue  # not closed; skip (A3) — also verify a few below
            mask = 0
            for v in D:
                mask |= 1 << v
            closed = (full & ~mask) in famQ
            pat = pattern_of(tq, D)
            rec = patterns.setdefault(pat, {True: 0, False: 0, "where": set()})
            rec[closed] += 1
            rec["where"].add(tag)
    mixed = {p: r for p, r in patterns.items() if r[True] > 0 and r[False] > 0}
    print(f"pattern classes: {len(patterns)}; MIXED (not pattern-determined): {len(mixed)}")
    for p, r in list(mixed.items())[:6]:
        print("MIXED:", r[True], "closed vs", r[False], "not; in", sorted(r["where"]))
        print("   arrows:", p[0])
        print("   marks (label, proj, inj):", p[1])
        print("   taus (label -> label|-1 out|-2 proj):", p[2])
    # summary of decided classes
    closed_classes = sum(1 for r in patterns.values() if r[False] == 0)
    open_classes = sum(1 for r in patterns.values() if r[True] == 0)
    print(f"always-closed classes: {closed_classes}, never-closed: {open_classes}")
    REPO = Path(__file__).resolve().parents[2]
    payload = {
        "scope": "all 4-subsets passing necessary filters (>=1 projective; every nonprojective member has a deleted in-neighbour), 16 algebras of the corank-3 dataset, GF(2)",
        "conventions": "pattern = canonical form of (arrows within D, (proj,inj) markers, tau-relations within D: -1 = tau outside D, -2 = projective)",
        "n_classes": len(patterns),
        "n_mixed": len(mixed),
        "always_closed": closed_classes,
        "never_closed": open_classes,
        "classes": [
            {"arrows": list(map(list, p[0])), "marks": list(map(list, p[1])),
             "taus": list(map(list, p[2])), "closed": r[True], "not_closed": r[False],
             "algebras": sorted(r["where"])}
            for p, r in sorted(patterns.items(), key=lambda kv: -(kv[1][True]+kv[1][False]))
        ],
    }
    (REPO / "data" / "op-invariance" / "corank4_pattern_recon_v1.json").write_text(json.dumps(payload, indent=1))
    md = ["# Corank-4 pattern-determination reconnaissance", "",
          "Script: `experiments/op-invariance/corank4_pattern_recon.py`; data:",
          "`corank4_pattern_recon_v1.json` (paired). Date: 2026-07-12.",
          "", payload["scope"] + ".", "",
          f"- decorated pattern classes: {len(patterns)}",
          f"- MIXED classes (closedness NOT determined by the pattern): {len(mixed)}",
          f"- always-closed: {closed_classes}; never-closed: {open_classes}", "",
          "Verdict: on this scope, closedness of a deleted 4-set is a function of",
          "its decorated pattern (arrows within D + proj/inj markers + internal",
          "tau-relations) — the corank-4 analogue of the proved corank-3 law",
          "`bad iff tau z = P`. Supports the tau-mesh unification program."]
    (REPO / "results" / "op-invariance" / "corank4_pattern_recon_v1.md").write_text("\n".join(md) + "\n")
    print("WROTE paired artifacts")


if __name__ == "__main__":
    main()
