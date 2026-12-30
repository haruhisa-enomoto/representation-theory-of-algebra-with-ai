#!/usr/bin/env python3
"""P-33: receiver census and the Fac-form of GSC on Gorenstein id-2 anchors.

Claim 25(3): at id(_A A) = 2, id(A_A) = 2 iff Ext^1(Z_1, M) = 0 for
every M in DA-perp = {M : Ext^{1,2}(DA, M) = 0}. With
E = E(A_A) and iota : A -> E, define delta_M as
dim coker(Hom(E, M) -> M, h -> h(iota(1))). This equals
dim Ext^1(Z_1, M) only when Ext^1(E, M)=0, in particular on DA-perp.
For arbitrary M, the difference is dim Ext^1(E, M). The valid trace identity is:
delta_M = 0 iff M is a quotient of an injective module, i.e.
M in Fac(add DA). So a receiver is an indecomposable non-injective
M in DA-perp outside Fac(DA), and GSC at n = 2 reads:
DA-perp subseteq Fac(DA) (dually: perp-A subseteq Sub(A) on the left).

This census enumerates ALL indecomposables of length <= BOUND on
four anchors (the two fake-lock LL domdim-0 anchors of claim 40,
one LT domdim-0 control, one LL domdim-2 control) and for each M
records: dimension vector, injectivity, dim Ext^1(DA, M),
dim Ext^2(DA, M), delta_M, and dim tr_DA(M) (Fac-membership).
Verified per module: delta_M = 0 iff tr_DA(M) = M (evaluation and trace),
and no receivers exist (the anchors are certified Gorenstein).

Engine: qpa rust port. Scope is exact: all indecomposables up to
isomorphism of length <= BOUND per anchor (the anchors are
representation-infinite, so this is a bounded closed stratum).

Input: data/gorenstein-symmetry-proof/defect-annihilator-reachability-id2-gf2-loewy4.json
Output: data/gorenstein-symmetry-proof/receiver-census-id2-gf2-loewy4.json
"""

from __future__ import annotations

import importlib.util
import json
import sys
import time
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location(
    "p32defect",
    ROOT / "experiments/gorenstein-symmetry-proof/compute-defect-annihilator-and-reachability-id2-anchors.py",
)
p32 = importlib.util.module_from_spec(_spec)
sys.modules["p32defect"] = p32
_spec.loader.exec_module(p32)

BOUND = 6
IN_FILE = ROOT / "data/gorenstein-symmetry-proof/defect-annihilator-reachability-id2-gf2-loewy4.json"
OUT_FILE = ROOT / "data/gorenstein-symmetry-proof/receiver-census-id2-gf2-loewy4.json"


def rank_of(bitvecs):
    table = {}
    for v in bitvecs:
        p32.echelon_insert(table, v)
    return len(table)


def coeff_bits(element, dim):
    c = element.basis_coefficients
    c = c() if callable(c) else c
    vec = [p32.as_int(x) & 1 for x in c]
    assert len(vec) == dim
    return int("".join(map(str, vec)), 2) if vec else 0


def census(row):
    A = p32.rebuild_algebra(p32.QUIVERS[row["class"]], row["key"])
    QA = qpa.QuiverAlgebra.from_quotient_algebra(A)

    injs = A.indecomposable_injectives()
    DA = qpa.MatrixModule.direct_sum(injs)
    res = DA.projective_resolution()
    P0, P1, P2 = res.object(0), res.object(1), res.object(2)
    assert res.object(3).dimension == 0
    d1_rows, _ = p32.bitrows(res.differential(1))
    d2_rows, _ = p32.bitrows(res.differential(2))

    projs = A.indecomposable_projectives()
    reg = qpa.MatrixModule.direct_sum(projs)
    iota = reg.injective_envelope()
    E = iota.range
    one_elt = None
    for P, inc in zip(projs, reg.direct_sum_inclusions()):
        img = inc.image(P.minimal_generating_set()[0])
        one_elt = img if one_elt is None else one_elt + img
    iota_one = iota.image(one_elt)

    def analyse_module(M):
        dim = M.dimension
        hom_p0 = P0.hom_basis_to(M) or []
        hom_p1 = P1.hom_basis_to(M) or []
        hom_p2 = P2.hom_basis_to(M) or []
        im_d1 = rank_of([
            p32.rows_to_bits(p32.bit_matmul(d1_rows, p32.bitrows(h)[0]), dim)
            for h in hom_p0
        ])
        im_d2 = rank_of([
            p32.rows_to_bits(p32.bit_matmul(d2_rows, p32.bitrows(h)[0]), dim)
            for h in hom_p1
        ])
        ext1 = (len(hom_p1) - im_d2) - im_d1
        ext2 = len(hom_p2) - im_d2
        assert ext1 >= 0 and ext2 >= 0
        vals = [
            coeff_bits(h.image(iota_one), dim) for h in E.hom_basis_to(M) or []
        ]
        delta = dim - rank_of(vals)
        # trace of DA in M: span of all images of homs DA -> M
        rows_all = []
        for h in DA.hom_basis_to(M) or []:
            rows_all.extend(p32.bitrows(h)[0])
        trace_dim = rank_of(rows_all)
        in_fac = trace_dim == dim
        assert (delta == 0) == in_fac, "Lemma II15 violated"
        return {
            "dimv": M.dimension_vector,
            "injective": M.is_injective,
            "ext1_DA": ext1,
            "ext2_DA": ext2,
            "delta": delta,
            "trace_dim": trace_dim,
            "dim": dim,
        }

    mods = QA.all_indec_modules_of_length_at_most(BOUND)
    entries = [analyse_module(M) for M in mods]
    perp = [e for e in entries if e["ext1_DA"] == 0 and e["ext2_DA"] == 0]
    perp_noninj = [e for e in perp if not e["injective"]]
    receivers = [e for e in perp_noninj if e["delta"] > 0]
    assert not receivers, "receiver found on a Gorenstein anchor"
    return {
        "class": row["class"],
        "key": row["key"],
        "R_equals_DA": row["R_equals_DA"],
        "domdim0": row["domdim0"],
        "bound": BOUND,
        "n_indecomposables": len(entries),
        "n_in_DA_perp": len(perp),
        "n_in_DA_perp_noninjective": len(perp_noninj),
        "n_receivers": 0,
        "n_delta_positive": sum(1 for e in entries if e["delta"] > 0),
        "perp_noninjective": perp_noninj,
        "modules": entries,
    }


def main() -> None:
    data = json.loads(IN_FILE.read_text())
    fake_lock = [r for r in data["results"] if not r["R_equals_DA"]]
    lt_control = [r for r in data["results"] if r["class"] == "LT"][:1]
    dd_control = [r for r in data["results"] if not r["domdim0"]][:1]
    targets = fake_lock + lt_control + dd_control
    results = []
    t0 = time.time()
    for row in targets:
        t1 = time.time()
        out = census(row)
        out["seconds"] = round(time.time() - t1, 2)
        results.append(out)
        print(
            f"{out['class']} R=DA:{out['R_equals_DA']} domdim0:{out['domdim0']} "
            f"indecs={out['n_indecomposables']} perp={out['n_in_DA_perp']} "
            f"perp-noninj={out['n_in_DA_perp_noninjective']} receivers=0 "
            f"delta>0: {out['n_delta_positive']} ({out['seconds']}s)",
            flush=True,
        )
    payload = {
        "schema": "receiver-census-id2-v1",
        "engine": {
            "name": "qpa rust port (python binding)",
            "port_git_commit": getattr(qpa, "PORT_GIT_COMMIT", "unknown"),
        },
        "field": "GF(2)",
        "scope": (
            f"all indecomposables of length <= {BOUND} on 4 anchors: "
            "the 2 fake-lock LL domdim-0 anchors (claim 40), 1 LT domdim-0 "
            "control, 1 LL domdim-2 control"
        ),
        "results": results,
        "total_seconds": round(time.time() - t0, 2),
    }
    OUT_FILE.write_text(json.dumps(payload, indent=1))
    print("wrote", OUT_FILE)


if __name__ == "__main__":
    main()
