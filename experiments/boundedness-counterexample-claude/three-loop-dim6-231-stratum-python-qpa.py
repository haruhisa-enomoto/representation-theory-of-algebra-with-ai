"""Codim-2 dim-6 (2,3,1) stratum — the ONLY open dim-6 shape
(claims 23+24).

M = P^2/K with dim K = 6, W3 := K cap W^2 of dim 3, U3 := image of
K in V^2 of dim 3, and the right-ideal condition U3 . g in W3 for
all three generators.  Enumeration: 15 choices of W3; U3 = any
3-dim subspace of ker(theta_W3: V^2 -> (W^2/W3)^3); 8 lift shifts
phi: U3 -> W^2/W3-complement.  Exact stratum, exact counts.  Every
ext^1-rigid survivor gets an ext^2..ext^4 profile; an all-zero
profile is a genuine dim-6 all-degree candidate (ALARM).  Rigid
modules here are automatically indecomposable: any direct-sum
split of shape (2,3,1) needs an LL <= 2 summand, dead by claim 22.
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

GENS = ["x", "y", "z"]

classes = [(tuple(c), s) for c, s in json.loads(
    Path("data/boundedness-counterexample-claude/"
         "three-loop-codim2-classes.json").read_text())]


def forms_of(span):
    rows, forms = [], []
    for v in sorted(span):
        cand = rows + [[(v >> (8 - 3*i - j)) & 1
                        for i in range(3) for j in range(3)]]
        if len(_hunt.kernel_basis_gf2([r[:] for r in cand], 9)) \
                == 9 - len(cand):
            rows, forms = cand, forms + [v]
    return forms


def prop(x):
    return x() if callable(x) else x


def rref(vecs):
    """CANONICAL reduced row echelon basis (unique per subspace:
    forward + back elimination, rows ordered by pivot)."""
    basis = []
    for r in vecs:
        r = r[:]
        for b in basis:
            p = next(i for i, x in enumerate(b) if x)
            if r[p]:
                r = [a ^ c for a, c in zip(r, b)]
        if any(r):
            basis.append(r)
    # back-eliminate: clear every pivot column above/below
    basis.sort(key=lambda b: next(i for i, x in enumerate(b) if x))
    for j, b in enumerate(basis):
        p = next(i for i, x in enumerate(b) if x)
        for k in range(len(basis)):
            if k != j and basis[k][p]:
                basis[k] = [a ^ c for a, c in zip(basis[k], b)]
    basis.sort(key=lambda b: next(i for i, x in enumerate(b) if x))
    return basis


def in_span(basis, v):
    r = v[:]
    for b in basis:
        p = next(i for i, x in enumerate(b) if x)
        if r[p]:
            r = [a ^ c for a, c in zip(r, b)]
    return not any(r)


def subspaces_3_of(basis):
    """All 3-dim subspaces of span(basis) (dim m), as bases.
    Enumerate RREF triples directly: all 3-subsets of nonzero
    vectors, dedup by rref signature."""
    m = len(basis)
    if m < 3:
        return
    vecs = []
    for bits in range(1, 1 << m):
        v = [0] * len(basis[0])
        for i in range(m):
            if (bits >> i) & 1:
                v = [a ^ c for a, c in zip(v, basis[i])]
        vecs.append(v)
    seen = set()
    for trip in itertools.combinations(vecs, 3):
        rb = rref(list(trip))
        if len(rb) != 3:
            continue
        key = tuple(tuple(r) for r in rb)
        if key not in seen:
            seen.add(key)
            yield [list(r) for r in rb]


def quotient_of_free(QA, field, fm, b, copies, kvecs):
    """M = P^copies / span(kvecs) as a qpa module.  P basis per
    copy: e, x, y, z, then b socle vectors; total n = copies*(4+b)."""
    per = 4 + b
    n = copies * per
    ibasis = rref(kvecs)
    comp = []
    cur = [r[:] for r in ibasis]
    for j in range(n):
        ej = [1 if i == j else 0 for i in range(n)]
        if not in_span(cur, ej):
            comp.append(ej)
            cur = rref(cur + [ej])
    dim = len(comp)
    assert dim == n - len(ibasis)
    cols = ibasis + comp
    # invert the basis-change matrix C (columns = cols) once:
    # eliminate [C | I] -> [I | C^{-1}]; projection = last `dim`
    # coordinates of C^{-1} vec.
    aug = [[cols[c][i] for c in range(n)] + [1 if k == i else 0
           for k in range(n)] for i in range(n)]
    rr = 0
    for c in range(n):
        piv = next(i for i in range(rr, n) if aug[i][c])
        aug[rr], aug[piv] = aug[piv], aug[rr]
        for i in range(n):
            if i != rr and aug[i][c]:
                aug[i] = [a ^ bb for a, bb in zip(aug[i], aug[rr])]
        rr += 1
    cinv = [row[n:] for row in aug]

    def project(vec):
        out = []
        for r in range(len(ibasis), n):
            out.append(sum(cinv[r][i] & vec[i]
                           for i in range(n)) & 1)
        return out

    zero, one = field.element(0), field.element(1)
    Rg_all = []
    for g in range(3):
        Rg = [[0] * n for _ in range(n)]
        for c in range(copies):
            o = c * per
            Rg[o][o + 1 + g] = 1
            for i in range(3):
                for f in range(b):
                    Rg[o + 1 + i][o + 4 + f] = fm[f][i][g]
        Rg_all.append(Rg)
    acts = []
    for g in range(3):
        Mg = [[zero] * dim for _ in range(dim)]
        for ci, cvec in enumerate(comp):
            img = [0] * n
            for j in range(n):
                if cvec[j]:
                    img = [a ^ bb for a, bb in zip(img, Rg_all[g][j])]
            for cj, bit in enumerate(project(img)):
                if bit:
                    Mg[ci][cj] = one
        acts.append((GENS[g], Mg))
    return QA.right_module_over_path_algebra_with_dimensions(
        [dim], acts)


def ext_profile(m, depth=4):
    prof = [int(m.ext1(m).dimension)]
    X = m
    while len(prof) < depth and prof[-1] == 0:
        X = prop(X.first_syzygy)
        prof.append(int(X.ext1(m).dimension))
    return prof


def main():
    started = time.perf_counter()
    b = 2
    per = 4 + b
    n = 2 * per
    tot = rig = 0
    profiles = []
    hosts_done = 0
    order = []
    for idx, (span, _size) in enumerate(classes):
        forms = forms_of(span)
        if len(forms) != 2:
            continue
        order.append((idx, span, forms))
    GAUSS = {3: 1, 4: 15, 5: 155, 6: 1395}

    def size_of(forms):
        fm = [[[(f >> (8 - 3*i - j)) & 1 for j in range(3)]
               for i in range(3)] for f in forms]
        s = 0
        for v in range(1, 16):
            lam = [(v >> k) & 1 for k in range(4)]
            rows = []
            for g in range(3):
                rows.append([(fm[0][i][g] & lam[2*c]) ^
                             (fm[1][i][g] & lam[2*c + 1])
                             for c in range(2) for i in range(3)])
            s += GAUSS[len(_hunt.kernel_basis_gf2(rows, 6))] * 8
        return s
    order.sort(key=lambda t: size_of(t[2]))
    for idx, span, forms in order:
        field, alg = _hunt.build_host(forms)
        QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
        fm = [[[(f >> (8 - 3*i - j)) & 1 for j in range(3)]
               for i in range(3)] for f in forms]
        # W^2 basis vectors inside k^n: positions 4,5 and 10,11
        wpos = [4, 5, 10, 11]
        wvecs = [[1 if i == p else 0 for i in range(n)] for p in wpos]
        host_count = 0
        for wtrip in subspaces_3_of(wvecs):
            # theta: u in V^2 -> (u.g mod W3) for g = 0,1,2
            # complement functional lam on W^2 with ker lam = W3
            # (in W^2 coords k^4)
            w3c = [[v[p] for p in wpos] for v in wtrip]
            lam = _hunt.kernel_basis_gf2(
                [r[:] for r in w3c], 4)[0]    # 1 x 4
            th_rows = []
            for g in range(3):
                row = []
                for c in range(2):
                    for i in range(3):
                        # (copy c, v_i).g = sum_f fm[f][i][g] w_f
                        # in copy c; lam-coordinate:
                        val = (fm[0][i][g] & lam[2*c]) ^ \
                              (fm[1][i][g] & lam[2*c + 1])
                        row.append(val)
                th_rows.append(row)
            kerth = _hunt.kernel_basis_gf2(
                [r[:] for r in th_rows], 6)   # in V^2 coords k^6
            vpos = [1, 2, 3, 7, 8, 9]
            # complement line of W3 in W^2 (any w with lam(w)=1)
            wc = next(w for w in wvecs
                      if sum(w[p] & lam[k] for k, p in
                             enumerate(wpos)) & 1)
            for u3 in subspaces_3_of(
                    [[0]*6 if not any(kv) else kv for kv in kerth]
                    if kerth else []):
                for phibits in range(8):
                    kvecs = [v[:] for v in wtrip]
                    for ui, uvec in enumerate(u3):
                        vec = [0] * n
                        for k, p in enumerate(vpos):
                            vec[p] = uvec[k]
                        if (phibits >> ui) & 1:
                            vec = [a ^ c for a, c in zip(vec, wc)]
                        kvecs.append(vec)
                    m = quotient_of_free(QA, field, fm, b, 2, kvecs)
                    assert int(prop(m.dimension)) == 6
                    tot += 1
                    host_count += 1
                    e1 = int(m.ext1(m).dimension)
                    if e1 == 0:
                        rig += 1
                        prof = ext_profile(m)
                        profiles.append({"class": idx, "ext": prof})
                        tag = "ALL-DEGREE <<< ALARM" if \
                            all(p == 0 for p in prof) else "check"
                        print(f"#{idx}: dim-6 (2,3,1) RIGID "
                              f"profile {prof} {tag}", flush=True)
        hosts_done += 1
        if hosts_done % 40 == 0:
            print(f"#{idx}: {hosts_done} hosts, {tot} modules, "
                  f"{rig} rigid "
                  f"[{time.perf_counter()-started:.1f}s]", flush=True)
    alldeg = sum(1 for p in profiles if all(x == 0 for x in p["ext"]))
    print(f"STRATUM TOTALS: {tot} modules, {rig} rigid, "
          f"{alldeg} all-degree "
          f"[{round(time.perf_counter()-started, 1)}s]", flush=True)
    out = Path("data/boundedness-counterexample-claude/"
               "three-loop-dim6-231-stratum.json")
    out.write_text(json.dumps({
        "scan": "codim-2 dim-6 (2,3,1) ideals: all W3, all U3 in "
                "ker theta, all 8 lift shifts, all 322 classes",
        "totals": {"modules": tot, "rigid": rig,
                   "all_degree": alldeg},
        "profiles": profiles,
        "seconds": round(time.perf_counter() - started, 1)},
        indent=1))
    print(f"wrote {out}", flush=True)


if __name__ == "__main__":
    main()
