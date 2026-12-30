"""Extract a finite expanded bimodule presentation of the connecting quotient."""
import argparse,json,time,resource
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import qpa
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--input',type=Path,default=Path('data/auslander-reiten-counterexample/arc-connecting-quotient.json'));mode=ap.add_mutually_exclusive_group(required=True);mode.add_argument('--output',type=Path);mode.add_argument('--verify',type=Path);ap.add_argument('--top-only',action='store_true');ap.add_argument('--markdown',type=Path);ap.add_argument('--verification-output',type=Path);args=ap.parse_args()
saved=json.loads(args.verify.read_text()) if args.verify else None
resource.setrlimit(resource.RLIMIT_AS,(18*1024**3,18*1024**3));resource.setrlimit(resource.RLIMIT_CORE,(0,0));start=time.monotonic()
def log(*a):print(round(time.monotonic()-start,2),*a,flush=True)
f=qpa.Field.rational();zero=f.element(0);one=f.element(1)
def sc(x):x=Fraction(x);return f.element(x.numerator,x.denominator)
def sval(c):return c.numerator if c.denominator=='1' else c.numerator+'/'+c.denominator
def sparse(mat):return [[i,j,sval(c)] for i,row in enumerate(mat) for j,c in enumerate(row) if not c.is_zero]
def dense(n,m):return [[zero]*max(1,m) for _ in range(max(1,n))]
root=Path('data/auslander-reiten-counterexample');rec=json.loads(args.input.read_text());core=json.loads((root/'arc-diagonal-core-compact.json').read_text());basic=json.loads((root/'arc-basic-connecting-bimodule.json').read_text())
from hashlib import sha256
from datetime import datetime
from importlib.metadata import version
if saved:
 sources={entry['path']:entry['sha256'] for entry in saved['source_inputs']}
 for path in [args.input,root/'arc-diagonal-core-compact.json',root/'arc-basic-connecting-bimodule.json']:assert sources[str(path)]==sha256(path.read_bytes()).hexdigest()
def check_markdown(path,vertices,quiver,all_relations):
 import re
 text=path.read_text();blocks=re.findall(r'```text\n(.*?)\n```',text,re.S);assert len(blocks)==2
 parsed_arrows=[]
 for line in blocks[0].splitlines():
  match=re.fullmatch(r'(\w+): (\w+) -> (\w+)',line);assert match is not None
  name,s,t=match.groups();parsed_arrows.append([s,t,name])
 assert parsed_arrows==quiver
 parsed=[]
 for line in blocks[1].splitlines():
  terms=[]
  for term in line.replace(' - ',' + -').split(' + '):
   sign=-1 if term.startswith('-') else 1;parts=term.removeprefix('-').split('*')
   coefficient=sign*int(parts.pop(0)) if parts[0].isdigit() else sign
   terms.append([parts,str(coefficient)])
  parsed.append(terms)
 assert parsed==all_relations
 assert f'Vertices: {", ".join(vertices)}.' in text
rarray=basic['retained_core_arrow_indices'];degrees=[basic['basic_arrow_degrees'][i] for i in rarray]
nodes=[tuple(k) for k in rec['graded_vertices']];ni={k:i for i,k in enumerate(nodes)};md=rec['graded_dimension_vector'];edges=rec['arrows'];data=rec['arrow_actions']
cover=qpa.PathAlgebra(f,qpa.Quiver([f'v{i}' for i in range(len(nodes))],[(f'v{s}',f'v{t}',f'a{i}') for i,(s,t,_,_) in enumerate(edges)]))
acts=[]
for i,((s,t,_,_),entries) in enumerate(zip(edges,data,strict=True)):
 if not entries:continue
 mat=dense(md[s],md[t])
 for row,col,c in entries:mat[row][col]=sc(c)
 acts.append((f'a{i}',mat))
M=cover.module_from_matrices(md,acts);assert M.dimension==7328
lin=qpa.PathAlgebra(f,qpa.Quiver(['v'],[]));spaces={}
def space(n):
 if n not in spaces:spaces[n]=lin.module_from_integer_matrices([n],[])
 return spaces[n]
def lm(n,m,mat):return space(n).homomorphism_to(space(m),[mat if n and m else dense(n,m)])
def graded_top(module,edge_list):
 dims=module.dimension_vector;mats=module.arrow_matrices;incoming=defaultdict(list)
 for i,(s,t,_,_) in enumerate(edge_list):
  if dims[s] and dims[t]:incoming[t].append(i)
 td=[];projections=[]
 for n,d in enumerate(dims):
  rows=[row for i in incoming[n] for row in mats[i]]
  relation=lm(len(rows),d,rows);proj=relation.cokernel_projection()
  td.append(proj.range.dimension);projections.append(proj.vertex_matrices[0])
 # Check the assembled quotient map over the full support quiver as well.
 semisimple=module.right_acting_algebra.right_module_over_path_algebra_with_dimensions(td,[])
 quotient_map=module.homomorphism_to(semisimple,projections);assert quotient_map.is_surjective
 return td,projections
TD,TP=graded_top(M,edges);log('connecting-arrow count',sum(TD))
generators=[]
for n,d in enumerate(TD):
 if not d:continue
 projection=lm(md[n],d,TP[n])
 for i in range(d):
  row=[zero]*d;row[i]=one
  lift=projection.preimage_representative(space(d).element([row]));assert lift is not None
  generators.append((nodes[n],lift.external_representation[0]))
if saved:
 generators=[]
 for g in saved['connecting_generators']:
  key=tuple(g['node']);row=[zero]*md[ni[key]]
  for i,c in g['coordinates']:row[i]=sc(c)
  generators.append((key,row))
 assert len(generators)==sum(TD)
forecast=sum(sum(row[k[0]] for row in core['cartan'])*sum(core['cartan'][k[1]]) for k,row in generators)
log('projective presentation source dimension',forecast)
if args.top_only:
 args.output.write_text(json.dumps({'field':'Q','connecting_arrow_count':len(generators),'generators':[{'node':list(k),'coordinates':[[i,sval(c)] for i,c in enumerate(row) if not c.is_zero]} for k,row in generators],'projective_source_dimension':forecast},indent=2)+'\n')
 raise SystemExit

# Native factor projectives give a genuine finite projective bimodule cover.
rpath=qpa.PathAlgebra(f,qpa.Quiver(core['vertices'],[tuple(a) for a in core['arrows']]))
def word(algebra,names):
 z=algebra.generator(names[0])
 for n in names[1:]:z=z*algebra.generator(n)
 return z
relations=[]
for terms in core['relations']:
 z=rpath.zero()
 for names,c in terms:z+=word(rpath,names).scale_left(sc(c))
 relations.append(z)
R=rpath.quotient(relations);assert int(R.dimension())==190
RO=R.opposite();LP=RO.indecomposable_projectives();RP=R.indecomposable_projectives();rindex={n:i for i,(_,_,n) in enumerate(core['arrows'])}
arrows=[(core['vertices'].index(s),core['vertices'].index(t),n) for s,t,n in core['arrows']]
assert RO.quiver.arrows==[(t+'_op',s+'_op',n+'_op') for s,t,n in core['arrows']]
def metadata(algebra,projectives):
 out=[]
 for pr in projectives:
  gen=pr.minimal_generating_set()[0];answer={}
  for b in algebra.canonical_basis_object().basis_vectors:
   image=gen.act_by_quotient_element(b)
   if image.is_zero:continue
   assert len(image.support_vertices)==1;j=image.support_vertices[0]-1
   nonzero=[i for i,x in enumerate(image.external_representation[j]) if not x.is_zero]
   assert len(nonzero)==1 and image.external_representation[j][nonzero[0]]==one
   names=[g.name.removesuffix('_op') for g in b.representative.terms[0][0].walk_or_vertex()];names=[n for n in names if n in rindex]
   degree=[sum(degrees[rindex[n]][i] for n in names) for i in [0,1]]
   answer[j,nonzero[0]]=(names,degree)
  assert len(answer)==pr.dimension;out.append(answer)
 return out
LW,RW=metadata(RO,LP),metadata(R,RP)
pg=defaultdict(list);position={}
for g,(key,row) in enumerate(generators):
 for (l,lr),(ln,lg) in LW[key[0]].items():
  for (r,rr),(rn,rg) in RW[key[1]].items():
   target=(l,r,key[2]+lg[0]+rg[0],key[3]+lg[1]+rg[1]);position[g,l,lr,r,rr]=(target,len(pg[target]));pg[target].append((g,l,lr,r,rr))
allnodes=sorted(set(nodes)|set(pg));index={k:i for i,k in enumerate(allnodes)};pd=[len(pg[k]) for k in allnodes];nd=[md[ni[k]] if k in ni else 0 for k in allnodes]
assert sum(pd)==forecast
lookup={(s,side,a):i for i,(s,t,side,a) in enumerate(edges)}
def endpoint(key,side,ar):
 l,r,d,c=key;s,t,n=arrows[ar];dd,cc=degrees[ar];assert (l==t if side==0 else r==s)
 return (s,r,d+dd,c+cc) if side==0 else (l,t,d+dd,c+cc)
pe=[];pacts=[];macts=[];smallL=[pr.arrow_matrices for pr in LP];smallR=[pr.arrow_matrices for pr in RP];entries_count=0
for key in allnodes:
 for side in [0,1]:
  for ar,(s,t,name) in enumerate(arrows):
   if not (key[0]==t if side==0 else key[1]==s):continue
   target=endpoint(key,side,ar)
   if target not in index:continue
   edge=len(pe);pe.append([index[key],index[target],side,ar]);entries_count+=max(1,len(pg[key]))*max(1,len(pg[target]))
   if key in ni and target in ni and (ni[key],side,ar) in lookup:
    entries=data[lookup[ni[key],side,ar]]
    if entries:
     mat=dense(md[ni[key]],md[ni[target]])
     for row,col,c in entries:mat[row][col]=sc(c)
     macts.append((f'a{edge}',mat))
   mat=dense(len(pg[key]),len(pg[target]));nonzero=False
   for row,(g,l,lr,r,rr) in enumerate(pg[key]):
    gl,gr,*_=generators[g][0];small=smallL[gl][ar][lr] if side==0 else smallR[gr][ar][rr]
    for col,c in enumerate(small):
     if c.is_zero:continue
     state=(g,s,col,r,rr) if side==0 else (g,l,lr,t,col);dest,dcol=position[state];assert dest==target
     mat[row][dcol]=c;nonzero=True
   if nonzero:pacts.append((f'a{edge}',mat))
log('projective matrix entries',entries_count,'largest vertex',max(pd),'support vertices',len(allnodes))
pcover=qpa.PathAlgebra(f,qpa.Quiver([f'v{i}' for i in range(len(allnodes))],[(f'v{s}',f'v{t}',f'a{i}') for i,(s,t,_,_) in enumerate(pe)]))
P=pcover.module_from_matrices(pd,pacts);M2=pcover.module_from_matrices(nd,macts);assert P.dimension==forecast and M2.dimension==7328
log('projective and target constructed')
# All evaluation and path action use native QPA linear maps on homogeneous
# pieces. Host code only places their matrices in the external-product basis.
operators={}
def action(key,side,ar):
 ck=key,side,ar
 if ck not in operators:
  target=endpoint(key,side,ar);n=md[ni[key]] if key in ni else 0;m=md[ni[target]] if target in ni else 0;mat=dense(n,m)
  if key in ni and (ni[key],side,ar) in lookup:
   for row,col,c in data[lookup[ni[key],side,ar]]:mat[row][col]=sc(c)
  operators[ck]=lm(n,m,mat)
 return operators[ck]
hm=[dense(n,m) for n,m in zip(pd,nd,strict=True)]
for g,(gkey,grow) in enumerate(generators):
 initial=space(len(grow)).element([grow])
 for (l,lr),(ln,lg) in LW[gkey[0]].items():
  key,value=gkey,initial
  for name in ln:
   ar=rindex[name];value=action(key,0,ar).image(value);key=endpoint(key,0,ar)
  for (r,rr),(rn,rg) in RW[gkey[1]].items():
   kk,vv=key,value
   for name in rn:
    ar=rindex[name];vv=action(kk,1,ar).image(vv);kk=endpoint(kk,1,ar)
   target,row=position[g,l,lr,r,rr];assert kk==target
   if not vv.is_zero:hm[index[target]][row]=vv.external_representation[0]
 log('generator evaluated',g)
cover_map=P.homomorphism_to(M2,hm);assert cover_map.is_surjective
kernel=cover_map.kernel_inclusion();K=kernel.source;assert K.dimension==P.dimension-7328
log('presentation kernel',K.dimension)
KTD,KTP=graded_top(K,pe);log('bimodule relation count',sum(KTD))
km=kernel.vertex_matrices
# A basis of K/rad(R^e)K generates K by finite-dimensional Nakayama.
from math import gcd,lcm
from functools import reduce
def primitive(terms):
 denominator=lcm(*(c.denominator for path,c in terms));values=[int(c*denominator) for path,c in terms];common=reduce(gcd,map(abs,values));sign=1 if values[0]>0 else -1
 return [[path,str(value//common*sign)] for (path,c),value in zip(terms,values,strict=True)]
expanded=[];descriptors=[]
if not saved:
 for n,count in enumerate(KTD):
  if not count:continue
  proj=lm(K.dimension_vector[n],count,KTP[n]);inc=lm(K.dimension_vector[n],pd[n],km[n])
  for j in range(count):
   row=[zero]*count;row[j]=one;lift=proj.preimage_representative(space(count).element([row]));assert lift is not None
   value=inc.image(lift).external_representation[0];terms=[]
   for col,c in enumerate(value):
    if c.is_zero:continue
    g,l,lr,r,rr=pg[allnodes[n]][col];gl,gr,*_=generators[g][0]
    left=LW[gl][l,lr][0];right=RW[gr][r,rr][0]
    path=['l'+str(rindex[name]) for name in reversed(left)]+[f'b{g}']+['u'+str(rindex[name]) for name in right]
    assert len(path)>=2
    terms.append((path,Fraction(sval(c))))
   expanded.append(primitive(terms));descriptors.append(list(allnodes[n]))
else:
 expanded=saved['connecting_relations'];descriptors=saved['connecting_relation_vertices_and_degrees']
# Verify the displayed paths themselves, not only the intermediate kernel rows.
left_cache={};right_cache={};top_images=defaultdict(list)
def factor_value(which,vertex,names):
 cache=left_cache if which==0 else right_cache;ck=vertex,tuple(names)
 if ck not in cache:
  pr=LP[vertex] if which==0 else RP[vertex];value=pr.minimal_generating_set()[0]
  for n in (reversed(names) if which==0 else names):
   algebra=RO if which==0 else R;value=value.act_by_quotient_element(algebra.generator('a'+n[1:]+('_op' if which==0 else '')))
  cache[ck]=value
 return cache[ck]
arrow_endpoints={prefix+str(i):(layer+str(s),layer+str(t)) for prefix,layer in [('l','L'),('u','U')] for i,(s,t,name) in enumerate(arrows)}
arrow_endpoints.update({f'b{g}':(f'L{key[0]}',f'U{key[1]}') for g,(key,row) in enumerate(generators)})
for terms,descriptor in zip(expanded,descriptors,strict=True):
 key=tuple(descriptor);n=index[key];row=[zero]*pd[n]
 for path,c in terms:
  current=f'L{key[0]}'
  for name in path:
   ss,tt=arrow_endpoints[name];assert ss==current;current=tt
  assert current==f'U{key[1]}'
  bridges=[i for i,name in enumerate(path) if name.startswith('b')];assert len(bridges)==1
  pos=bridges[0];assert all(name.startswith('l') for name in path[:pos]) and all(name.startswith('u') for name in path[pos+1:])
  g=int(path[pos][1:]);gl,gr,*_=generators[g][0]
  lv=factor_value(0,gl,path[:pos]);rv=factor_value(1,gr,path[pos+1:])
  for l,lrvec in enumerate(lv.external_representation):
   for lr,x in enumerate(lrvec):
    if x.is_zero:continue
    for r,rrvec in enumerate(rv.external_representation):
     for rr,y in enumerate(rrvec):
      if y.is_zero:continue
      dest,col=position[g,l,lr,r,rr];assert dest==key;row[col]+=sc(c)*x*y
 value=space(pd[n]).element([row]);inc=lm(K.dimension_vector[n],pd[n],km[n]);preimage=inc.preimage_representative(value);assert preimage is not None
 assert lm(pd[n],nd[n],hm[n]).image(value).is_zero
 proj=lm(K.dimension_vector[n],KTD[n],KTP[n]);top_images[n].append(proj.image(preimage).external_representation[0])
for n,count in enumerate(KTD):
 if count:assert lm(len(top_images[n]),count,top_images[n]).image_module().dimension==count
log('expanded relations checked: zero images and generation of the full kernel')
internal=[[[[prefix+name[1:] for name in names],c] for names,c in terms] for prefix in ['l','u'] for terms in core['relations']]
vertices=[prefix+str(i) for prefix in ['L','U'] for i in range(4)]
quiver=[[prefix+str(s),prefix+str(t),aprefix+str(i)] for prefix,aprefix in [('L','l'),('U','u')] for i,(s,t,name) in enumerate(arrows)]
quiver += [[f'L{key[0]}',f'U{key[1]}',f'b{g}'] for g,(key,row) in enumerate(generators)]
if saved:
 assert saved['vertices']==vertices and saved['arrows']==quiver and saved['internal_relations']==internal
 assert saved['dimension']==7708 and saved['connecting_bimodule_dimension']==7328
 assert saved['projective_presentation_source_dimension']==P.dimension and saved['presentation_kernel_dimension']==K.dimension
 assert saved['connecting_relation_count']==len(expanded)==sum(KTD)
 if args.markdown:check_markdown(args.markdown,vertices,quiver,internal+expanded)
 log('VERIFIED',len(vertices),'vertices',len(quiver),'arrows',len(internal)+len(expanded),'relations; dimension',7708)
 if args.verification_output:
  verification={'date':datetime.now().astimezone().isoformat(),'agent':'OpenAI coding agent','backend':'Python QPA','qpa_version':version('qpa-rust'),'field':'Q','scope':'The saved expanded relations, their path incidences, zero images, and generation of the full presentation kernel. Not an independent all-degree ARC audit.','presentation_sha256':sha256(args.verify.read_bytes()).hexdigest(),'markdown_sha256':sha256(args.markdown.read_bytes()).hexdigest() if args.markdown else None,'verified':True,'vertices':len(vertices),'arrows':len(quiver),'relations':len(internal)+len(expanded),'dimension':7708,'projective_source_dimension':P.dimension,'kernel_dimension':K.dimension,'elapsed_seconds':time.monotonic()-start,'maxrss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
  args.verification_output.write_text(json.dumps(verification,indent=2)+'\n')
 raise SystemExit
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
payload={'date':datetime.now().astimezone().isoformat(),'agent':'OpenAI coding agent','backend':'Python QPA','qpa_version':version('qpa-rust'),'field':'Q','scope':'Expanded bound-quiver presentation of the materialized graded instance of the recorded ARC construction. Identification uses the saved normalized extensions and compatible quotient; the all-degree proof is inherited, not independently audited.','final_arc_presentation_complete':True,'vertices':vertices,'arrows':quiver,'internal_relations':internal,'connecting_relations':expanded,'connecting_relation_vertices_and_degrees':descriptors,'connecting_generators':[{'node':list(k),'coordinates':[[i,sval(c)] for i,c in enumerate(row) if not c.is_zero]} for k,row in generators],'dimension':7708,'connecting_bimodule_dimension':7328,'projective_presentation_source_dimension':P.dimension,'presentation_kernel_dimension':K.dimension,'connecting_arrow_count':len(generators),'connecting_relation_count':len(expanded),'checks':{'cover_surjective':True,'expanded_relations_have_zero_images':True,'expanded_relations_generate_kernel_modulo_radical':True,'internal_core_dimension':190},'source_inputs':[{'path':str(path),'sha256':sha256(path.read_bytes()).hexdigest()} for path in [args.input,root/'arc-diagonal-core-compact.json',root/'arc-basic-connecting-bimodule.json']],'elapsed_seconds':time.monotonic()-start,'maxrss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
args.output.write_text(json.dumps(payload,indent=2)+'\n');log('saved',args.output)
if args.markdown:
 lines=['# Expanded rational ARC bound quiver','',f'Date: {payload["date"]}','Agent: OpenAI coding agent','','Paths multiply in traversal order. Every expression below is zero. The field is Q.','',f'Vertices: {", ".join(vertices)}.',f'Arrows: {len(quiver)}. Defining relations: {len(internal)+len(expanded)}. Dimension: 7708.','','## Arrows','','```text']
 lines += [f'{name}: {s} -> {t}' for s,t,name in quiver];lines += ['```','','## Defining relations','','```text']
 for terms in internal+expanded:
  expression=' + '.join(('*'.join(names) if c=='1' else '-'+ '*'.join(names) if c=='-1' else c+'*'+'*'.join(names)) for names,c in terms).replace(' + -',' - ')
  lines.append(expression)
 lines += ['```','','This is the finite expanded list, not an extraction algorithm. See','[the verification and identification record](arc-explicit-presentation.md)','for the bimodule presentation proof, exact scope, local data and regeneration commands.','']
 args.markdown.write_text('\n'.join(lines))
 check_markdown(args.markdown,vertices,quiver,internal+expanded)
