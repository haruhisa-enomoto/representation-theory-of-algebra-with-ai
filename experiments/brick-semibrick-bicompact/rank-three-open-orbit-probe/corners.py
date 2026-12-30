"""Ext dimensions between the four corner objects of each region, for E-finite two-leaf members.
python corners.py h1 h2   (partition family, exact)"""
import sys, json, collections
import numpy as np, probe
h1, h2 = int(sys.argv[1]), int(sys.argv[2])
fam = probe.family(h1, h2)
pat = collections.Counter()
worst = 0
for idx, (info, mats) in enumerate(fam):
    P = probe.Problem(h1, h2, mats)
    if probe.x1_ok(P) or probe.box_failures(P, 3):
        continue
    res = probe.close_chambers(P)
    assert res['closed']
    rays = set(res['rays'])
    for a1 in range(h1):
        for a2 in range(h2):
            c = {(e1, e2): (1, a1 + e1, a2 + e2) for e1 in (0, 1) for e2 in (0, 1)}
            E = {}
            for k1, g1 in c.items():
                for k2, g2 in c.items():
                    if k1 != k2:
                        E[k1, k2] = P.e(g1, g2)
            inside = sorted(g for g in rays if g[0] > 1 and a1 * g[0] <= g[1] <= (a1 + 1) * g[0] and a2 * g[0] <= g[2] <= (a2 + 1) * g[0])
            key = (E[(0,0),(1,1)], E[(1,1),(0,0)], E[(0,0),(1,0)], E[(1,0),(0,0)], E[(0,0),(0,1)], E[(0,1),(0,0)],
                   E[(1,0),(0,1)], E[(0,1),(1,0)], E[(1,0),(1,1)], E[(1,1),(1,0)], E[(0,1),(1,1)], E[(1,1),(0,1)])
            pat[key, len(inside)] += 1
            worst = max(worst, max(key))
print(f'({h1},{h2}) max corner Ext dimension over all E-finite members and regions: {worst}')
print('order: e(00,11) e(11,00) | e(00,10) e(10,00) | e(00,01) e(01,00) | e(10,01) e(01,10) | e(10,11) e(11,10) | e(01,11) e(11,01) ; #interior rays : count')
for (k, n), v in sorted(pat.items()):
    print(k, n, ':', v)
