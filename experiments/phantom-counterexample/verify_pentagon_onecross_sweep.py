# P58e: twin pentagon sheets + sigma-fixed w1 (+optional w2) + one cross-pair g.
# Relations forced by gentleness: pentagon consecutive pairs; (extra-in, extra-out)
# at any saturated vertex; crossing flag at each w.
import sys, os, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skewgroup_band_words import Host, enumerate_bands, analyze
from verify_twin_triangle_crossconn_sweep import findim
import skewgroup_band_engine as pl

PENT = [('x','a','b'), ('y','b','c'), ('z','c','d'), ('u','d','e'), ('v','e','a')]
def build5(ws, guv):
    # ws: list of (name, win, wout, cr)
    V = [l+s for l in 'abcde' for s in ('1','2')] + [w[0] for w in ws]
    A = {}; R = []
    ring = {}
    for s in ('1','2'):
        for n,(p,q) in [(t[0],(t[1],t[2])) for t in PENT]:
            A[n+s] = (p+s, q+s)
        for i in range(5):
            R.append((PENT[i][0]+s, PENT[(i+1)%5][0]+s))
    for (wn, win, wout, cr) in ws:
        tag = wn[-1]
        for s in ('1','2'):
            A['i'+tag+s] = (win+s, wn); A['o'+tag+s] = (wn, wout+s)
        if cr: R += [('i'+tag+'1','o'+tag+'2'), ('i'+tag+'2','o'+tag+'1')]
        else:  R += [('i'+tag+'1','o'+tag+'1'), ('i'+tag+'2','o'+tag+'2')]
    gu, gv = guv
    A['g1'] = (gu+'1', gv+'2'); A['g2'] = (gu+'2', gv+'1')
    pent_names = {t[0]+s for t in PENT for s in ('1','2')}
    for s in ('1','2'):
        for l in 'abcde':
            vv = l+s
            eins  = [a for a,(p,q) in A.items() if q == vv and a not in pent_names]
            eouts = [a for a,(p,q) in A.items() if p == vv and a not in pent_names]
            for ei in eins:
                for eo in eouts:
                    R.append((ei, eo))
    sv = {}
    for l in 'abcde': sv[l+'1'] = l+'2'; sv[l+'2'] = l+'1'
    for w in ws: sv[w[0]] = w[0]
    nm = "P_" + "_".join(f"{w[0]}:{w[1]}/{w[2]}{'X' if w[3] else '='}" for w in ws) + f"_g:{gu}{gv}"
    return Host(nm, V, A, R, sv, [w[0] for w in ws])

if __name__ == "__main__":
    MAXLEN = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    NW = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    L = 'abcde'
    hosts = words = bricks = 0
    t0 = time.time()
    def run_host(H):
        global words, bricks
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
                ws_ = " ".join((a if e>0 else a+"~") for a,e in w)
                xt = sum(xsig.values())
                tag = "*** FULL CANDIDATE ***" if xt == 0 else "brick-but-sigma"
                print(tag, H.name, flush=True)
                print("   ", ws_, flush=True)
                print("    End*", {k:v for k,v in endp.items() if v},
                      "X->sX", {k:v for k,v in xsig.items() if v}, flush=True)

    if NW == 1:
        # fix w1 in-vertex = 'a' (pentagon rotation symmetry)
        for wout in L:
            for cr in (True, False):
                for gu, gv in itertools.product(L, repeat=2):
                    H = build5([('w1','a',wout,cr)], (gu,gv))
                    if H.check_gentle() or findim(H) is None: continue
                    hosts += 1
                    run_host(H)
    else:
        for wout1 in L:
            for w2in, wout2 in itertools.product(L, repeat=2):
                for cr1, cr2 in itertools.product((True,False),repeat=2):
                    for gu, gv in itertools.product(L, repeat=2):
                        H = build5([('w1','a',wout1,cr1),('w2',w2in,wout2,cr2)], (gu,gv))
                        try:
                            if H.check_gentle() or findim(H) is None: continue
                        except Exception:
                            continue
                        hosts += 1
                        run_host(H)
    print(f"hosts {hosts}, anti-balanced {words}, bricks(far0) {bricks}, {time.time()-t0:.0f}s", flush=True)
