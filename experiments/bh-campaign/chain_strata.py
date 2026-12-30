"""Stratify the chord-free chain count Ch = B + Ch_pp + Ch_int per battery
algebra, via the chain-transport bijection (P, u, m), and compare each
stratum against its budget slots.

Transport bijection (proved,
threads/bh-campaign/notes/2026-07-12-2000-claude-chain-transport-bijection.md):
chord-free chains (P; y->z) <-> triples (P, u, m), u a noninjective summand
of rad P, AR-arrow u->m, m noninjective, m not a summand of rad P.
Strata:  bad (m = P)  |  pp (m projective != P)  |  int (m nonprojective).

Budgets: dyp = Sum_y C(d_y,2) (unused type-(b) orientation slots),
inp = Sum_x C(in_x,2) (two-peak in-pairs), U3 (uniserial length-3 modules,
from the stored run), slack = (|Q1|-a(A))(v-1), outsur =
Sum C(out_x,2) - Sum C(d(P),2).

Inputs (no GAP needed): data/op-invariance/ladder_law_full_verification_v1.json
(mesh + configs) and data/bh-campaign/chain_inequality_v1.json (profiles,
U3, a(A) from the recorded chain_inequality_v1 run).

Run from repo root:

    uv run python experiments/bh-campaign/chain_strata.py [verbose tags...]

Writes data/bh-campaign/chain_strata_v1.json; summary in
results/bh-campaign/chain_strata_v1.md.
"""
import json
import sys
from math import comb
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
battery = json.loads(
    (REPO / "data/op-invariance/ladder_law_full_verification_v1.json").read_text())
run = json.loads(
    (REPO / "data/bh-campaign/chain_inequality_v1.json").read_text())
profiles = {r["tag"]: r for r in run["records"]}

CONVENTIONS = (
    "Conventions as in results/bh-campaign/chain_inequality_v1.md; strata "
    "via the transport bijection; mesh indices 0-based QPA knitting order."
)

verbose = set(sys.argv[1:])
out = {"name": "chain_strata_v1", "conventions": CONVENTIONS,
       "script": "experiments/bh-campaign/chain_strata.py", "records": []}

print(CONVENTIONS)
print(f"{'tag':14s} {'Ch':>3s} {'B':>3s} {'pp':>3s} {'int':>3s} | "
      f"{'dyp':>3s} {'inp':>3s} {'U3':>3s} {'sl(v-1)':>7s} {'outsur':>6s} | note")
for tag, mesh in battery["mesh_data"].items():
    n = mesh["n"]
    proj = {v: mesh["proj"][str(v)] for v in range(n)}
    inj = {v: mesh["inj"][str(v)] for v in range(n)}
    in_nb = {v: set(mesh["radp"][str(v)]) if proj[v] else set(mesh["mid"][str(v)])
             for v in range(n)}
    out_nb = {v: set() for v in range(n)}
    for y, us in in_nb.items():
        for u in us:
            out_nb[u].add(y)
    rec = profiles[tag]
    v_, Q1 = rec["v"], rec["Q1"]
    cfg = battery["algebra_configs"][tag]
    out_deg, in_deg = {}, {}
    for _, s, t in cfg["arrows"]:
        out_deg[s] = out_deg.get(s, 0) + 1
        in_deg[t] = in_deg.get(t, 0) + 1
    aA, u3 = rec["stats"]["aA"], rec["stats"]["U3"]

    strata = {"bad": [], "pp": [], "int": []}
    for P in range(n):
        if not proj[P]:
            continue
        for u in in_nb[P]:
            if inj[u]:
                continue
            for m in out_nb[u]:
                if inj[m] or (m in in_nb[P]):
                    continue
                key = "bad" if m == P else ("pp" if proj[m] else "int")
                strata[key].append((P, u, m))
    bad, pp, internal = (len(strata[k]) for k in ("bad", "pp", "int"))
    dyp = sum(comb(sum(1 for q in in_nb[y] if proj[q]), 2)
              for y in range(n) if not proj[y])
    inp = sum(comb(d, 2) for d in in_deg.values())
    slack = (Q1 - aA) * (v_ - 1)
    outsur = (sum(comb(d, 2) for d in out_deg.values())
              - sum(comb(sum(1 for y in out_nb[P] if not proj[y]), 2)
                    for P in range(n) if proj[P]))
    note = ""
    if pp + internal != dyp + inp + u3:
        note = f"nontight: pp+int-(dyp+inp+U3) = {pp+internal-dyp-inp-u3}"
    print(f"{tag:14s} {bad+pp+internal:3d} {bad:3d} {pp:3d} {internal:3d} | "
          f"{dyp:3d} {inp:3d} {u3:3d} {slack:7d} {outsur:6d} | {note}")
    if tag in verbose:
        for k in ("bad", "pp", "int"):
            for t in strata[k]:
                print("   ", k, t)
    out["records"].append(
        {"tag": tag, "bad": bad, "pp": pp, "int": internal, "dyp": dyp,
         "inp": inp, "U3": u3, "slack": slack, "outsur": outsur,
         "triples": {k: [list(t) for t in ts] for k, ts in strata.items()},
         "pp_law_ok": pp <= dyp + inp,
         "int_law_ok": internal <= u3 + 2 * (Q1 - aA)})

path = REPO / "data/bh-campaign/chain_strata_v1.json"
path.write_text(json.dumps(out, indent=1))
print("wrote", path)
print("PP-law (pp <= dyp+inp):",
      all(r["pp_law_ok"] for r in out["records"]))
print("INT-law (int <= U3+2*(Q1-aA)):",
      all(r["int_law_ok"] for r in out["records"]))
