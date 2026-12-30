"""Fixed nine-dimensional test of positive-grade Ext iteration; no search."""
from pathlib import Path
import hashlib,importlib.metadata,json
import qpa
ROOT=Path(__file__).resolve().parents[2]
def algebra(field,op=False):
 arrows=[("a","a","u"),("a","a","v"),("b","b","p"),("b","b","q"),
         ("b","a","c") if op else ("a","b","c")]
 path=qpa.PathAlgebra(field,qpa.Quiver(["a","b"],arrows))
 u,v,p,q,c=[path.generator(x) for x in ["u","v","p","q","c"]]
 rel=[u*u,u*v,v*u,v*v,p*p,p*q,q*p,q*q]
 rel += [p*c-c*u,q*c-c*v] if op else [u*c-c*p,v*c-c*q]
 a=path.quotient(rel);assert a.dimension()=="9"
 return a
rows=[]
for characteristic in [2,5]:
 field=qpa.Field.prime(characteristic)
 for op in [False,True]:
  a=algebra(field,op);projectives=a.indecomposable_projectives()
  for multiplicity in [1,2]:
   dim=[0,multiplicity] if op else [multiplicity,0]
   loopnames=["p","q"] if op else ["u","v"]
   m=a.module_from_integer_matrices(dim,[(s,[[0]*multiplicity for _ in range(multiplicity)]) for s in loopnames])
   hom=[len(m.hom_basis_to(p) or []) for p in projectives]
   ext=[m.ext1(p).dimension for p in projectives]
   expected=[2*multiplicity,0] if op else [0,2*multiplicity]
   assert hom==[0,0] and ext==expected
   rows.append(dict(field=characteristic,opposite=op,multiplicity=multiplicity,
                    Hom_to_projectives=hom,Ext1_to_projectives=ext))
# Exact ordinary-dual seed, as a module, rather than dimension alone.
field=qpa.Field.prime(5)
path=qpa.PathAlgebra(field,qpa.Quiver(["v"],[("v","v","u"),("v","v","vloop")]))
u,v=[path.generator(x) for x in ["u","vloop"]]
r=path.quotient([u*u,u*v,v*u,v*v])
seed=r.simple_modules()[0];dual=seed.star()
assert dual.dimension_vector==[2]
assert all(all(all(str(v).startswith("0 ") for v in row) for row in mat) for mat in dual.arrow_matrices)
out=dict(backend="source-faithful qpa-rust",version=importlib.metadata.version("qpa-rust"),
 algebra="k[u,v]/(u,v)^2 tensor k(a->b)",dimension=9,
 right_modules=True,coefficient_projectives_order=["a","b"],checks=rows,
 ordinary_dual_seed_dimension=2,ordinary_dual_seed_semisimple=True,
 scope="Hom/Ext1 dimensions on both sides for multiplicities 1,2; arbitrary iteration is proved symbolically")
dest=ROOT/"data/higher-double-ext-duality/pure_grade_ext_growth.json"
dest.parent.mkdir(parents=True,exist_ok=True)
dest.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
print("sha256",hashlib.sha256(dest.read_bytes()).hexdigest())
