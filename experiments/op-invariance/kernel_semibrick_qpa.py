"""Kernel structure at minimal missing quotients on QPA controls.

For each control algebra and each G0+G1-passing subset E that is NOT
quotient-closed: take the minimal-dimension missing quotients Q
(t_E(Q) = Q, Q outside E), build the minimal right add-E-approximation
T_0 -> Q from top lifts, and compute WITHOUT arrow matrices:

  [X, K] = [X, T_0] - rank(Hom(X, rho))            for every X in ind A
  c      = H^{-1} ([X,K])_X   (Auslander uniqueness => c = decomposition
                               multiplicities of K; assert c >= 0 integral)
  [K, K] = c^T H c
  Ext^1(K,K) = sum_{i,j} c_i c_j dim Hombar(K_j, tau K_i)   (AR duality;
               0 when K_i projective), stable Hom via projective-cover
               factoring rank.

Tests: E-orthogonality at Q (sum over E of [X,K] = 0), K indecomposable,
K brick, K rigid.  GF(2) scope.
"""
from __future__ import annotations

import itertools
import json
import os
import sys
from fractions import Fraction

ROOT = "<local-path>"
sys.path.insert(0, os.path.join(ROOT, "lib", "python"))

from subcat.faithful_oracle import FL1_CASES, parse_oracle
from subcat.auslander_category import AuslanderCategory, rref, mat_mul

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(ROOT, "data", "op-invariance", "qpa-oracle-cache")

CASES = [
    "A3_zigzag", "lollipop_r3", "loop_two_exits", "star_tail",
    "comm_square", "bowtie", "string_cycle_beta_delta", "Auslander_kx3",
    "crossing", "nak_A4_rad2", "sb_cycle_pendant", "D4_hereditary",
    "A4_zigzag", "res7_k2",
]

MAXN = 16


def det_bareiss_int(M):
    n = len(M)
    if n == 0:
        return 1
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            piv = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if piv is None:
                return 0
            M[k], M[piv] = M[piv], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
            M[i][k] = 0
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def solve_frac(A, B):
    n = len(A)
    m = len(B)
    aug = [[Fraction(A[i][j]) for j in range(n)] +
           [Fraction(B[c][i]) for c in range(m)] for i in range(n)]
    for c in range(n):
        piv = next(i for i in range(c, n) if aug[i][c] != 0)
        aug[c], aug[piv] = aug[piv], aug[c]
        pv = aug[c][c]
        aug[c] = [x / pv for x in aug[c]]
        for i in range(n):
            if i != c and aug[i][c] != 0:
                f = aug[i][c]
                aug[i] = [x - f * y for x, y in zip(aug[i], aug[c])]
    return [[aug[i][n + c] for i in range(n)] for c in range(m)]


class CaseData:
    def __init__(self, name):
        with open(os.path.join(CACHE, name + ".out")) as fh:
            out = fh.read()
        self.parsed = parse_oracle(out)
        self.cat = AuslanderCategory(self.parsed)
        self.N = self.cat.n
        self.dims = self.cat.dims
        self.H = [[len(self.cat.hom_basis(x, y)) for y in range(self.N)]
                  for x in range(self.N)]
        self.images = self.parsed["images"]
        self.tau = self.parsed["tau"]              # nonproj idx -> idx
        self.projectives = set(self.parsed["projectives"])
        meta = self.parsed["metadata"]
        # vertex v -> projective module index with top S_v
        self.proj_at = {}
        for p in self.projectives:
            tv = meta[p]["top_vector"]
            vs = [i for i, t in enumerate(tv) if t]
            assert len(vs) == 1
            self.proj_at[vs[0]] = p
        self.top_vec = {m: meta[m]["top_vector"] for m in range(self.N)}
        self.dim_vec = {m: meta[m]["dimension_vector"] for m in range(self.N)}
        # rad(m) as flattened ambient row-ints
        self.rad_flat = {}
        for m in range(self.N):
            rows = self.parsed["rad_rows"].get(m, [])
            self.rad_flat[m] = rref([
                sum((r[j] & 1) << j for j in range(self.dims[m]))
                for r in rows if any(r)])
        # vertex block offsets per module (blocked by vertex order)
        self.block_off = {}
        for m in range(self.N):
            offs = []
            acc = 0
            for dv in self.dim_vec[m]:
                offs.append(acc)
                acc += dv
            self.block_off[m] = offs
        # injective at vertex v (socle S_v)
        self.injectives = set(self.parsed["injectives"])
        self.inj_at = {}
        for i in self.injectives:
            sv = meta[i]["socle_vector"]
            vs = [j for j, t in enumerate(sv) if t]
            assert len(vs) == 1
            self.inj_at[vs[0]] = i
        self.soc_vec = {m: meta[m]["socle_vector"] for m in range(self.N)}
        # socle rows (flattened) per module
        self.soc_flat = {}
        for m in range(self.N):
            rows = self.parsed["soc_rows"].get(m, [])
            self.soc_flat[m] = [
                sum((r[j] & 1) << j for j in range(self.dims[m]))
                for r in rows if any(r)]
        # Hombar(x, y) cache: dim of Hom(x,y)/INJECTIVE-factoring
        self._hombar = {}

    def generator_vec(self, p, v):
        """A top generator of the projective p at vertex v, as a
        row-int in p's ambient coordinates (outside rad p)."""
        off = self.block_off[p][v]
        for s in range(self.dim_vec[p][v]):
            cand = 1 << (off + s)
            base = self.rad_flat[p]
            if len(rref(base + [cand])) > len(base):
                return cand
        raise AssertionError(f"no generator at vertex {v} of proj {p}")

    def trace_rank(self, E, w):
        rows = []
        for x in E:
            for r in self.images.get((x, w), []):
                v = sum((r[j] & 1) << j for j in range(self.dims[w]))
                if v:
                    rows.append(v)
        return len(rref(rows))

    def comp_rank(self, srcs, mid_maps, tgt):
        """rank of Hom(-, rho): srcs = X index; mid_maps = list of
        (x, fmat) blocks composing to tgt; returns rank of the total
        post-composition map Hom(X, T_0) -> Hom(X, tgt)."""
        X = srcs
        flats = []
        for (x, f) in mid_maps:
            for g in self.cat.hom_basis(X, x):
                comp = mat_mul(g, f, self.dims[tgt])
                v = self.cat.flatten(comp, self.dims[tgt])
                if v:
                    flats.append(v)
        return len(rref(flats))

    def _apply(self, vec, mat):
        """Image of row-int vec under hom matrix mat (row-int list)."""
        img = 0
        idx = 0
        while vec:
            if vec & 1:
                img ^= mat[idx]
            vec >>= 1
            idx += 1
        return img

    def _v_socle_basis(self, x, v):
        """Basis of the S_v-isotypic socle part of x (row-ints
        supported in the v block)."""
        off = self.block_off[x][v]
        mask = ((1 << self.dim_vec[x][v]) - 1) << off
        rows = self.soc_flat[x]
        out = []
        for combo in range(1, 1 << len(rows)):
            w = 0
            c = combo
            i = 0
            while c:
                if c & 1:
                    w ^= rows[i]
                c >>= 1
                i += 1
            if w and (w & ~mask) == 0:
                if len(rref(out + [w])) > len(out):
                    out = rref(out + [w])
        return out

    def hombar(self, x, y):
        """dim of Hom(x,y) modulo maps factoring through INJECTIVES
        (the stable Hom appearing in Ext^1(A,B) = D Hombar(B, tau A))."""
        if (x, y) in self._hombar:
            return self._hombar[(x, y)]
        # factoring through injectives = factoring through the envelope
        # e: x -> E(x), E(x) = sum I_v^{soc_v(x)}; pick envelope
        # components as maps x -> I_v independent on the v-socle.
        flats = []
        for v, s in enumerate(self.soc_vec[x]):
            if not s:
                continue
            iv = self.inj_at[v]
            socx = self._v_socle_basis(x, v)
            assert len(socx) == s, (x, v, s, len(socx))
            sigma = self.soc_flat[iv]
            sig = sigma[0] if len(sigma) == 1 else None
            # functionals of candidate maps on the v-socle
            hb = self.cat.hom_basis(x, iv)
            funs = []
            picks = []
            for m in hb:
                fun = 0
                ok = True
                for t, w in enumerate(socx):
                    img = self._apply(w, m)
                    if img == 0:
                        continue
                    if sig is not None and img == sig:
                        fun |= 1 << t
                    else:
                        # image lies in soc(I_v): express in its basis
                        if len(rref(sigma + [img])) > len(rref(sigma)):
                            ok = False
                            break
                        # GF(2), 1-dim socle: img must equal sig
                        fun |= 1 << t
                if not ok:
                    continue
                if fun and len(rref(funs + [fun])) > len(rref(funs)):
                    funs = funs + [fun]
                    picks.append(m)
                if len(picks) == s:
                    break
            assert len(picks) == s, (x, y, v, s, len(picks))
            for m in picks:
                for g in self.cat.hom_basis(iv, y):
                    comp = mat_mul(m, g, self.dims[y])
                    w = self.cat.flatten(comp, self.dims[y])
                    if w:
                        flats.append(w)
        d = self.H[x][y] - len(rref(flats))
        self._hombar[(x, y)] = d
        return d

    def ext1(self, m1, m2):
        """dim Ext^1(m1, m2) = dim Hombar(m2, tau m1); 0 if m1 proj."""
        if m1 in self.projectives:
            return 0
        return self.hombar(m2, self.tau[m1])


def top_lifts(cd, E, w):
    """Chosen top-lift maps for the minimal right add-E-approx of w."""
    chosen = []
    for x in E:
        hb = cd.cat.hom_basis(x, w)
        if not hb:
            continue
        rads = []
        for y in E:
            gs = cd.cat.hom_basis(y, w)
            if not gs:
                continue
            fs = cd.cat.rad_end(x) if y == x else cd.cat.hom_basis(x, y)
            for f in fs:
                for g in gs:
                    comp = mat_mul(f, g, cd.dims[w])
                    v = cd.cat.flatten(comp, cd.dims[w])
                    if v:
                        rads.append(v)
        base = rref(rads)
        for m in hb:
            v = cd.cat.flatten(m, cd.dims[w])
            nb = rref(base + [v])
            if len(nb) > len(base):
                base = nb
                chosen.append((x, m))
    return chosen


HEREDITARY = {"A3_zigzag", "D4_hereditary", "A4_zigzag"}


def validate_ext_hereditary(name, cd):
    """For hereditary controls: Ext^1(X,Y) = [X,Y] - <dX,dY> (Euler)."""
    cfg = FL1_CASES[name]
    vidx = {v: i for i, v in enumerate(cfg["vertices"])}
    arrows = [(vidx[s], vidx[t]) for (_, s, t) in cfg["arrows"]]
    bad = 0
    for x in range(cd.N):
        for y in range(cd.N):
            dX = cd.dim_vec[x]
            dY = cd.dim_vec[y]
            euler = sum(a * b for a, b in zip(dX, dY)) - \
                sum(dX[u] * dY[v] for (u, v) in arrows)
            if cd.ext1(x, y) != cd.H[x][y] - euler:
                bad += 1
    assert bad == 0, f"{name}: {bad} Euler-form Ext mismatches"
    print(f"   [ext validation vs Euler form: OK, {cd.N * cd.N} pairs]")


def run_case(name):
    cd = CaseData(name)
    N = cd.N
    if N > MAXN:
        return {"name": name, "skipped": f"N={N}"}
    if name in HEREDITARY:
        validate_ext_hereditary(name, cd)
    H = cd.H
    res = {"name": name, "N": N, "instances": [],
           "summary": {"eorthQ_fail": 0, "nonindec": 0, "nonbrick": 0,
                       "nonrigid": 0, "total": 0}}
    for size in range(1, N):
        for E in itertools.combinations(range(N), size):
            F = [i for i in range(N) if i not in set(E)]
            HEE = [[H[i][j] for j in E] for i in E]
            if det_bareiss_int([r[:] for r in HEE]) not in (1, -1):
                continue
            U = solve_frac(HEE, [[H[i][w] for i in E] for w in F])
            if not all(all(x >= 0 for x in u) for u in U):
                continue
            miss = [w for w in F if cd.trace_rank(E, w) == cd.dims[w]]
            if not miss:
                continue
            mind = min(cd.dims[w] for w in miss)
            for w in miss:
                if cd.dims[w] != mind:
                    continue
                chosen = top_lifts(cd, E, w)
                hK = []
                for X in range(N):
                    hT0 = sum(H[X][x] for (x, m) in chosen)
                    rk = cd.comp_rank(X, chosen, w)
                    hK.append(hT0 - rk)
                c = solve_frac(H, [hK])[0]
                assert all(x == int(x) and x >= 0 for x in c), \
                    (name, E, w, [str(x) for x in c])
                c = [int(x) for x in c]
                eorthQ = all(hK[x] == 0 for x in E)
                nsumm = sum(c)
                KK = sum(c[i] * c[j] * H[i][j]
                         for i in range(N) for j in range(N)
                         if c[i] and c[j])
                extKK = sum(c[i] * c[j] * cd.ext1(i, j)
                            for i in range(N) for j in range(N)
                            if c[i] and c[j])
                extQKj = {i: cd.ext1(w, i) for i in range(N) if c[i]}
                extT0K = sum(c[j] * cd.ext1(x, j)
                             for (x, m) in chosen for j in range(N)
                             if c[j])
                inst = {"E": list(E), "Q": w, "dimK": sum(
                    c[i] * cd.dims[i] for i in range(N) if c[i]),
                    "K": {i: c[i] for i in range(N) if c[i]},
                    "nsumm": nsumm, "KK": KK, "Ext1KK": extKK,
                    "eorthQ": eorthQ, "ExtQKj": extQKj,
                    "ExtT0K": extT0K}
                res["instances"].append(inst)
                s = res["summary"]
                s["total"] += 1
                if not eorthQ:
                    s["eorthQ_fail"] += 1
                if nsumm != 1:
                    s["nonindec"] += 1
                if nsumm and KK != 1:
                    s["nonbrick"] += 1
                if extKK != 0:
                    s["nonrigid"] += 1
    return res


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    out = []
    for name in CASES:
        if only and name != only:
            continue
        if not os.path.exists(os.path.join(CACHE, name + ".out")):
            print("==", name, "no oracle cache yet; skipping", flush=True)
            continue
        print("==", name, flush=True)
        try:
            r = run_case(name)
        except Exception as exc:  # noqa: BLE001
            import traceback
            traceback.print_exc()
            out.append({"name": name, "error": str(exc)})
            continue
        out.append(r)
        if "summary" in r:
            print("  ", r["summary"])
            bad = [i for i in r["instances"]
                   if not i["eorthQ"] or i["nsumm"] != 1 or i["KK"] != 1
                   or i["Ext1KK"] != 0]
            for b in bad[:6]:
                print("   NOTABLE", b)
        else:
            print("  ", r)
        sys.stdout.flush()
    with open(os.path.join(ROOT, "data", "op-invariance", "kernel_semibrick_qpa.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print("done")


if __name__ == "__main__":
    main()
