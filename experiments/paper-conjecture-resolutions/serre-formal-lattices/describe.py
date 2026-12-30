import ast, sys
from lattice_sf import _bits, down_masks
from periodic_sf import covers
def describe(up):
    n=len(up); cov=covers(up); down=down_masks(up)
    full=(1<<n)-1
    bottom=[i for i in range(n) if up[i]==full][0]; top=[i for i in range(n) if down[i]==full][0]
    # rank by longest chain from bottom
    rank=[0]*n
    order=sorted(range(n), key=lambda i: bin(down[i]).count('1'))
    for v in order:
        rank[v]=max([rank[a]+1 for a,b in cov if b==v], default=0)
    levels={}
    for v in range(n): levels.setdefault(rank[v],[]).append(v)
    ji=[v for v in range(n) if len([a for a,b in cov if b==v])==1]
    mi=[v for v in range(n) if len([b for a,b in cov if a==v])==1]
    # distributive test: for all x,y,z: x∧(y∨z) == (x∧y)∨(x∧z)
    def meet(a,b):
        c=down[a]&down[b]; return [x for x in _bits(c) if down[x]==c][0]
    def join(a,b):
        c=up[a]&up[b]; return [x for x in _bits(c) if up[x]==c][0]
    dist=all(meet(x,join(y,z))==join(meet(x,y),meet(x,z)) for x in range(n) for y in range(n) for z in range(n))
    # semidistributive
    sd=all((join(x,y)!=join(x,z)) or (join(x,y)==join(x,meet(y,z))) for x in range(n) for y in range(n) for z in range(n)) and \
       all((meet(x,y)!=meet(x,z)) or (meet(x,y)==meet(x,join(y,z))) for x in range(n) for y in range(n) for z in range(n))
    return dict(n=n, levels=[levels[k] for k in sorted(levels)], covers=cov, ji=len(ji), mi=len(mi), distributive=dist, semidistributive=sd)
for fn in sys.argv[1:]:
    for line in open(fn):
        if line.startswith('HIT'):
            parts=line.split(' ',2); rest=parts[2]; up=ast.literal_eval(rest[:rest.index(')')+1])
            d=describe(up)
            print(f"n={d['n']} dist={d['distributive']} semidist={d['semidistributive']} ji={d['ji']} mi={d['mi']} levels={d['levels']}\n   covers={d['covers']}")
