"""One fixed Kronecker observation; no module-family enumeration."""
from pathlib import Path
import hashlib,importlib.metadata,itertools,json
import qpa
ROOT=Path(__file__).resolve().parents[2]
names=["Sa","Sb","R0","Rinf"];dims=[[1,0],[0,1],[1,1],[1,1]]
def compute(field):
 p=qpa.PathAlgebra(field,qpa.Quiver(["a","b"],[("a","b","x"),("a","b","y")]))
 a=p.quotient([])
 mods=[a.module_from_integer_matrices(d,[] if i<2 else [("x",[[int(i==2)]]),("y",[[int(i==3)]])]) for i,d in enumerate(dims)]
 hom=[[len(m.hom_basis_to(n) or []) for n in mods] for m in mods]
 return mods,hom
mods,hom=compute(qpa.Field.prime(2))
assert hom==[[1,0,0,0],[0,1,1,1],[1,0,1,0],[1,0,0,1]]
def cuts(mods):
 rows=[];comparisons=0
 def index(m):
  if m.is_zero:return -1
  found=[i for i,x in enumerate(mods) if x.isomorphic_to(m)]
  assert len(found)==1
  return found[0]
 for m in mods:
  incs=m.all_submodules().flattened
  row=[]
  for f in incs:
   assert not f.source.hom_basis_to(f.cokernel())
   row.append([index(f.source),index(f.cokernel())])
  for f,g in itertools.product(incs,repeat=2):
   actual=f.intersection(g)[2].source.dimension_vector==f.source.dimension_vector
   assert actual==all(a<=b for a,b in zip(f.source.dimension_vector,g.source.dimension_vector))
   comparisons+=1
  rows.append(sorted(row))
 return rows,comparisons
subs,pairs=cuts(mods)
mods5,hom5=compute(qpa.Field.prime(5));assert hom5==hom and cuts(mods5)==(subs,pairs)
assert compute(qpa.Field.rational())[1]==hom
def right(s):return sum(1<<j for j in range(4) if all(hom[i][j]==0 for i in range(4) if s>>i&1))
def left(s):return sum(1<<i for i in range(4) if all(hom[i][j]==0 for j in range(4) if s>>j&1))
ts=[s for s in range(16) if left(right(s))==s]
assert ts==[0,1,2,5,9,13,15]
def d(i):return [0,0] if i<0 else dims[i]
tr={}
for t in ts:
 row=[]
 for i in range(4):
  choices=[j for j,k in subs[i] if j>=0 and t>>j&1]
  row.append(-1 if not choices else max(choices,key=lambda j:sum(d(j))))
 tr[t]=row
def obs(t):return tuple(v for j in tr[t] for v in d(j))
for t,u in itertools.product(ts,repeat=2):
 assert (t&u==t)==all(a<=b for a,b in zip(obs(t),obs(u)))
covers=[[t,u] for t,u in itertools.product(ts,repeat=2) if t!=u and t&u==t
 and not any(t!=v!=u and t&v==t and v&u==v for v in ts)]
degree={t:sum(t in edge for edge in covers) for t in ts}
assert degree=={0:2,1:3,2:2,5:2,9:2,13:3,15:2}
out=dict(backend="source-faithful qpa-rust",version=importlib.metadata.version("qpa-rust"),
 fields=["GF(2)","GF(5)","Q"],right_modules=True,arrows=[["a","b","x"],["a","b","y"]],
 relations=[],names=names,dimensions=dims,arrow_scalars_R0=[1,0],arrow_scalars_Rinf=[0,1],
 hom=hom,submodules_and_quotients=subs,actual_submodule_order_pairs_per_finite_field=pairs,
 shadow_masks=ts,covers=covers,degrees=degree,trace_ids=tr,actual_observation_order_pairs=49)
dest=ROOT/"data/ringel-brick-chain-filtrations/kronecker_observation_not_torsion_lattice.json"
dest.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
print("sha256",hashlib.sha256(dest.read_bytes()).hexdigest())
