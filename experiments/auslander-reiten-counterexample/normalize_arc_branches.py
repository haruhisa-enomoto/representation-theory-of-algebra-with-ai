"""Evaluate the two saved branch cocycles on X and normalize using native Ext1."""
import json,re,time,resource,argparse
from pathlib import Path
from fractions import Fraction
from collections import defaultdict
import qpa
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output',type=Path,required=True);ap.add_argument('--kernel',type=Path,default=Path('data/auslander-reiten-counterexample/arc-equivariant-relative-kernel.json'));ap.add_argument('--branch2',type=Path,default=Path('data/auslander-reiten-counterexample/arc-branch-cocycle-h2.json'));ap.add_argument('--branch4',type=Path,default=Path('data/auslander-reiten-counterexample/arc-branch-cocycle-h4.json'));args=ap.parse_args()
from hashlib import sha256
from datetime import datetime
from importlib.metadata import version
resource.setrlimit(resource.RLIMIT_AS,(8*1024**3,8*1024**3));resource.setrlimit(resource.RLIMIT_CORE,(0,0))
start=time.monotonic()
def log(*a):print(round(time.monotonic()-start,2),*a,flush=True)
f=qpa.Field.rational();zero=f.element(0)
def sc(x):
 x=Fraction(x);return f.element(x.numerator,x.denominator)
def sval(x):return x.numerator if x.denominator=='1' else x.numerator+'/'+x.denominator
root=Path('data/auslander-reiten-counterexample')
v=json.loads(args.kernel.read_text());core=json.loads((root/'tensor-first-core.json').read_text())
p=qpa.PathAlgebra(f,qpa.Quiver(core['vertices'],[tuple(a) for a in core['arrows']]))
def parse(s):
 z=p.zero()
 for c,w in re.findall(r'\((-?\d+)\)\*([A-Za-z0-9_*^]+)',s):
  a=None
  for token in w.split('*'):
   n,_,power=token.partition('^')
   for _ in range(int(power or 1)):a=p.generator(n) if a is None else a*p.generator(n)
  z+=a.scale_left(sc(c))
 return z
e=p.quotient([parse(s) for s in core['relations']]);op=e.opposite()
assert op.quiver.arrows==[(t+'_op',s+'_op',name+'_op') for s,t,name in core['arrows']]
log('core constructed')
lin=qpa.PathAlgebra(f,qpa.Quiver(['v'],[]));spaces={}
def space(n):
 if n not in spaces:spaces[n]=lin.module_from_integer_matrices([n],[])
 return spaces[n]
nodes=v['graded_vertices'];dv=v['graded_dimension_vector'];edges=v['arrows'];sparse=v['cokernel_actions']
incoming=defaultdict(list)
for ai,(s,t,side,arrow) in enumerate(edges):
 if side==1 and nodes[t][1]==3 and sparse[ai]:incoming[t].append(ai)
def dense(ai):
 s,t,_,_=edges[ai];mat=[[zero]*max(1,dv[t]) for _ in range(max(1,dv[s]))]
 for i,j,c in sparse[ai]:mat[i][j]=sc(c)
 return mat
quot={};projection={};relations={};dims={}
for node,desc in enumerate(nodes):
 if desc[1]!=3 or not dv[node]:continue
 rows=[]
 for ai in incoming[node]:rows.extend(dense(ai))
 rel=space(len(rows)).homomorphism_to(space(dv[node]),[rows or [[zero]*dv[node]]])
 proj=rel.cokernel_projection();relations[node]=rel;projection[node]=proj;quot[node]=proj.range;dims[node]=proj.range.dimension
log('tensor with X',sum(dims.values()))
assert sum(dims.values())==130
gdims=[0]*4;offsets={}
for node in sorted(quot):
 offsets[node]=gdims[nodes[node][0]];gdims[nodes[node][0]]+=dims[node]
assert gdims==[48,32,32,18]
actions=[]
for ai,(s,t,name) in enumerate(op.quiver.arrows):
 si,ti=op.quiver.vertices.index(s),op.quiver.vertices.index(t)
 mat=[[zero]*gdims[ti] for _ in range(gdims[si])]
 for edge,(ns,nt,side,arrow) in enumerate(edges):
  if side!=0 or arrow!=ai or ns not in quot or nt not in quot or not dims[ns] or not dims[nt]:continue
  old=space(dv[ns]).homomorphism_to(space(dv[nt]),[dense(edge)])
  alpha=old.compose(projection[nt]);first=relations[ns]
  h=first.morphism_on_cokernel(space(0).zero_map_to(quot[nt]),first.source.zero_map_to(space(0)),alpha)
  assert h is not None
  for r,row in enumerate(h.vertex_matrices[0]):
   for c,x in enumerate(row):mat[offsets[ns]+r][offsets[nt]+c]=x
 actions.append((name,mat))
G=op.module_from_matrices(gdims,actions);log('native relation checks for G passed')
X=op.simple_modules()[3];cover=X.projective_cover();inc=cover.kernel_inclusion();K=inc.source
ext=X.ext1(G);assert ext.dimension==1
log('Ext1(X,G)',ext.dimension)
terms=[]
for ai,(s,t,name) in enumerate(core['arrows']):
 if t!='ff':continue
 value=cover.source.minimal_generating_set()[0].act_by(op.generator(name+'_op'))
 generator=inc.preimage_representative(value);assert generator is not None
 toK=generator.hom_from_projective();terms.append((ai,toK))
P=qpa.MatrixModule.direct_sum([h.source for _,h in terms]);onto=P.zero_map_to(K)
for (_,h),proj in zip(terms,P.direct_sum_projections(),strict=True):onto+=proj.compose(h)
assert onto.is_surjective
ann=onto.kernel_inclusion();zz=op.zero_module()
ident=ann.morphism_on_cokernel(zz.zero_map_to(K),ann.source.zero_map_to(zz),onto)
assert ident is not None and ident.is_isomorphism
records=[]
for H in [2,4]:
 data=json.loads((args.branch2 if H==2 else args.branch4).read_text());assert data['shift']==[5,5,1] and data['H']==H
 assert data['kernel_input_sha256']==sha256(args.kernel.read_bytes()).hexdigest()
 phi=data['phi'];values=[]
 for entries in phi:
  coords=[[zero]*n for n in gdims]
  grouped=defaultdict(list)
  for node,row,c in entries:
   if node in quot:grouped[node].append((row,c))
  for node,terms0 in grouped.items():
   row=[zero]*dv[node]
   for i,c in terms0:row[i]+=sc(c)
   result=projection[node].image(space(dv[node]).element([row])).external_representation[0]
   for i,c in enumerate(result[:dims[node]]):coords[nodes[node][0]][offsets[node]+i]+=c
  values.append(G.element(coords))
 h=P.zero_map_to(G)
 for (ai,toK),proj in zip(terms,P.direct_sum_projections(),strict=True):
  toG=values[ai].hom_from_projective() if not values[ai].is_zero else toK.source.zero_map_to(G)
  assert toG.source==toK.source
  h+=proj.compose(toG)
 assert ann.compose(h).is_zero
 hh=ann.morphism_on_cokernel(zz.zero_map_to(G),ann.source.zero_map_to(zz),h)
 assert hh is not None
 evaluated=ident.inverse().compose(hh)
 assert evaluated.source==K and ext.basis[0].source==K
 coefficients=ext.coefficients(evaluated)
 assert coefficients is not None and len(coefficients)==1 and not coefficients[0].is_zero
 log('branch',H,'evaluated Ext coordinate',sval(coefficients[0]))
 unit_scale=f.element(1)/coefficients[0]
 assert ext.coefficients(evaluated.scale(unit_scale))==[f.element(1)]
 records.append({'H':H,'cohomology_coordinate':sval(coefficients[0]),'scale_to_unit':sval(unit_scale),'evaluated_syzygy_map':[[[i,j,sval(c)] for i,row in enumerate(mat) for j,c in enumerate(row) if not c.is_zero] for mat in evaluated.vertex_matrices]})
ratio=sc(records[0]['cohomology_coordinate'])/sc(records[1]['cohomology_coordinate'])
log('multiply branch H=4 by',sval(ratio))
result={'date':datetime.now().astimezone().isoformat(),'agent':'OpenAI coding agent','backend':'Python QPA','qpa_version':version('qpa-rust'),'source_inputs':[{'path':str(path),'sha256':sha256(path.read_bytes()).hexdigest()} for path in [args.kernel,args.branch2,args.branch4]],'field':'Q','scope':'Exact evaluation and normalization of the two homogeneous branch cocycles; not yet the final algebra.','G_dimension_vector':gdims,'G_actions':[[[i,j,sval(c)] for i,row in enumerate(mat) for j,c in enumerate(row) if not c.is_zero] for _,mat in actions],'Ext1_X_G_dimension':1,'branches':records,'scale_H4':sval(ratio),'elapsed_seconds':time.monotonic()-start}
args.output.write_text(json.dumps(result,indent=2)+'\n');log('saved',args.output)
