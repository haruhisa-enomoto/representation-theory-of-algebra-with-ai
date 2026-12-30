"""Saved-certificate checks for the single four-module witness."""
from pathlib import Path
import hashlib,itertools,json
root=Path(__file__).resolve().parents[2]
raw=(root/"data/ringel-brick-chain-filtrations/kronecker_observation_not_torsion_lattice.json").read_bytes()
assert hashlib.sha256(raw).hexdigest()=="f1898bccd4ab71e6eb298deff04e2a8e543ecd6a9dede153bd1e1a701878f6c7"
d=json.loads(raw);hom=d["hom"];ts=d["shadow_masks"];dims=d["dimensions"]
assert d["names"]==["Sa","Sb","R0","Rinf"] and dims==[[1,0],[0,1],[1,1],[1,1]]
assert hom==[[1,0,0,0],[0,1,1,1],[1,0,1,0],[1,0,0,1]]
def orth(s,transpose=False):
 return sum(1<<j for j in range(4) if all(
  (hom[j][i] if transpose else hom[i][j])==0 for i in range(4) if s>>i&1))
assert ts==[s for s in range(16) if orth(orth(s),True)==s]==[0,1,2,5,9,13,15]
tr={int(t):row for t,row in d["trace_ids"].items()}
def dim(i):return [0,0] if i<0 else dims[i]
for t in ts:
 expected=[]
 for i,row in enumerate(d["submodules_and_quotients"]):
  ids=[j for j,k in row if j>=0 and t>>j&1]
  expected.append(-1 if not ids else max(ids,key=lambda j:sum(dim(j))))
 assert tr[t]==expected
def obs(t):return tuple(x for i in tr[t] for x in dim(i))
for t,u in itertools.product(ts,repeat=2):
 assert (t==u)==(obs(t)==obs(u))
 assert (t&u==t)==all(a<=b for a,b in zip(obs(t),obs(u)))
covers=[[t,u] for t,u in itertools.product(ts,repeat=2) if t!=u and t&u==t
 and not any(t!=v!=u and t&v==t and v&u==v for v in ts)]
assert covers==d["covers"]
degree={t:sum(t in e for e in covers) for t in ts}
assert degree=={int(k):v for k,v in d["degrees"].items()}
assert set(degree.values())=={2,3}
print("PASS: four-module certificate, seven Hom concepts, eight covers, 49 actual-order pairs.")
print("Nonrealizability as tors(B) uses the cited Hasse-regularity theorem.")
