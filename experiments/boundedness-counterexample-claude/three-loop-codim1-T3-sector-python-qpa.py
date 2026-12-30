"""Codim-1 T = 3 sector: ALL claim-23 shapes at dims 11-14.

At codim 1 the caps T, s <= d(5-sqrt5)/10 open the T = 3 window
only for d in [11, 14] (d = 15 is P^3 itself).  Shapes (3, t2, t3)
with t2 <= 9, 1 <= t3 <= 3, t3 <= s <= 3:
  d=11: (3,7,1) (3,6,2) (3,5,3)
  d=12: (3,8,1) (3,7,2) (3,6,3)
  d=13: (3,9,1) (3,8,2) (3,7,3)
  d=14: (3,9,2) (3,8,3)
M = P^3/K, dim K = 15 - d, K cap W^3 of dim 3 - t3, V-image of
dim 9 - t2 inside ker(theta: V^9 -> (W^3/Wpart)^3), all lift
shifts.  Exact enumeration over the 7 open hosts + op-hosts.
ext^1 on all; ext^2..4 profile on rigid; all-zero profiles get
is_injective (D(Lambda) has dim 5, never here — any hit is real).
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
SHAPES = [(7, 1), (6, 2), (5, 3), (8, 1), (7, 2), (6, 3),
          (9, 1), (8, 2), (7, 3), (9, 2), (8, 3)]
# On rank-1-form hosts the theta-kernels are 6-7 dim and these
# shapes cost 0.3M-5.3M raw ideals each: parked as an explicit
# separate stratum (needs unit-orbit reduction or a rank-1 kill).
SKIP_RANK1 = {(6, 2), (7, 2), (5, 3), (6, 3)}
skipped = []


def subspaces_of_dim(basis, k):
    m = len(basis)
    if k == 0:
        yield []
        return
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
    b, copies = 1, 3
    n = 15
    wpos = [4, 9, 14]
    vpos = [1, 2, 3, 6, 7, 8, 11, 12, 13]
    wvecs = [[1 if i == p else 0 for i in range(n)] for p in wpos]
    results = {f"3{t2}{t3}": [0, 0] for t2, t3 in SHAPES}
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
            frank = 3 - len(_hunt.kernel_basis_gf2(
                [row[:] for row in fm[0]], 3))
            for t2, t3 in SHAPES:
                if frank == 1 and (t2, t3) in SKIP_RANK1:
                    skipped.append((label, t2, t3))
                    continue
                shape = f"3{t2}{t3}"
                d = 3 + t2 + t3
                wdim = 3 - t3
                udim = 9 - t2
                for wpart in subspaces_of_dim(wvecs, wdim):
                    # functionals on W^3 vanishing on wpart
                    wcoords = [[w[p] for p in wpos] for w in wpart]
                    lams = _hunt.kernel_basis_gf2(
                        [r[:] for r in wcoords], 3) if wpart else \
                        [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
                    assert len(lams) == t3
                    th = []
                    for lam in lams:
                        for g in range(3):
                            th.append([fm[0][i][g] & lam[c]
                                       for c in range(3)
                                       for i in range(3)])
                    kerth = _hunt.kernel_basis_gf2(
                        [r[:] for r in th], 9)
                    # complement basis dual to lams
                    wcs = []
                    for w_i in range(t3):
                        want = tuple(1 if k == w_i else 0
                                     for k in range(t3))
                        wcs.append(next(
                            w for w in
                            ([sum(((bb >> k) & 1) * wvecs[k][i]
                                  for k in range(3)) & 1
                              for i in range(n)]
                             for bb in range(1, 8))
                            if tuple(sum(w[p] & lam[c] for c, p in
                                         enumerate(wpos)) & 1
                                     for lam in lams) == want))
                    for upart in subspaces_of_dim(kerth, udim):
                        for phib in range(1 << (udim * t3)):
                            kvecs = [r[:] for r in wpart]
                            for ui, uvec in enumerate(upart):
                                vec = [0] * n
                                for k, p in enumerate(vpos):
                                    vec[p] = uvec[k]
                                bits = (phib >> (t3 * ui)) & \
                                    ((1 << t3) - 1)
                                for w_i in range(t3):
                                    if (bits >> w_i) & 1:
                                        vec = [a ^ c for a, c in
                                               zip(vec, wcs[w_i])]
                                kvecs.append(vec)
                            m = quotient_of_free(
                                QA, field, fm, b, copies, kvecs)
                            assert int(prop(m.dimension)) == d
                            results[shape][0] += 1
                            if int(m.ext1(m).dimension):
                                continue
                            results[shape][1] += 1
                            prof = ext_profile(m)
                            entry = {"host": label, "shape": shape,
                                     "ext": prof}
                            if all(p == 0 for p in prof):
                                inj = bool(prop(m.is_injective))
                                entry["injective"] = inj
                                entry["K"] = kvecs
                                print(f"{label} ({shape}): "
                                      f"ALL-DEGREE inj={inj} "
                                      f"<<< {'ok' if inj else 'ALARM'}",
                                      flush=True)
                            profiles.append(entry)
            print(f"{label} done "
                  f"[{time.perf_counter()-started:.1f}s]", flush=True)
    n_rig = sum(r[1] for r in results.values())
    alldeg = [p for p in profiles if all(x == 0 for x in p["ext"])]
    print(f"SKIPPED (rank-1 corner, parked): {skipped}",
          flush=True)
    print(f"SECTOR TOTALS: "
          f"{sum(r[0] for r in results.values())} modules, "
          f"{n_rig} rigid, {len(alldeg)} all-degree; per shape: "
          f"{results} [{round(time.perf_counter()-started, 1)}s]",
          flush=True)
    out = Path("data/boundedness-counterexample-claude/"
               "three-loop-codim1-T3-sector.json")
    out.write_text(json.dumps({
        "scan": "codim-1 T=3 sector dims 11-14, all shapes, all 7 "
                "hosts + op-hosts",
        "totals": results, "all_degree": alldeg,
        "skipped_rank1_corner": skipped,
        "profiles": profiles,
        "seconds": round(time.perf_counter() - started, 1)},
        indent=1))
    print(f"wrote {out}", flush=True)


if __name__ == "__main__":
    main()
