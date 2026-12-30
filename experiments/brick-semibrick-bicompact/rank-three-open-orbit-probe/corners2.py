"""Region shapes for E-finite two-leaf members drawn from the random and small-integer families.
python corners2.py h1 h2 nsamples"""
import sys, json, collections, itertools
h1, h2, NS = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
import numpy as np, probe
sys.argv = ['smallint.py', str(h1), str(h2), '1', '1']
import smallint
sys.argv = ['rand.py', str(h1), str(h2), '1', 'g', '1']
import rand

def algebras():
    # small-integer members
    for seed in range(NS):
        rng = np.random.default_rng(seed)
        w = int(rng.integers(1, len(smallint.POS) + 1))
        vecs = [np.ones(len(smallint.POS), dtype=np.int64)] if rng.random() < 0.5 else []
        while len(vecs) < w:
            vecs.append(rng.integers(-1, 3, size=len(smallint.POS)))
        I1 = smallint.ST1[rng.integers(len(smallint.ST1))]; I2 = smallint.ST2[rng.integers(len(smallint.ST2))]
        h = h1 + h2; gens = []
        for v in vecs:
            m = np.zeros((h, h), dtype=np.int64)
            for (r, c), val in zip(smallint.POS, v): m[r, c] = val
            if m.any(): gens.append(m)
        gens += [probe.unit(h, r, c) for (r, c) in I1] + [probe.unit(h, h1 + r, h1 + c) for (r, c) in I2]
        N = probe.generated_algebra(gens, h)
        yield ('sint', seed), [np.eye(h, dtype=np.int64)] + [b.reshape(h, h) for b in N]
    # generic members
    k = 0
    for w in range(1, len(rand.POS) + 1):
        for I1 in probe.staircases(h1):
            for I2 in probe.staircases(h2):
                k += 1
                yield ('rand', k), rand.make((w, I1, I2, 777000 + k))

pat = collections.Counter(); ex = {}
nfin = 0
for name, mats in algebras():
    P = probe.Problem(h1, h2, mats)
    if probe.x1_ok(P) or probe.box_failures(P, 3):
        continue
    res = probe.close_chambers(P)
    if not res['closed']:
        print('UNRESOLVED', name); continue
    nfin += 1
    rays = set(res['rays'])
    for a1 in range(h1):
        for a2 in range(h2):
            c = {(e1, e2): (1, a1 + e1, a2 + e2) for e1 in (0, 1) for e2 in (0, 1)}
            order = [((0,0),(1,1)), ((1,1),(0,0)), ((0,0),(1,0)), ((1,0),(0,0)), ((0,0),(0,1)), ((0,1),(0,0)),
                     ((1,0),(0,1)), ((0,1),(1,0)), ((1,0),(1,1)), ((1,1),(1,0)), ((0,1),(1,1)), ((1,1),(0,1))]
            key = tuple(P.e(c[u], c[v]) for u, v in order)
            inside = tuple(sorted((g[0], g[1] - a1 * g[0], g[2] - a2 * g[0]) for g in rays
                                  if g[0] > 1 and 0 <= g[1] - a1 * g[0] <= g[0] and 0 <= g[2] - a2 * g[0] <= g[0]))
            pat[key, inside] += 1
            ex.setdefault((key, inside), (name, a1, a2, len(mats)))
print(f'({h1},{h2}) E-finite members: {nfin}; distinct region shapes: {len(pat)}')
print('corner Ext order: e(00,11) e(11,00) | e(00,10) e(10,00) | e(00,01) e(01,00) | e(10,01) e(01,10) | e(10,11) e(11,10) | e(01,11) e(11,01)')
for (key, inside), v in sorted(pat.items(), key=lambda t: -t[1]):
    print(key, 'interior rays (x, m1-a1 x, m2-a2 x):', inside, ' count', v, ' e.g.', ex[key, inside])
