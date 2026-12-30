"""Cut F semidirect C2 by the five basic idempotents, using exact QPA images."""
import argparse,json,re,time,resource
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from hashlib import sha256
from datetime import datetime
from importlib.metadata import version
import qpa
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--input',type=Path,default=Path('data/auslander-reiten-counterexample/arc-equivariant-connecting-bimodule.json'));ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
resource.setrlimit(resource.RLIMIT_AS,(8*1024**3,8*1024**3));resource.setrlimit(resource.RLIMIT_CORE,(0,0))
start=time.monotonic()
def log(*a):print(round(time.monotonic()-start,2),*a,flush=True)
f=qpa.Field.rational();zero=f.element(0);one=f.element(1)
def sc(x):
 x=Fraction(x);return f.element(x.numerator,x.denominator)
def sval(c):return c.numerator if c.denominator=='1' else c.numerator+'/'+c.denominator
def sparse(mat):return [[i,j,sval(c)] for i,row in enumerate(mat) for j,c in enumerate(row) if not c.is_zero]
root=Path('data/auslander-reiten-counterexample');record=json.loads(args.input.read_text());core=json.loads((root/'tensor-first-core.json').read_text());basic=json.loads((root/'factor-swap-full-basic.json').read_text());retained=json.loads((root/'factor-swap-core-corner.json').read_text())
assert record['module_dimension']==10896 and record['field']=='Q'
fnodes=record['graded_vertices'];fd=record['graded_dimension_vector'];fc=record['component_labels'];fe=record['arrows'];fa=record['arrow_actions']
clusters=defaultdict(list);where={};fkey={}
for n,(l,r,a,b,c) in enumerate(fnodes):
 key=(l,r,a+b,c);fkey[n]=key
 for row in range(fd[n]):where[n,row]=len(clusters[key]);clusters[key].append((n,row))
log('ambient blocks',len(clusters),'maximum dimension',max(map(len,clusters.values())))
lin=qpa.PathAlgebra(f,qpa.Quiver(['v'],[]));spaces={};identities={}
def space(n):
 if n not in spaces:spaces[n]=lin.module_from_integer_matrices([n],[])
 return spaces[n]
def ident(n):
 if n not in identities:identities[n]=space(n).identity()
 return identities[n]
def dim(key):return len(clusters.get(key,[]))
def linmap(a,b,mat=None):
 if mat is None:return space(a).zero_map_to(space(b))
 if not a or not b:mat=[[zero]*max(1,b) for _ in range(max(1,a))]
 return space(a).homomorphism_to(space(b),[mat])
def dense(a,b):return [[zero]*max(1,b) for _ in range(max(1,a))]
arrows=[(core['vertices'].index(s),core['vertices'].index(t),n) for s,t,n in core['arrows']];ai={n:i for i,(_,_,n) in enumerate(arrows)}
sv=[0,2,1,3]
def swap_name(n):
 if n in core['vertices']:return {'ee':'ee','ef':'fe','fe':'ef','ff':'ff'}[n]
 return 'w' if n=='w' else n[0]+('2' if n[1]=='1' else '1')+n[2:]
def swap_key(k):l,r,d,c=k;return (sv[l],sv[r],d,c)
def grade(word):
 d=c=0
 for n in word:
  if n in core['vertices']:continue
  d+=2 if n=='w' or n[0]=='x' else 1;c+=int(n=='w')
 return d,c
def endpoints(word):
 if len(word)==1 and word[0] in core['vertices']:
  v=core['vertices'].index(word[0]);return v,v
 return arrows[ai[word[0]]][0],arrows[ai[word[-1]]][1]
edge_by=defaultdict(list)
for i,(s,t,side,a) in enumerate(fe):edge_by[fkey[s],side,a].append(i)
generator_cache={};swap_cache={};word_cache={}
def generator(key,side,a):
 cachekey=key,side,a
 if cachekey not in generator_cache:
  l,r,d,c=key;s,t,name=arrows[a];dd,cc=grade([name]);assert (l==t if side==0 else r==s)
  target=(s,r,d+dd,c+cc) if side==0 else (l,t,d+dd,c+cc)
  mat=dense(dim(key),dim(target))
  for edge in edge_by[cachekey]:
   ns,nt,_,_=fe[edge];assert fkey[nt]==target
   for row,col,x in fa[edge]:mat[where[ns,row]][where[nt,col]]+=sc(x)
  generator_cache[cachekey]=target,linmap(dim(key),dim(target),mat)
 return generator_cache[cachekey]
def swap(key):
 if key not in swap_cache:
  target=swap_key(key);mat=dense(dim(key),dim(target))
  for n in {n for n,_ in clusters.get(key,[])}:
   nt=record['swap_vertex_permutation'][n];assert fkey[nt]==target
   for row,col,x in record['factor_swap_matrices'][n]:mat[where[n,row]][where[nt,col]]=sc(x)
  swap_cache[key]=linmap(dim(key),dim(target),mat)
 return swap_cache[key]
def act_word(key,word,side):
 s,t=endpoints(word)
 if not (key[0]==t if side==0 else key[1]==s):return None
 ck=key,word,side
 if ck not in word_cache:
  out=ident(dim(key));target=key
  for name in (reversed(word) if side==0 else word):
   if name in core['vertices']:continue
   target,h=generator(target,side,ai[name]);out=out.compose(h)
  word_cache[ck]=target,out
 return word_cache[ck]
# Resolve every published tensor-basis arrow image as an exact E path.
tensor_words={};ecorners=[[0]*4 for _ in range(4)];etraces=[[0]*4 for _ in range(4)]
for expression,entries in zip(core['normal_basis'],core['basis_image_sparse_coordinates'],strict=True):
 terms=re.findall(r'\((-?\d+)\)\*([A-Za-z0-9_*^]+)',expression);assert len(terms)==1 and terms[0][0]=='1' and len(entries)==1
 word=[]
 for tok in terms[0][1].split('*'):
  name,_,power=tok.partition('^');word += [name]*int(power or 1)
 label,c=entries[0];tensor_words[label//20,label%20]=(tuple(word),Fraction(1)/Fraction(c))
 s,t=endpoints(word);ecorners[s][t]+=1
 if label//20==label%20:etraces[s][t]+=1
arrow_terms=[];degrees=[]
for entries in basic['arrow_images']:
 terms=[]
 for (i,j,g),c in entries:
  word,factor=tensor_words[i,j];terms.append((sc(Fraction(c)*factor),word,g))
 assert len({grade(w) for c,w,g in terms})==1
 arrow_terms.append(terms);degrees.append(grade(terms[0][1]))
def normalized_image(entries):return {tuple(k):Fraction(c) for k,c in entries if Fraction(c)}
retained_arrows=[next(j for j,z in enumerate(basic['arrow_images']) if normalized_image(z)==normalized_image(x)) for x in retained['arrow_images']]
assert retained_arrows==list(range(12))+[13]
# Each corner basis has two explicit parity components in F semidirect C2.
types=[(0,1),(0,-1),(1,0),(3,1),(3,-1)];pieces={}
weights=sorted({(d,c) for l,r,d,c in clusters})
for a,(i,si) in enumerate(types):
 for b,(j,sj) in enumerate(types):
  for d,c in weights:
   key=(i,j,d,c)
   if si and sj:
    n=dim(key)
    if not n:continue
    projector=(ident(n)+swap(key).scale(sc(si*sj))).scale(sc(Fraction(1,2)))
    inclusion=projector.image_inclusion();projection=projector.image_projection();nr=inclusion.source.dimension
    if not nr:continue
    assert inclusion.compose(projection)==space(nr).identity()
    embeddings={0:(key,inclusion),1:(key,inclusion.scale(sc(sj)))};projections={0:projection}
    labels=[]
    for row in inclusion.vertex_matrices[0]:
     support={fc[fn][r] for value,(fn,r) in zip(row,clusters[key],strict=True) if not value.is_zero};assert len(support)==1
     labels.append(support.pop())
   elif si:
    nr=dim(key)
    if not nr:continue
    embeddings={0:(key,ident(nr)),1:(swap_key(key),swap(key).scale(sc(si)))};projections={0:ident(nr)};labels=[fc[n][r] for n,r in clusters[key]]
   elif sj:
    nr=dim(key)
    if not nr:continue
    embeddings={0:(key,ident(nr)),1:(key,ident(nr).scale(sc(sj)))};projections={0:ident(nr)};labels=[fc[n][r] for n,r in clusters[key]]
   else:
    key0=(1,1,d,c);key1=(1,2,d,c);d0,d1=dim(key0),dim(key1);nr=d0+d1
    if not nr:continue
    em0=dense(nr,d0);em1=dense(nr,d1);pr0=dense(d0,nr);pr1=dense(d1,nr)
    for r in range(d0):em0[r][r]=one;pr0[r][r]=one
    for r in range(d1):em1[d0+r][r]=one;pr1[r][d0+r]=one
    embeddings={0:(key0,linmap(nr,d0,em0)),1:(key1,linmap(nr,d1,em1))};projections={0:linmap(d0,nr,pr0),1:linmap(d1,nr,pr1)}
    labels=[fc[n][r] for key in [key0,key1] for n,r in clusters.get(key,[])]
   pieces[a,b,d,c]=(nr,embeddings,projections,labels)
log('basic corner basis',sum(p[0] for p in pieces.values()),'graded pieces',len(pieces))
bnodes=sorted(pieces);bi={k:i for i,k in enumerate(bnodes)};ba=[];bm=[];bs=[];checks=0
bq=[(basic['vertices'].index(s),basic['vertices'].index(t),name) for s,t,name in basic['arrows']]
for key in bnodes:
 a,b,d,c=key;nr,embedding,_,labels=pieces[key]
 for side in [0,1]:
  for arrow,(s,t,name) in enumerate(bq):
   if not (a==t if side==0 else b==s):continue
   dd,cc=degrees[arrow];target=(s,b,d+dd,c+cc) if side==0 else (a,t,d+dd,c+cc)
   raw={}
   for parity,(ambient,embed) in embedding.items():
    for scalar,word,group in arrow_terms[arrow]:
     source=ambient;h=embed
     if side==0 and group:h=h.compose(swap(source));source=swap_key(source)
     if side==1 and parity:word=tuple(swap_name(n) for n in word)
     value=act_word(source,word,side)
     if value is None:continue
     outkey,action=value;result=h.compose(action).scale(scalar);rk=((parity+group)%2,outkey)
     raw[rk]=result if rk not in raw else raw[rk]+result
   if target not in pieces:
    assert all(h.is_zero for h in raw.values());continue
   nc,tembed,projection,tlabels=pieces[target]
   for (parity,ambient),h in raw.items():
    if ambient!=tembed[parity][0]:assert h.is_zero
   result=linmap(nr,nc)
   for parity,proj in projection.items():
    ambient=tembed[parity][0];h=raw.get((parity,ambient),linmap(nr,dim(ambient)))
    result+=h.compose(proj)
   for parity,(ambient,embed) in tembed.items():
    assert result.compose(embed)==raw.get((parity,ambient),linmap(nr,dim(ambient)))
   entries=sparse(result.vertex_matrices[0])
   for r,col,value in entries:assert tlabels[col] in [0,labels[r]]
   edge=len(ba);ba.append([bi[key],bi[target],side,arrow]);bs.append(entries)
   if entries:bm.append((f'a{edge}',result.vertex_matrices[0]))
   checks+=1
cover=qpa.PathAlgebra(f,qpa.Quiver([f'v{i}' for i in range(len(bnodes))],[(f'v{s}',f'v{t}',f'a{i}') for i,(s,t,_,_) in enumerate(ba)]))
F=cover.module_from_matrices([pieces[k][0] for k in bnodes],bm)
corners=[[0]*5 for _ in range(5)];vcorners=[[0]*5 for _ in range(5)]
for (a,b,d,c),(nr,_,_,labels) in pieces.items():corners[a][b]+=nr;vcorners[a][b]+=labels.count(0)
def corner_matrix(original,traces):
 out=[]
 for i,si in types:
  row=[]
  for j,sj in types:
   row.append((original[i][j]+si*sj*traces[i][j])//2 if si and sj else original[1][1]+original[1][2] if not si and not sj else original[i][j])
  out.append(row)
 return out
ftraces=[[0]*4 for _ in range(4)]
for i in [0,3]:
 for j in [0,3]:ftraces[i][j]=int(record['swap_corner_traces'][i//3][j//3])
assert corners==corner_matrix(record['corner_dimensions'],ftraces)
acorners=corner_matrix(ecorners,etraces);assert sum(map(sum,acorners))==232
assert all(corners[i][j]-vcorners[i][j]==2*acorners[i][j] for i in range(5) for j in range(5))
assert sum(sum(row[:4]) for row in corners[:4])==9308
assert sum(sum(row[:4]) for row in vcorners[:4])==8928
log('actions checked',checks,'nonzeros',sum(map(len,bs)),'dimension',F.dimension)
ambient_keys=sorted(clusters);ambient_index={k:i for i,k in enumerate(ambient_keys)}
payload={'date':datetime.now().astimezone().isoformat(),'agent':'OpenAI coding agent','backend':'Python QPA','qpa_version':version('qpa-rust'),'field':'Q','scope':'Five-vertex basic corner of the equivariant connecting bimodule; its four-vertex restriction has dimension 9308. Compatible quotient and final ARC relations are not yet constructed.','final_arc_presentation_complete':False,'module_dimension':F.dimension,'corner_dimension_matrix':corners,'kernel_corner_dimension_matrix':vcorners,'basic_algebra_corner_dimension_matrix':acorners,'graded_vertices':[list(k) for k in bnodes],'graded_dimension_vector':[pieces[k][0] for k in bnodes],'component_labels':[pieces[k][3] for k in bnodes],'arrows':ba,'arrow_actions':bs,'basic_arrow_degrees':[list(x) for x in degrees],'retained_core_arrow_indices':retained_arrows,'retained_vertices':[0,1,2,3],'retained_dimension':9308,'retained_kernel_dimension':8928,'ambient_blocks':[{'key':list(k),'states':[list(x) for x in clusters[k]]} for k in ambient_keys],'corner_embeddings':[[{'parity':g,'ambient_block':ambient_index[ambient],'matrix':sparse(h.vertex_matrices[0])} for g,(ambient,h) in pieces[k][1].items() if dim(ambient)] for k in bnodes],'arrow_reconstruction_checks':checks,'source_inputs':[{'path':str(path),'sha256':sha256(path.read_bytes()).hexdigest()} for path in [args.input,root/'tensor-first-core.json',root/'factor-swap-full-basic.json',root/'factor-swap-core-corner.json']],'elapsed_seconds':time.monotonic()-start,'maxrss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
args.output.write_text(json.dumps(payload,indent=2)+'\n');log('saved',args.output)
