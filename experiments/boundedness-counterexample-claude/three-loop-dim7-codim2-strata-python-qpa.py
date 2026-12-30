"""Codim-2 dim-7 strata: shapes (2,4,1) and (2,3,2) — the only
claim-23/24 shapes at d = 7 (T = 3 dies by escape criterion +
growth cap; T = 1 exceeds the cyclic bound).

(2,4,1): K = W3 + lift(U2), W3 = ker lam (15), U2 a 2-dim
         subspace of ker(theta: V^6 -> (W^4/W3)^3), 4 shifts.
(2,3,2): K = W2 + lift(U3), W2 a 2-dim subspace of W^4 (35),
         U3 a 3-dim subspace of ker(theta_2: V^6 -> (W^4/W2)^3),
         64 shifts.
Rigid modules of both shapes are automatically indecomposable
(every split needs a never-rigid summand: LL <= 2 by claim 22 or
(1,1,1) by the first-form filter).  D(Lambda) has shape (2,3,1),
not these, so any all-zero ext^1..4 profile here is a genuine
all-degree candidate: is_injective is checked inline and a
non-injective hit is a LOUD alarm.
"""
import importlib.util
import itertools
import json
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

rref = _d6.rref
quotient_of_free = _d6.quotient_of_free
ext_profile = _d6.ext_profile
prop = _d6.prop
GENS = ["x", "y", "z"]

classes = _d6.classes
forms_of = _d6.forms_of


def subspaces_of_dim(basis, k):
    m = len(basis)
    if m < k:
        return
    vecs = []
    for bits in range(1, 1 << m):
        v = [0] * len(basis[0])
        for i in range(m):
            if (bits >> i) & 1:
                v = [a ^ c for a, c in zip(v, basis[i])]
        vecs.append(v)
    seen = set()
    for tup in itertools.combinations(vecs, k):
        rb = rref(list(tup))
        if len(rb) != k:
            continue
        key = tuple(tuple(r) for r in rb)
        if key not in seen:
            seen.add(key)
            yield [list(r) for r in rb]


def main():
    started = time.perf_counter()
    n = 12
    wpos = [4, 5, 10, 11]
    vpos = [1, 2, 3, 7, 8, 9]
    wvecs = [[1 if i == p else 0 for i in range(n)] for p in wpos]
    # all 2-dim functional pairs on W^2 (for (2,3,2)); canonical
    dual_pairs = list(subspaces_of_dim(
        [[1 if i == k else 0 for i in range(4)] for k in range(4)],
        2))
    assert len(dual_pairs) == 35
    results = {"241": [0, 0], "232": [0, 0]}
    profiles = []
    order = []
    for idx, (span, _size) in enumerate(classes):
        forms = forms_of(span)
        if len(forms) == 2:
            order.append((idx, forms))
    hosts_done = 0
    for idx, forms in order:
        field, alg = _hunt.build_host(forms)
        QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
        fm = [[[(f >> (8 - 3*i - j)) & 1 for j in range(3)]
               for i in range(3)] for f in forms]

        def build_and_test(kvecs, shape):
            m = quotient_of_free(QA, field, fm, 2, 2, kvecs)
            assert int(prop(m.dimension)) == 7
            results[shape][0] += 1
            if int(m.ext1(m).dimension) == 0:
                results[shape][1] += 1
                prof = ext_profile(m)
                entry = {"class": idx, "shape": shape, "ext": prof}
                if all(p == 0 for p in prof):
                    inj = bool(prop(m.is_injective))
                    entry["injective"] = inj
                    entry["K"] = kvecs
                    tag = "INJECTIVE?!" if inj else \
                        "NON-INJ ALL-DEGREE <<< ALARM ALARM"
                    print(f"#{idx} ({shape}): profile {prof} {tag}",
                          flush=True)
                profiles.append(entry)

        # ---- (2,4,1) ----
        for v in range(1, 16):
            lam = [(v >> k) & 1 for k in range(4)]
            th = [[(fm[0][i][g] & lam[2*c]) ^
                   (fm[1][i][g] & lam[2*c + 1])
                   for c in range(2) for i in range(3)]
                  for g in range(3)]
            kerth = _hunt.kernel_basis_gf2([r[:] for r in th], 6)
            w3 = [w for w in
                  ([sum(((b >> k) & 1) * wvecs[k][i]
                        for k in range(4)) & 1 for i in range(n)]
                   for b in range(1, 16))
                  if sum(w[p] & lam[k]
                         for k, p in enumerate(wpos)) % 2 == 0]
            w3b = rref(w3)
            assert len(w3b) == 3
            wc = next(w for w in wvecs
                      if sum(w[p] & lam[k]
                             for k, p in enumerate(wpos)) & 1)
            for u2 in subspaces_of_dim(kerth, 2):
                for phib in range(4):
                    kvecs = [r[:] for r in w3b]
                    for ui, uvec in enumerate(u2):
                        vec = [0] * n
                        for k, p in enumerate(vpos):
                            vec[p] = uvec[k]
                        if (phib >> ui) & 1:
                            vec = [a ^ c for a, c in zip(vec, wc)]
                        kvecs.append(vec)
                    build_and_test(kvecs, "241")
        # ---- (2,3,2) ----
        for pair in dual_pairs:
            th = []
            for lam in pair:
                for g in range(3):
                    th.append([(fm[0][i][g] & lam[2*c]) ^
                               (fm[1][i][g] & lam[2*c + 1])
                               for c in range(2) for i in range(3)])
            kerth = _hunt.kernel_basis_gf2([r[:] for r in th], 6)
            if len(kerth) < 3:
                continue
            w2 = [w for w in
                  ([sum(((b >> k) & 1) * wvecs[k][i]
                        for k in range(4)) & 1 for i in range(n)]
                   for b in range(1, 16))
                  if all(sum(w[p] & lam[k]
                             for k, p in enumerate(wpos)) % 2 == 0
                         for lam in pair)]
            w2b = rref(w2)
            assert len(w2b) == 2
            # complement pair dual to (lam1, lam2)
            wcs = []
            for want in ((1, 0), (0, 1)):
                wcs.append(next(
                    w for w in
                    ([sum(((b >> k) & 1) * wvecs[k][i]
                          for k in range(4)) & 1 for i in range(n)]
                     for b in range(1, 16))
                    if tuple(sum(w[p] & lam[k] for k, p in
                                 enumerate(wpos)) & 1
                             for lam in pair) == want))
            for u3 in subspaces_of_dim(kerth, 3):
                for phib in range(64):
                    kvecs = [r[:] for r in w2b]
                    for ui, uvec in enumerate(u3):
                        vec = [0] * n
                        for k, p in enumerate(vpos):
                            vec[p] = uvec[k]
                        bits = (phib >> (2 * ui)) & 3
                        if bits & 1:
                            vec = [a ^ c for a, c in zip(vec, wcs[0])]
                        if bits & 2:
                            vec = [a ^ c for a, c in zip(vec, wcs[1])]
                        kvecs.append(vec)
                    build_and_test(kvecs, "232")
        hosts_done += 1
        if hosts_done % 40 == 0:
            print(f"{hosts_done} hosts, (2,4,1) {results['241']}, "
                  f"(2,3,2) {results['232']} "
                  f"[{time.perf_counter()-started:.1f}s]", flush=True)
    alldeg = [p for p in profiles if all(x == 0 for x in p["ext"])]
    print(f"STRATA TOTALS: (2,4,1) {results['241'][0]} modules "
          f"{results['241'][1]} rigid; (2,3,2) {results['232'][0]} "
          f"modules {results['232'][1]} rigid; "
          f"{len(alldeg)} all-degree "
          f"[{round(time.perf_counter()-started, 1)}s]", flush=True)
    out = Path("data/boundedness-counterexample-claude/"
               "three-loop-dim7-codim2-strata.json")
    out.write_text(json.dumps({
        "scan": "codim-2 dim-7 shapes (2,4,1)+(2,3,2), all 322 "
                "classes, exact ideal enumeration",
        "totals": results,
        "all_degree": alldeg,
        "profiles": profiles,
        "seconds": round(time.perf_counter() - started, 1)},
        indent=1))
    print(f"wrote {out}", flush=True)


if __name__ == "__main__":
    main()
