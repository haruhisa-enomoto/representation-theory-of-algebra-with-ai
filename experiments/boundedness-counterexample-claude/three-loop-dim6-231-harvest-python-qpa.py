"""Post-filter for the dim-6 (2,3,1) stratum.

Every ALL-DEGREE hit (ext^1..4 = 0) should be a copy of D(Lambda):
on hosts with soc Lambda = J^2 (no joint right-kernel vector),
D(Lambda) has Loewy vector (2,3,1), lies in the stratum, and its
ideal orbit has size #surj(P^2, DL)/#Aut(DL) = 6*16^2/32 = 48.
Verification: (a) per class, hit count == 48 and no joint kernel;
(b) on sample classes + every flagged class, re-enumerate the
stratum, rebuild each [0,0,0,0] module and run is_injective.  A
non-injective hit is a genuine all-degree candidate: deep-profile
(ext^5..8 and Ext^i(M, Lambda)) and ALARM."""
import importlib.util
import json
import sys
import time
from pathlib import Path

import qpa

_here = Path(__file__).parent
_spec = importlib.util.spec_from_file_location(
    "hunt", _here / "three-loop-subspace-local-hunt-python-qpa.py")
_hunt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_hunt)
_spec6 = importlib.util.spec_from_file_location(
    "d6", _here / "three-loop-dim6-231-stratum-python-qpa.py")
_d6 = importlib.util.module_from_spec(_spec6)
_spec6.loader.exec_module(_d6)

prop = _d6.prop


def class_hit_modules(idx):
    """Re-enumerate class idx; yield (kvecs, module, profile) for
    every ext^1..4 = 0 hit."""
    forms = _d6.forms_of(_d6.classes[idx][0])
    field, alg = _hunt.build_host(forms)
    QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    fm = [[[(f >> (8 - 3*i - j)) & 1 for j in range(3)]
           for i in range(3)] for f in forms]
    n = 12
    wpos = [4, 5, 10, 11]
    vpos = [1, 2, 3, 7, 8, 9]
    wvecs = [[1 if i == p else 0 for i in range(n)] for p in wpos]
    for wtrip in _d6.subspaces_3_of(wvecs):
        w3c = [[v[p] for p in wpos] for v in wtrip]
        lam = _hunt.kernel_basis_gf2([r[:] for r in w3c], 4)[0]
        th_rows = []
        for g in range(3):
            th_rows.append(
                [(fm[0][i][g] & lam[2*c]) ^ (fm[1][i][g] & lam[2*c+1])
                 for c in range(2) for i in range(3)])
        kerth = _hunt.kernel_basis_gf2([r[:] for r in th_rows], 6)
        wc = next(w for w in wvecs
                  if sum(w[p] & lam[k]
                         for k, p in enumerate(wpos)) & 1)
        for u3 in _d6.subspaces_3_of(kerth):
            for phibits in range(8):
                kvecs = [v[:] for v in wtrip]
                for ui, uvec in enumerate(u3):
                    vec = [0] * n
                    for k, p in enumerate(vpos):
                        vec[p] = uvec[k]
                    if (phibits >> ui) & 1:
                        vec = [a ^ c for a, c in zip(vec, wc)]
                    kvecs.append(vec)
                m = _d6.quotient_of_free(QA, field, fm, 2, 2, kvecs)
                if int(m.ext1(m).dimension):
                    continue
                prof = _d6.ext_profile(m)
                if all(p == 0 for p in prof):
                    yield kvecs, m, prof, QA, field, alg


def main():
    started = time.perf_counter()
    data = json.loads(Path(
        "data/boundedness-counterexample-claude/"
        "three-loop-dim6-231-stratum.json").read_text())
    hits = {}
    for p in data["profiles"]:
        if all(x == 0 for x in p["ext"]):
            hits.setdefault(p["class"], []).append(p)
    total_hits = sum(len(v) for v in hits.values())
    print(f"{total_hits} all-degree hits on {len(hits)} classes",
          flush=True)
    flagged = []
    for idx in sorted(hits):
        forms = _d6.forms_of(_d6.classes[idx][0])
        fm = [[[(f >> (8 - 3*i - j)) & 1 for j in range(3)]
               for i in range(3)] for f in forms]
        joint = [v for v in range(1, 8) if all(
            sum(((v >> (2 - i)) & 1) & fm[f][i][g]
                for i in range(3)) % 2 == 0
            for f in range(2) for g in range(3))]
        if len(hits[idx]) != 48 or joint:
            flagged.append(idx)
            print(f"#{idx}: {len(hits[idx])} hits, "
                  f"{len(joint)} joint-kernel <<< CHECK", flush=True)
    print(f"count check: {len(hits) - len(flagged)} classes at "
          f"exactly 48 hits; flagged: {flagged}", flush=True)
    # rebuild + injectivity: 3 sample classes + all flagged
    sample = sorted(hits)[:2] + sorted(hits)[-1:]
    noninj = []
    for idx in sorted(set(sample + flagged)):
        n_inj = n_hit = 0
        for kvecs, m, prof, QA, field, alg in class_hit_modules(idx):
            n_hit += 1
            if bool(prop(m.is_injective)):
                n_inj += 1
            else:
                noninj.append((idx, kvecs))
                print(f"#{idx}: NON-INJECTIVE all-degree hit "
                      f"K={kvecs} <<< ALARM ALARM", flush=True)
        print(f"#{idx}: rebuilt {n_hit} hits, {n_inj} injective",
              flush=True)
    verdict = "ALL HITS = D(Lambda) COPIES" if not noninj else \
        f"{len(noninj)} NON-INJECTIVE CANDIDATES"
    print(f"HARVEST VERDICT: {verdict} "
          f"[{round(time.perf_counter()-started, 1)}s]", flush=True)
    out = Path("data/boundedness-counterexample-claude/"
               "three-loop-dim6-231-harvest.json")
    out.write_text(json.dumps({
        "total_hits": total_hits, "classes": len(hits),
        "flagged": flagged,
        "noninjective": [[i, k] for i, k in noninj],
        "verdict": verdict,
        "seconds": round(time.perf_counter() - started, 1)},
        indent=1))
    print(f"wrote {out}", flush=True)


if __name__ == "__main__":
    main()
