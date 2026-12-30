"""Bounded GF(2) discriminator: all simple syzygies and cosyzygies."""
import argparse,json,time
from pathlib import Path
from importlib.metadata import version
import qpa
import sympy as sp
p=argparse.ArgumentParser()
p.add_argument('--compute-corner',action='store_true')
p.add_argument('--output-dir',type=Path,default=Path('data/cartan-determinant-proof/finite-syzygy-graded-corner'))
args=p.parse_args()
out=args.output_dir
out.mkdir(parents=True,exist_ok=True)
f=qpa.Field.prime(2); q=qpa.Quiver(['v'],[('v','v','x'),('v','v','y')]); path=qpa.PathAlgebra(f,q)
x=path.generator('x'); y=path.generator('y'); R=path.quotient([x*x,y*y*y,y*x-x*y*y]); A=R.adr_algebra().algebra
mods=list(A.indecomposable_projectives()); names=[f'P{i}' for i in range(4)]
def add(m,name):
 if m.is_zero:return
 for a in m.decompose():
  if not any(a.isomorphic_to(b) for b in mods):
   mods.append(a);names.append(name)
for i,s in enumerate(A.simple_modules()):
 for j in range(5):add(s.nth_syzygy(j) if j else s,f'Omega^{j} S{i}')
for i,m in enumerate(A.indecomposable_injectives()):add(m,f'I{i}')
for i,s in enumerate(A.simple_modules()):
 m=s
 for j in range(1,6):
  m=m.injective_envelope().cokernel()
  if m.is_zero:break
  add(m,f'cosyzygy^{j} S{i}')
 else:raise AssertionError('nonterminated injective resolution')
objects=[{'name':n,'dimension_vector':m.dimension_vector} for n,m in zip(names,mods)]
dim=sum(m.hom_dimension_to(n) for m in mods for n in mods)
payload={'field':'GF(2)','engine':f'qpa-rust {version("qpa-rust")}', 'objects':objects,'endomorphism_dimension':dim}
print(json.dumps({'field':payload['field'],'objects':len(objects),'endomorphism_dimension':dim}),flush=True)
(out/'two-sided-pilot.json').write_text(json.dumps(payload,indent=2)+'\n')
if args.compute_corner:
 assert len(mods)<=24 and dim<=1000
 start=time.monotonic(); end=qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(mods);G=end.algebra
 assert not end.relations_may_be_incomplete
 print('presentation seconds',time.monotonic()-start,flush=True)
 (out/'Gamma-two-sided-GF2.txt').write_text(G.qpa_text())
 layers=[m.radical_series() for m in G.indecomposable_projectives()[:4]]
 t=sp.Symbol('t'); C=sp.Matrix([[sum(layer[j]*t**r for r,layer in enumerate(ls)) for j in range(4)] for ls in layers]); D=sp.expand(C.det())
 assert C.subs(t,1)==sp.Matrix(A.cartan_matrix()).T
 payload.update({'Gamma_presentation_incomplete':end.relations_may_be_incomplete,'Gamma_first_four_projective_radical_layers':layers,'B_graded_Cartan':[[str(x) for x in row] for row in C.tolist()],'B_graded_determinant':str(D)})
 (out/'two-sided-result-GF2.json').write_text(json.dumps(payload,indent=2)+'\n')
 print('corner determinant',D,flush=True)
