# P58f: twin pentagons + one full w-tilde + TWO cross-pairs g,h.
import sys, os, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skewgroup_band_words import Host, enumerate_bands, analyze
from verify_twin_triangle_crossconn_sweep import findim
import skewgroup_band_engine as pl

PENT = [('x','a','b'), ('y','b','c'), ('z','c','d'), ('u','d','e'), ('v','e','a')]
def build6(wio, cr, guv, huv):
    V = [l+s for l in 'abcde' for s in ('1','2')] + ['w1']
    A = {}; R = []
    for s in ('1','2'):
        for n,p,q in PENT: A[n+s] = (p+s, q+s)
        for i in range(5):
            R.append((PENT[i][0]+s, PENT[(i+1)%5][0]+s))
    win, wout = wio
    for s in ('1','2'):
        A['i1'+s] = (win+s,'w1'); A['o1'+s] = ('w1', wout+s)
    if cr: R += [('i11','o12'), ('i12','o11')]
    else:  R += [('i11','o11'), ('i12','o12')]
    for nm,(pu,pv) in (('g',guv),('h',huv)):
        A[nm+'1'] = (pu+'1', pv+'2'); A[nm+'2'] = (pu+'2', pv+'1')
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
    sv['w1'] = 'w1'
    nm = f"P6_w:{win}/{wout}{'X' if cr else '='}_g:{guv[0]}{guv[1]}_h:{huv[0]}{huv[1]}"
    return Host(nm, V, A, R, sv, ['w1'])

if __name__ == "__main__":
    MAXLEN = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    L = 'abcde'
    hosts = words = bricks = full = 0
    sdist = {}
    t0 = time.time()
    pairs = list(itertools.product(L, repeat=2))
    for wout in L:
        for cr in (True, False):
            for gi in range(len(pairs)):
                for hi in range(gi, len(pairs)):
                    H = build6(('a',wout), cr, pairs[gi], pairs[hi])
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
                                      "X->sX", {k:v for k,v in xsig.items() if v}, flush=True)
                            else:
                                sdist[xt] = sdist.get(xt, 0) + 1
                                if xt <= 1:
                                    print("near-miss xt=1", H.name, ws_,
                                          "X->sX", {k:v for k,v in xsig.items() if v}, flush=True)
    if hosts and not full:
        pass
    print("sigma-dist among bricks:", sdist, flush=True)
    print(f"hosts {hosts}, anti-balanced {words}, bricks {bricks}, full {full}, {time.time()-t0:.0f}s", flush=True)
