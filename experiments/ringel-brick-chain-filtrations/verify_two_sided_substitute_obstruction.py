"""Verify the saved fixed-witness certificate; no family or length search."""
from pathlib import Path
import hashlib,itertools,json
root=Path(__file__).resolve().parents[2]
path=root/"data/ringel-brick-chain-filtrations/two_sided_substitute_obstruction.json"
raw=path.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="0488124243e094f57c7fdaa19b93b4608d83a22f6fd80c537cd6acce8715f0eb"
d=json.loads(raw);defs=d["definitions"];names=[v["name"] for v in defs];ix={v:i for i,v in enumerate(names)}
hom=d["hom"];subs=d["submodules_and_quotients"];ts=d["shadow_masks"]
tr={int(k):v for k,v in d["trace_ids"].items()};part={int(k):v for k,v in d["quotient_partition"].items()}
ext={int(k):v for k,v in d["extended_masks"].items()};n=len(defs);full=(1<<n)-1
assert n==25 and len(ts)==13 and len(set(part.values()))==9
rm=[sum(1<<j for j in range(n) if hom[i][j]==0) for i in range(n)]
lm=[sum(1<<i for i in range(n) if hom[i][j]==0) for j in range(n)]
def orth(s,masks):
 r=full
 for i in range(n):
  if s>>i&1:r&=masks[i]
 return r
def close(s):return orth(orth(s,rm),lm)
closed={close(0)};pending=list(closed)
while pending:
 u=pending.pop()
 for i in range(n):
  v=close(u|(1<<i))
  if v not in closed:closed.add(v);pending.append(v)
assert closed==set(ext.values())
assert close(1<<ix["Sa"])==ext[1]
assert close(1<<ix["Cx"])==ext[133]
def dim(i):return [0,0] if i<0 else defs[i]["dim"]
for t,i in itertools.product(ts,range(n)):
 candidates=[j for j,k,solid in subs[i] if j>=0 and ext[t]>>j&1]
 expected=-1 if not candidates else max(candidates,key=lambda j:sum(dim(j)))
 assert tr[t][i]==expected
def join(a,b):return min((v for v in ts if v&a==a and v&b==b),key=int.bit_count)
for a,b,c in itertools.product(ts,repeat=3):
 if part[a]==part[b]:
  assert tr[a][0]==tr[b][0]
  assert part[a&c]==part[b&c] and part[join(a,c)]==part[join(b,c)]
covers=[[a,b] for a,b in itertools.product(ts,repeat=2) if a!=b and a&b==a
 and not any(a!=c!=b and a&c==a and c&b==c for c in ts)]
assert sorted(covers)==sorted([v[:2] for v in d["covers"]])
brick_ids=[ix[v] for v in d["brick_names"]]
retained={j for a,b,j in d["covers"] if part[a]!=part[b]}
changing={j for a,b,j in d["covers"] if tr[a][0]!=tr[b][0]}
assert retained==changing=={0,1,3,4,5,8}
for a,b,j in d["covers"]:
 labels=[r for r,i in enumerate(brick_ids) if ext[b]>>i&1 and orth(ext[a],rm)>>i&1]
 assert labels==[j]
test=[ix[v] for v in d["exact_completion"]]
def obs(t):return tuple(v for i in test for v in dim(tr[t][i]))
for a,b in itertools.product(ts,repeat=2):
 assert (obs(a)==obs(b))==(part[a]==part[b])
 assert (part[a&b]==part[a])==all(v<=w for v,w in zip(obs(a),obs(b)))
for i in range(n):
 if hom[i][i]>1:
  assert any(hom[i][ix[s]] and hom[ix[s]][i] for s in ["Sa","Sb"])
assert tr[1][ix["B"]]==ix["Sa"] and tr[133][ix["B"]]==ix["P_Sb"]
assert all(tr[18][ix[v]]==tr[50][ix[v]] for v in d["compatible_bricks"])
assert part[18]!=part[50]
assert hom[ix["Sb"]][ix["B"]]==hom[ix["Dz"]][ix["B"]]==0
print("PASS: 25 modules, 13 Hom concepts, 2197 congruence triples, 169 exact kernel/order pairs.")
print("The all-dimension two-sided obstruction uses the proof note, not finite enumeration.")
