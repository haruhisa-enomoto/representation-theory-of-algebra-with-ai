"""Check the exact formula for Ext between x=1 objects of a two-leaf algebra with x=1 coverage:
e((1,m),(1,m')) = #strictly lower cells of the rectangles (rows>m_i, cols<=m'_i) - dim(projection of N)
                  + #{i: m'_i > m_i diagonal cells} - [1 if some m'_i > m_i],
where rectangle cells with row<=col other than those counted do not occur for |m'-m|<=1; in general
the scalar contributes one extra rank when some m'_i>m_i.  Compared against the engine at random points.
python verify_x1.py h1 h2 nsamples"""
import sys
h1, h2, NS = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
import numpy as np, probe
from probe import PR, rank
sys.argv = ['rand.py', str(h1), str(h2), '1', 'g', '1']
import rand

def formula(mats, m, mp):
    # evaluation S -> prod_i Hom(T_{m'_i}, H_i/T_{m_i}) at graded positions: entries rows>m_i, cols<=m'_i
    rows = []
    for b in mats:
        v = []
        for i, (h, off) in enumerate(((h1, 0), (h2, h1))):
            blk = b[off:off + h, off:off + h]
            v.append(blk[m[i]:, :mp[i]].flatten())
        rows.append(np.concatenate(v) % PR)
    M = np.array(rows, dtype=np.int64)
    tgt = sum(mp[i] * ((h1, h2)[i] - m[i]) for i in range(2))
    return tgt - (rank(M.copy()) if M.size else 0)

tested = bad = nalg = 0
k = 0
for w in range(1, len(rand.POS) + 1):
    for I1 in probe.staircases(h1):
        for I2 in probe.staircases(h2):
            for rep in range(NS):
                k += 1
                mats = rand.make((w, I1, I2, 4242000 + k))
                P = probe.Problem(h1, h2, mats)
                if probe.x1_ok(P):
                    continue
                nalg += 1
                pts = [(m1, m2) for m1 in range(h1 + 1) for m2 in range(h2 + 1)]
                rng = np.random.default_rng(k)
                for _ in range(25):
                    m = pts[rng.integers(len(pts))]; mp = pts[rng.integers(len(pts))]
                    if m == (0, 0) or mp == (0, 0):
                        continue
                    e_engine = P.e((1,) + m, (1,) + mp)
                    e_formula = formula(mats, m, mp)
                    tested += 1
                    if e_engine != e_formula:
                        bad += 1
                        if bad <= 5: print('MISMATCH', m, mp, e_engine, e_formula)
print(f'({h1},{h2}): algebras with x=1 coverage {nalg}; pairs tested {tested}; mismatches {bad}')
