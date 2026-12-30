# P58i: twin pentagons + TWO full w-tildes + one or two cross-pairs.
# Cover now has 4 branch points (hyperelliptic-torus-like): room for
# anti-invariant curves disjoint from their sigma-image.
import sys, os, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skewgroup_band_words import Host, enumerate_bands, analyze
from verify_twin_triangle_crossconn_sweep import findim
import skewgroup_band_engine as pl

PENT = [('x','a','b'), ('y','b','c'), ('z','c','d'), ('u','d','e'), ('v','e','a')]
def build8(w1io, cr1, w2io, cr2, gpairs):
    V = [l+s for l in 'abcde' for s in ('1','2')] + ['w1','w2']
    A = {}; R = []
    for s in ('1','2'):
        for n,p,q in PENT: A[n+s] = (p+s, q+s)
        for i in range(5):
            R.append((PENT[i][0]+s, PENT[(i+1)%5][0]+s))
    for wn, (win, wout), cr in (('w1', w1io, cr1), ('w2', w2io, cr2)):
        tag = wn[-1]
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
    sv['w1']='w1'; sv['w2']='w2'
    gs = "_".join(f"{p}{q}" for p,q in gpairs)
    nm = f"P8_w1:{w1io[0]}/{w1io[1]}{'X' if cr1 else '='}_w2:{w2io[0]}/{w2io[1]}{'X' if cr2 else '='}_g:{gs}"
    return Host(nm, V, A, R, sv, ['w1','w2'])

if __name__ == "__main__":
    MAXLEN = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    NCROSS = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    L = 'abcde'
    pairs = list(itertools.product(L, repeat=2))
    hosts = words = bricks = full = 0
    sdist = {}
    t0 = time.time()
    seen = set()
    for w1out in L:
        for w2in, w2out in itertools.product(L, repeat=2):
            for cr1, cr2 in itertools.product((True,False),repeat=2):
                gsets = ([ (p,) for p in pairs ] if NCROSS==1 else
                         [ (pairs[i], pairs[j]) for i in range(len(pairs)) for j in range(i, len(pairs)) ])
                for gp in gsets:
                    gp2 = gp if NCROSS==2 else (gp[0],) if isinstance(gp[0], tuple) else (gp,)
                    H = build8(('a',w1out), cr1, (w2in,w2out), cr2, list(gp2))
                    if H.name in seen: continue
                    seen.add(H.name)
                    if H.check_gentle() or findim(H) is None: continue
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
                            ws_ = " ".join((a if e>0 else a+"~") for a,e in w)
                            if xt == 0:
                                full += 1
                                print("*** FULL CANDIDATE ***", H.name, flush=True)
                                print("   ", ws_, flush=True)
                                print("    End*", {k:v for k,v in endp.items() if v},
                                      "X->sX {}", flush=True)
                            else:
                                sdist[xt] = sdist.get(xt, 0) + 1
    print("sigma-dist among bricks:", sdist, flush=True)
    print(f"hosts {hosts}, anti-balanced {words}, bricks {bricks}, full {full}, {time.time()-t0:.0f}s", flush=True)
