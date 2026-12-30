# P58h: hunt anti-balanced words with sigma(w) ~ rotation of reverse-inverse(w)
# (curve unoriented-isotopic to sigma-image, orientation flipped -> sigmaX = B(w,1/lam)).
# Discard pure-rotation symmetry (sigmaX iso X). Engine-check the survivors.
import sys, os, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skewgroup_band_words import enumerate_bands, analyze
from verify_twin_triangle_crossconn_sweep import findim
from verify_pentagon_onecross_sweep import build5
from verify_pentagon_twocross_sweep import build6
import skewgroup_band_engine as pl

def sigma_word(H, w):
    out = []
    for a, e in w:
        s, t = H.A[a]
        ss, tt = H.sigma_v[s], H.sigma_v[t]
        b = next(bb for bb, pq in H.A.items() if pq == (ss, tt))
        out.append((b, e))
    return out

def rotations(w):
    return [tuple(w[i:] + w[:i]) for i in range(len(w))]

def revinv(w):
    return [(a, -e) for a, e in reversed(w)]

if __name__ == "__main__":
    MAXLEN = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    L = 'abcde'
    pairs = list(itertools.product(L, repeat=2))
    hostset = []
    for wout in L:
        for cr in (True, False):
            for gi in range(len(pairs)):
                H = build5([('w1','a',pairs[gi][0] if False else wout,cr)],(pairs[gi]))
                hostset.append(H)
            for gi in range(len(pairs)):
                for hi in range(gi, len(pairs)):
                    hostset.append(build6(('a',wout), cr, pairs[gi], pairs[hi]))
    hosts = words = sym = 0
    t0 = time.time()
    seen_names = set()
    for H in hostset:
        if H.name in seen_names: continue
        seen_names.add(H.name)
        if H.check_gentle() or findim(H) is None: continue
        hosts += 1
        V = None
        for w in enumerate_bands(H, MAXLEN):
            r = analyze(H, w)
            if not (r and any(r['coeff'].values())): continue
            words += 1
            sw = tuple(sigma_word(H, w))
            if sw in rotations(list(w)):
                continue  # sigmaX iso X: Ind X decomposes
            if sw not in rotations(revinv(list(w))):
                continue  # generic position: handled by other sweeps
            sym += 1
            if V is None: V = pl.Ver(H)
            CX = V.mk_complex(w)
            if not V.check_d2(CX): continue
            endp = {rho: V.hom_shift(CX, CX, rho) for rho in range(-3, 4)}
            CS = V.mk_complex(w, sigma=True)
            xsig = {rho: V.hom_shift(CX, CS, rho) for rho in range(-3, 4)}
            e0 = endp[0]; far = endp[2]+endp[-2]+endp[3]+endp[-3]
            xt = sum(xsig.values())
            ws_ = " ".join((a if e>0 else a+"~") for a,e in w)
            tag = "*** FULL CANDIDATE ***" if (e0==1 and far==0 and xt==0) else "sym-word"
            print(tag, H.name, flush=True)
            print("   ", ws_, flush=True)
            print("    End*", {k:v for k,v in endp.items() if v},
                  "X->sX", {k:v for k,v in xsig.items() if v}, flush=True)
    print(f"hosts {hosts}, anti-balanced {words}, revinv-symmetric {sym}, {time.time()-t0:.0f}s", flush=True)
