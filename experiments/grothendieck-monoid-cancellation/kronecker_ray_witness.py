"""Exact finite checks for the Kronecker ray construction.
Run from the repository root with uv run python experiments/grothendieck-monoid-cancellation/kronecker_ray_witness.py.
Right modules, row matrices, arrows 1 -> 2; qpa is the source-faithful backend.
The all-field theorem is proved in the accompanying note, not by enumeration.
"""
import itertools,json,importlib.metadata,platform
from pathlib import Path
import qpa
rows=[]
for p in (2,3):
 field=qpa.Field.prime(p)
 Q=qpa.Quiver(["1","2"],[("1","2",a) for a in ("a","b","c")])
 A=qpa.PathAlgebra(field,Q)
 for n in (2,3):
  I=[[int(i==j) for j in range(n)] for i in range(n)]
  C=[[int(j==(i+1)%n) for j in range(n)] for i in range(n)]
  E=[[int(i==j==0) for j in range(n)] for i in range(n)]
  M=A.module_from_integer_matrices([n,n],[("a",I),("b",C),("c",E)])
  end=A.hom(M,M).dimension
  assert end==1,(p,n,end)
  homs=[]
  for triple in itertools.product(range(p),repeat=3):
   X=A.module_from_integer_matrices([1,1],[(a,[[v]]) for a,v in zip(("a","b","c"),triple)])
   h=A.hom(X,M).dimension
   assert h==(n if triple==(0,0,0) else 0),(p,n,triple,h)
   homs.append(dict(arrows=triple,hom_dimension=h))
  S1,S2=A.simple_modules()
  assert A.hom(S1,M).dimension==0
  rows.append(dict(field=p,n=n,matrices=dict(a=I,b=C,c=E),endomorphism_dimension=end,source_simple_hom_dimension=0,dimension_11_homs=homs))
field=qpa.Field.prime(2)
Q=qpa.Quiver(["1","2"],[("1","2",a) for a in ("a","b")])
A=qpa.PathAlgebra(field,Q)
M=A.module_from_integer_matrices([2,2],[("a",[[1,0],[0,1]]),("b",[[0,1],[1,1]])])
assert A.hom(M,M).dimension==2
assert A.hom(A.simple_modules()[0],M).dimension==0
tame_homs=[]
for pair in itertools.product(range(2),repeat=2):
 X=A.module_from_integer_matrices([1,1],[(a,[[v]]) for a,v in zip(("a","b"),pair)])
 h=A.hom(X,M).dimension
 assert h==(2 if pair==(0,0) else 0)
 tame_homs.append(dict(arrows=pair,hom_dimension=h))
result=dict(tame_Gf2=dict(matrices=dict(a=[[1,0],[0,1]],b=[[0,1],[1,1]]),endomorphism_dimension=2,dimension_11_homs=tame_homs),scope="All dimension-(1,1) integer-matrix presentations over GF(2), GF(3), against M_2 and M_3; no assertion of arbitrary-field computational coverage",python=platform.python_version(),qpa=importlib.metadata.version("qpa-rust"),rows=rows)
Path("data/grothendieck-monoid-cancellation/kronecker_ray_witness.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(dict(rows=len(rows),dimension_11_hom_checks=sum(len(r["dimension_11_homs"]) for r in rows),qpa=result["qpa"])))
