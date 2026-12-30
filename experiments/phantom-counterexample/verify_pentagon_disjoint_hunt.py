# P58g: family6 hosts, length 18-20, sigma-letter-disjoint prefilter before engine.
import sys, os, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skewgroup_band_words import enumerate_bands, analyze
from verify_twin_triangle_crossconn_sweep import findim
from verify_pentagon_twocross_sweep import build6
import skewgroup_band_engine as pl

def sigma_letter(H, a):
    s, t = H.A[a]
    ss, tt = H.sigma_v[s], H.sigma_v[t]
    for b, (p, q) in H.A.items():
        if (p, q) == (ss, tt): return b
    return None

if __name__ == "__main__":
    MAXLEN = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    L = 'abcde'
    hosts = words = disj = bricks = full = 0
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
                    smap = {a: sigma_letter(H, a) for a in H.A}
                    for w in enumerate_bands(H, MAXLEN):
                        r = analyze(H, w)
                        if not (r and any(r['coeff'].values())): continue
                        words += 1
                        letters = {a for a,_ in w}
                        if letters & {smap[a] for a in letters}: continue
                        disj += 1
                        if V is None: V = pl.Ver(H)
                        CX = V.mk_complex(w)
                        if not V.check_d2(CX): continue
                        endp = {rho: V.hom_shift(CX, CX, rho) for rho in range(-3, 4)}
                        e0 = endp[0]; far = endp[2]+endp[-2]+endp[3]+endp[-3]
                        ws_ = " ".join((a if e>0 else a+"~") for a,e in w)
                        CS = V.mk_complex(w, sigma=True)
                        xsig = {rho: V.hom_shift(CX, CS, rho) for rho in range(-3, 4)}
                        xt = sum(xsig.values())
                        print(f"disjoint word {H.name} End* {dict((k,v) for k,v in endp.items() if v)} "
                              f"X->sX {dict((k,v) for k,v in xsig.items() if v)}", flush=True)
                        print("   ", ws_, flush=True)
                        if e0 == 1 and far == 0:
                            bricks += 1
                            if xt == 0:
                                full += 1
                                print("*** FULL CANDIDATE ***", flush=True)
    print(f"hosts {hosts}, anti-balanced {words}, sigma-disjoint {disj}, bricks {bricks}, full {full}, {time.time()-t0:.0f}s", flush=True)
