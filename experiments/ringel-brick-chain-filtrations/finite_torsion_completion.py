"""Small exact A3 certificate for finite completion of torsion observations.
Right modules over GF(5); every module operation uses source-faithful QPA.
The host enumerates the 14 torsion classes from their Hom-orthogonal closure.
Trace dimension vectors identify actual torsion parts here: each indecomposable
is thin, so it has at most one submodule of a given dimension vector.
"""
import qpa,sys,itertools,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'lib'))
from ar_knitting_qpa import knit_indecomposables
A=qpa.PathAlgebra(qpa.Field.prime(5),qpa.Quiver(['1','2','3'],[('1','2','a'),('2','3','b')]))
r=knit_indecomposables(A,expected_count=6)
assert r.complete
mods=sorted(r.modules,key=lambda m:tuple(m.dimension_vector))
dims=[m.dimension_vector for m in mods]
n=len(mods); full=(1<<n)-1
h=[[len(x.hom_basis_to(y) or []) for y in mods] for x in mods]
def ids(mask):return [i for i in range(n) if mask>>i&1]
def right(mask):return sum(1<<j for j in range(n) if all(h[i][j]==0 for i in ids(mask)))
def left(mask):return sum(1<<i for i in range(n) if all(h[i][j]==0 for j in ids(mask)))
def close(mask):return left(right(mask))
tors=[t for t in range(1<<n) if close(t)==t]
assert len(tors)==14
traces={}
for t in tors:
    g=qpa.MatrixModule.direct_sum([mods[i] for i in ids(t)]) if t else None
    traces[t]=[]
    for i,m in enumerate(mods):
        if g:
            inc=g.right_fac_approximation(m)
            assert inc.is_injective
            assert not inc.source.hom_basis_to(inc.cokernel())
            vector=tuple(inc.source.dimension_vector)
        else:
            vector=(0,0,0)
        assert (vector==tuple(m.dimension_vector)) == bool(t>>i&1)
        traces[t].append(vector)
    for m,trace in zip(mods,traces[t]):
        assert all(0<=x<=y for x,y in zip(trace,m.dimension_vector))
covers=[]
labels=[set() for m in mods]
for u in tors:
 for t in tors:
  if u!=t and u&t==u and not any(v!=u and v!=t and u&v==u and v&t==v for v in tors):
   bs=ids(t & right(u)); assert len(bs)==1
   b=bs[0]; covers.append((u,t,b))
   for i in range(n):
    if traces[u][i]!=traces[t][i]:labels[i].add(b)
start={dims.index([1,1,0]),dims.index([0,1,1])}
selected=set(start)
while True:
 more=selected|set().union(*(labels[i] for i in selected))
 if more==selected:break
 selected=more
assert len(selected)==5 and dims.index([1,1,1]) not in selected
keys=lambda selection:{t:tuple(traces[t][i] for i in sorted(selection)) for t in tors}
def verify(selection):
 key=keys(selection)
 errors=[]
 for a in tors:
  for b in tors:
   if key[a]!=key[b]:continue
   for c in tors:
    if key[a&c]!=key[b&c] or key[close(a|c)]!=key[close(b|c)]:errors.append((a,b,c))
 return key,errors
old,old_errors=verify(start);new,new_errors=verify(selected)
assert old_errors and not new_errors
out=dict(field='GF(5)',dimensions=dims,hom=h,torsion_classes=tors,covers=covers,
 trace_dimensions={str(t):traces[t] for t in tors},brick_labels=[sorted(s) for s in labels],
 starting_summands=sorted(start),completed_summands=sorted(selected),
 original_parts=len(set(old.values())),completed_parts=len(set(new.values())),
 original_congruence_failure=old_errors[0],completed_congruence_failures=len(new_errors))
dest=ROOT/'data/ringel-brick-chain-filtrations/finite_torsion_completion.json'
dest.parent.mkdir(parents=True,exist_ok=True)
dest.write_text(json.dumps(out,indent=2)+'\n')
print({k:v for k,v in out.items() if k not in ('hom','trace_dimensions','torsion_classes','covers')})
