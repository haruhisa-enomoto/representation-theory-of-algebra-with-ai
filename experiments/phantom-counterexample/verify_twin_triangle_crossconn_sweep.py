# P58b: twin triangles + w-attachments + CROSS-SHEET connector pairs.
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skewgroup_band_words import Host, enumerate_bands, analyze

TRI = {'x': ('a','b'), 'y': ('b','c'), 'z': ('c','a')}
TIN = {'a':'z','b':'x','c':'y'}   # triangle in-arrow letter at vertex
TOUT = {'a':'x','b':'y','c':'z'}  # triangle out-arrow letter at vertex

def build(w1in, w1out, cr1, gu, gv, extra_rel_bits):
    # cross pair: g1: gu1 -> gv2, g2: gu2 -> gv1
    V = [l+s for l in 'abc' for s in ('1','2')] + ['w1']
    A = {}; R = []
    for s in ('1','2'):
        for n,(u,v) in TRI.items(): A[n+s] = (u+s, v+s)
        R += [('x'+s,'y'+s),('y'+s,'z'+s),('z'+s,'x'+s)]
    if w1in:
        for s in ('1','2'): A['i'+s] = (w1in+s, 'w1')
    if w1out:
        for s in ('1','2'): A['o'+s] = ('w1', w1out+s)
    if w1in and w1out:
        if cr1: R += [('i1','o2'),('i2','o1')]
        else:   R += [('i1','o1'),('i2','o2')]
    A['g1'] = (gu+'1', gv+'2'); A['g2'] = (gu+'2', gv+'1')
    # free relation slots involving g and i/o arrows; forced: (t_in, g) not in I (t_in zero-succ taken),
    # (g, t_out) not in I (t_out zero-pred taken).  Free slots:
    # (o?, g?) at gu if w1out==gu ; (g?, i?) at gv if w1in==gv
    bits = []
    if w1out == gu:
        bits.append([('o1','g1'),('o2','g2')])   # sigma-pair, one bit
    if w1in == gv:
        bits.append([('g1','i2'),('g2','i1')])   # note: g1 ends on sheet2 -> composes with i2
    chosen = []
    for k, pair in enumerate(bits):
        if extra_rel_bits & (1 << k):
            chosen += pair
    R += chosen
    sv = {}
    for l in 'abc':
        sv[l+'1'] = l+'2'; sv[l+'2'] = l+'1'
    sv['w1'] = 'w1'
    name = f"w1:{w1in}/{w1out}/{'X' if cr1 else '='}_g:{gu}->{gv}_rb{extra_rel_bits}"
    return Host(name, V, A, R, sv, ['w1']), len(bits)

def findim(H, bound=200000):
    Rset = H.R; total = len(H.V)
    frontier = [(a,) for a in H.A]; total += len(frontier)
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
count = 0; nz_total = 0
best = []
if __name__ == "__main__":
    for w1in, w1out in itertools.product(opts, repeat=2):
        if not (w1in or w1out): continue
        crs = [True, False] if (w1in and w1out) else [True]
        for cr1 in crs:
            for gu, gv in itertools.product('abc', repeat=2):
                for rb in range(4):
                    H, nbits = build(w1in, w1out, cr1, gu, gv, rb)
                    if rb >= (1 << nbits): continue
                    if H.check_gentle(): continue
                    if findim(H) is None: continue
                    count += 1
                    bands = enumerate_bands(H, 14)
                    for w in bands:
                        r = analyze(H, w)
                        if r and any(r['coeff'].values()):
                            nz_total += 1
                            ws = " ".join((a if e > 0 else a + "~") for a, e in w)
                            best.append((H.name, ws, {k: v for k, v in r['coeff'].items() if v}))
                            print("ANTI-BALANCED HIT", H.name, flush=True)
                            print("   ", ws, "coeff:", best[-1][2], flush=True)
    print(f"hosts: {count}, anti-balanced nonzero hits: {nz_total}", flush=True)
