"""Find compatible lifts in the actual basic bimodule and form its quotient."""
import argparse,json,time,resource
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from hashlib import sha256
from datetime import datetime
from importlib.metadata import version
import qpa
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--input',type=Path,default=Path('data/auslander-reiten-counterexample/arc-basic-connecting-bimodule.json'));ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
resource.setrlimit(resource.RLIMIT_AS,(8*1024**3,8*1024**3));resource.setrlimit(resource.RLIMIT_CORE,(0,0));start=time.monotonic()
def log(*a):print(round(time.monotonic()-start,2),*a,flush=True)
f=qpa.Field.rational();zero=f.element(0);one=f.element(1)
def sc(x):
 x=Fraction(x);return f.element(x.numerator,x.denominator)
def sval(c):return c.numerator if c.denominator=='1' else c.numerator+'/'+c.denominator
def sparse(mat):return [[i,j,sval(c)] for i,row in enumerate(mat) for j,c in enumerate(row) if not c.is_zero]
root=Path('data/auslander-reiten-counterexample');rec=json.loads(args.input.read_text());basic=json.loads((root/'factor-swap-full-basic.json').read_text())
p=qpa.PathAlgebra(f,qpa.Quiver(basic['vertices'],[tuple(a) for a in basic['arrows']]))
def word(a,names):
 z=a.generator(names[0])
 for n in names[1:]:z=z*a.generator(n)
 return z
relations=[]
for terms in basic['relations']:
 z=p.zero()
 for names,c in terms:z+=word(p,names).scale_left(sc(c))
 relations.append(z)
a=p.quotient(relations);assert int(a.dimension())==232
arrows=[(basic['vertices'].index(s),basic['vertices'].index(t),name) for s,t,name in basic['arrows']];ai={name:i for i,(_,_,name) in enumerate(arrows)};degrees=rec['basic_arrow_degrees']
nodes=[tuple(k) for k in rec['graded_vertices']];ni={k:i for i,k in enumerate(nodes)};dims=rec['graded_dimension_vector'];labels=rec['component_labels'];edges=rec['arrows'];entries=rec['arrow_actions']
vrows=[[r for r,c in enumerate(cc) if c==0] for cc in labels];vcols=[{r:i for i,r in enumerate(rows)} for rows in vrows];vd=[len(x) for x in vrows]
lookup={(s,side,ar):edge for edge,(s,t,side,ar) in enumerate(edges)}
lin=qpa.PathAlgebra(f,qpa.Quiver(['v'],[]));spaces={}
def space(n):
 if n not in spaces:spaces[n]=lin.module_from_integer_matrices([n],[])
 return spaces[n]
def dim(key):return vd[ni[key]] if key in ni else 0
def dense(n,m):return [[zero]*max(1,m) for _ in range(max(1,n))]
def lm(n,m,rows):return space(n).homomorphism_to(space(m),[rows if n and m else dense(n,m)])
def endpoint(key,side,ar):
 l,r,d,c=key;s,t,name=arrows[ar];dd,cc=degrees[ar];assert (l==t if side==0 else r==s)
 return (s,r,d+dd,c+cc) if side==0 else (l,t,d+dd,c+cc)
vmap={}
def action(key,side,ar):
 ck=key,side,ar
 if ck not in vmap:
  target=endpoint(key,side,ar);n,m=dim(key),dim(target);mat=dense(n,m)
  if key in ni and target in ni:
   edge=lookup.get((ni[key],side,ar))
   if edge is not None:
    ns,nt,_,_=edges[edge]
    for row,col,x in entries[edge]:
     if row in vcols[ns]:assert col in vcols[nt];mat[vcols[ns][row]][vcols[nt][col]]=sc(x)
  vmap[ck]=lm(n,m,mat)
 return vmap[ck]
# Native linear quotients compute S_m^r tensor V and K tensor V in situ.
Lm={};gp={};hr={};hp={}
for key in nodes:
 if key[0]!=2 or not dim(key):continue
 rows=[]
 for ar,(s,t,name) in enumerate(arrows):
  if s!=2:continue
  dd,cc=degrees[ar];source=(t,key[1],key[2]-dd,key[3]-cc)
  if dim(source):rows.extend(action(source,0,ar).vertex_matrices[0])
 h=lm(len(rows),dim(key),rows);inc=h.image_inclusion();Lm[key]=inc;gp[key]=inc.cokernel_projection()
for key in nodes:
 if key[0]!=4 or not dim(key):continue
 dd,cc=degrees[14];source=(2,key[1],key[2]-dd,key[3]-cc)
 relation=Lm[source].compose(action(source,0,14)) if source in Lm else space(0).zero_map_to(space(dim(key)))
 hr[key]=relation;hp[key]=relation.cokernel_projection()
def coarsen(projections,rels):
 keys=sorted(projections);dd=[0]*5;offset={}
 for key in keys:offset[key]=dd[key[1]];dd[key[1]]+=projections[key].range.dimension
 acts=[]
 for ar,(s,t,name) in enumerate(arrows):
  mat=dense(dd[s],dd[t])
  for key in keys:
   if key[1]!=s or not projections[key].range.dimension:continue
   target=endpoint(key,1,ar)
   if target not in projections or not projections[target].range.dimension:continue
   first=rels[key];alpha=action(key,1,ar).compose(projections[target]);target_space=projections[target].range
   h=first.morphism_on_cokernel(space(0).zero_map_to(target_space),first.source.zero_map_to(space(0)),alpha);assert h is not None
   for r,row in enumerate(h.vertex_matrices[0]):
    for c,x in enumerate(row):mat[offset[key]+r][offset[target]+c]=x
  acts.append((name,mat))
 return a.module_from_matrices(dd,acts),offset
G,goff=coarsen(gp,Lm);H,hoff=coarsen(hp,hr)
assert G.dimension_vector==[16,16,30,14,14];assert H.dimension_vector==[44,36,62,26,20]
imats=[dense(n,m) for n,m in zip(G.dimension_vector,H.dimension_vector,strict=True)]
for key,proj in gp.items():
 if not proj.range.dimension:continue
 target=endpoint(key,0,14);assert target in hp
 first=Lm[key];alpha=action(key,0,14).compose(hp[target]);target_space=hp[target].range
 h=first.morphism_on_cokernel(space(0).zero_map_to(target_space),first.source.zero_map_to(space(0)),alpha);assert h is not None
 for r,row in enumerate(h.vertex_matrices[0]):
  for c,x in enumerate(row):imats[key[1]][goff[key]+r][hoff[target]+c]=x
inclusion=G.homomorphism_to(H,imats);assert inclusion.is_injective
assert inclusion.cokernel().dimension_vector==[28,20,32,12,6]
top=G.top_projection();itop=inclusion.top();kernel=itop.kernel_inclusion()
assert G.top().dimension_vector==[0,0,1,2,2] and H.top().dimension_vector==[1,0,3,2,1]
assert kernel.source.dimension_vector==[0,0,0,0,1]
u=top.preimage_representative(kernel.image(kernel.source.basis_elements()[0]));assert u is not None
zr=['a14','a9','a4','a1','a2','a7'];zm=['a12']+zr
assert not u.act_by_quotient_element(word(a,zr)).is_zero
log('actual row extension and top-kernel socle test checked',G.dimension,H.dimension)
# Retain the homogeneous coordinates of the selected top-kernel lift.
nonzero=[]
for key,proj in gp.items():
 if key[1]!=4 or not proj.range.dimension:continue
 row=u.external_representation[4][goff[key]:goff[key]+proj.range.dimension]
 if any(not x.is_zero for x in row):nonzero.append((key,row))
assert len(nonzero)==1
wrkey,urow=nonzero[0];wr=gp[wrkey].preimage_representative(gp[wrkey].range.element([urow]));assert wr is not None
end=endpoint(wrkey,0,14);d12,c12=degrees[12];wlkey=(4,2,end[2]-d12,end[3]-c12)
assert dim(wrkey)==dim(wlkey)==1 and Lm[wrkey].source.dimension==0
left=action(wrkey,0,14);right=action(wlkey,1,12);correction=Lm[wrkey].compose(left)
rows=correction.vertex_matrices[0] if correction.source.dimension else []
rows=rows+[[-x for x in row] for row in right.vertex_matrices[0]]
solve=lm(correction.source.dimension+dim(wlkey),dim(end),rows)
solution=solve.preimage_representative(-left.image(wr));assert solution is not None
coeff=solution.external_representation[0];cut=correction.source.dimension
wr+=Lm[wrkey].image(Lm[wrkey].source.element([coeff[:cut]]))
wl=space(dim(wlkey)).element([coeff[cut:]])
assert left.image(wr)==right.image(wl)
assert gp[wrkey].image(wr)==gp[wrkey].range.element([urow])
def act_vector(key,value,names,side):
 for name in (reversed(names) if side==0 else names):
  ar=ai[name];value=action(key,side,ar).image(value);key=endpoint(key,side,ar)
 return key,value
sk,soc=act_vector(wrkey,wr,zm,0);sk,soc=act_vector(sk,soc,zr,1);assert not soc.is_zero
k1,g1=act_vector(wrkey,wr,['a14'],1);k2,g2=act_vector(wlkey,wl,['a12'],0);assert k1==k2 and k1[:2]==(2,2)
log('compatible vectors',wrkey,wlkey,'generator grade',k1[2:])
# Use maps from the genuine external projective R e_m tensor e_m R.
# A generic subrepresentation closure allocates global basis vectors; native
# images of these explicitly graded projective maps avoid that overhead.
rr=json.loads((root/'arc-diagonal-core-compact.json').read_text())
rpath=qpa.PathAlgebra(f,qpa.Quiver(rr['vertices'],[tuple(x) for x in rr['arrows']]))
rrels=[]
for terms in rr['relations']:
 z=rpath.zero()
 for names,c in terms:z+=word(rpath,names).scale_left(sc(c))
 rrels.append(z)
R=rpath.quotient(rrels);assert int(R.dimension())==190
ro=R.opposite();LP=ro.indecomposable_projectives()[2];RP=R.indecomposable_projectives()[2]
assert LP.dimension==RP.dimension==64
rarray=rec['retained_core_arrow_indices'];rnames=[x[2] for x in rr['arrows']];rindex={n:i for i,n in enumerate(rnames)}
def metadata(algebra,pr):
 gen=pr.minimal_generating_set()[0];answer={}
 for value in algebra.canonical_basis_object().basis_vectors:
  image=gen.act_by_quotient_element(value)
  if image.is_zero:continue
  assert len(image.support_vertices)==1;j=image.support_vertices[0]-1
  row=[i for i,x in enumerate(image.external_representation[j]) if not x.is_zero];assert len(row)==1 and image.external_representation[j][row[0]]==one
  path=value.representative.terms[0][0];names=[g.name.removesuffix('_op') for g in path.walk_or_vertex()];names=[n for n in names if n in rindex]
  deg=[sum(degrees[rarray[rindex[n]]][i] for n in names) for i in [0,1]]
  answer[j,row[0]]=(names,deg)
 assert len(answer)==64
 return answer
LW,RW=metadata(ro,LP),metadata(R,RP)
pg=defaultdict(list);pos={}
for (l,lr),(ln,lg) in LW.items():
 for (r,rr0),(rn,rg) in RW.items():
  key=(l,r,k1[2]+lg[0]+rg[0],k1[3]+lg[1]+rg[1]);pos[l,lr,r,rr0]=(key,len(pg[key]));pg[key].append((l,lr,r,rr0))
rnodes=sorted(set(k for k in nodes if k[0]<4 and k[1]<4)|set(pg));ri={k:i for i,k in enumerate(rnodes)}
rd=[dims[ni[k]] if k in ni else 0 for k in rnodes];pd=[len(pg[k]) for k in rnodes]
re=[];ra=[];pa=[];la=LP.arrow_matrices;ra_small=RP.arrow_matrices
for key in rnodes:
 for side in [0,1]:
  for ar,oldar in enumerate(rarray):
   ss,tt,_=arrows[oldar]
   if not (key[0]==tt if side==0 else key[1]==ss):continue
   target=endpoint(key,side,oldar)
   if target not in ri:continue
   edge=len(re);re.append([ri[key],ri[target],side,ar]);source_dim,target_dim=rd[ri[key]],rd[ri[target]]
   if key in ni and target in ni and (ni[key],side,oldar) in lookup:
    triples=entries[lookup[ni[key],side,oldar]]
    if triples:
     mat=dense(source_dim,target_dim)
     for row,col,x in triples:mat[row][col]=sc(x)
     ra.append((f'a{edge}',mat))
   mat=dense(pd[ri[key]],pd[ri[target]]);nonzero=False
   for row,(l,lr,r,rr0) in enumerate(pg[key]):
    small=la[ar][lr] if side==0 else ra_small[ar][rr0]
    for col,c in enumerate(small):
     if c.is_zero:continue
     state=(ss,col,r,rr0) if side==0 else (l,lr,tt,col)
     dest,dcol=pos[state];assert dest==target;mat[row][dcol]=c;nonzero=True
   if nonzero:pa.append((f'a{edge}',mat))
rp=qpa.PathAlgebra(f,qpa.Quiver([f'v{i}' for i in range(len(rnodes))],[(f'v{s}',f'v{t}',f'a{i}') for i,(s,t,_,_) in enumerate(re)]))
F=rp.module_from_matrices(rd,ra);P=rp.module_from_matrices(pd,pa);assert F.dimension==9308 and P.dimension==4096
log('native external projective and target constructed',P.dimension,F.dimension)
homomorphisms=[]
for key0,value0 in [(k1,g1),(k2,g2)]:
 matrices=[dense(n,m) for n,m in zip(pd,rd,strict=True)]
 for (l,lr),(ln,lg) in LW.items():
  key,value=key0,value0
  for name in ln:
   ar=rarray[rindex[name]];value=action(key,0,ar).image(value);key=endpoint(key,0,ar)
  for (r,rr0),(rn,rg) in RW.items():
   kk,vv=key,value
   for name in rn:
    ar=rarray[rindex[name]];vv=action(kk,1,ar).image(vv);kk=endpoint(kk,1,ar)
   target,row=pos[l,lr,r,rr0];assert kk==target
   if vv.is_zero:continue
   for c,x in enumerate(vv.external_representation[0]):matrices[ri[target]][row][vrows[ni[target]][c]]=x
 h=P.homomorphism_to(F,matrices);assert h.image_module().dimension==1152
 homomorphisms.append(h);log('individual projective-map image',h.image_module().dimension)
PP=qpa.MatrixModule.direct_sum([P,P]);projection=PP.direct_sum_projections()
combined=projection[0].compose(homomorphisms[0])+projection[1].compose(homomorphisms[1])
N=combined.image_inclusion();assert N.source.dimension==1980
quotient=N.cokernel();assert quotient.dimension==7328
log('compatible sum and quotient',N.source.dimension,quotient.dimension)
qactions=[sparse(mat) for mat in quotient.arrow_matrices]
def vector_record(key,value):
 return {'graded_vertex':list(key),'input_vertex_index':ni[key],'coordinates':[[vrows[ni[key]][r],sval(x)] for r,x in enumerate(value.external_representation[0]) if not x.is_zero]}
payload={'date':datetime.now().astimezone().isoformat(),'agent':'OpenAI coding agent','backend':'Python QPA','qpa_version':version('qpa-rust'),'field':'Q','scope':'Actual compatible lifts, their 1980-dimensional subbimodule and the 7328-dimensional connecting quotient. The final connecting arrows and defining path relations are not yet extracted.','final_arc_presentation_complete':False,'module_dimension':7328,'triangular_algebra_dimension':7708,'removed_dimension':1980,'individual_removed_dimensions':[1152,1152],'intersection_dimension':324,'graded_vertices':[list(k) for k in rnodes],'graded_dimension_vector':quotient.dimension_vector,'arrows':re,'arrow_actions':qactions,'source_dimension_vector':rd,'submodule_dimension_vector':N.source.dimension_vector,'submodule_inclusion':[sparse(mat) for mat in N.vertex_matrices],'quotient_projection':[sparse(mat) for mat in N.cokernel_projection().vertex_matrices],'compatible_lift_space_dimensions':[dim(wrkey),dim(wlkey)],'left_radical_dimension_at_w_r':Lm[wrkey].source.dimension,'w_r':vector_record(wrkey,wr),'w_l':vector_record(wlkey,wl),'socle_test':vector_record(sk,soc),'generators':[vector_record(k1,g1),vector_record(k2,g2)],'row_extension':{'G_dimension_vector':G.dimension_vector,'H_dimension_vector':H.dimension_vector,'G_actions':[sparse(mat) for mat in G.arrow_matrices],'H_actions':[sparse(mat) for mat in H.arrow_matrices],'inclusion':[sparse(mat) for mat in inclusion.vertex_matrices],'top_kernel_dimension_vector':kernel.source.dimension_vector,'selected_u':[[sval(x) for x in row] for row in u.external_representation]},'source_inputs':[{'path':str(path),'sha256':sha256(path.read_bytes()).hexdigest()} for path in [args.input,root/'factor-swap-full-basic.json',root/'arc-diagonal-core-compact.json']],'elapsed_seconds':time.monotonic()-start,'maxrss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
args.output.write_text(json.dumps(payload,indent=2)+'\n');log('saved',args.output)
