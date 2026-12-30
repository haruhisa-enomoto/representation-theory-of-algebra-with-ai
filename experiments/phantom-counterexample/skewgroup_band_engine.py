# P58 pipeline: enumerate class-zero band words over B6 hosts, engine-verify End.
import importlib.util, sys, os, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skewgroup_band_words import Host, legal_next, pos_vertex, enumerate_bands, analyze, mk_B6

spec = importlib.util.spec_from_file_location(
    "vt", "<local-path>")
vt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vt)
import qpa
f = vt.field; PR = vt.PRIME

def build_algebra(H):
    names = list(H.V)
    vidx = {v: i+1 for i, v in enumerate(names)}
    qv = qpa.Quiver.indexed(len(names), [(vidx[s], vidx[t], a) for a, (s, t) in H.A.items()])
    pa = qpa.PathAlgebra(f, qv)
    gens = {a: pa.generator(a) for a in H.A}
    A = pa.quotient([gens[a] * gens[b] for (a, b) in H.R])
    agens = {a: A.generator(a) for a in H.A}
    projs = list(A.indecomposable_projectives())
    PP = {v: projs[i] for i, v in enumerate(names)}
    return A, PP, agens, vidx

def iszero(m):
    z = m.is_zero
    return z() if callable(z) else z

class Ver:
    def __init__(self, H):
        self.H = H
        self.A, self.PP, self.agens, self.vidx = build_algebra(H)
        self.bcache = {}
    def basis(self, u, v):
        if (u, v) not in self.bcache:
            self.bcache[(u, v)] = self.PP[u].hom_basis_to(self.PP[v])
        return self.bcache[(u, v)]
    def arrow_elt(self, a):
        # honest arrow morphism P_t -> P_s via projective-hom-from-matrix;
        # fallback (binding rejects some dim>=2 components): rad2-complement pick,
        # exact up to rad2 junk -- candidates must be revalidated independently
        if a in getattr(self, 'acache', {}):
            return self.acache[a]
        if not hasattr(self, 'acache'):
            self.acache = {}
        s, t = self.H.A[a]
        try:
            e = self.A.homomorphism_of_projectives_from_matrix(
                [[self.agens[a]]], [self.vidx[t]], [self.vidx[s]])
        except Exception:
            B = self.basis(t, s)
            rad2v = []
            for m in self.H.V:
                if m == s or m == t: continue
                for e1 in self.basis(t, m):
                    for e2 in self.basis(m, s):
                        c = vt.comp(e1, e2)
                        if not iszero(c):
                            rad2v.append(vt.vec(c))
            e = None
            for cand in B:
                if vt.rank(rad2v + [vt.vec(cand)]) > vt.rank(rad2v):
                    e = cand; break
            if e is None:
                raise RuntimeError(f"no non-rad2 elt for {a}")
        self.acache[a] = e
        return e
    def mk_complex(self, word, lam=5, sigma=False):
        H = self.H
        n = len(word)
        degs = [0]*n
        for i in range(1, n):
            degs[i] = degs[i-1] + (1 if word[i-1][1] == +1 else -1)
        verts = [pos_vertex(H, word[i]) for i in range(n)]
        if sigma:
            sa = {}
            for a, (s, t) in H.A.items():
                s2, t2 = H.sigma_v[s], H.sigma_v[t]
                cands = [b for b, (bs, bt) in H.A.items() if bs == s2 and bt == t2 and b != a]
                cands2 = [b for b, (bs, bt) in H.A.items() if bs == s2 and bt == t2]
                sa[a] = cands[0] if cands else cands2[0]
            word = tuple((sa[a], e) for (a, e) in word)
            verts = [H.sigma_v[v] for v in verts]
        pos = [(i, verts[i], degs[i]) for i in range(n)]
        D = {}
        for i in range(n):
            a, e = word[i]
            j = (i+1) % n
            if e == +1:
                ent = (j, i)
            else:
                ent = (i, j)
            m = self.arrow_elt(a)
            if i == 0:
                m = vt.lincomb([m], [lam])
            D[ent] = m
        return pos, D
    def check_d2(self, C):
        pos, D = C
        for (s, t) in D:
            for (t2, u) in D:
                if t2 == t and not iszero(vt.comp(D[(s, t)], D[(t, u)])):
                    return False
        return True
    def hom_shift(self, CX, CY, rho):
        posX, DX = CX; posY, DY = CY
        vX = {i: (v, d) for (i, v, d) in posX}; vY = {i: (v, d) for (i, v, d) in posY}
        pairs = [(s, t) for s in vX for t in vY if vX[s][1] - vY[t][1] == rho]
        bases = {(s, t): self.basis(vX[s][0], vY[t][0]) for (s, t) in pairs}
        pairs = [p for p in pairs if bases[p]]
        if not pairs: return 0
        idx = {}; tot = 0
        for p in pairs:
            idx[p] = tot; tot += len(bases[p])
        cond = [(s, t) for s in vX for t in vY if vX[s][1] - vY[t][1] == rho + 1]
        rows = []
        for (s, t) in cond:
            L = None; cols = {}
            for p in pairs:
                (ps, pt) = p
                for bi, e in enumerate(bases[p]):
                    contrib = None
                    if ps == s and (pt, t) in DY:
                        contrib = vt.vec(vt.comp(e, DY[(pt, t)]))
                    if pt == t and (s, ps) in DX:
                        v2 = vt.vec(vt.comp(DX[(s, ps)], e))
                        if contrib is None: contrib = [(-x) % PR for x in v2]
                        else: contrib = [(a - b) % PR for a, b in zip(contrib, v2)]
                    if contrib is not None:
                        cols[idx[p] + bi] = contrib
                        L = len(contrib)
            if L:
                for r in range(L):
                    row = [0]*tot
                    for ci, v in cols.items(): row[ci] = v[r]
                    rows.append(row)
        r = vt.rank(rows) if rows else 0
        Z = tot - r
        hcols = []
        for s in vX:
            for u in vY:
                if vX[s][1] - vY[u][1] != rho - 1: continue
                for e in self.basis(vX[s][0], vY[u][0]):
                    vecfull = []; ok = False
                    for p in pairs:
                        (ps, pt) = p
                        Lp = len(vt.vec(bases[p][0]))
                        v = [0]*Lp
                        if ps == s and (u, pt) in DY:
                            v = [(a + b) % PR for a, b in zip(v, vt.vec(vt.comp(e, DY[(u, pt)])))]; ok = True
                        if pt == u and (ps, s) in DX:
                            v = [(a + b) % PR for a, b in zip(v, vt.vec(vt.comp(DX[(ps, s)], e)))]; ok = True
                        vecfull.extend(v)
                    if ok and any(vecfull): hcols.append(vecfull)
        br = vt.rank(hcols) if hcols else 0
        return Z - br

def unit_test(V):
    # single projective: End^0 = dim End(P_a1); two-position complex test
    pos = [(0, 'a1', 0)]
    C = (pos, {})
    e0 = V.hom_shift(C, C, 0)
    enddim = len(V.basis('a1', 'a1'))
    print("unit: single P_a1 End^0 =", e0, "expect", enddim, flush=True)
    return e0 == enddim

if __name__ == "__main__":
    MAXLEN = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    for c1 in (True, False):
        for c2 in (True, False):
            H = mk_B6(c1, c2)
            if H.check_gentle():
                print(H.name, "not gentle, skip"); continue
            V = Ver(H)
            if not unit_test(V):
                print("UNIT TEST FAILED", H.name); continue
            bands = enumerate_bands(H, MAXLEN)
            hits = [(w, analyze(H, w)) for w in bands]
            hits = [(w, r) for (w, r) in hits if r]
            print(H.name, f"bands<= {MAXLEN}: {len(bands)}, class-hits: {len(hits)}", flush=True)
            for w, r in hits:
                X = V.mk_complex(w)
                if not V.check_d2(X):
                    print("   d2 FAIL:", " ".join((a if e > 0 else a + "~") for a, e in w), flush=True)
                    continue
                e0 = V.hom_shift(X, X, 0)
                ws = " ".join((a if e > 0 else a + "~") for a, e in w)
                if e0 == 1:
                    prof = {rr: V.hom_shift(X, X, rr) for rr in range(-3, 4)}
                    SX = V.mk_complex(w, sigma=True)
                    cross = {rr: V.hom_shift(X, SX, rr) for rr in range(-3, 4)}
                    print("   *** End0=1 HIT:", ws, flush=True)
                    print("       End profile:", {k: v for k, v in prof.items() if v},
                          "Hom(X,sX):", {k: v for k, v in cross.items() if v}, flush=True)
                else:
                    print(f"   end0={e0}:", ws, flush=True)
