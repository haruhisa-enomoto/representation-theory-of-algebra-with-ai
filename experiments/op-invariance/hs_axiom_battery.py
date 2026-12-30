"""HS-axiom battery: the (H-simple) separation of all known asymmetric
translation quivers (promoted from scratch 2026-07-13, phase 2).

(H-simple): every projective P has a vertex w_P with Hom-column
delta_{P',P} over projectives; dual for injectives.  Columns are computed
by Iyama's radical-layer ladder ([I3;7.2], via Theorem L's machinery,
subcat-free reimplementation in ladder_profile_translation_quivers.
mesh_hom_dims); for real rep-finite artin algebras columns = dimension
vectors and w_P = the simple top of P, so real AR quivers satisfy the
axiom over any field.

RESULT (data: ladder_profile_translation_quivers_hs_seed{606,707}.json;
note 2026-07-13-0910-claude-tqop-hs-reduction.md): (H-simple)+dual
excludes ALL 90 committed asymmetric specimens (including the certified
connected middle-only bridged quiver and the additive-witness specimen)
and accepts all 5 real controls; 1,595 HS-satisfying random quivers are
ALL symmetric.  Conjecture TQ-OP(HS) implies OP.

Given an implementation hammock_ok(tq) -> (bool, info) of the hammock/
Igusa-Todorov realizability axioms for marked translation quivers, this
harness answers the decisive question of the phase:

  Do the hammock axioms exclude EVERY committed asymmetric specimen
  (the 89+ sweep specimens, the certified bridged middle-only quiver, the
  case-10 additive-witness specimen), while ACCEPTING all real AR-quiver
  controls?

If yes: Conjecture TQ-OP(H) ("hammock axioms imply ladder-profile
reversal-invariance") survives its adversarial battery, and the rank-1
symmetry proof from hammock axioms becomes the next theorem target.
If no (some asymmetric specimen satisfies the axioms): OP's realizability
input exceeds even the hammock layer — report the surviving specimen.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))

from ladder_profile_translation_quivers import real_ar_tq, CONTROLS  # noqa: E402


def load_specimens():
    specs = []
    for seed in ("101", "202", "303", "404", "505"):
        p = REPO_ROOT / "data" / "op-invariance" / f"ladder_profile_translation_quivers_ax_seed{seed}.json"
        if not p.exists():
            continue
        d = json.loads(p.read_text())
        for m in d["mismatches"]:
            specs.append((f"s{seed}t{m['trial']}",
                          {"n": m["tq"]["n"],
                           "arrows": [tuple(a) for a in m["tq"]["arrows"]],
                           "tau": {int(k): v for k, v in m["tq"]["tau"].items()}}))
    cert = json.loads((REPO_ROOT / "data" / "op-invariance" /
                       "bdbc_connected_middleonly_v1.json").read_text())
    specs.append(("bdbc_bridged",
                  {"n": cert["tq"]["n"],
                   "arrows": [tuple(a) for a in cert["tq"]["arrows"]],
                   "tau": {int(k): v for k, v in cert["tq"]["tau"].items()}}))
    return specs


def run(hammock_ok):
    specs = load_specimens()
    excluded = accepted = 0
    survivors = []
    for name, tq in specs:
        ok, info = hammock_ok(tq)
        if ok:
            accepted += 1
            survivors.append((name, info))
        else:
            excluded += 1
    print(f"asymmetric specimens: {len(specs)}; hammock-excluded {excluded}, "
          f"SURVIVORS {accepted}")
    for name, info in survivors[:10]:
        print("  survivor:", name, info)

    # controls: real AR quivers must be accepted
    for name, cfg in CONTROLS.items():
        tq = real_ar_tq(cfg)
        ok, info = hammock_ok(tq)
        print(f"control {name}: {'ACCEPTED' if ok else 'REJECTED (BUG)'} {info}")


def default_hs(tq):
    from ladder_profile_translation_quivers import h_simple_ok
    return h_simple_ok(tq), ""


if __name__ == "__main__":
    run(default_hs)
