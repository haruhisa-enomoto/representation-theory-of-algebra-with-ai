"""Probing battery v2: pin the S1 constant (2(l-1) vs l at l = 3), stress
PP-law at r_u = 4, add S2 data at longer uniserials, more v <= 2 points.

Uses subcat.armesh (promoted mesh machinery). Configs:
  diamond3        poset 0 < 1,2,3 < 4  -> rad P_0 nonlocal with 3-simple
                  top (if rep-finite): distinguishes S1 = 2(l-1) [pred 4]
                  from S1 = l [pred 3] internal chains at (P_0, rad P_0)
  d5_sink         four arms into a sink: r_u = 4; PP-law predicts
                  pp = dyp + inp = C(4,2)+C(4,2) = 12
  comm_square_tail  comm square + tail 4->5: second nonlocal-u shape
  nak3c5          cyclic Nakayama, 3 vertices, rad^5 = 0: longer uniserials
  v2_bislack3     v = 2 slack variant with b^3 = 0

Run from repo root:
    uv run python experiments/bh-campaign/extended_mesh_battery_v2.py
Writes data/bh-campaign/extended_mesh_battery_v2.json; summary in
results/bh-campaign/extended_mesh_battery_v2.md.
"""
from __future__ import annotations

import json
import sys
from math import comb
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "lib" / "python"))

from subcat.armesh import extract_mesh, chain_strata  # noqa: E402
from subcat.nonsb_op_test import profiles  # noqa: E402

BATTERY = {
    "diamond3": {"vertices": ["0", "1", "2", "3", "4"],
                 "arrows": [["a", "0", "1"], ["b", "0", "2"], ["c", "0", "3"],
                            ["d", "1", "4"], ["e", "2", "4"], ["f", "3", "4"]],
                 "mono": [],
                 "bi": [[["a", "d"], ["b", "e"]], [["b", "e"], ["c", "f"]]]},
    "d5_sink": {"vertices": ["0", "1", "2", "3", "4"],
                "arrows": [["a", "1", "0"], ["b", "2", "0"], ["c", "3", "0"],
                           ["d", "4", "0"]],
                "mono": [], "bi": []},
    "comm_square_tail": {"vertices": ["1", "2", "3", "4", "5"],
                         "arrows": [["a", "1", "2"], ["b", "1", "3"],
                                    ["c", "2", "4"], ["d", "3", "4"],
                                    ["e", "4", "5"]],
                         "mono": [],
                         "bi": [[["a", "c"], ["b", "d"]]]},
    "nak3c5": {"vertices": ["1", "2", "3"],
               "arrows": [["a", "1", "2"], ["b", "2", "3"], ["c", "3", "1"]],
               "mono": [["a", "b", "c", "a", "b"], ["b", "c", "a", "b", "c"],
                        ["c", "a", "b", "c", "a"]], "bi": []},
    "v2_bislack3": {"vertices": ["1", "2"],
                    "arrows": [["x", "1", "1"], ["a", "1", "2"],
                               ["b", "2", "2"]],
                    "mono": [["x", "x"], ["b", "b", "b"]],
                    "bi": [[["x", "a"], ["a", "b"]]]},
}


def analyze(tag, cfg):
    mesh = extract_mesh(cfg)
    if mesh is None:
        print(f"{tag:16s} CAPPED (rep-infinite) -- dropped")
        return None
    pq, ps, err = profiles(cfg, want_sub=True)
    if pq is None:
        print(f"{tag:16s} profile fail: {err}")
        return None
    n = mesh["n"]
    assert len(pq) - 1 == n
    s = chain_strata(mesh)
    lens, proj = mesh["lens"], mesh["proj"]
    out_deg, in_deg = {}, {}
    for _, a, t in cfg["arrows"]:
        out_deg[a] = out_deg.get(a, 0) + 1
        in_deg[t] = in_deg.get(t, 0) + 1
    v_, Q1 = len(cfg["vertices"]), len(cfg["arrows"])
    aA = sum(s["d_P"].values())
    B = sum(d for P, d in s["d_P"].items() if not mesh["inj"][P])
    dyp = sum(comb(d, 2) for d in s["d_y"].values())
    inp = sum(comb(d, 2) for d in in_deg.values())
    sum_out2 = sum(comb(d, 2) for d in out_deg.values())
    u3 = pq[3] - comb(v_, 3) - Q1 * (v_ - 1) - sum_out2 - inp
    pp, ie, im = len(s["pp"]), len(s["int_epi"]), len(s["int_mono"])
    d3 = pq[3] - pq[n - 3] if n >= 6 else None
    # per-(P,u) internal chain counts with u's top length
    per_pu = {}
    for key in ("int_epi", "int_mono"):
        for (P, u, m) in s[key]:
            per_pu.setdefault((P, u), []).append(m)
    checks = {"F2": pq[2] == comb(v_, 2) + Q1,
              "FC2": pq[n - 2] == comb(v_, 2) + aA,
              "PP": pp <= dyp + inp,
              "BH_full": all(pq[k] >= pq[n - k] for k in range(n // 2 + 1))}
    flags = [k for k, ok in checks.items() if not ok]
    print(f"{tag:16s} n={n:3d} v={v_} Q1={Q1} aA={aA} | B={B} pp={pp} "
          f"ie={ie} im={im} | dyp={dyp} inp={inp} U3={u3} slk={Q1-aA} "
          f"D3={d3} | {'OK' if not flags else 'VIOLATED:'+str(flags)}")
    for (P, u), ms in sorted(per_pu.items()):
        print(f"    (P={P}, u={u}, len_u={lens[u]}): {len(ms)} internal "
              f"chain(s) -> m={ms}")
    return {"n": n, "v": v_, "Q1": Q1, "aA": aA, "profile_q": pq,
            "B": B, "pp": pp, "int_epi": ie, "int_mono": im,
            "dyp": dyp, "inp": inp, "U3": u3, "delta3": d3,
            "checks": checks,
            "per_pu_internal": {f"{P},{u}": ms
                                for (P, u), ms in per_pu.items()},
            "mesh": {k: (vv if not isinstance(vv, dict) else
                         {str(a): b for a, b in vv.items()})
                     for k, vv in mesh.items()},
            "strata": {k: [list(t) for t in s[k]]
                       for k in ("bad", "pp", "int_epi", "int_mono")}}


if __name__ == "__main__":
    records = {}
    for tag, cfg in BATTERY.items():
        try:
            rec = analyze(tag, cfg)
            if rec is not None:
                records[tag] = rec
        except Exception as e:  # noqa: BLE001
            print(f"{tag:16s} ERROR {e}")
    out = REPO / "data/bh-campaign/extended_mesh_battery_v2.json"
    out.write_text(json.dumps(
        {"name": "extended_mesh_battery_v2",
         "script": "experiments/bh-campaign/extended_mesh_battery_v2.py",
         "conventions": "as in results/bh-campaign/chain_inequality_v1.md; "
                        "strata via subcat.armesh",
         "configs": BATTERY, "records": records}, indent=1))
    print("wrote", out)
