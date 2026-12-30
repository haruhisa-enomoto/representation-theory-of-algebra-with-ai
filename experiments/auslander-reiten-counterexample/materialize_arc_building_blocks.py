"""Materialize finite ARC building blocks, not the final ARC algebra.

Use --stage relative for the small complex and its degree-eight projective
prefix, or --stage tensor for one enveloping projective with checked actions.
The direct full-resolution route exceeds the current dense memory budget.
"""
import argparse
from datetime import datetime
from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path
import resource
import time
import qpa

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--stage',choices=['relative','tensor'])
parser.add_argument('--output',type=Path)
parser.add_argument('--verify',type=Path)
args=parser.parse_args()
if bool(args.output)==bool(args.verify):parser.error('choose exactly one of --output and --verify')
saved=json.loads(args.verify.read_text()) if args.verify else None
stage=saved['stage'] if saved else args.stage
if stage is None:parser.error('--stage is required for generation')
# Local resource guard, not a mathematical exclusion of another construction.
resource.setrlimit(resource.RLIMIT_AS,(12*1024**3,12*1024**3))
start=time.monotonic();k=qpa.Field.rational()
def report(*a):print(round(time.monotonic()-start,3),*a,flush=True)
def sval(c):return str(c.numerator) if str(c.denominator)=='1' else str(c.numerator)+'/'+str(c.denominator)
def scalar(s):
 f=Fraction(s);return k.element(f.numerator,f.denominator)
def sparse(mats):
 return [[[i,j,sval(c)] for i,row in enumerate(mat) for j,c in enumerate(row) if not c.is_zero] for mat in mats]
def modrec(m):return {'dimension_vector':m.dimension_vector,'arrow_matrices':sparse(m.arrow_matrices)}
def polyrec(p):return [[sval(c),[g.name for g in path.walk_or_vertex()]] for path,c in p.terms]
def maprec(d):return {'source':d.source.projective_description(),'range':d.range.projective_description(),'matrix':[[polyrec(p) for p in row] for row in d.projective_matrix()]}
core=saved['core'] if saved else json.loads(Path('data/auslander-reiten-counterexample/tensor-first-core.json').read_text())

def relative():
 p=qpa.PathAlgebra(k,qpa.Quiver(['e','f'],[('e','e','x'),('e','f','u'),('f','e','t')]))
 x,u,t=[p.generator(n) for n in ['x','u','t']]
 c=p.quotient([x*x,u*t*u-(x*u).scale_left(k.element(3)),t*u*t-(t*x).scale_left(k.element(6))])
 cq=qpa.QuiverAlgebra.from_quotient_algebra(c)
 diag=cq.algebra_as_module_over_enveloping_algebra();env=cq.enveloping_algebra().quotient
 pp=env.indecomposable_projectives()[0];g=pp.minimal_generating_set()[0]
 rel=g.act_by_quotient_element(env.generator('e_op_x')-env.generator('x_op_e'))
 inc=pp.subrepresentation_inclusion([rel]);q=inc.cokernel();assert q.dimension==18
 zero=env.zero_module();mu=None
 for h in pp.hom_basis_to(diag):
  if h.image_module().dimension==9:
   mu=inc.morphism_on_cokernel(zero.zero_map_to(diag),inc.source.zero_map_to(zero),h)
   if mu is not None:break
 assert mu is not None and mu.kernel().dimension==9 and mu.cokernel().dimension==1
 l=diag.finite_complex(1,[mu]);pr=l.projective_resolution()
 records=[]
 for n in range(9):
  d=pr.differential(n)
  assert d.source.projective_description()==([4] if n==0 else [2,3])
  assert d.source.dimension==(16 if n==0 else 48)
  assert pr.homology(n).dimension==([1,9][n] if n<2 else 0)
  if n:
   assert d.compose(pr.differential(n-1)).is_zero and d.top().is_zero
  records.append({'degree':n,'projective':modrec(d.source),'differential':maprec(d),'homology_dimension':pr.homology(n).dimension})
 report('relative complex and projective prefix checked')
 G=[[32,16,16,8],[16,16,8,8],[16,8,16,8],[8,8,8,8]]
 choices=[[(1,1)],[(0,1),(1,0)]];forecast=[]
 arrows=[(core['vertices'].index(s),core['vertices'].index(t)) for s,t,_ in core['arrows']]
 for n in range(9):
  v=[0]*16
  for i in range(n+1):
   for a,b in choices[i>0]:
    for c,d in choices[n-i>0]:
     left,right=2*a+c,2*b+d
     for x in range(4):
      for y in range(4):v[4*x+y]+=G[left][x]*G[right][y]
  entries=sum(v[4*i+s]*v[4*i+t]+v[4*s+i]*v[4*t+i] for i in range(4) for s,t in arrows)
  forecast.append({'degree':n,'dimension_vector':v,'dimension':sum(v),'dense_arrow_entries':entries,'dense_bytes_at_64_per_rational':64*entries})
 assert forecast[8]['dimension']==70656 and forecast[8]['dense_arrow_entries']==2502287360
 return {'relative_module':modrec(q),'multiplication_map':sparse(mu.vertex_matrices),
         'projective_prefix':records,'induced_term_forecast':forecast}

def make_core(rec):
 import re
 p=qpa.PathAlgebra(k,qpa.Quiver(rec['vertices'],[tuple(a) for a in rec['arrows']]))
 rels=[]
 for expression in rec['relations']:
  terms=re.findall(r'\((-?\d+)\)\*([A-Za-z0-9_*^]+)',expression)
  assert '+'.join(f'({c})*{w}' for c,w in terms)==expression
  z=p.zero()
  for coefficient,word in terms:
   term=None
   for factor in word.split('*'):
    name,_,exponent=factor.partition('^')
    for _ in range(int(exponent or 1)):term=p.generator(name) if term is None else term*p.generator(name)
   z+=term.scale_left(k.element(int(coefficient)))
  rels.append(z)
 return p.quotient(rels)

def tensor():
 e=make_core(core);assert int(e.dimension())==200
 ee=qpa.QuiverAlgebra.from_quotient_algebra(e).enveloping_algebra()
 assert int(ee.quotient.dimension())==40000
 report('enveloping algebra constructed')
 left,right=[ee.factor(i).quotient_algebra for i in [1,2]]
 lmod,rmod=left.indecomposable_projectives()[3],right.indecomposable_projectives()[3]
 lvs,rvs=left.quiver.vertices,right.quiver.vertices
 assert ee.quotient.quiver.vertices==[a+'_'+b for a in lvs for b in rvs]
 dims=[a*b for a in lmod.dimension_vector for b in rmod.dimension_vector]
 actions=[];zero=k.element(0)
 for (s,t,name),matrix in zip(left.quiver.arrows,lmod.arrow_matrices,strict=True):
  i,j=lvs.index(s),lvs.index(t)
  for b,v in enumerate(rvs):
   d=rmod.dimension_vector[b]
   out=[[zero]* (lmod.dimension_vector[j]*d) for _ in range(lmod.dimension_vector[i]*d)]
   for row,line in enumerate(matrix):
    for col,c in enumerate(line):
     if not c.is_zero:
      for h in range(d):out[row*d+h][col*d+h]=c
   actions.append((name+'_'+v,out))
 for (s,t,name),matrix in zip(right.quiver.arrows,rmod.arrow_matrices,strict=True):
  i,j=rvs.index(s),rvs.index(t)
  for b,v in enumerate(lvs):
   d=lmod.dimension_vector[b]
   out=[[zero]*(d*rmod.dimension_vector[j]) for _ in range(d*rmod.dimension_vector[i])]
   for h in range(d):
    for row,line in enumerate(matrix):
     for col,c in enumerate(line):
      if not c.is_zero:out[h*rmod.dimension_vector[i]+row][h*rmod.dimension_vector[j]+col]=c
   actions.append((v+'_'+name,out))
 if saved:
  assert saved['checks']['actions']=={name:sparse([mat])[0] for name,mat in actions}
  actions=[]
  for s,t,name in ee.quotient.quiver.arrows:
   nr,nc=dims[ee.quotient.quiver.vertices.index(s)],dims[ee.quotient.quiver.vertices.index(t)]
   mat=[[zero]*nc for _ in range(nr)]
   for i,j,c in saved['checks']['actions'][name]:mat[i][j]=scalar(c)
   actions.append((name,mat))
 m=ee.algebra.right_module_over_path_algebra_with_dimensions(dims,actions)
 assert m.dimension==1024 and m.dimension_vector==[64]*16
 report('native relation validation passed for tensor projective')
 return {'enveloping_dimension':40000,'dimension':m.dimension,'dimension_vector':dims,
         'actions':{name:sparse([mat])[0] for name,mat in actions}}
checks=relative() if stage=='relative' else tensor()
if saved:
 assert saved['checks']==checks
 report('PASS saved certificate',stage)
else:
 payload={'date':datetime.now().astimezone().isoformat(),'agent':'/root','stage':stage,
 'field':'Q','backend':'Python QPA','qpa_version':version('qpa-rust'),
 'scope':'Explicit finite building blocks and arithmetic forecast only; no final ARC pair or all-degree verification.',
 'final_arc_pair_materialized':False,'core':core,'checks':checks,
 'elapsed_seconds':time.monotonic()-start,'maxrss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
 args.output.parent.mkdir(parents=True,exist_ok=True)
 args.output.write_text(json.dumps(payload,indent=2)+'\n')
 report('saved',args.output)
