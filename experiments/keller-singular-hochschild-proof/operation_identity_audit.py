"""Exact finite sign checks for the September 16 Keller operation audit.

QPA-rust supplies the quotient algebras and every basis multiplication.
Python evaluates the specified finite tensor and cochain formulas over Q.
The tensor formulas are adapted from the formalization thread's
singular_brace_checks.py; this program does not import another experiment.
These checks corroborate signs; the accompanying note supplies the general proof.

Run: uv run python experiments/keller-singular-hochschild-proof/operation_identity_audit.py
"""
import itertools
import json
import random
from fractions import Fraction as Fr
from pathlib import Path
import qpa

def sgn(e): return -1 if e % 2 else 1

def add_to(d, k, v):
    if v:
        nv = d.get(k, 0) + v
        if nv: d[k] = nv
        else: d.pop(k, None)

class Alg:
    """Lambda with basis 0..dim-1, multiplication table, complement C with
    incl: C -> Lambda and proj: Lambda -> C (along k.1)."""
    def __init__(self, dim, mul, incl, proj):
        self.dim = dim; self.MUL = mul; self.INCL = incl; self.PROJ = proj
        self.dbar = len(incl)
    def mul(self, u, v):
        r = {}
        for a, x in u.items():
            for b, y in v.items():
                for c, z in self.MUL.get((a, b), {}).items(): add_to(r, c, x * y * z)
        return r
    def incl(self, cvec):
        r = {}
        for c, x in cvec.items():
            for a, y in self.INCL[c].items(): add_to(r, a, x * y)
        return r
    def proj(self, lvec):
        r = {}
        for a, x in lvec.items():
            for c, y in self.PROJ[a].items(): add_to(r, c, x * y)
        return r
    def barMul(self, c1, c2): return self.proj(self.mul(self.incl(c1), self.incl(c2)))
    def actLeft(self, a, c): return self.proj(self.mul(a, self.incl(c)))
    def actRight(self, c, a): return self.mul(self.incl(c), a)

def expand(slots):
    """Tensor of letter vectors (dicts over C) -> dict word -> coeff."""
    out = {(): 1}
    for s in slots:
        new = {}
        for w, x in out.items():
            for c, y in s.items(): add_to(new, w + (c,), x * y)
        out = new
    return out

class Cochain:
    """Arity n, stage p; table: word(len n) -> {(word len p, lam): coeff}."""
    def __init__(self, A, n, p, table):
        self.A = A; self.n = n; self.p = p; self.table = table
    @property
    def deg(self): return self.n - self.p
    def ev_word(self, w): return self.table.get(w, {})
    def ev(self, vec):
        r = {}
        for w, x in vec.items():
            for k, y in self.ev_word(w).items(): add_to(r, k, x * y)
        return r

def words(A, n): return list(itertools.product(range(A.dbar), repeat=n))

def rand_cochain(A, n, p, rng, density=0.7):
    t = {}
    for w in words(A, n):
        e = {}
        for ow in words(A, p):
            for lam in range(A.dim):
                if rng.random() < density:
                    v = rng.randint(-2, 2)
                    if v: e[(ow, lam)] = Fr(v)
        if e: t[w] = e
    return Cochain(A, n, p, t)

def lin(A, n, p, terms):
    t = {}
    for s, c in terms:
        assert (c.n, c.p) == (n, p), ((c.n, c.p), (n, p))
        for w, e in c.table.items():
            d = t.setdefault(w, {})
            for k, v in e.items(): add_to(d, k, s * v)
            if not d: t.pop(w)
    return Cochain(A, n, p, t)

def equal(c1, c2):
    if (c1.n, c1.p) != (c2.n, c2.p): return False
    keys = set(c1.table) | set(c2.table)
    return all(c1.table.get(w, {}) == c2.table.get(w, {}) for w in keys)

def left_action(A, a0, p, val):
    """relLeftAction: a0 in Lambda acting on formModule p element val."""
    r = {}
    for (w, lam), x in val.items():
        lamv = {lam: 1}
        if p == 0:
            for l2, y in A.mul(a0, lamv).items(): add_to(r, ((), l2), x * y)
            continue
        # face t = 0: actLeft(a0, w0)
        for ww, y in expand([A.actLeft(a0, {w[0]: 1})] + [{c: 1} for c in w[1:]]).items():
            add_to(r, (ww, lam), x * y)
        pa0 = A.proj(a0)
        for t in range(1, p):   # merge w[t-1], w[t]
            slots = [pa0] + [{c: 1} for c in w[:t - 1]] + [A.barMul({w[t - 1]: 1}, {w[t]: 1})] \
                + [{c: 1} for c in w[t + 1:]]
            for ww, y in expand(slots).items(): add_to(r, (ww, lam), sgn(t) * x * y)
        # face t = p: actRight(w[p-1], lam)
        newlam = A.actRight({w[p - 1]: 1}, lamv)
        for ww, y in expand([pa0] + [{c: 1} for c in w[:p - 1]]).items():
            for l2, z in newlam.items(): add_to(r, (ww, l2), sgn(p) * x * y * z)
    return r

def delta(f):
    A = f.A; n = f.n; p = f.p; d = f.deg
    t = {}
    for W in words(A, n + 1):
        e = {}
        # head: (-1)^(d+1) incl(W0) |> f(W[1:])
        for k, v in left_action(A, A.incl({W[0]: 1}), p, f.ev_word(W[1:])).items():
            add_to(e, k, sgn(d + 1) * v)
        # last: (-1)^(d-n) f(W[:n]) * incl(W[n])
        right = A.incl({W[n]: 1})
        for (w, lam), v in f.ev_word(W[:n]).items():
            for l2, y in A.mul({lam: 1}, right).items(): add_to(e, (w, l2), sgn(d - n) * v * y)
        # faces: sum_t (-1)^(d-t) f(merge t)
        for tt in range(n):
            slots = [{c: 1} for c in W[:tt]] + [A.barMul({W[tt]: 1}, {W[tt + 1]: 1})] \
                + [{c: 1} for c in W[tt + 2:]]
            for k, v in f.ev(expand(slots)).items(): add_to(e, k, sgn(d - tt) * v)
        if e: t[W] = e
    return Cochain(A, n + 1, p, t)

def cup(f, g):
    A = f.A; r, p, tt, q = f.n, f.p, g.n, g.p
    s0 = sgn((tt - q) * r + (r - p) * q)
    t = {}
    for W in words(A, r + tt):
        e = {}
        u, v = W[:r], W[r:]
        for (y, lam), c in g.ev_word(v).items():
            uy = u + y
            pre, win = uy[:q], uy[q:]
            for (z, lam2), c2 in f.ev_word(win).items():
                for l3, c3 in A.mul({lam2: 1}, {lam: 1}).items():
                    add_to(e, (pre + z, l3), s0 * c * c2 * c3)
        if e: t[W] = e
    return Cochain(A, r + tt, p + q, t)

class Ins:
    def __init__(self, n, q, v, ymap): self.n = n; self.q = q; self.v = v; self.ymap = ymap

def bar_map(g):
    """barOf: word(len n) -> {word(len q+1): coeff}, sign (-1)^q."""
    A = g.A; cache = {}
    def ymap(w):
        if w not in cache:
            out = {}
            for (y, lam), c in g.ev_word(w).items():
                for cc, pc in A.proj({lam: 1}).items(): add_to(out, y + (cc,), sgn(g.p) * c * pc)
            cache[w] = out
        return cache[w]
    return ymap

def insSrc(L): return sum(z.n - 1 for z in L)

def insTgt(L): return sum(z.q for z in L)

def ordered_insert(h, L, vec):
    if not L: return vec
    y, rest = L[0], L[1:]
    alpha = h + insSrc(rest) - y.v; n = y.n; npr = y.q + 1
    s = sgn(alpha * (n - npr))
    new = {}
    for w, c in vec.items():
        pre, mid, post = w[:alpha], w[alpha:alpha + n], w[alpha + n:]
        for w2, c2 in y.ymap(mid).items(): add_to(new, pre + w2 + post, s * c * c2)
    return ordered_insert(h + y.q, rest, new)

def brace_summand(x, Lin, Lout, W):
    m, p = x.n, x.p
    s0 = sgn(len(Lout) + (m - p) * sum(z.n - z.q - 1 for z in Lout))
    Aout = insSrc(Lout); Bin = insTgt(Lin)
    s1 = sgn(Aout * (insSrc(Lin) - insTgt(Lin)))
    pre, rest = W[:Aout], W[Aout:]
    step1 = {pre + w: c for w, c in ordered_insert(m, Lin, {rest: 1}).items()}
    alpha = Aout + Bin; s2 = sgn(alpha * (m - p))
    step2 = {}
    for w, c in step1.items():
        for (z, lam), c2 in x.ev_word(w[alpha:]).items(): add_to(step2, (w[:alpha] + z, lam), c * c2)
    s3 = sgn(Bin * (Aout - insTgt(Lout)))
    out = {}
    for (u, lam), c in step2.items():
        for w2, c2 in ordered_insert(p, Lout, {u[Bin:]: 1}).items():
            add_to(out, (u[:Bin] + w2, lam), c * c2)
    s = s0 * s1 * s2 * s3
    return {k: s * v for k, v in out.items()}

def brace(x, ys):
    """relBraceCochain x{ys}_R."""
    A = x.A; m, p = x.n, x.p; c = len(ys)
    assert all(y.n >= 1 for y in ys)
    maps = [bar_map(y) for y in ys]
    src = sum(y.n - 1 for y in ys); tgt = sum(y.p for y in ys)
    t = {}
    for W in words(A, m + src):
        e = {}
        for j in range(c + 1):
            c1 = c - j
            for I in itertools.combinations(range(m), j):
                Lin = [Ins(ys[c1 + u].n, ys[c1 + u].p, I[j - 1 - u] + 1, maps[c1 + u]) for u in range(j)][::-1]
                for Lm in itertools.combinations_with_replacement(range(p), c1):
                    Lout = [Ins(ys[u].n, ys[u].p, Lm[u] + 1, maps[u]) for u in range(c1)][::-1]
                    for k, v in brace_summand(x, Lin, Lout, W).items(): add_to(e, k, v)
        if e: t[W] = e
    return Cochain(A, m + src, p + tgt, t)

def qpa_model(kind):
    F=qpa.Field.rational()
    if kind.startswith('tri'):
        B=qpa.QuotientAlgebra.truncated(F,qpa.Quiver(['e','f'],[('e','f','a')]),2)
        basis=[B.generator(z) for z in ['e','a','f']]
        incl=[{0:1},{1:1}]; proj=[{0:1},{1:1},{0:-1}]; eps=[0,0,1]
    else:
        if kind == 'sq2':
            B=qpa.QuotientAlgebra.truncated(F,qpa.Quiver(['v'],[('v','v','x'),('v','v','y')]),2)
        else:
            B=qpa.QuotientAlgebra.truncated(F,qpa.Quiver(['v'],[('v','v','x')]),int(kind))
        basis=B.canonical_basis(); incl=[{i:1} for i in range(1,len(basis))]
        proj=[{}]+[{i-1:1} for i in range(1,len(basis))]; eps=[1]+[0]*(len(basis)-1)
    paths={tuple(z.external_representation[0][0]):i for i,z in enumerate(basis)}
    mul={}
    for i,u in enumerate(basis):
        for j,v in enumerate(basis):
            mul[i,j]={paths[tuple(path)]:Fr(str(c)) for path,c in (u*v).external_representation}
    if kind=='tri-nonideal':
        incl=[{1:1},{0:1,2:-1}]
        proj=[{1:Fr(1,2)},{0:1},{1:Fr(-1,2)}]; eps=[Fr(1,2),0,Fr(1,2)]
    A=Alg(len(basis),mul,incl,proj); A.eps=eps
    return A

def br(x, ys):
    return brace(x, ys) if ys else x


def unary_sides(x, ys):
    A=x.A; lhs=delta(br(x,ys)); d=x.deg
    terms=[(1,br(delta(x),ys))]; pre=0
    for i,y in enumerate(ys):
        terms.append((-sgn(d+pre),br(x,ys[:i]+[delta(y)]+ys[i+1:])))
        if i+1<len(ys):
            terms.append((-sgn(d+pre+y.deg),br(x,ys[:i]+[cup(y,ys[i+1])]+ys[i+2:])))
        pre+=y.deg-1
    terms.append((sgn(d*(ys[0].deg-1)),cup(ys[0],br(x,ys[1:]))))
    terms.append((-sgn(d+sum(y.deg-1 for y in ys[:-1])),cup(br(x,ys[:-1]),ys[-1])))
    return lhs, lin(A,lhs.n,lhs.p,terms)


def cup_sides(f,g,ys):
    lhs=br(cup(f,g),ys)
    terms=[(sgn(g.deg*sum(y.deg-1 for y in ys[:i])),
            cup(br(f,ys[:i]),br(g,ys[i:]))) for i in range(len(ys)+1)]
    return lhs,lin(f.A,lhs.n,lhs.p,terms)


def basis_cochains(A,shapes):
    for n,p in shapes:
        for w in words(A,n):
            for v in words(A,p):
                for a in range(A.dim):
                    yield Cochain(A,n,p,{w:{(v,a):Fr(1)}})


def check_pair(pair):
    l,r=pair
    if not equal(l,r):
        raise AssertionError((l.n,l.p,l.table,r.table))


def main():
    shapes=[(1,0),(1,1),(2,0),(2,1)]
    result={'field':'Q','algebra_backend':'qpa-rust 0.1.0',
            'scope':'Finite checks of the displayed unary and cup-brace identities; not a universal certificate.',
            'checks':[]}
    A=qpa_model('2'); basis=list(basis_cochains(A,shapes))
    for c in [1,2,3]:
        count=0
        for x in basis:
            for ys in itertools.product(basis,repeat=c):
                check_pair(unary_sides(x,list(ys))); count+=1
        result['checks'].append({'algebra':'Q[x]/(x^2)','identity':'unary',
                                'brace_arguments':c,'basis_cochain_tuples':count})
    for kind in ['sq2','3','tri','tri-nonideal']:
        A=qpa_model(kind); rng=random.Random(20260916)
        for c in [1,2,3]:
            for _ in range(32):
                f=rand_cochain(A,*rng.choice(shapes),rng,.25)
                g=rand_cochain(A,*rng.choice(shapes),rng,.25)
                ys=[rand_cochain(A,*rng.choice(shapes),rng,.25) for _ in range(c)]
                check_pair(unary_sides(f,ys)); check_pair(cup_sides(f,g,ys))
            result['checks'].append({'algebra':kind,'identities':['unary','cup-brace'],
                                    'brace_arguments':c,'fixed_seed_tuples_per_identity':32})
    result['failures']=0
    path=Path('data/keller-singular-hochschild-proof/2026-09-16-operation-identity-audit.json')
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
