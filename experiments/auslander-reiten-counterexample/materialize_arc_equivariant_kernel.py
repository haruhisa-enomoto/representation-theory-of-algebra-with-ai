"""Materialize the ARC construction's graded relative kernel, not final Lambda.

Use --degree 8..5 for the four tail cokernels. Use --degree 5 --fifth to
construct the final two essential embeddings and their 10496-dimensional
cokernel. --socle records socles; --save-actions saves exact sparse matrices.

The support quiver is relation-free: kernels/cokernels of the supplied actions
are computed there, not projective covers/injective envelopes of that quiver.
Envelope targets are external projectives over the original Frobenius algebra.
All factor maps, cokernels, socles, Hom constraints and linear kernels use QPA.
See results/auslander-reiten-counterexample/arc-graded-materialization.md.
"""
import argparse,json,re,time,resource
from collections import defaultdict
from fractions import Fraction
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
import platform
from pathlib import Path
import qpa
ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=0);ap.add_argument('--degree',type=int,default=8);ap.add_argument('--output',type=Path);ap.add_argument('--socle',action='store_true');ap.add_argument('--save-actions',action='store_true');ap.add_argument('--extra',action='store_true');ap.add_argument('--fifth',action='store_true');ap.add_argument('--equivariant',action='store_true');args=ap.parse_args()
if args.equivariant:args.fifth=True
if not 2<=args.degree<=8:ap.error('--degree must be between 2 and 8')
if args.fifth:args.extra=True
if args.extra and args.degree!=5:ap.error('--extra and --fifth start at --degree 5')
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
resource.setrlimit(resource.RLIMIT_AS,(18*1024**3,18*1024**3))
start=time.monotonic()
def log(*a):print(round(time.monotonic()-start,2),*a,flush=True)
f=qpa.Field.prime(args.prime) if args.prime else qpa.Field.rational();zero=f.element(0)
def sc(x):
 x=Fraction(x);return f.element(x.numerator,x.denominator)
core=json.loads(Path('data/auslander-reiten-counterexample/tensor-first-core.json').read_text())
p=qpa.PathAlgebra(f,qpa.Quiver(core['vertices'],[tuple(a) for a in core['arrows']]))
def parse(s):
 z=p.zero()
 for c,w in re.findall(r'\((-?\d+)\)\*([A-Za-z0-9_*^]+)',s):
  a=None
  for token in w.split('*'):
   n,_,e=token.partition('^')
   for _ in range(int(e or 1)):a=p.generator(n) if a is None else a*p.generator(n)
  z+=a.scale_left(sc(c))
 return z
e=p.quotient([parse(s) for s in core['relations']]);op=e.opposite();log('algebras')
def grade(word):
 ans=[0,0,0]
 for name in word:
  name=name.removesuffix('_op')
  if name=='w':ans=[ans[0]+1,ans[1]+1,ans[2]+1]
  elif name[0] in 'xut':ans[int(name[1])-1]+=2 if name[0]=='x' else 1
 return tuple(ans)
def metadata(a):
 ps=a.indecomposable_projectives();bases=a.canonical_basis_object().basis_vectors
 answer=[];path_records=[]
 for i,pr in enumerate(ps):
  g=pr.minimal_generating_set()[0];records={};paths={}
  for b in bases:
   word=b.representative.terms[0][0]
   if word.source!=a.quiver.vertices[i]:continue
   v=g.act_by_quotient_element(b);j=a.quiver.vertices.index(word.target)
   nz=[(h,c) for h,c in enumerate(v.external_representation[j]) if not c.is_zero]
   assert len(nz)==1 and nz[0][1]==f.element(1)
   paths[j,nz[0][0]]=[x.name for x in word.walk_or_vertex()]
   records[j,nz[0][0]]=grade(paths[j,nz[0][0]])
  assert len(records)==pr.dimension
  soc=pr.socle_inclusion()
  assert soc.source.dimension_vector==[int(j==i) for j in range(4)]
  assert all(records[(i,j)]==(5,5,1) for j,c in enumerate(soc.vertex_matrices[i][0]) if not c.is_zero)
  answer.append(records);path_records.append(paths)
 return ps,answer,path_records
LP,LG,LW=metadata(op);RP,RG,RW=metadata(e);log('native graded projectives')
rec=json.loads(Path('data/auslander-reiten-counterexample/materialization-relative-complex.json').read_text())['checks']['projective_prefix']
pairs=[(0,0),(0,1),(1,0),(1,1)]
def terms(n):return [(i,a,b) for i in range(n+1) for a in ([3] if i==0 else [1,2]) for b in ([3] if n-i==0 else [1,2])]
def underlying(a,b):
 l,r=pairs[a];ll,rr=pairs[b];return 2*l+ll,2*r+rr
class Term:
 def __init__(self,n,shift_adjust=0,selected=None):
  self.n=n;self.terms=terms(n) if selected is None else [terms(n)[i] for i in selected];self.groups=defaultdict(list);self.position={};self.shifts=[]
  for h,(i,a,b) in enumerate(self.terms):
   j=n-i;li,ri=underlying(a,b);shift=(2*i-1+shift_adjust if i else 0,2*j-1+shift_adjust if j else 0)
   self.shifts.append(shift)
   for (lv,lr),(x,y,dl) in LG[li].items():
    for (rv,rr),(xx,yy,dr) in RG[ri].items():
     node=(lv,rv,x+xx+shift[0],y+yy+shift[1],dl,dr)
     state=(h,lv,lr,rv,rr);self.position[state]=(node,len(self.groups[node]));self.groups[node].append(state)
S,T=Term(args.degree),Term(args.degree-1)
I,J=Term(args.degree-2),Term(0)
fifth_terms=([Term(2,selected=[i]) for i in range(len(terms(2)))]+[Term(1,-2,selected=[i]) for i in range(len(terms(1)))]) if args.fifth else []
node_set=S.groups.keys()|T.groups.keys()|(I.groups.keys()|J.groups.keys() if args.extra else set())
for term in fifth_terms:node_set.update(term.groups)
nodes=sorted(node_set);ni={n:i for i,n in enumerate(nodes)}
log('support nodes',len(nodes),'source dim',len(S.position),'target dim',len(T.position))
edges=[]
for node in nodes:
 lv,rv,*g=node
 for side,a in enumerate([op,e]):
  for ai,(s,t,name) in enumerate(a.quiver.arrows):
   if a.quiver.vertices.index(s)!=(lv if side==0 else rv):continue
   gg=grade([name]);delta=(gg[0],gg[1],gg[2] if side==0 else 0,gg[2] if side==1 else 0)
   target=(a.quiver.vertices.index(t),rv) if side==0 else (lv,a.quiver.vertices.index(t))
   target=(*target,*[x+y for x,y in zip(g,delta)])
   if target in ni:edges.append((node,target,side,ai))
q=qpa.Quiver([f'v{i}' for i in range(len(nodes))],[(f'v{ni[s]}',f'v{ni[t]}',f'a{i}') for i,(s,t,_,_) in enumerate(edges)])
cover=qpa.PathAlgebra(f,q);log('cover arrows',len(edges))
small_actions=[]
for ps in [LP,RP]:
 aa=[]
 for pr in ps:
  aa.append([[[ (j,c) for j,c in enumerate(row) if not c.is_zero] for row in mat] for mat in pr.arrow_matrices])
 small_actions.append(aa)
def materialize(term):
 actions=[];entries=0
 for ai,(s,t,side,arrow) in enumerate(edges):
  nr,nc=len(term.groups.get(s,[])),len(term.groups.get(t,[]))
  if not nr or not nc:continue
  mat=[[zero]*nc for _ in range(nr)];entries+=nr*nc
  for row,(h,lv,lr,rv,rr) in enumerate(term.groups[s]):
   _,a,b=term.terms[h];li,ri=underlying(a,b)
   for col,c in small_actions[side][li if side==0 else ri][arrow][lr if side==0 else rr]:
    state=(h,t[0],col,rv,rr) if side==0 else (h,lv,lr,t[1],col)
    tn,k=term.position[state];assert tn==t;mat[row][k]=c
  actions.append((f'a{ai}',mat))
 log('term',term.n,'input ready',entries,'entries')
 out=cover.module_from_matrices([len(term.groups.get(node,[])) for node in nodes],actions)
 log('term',term.n,'materialized',out.dimension)
 return out
sm,tm=materialize(S),materialize(T)
letters='ef'
def lift_term(path,factor,frozen):
 c,d=[letters[i] for i in pairs[frozen]]
 pl=op.one();pr=e.one()
 for name in path:
  a,b=name.split('_op_')
  if factor==1:
   nl=(a+c+'_op') if a in letters else (a+'1_'+c+'_op')
   nr=(b+d) if b in letters else (b+'1_'+d)
  else:
   nl=(c+a+'_op') if a in letters else (a+'2_'+c+'_op')
   nr=(d+b) if b in letters else (b+'2_'+d)
  pl=pl*op.generator(nl);pr=pr*e.generator(nr)
 return pl,pr
def make_diff(S,T,sm,tm):
 matrices=[[[zero]*max(1,len(T.groups.get(node,[]))) for _ in range(max(1,len(S.groups.get(node,[]))))] for node in nodes]
 for hs,(i,a,b) in enumerate(S.terms):
  j=S.n-i
  specs=[]
  if i:
   d=rec[i]['differential'];col=d['source'].index(a+1)
   for r,aa in enumerate(d['range']):specs.append((T.terms.index((i-1,aa-1,b)),d['matrix'][r][col],1,b,1))
  if j:
   d=rec[j]['differential'];col=d['source'].index(b+1)
   for r,bb in enumerate(d['range']):specs.append((T.terms.index((i,a,bb-1)),d['matrix'][r][col],2,a,(-1)**i))
  ls,rs=underlying(a,b)
  for ht,poly,factor,frozen,sign in specs:
   _,ta,tb=T.terms[ht];lt,rt=underlying(ta,tb)
   for coefficient,path in poly:
    pl,pr=lift_term(path,factor,frozen)
    lmap=LP[lt].minimal_generating_set()[0].act_by_quotient_element(pl).hom_from_projective()
    rmap=RP[rt].minimal_generating_set()[0].act_by_quotient_element(pr).hom_from_projective()
    assert lmap.source==LP[ls] and rmap.source==RP[rs]
    coeff=sc(coefficient)*sc(sign)
    for lv,lmat in enumerate(lmap.vertex_matrices):
     if not LP[ls].dimension_vector[lv] or not LP[lt].dimension_vector[lv]:continue
     for rv,rmat in enumerate(rmap.vertex_matrices):
      if not RP[rs].dimension_vector[rv] or not RP[rt].dimension_vector[rv]:continue
      lnon=[(r,c,x) for r,row in enumerate(lmat) for c,x in enumerate(row) if not x.is_zero]
      rnon=[(r,c,x) for r,row in enumerate(rmat) for c,x in enumerate(row) if not x.is_zero]
      for lr,lc,x in lnon:
       for rr,rc,y in rnon:
        sn,srow=S.position[hs,lv,lr,rv,rr];tn,tcol=T.position[ht,lv,lc,rv,rc];assert sn==tn,(sn,tn)
        block=matrices[ni[sn]];block[srow][tcol]=block[srow][tcol]+coeff*x*y
 log('construct native differential',S.n)
 out=sm.homomorphism_to(tm,matrices);log('differential checked',S.n)
 return out
diff=make_diff(S,T,sm,tm)
cok=diff.cokernel();log('cokernel',cok.dimension,'max block',max(cok.dimension_vector),'maxrss KiB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
def descend(first,alpha):
 # Use native induced-cokernel maps vertexwise, avoiding a dense global basis.
 source=first.source;middle=first.range;target=alpha.range;quotient=first.cokernel()
 linear=qpa.PathAlgebra(f,qpa.Quiver(['v'],[]));spaces={}
 def space(n):
  if n not in spaces:spaces[n]=linear.module_from_integer_matrices([n],[])
  return spaces[n]
 induced=[];dmat=first.vertex_matrices;amat=alpha.vertex_matrices
 projection=first.cokernel_projection().vertex_matrices
 sd,md,td=source.dimension_vector,middle.dimension_vector,target.dimension_vector
 for v in range(len(nodes)):
  a,b,c=sd[v],md[v],td[v]
  ff=space(a).homomorphism_to(space(b),[dmat[v]])
  aa=space(b).homomorphism_to(space(c),[amat[v]])
  assert ff.cokernel_projection().vertex_matrices[0]==projection[v]
  out=ff.morphism_on_cokernel(space(0).zero_map_to(space(c)),space(a).zero_map_to(space(0)),aa)
  assert out is not None
  induced.append(out.vertex_matrices[0])
 return quotient.homomorphism_to(target,induced)
def combine(A,B):
 out=object.__new__(Term);out.n=-1;out.terms=A.terms+B.terms;out.shifts=A.shifts+B.shifts;out.groups=defaultdict(list);out.position={}
 for F,offset in [(A,0),(B,len(A.terms))]:
  for node,states in F.groups.items():
   for h,lv,lr,rv,rr in states:
    state=(h+offset,lv,lr,rv,rr);out.position[state]=(node,len(out.groups[node]));out.groups[node].append(state)
 return out

def projective_homs(S,T,sm,tm):
 # A homogeneous map between external projectives is specified by the image
 # of its generator. The factor maps are constructed by QPA itself.
 assert len(T.terms)==1
 _,ta,tb=T.terms[0];lt,rt=underlying(ta,tb);answer=[]
 lbasis=LP[lt].basis_elements();rbasis=RP[rt].basis_elements()
 for hs,(_,sa,sb) in enumerate(S.terms):
  ls,rs=underlying(sa,sb)
  delta=tuple(x-y for x,y in zip(S.shifts[hs],T.shifts[0]))
  for (lv,lr),(x,y,dl) in LG[lt].items():
   if lv!=ls or dl:continue
   for (rv,rr),(xx,yy,dr) in RG[rt].items():
    if rv!=rs or dr or (x+xx,y+yy)!=delta:continue
    lm=lbasis[sum(LP[lt].dimension_vector[:lv])+lr].hom_from_projective()
    rm=rbasis[sum(RP[rt].dimension_vector[:rv])+rr].hom_from_projective()
    assert lm.source==LP[ls] and rm.source==RP[rs]
    matrices=[[[zero]*max(1,len(T.groups.get(node,[]))) for _ in range(max(1,len(S.groups.get(node,[]))))] for node in nodes]
    for v,lmat in enumerate(lm.vertex_matrices):
     if not LP[ls].dimension_vector[v] or not LP[lt].dimension_vector[v]:continue
     for w,rmat in enumerate(rm.vertex_matrices):
      if not RP[rs].dimension_vector[w] or not RP[rt].dimension_vector[w]:continue
      for ar,row in enumerate(lmat):
       for ac,c in enumerate(row):
        if c.is_zero:continue
        for br,line in enumerate(rmat):
         for bc,d in enumerate(line):
          if d.is_zero:continue
          sn,srow=S.position[hs,v,ar,w,br];tn,tcol=T.position[0,v,ac,w,bc];assert sn==tn
          matrices[ni[sn]][srow][tcol]=c*d
    answer.append(sm.homomorphism_to(tm,matrices))
 return answer

def descended_homs(first,frame,target_frame,target,probe=None):
 # Test a requested socle vector before constructing a full induced map.
 probe_lift=first.cokernel_projection().preimage_representative(probe) if probe is not None else None
 if probe is not None:assert probe_lift is not None
 candidates=projective_homs(frame,target_frame,first.range,target)
 log('projective Hom dimension',len(candidates))
 rows=[];sd=first.source.dimension_vector;td=target.dimension_vector
 for h in candidates:
  restrictions=first.compose(h).vertex_matrices
  rows.append([c for v,mat in enumerate(restrictions) if sd[v] and td[v] for row in mat for c in row])
 linear=qpa.PathAlgebra(f,qpa.Quiver(['v'],[]))
 coeff=linear.module_from_integer_matrices([len(rows)],[])
 equations=linear.module_from_integer_matrices([len(rows[0])],[])
 constraint=coeff.homomorphism_to(equations,[rows])
 kernel=constraint.kernel_inclusion().vertex_matrices[0]
 log('descended Hom dimension',len(kernel))
 for row in kernel:
  h=first.range.zero_map_to(target)
  for c,g in zip(row,candidates,strict=True):
   if not c.is_zero:h+=g.scale(c)
  assert first.compose(h).is_zero
  if probe_lift is not None and h.image(probe_lift).is_zero:continue
  yield descend(first,h)

if args.equivariant:
 sv=[0,2,1,3]
 swap_nodes=[ni[(sv[l],sv[r],b,a,c,d)] for l,r,a,b,c,d in nodes]
 def swap_name(name):
  suffix='_op' if name.endswith('_op') else '';base=name.removesuffix('_op')
  if base in ['ee','ef','fe','ff']:base={'ee':'ee','ef':'fe','fe':'ef','ff':'ff'}[base]
  elif base!='w':base=base[0]+('2' if base[1]=='1' else '1')+base[2:]
  return base+suffix
 swap_arrows=[[next(j for j,(_,_,nn) in enumerate(a.quiver.arrows) if nn==swap_name(name)) for _,_,name in a.quiver.arrows] for a in [op,e]]
 edge_lookup={(ni[s],side,ai):j for j,(s,t,side,ai) in enumerate(edges)}
 swap_edges=[edge_lookup[swap_nodes[ni[s]],side,swap_arrows[side][ai]] for s,t,side,ai in edges]
 def factor_swap(a,ps,ws):
  out=[]
  for i in range(4):
   mats=[[[zero]*max(1,ps[sv[i]].dimension_vector[sv[j]]) for _ in range(max(1,ps[i].dimension_vector[j]))] for j in range(4)]
   gen=ps[sv[i]].minimal_generating_set()[0]
   for (j,row),word in ws[i].items():
    image=a.one()
    for name in word:image=image*a.generator(swap_name(name))
    value=gen.act_by(image)
    assert value.support_vertices==[sv[j]+1]
    mats[j][row]=value.external_representation[sv[j]]
   out.append(mats)
  return out
 LS,RS=factor_swap(op,LP,LW),factor_swap(e,RP,RW)
 swap_linear=qpa.PathAlgebra(f,qpa.Quiver(['v'],[]));swap_spaces={}
 def sp(n):
  if n not in swap_spaces:swap_spaces[n]=swap_linear.module_from_integer_matrices([n],[])
  return swap_spaces[n]
 def block(rows,a,b):return sp(a).homomorphism_to(sp(b),[rows])
 def swap_frame(A,B):
  out=[[[zero]*max(1,len(B.groups.get(nodes[swap_nodes[n]],[]))) for _ in range(max(1,len(A.groups.get(node,[]))))] for n,node in enumerate(nodes)]
  for hs,(i,a,b) in enumerate(A.terms):
   j=A.n-i;ht=B.terms.index((j,b,a));li,ri=underlying(a,b);sign=sc((-1)**(i*j))
   for node,states in A.groups.items():
    for hh,lv,lr,rv,rr in states:
     if hh!=hs:continue
     for lc,x in enumerate(LS[li][lv][lr]):
      if x.is_zero:continue
      for rc,y in enumerate(RS[ri][rv][rr]):
       if y.is_zero:continue
       ns,srow=A.position[hs,lv,lr,rv,rr];nt,tcol=B.position[ht,sv[lv],lc,sv[rv],rc]
       assert ni[nt]==swap_nodes[ni[ns]]
       out[ni[ns]][srow][tcol]+=sign*x*y
  return out
 def check_swap(M,rows):
  dims=M.dimension_vector;acts=M.arrow_matrices
  twist=cover.module_from_matrices([dims[n] for n in swap_nodes],[(f'a{i}',acts[j]) for i,j in enumerate(swap_edges) if dims[swap_nodes[ni[edges[i][0]]]] and dims[swap_nodes[ni[edges[i][1]]]]])
  tau=M.homomorphism_to(twist,rows)
  inv=twist.homomorphism_to(M,[rows[n] for n in swap_nodes])
  assert tau.compose(inv)==M.identity()
  log('semilinear involution checked',M.dimension)
 def descend_swap(first,rows):
  source=first.source;middle=first.range;quotient=first.cokernel()
  dd,md,qd=source.dimension_vector,middle.dimension_vector,quotient.dimension_vector
  dmat=first.vertex_matrices;proj=first.cokernel_projection().vertex_matrices;out=[]
  for n in range(len(nodes)):
   sn=swap_nodes[n];ff=block(dmat[n],dd[n],md[n])
   alpha=block(rows[n],md[n],md[sn]).compose(block(proj[sn],md[sn],qd[sn]))
   h=ff.morphism_on_cokernel(sp(0).zero_map_to(sp(qd[sn])),sp(dd[n]).zero_map_to(sp(0)),alpha)
   assert h is not None
   assert ff.cokernel_projection().vertex_matrices[0]==proj[n]
   out.append(h.vertex_matrices[0])
  check_swap(quotient,out)
  return out
 def transport(h,tau_source,tau_range,target):
  dd=h.source.dimension_vector;rd=h.range.dimension_vector;td=target.dimension_vector;hm=h.vertex_matrices;out=[]
  for n,sn in enumerate(swap_nodes):
   hh=block(tau_source[n],dd[n],dd[sn]).compose(block(hm[sn],dd[sn],rd[sn])).compose(block(tau_range[sn],rd[sn],td[n]))
   out.append(hh.vertex_matrices[0])
  return h.source.homomorphism_to(target,out)
 def sum_swap(parts,rows,permutation):
  dims=[m.dimension_vector for m in parts];out=[]
  for n,sn in enumerate(swap_nodes):
   mat=[[zero]*max(1,sum(d[sn] for d in dims)) for _ in range(max(1,sum(d[n] for d in dims)))]
   for i,m in enumerate(parts):
    if not dims[i][n]:continue
    sr=sum(dims[k][n] for k in range(i));tc=sum(dims[k][sn] for k in range(permutation[i]))
    for r,row in enumerate(rows[i][n]):
     for c,x in enumerate(row):mat[sr+r][tc+c]=x
   out.append(mat)
  return out

if args.extra:
 assert args.degree==5
 im,jm=materialize(I),materialize(J)
 following=make_diff(T,I,tm,im)
 assert diff.compose(following).is_zero
 to_i=descend(diff,following)
 log('natural map kernel',to_i.kernel().dimension)
 dd=cok.dimension_vector;jd=jm.dimension_vector
 log('Hom to extra injective unknowns',sum(x*y for x,y in zip(dd,jd)), 'equations',sum(dd[ni[s]]*jd[ni[t]] for s,t,_,_ in edges))
 missing=to_i.kernel_inclusion();assert missing.source.dimension==1
 probe=missing.image(missing.source.basis_elements()[0])
 if args.equivariant:
  tau3=descend_swap(diff,swap_frame(T,T))
  n=probe.support_vertices[0]-1;assert swap_nodes[n]==n
  row=probe.external_representation[n];line=block([row],1,cok.dimension_vector[n])
  flipped=line.compose(block(tau3[n],cok.dimension_vector[n],cok.dimension_vector[n]))
  coeff=line.preimage_representative(sp(cok.dimension_vector[n]).element(flipped.vertex_matrices[0]))
  assert coeff is not None;epsilon=coeff.basis_coefficients[0];assert epsilon*epsilon==f.element(1)
  log('fourth extra injective character',str(epsilon))
  tauI=swap_frame(I,I);tauJ=[[[c*epsilon for c in row] for row in mat] for mat in swap_frame(J,J)]
 hs=descended_homs(diff,T,J,jm,probe)
 target=qpa.MatrixModule.direct_sum([to_i.range,jm]);ii,jj=target.direct_sum_inclusions()
 chosen=None
 for h in hs:
  if args.equivariant:h=(h+transport(h,tau3,tauJ,jm)).scale(sc(Fraction(1,2)))
  inc=to_i.compose(ii)+h.compose(jj)
  if inc.is_injective:
   chosen=inc;break
 assert chosen is not None
 assert cok.socle().dimension_vector==target.socle().dimension_vector
 cok=chosen.cokernel();log('fourth cosyzygy',cok.dimension)
 if args.equivariant:tau4=descend_swap(chosen,sum_swap([im,jm],[tauI,tauJ],[0,1]))
 if args.fifth:
  next_term=Term(2);next_module=materialize(next_term)
  next_diff=make_diff(I,next_term,im,next_module)
  next_map=chosen.range.direct_sum_projections()[0].compose(next_diff)
  assert chosen.compose(next_map).is_zero
  natural=descend(chosen,next_map)
  log('fifth natural map kernel',natural.kernel().dimension)
  soc=cok.socle_inclusion();targets=[natural.range];maps=[natural]
  for it,term in enumerate(fifth_terms[len(terms(2)):]):
   target=materialize(term)
   dd,jd=cok.dimension_vector,target.dimension_vector
   log('fifth Hom',it,'unknowns',sum(x*y for x,y in zip(dd,jd)))
   simple_support=[i+1 for i,d in enumerate(target.socle().dimension_vector) if d]
   assert len(simple_support)==1
   vector=next(b for b in soc.source.basis_elements() if b.support_vertices==simple_support)
   probe=soc.image(vector)
   if args.equivariant and it>=2:
    partner=it-2;frame=fifth_terms[len(terms(2))+partner]
    picked=transport(maps[partner+1],tau4,swap_frame(frame,term),target)
   else:
    hs=descended_homs(chosen,combine(I,J),term,target,probe)
    picked=next(hs)
   assert not soc.compose(picked).is_zero
   targets.append(target);maps.append(picked)
  target=qpa.MatrixModule.direct_sum(targets)
  inc=cok.zero_map_to(target)
  for h,j in zip(maps,target.direct_sum_inclusions(),strict=True):inc+=h.compose(j)
  assert inc.is_injective
  assert cok.socle().dimension_vector==target.socle().dimension_vector
  cok=inc.cokernel();assert cok.dimension==10496
  log('fifth cosyzygy V',cok.dimension)
  if args.equivariant:
   frames=fifth_terms[len(terms(2)):]
   ts=[swap_frame(next_term,next_term)]+[swap_frame(frames[i],frames[(i+2)%4]) for i in range(4)]
   tauV=descend_swap(inc,sum_swap(targets,ts,[0,3,4,1,2]))
   trace=[[zero,zero],[zero,zero]]
   for n,(l,r,*_) in enumerate(nodes):
    if l in [0,3] and r in [0,3] and swap_nodes[n]==n:
     for i in range(cok.dimension_vector[n]):trace[l//3][r//3]+=tauV[n][i][i]
   log('V fixed-corner traces',[[str(c) for c in row] for row in trace])
   assert trace==[[sc(-48),sc(-40)],[sc(-40),sc(-32)]]
socle=cok.socle().dimension_vector if args.socle else None
if socle is not None:
 expected=defaultdict(int)
 if args.degree>=2:
  for i,a,b in terms(args.degree-2):
   j=args.degree-2-i;li,ri=underlying(a,b)
   expected[(li,ri,(2*i-1 if i else 0)+10,(2*j-1 if j else 0)+10,1,1)]+=1
 log('socle dimension',sum(socle),'matches K_(n-2)',{node:d for node,d in zip(nodes,socle) if d}==expected)
 log('socle support',[(node,d) for node,d in zip(nodes,socle) if d])
if args.output:
 def sval(c):
  if args.prime:return str(c.representative)
  return str(c.numerator) if c.denominator=='1' else f'{c.numerator}/{c.denominator}'
 dims=cok.dimension_vector;corners=[[0]*4 for _ in range(4)]
 for node,d in zip(nodes,dims):corners[node[0]][node[1]]+=d
 if args.fifth:assert corners==[[960,800,800,656],[800,640,656,512],[800,656,640,512],[656,512,512,384]]
 payload={'date':datetime.now().astimezone().isoformat(),'agent':'OpenAI coding agent','backend':'Python QPA','qpa_version':version('qpa-rust'),'python_version':platform.python_version(),
 'field':f'GF({args.prime})' if args.prime else 'Q','input_degree':args.degree,
 'stage':'relative_kernel_V' if args.fifth else 'fourth_cosyzygy' if args.extra else f'cokernel_d{args.degree}',
 'scope':'Finite graded module construction only; no final ARC algebra, branch extensions, equivariant corner or compatible quotient is materialized.',
 'final_arc_presentation_complete':False,'conventions':'Right modules over E^op tensor E. Grading vertices (left vertex,right vertex,first internal degree,second internal degree,left dual degree,right dual degree). Row actions; traversal-order paths.',
 'source_inputs':[{'path':str(path),'sha256':sha256(path.read_bytes()).hexdigest()} for path in [Path('data/auslander-reiten-counterexample/tensor-first-core.json'),Path('data/auslander-reiten-counterexample/materialization-relative-complex.json')]],
 'module_dimension':cok.dimension,'corner_dimensions':corners,'graded_vertices':[list(n) for n in nodes],'graded_dimension_vector':dims,'elapsed_seconds':time.monotonic()-start,'maxrss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
 payload['socle_dimension_vector']=socle
 if args.equivariant:
  payload['swap_vertex_permutation']=swap_nodes
  payload['factor_swap_matrices']=[[[i,j,sval(c)] for i,row in enumerate(mat) for j,c in enumerate(row) if not c.is_zero] for mat in tauV]
  payload['swap_corner_traces']=[[sval(c) for c in row] for row in trace]
 if args.save_actions:
  payload['arrows']=[[ni[s],ni[t],side,ai] for s,t,side,ai in edges]
  payload['cokernel_actions']=[[[i,j,sval(c)] for i,row in enumerate(mat) for j,c in enumerate(row) if not c.is_zero] for mat in cok.arrow_matrices]
  log('serialized cokernel actions',sum(len(a) for a in payload['cokernel_actions']))
 args.output.write_text(json.dumps(payload,indent=2)+'\n');log('saved record',args.output)
