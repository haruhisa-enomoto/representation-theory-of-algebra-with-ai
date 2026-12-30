"""Exact root-lattice certificate, not an algebra/module computation.

Checks four Coxeter drift identities and seventeen weighted-height seeds.
The mathematical note proves realization and transport independently.
"""
import json
import platform
from datetime import datetime
from pathlib import Path

VERTICES = ('a', 'b', 'c', 'd', 'y', 'z', 'w', 'x')
EDGES = ((0, 1), (1, 2), (3, 2), (3, 4), (4, 5), (5, 6), (7, 3))
ORDER = (0, 7, 1, 3, 2, 4, 5, 6)
DELTA = (1, 2, 3, 4, 3, 2, 1, 2)
WEIGHTS = (1, 1, 2, -1, 2, 1, 1, 1)
ADJ = tuple(tuple(v if u == i else u for u, v in EDGES if i in (u, v)) for i in range(8))
SEEDS = (('w',0),('w',2),('a',1),('a',0),('a',2),('w',5),('w',4),('b',2),
         ('a',4),('a',6),('w',9),('w',8),('w',10),('a',9),('a',8),('d',2),('b',8))
MULTIPLIERS = {'a':1, 'w':1, 'b':2, 'd':1}
PERIODS = {'a':12, 'w':12, 'b':12, 'd':3}

def reflect(v, i):
    out = list(v)
    out[i] = sum(v[j] for j in ADJ[i]) - v[i]
    return tuple(out)

def coxeter(v):
    for i in ORDER:
        v = reflect(v, i)
    return v

def iterate(v, n):
    for _ in range(n):
        v = coxeter(v)
    return v

def path_root(i):
    v = [0] * 8
    v[i] = 1
    for u in ORDER:
        for a,b in EDGES:
            if a == u:
                v[b] += v[a]
    return tuple(v)

def height(v):
    return sum(a*b for a,b in zip(WEIGHTS,v))

def main():
    arrows = set(EDGES)
    for i in ORDER:
        assert all(v != i for _,v in arrows), ('not a source', i)
        arrows = {(v,u) if u == i else (u,v) for u,v in arrows}
    assert arrows == set(EDGES)
    assert all(reflect(DELTA,i) == DELTA for i in range(8))
    assert height(DELTA) == 16
    drifts = []
    for name,p in PERIODS.items():
        root = path_root(VERTICES.index(name))
        end = iterate(root,p)
        assert end == tuple(a+b for a,b in zip(root,tuple(MULTIPLIERS[name]*d for d in DELTA)))
        drifts.append({'vertex':name,'period':p,'root':root,'end':end})
    rows = []
    for index,(name,r) in enumerate(SEEDS,1):
        expected = index if index <= 16 else 24
        v = iterate(path_root(VERTICES.index(name)),r)
        assert min(v)>=0 and height(v)==expected
        assert iterate(v,PERIODS[name]) == tuple(a+b for a,b in zip(v,tuple(MULTIPLIERS[name]*d for d in DELTA)))
        rows.append({'length':expected,'vertex':name,'iterate':r,'root':v,'period':PERIODS[name],'length_step':16*MULTIPLIERS[name]})
    e_d = tuple(int(i==3) for i in range(8))
    assert coxeter(e_d) == tuple(int(i==7) for i in range(8))
    out={'date':datetime.now().astimezone().isoformat(timespec='seconds'), 'agent':'Codex',
         'python':platform.python_version(),'vertices':VERTICES,'arrows':EDGES,'source_order':ORDER,
         'delta':DELTA,'weights':WEIGHTS,'drifts':drifts,'seeds':rows,
         'scope':'Four exact integer drift identities and seventeen seeds; realization is proved in the note.'}
    path=Path('data/no-gap-indecomposable-lengths/affine-e7-bridge-lengths.json')
    path.write_text(json.dumps(out,indent=2)+'\n')
    print('PASS: four drift identities; seventeen seeds covering all positive integers by proved drifts; source order; fixed delta; simple transport.')
    for row in rows:
        print(row['length'],row['vertex'],row['iterate'],row['root'],row['period'])
    print(path)

if __name__ == '__main__':
    main()
