"""Dim-4 cyclic (1,2,1) stratum with higher-Ext profiles (claim-23
follow-up).

Every dim-4 rigid module over the open hosts is cyclic of shape
(1,2,1) (LL census), i.e. M = Lambda/I with I a right ideal,
dim I = dim Lambda - 4, dim(I cap J^2) = b - 1.  The right-ideal
condition forces the V-part vector v of I to have row-rank
mu(v, V) inside the chosen socle line.  This script enumerates ALL
such I over all 329 open hosts (an exact stratum), tests ext^1, and
for every rigid survivor computes ext^2..ext^4 via syzygy shift.
An all-degree self-orthogonal summand at dim 4 must appear here
with an all-zero profile.

Addendum stratum: dim-5 cyclic (1,2,2) modules = Lambda/span(v+w)
with v in the joint kernel of the codim-2 pencil (the only 1-dim
right ideals not inside J^2) — closing ALL cyclic dim-5 modules.
"""
import importlib.util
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
CODIM1_OPEN = [0x001, 0x002, 0x00a, 0x00b, 0x00c, 0x013, 0x014]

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


def rref_span(vecs, width):
    """Row-reduce; return list of pivot rows (a basis of the span)."""
    rows = [v[:] for v in vecs if any(v)]
    basis = []
    for r in rows:
        for b in basis:
            p = next(i for i, x in enumerate(b) if x)
            if r[p]:
                r = [a ^ c for a, c in zip(r, b)]
        if any(r):
            basis.append(r)
    return basis


def in_span(basis, v):
    r = v[:]
    for b in basis:
        p = next(i for i, x in enumerate(b) if x)
        if r[p]:
            r = [a ^ c for a, c in zip(r, b)]
    return not any(r)


def quotient_module(QA, field, fm, b, ideal_vecs):
    """M = Lambda / span(ideal_vecs) as a qpa module.
    Lambda basis: 0 = e, 1..3 = x,y,z, 4..3+b = J^2 basis."""
    n = 4 + b
    ibasis = rref_span(ideal_vecs, n)
    comp = []
    for j in range(n):
        ej = [1 if i == j else 0 for i in range(n)]
        if not in_span(rref_span(ibasis + comp + [ej], n) and
                       ibasis + comp, ej) and \
                len(rref_span(ibasis + comp + [ej], n)) > \
                len(rref_span(ibasis + comp, n)):
            comp.append(ej)
    dim = len(comp)
    assert dim == n - len(ibasis)
    # projection: solve [ibasis | comp]^T c = vec, keep comp coords
    cols = ibasis + comp

    def project(vec):
        aug = [[cols[c][i] for c in range(len(cols))] + [vec[i]]
               for i in range(n)]
        rr = 0
        piv = []
        for c in range(len(cols)):
            p = next((i for i in range(rr, n) if aug[i][c]), None)
            if p is None:
                piv.append(None)
                continue
            aug[rr], aug[p] = aug[p], aug[rr]
            for i in range(n):
                if i != rr and aug[i][c]:
                    aug[i] = [a ^ bb for a, bb in zip(aug[i], aug[rr])]
            piv.append(rr)
            rr += 1
        assert not any(aug[i][-1] for i in range(rr, n))
        out = [0] * len(cols)
        for c, p in enumerate(piv):
            if p is not None:
                out[c] = aug[p][-1]
        return out[len(ibasis):]

    zero, one = field.element(0), field.element(1)
    acts = []
    for g in range(3):
        # right mult by g on Lambda basis vectors
        Rg = [[0] * n for _ in range(n)]
        Rg[0][1 + g] = 1
        for i in range(3):
            for f in range(b):
                Rg[1 + i][4 + f] = fm[f][i][g]
        Mg = [[zero] * dim for _ in range(dim)]
        for ci, cvec in enumerate(comp):
            img = [0] * n
            for j in range(n):
                if cvec[j]:
                    img = [a ^ bb for a, bb in zip(img, Rg[j])]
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
        prof.append(len(X.hom_basis_to(m)) * 0 +
                    int(X.ext1(m).dimension))
    return prof


def host_ideals_dim4(fm, b):
    """All right ideals I with dim I = 1 + b ... wait: dim Lambda -
    4 = b, dim(I cap J^2) = b - 1.  Yield lists of GF(2) vectors."""
    n = 4 + b
    W = [[1 if i == 4 + f else 0 for i in range(n)] for f in range(b)]
    for vbits in range(1, 8):
        v = [(vbits >> (2 - i)) & 1 for i in range(3)]
        # image vectors mu(v, g) in k^b for g = 0,1,2
        img = [[0] * n for _ in range(3)]
        for g in range(3):
            for f in range(b):
                img[g][4 + f] = (sum(v[i] & fm[f][i][g]
                                     for i in range(3))) & 1
        imb = rref_span(img, n)
        rk = len(imb)
        vvec = [0] * n
        for i in range(3):
            vvec[1 + i] = v[i]
        if b == 1:
            if rk > 0:
                continue                    # I cap W = 0 needed
            for wb in range(2):             # shift v by w or not
                shift = [vvec[i] ^ (wb if i == 4 else 0)
                         for i in range(n)]
                yield [shift]
        else:
            # need socle line span(w) containing the image
            if rk == 2:
                continue
            wlines = [imb[0]] if rk == 1 else W + \
                [[a ^ c for a, c in zip(W[0], W[1])]]
            for w in wlines:
                # w' runs over W / span(w): 2 cosets
                wc = next(x for x in W + [[a ^ c for a, c in
                          zip(W[0], W[1])]] if not in_span(
                              rref_span([w], n), x))
                for use in range(2):
                    shift = [vvec[i] ^ (wc[i] if use else 0)
                             for i in range(n)]
                    yield [w, shift]


def main():
    started = time.perf_counter()
    hosts = [(f"codim1-{v:03x}", [v], 1) for v in CODIM1_OPEN]
    for idx, (span, _size) in enumerate(classes):
        forms = forms_of(span)
        if len(forms) == 2:
            hosts.append((f"codim2-#{idx}", forms, 2))
    tot4 = rig4 = tot5 = rig5 = 0
    profiles = []
    for hi, (label, forms, b) in enumerate(hosts):
        field, alg = _hunt.build_host(forms)
        QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
        fm = [[[(f >> (8 - 3*i - j)) & 1 for j in range(3)]
               for i in range(3)] for f in forms]
        n = 4 + b
        for ideal in host_ideals_dim4(fm, b):
            m = quotient_module(QA, field, fm, b, ideal)
            assert int(prop(m.dimension)) == 4
            tot4 += 1
            e1 = int(m.ext1(m).dimension)
            if e1 == 0:
                rig4 += 1
                soc = int(prop(prop(m.socle).dimension))
                prof = ext_profile(m)
                profiles.append({"host": label, "dim": 4,
                                 "socle": soc, "ext": prof})
                if all(p == 0 for p in prof):
                    print(f"{label}: dim-4 ALL-DEGREE SURVIVOR "
                          f"profile {prof} <<< ALARM", flush=True)
        if b == 2:
            # dim-5 (1,2,2) addendum: v in the joint kernel
            joint = [v for v in range(1, 8) if all(
                sum(((v >> (2 - i)) & 1) & fm[f][i][g]
                    for i in range(3)) % 2 == 0
                for f in range(2) for g in range(3))]
            for vbits in joint:
                for wbits in range(4):
                    vec = [0] * n
                    for i in range(3):
                        vec[1 + i] = (vbits >> (2 - i)) & 1
                    vec[4] = wbits & 1
                    vec[5] = (wbits >> 1) & 1
                    m = quotient_module(QA, field, fm, b, [vec])
                    assert int(prop(m.dimension)) == 5
                    tot5 += 1
                    e1 = int(m.ext1(m).dimension)
                    if e1 == 0:
                        rig5 += 1
                        prof = ext_profile(m)
                        profiles.append({"host": label, "dim": 5,
                                         "ext": prof})
                        print(f"{label}: dim-5 (1,2,2) RIGID "
                              f"profile {prof} <<< check", flush=True)
        if hi % 60 == 0:
            print(f"{label} done: d4 {tot4}/{rig4} rigid, "
                  f"d5 {tot5}/{rig5} "
                  f"[{time.perf_counter()-started:.1f}s]", flush=True)
    alldeg = sum(1 for p in profiles if all(x == 0 for x in p["ext"]))
    print(f"STRATUM TOTALS: dim-4 {tot4} modules {rig4} rigid, "
          f"dim-5 (1,2,2) {tot5} modules {rig5} rigid, "
          f"{alldeg} all-degree survivors "
          f"[{round(time.perf_counter()-started, 1)}s]", flush=True)
    out = Path("data/boundedness-counterexample-claude/"
               "three-loop-dim4-cyclic-ext-profile.json")
    out.write_text(json.dumps({
        "scan": "all cyclic dim-4 (1,2,1) ideals over 329 hosts + "
                "dim-5 (1,2,2) joint-kernel addendum; ext^1..4 "
                "profiles on rigids",
        "totals": {"dim4_modules": tot4, "dim4_rigid": rig4,
                   "dim5_modules": tot5, "dim5_rigid": rig5,
                   "all_degree_survivors": alldeg},
        "profiles": profiles,
        "seconds": round(time.perf_counter() - started, 1)},
        indent=1))
    print(f"wrote {out}", flush=True)


if __name__ == "__main__":
    main()
