"""Exact Hom complexes in the two-branch trace gluing of a quadratic seed algebra.

One-off research program for the note
threads/self-orthogonal-pathologies/notes/2026-12-05-210102-a-common-top-kronecker-slopes-and-an-exact-check-of-the-trace-gluing.md

Conventions.  Left (covariant) diagrams: an arrow g: v -> w acts by a matrix Z(v) -> Z(w), and a
word [g_k, ..., g_1] means g_1 first.  A seed is given by vertices, arrows and quadratic relations
rho = sum c * g2 g1.  Its dg model has the arrows in degree 0 and one generator in degree -1 for
each relation.  Both seeds used here have global dimension two, so this model is a resolution.

The glued dg quiver has two copies S (source) and T (target) of the seed, two branches P1, P2 of the
diagonal bimodule resolution (the second one twisted by the automorphism sigma), and the shifted
dual resolution Th.  The dual is attached by the vertex trace c1 on branch 1 and c2 on branch 2.
Dropping Th gives the dg model of the ordinary algebra (seed) tensor (Kronecker quiver).

For strict modules Z, W concentrated in degree 0 the complex of derivations

    C^0 = prod_v Hom(Z(v), W(v)) + prod_{|g|=1} Hom(Z(s g), W(t g)),
    C^n = prod_{|g|=1-n} Hom(Z(s g), W(t g))        (n >= 1)

computes RHom(Z, W) (one-form resolution of a free dg path algebra with triangular differential).
Every word that acts on a degree-0 module has degree 0, so the only signs are the coefficients of d.

Exactness.  The program checks d^2 = 0 on generators as an identity of formal words and checks the
module equations in exact rational arithmetic.  Ranks are computed modulo PRIME; these are lower
bounds for the rational ranks.  If the cohomology modulo PRIME vanishes in every positive degree,
then all rational ranks equal the modular ones (descending induction from the top degree, using
rank D_n + rank D_{n-1} <= dim C^n).  A diagonal pair with modular cohomology (1,1,0,0,...) and
Euler characteristic 0 is exact too, because the identity gives H^0 >= 1.  Other small cases are
recomputed with exact rational ranks; anything else is reported as an upper bound.
"""
import argparse
import json
import platform
import sys
from fractions import Fraction as Fr

import numpy as np

PRIME = 2147483629
EXACT_LIMIT = 400          # exact rational ranks are used below this cochain dimension


# ---------------------------------------------------------------- seeds and the glued dg quiver
class Seed:
    def __init__(self, verts, arrows, rels, sigma=None):
        self.verts = list(verts)
        self.arrows = dict(arrows)          # name -> (src, tgt)
        self.rels = dict(rels)              # name -> (src, tgt, [(coef, g2, g1)]),  g1 first
        self.sigma = dict(sigma or {})      # twist factors on arrows (default 1)
        for name, (s, t, terms) in self.rels.items():
            factors = set()
            for _, g2, g1 in terms:
                assert self.arrows[g1][0] == s and self.arrows[g1][1] == self.arrows[g2][0]
                assert self.arrows[g2][1] == t
                factors.add(self.sig(g2) * self.sig(g1))
            assert len(factors) == 1, "the twist must be homogeneous on each relation"
            self.sigma[name] = factors.pop()

    def sig(self, g):
        return Fr(self.sigma.get(g, 1))


def build_quiver(seed, c1, c2, with_cell):
    """gens[name] = (src, tgt, degree, d) with d a list of (coefficient, word)."""
    A, R = seed.arrows, seed.rels
    gens = {}
    for copy in "ST":
        for g, (s, t) in A.items():
            gens[(copy, g)] = ((copy, s), (copy, t), 0, [])
        for r, (s, t, terms) in R.items():
            gens[(copy, r)] = ((copy, s), (copy, t), -1,
                               [(Fr(c), [(copy, g2), (copy, g1)]) for c, g2, g1 in terms])
    for k in (1, 2):
        sg = (lambda g: Fr(1)) if k == 1 else seed.sig
        for w in seed.verts:
            gens[("P", k, w)] = (("S", w), ("T", w), 0, [])
        for g, (s, t) in A.items():
            gens[("P", k, g)] = (("S", s), ("T", t), -1,
                                 [(Fr(1), [("T", g), ("P", k, s)]),
                                  (-sg(g), [("P", k, t), ("S", g)])])
        for r, (s, t, terms) in R.items():
            d = [(Fr(1), [("T", r), ("P", k, s)]), (-sg(r), [("P", k, t), ("S", r)])]
            for c, g2, g1 in terms:
                d.append((-Fr(c) * sg(g1), [("P", k, g2), ("S", g1)]))
                d.append((-Fr(c), [("T", g2), ("P", k, g1)]))
            gens[("P", k, r)] = (("S", s), ("T", t), -2, d)
    if with_cell:
        for w in seed.verts:
            d = []
            if c1.get(w, 0):
                d.append((Fr(c1[w]), [("P", 1, w)]))
            if c2.get(w, 0):
                d.append((-Fr(c2[w]), [("P", 2, w)]))
            for g, (s, t) in A.items():
                if s == w:
                    d.append((Fr(1), [("Th", g), ("S", g)]))
                if t == w:
                    d.append((Fr(-1), [("T", g), ("Th", g)]))
            for r, (s, t, _) in R.items():
                if s == w:
                    d.append((Fr(1), [("Th", r), ("S", r)]))
                if t == w:
                    d.append((Fr(1), [("T", r), ("Th", r)]))
            gens[("Th", w)] = (("S", w), ("T", w), -1, d)
        for g, (s, t) in A.items():
            d = []
            for r, (_, _, terms) in R.items():
                for c, g2, g1 in terms:
                    if g1 == g:
                        d.append((Fr(c), [("Th", r), ("S", g2)]))
                    if g2 == g:
                        d.append((Fr(c), [("T", g1), ("Th", r)]))
            gens[("Th", g)] = (("S", t), ("T", s), 0, d)
        for r, (s, t, _) in R.items():
            gens[("Th", r)] = (("S", t), ("T", s), 1, [])
    verts = [(copy, w) for copy in "ST" for w in seed.verts]
    for name, (s, t, deg, d) in gens.items():           # composable words of the right degree
        for _, word in d:
            assert gens[word[-1]][0] == s and gens[word[0]][1] == t, name
            for x, y in zip(word, word[1:]):
                assert gens[y][1] == gens[x][0], name
            assert sum(gens[x][2] for x in word) == deg + 1, name
    check_d_squared(gens)
    return verts, gens


def check_d_squared(gens):
    """d(d(g)) = 0 as a formal combination of words, with the Leibniz sign rule."""
    for name, (_, _, _, d) in gens.items():
        total = {}
        for c, word in d:
            sign = 1
            for j, g in enumerate(word):
                for c2, sub in gens[g][3]:
                    key = tuple(word[:j]) + tuple(sub) + tuple(word[j + 1:])
                    total[key] = total.get(key, 0) + sign * c * c2
                if gens[g][2] % 2:
                    sign = -sign
        assert all(v == 0 for v in total.values()), ("d^2 != 0 on", name)


# ---------------------------------------------------------------- exact linear algebra
def mat(rows):
    return [[Fr(x) for x in row] for row in rows]


def mmul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def ident(n, c=1):
    return [[Fr(c) if i == j else Fr(0) for j in range(n)] for i in range(n)]


def echelon(m, ncol):
    """Reduced row echelon form in place; returns the pivot columns."""
    piv, r = [], 0
    for c in range(ncol):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        inv = 1 / m[r][c]
        m[r] = [x * inv for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [x - f * y for x, y in zip(m[i], m[r])]
        piv.append(c)
        r += 1
    return piv


def solve_exact(rows, rhs):
    """One rational solution of rows * x = rhs (free variables 0), or None."""
    ncol = len(rows[0])
    m = [list(r) + [b] for r, b in zip(rows, rhs)]
    piv = echelon(m, ncol)
    if any(row[-1] != 0 for row in m[len(piv):]):
        return None
    x = [Fr(0)] * ncol
    for i, c in enumerate(piv):
        x[c] = m[i][-1]
    return x


def to_mod(x):
    assert x.denominator % PRIME, "denominator divisible by PRIME"
    return (x.numerator % PRIME) * pow(x.denominator % PRIME, PRIME - 2, PRIME) % PRIME


def matvec_mod(M, v):
    """M v modulo PRIME without overflow: split v into 16-bit halves."""
    assert M.shape[1] < 2 ** 15
    low = (M @ (v & 0xFFFF)) % PRIME
    high = (M @ (v >> 16)) % PRIME
    return (low + high * 65536) % PRIME


def rank_mod(M):
    M = M.copy() % PRIME
    rows, cols = M.shape
    r = 0
    for c in range(cols):
        if r == rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if nz.size == 0:
            continue
        p = r + nz[0]
        if p != r:
            M[[r, p]] = M[[p, r]]
        M[r] = (M[r] * pow(int(M[r, c]), PRIME - 2, PRIME)) % PRIME
        idx = np.nonzero(M[:, c])[0]
        idx = idx[idx != r]
        if idx.size:
            M[idx] = (M[idx] - np.outer(M[idx, c], M[r]) % PRIME) % PRIME
        r += 1
    return r


# ---------------------------------------------------------------- modules
def diagonal_module(seed, gens, member, c1, c2, with_cell):
    """Seed module on both copies, branch maps 1 and kappa * psi; None if the cell has no lift."""
    dims, rep, kappa, psi = member["dims"], member["rep"], Fr(member["kappa"]), member["psi"]
    dim = {(copy, w): dims[w] for copy in "ST" for w in seed.verts}
    act = {}
    for copy in "ST":
        for g in seed.arrows:
            act[(copy, g)] = mat(rep[g])
    for w in seed.verts:
        act[("P", 1, w)] = ident(dims[w])
        act[("P", 2, w)] = ident(dims[w], kappa * Fr(psi.get(w, 1)))
    if with_cell:
        # unknown theta_g: X(t g) -> X(s g); for every seed vertex w
        #   sum_{s(g)=w} theta_g g - sum_{t(g)=w} g theta_g = (c2_w kappa psi_w - c1_w) * identity
        offs, n = {}, 0
        for g, (s, t) in seed.arrows.items():
            offs[g] = n
            n += dims[s] * dims[t]
        rows, rhs = [], []
        for w in seed.verts:
            weight = Fr(c2.get(w, 0)) * kappa * Fr(psi.get(w, 1)) - Fr(c1.get(w, 0))
            for i in range(dims[w]):
                for j in range(dims[w]):
                    row = [Fr(0)] * n
                    for g, (s, t) in seed.arrows.items():
                        G = act[("S", g)]
                        if s == w:
                            for a in range(dims[t]):
                                row[offs[g] + i * dims[t] + a] += G[a][j]
                        if t == w:
                            for a in range(dims[s]):
                                row[offs[g] + a * dims[t] + j] -= G[i][a]
                    rows.append(row)
                    rhs.append(weight if i == j else Fr(0))
        sol = solve_exact(rows, rhs)
        if sol is None:
            return None
        for g, (s, t) in seed.arrows.items():
            act[("Th", g)] = [[sol[offs[g] + i * dims[t] + a] for a in range(dims[t])]
                              for i in range(dims[s])]
    Z = {"dim": dim, "act": act}
    for name, (s, t, deg, d) in gens.items():           # the module equations, exactly
        if deg != -1:
            continue
        total = [[Fr(0)] * dim[s] for _ in range(dim[t])]
        for c, word in d:
            m = word_matrix(gens, Z, word, dim[s])
            if m is not None:
                total = [[a + c * b for a, b in zip(r1, r2)] for r1, r2 in zip(total, m)]
        assert all(x == 0 for row in total for x in row), ("module equation fails at", name)
    return Z


def word_matrix(gens, Z, word, dim_src):
    """Matrix of a word of degree-0 letters; None if a letter has nonzero degree."""
    m = ident(dim_src)
    for x in reversed(word):
        if gens[x][2] != 0:
            return None
        m = mmul(Z["act"][x], m)
    return m


# ---------------------------------------------------------------- the complex of derivations
def hom_complex(verts, gens, Z, W, diagonal):
    comps = {0: [(("V", v), W["dim"][v], Z["dim"][v]) for v in verts]}
    for name, (s, t, deg, _) in gens.items():
        comps.setdefault(1 - deg, []).append((name, W["dim"][t], Z["dim"][s]))
    top = max(comps)
    offs, size = {}, []
    for n in range(top + 1):
        o = 0
        for key, r, c in comps.get(n, []):
            offs[key] = (o, r, c)
            o += r * c
        size.append(o)
    blocks = []                               # (n, target, source, L, R, coefficient)
    for h, (s, t, deg, d) in gens.items():
        if deg > 0:
            continue
        if deg == 0:
            blocks.append((0, h, ("V", s), W["act"][h], ident(Z["dim"][s]), Fr(1)))
            blocks.append((0, h, ("V", t), ident(W["dim"][t]), Z["act"][h], Fr(-1)))
        for c, word in d:
            for j, g in enumerate(word):
                if gens[g][2] != deg + 1:
                    continue
                L = word_matrix(gens, W, word[:j], W["dim"][gens[g][1]])
                R = word_matrix(gens, Z, word[j + 1:], Z["dim"][s])
                if L is not None and R is not None:
                    blocks.append((-deg, h, g, L, R, c))

    def assemble(exact):
        if exact:
            D = [[[Fr(0)] * size[n] for _ in range(size[n + 1])] for n in range(top)]
        else:
            D = [np.zeros((size[n + 1], size[n]), dtype=np.int64) for n in range(top)]
        for n, tgt, src, L, R, c in blocks:
            ot, rt, ct = offs[tgt]
            os_, rs, cs = offs[src]
            if exact:                         # psi -> c L psi R, row-major coordinates
                for a in range(rt):
                    for b in range(ct):
                        for e in range(rs):
                            if L[a][e] == 0:
                                continue
                            for f in range(cs):
                                if R[f][b] != 0:
                                    D[n][ot + a * ct + b][os_ + e * cs + f] += c * L[a][e] * R[f][b]
            else:
                Lm = np.array([[to_mod(x) for x in row] for row in L], dtype=np.int64).reshape(rt, rs)
                Rm = np.array([[to_mod(x) for x in row] for row in R], dtype=np.int64).reshape(cs, ct)
                blk = (to_mod(c) * (np.kron(Lm, Rm.T) % PRIME)) % PRIME
                view = D[n][ot:ot + rt * ct, os_:os_ + rs * cs]
                view[:] = (view + blk) % PRIME
        return D

    D = assemble(False)
    rng = np.random.default_rng(20261205)     # sanity: D^2 = 0 modulo PRIME on random vectors
    for n in range(top - 1):
        for _ in range(3):
            v = rng.integers(0, PRIME, size=size[n], dtype=np.int64)
            assert not matvec_mod(D[n + 1], matvec_mod(D[n], v)).any(), "D^2 != 0"
    ranks = [rank_mod(Dn) for Dn in D]
    coh = [size[n] - (ranks[n] if n < top else 0) - (ranks[n - 1] if n else 0) for n in range(top + 1)]
    chi = sum((-1) ** n * size[n] for n in range(top + 1))
    if not any(coh[1:]):
        how = "exact: no modular cohomology in positive degrees"
    elif diagonal and coh[:2] == [1, 1] and not any(coh[2:]) and chi == 0:
        how = "exact: identity class and Euler characteristic"
    elif max(size) <= EXACT_LIMIT:
        E = assemble(True)
        ranks = [len(echelon(En, size[n])) for n, En in enumerate(E)]
        coh = [size[n] - (ranks[n] if n < top else 0) - (ranks[n - 1] if n else 0) for n in range(top + 1)]
        how = "exact: rational ranks"
    else:
        how = "upper bounds only (modular ranks)"
    return {"cochain_dims": size, "ranks": ranks, "cohomology": coh, "euler": chi, "status": how}


# ---------------------------------------------------------------- the two seeds
def pencil_seed(r, twist=True):
    """Kronecker pencil u => v with one source s and arrows a_l: s -> u, (c - l b) a_l = 0."""
    q = {l: (l + 1 if twist else 1) for l in range(1, r + 1)}
    arrows = {f"a{l}": ("s", "u") for l in q}
    arrows.update({"b": ("u", "v"), "c": ("u", "v")})
    rels = {f"r{l}": ("s", "v", [(1, "c", f"a{l}"), (-l, "b", f"a{l}")]) for l in q}
    seed = Seed(["s", "u", "v"], arrows, rels, sigma={f"a{l}": q[l] for l in q})
    members = []
    for i in q:
        rep = {f"a{l}": [[1 if l == i else 0]] for l in q}
        rep.update({"b": [[1]], "c": [[i]]})
        members.append(dict(label=f"mark {i}", dims={"s": 1, "u": 1, "v": 1}, rep=rep,
                            kappa=1, psi={"s": q[i]}))
    return seed, members, {"s": 1}, {"u": 1}


def interval_seed(ns, slopes=True):
    """Three layers of the relation [h, x] = x homogenised by z, with a marked vector m, h m = 0."""
    arrows = {f"{n}{i}": (str(i), str(i + 1)) for i in (0, 1) for n in "zhx"}
    arrows["m"] = ("s", "0")
    rels = {
        "zh": ("0", "2", [(1, "h1", "z0"), (-1, "z1", "h0")]),
        "zx": ("0", "2", [(1, "x1", "z0"), (-1, "z1", "x0")]),
        "hx": ("0", "2", [(1, "h1", "x0"), (-1, "x1", "h0"), (-1, "z1", "x0")]),
        "mh": ("s", "1", [(1, "h0", "m")]),
    }
    seed = Seed(["s", "0", "1", "2"], arrows, rels)
    members = []
    for n in ns:
        d = 2 * n + 1
        I = [[int(a == b) for b in range(d)] for a in range(d)]
        H = [[(a - n) if a == b else 0 for b in range(d)] for a in range(d)]
        X = [[int(a == b + 1) for b in range(d)] for a in range(d)]
        rep = {}
        for i in (0, 1):
            rep.update({f"z{i}": I, f"h{i}": H, f"x{i}": X})
        rep["m"] = [[int(a == n)] for a in range(d)]
        members.append(dict(label=f"interval [-{n},{n}]", dims={"s": 1, "0": d, "1": d, "2": d},
                            rep=rep, kappa=Fr(1, d) if slopes else 1, psi={}))
    return seed, members, {"s": 1}, {"0": 1}


def table(title, data, with_cell):
    seed, members, c1, c2 = data
    verts, gens = build_quiver(seed, c1, c2, with_cell)
    Zs = [diagonal_module(seed, gens, m, c1, c2, with_cell) for m in members]
    out = {"title": title, "with_trace_cell": with_cell,
           "generators_by_degree": {str(d): sum(1 for g in gens.values() if g[2] == d) for d in (1, 0, -1, -2)},
           "members": [m["label"] for m in members],
           "branch_scalars": [str(m["kappa"]) for m in members],
           "lift_exists": [Z is not None for Z in Zs], "pairs": []}
    print(title)
    for i, Z in enumerate(Zs):
        row = []
        for j, W in enumerate(Zs):
            if Z is None or W is None:
                row.append("no lift")
                continue
            res = hom_complex(verts, gens, Z, W, i == j)
            res.update(source=members[i]["label"], target=members[j]["label"])
            out["pairs"].append(res)
            mark = "" if res["status"].startswith("exact") else "?"
            row.append("".join(map(str, res["cohomology"])) + mark)
        print("   ", "  ".join(row))
    sys.stdout.flush()
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--pencil", type=int, default=7, help="number of marks of the pencil (0 to skip)")
    ap.add_argument("--intervals", type=int, default=3, help="largest n of the intervals [-n,n] (-1 to skip)")
    ap.add_argument("--output", help="path of the JSON record")
    args = ap.parse_args()
    record = {"prime": PRIME, "python": platform.python_version(), "numpy": np.__version__,
              "pencil_marks": args.pencil, "interval_max": args.intervals, "tables": []}
    print("entries are dim H^0 H^1 H^2 H^3 of RHom(row, column); '?' marks an upper bound")
    if args.pencil:
        r = args.pencil
        record["tables"] += [
            table(f"pencil, {r} marks: seed tensor Kronecker, twisted second arrow, no trace cell", pencil_seed(r), False),
            table(f"pencil, {r} marks: glued with the trace cell", pencil_seed(r), True),
            table(f"pencil, {min(r, 3)} marks, no twist: glued with the trace cell", pencil_seed(min(r, 3), False), True),
        ]
    if args.intervals >= 0:
        ns = list(range(args.intervals + 1))
        record["tables"] += [
            table(f"intervals n=0..{ns[-1]}: seed tensor Kronecker at the points 1/(2n+1), no trace cell", interval_seed(ns), False),
            table(f"intervals n=0..{ns[-1]}: glued with the trace cell", interval_seed(ns), True),
            table(f"intervals n=0..{ns[-1]}: both branch maps equal to 1, glued with the trace cell", interval_seed(ns, False), True),
        ]
    if args.output:
        with open(args.output, "w") as fh:
            json.dump(record, fh, indent=1, sort_keys=True)
        print("wrote", args.output)


if __name__ == "__main__":
    main()
