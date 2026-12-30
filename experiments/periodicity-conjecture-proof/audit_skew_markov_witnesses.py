"""Audit (2026-09-08): check, in the free path algebra with symbolic coefficients, that the derived
relations used in the spanning argument are explicit two-sided combinations of
the twelve defining relations.  Noncommutative polynomials are dicts word->coeff."""
import sympy as sp
x1,x2,x3,K = sp.symbols('x1 x2 x3 K', nonzero=True)
F = dict(zip("abcABC","bcaBCA")); BAR = dict(zip("abcABC","ABCabc")); G={a:BAR[F[a]] for a in F}
X={1:x1,2:x2,3:x3}; VERT={'a':1,'b':2,'c':3,'A':1,'B':2,'C':3}
ARR={'a':(1,2),'A':(1,2),'b':(2,3),'B':(2,3),'c':(3,1),'C':(3,1)}
def c(al): i=VERT[al]; return X[i] if al.islower() else K/X[i]
def gw(s,n):
    w=[s]
    while len(w)<n: w.append(G[w[-1]])
    return ''.join(w)
def fw(s,n):
    w=[s]
    while len(w)<n: w.append(F[w[-1]])
    return ''.join(w)
def valid(w): return all(ARR[w[i]][1]==ARR[w[i+1]][0] for i in range(len(w)-1))
def P(*terms):
    d={}
    for cf,w in terms:
        assert valid(w), w
        d[w]=sp.simplify(d.get(w,0)+cf)
    return {w:v for w,v in d.items() if v!=0}
def add(p,q):
    d=dict(p)
    for w,v in q.items(): d[w]=sp.simplify(d.get(w,0)+v)
    return {w:v for w,v in d.items() if v!=0}
def mul(p,q):
    d={}
    for w1,v1 in p.items():
        for w2,v2 in q.items():
            if valid(w1+w2): d[w1+w2]=sp.simplify(d.get(w1+w2,0)+v1*v2)
    return {w:v for w,v in d.items() if v!=0}
def sc(s,p): return {w:sp.simplify(s*v) for w,v in p.items()}
W=lambda w: P((1,w))
rel_f = lambda al: P((1,al+F[al]),(-c(BAR[al]),gw(BAR[al],5)))       # defining quadratic relation
rel_cub = lambda al: W(al+F[al]+G[F[al]])                               # defining zero cubic
allok=True
for al in "abcABC":
    fa=F[al]; ga=G[al]; ba=BAR[al]
    # D1: al g(al) f(g(al)) = al*rel_f(g al) + c_{f al} * rel_cub(al) * g^2(fa) g^3(fa) g^4(fa)
    D1 = W(al+ga+F[ga])
    wit = add(mul(W(al),rel_f(ga)), sc(c(fa), mul(rel_cub(al), W(gw(fa,5)[2:]))))
    ok1 = add(D1, sc(-1,wit))=={}
    # D2: c_{bar al} B_{bar al} - c_{g al} B_al = -( rel_f(al)*f^2 al - al*rel_f(f al) )
    D2 = P((c(ba),gw(ba,6)),(-c(ga),gw(al,6)))
    wit2 = sc(-1, add(mul(rel_f(al),W(F[fa])), sc(-1,mul(W(al),rel_f(fa)))))
    ok2 = add(D2, sc(-1,wit2))=={}
    # D3: f-path of length 4 = rel_f(al) f^2 f^3 + c_{bar al} * (bar al ... g^3 bar al) * D1(g^4 bar al)
    D3 = W(fw(al,4))
    b4 = gw(ba,5)[4]  # g^4(bar al)
    D1b = W(b4+G[b4]+F[G[b4]])
    wit3 = add(mul(rel_f(al),W(fw(al,4)[2:])), sc(c(ba), mul(W(gw(ba,4)), D1b)))
    ok3 = add(D3, sc(-1,wit3))=={}
    # D4: B_al al = (1/c_{g al}) * ( D3(al) - al * rel_f(f al) * f^3 al )
    D4 = W(gw(al,6)+al)
    wit4 = sc(1/c(ga), add(D3, sc(-1, mul(mul(W(al),rel_f(fa)),W(F[F[fa]])))))
    ok4 = add(D4, sc(-1,wit4))=={}
    print(f"  {al}: D1 {ok1}  D2 {ok2}  D3 {ok3}  D4 {ok4}")
    allok = allok and ok1 and ok2 and ok3 and ok4
print("all witnesses verified:", allok)
# D1 and D3 witnesses use D1 elements which are themselves witnessed; D4 uses D3.  Each is thus in the ideal.
# Spanning enumeration: every path of length 7 contains a subword among {mixed cubics (D1, rel_cub), pure f length 4 (D3), pure g length 7 (D4)}
cnt=0; bad=[]
import itertools
def paths(n):
    out=[]
    for s in ARR:
        stack=[s]
        def rec(w):
            if len(w)==n: out.append(w); return
            for al in ARR:
                if ARR[al][0]==ARR[w[-1]][1]: rec(w+al)
        rec(s)
    return out
def has_zero_subword(w):
    for i in range(len(w)-2):
        u=w[i:i+3]
        if u[1]==F[u[0]] and u[2]==G[u[1]]: return True   # defining cubic
        if u[1]==G[u[0]] and u[2]==F[u[1]]: return True   # D1
    for i in range(len(w)-3):
        u=w[i:i+4]
        if u==fw(u[0],4): return True                       # D3
    for i in range(len(w)-6):
        u=w[i:i+7]
        if u==gw(u[0],6)+u[0]: return True                  # D4
    return False
p7=paths(7); z=[w for w in p7 if not has_zero_subword(w)]
print("length-7 paths:", len(p7), "; not killed by a derived zero subword:", len(z), z[:5])
# paths of length <=6 reduce to basis: pure g (basis, or D2 rescaling of B_{a_i'}), pure f length 2,3 (rel_f, D2), else zero
nonred=[]
for n in range(1,7):
    for w in paths(n):
        pure_g = w==gw(w[0],n); pure_f = w==fw(w[0],n)
        if pure_g: continue
        if pure_f and n<=3: continue
        if not has_zero_subword(w): nonred.append(w)
print("paths of length 1..6 neither pure-g, pure-f of length<=3, nor zero:", len(nonred), nonred[:5])
