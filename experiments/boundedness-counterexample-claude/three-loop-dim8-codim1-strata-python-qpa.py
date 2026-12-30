"""Codim-1 dim-8 strata: shapes (2,5,1) and (2,4,2) — the FIRST
dimensions where claim 23 allows any codim-1 all-degree candidate.

b = 1, P = (e, x, y, z, w), P^2 has n = 10, W^2 = 2-dim.
(2,5,1): K = W1 + line U1 with W1 a line in W^2, U1 a line in
         ker(theta: V^6 -> (W^2/W1)^3), 2 lift shifts.
(2,4,2): K = graph of phi: U2 -> W^2 with U2 a 2-dim subspace of
         ker(theta_full: V^6 -> (W^2)^3), 16 shifts.
Exact enumeration over the 7 open codim-1 hosts; ext^1 on all,
ext^2..ext^4 profile on rigid survivors.  Note (2,4,2) modules can
be decomposable ((1,2,1) + (1,2,1)); survivors are profiled either
way and interpreted in the ledger.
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

CODIM1_OPEN = [0x001, 0x002, 0x00a, 0x00b, 0x00c, 0x013, 0x014]


def subspaces_of_dim(basis, k):
    """All k-dim subspaces of span(basis), canonical rref bases."""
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
    b = 1
    per = 5
    n = 10
    wpos = [4, 9]
    vpos = [1, 2, 3, 6, 7, 8]
    results = {"251": [0, 0], "242": [0, 0]}   # [total, rigid]
    profiles = []
    for v in CODIM1_OPEN:
        vt = 0
        for i in range(3):
            for j in range(3):
                if (v >> (8 - 3*i - j)) & 1:
                    vt |= 1 << (8 - 3*j - i)
        for tag, form in (("", v), ("op", vt)):
            label = f"codim1-{v:03x}{tag}"
            field, alg = _hunt.build_host([form])
            QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
            fm = [[[(form >> (8 - 3*i - j)) & 1 for j in range(3)]
                   for i in range(3)]]
            wvecs = [[1 if i == p else 0 for i in range(n)]
                     for p in wpos]

            def build_and_test(kvecs, shape):
                m = quotient_of_free(QA, field, fm, b, 2, kvecs)
                assert int(prop(m.dimension)) == 8
                results[shape][0] += 1
                if int(m.ext1(m).dimension) == 0:
                    results[shape][1] += 1
                    prof = ext_profile(m)
                    profiles.append({"host": label, "shape": shape,
                                     "ext": prof})
                    tag2 = "ALL-DEGREE <<< ALARM" if \
                        all(p == 0 for p in prof) else "check"
                    print(f"{label} ({shape}): RIGID profile "
                          f"{prof} {tag2}", flush=True)

            # ---- (2,5,1) ----
            for w1 in subspaces_of_dim(wvecs, 1):
                lam = _hunt.kernel_basis_gf2(
                    [[w1[0][p] for p in wpos]], 2)[0]
                th = []
                for g in range(3):
                    th.append([fm[0][i][g] & lam[c]
                               for c in range(2) for i in range(3)])
                kerth = _hunt.kernel_basis_gf2(
                    [r[:] for r in th], 6)
                wc = next(w for w in wvecs
                          if sum(w[p] & lam[k] for k, p in
                                 enumerate(wpos)) & 1)
                for u1 in subspaces_of_dim(kerth, 1):
                    for phi in range(2):
                        vec = [0] * n
                        for k, p in enumerate(vpos):
                            vec[p] = u1[0][k]
                        if phi:
                            vec = [a ^ c for a, c in zip(vec, wc)]
                        build_and_test([w1[0][:], vec], "251")
            # ---- (2,4,2) ----
            thf = []
            for g in range(3):
                for c in range(2):
                    thf.append([fm[0][i][g] if cc == c else 0
                                for cc in range(2)
                                for i in range(3)])
            kerf = _hunt.kernel_basis_gf2([r[:] for r in thf], 6)
            for u2 in subspaces_of_dim(kerf, 2):
                for phib in range(16):
                    kvecs = []
                    for ui, uvec in enumerate(u2):
                        vec = [0] * n
                        for k, p in enumerate(vpos):
                            vec[p] = uvec[k]
                        bits = (phib >> (2 * ui)) & 3
                        if bits & 1:
                            vec[wpos[0]] ^= 1
                        if bits & 2:
                            vec[wpos[1]] ^= 1
                        kvecs.append(vec)
                    build_and_test(kvecs, "242")
    print(f"STRATA TOTALS: (2,5,1) {results['251'][0]} modules "
          f"{results['251'][1]} rigid; (2,4,2) {results['242'][0]} "
          f"modules {results['242'][1]} rigid "
          f"[{round(time.perf_counter()-started, 1)}s]", flush=True)
    out = Path("data/boundedness-counterexample-claude/"
               "three-loop-dim8-codim1-strata.json")
    out.write_text(json.dumps({
        "scan": "codim-1 dim-8 shapes (2,5,1)+(2,4,2), all 7 open "
                "hosts + op-hosts",
        "totals": results, "profiles": profiles,
        "seconds": round(time.perf_counter() - started, 1)},
        indent=1))
    print(f"wrote {out}", flush=True)


if __name__ == "__main__":
    main()
