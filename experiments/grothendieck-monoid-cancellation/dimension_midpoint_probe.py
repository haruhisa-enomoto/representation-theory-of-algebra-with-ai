"""Exact midpoint membership on existing certified finite-type dimension data.
No algebra/module operation is recomputed; results inherit the source census.
Run from repository root; the output states the narrow midpoint-only scope.
"""
import hashlib,platform
import json,itertools,time
from functools import lru_cache
from pathlib import Path
start=time.monotonic()
source=Path("data/grothendieck-monoid-cancellation/markov_fiber_census_f2.json")
assert hashlib.sha256(source.read_bytes()).hexdigest()=="4180142b7610ee4c0e8f63c7049bee4ff0fbf0fd2fe33f3694a5b5fe18f589b7", "Source census changed; re-establish the stated input scope before reuse"
data=json.loads(source.read_text())
assert len(data["rows"])==65

counts=dict(classes=0,targets=0,holes=0)
holes=[]
for row in data["rows"]:
 dims=[tuple(v) for v in row["indecomposable_dimensions"]]
 for mask in row["torsion_free_class_masks"]:
  gens=tuple(sorted(set(d for i,d in enumerate(dims) if mask>>i&1),key=lambda d:(sum(d),d)))
  counts["classes"]+=1
  @lru_cache(None)
  def member(v):
   if not any(v):return True
   return any(all(a<=b for a,b in zip(g,v)) and member(tuple(b-a for a,b in zip(g,v))) for g in gens)
  targets=set()
  for a,b in itertools.combinations_with_replacement(gens,2):
   total=tuple(x+y for x,y in zip(a,b))
   if all(x%2==0 for x in total):targets.add(tuple(x//2 for x in total))
  for target in targets:
   counts["targets"]+=1
   if not member(target):
    counts["holes"]+=1;holes.append(dict(case=row["case"],opposite=row["opposite"],mask=mask,target=target,generators=gens,config=row["config"]))
 print(row["case"],row["opposite"],counts,flush=True)
assert counts["classes"]==8652
result=dict(input_sha256=hashlib.sha256(Path("data/grothendieck-monoid-cancellation/markov_fiber_census_f2.json").read_bytes()).hexdigest(),python=platform.python_version(),algebra_sides=len(data["rows"]),scope="Midpoints of pairs of indecomposable dimension vectors, all 8652 stored class-side pairs over GF(2)",counts=counts,holes=holes,seconds=time.monotonic()-start)
Path("data/grothendieck-monoid-cancellation/dimension_midpoint_probe.json").write_text(json.dumps(result,indent=2))
print(json.dumps(result))
