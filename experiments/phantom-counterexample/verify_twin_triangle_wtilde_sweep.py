# P58 stratum: full w-attachment family over the twin-triangle sheet structure.
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skewgroup_band_words import Host, enumerate_bands, analyze

TRI = {'x': ('a','b'), 'y': ('b','c'), 'z': ('c','a')}

def mk_host(w1in, w1out, cr1, w2in, w2out, cr2):
    # w?in: vertex letter or None (arrow v->w on each sheet); w?out: w->v
    V = [l+s for l in 'abc' for s in ('1','2')] + ['w1','w2']
    A = {}
    R = []
    for s in ('1','2'):
        for n,(u,v) in TRI.items():
            A[n+s] = (u+s, v+s)
        R += [('x'+s,'y'+s),('y'+s,'z'+s),('z'+s,'x'+s)]
    def attach(w, vin, vout, cross, tag):
        if vin:
            for s in ('1','2'): A[f'i{tag}{s}'] = (vin+s, w)
        if vout:
            for s in ('1','2'): A[f'o{tag}{s}'] = (w, vout+s)
        if vin and vout:
            if cross: R.extend([(f'i{tag}1', f'o{tag}2'), (f'i{tag}2', f'o{tag}1')])
            else:     R.extend([(f'i{tag}1', f'o{tag}1'), (f'i{tag}2', f'o{tag}2')])
    attach('w1', w1in, w1out, cr1, '1')
    attach('w2', w2in, w2out, cr2, '2')
    sv = {}
    for l in 'abc':
        sv[l+'1'] = l+'2'; sv[l+'2'] = l+'1'
    sv['w1'] = 'w1'; sv['w2'] = 'w2'
    name = f"w1:{w1in}/{w1out}/{'X' if cr1 else '='}_w2:{w2in}/{w2out}/{'X' if cr2 else '='}"
    return Host(name, V, A, R, sv, ['w1','w2'])

def findim(H, bound=200000):
    # count nonzero paths (monomial algebra): path nonzero iff no length-2 relation subword
    Rset = H.R
    total = len(H.V)
    frontier = [(a,) for a in H.A]
    total += len(frontier)
    while frontier:
        nxt = []
        for p in frontier:
            last = p[-1]
            for b,(s,t) in H.A.items():
                if s == H.A[last][1] and (last,b) not in Rset:
                    nxt.append(p+(b,))
        total += len(nxt)
        if total > bound or (nxt and len(nxt[0]) > 40): return None
        frontier = nxt
    return total

opts = [None,'a','b','c']
if __name__ == "__main__":
    count = 0; interesting = []
    for w1in, w1out, w2in, w2out in itertools.product(opts, repeat=4):
        if not (w1in or w1out): continue
        if not (w2in or w2out): continue
        crs1 = [True, False] if (w1in and w1out) else [True]
        crs2 = [True, False] if (w2in and w2out) else [True]
        for cr1 in crs1:
            for cr2 in crs2:
                H = mk_host(w1in, w1out, cr1, w2in, w2out, cr2)
                if H.check_gentle(): continue
                d = findim(H)
                if d is None: continue
                count += 1
                bands = enumerate_bands(H, 14)
                hits = []
                for w in bands:
                    r = analyze(H, w)
                    if r: hits.append((w, r))
                if hits:
                    nontriv = [(w, r) for (w, r) in hits if any(r['coeff'].values())]
                    interesting.append((H.name, len(bands), len(hits), len(nontriv)))
                    print(H.name, f"bands:{len(bands)} classhits:{len(hits)} anti-balanced-nonzero:{len(nontriv)}", flush=True)
                    for w, r in (nontriv if nontriv else hits)[:4]:
                        ws = " ".join((a if e > 0 else a + "~") for a, e in w)
                        print("    ", ws, "coeff:", {k: v for k, v in r['coeff'].items() if v}, flush=True)
    print(f"TOTAL hosts (gentle, finite): {count}; hosts with class-hits: {len(interesting)}", flush=True)
