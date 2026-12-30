"""Extended mesh battery for Conjecture INT / PP-law / epi-mono dichotomy.

For each new algebra config: extract AR mesh (+ module lengths) via the
QPA pipeline, compute the profile, and produce the full chain-strata +
budget table, classifying internal chains as epi (len u > len m) or mono.

Predictions under test:
  PP-law   Ch_pp <= dyp + inp             (proved; d4_sink stresses r_u=3)
  INT-law  Ch_int <= U3 + 2(|Q1|-a(A))
  DICHOT   epi internal chains <= U3; mono internal chains only with slack
"""
from __future__ import annotations

import sys
from math import comb
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "lib" / "python"))

from subcat.nonsb_op_test import gap_program, profiles  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402

BATTERY = {
    "a4_branch": {"vertices": ["1", "2", "3", "4"],
                  "arrows": [["a", "1", "2"], ["b", "1", "3"], ["c", "3", "4"]],
                  "mono": [], "bi": []},
    "d4_sink": {"vertices": ["0", "1", "2", "3"],
                "arrows": [["a", "1", "0"], ["b", "2", "0"], ["c", "3", "0"]],
                "mono": [], "bi": []},
    "a5_line": {"vertices": ["1", "2", "3", "4", "5"],
                "arrows": [["a", "1", "2"], ["b", "2", "3"], ["c", "3", "4"],
                           ["d", "4", "5"]],
                "mono": [], "bi": []},
    "nak3c4": {"vertices": ["1", "2", "3"],
               "arrows": [["a", "1", "2"], ["b", "2", "3"], ["c", "3", "1"]],
               "mono": [["a", "b", "c", "a"], ["b", "c", "a", "b"],
                        ["c", "a", "b", "c"]], "bi": []},
    "nak2c4": {"vertices": ["1", "2"],
               "arrows": [["a", "1", "2"], ["b", "2", "1"]],
               "mono": [["a", "b", "a", "b"], ["b", "a", "b", "a"]], "bi": []},
    "v2_bislack": {"vertices": ["1", "2"],
                   "arrows": [["x", "1", "1"], ["a", "1", "2"], ["b", "2", "2"]],
                   "mono": [["x", "x"], ["b", "b"]],
                   "bi": [[["x", "a"], ["a", "b"]]]},
}


def mesh_gap_program(cfg):
    base = gap_program(cfg)
    extra = "\n".join([
        "for m in [1..n] do",
        '  Print("LEN ", m, " ", Dimension(mods[m]), "\\n");',
        '  Print("PROJ ", m, " ", IsProjectiveModule(mods[m]), "\\n");',
        '  Print("INJ ", m, " ", IsInjectiveModule(mods[m]), "\\n");',
        "  if not IsProjectiveModule(mods[m]) then",
        "    ass := AlmostSplitSequence(mods[m]);",
        "    src := Source(ass[1]);",
        "    for t in [1..n] do",
        "      if DimensionVector(mods[t]) = DimensionVector(src)",
        "         and IsomorphicModules(mods[t], src) then",
        '        Print("TAU ", m, " ", t, "\\n"); break;',
        "      fi;",
        "    od;",
        '    Print("MID ", m);',
        "    for N in DecomposeModule(Range(ass[1])) do",
        "      for t in [1..n] do",
        "        if DimensionVector(mods[t]) = DimensionVector(N)",
        "           and IsomorphicModules(mods[t], N) then",
        '          Print(" ", t); break;',
        "        fi;",
        "      od;",
        "    od;",
        '    Print("\\n");',
        "  else",
        "    rr := RadicalOfModule(mods[m]);",
        '    Print("RADP ", m);',
        "    if Dimension(rr) > 0 then",
        "      for N in DecomposeModule(rr) do",
        "        for t in [1..n] do",
        "          if DimensionVector(mods[t]) = DimensionVector(N)",
        "             and IsomorphicModules(mods[t], N) then",
        '            Print(" ", t); break;',
        "          fi;",
        "        od;",
        "      od;",
        "    fi;",
        '    Print("\\n");',
        "  fi;",
        "od;",
    ])
    return base.replace("\nQUIT;", "\n" + extra + "\nQUIT;")


def extract_mesh(cfg, timeout=400):
    status, out = run_gap_program(mesh_gap_program(cfg), timeout)
    out = out.replace("\\\n", "")
    if "CAPPED" in out:
        return None
    if "NMOD" not in out:
        raise RuntimeError(f"GAP fail: {status} {out[-300:]}")
    n = None
    lens, proj, inj, tau, mid, radp = {}, {}, {}, {}, {}, {}
    for line in out.splitlines():
        p = line.split()
        if not p:
            continue
        if p[0] == "NMOD":
            n = int(p[1])
        elif p[0] == "LEN":
            lens[int(p[1]) - 1] = int(p[2])
        elif p[0] == "PROJ":
            proj[int(p[1]) - 1] = p[2] == "true"
        elif p[0] == "INJ":
            inj[int(p[1]) - 1] = p[2] == "true"
        elif p[0] == "TAU":
            tau[int(p[1]) - 1] = int(p[2]) - 1
        elif p[0] == "MID":
            mid[int(p[1]) - 1] = [int(x) - 1 for x in p[2:]]
        elif p[0] == "RADP":
            radp[int(p[1]) - 1] = [int(x) - 1 for x in p[2:]]
    assert n is not None and len(lens) == n
    return {"n": n, "lens": lens, "proj": proj, "inj": inj, "tau": tau,
            "mid": mid, "radp": radp}


def analyze(tag, cfg):
    mesh = extract_mesh(cfg)
    if mesh is None:
        print(f"{tag:12s} CAPPED (rep-infinite?) -- dropped")
        return None
    pq, ps, err = profiles(cfg, want_sub=True)
    if pq is None:
        print(f"{tag:12s} profile fail: {err}")
        return
    n = mesh["n"]
    assert len(pq) - 1 == n
    proj, inj, lens = mesh["proj"], mesh["inj"], mesh["lens"]
    in_nb = {v: set(mesh["radp"][v]) if proj[v] else set(mesh["mid"][v])
             for v in range(n)}
    out_nb = {v: set() for v in range(n)}
    for y, us in in_nb.items():
        for u in us:
            out_nb[u].add(y)
    out_deg, in_deg = {}, {}
    for _, s, t in cfg["arrows"]:
        out_deg[s] = out_deg.get(s, 0) + 1
        in_deg[t] = in_deg.get(t, 0) + 1
    v_, Q1 = len(cfg["vertices"]), len(cfg["arrows"])

    strata = {"bad": [], "pp": [], "int_epi": [], "int_mono": []}
    for P in range(n):
        if not proj[P]:
            continue
        for u in in_nb[P]:
            if inj[u]:
                continue
            for m in out_nb[u]:
                if inj[m] or (m in in_nb[P]):
                    continue
                if m == P:
                    strata["bad"].append((P, u, m))
                elif proj[m]:
                    strata["pp"].append((P, u, m))
                elif lens[u] > lens[m]:
                    strata["int_epi"].append((P, u, m))
                else:
                    strata["int_mono"].append((P, u, m))
    d_P = {P: sum(1 for y in out_nb[P] if not proj[y])
           for P in range(n) if proj[P]}
    aA = sum(d_P.values())
    B = sum(d for P, d in d_P.items() if not inj[P])
    assert B == len(strata["bad"]), (tag, B, len(strata["bad"]))
    dyp = sum(comb(sum(1 for q in in_nb[y] if proj[q]), 2)
              for y in range(n) if not proj[y])
    inp = sum(comb(d, 2) for d in in_deg.values())
    sum_out2 = sum(comb(d, 2) for d in out_deg.values())
    sum_in2 = inp
    u3 = pq[3] - comb(v_, 3) - Q1 * (v_ - 1) - sum_out2 - sum_in2
    pp, ie, im = len(strata["pp"]), len(strata["int_epi"]), len(strata["int_mono"])
    d3 = pq[3] - pq[n - 3] if n >= 6 else None
    checks = {
        "F2": pq[2] == comb(v_, 2) + Q1,
        "FC2": pq[n - 2] == comb(v_, 2) + aA,
        "PP": pp <= dyp + inp,
        "INT": ie + im <= u3 + 2 * (Q1 - aA),
        "DICHOT_epi": ie <= u3,
        "DICHOT_mono": im <= 2 * (Q1 - aA),
        "BH_full": all(pq[k] >= pq[n - k] for k in range(n // 2 + 1)),
    }
    flags = [k for k, ok in checks.items() if not ok]
    print(f"{tag:12s} n={n:3d} v={v_} Q1={Q1} aA={aA} | B={B} pp={pp} "
          f"ie={ie} im={im} | dyp={dyp} inp={inp} U3={u3} "
          f"slk={Q1-aA} D3={d3} | {'OK' if not flags else 'VIOLATED:'+str(flags)}")
    for k in ("pp", "int_epi", "int_mono"):
        for t in strata[k]:
            print(f"    {k}: P={t[0]} u={t[1]}(len{lens[t[1]]}) "
                  f"m={t[2]}(len{lens[t[2]]})")
    return {"n": n, "v": v_, "Q1": Q1, "aA": aA, "profile_q": pq,
            "profile_s": ps, "B": B, "pp": pp, "int_epi": ie,
            "int_mono": im, "dyp": dyp, "inp": inp, "U3": u3,
            "delta3": d3, "checks": checks,
            "mesh": {k2: (v2 if not isinstance(v2, dict) else
                          {str(a): b for a, b in v2.items()})
                     for k2, v2 in mesh.items()},
            "strata": {k2: [list(t) for t in ts]
                       for k2, ts in strata.items()}}


if __name__ == "__main__":
    import json
    records = {}
    for tag, cfg in BATTERY.items():
        try:
            rec = analyze(tag, cfg)
            if rec is not None:
                records[tag] = rec
        except Exception as e:  # noqa: BLE001
            print(f"{tag:12s} ERROR {e}")
    out = REPO / "data/bh-campaign/extended_mesh_battery_v1.json"
    out.write_text(json.dumps(
        {"name": "extended_mesh_battery_v1",
         "script": "experiments/bh-campaign/extended_mesh_battery.py",
         "conventions": "as in results/bh-campaign/chain_inequality_v1.md; "
                        "mesh 0-based knitting order; int chains split "
                        "epi/mono by module length",
         "configs": BATTERY, "records": records}, indent=1))
    print("wrote", out)
