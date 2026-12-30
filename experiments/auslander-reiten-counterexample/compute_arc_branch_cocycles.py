"""Homogeneous first-extension cochains for U_H=E_(sigma_H) against V.

The standard quiver-relation bimodule presentation is evaluated with native
QPA module actions; the resulting finite cochain complex is computed by QPA.
If the kernel carries factor interchange, average the cocycle and check that
its class remains nonzero. normalize_arc_branches.py performs the separate
required evaluation at X. No final ARC algebra is constructed here.
"""
import argparse,json,re,time,resource
from pathlib import Path
from fractions import Fraction
from collections import defaultdict
import qpa
ap=argparse.ArgumentParser();ap.add_argument('--shift',nargs=3,type=int,default=[5,5,1]);ap.add_argument('--H',type=int,default=2);ap.add_argument('--output',type=Path,required=True);ap.add_argument('--kernel',type=Path,default=Path('data/auslander-reiten-counterexample/arc-equivariant-relative-kernel.json'));args=ap.parse_args()
resource.setrlimit(resource.RLIMIT_AS,(8*1024**3,8*1024**3));resource.setrlimit(resource.RLIMIT_CORE,(0,0))
start=time.monotonic()
def log(*a):print(round(time.monotonic()-start,2),*a,flush=True)
f=qpa.Field.rational();zero=f.element(0)
def sc(c):
 c=Fraction(c);return f.element(c.numerator,c.denominator)
root=Path('data/auslander-reiten-counterexample');v=json.loads(args.kernel.read_text());e=json.loads((root/'tensor-first-core.json').read_text())
nodes=v['graded_vertices'];dv=v['graded_dimension_vector'];edges=v['arrows']
q=qpa.Quiver([f'v{i}' for i in range(len(nodes))],[(f'v{s}',f'v{t}',f'a{i}') for i,(s,t,_,_) in enumerate(edges)])
p=qpa.PathAlgebra(f,q);actions=[]
for ai,((s,t,_,_),entries) in enumerate(zip(edges,v['cokernel_actions'],strict=True)):
 if not entries:continue
 mat=[[zero]*dv[t] for _ in range(dv[s])]
 for r,c,x in entries:mat[r][c]=sc(x)
 actions.append((f'a{ai}',mat))
m=p.module_from_matrices(dv,actions);log('loaded V',m.dimension)
arrows={name:(e['vertices'].index(s),e['vertices'].index(t),i) for i,(s,t,name) in enumerate(e['arrows'])}
# The pinned QPA opposite preserves arrow order, as used by the generator.
lifts={(s,side,ai):(t,j) for j,(s,t,side,ai) in enumerate(edges)}
def grade(names):
 z=[0,0,0]
 for name in names:
  if name=='w':z=[z[0]+1,z[1]+1,z[2]+1]
  else:z[int(name[1])-1]+=2 if name[0]=='x' else 1
 return z
rels=[]
for expression in e['relations']:
 terms=[]
 for c,w in re.findall(r'\((-?\d+)\)\*([A-Za-z0-9_*^]+)',expression):
  names=[]
  for tok in w.split('*'):
   name,_,power=tok.partition('^');names += [name]*int(power or 1)
  terms.append((int(c),names))
 rels.append(terms)
def corner_basis(i,j,g):
 return [(n,row) for n,(l,r,a,b,c,d) in enumerate(nodes) if l==i and r==j and [a,b,c+d]==[x+y for x,y in zip(g,args.shift)] for row in range(dv[n])]
b0=[corner_basis(i,i,[0,0,0]) for i in range(4)]
b1=[corner_basis(s,t,grade([name])) for name,(s,t,ai) in arrows.items()]
b2=[corner_basis(arrows[terms[0][1][0]][0],arrows[terms[0][1][-1]][1],grade(terms[0][1])) for terms in rels]
log('cochain dimensions',list(map(lambda rows:sum(map(len,rows)),[b0,b1,b2])))
def unit(n,row):
 coords=[[zero]*d for d in dv];coords[n][row]=f.element(1);return m.element(coords)
def act(v,names,side):
 for name in (reversed(names) if side==0 else names):
  support=v.support_vertices
  if not support:return v
  assert len(support)==1
  step=lifts.get((support[0]-1,side,arrows[name][2]))
  if step is None:return m.zero_element()
  v=v.act_by(p.generator(f'a{step[1]}'))
 return v

def flatten(values,bases):
 result=[]
 for value,bs in zip(values,bases,strict=True):
  rep=value.external_representation
  result.extend(rep[n][row] for n,row in bs)
 return result
D0=[]
for vertex,bs in enumerate(b0):
 for n,row in bs:
  val=unit(n,row);out=[]
  for name,(s,t,ai) in arrows.items():
   z=m.zero_element()
   if t==vertex:z+=act(val,[name],0)
   if s==vertex:z-=act(val,[name],1).scale_right(sc(Fraction(1,args.H) if name=='w' else 1))
   out.append(z)
  D0.append(flatten(out,b1))
D1=[]
for ai,bs in enumerate(b1):
 name=e['arrows'][ai][2]
 for n,row in bs:
  val=unit(n,row);out=[]
  for terms in rels:
   z=m.zero_element()
   for c,word in terms:
    for pos,a in enumerate(word):
     if a!=name:continue
     prefix,suffix=word[:pos],word[pos+1:]
     w=act(act(val,prefix,0),suffix,1)
     z+=w.scale_right(sc(Fraction(c,args.H**suffix.count('w'))))
   out.append(z)
  D1.append(flatten(out,b2))
 log('cochain generator',name,'done')
lin=qpa.PathAlgebra(f,qpa.Quiver(['v'],[]))
sizes=[sum(map(len,b)) for b in [b0,b1,b2]];spaces=[lin.module_from_integer_matrices([n],[]) for n in sizes]
def matrix(rows,n,m):return rows if n and m else [[zero]*max(1,m) for _ in range(max(1,n))]
d0=spaces[0].homomorphism_to(spaces[1],[matrix(D0,sizes[0],sizes[1])]);d1=spaces[1].homomorphism_to(spaces[2],[matrix(D1,sizes[1],sizes[2])])
assert d0.compose(d1).is_zero
log('RESULT shift',args.shift,'H',args.H,'C',sizes,'ranks',d0.image_module().dimension,d1.image_module().dimension,'Ext1',d1.kernel().dimension-d0.image_module().dimension)
if args.output:
 def sval(c):return c.numerator if c.denominator=='1' else f'{c.numerator}/{c.denominator}'
 inclusion=d1.kernel_inclusion();kernel_rows=inclusion.vertex_matrices[0]
 assert inclusion.source.dimension-d0.image_module().dimension==1
 log('selecting a cocycle modulo coboundaries')
 index=next(i for i in reversed(range(len(kernel_rows))) if d0.preimage_representative(spaces[1].element([kernel_rows[i]])) is None)
 chosen=kernel_rows[index];log('selected kernel basis row',index)
 averaged=False
 if 'factor_swap_matrices' in v:
  assert args.shift[0]==args.shift[1]
  lengths=[len(bs) for bs in b1];offsets=[sum(lengths[:i]) for i in range(len(b1))]
  locations=[{pair:offsets[i]+j for j,pair in enumerate(bs)} for i,bs in enumerate(b1)]
  result=[c*sc(Fraction(1,2)) for c in chosen];cache={}
  def space(n):
   if n not in cache:cache[n]=lin.module_from_integer_matrices([n],[])
   return cache[n]
  names=[a[2] for a in e['arrows']]
  for ai,name in enumerate(names):
   flipped='w' if name=='w' else name[0]+('2' if name[1]=='1' else '1')+name[2:]
   aj=names.index(flipped);groups=defaultdict(list)
   for (n,row),c in zip(b1[aj],chosen[offsets[aj]:offsets[aj]+lengths[aj]],strict=True):
    if not c.is_zero:groups[n].append((row,c))
   for n,terms in groups.items():
    target=v['swap_vertex_permutation'][n]
    mat=[[zero]*dv[target] for _ in range(dv[n])]
    for r,c,x in v['factor_swap_matrices'][n]:mat[r][c]=sc(x)
    h=space(dv[n]).homomorphism_to(space(dv[target]),[mat])
    row=[zero]*dv[n]
    for r,c in terms:row[r]=c
    image=h.image(space(dv[n]).element([row])).external_representation[0]
    for col,c in enumerate(image):
     if not c.is_zero:result[locations[ai][target,col]]+=c*sc(Fraction(1,2))
  chosen=result
  assert space(1).homomorphism_to(spaces[1],[[chosen]]).compose(d1).is_zero
  assert d0.preimage_representative(spaces[1].element([chosen])) is None
  averaged=True;log('invariant cocycle remains nonzero in Ext1')
 phi=[];offset=0
 for bs in b1:
  phi.append([[n,r,sval(c)] for (n,r),c in zip(bs,chosen[offset:offset+len(bs)],strict=True) if not c.is_zero])
  offset+=len(bs)
 from importlib.metadata import version
 from hashlib import sha256
 from datetime import datetime
 payload={'date':datetime.now().astimezone().isoformat(),'agent':'OpenAI coding agent','backend':'Python QPA','scope':'One homogeneous bimodule Ext1 class; evaluation and normalization are separate checks. No final ARC presentation.','field':'Q','qpa_version':version('qpa-rust'),'factor_swap_invariant':averaged,'kernel_input':str(args.kernel),'H':args.H,'shift':args.shift,'cochain_dimensions':sizes,'differential_ranks':[d0.image_module().dimension,d1.image_module().dimension],'homogeneous_Ext1_dimension':1,'phi':phi,'kernel_input_sha256':sha256(args.kernel.read_bytes()).hexdigest(),'elapsed_seconds':time.monotonic()-start,'normalized':False}
 args.output.write_text(json.dumps(payload,indent=2)+'\n');log('saved representative',args.output)
