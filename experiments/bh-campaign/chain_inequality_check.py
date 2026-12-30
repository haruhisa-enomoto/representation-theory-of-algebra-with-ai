"""Test the level-3 chain inequality (dagger) + extreme-level BH decomposition
on the 16-algebra ladder battery.

Program note: threads/bh-campaign/notes/
2026-07-12-1910-claude-bh-level2-theorem-and-level3-reduction.md  (sec. 4-5).

  (dagger):  Ch <= Sum_x C(in_x,2) + Sum_y C(d_y,2) + U_3 + Sum_{P in P\\I} d(P)

with Ch = chord-free chains (P; y->z) in the AR quiver (P projective, y,z
nonprojective, no chord P->z), d_y = #projective AR-in-neighbours of
nonprojective y, d(P) = #nonprojective AR-out-neighbours of P, U_3 = #iso
classes of uniserial length-3 modules, in_x/out_x Gabriel-quiver degrees.

Inputs: data/op-invariance/ladder_law_full_verification_v1.json (algebra
configs + AR mesh data); ground-truth profiles recomputed live via
subcat.nonsb_op_test.profiles (GAP/QPA + Rust op_profile).  U_3 is extracted
by inverting the audited rank-3 formula (bottom-ranks theorem) on the true
a_3; all other statistics are direct.

Per algebra (a_k = Q-side profile; S-side asserted equal at the four proved
extreme levels):
  F2     a_2 == C(v,2) + |Q1|                      [bottom-ranks theorem]
  FC2    a_{n-2} == C(v,2) + a(A)                  [level-2 corank theorem]
  FC3    a_{n-3} == corank-3 closed formula        [corank-3 theorem]
  DELTA3 exact difference identity of the program note, sec. 4
  DAGGER sharp (dagger), slack reported
  BH/U   full-profile bottom-heaviness a_k >= a_{n-k} (k <= n/2), unimodality

Run from repo root (GAP required; the two n=18/19 posets dominate):

    uv run python experiments/bh-campaign/chain_inequality_check.py \
        [--out data/bh-campaign/chain_inequality_v1.json] [tags...]
"""
from __future__ import annotations

import json
import sys
from math import comb
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "lib" / "python"))

from subcat.nonsb_op_test import profiles  # noqa: E402

DATA = REPO / "data/op-invariance/ladder_law_full_verification_v1.json"

CONVENTIONS = (
    "Right modules; C quotient-closed iff ind Fac(add C) = C (direct sums); "
    "profile a_k = #closed sets of size k, n = |ind A|; BH at level k means "
    "a_k >= a_{n-k}; mesh data 0-based QPA knitting order per "
    "data/op-invariance/ladder_law_full_verification_v1.json; adjacency "
    "statistics deduplicate mesh multiplicities (trivial valuation expected)."
)


def mesh_stats(mesh):
    n = mesh["n"]
    proj = {v: mesh["proj"][str(v)] for v in range(n)}
    inj = {v: mesh["inj"][str(v)] for v in range(n)}
    in_nb = {v: set(mesh["radp"][str(v)]) if proj[v] else set(mesh["mid"][str(v)])
             for v in range(n)}
    out_nb = {v: set() for v in range(n)}
    for y, us in in_nb.items():
        for u in us:
            out_nb[u].add(y)
    d_y = {y: sum(1 for u in in_nb[y] if proj[u])
           for y in range(n) if not proj[y]}
    d_P = {P: sum(1 for y in out_nb[P] if not proj[y])
           for P in range(n) if proj[P]}
    ch = 0
    for z in range(n):
        if proj[z]:
            continue
        for y in in_nb[z]:
            if proj[y]:
                continue
            for P in in_nb[y]:
                if proj[P] and P not in in_nb[z]:
                    ch += 1
    b_noninj = sum(d for P, d in d_P.items() if not inj[P])
    return {"n": n, "proj": proj, "inj": inj, "d_y": d_y, "d_P": d_P,
            "Ch": ch, "B": b_noninj, "aA": sum(d_P.values())}


def quiver_stats(cfg):
    verts = list(cfg["vertices"])
    out_deg = {v: 0 for v in verts}
    in_deg = {v: 0 for v in verts}
    for _, s, t in cfg["arrows"]:
        out_deg[s] += 1
        in_deg[t] += 1
    return {"v": len(verts), "Q1": len(cfg["arrows"]),
            "out": out_deg, "in": in_deg}


def check_algebra(tag, cfg, mesh):
    pq, ps, err = profiles(cfg, want_sub=True)
    if pq is None:
        raise RuntimeError(f"{tag}: {err}")
    n = len(pq) - 1
    assert n == mesh["n"], (tag, n, mesh["n"])
    ms, qs = mesh_stats(mesh), quiver_stats(cfg)
    v, Q1 = qs["v"], qs["Q1"]
    rec = {"tag": tag, "n": n, "v": v, "Q1": Q1, "profile_q": pq,
           "profile_s": ps, "checks": {}, "stats": {
               "aA": ms["aA"], "Ch": ms["Ch"], "B": ms["B"],
               "d_y": sorted(ms["d_y"].values()),
               "d_P": sorted(ms["d_P"].values())}}
    c = rec["checks"]

    # sanity + the four proved extreme levels agree across sides
    assert pq[0] == pq[n] == 1 and pq[1] == v, (tag, pq)
    for k in (2, 3):
        assert pq[k] == ps[k] and pq[n - k] == ps[n - k], (tag, k)

    c["F2"] = pq[2] == comb(v, 2) + Q1
    c["FC2"] = pq[n - 2] == comb(v, 2) + ms["aA"]

    sum_out2 = sum(comb(d, 2) for d in qs["out"].values())
    sum_in2 = sum(comb(d, 2) for d in qs["in"].values())
    u3 = pq[3] - comb(v, 3) - Q1 * (v - 1) - sum_out2 - sum_in2
    rec["stats"]["U3"] = u3
    c["U3_nonneg"] = u3 >= 0

    corank3 = (comb(v, 3)
               + sum(comb(v, 2) - comb(v - d, 2) for d in ms["d_y"].values())
               + sum(comb(d, 2) for d in ms["d_P"].values())
               + ms["Ch"] - ms["B"])
    c["FC3"] = pq[n - 3] == corank3

    sum_dy2 = sum(comb(d, 2) for d in ms["d_y"].values())
    sum_dP2 = sum(comb(d, 2) for d in ms["d_P"].values())
    dagger_rhs = sum_in2 + sum_dy2 + u3 + ms["B"]
    rec["stats"]["dagger_rhs"] = dagger_rhs
    rec["stats"]["dagger_slack"] = dagger_rhs - ms["Ch"]
    c["DAGGER"] = ms["Ch"] <= dagger_rhs

    delta3 = ((Q1 - ms["aA"]) * (v - 1) + (sum_out2 - sum_dP2)
              + dagger_rhs - ms["Ch"])
    c["DELTA3"] = (pq[3] - pq[n - 3]) == delta3
    c["OUTPAIR_DOM"] = sum_dP2 <= sum_out2
    c["BH2_slack"] = Q1 - ms["aA"]

    bh_fail = [k for k in range(n // 2 + 1) if pq[k] < pq[n - k]]
    uni_fail = not all(
        pq[i] <= pq[i + 1] for i in range(pq.index(max(pq)))) or not all(
        pq[i] >= pq[i + 1] for i in range(pq.index(max(pq)), n))
    c["BH_full"] = not bh_fail
    c["U_full"] = not uni_fail
    rec["stats"]["bh_fail_levels"] = bh_fail
    return rec


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--out")]
    out_path = REPO / "data/bh-campaign/chain_inequality_v1.json"
    for i, a in enumerate(sys.argv[1:]):
        if a == "--out":
            out_path = Path(sys.argv[1:][i + 1])
            args.remove(sys.argv[1:][i + 1])
    data = json.loads(DATA.read_text())
    tags = args or list(data["mesh_data"].keys())
    print("Conventions:", CONVENTIONS)
    records, bad = [], []
    for tag in tags:
        rec = check_algebra(tag, {k: [tuple(x) if isinstance(x, list) else x
                                      for x in v] for k, v in
                                  data["algebra_configs"][tag].items()},
                            data["mesh_data"][tag])
        records.append(rec)
        # DAGGER is a finding (sharp inequality REFUTED on comm_square and
        # the two posets), not a correctness failure of this script's checks.
        flags = {k: val for k, val in rec["checks"].items()
                 if val is False and k != "DAGGER"}
        if flags:
            bad.append((tag, flags))
        if rec["checks"]["DAGGER"] is False:
            print(f"  FINDING {tag}: sharp (dagger) REFUTED, "
                  f"Ch={rec['stats']['Ch']} > rhs={rec['stats']['dagger_rhs']}")
        s = rec["stats"]
        print(f"{tag:14s} n={rec['n']:3d} v={rec['v']} |Q1|={rec['Q1']} "
              f"a(A)={s['aA']} Ch={s['Ch']} U3={s['U3']} B={s['B']} "
              f"dagger: {s['Ch']} <= {s['dagger_rhs']} "
              f"(slack {s['dagger_slack']}) "
              f"BH2slack={rec['checks']['BH2_slack']} "
              + ("FAIL " + str(flags) if flags else
                 ("ok/dagger-REFUTED" if rec["checks"]["DAGGER"] is False
                  else "ALL-OK")))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(
        {"name": "chain_inequality_v1", "conventions": CONVENTIONS,
         "script": "experiments/bh-campaign/chain_inequality_check.py",
         "source_data": str(DATA.relative_to(REPO)), "records": records},
        indent=1))
    print(f"\nwrote {out_path}")
    if bad:
        print("FAILURES:", bad)
        sys.exit(1)
    print(f"ALL CHECKS PASS on {len(records)} algebras")


if __name__ == "__main__":
    main()
