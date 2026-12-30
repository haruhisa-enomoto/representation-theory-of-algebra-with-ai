# P58j: twin pentagons + N full w-tildes (N=3,4) + optional cross-pair.
# N=4: cover is hyperelliptic-torus-like (4 branch points).
import sys, os, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skewgroup_band_words import Host, enumerate_bands, analyze
from verify_twin_triangle_crossconn_sweep import findim

def findim_fast(H):
    # finite-dim iff arrow-composition graph (a -> b when t(a)=s(b), (a,b) not in R) is acyclic
    R = set(H.R)
    succ = {a: [b for b, (p, q) in H.A.items() if p == H.A[a][1] and (a, b) not in R]
            for a in H.A}
    color = {a: 0 for a in H.A}
    import sys as _s
    _s.setrecursionlimit(10000)
    def dfs(a):
        color[a] = 1
        for b in succ[a]:
            if color[b] == 1: return False
            if color[b] == 0 and not dfs(b): return False
        color[a] = 2
        return True
    for a in H.A:
        if color[a] == 0 and not dfs(a):
            return None
    return True
import skewgroup_band_engine as pl

PENT = [('x','a','b'), ('y','b','c'), ('z','c','d'), ('u','d','e'), ('v','e','a')]
def build9(wspecs, gpairs):
    # wspecs: list of (win, wout, cr); gpairs: list of (u,v)
    V = [l+s for l in 'abcde' for s in ('1','2')] + [f'w{k+1}' for k in range(len(wspecs))]
    A = {}; R = []
    for s in ('1','2'):
        for n,p,q in PENT: A[n+s] = (p+s, q+s)
        for i in range(5):
            R.append((PENT[i][0]+s, PENT[(i+1)%5][0]+s))
    for k,(win,wout,cr) in enumerate(wspecs):
        wn = f'w{k+1}'; tag = str(k+1)
        for s in ('1','2'):
            A['i'+tag+s] = (win+s, wn); A['o'+tag+s] = (wn, wout+s)
        if cr: R += [('i'+tag+'1','o'+tag+'2'), ('i'+tag+'2','o'+tag+'1')]
        else:  R += [('i'+tag+'1','o'+tag+'1'), ('i'+tag+'2','o'+tag+'2')]
    names = ['g','h']
    for k,(pu,pv) in enumerate(gpairs):
        A[names[k]+'1'] = (pu+'1', pv+'2'); A[names[k]+'2'] = (pu+'2', pv+'1')
    pent_names = {t[0]+s for t in PENT for s in ('1','2')}
    for s in ('1','2'):
        for l in 'abcde':
            vv = l+s
            eins  = [a for a,(p,q) in A.items() if q == vv and a not in pent_names]
            eouts = [a for a,(p,q) in A.items() if p == vv and a not in pent_names]
            for ei in eins:
                for eo in eouts: R.append((ei, eo))
    sv = {}
    for l in 'abcde': sv[l+'1'] = l+'2'; sv[l+'2'] = l+'1'
    for k in range(len(wspecs)): sv[f'w{k+1}'] = f'w{k+1}'
    ws = "_".join(f"{w[0]}/{w[1]}{'X' if w[2] else '='}" for w in wspecs)
    gs = "_".join(f"{p}{q}" for p,q in gpairs) or "none"
    return Host(f"P9_{ws}_g:{gs}", V, A, R, sv, [f'w{k+1}' for k in range(len(wspecs))])

if __name__ == "__main__":
    MAXLEN = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    NW = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    NC = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    STRAIGHT_ONLY = len(sys.argv) > 4 and sys.argv[4] == 'straight'
    L = 'abcde'
    hosts = words = bricks = full = 0
    sdist = {}
    t0 = time.time()
    seen = set()
    # w-tilde in-vertices: distinct; out-vertices: distinct (gentle needs it); fix w1in='a'
    for ins in itertools.permutations(L, NW):
        if ins[0] != 'a': continue
        for outs in itertools.permutations(L, NW):
            for crs in ([(False,)*NW] if STRAIGHT_ONLY else itertools.product((True,False), repeat=NW)):
                wspecs = [(ins[k], outs[k], crs[k]) for k in range(NW)]
                # canonical: sort by (win) to kill w-label permutations
                wkey = tuple(sorted(wspecs))
                gsets = [()] if NC == 0 else [ (p,) for p in itertools.product(L, repeat=2) ]
                for gp in gsets:
                    key = (wkey, gp)
                    if key in seen: continue
                    seen.add(key)
                    H = build9(wspecs, list(gp))
                    if H.check_gentle() or findim_fast(H) is None: continue
                    hosts += 1
                    V = None
                    for w in enumerate_bands(H, MAXLEN):
                        r = analyze(H, w)
                        if not (r and any(r['coeff'].values())): continue
                        words += 1
                        if V is None: V = pl.Ver(H)
                        CX = V.mk_complex(w)
                        if not V.check_d2(CX): continue
                        endp = {rho: V.hom_shift(CX, CX, rho) for rho in range(-3, 4)}
                        e0 = endp[0]; far = endp[2]+endp[-2]+endp[3]+endp[-3]
                        if e0 == 1 and far == 0:
                            bricks += 1
                            CS = V.mk_complex(w, sigma=True)
                            xsig = {rho: V.hom_shift(CX, CS, rho) for rho in range(-3, 4)}
                            xt = sum(xsig.values())
                            if xt == 0:
                                full += 1
                                ws_ = " ".join((a if e>0 else a+"~") for a,e in w)
                                print("*** FULL CANDIDATE ***", H.name, flush=True)
                                print("   ", ws_, flush=True)
                                print("    End*", {k:v for k,v in endp.items() if v}, flush=True)
                            else:
                                sdist[xt] = sdist.get(xt, 0) + 1
    print("sigma-dist among bricks:", sdist, flush=True)
    print(f"hosts {hosts}, anti-balanced {words}, bricks {bricks}, full {full}, {time.time()-t0:.0f}s", flush=True)
