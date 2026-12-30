"""Construct a finite Cherednik fusion bimodule and check four lowering instances.

QPA performs all algebra, module, kernel, cokernel, Hom and Ext computations
with exact rational coefficients. The extension has dimension 352; this is
not a below-336 witness or an all-m Tor certificate.
"""
import json,qpa
from fractions import Fraction
from pathlib import Path
from collections import Counter
f=qpa.Field.rational()
src=json.loads(Path('data/openai-homological-counterexample-audit/cherednik-base64.json').read_text())['presentation']
def sc(a,c):
 c=Fraction(c);return a.scale_left(f.element(c.numerator,c.denominator))
eq=qpa.Quiver(['p_op','n_op'],[tuple(a) for a in src['dual_arrows']]);ep=qpa.PathAlgebra(f,eq)
def relation(p,terms):
 r=p.zero()
 for c,w in terms:r+=sc(p.element(p.quiver.path(w)),c)
 return r
E=ep.quotient([relation(ep,r) for r in src['dual_relations']]);zero=E.zero();lev=4
arrows=[(f'{i}{s}',f'{i+1}{t}',f'{a}_{i}') for i in range(lev-1) for s,t,a in eq.arrows];verts=[f'{i}{s}' for i in range(lev) for s in ['p_op','n_op']];vi={s:i for i,s in enumerate(verts)}
q=qpa.Quiver(verts,arrows);p=qpa.PathAlgebra(f,q);rels=[]
for i in range(lev-2):
 for r in src['dual_relations']:rels.append(relation(p,[(c,[f'{a}_{i+j}' for j,a in enumerate(w)]) for c,w in r]))
G=p.quotient(rels);print('G',G.dimension(),G.cartan_matrix(),flush=True)
# Explicit matrix action and degree-minus-one twisted derivation on E.
one=E.one()
X,Y,C,H=[E.element(sum((ep.element(eq.path([name])) for source,target,name in eq.arrows if name[0]==letter),ep.zero())) for letter in 'xych']
sigma=E.element(ep.element(eq.vertex_path('p_op'))-ep.element(eq.vertex_path('n_op')))
phi_global={
 'x':[[X,zero,zero],[sc(sigma*C,-2),sc(X,-1),zero],[zero,sc(sigma*C,-2),X]],
 'y':[[Y,sigma*C,zero],[zero,sc(Y,-1),sc(sigma*C,-1)],[zero,zero,Y]],
 'c':[[C,zero,zero],[zero,sc(C,-1),zero],[zero,zero,C]],
 'h':[[H+sigma*C,X,zero],[sc(Y,-2),H-sc(sigma*C,2),X],[zero,sc(Y,2),H+sigma*C]],
}
delta_global={
 'x':[[zero,zero,zero],[sc(sigma,-2),zero,zero],[zero,sc(sigma,-2),zero]],
 'y':[[zero,sigma,zero],[zero,zero,sc(sigma,-1)],[zero,zero,zero]],
 'c':[[zero,zero,zero],[zero,sc(one,-2),zero],[zero,zero,zero]],
 'h':[[one+sigma,zero,zero],[zero,one-sc(sigma,2),zero],[zero,zero,one+sigma]],
}
phi={};delta={}
for source,target,name in eq.arrows:
 phi[name]=[];delta[name]=[]
 for j in range(3):
  vertex=str(source) if j%2==0 else ('n_op' if str(source)=='p_op' else 'p_op')
  idem=E.element(ep.element(eq.vertex_path(vertex)))
  phi[name].append([idem*z for z in phi_global[name[0]][j]])
  delta[name].append([idem*z for z in delta_global[name[0]][j]])
def twist(s,j):return s if j%2==0 else ('n_op' if s=='p_op' else 'p_op')
def mm(a,b):return [[sum((a[i][k]*b[k][j] for k in range(3)),zero) for j in range(3)] for i in range(3)]
def add(a,b):return [[a[i][j]+b[i][j] for j in range(3)] for i in range(3)]
def ms(a,c):return [[sc(z,c) for z in row] for row in a]
def evaluate(path):
 ph=[[E.element(ep.element(eq.vertex_path(twist(str(path.source),j)))) if j==k else zero for k in range(3)] for j in range(3)];de=[[zero]*3 for _ in range(3)]
 for d,a in enumerate(path.walk):
  name=str(a);de=add(mm(de,phi[name]),ms(mm(ph,delta[name]),(-1)**d));ph=mm(ph,phi[name])
 return ph,de
# Check all quadratic identities and endpoint support, not just ranks.
for source,target,name in eq.arrows:
 for j in range(3):
  for k in range(3):
   es=E.element(ep.element(eq.vertex_path(twist(str(source),j))))
   et=E.element(ep.element(eq.vertex_path(twist(str(target),k))))
   assert es*phi[name][j][k]*et==phi[name][j][k]
   assert es*delta[name][j][k]*et==delta[name][j][k]
for terms in src['dual_relations']:
 ph=[[zero]*3 for _ in range(3)];de=[[zero]*3 for _ in range(3)]
 for co,w in terms:
  a,b=evaluate(eq.path(w));ph=add(ph,ms(a,co));de=add(de,ms(b,co))
 assert all(z.is_zero for row in ph for z in row)
 assert all(z.is_zero for row in de for z in row)
print('DUAL ACTION AND DERIVATION VALID',flush=True)
def lift(e,i):
 out=G.zero()
 for w,c in e.representative.terms:
  if not 0<=i<=i+w.length<lev:raise ValueError((i,w))
  word=[f'{a}_{i+j}' for j,a in enumerate(w.walk)]
  out+=sc(G.element(p.element(q.path(word) if word else q.vertex_path(f'{i}{w.source}'))),str(c))
 return out
Ps=G.indecomposable_projectives()
def direct(indices):
 summands=[Ps[i] for i in indices];M=qpa.MatrixModule.direct_sum(summands);gens=[]
 for i,P,inc in zip(indices,summands,M.direct_sum_inclusions()):
  row=[[f.element(0)]*d for d in P.dimension_vector];row[i][0]=f.element(1);gens.append(inc.image(P.element(row)))
 return M,gens

def from_images(domain,images,target,indices):
 maps=[]
 for e,index in zip(images,indices):
  h=e.hom_from_projective()
  if h is None:
   P=Ps[index];h=P.homomorphism_to(target,[[[0]*max(1,target.dimension_vector[v]) for _ in range(max(1,P.dimension_vector[v]))] for v in range(8)])
  maps.append(h)
 mat=[]
 for v in range(8):
  rows=[row[:target.dimension_vector[v]] for h in maps for row in h.vertex_matrices[v][:h.source.dimension_vector[v]]]
  if not domain.dimension_vector[v] or not target.dimension_vector[v]:rows=[[0]*max(1,target.dimension_vector[v]) for _ in range(max(1,domain.dimension_vector[v]))]
  mat.append(rows)
 return domain.homomorphism_to(target,mat)
rows={}
for i in range(4):
 for s in ['p_op','n_op']:
  labels=([('w',j) for j in range(3)] if i else [])+[('b',j) for j in range(3)]
  inds=[vi[f'{i-(kind=="w")}{twist(s,j)}'] for kind,j in labels]
  F,gen=direct(inds);gens=dict(zip(labels,gen));domain_inds=[];images=[]
  for a in E.canonical_basis():
   pa=a.leading_monomial
   if pa.length!=4-i or str(pa.source)!=s:continue
   ph,de=evaluate(pa)
   for j in range(3):
    domain_inds.append(vi[f'3{twist(str(pa.target),j)}']);image=F.element([[f.element(0)]*d for d in F.dimension_vector])
    for k in range(3):
     if i:image+=gens['w',k].act_by(lift(ph[k][j],i-1))
     image-=gens['b',k].act_by(lift(de[k][j],i))
    images.append(image)
  Q,_=direct(domain_inds);d=from_images(Q,images,F,domain_inds);assert d.kernel().is_zero
  pi=d.cokernel_projection();J=pi.range
  rows[i,s]={'F':F,'indices':inds,'gens':gens,'labels':labels,'Q':Q,'d':d,'pi':pi,'J':J}
  print('ROW',i,s,F.dimension,Q.dimension,J.dimension,J.dimension_vector,flush=True)
print('A dim',int(G.dimension())+sum(r['J'].dimension for r in rows.values()),flush=True)
left={}
for i in range(3):
 for s,t,name in eq.arrows:
  srcrow=rows[i+1,str(t)];dstrow=rows[i,str(s)];target=dstrow['F'];ims=[]
  for kind,j in srcrow['labels']:
   image=target.element([[f.element(0)]*d for d in target.dimension_vector])
   for k in range(3):
    if kind=='w':
     if i:image-=dstrow['gens']['w',k].act_by(lift(phi[name][k][j],i-1))
     image+=dstrow['gens']['b',k].act_by(lift(delta[name][k][j],i))
    else:image+=dstrow['gens']['b',k].act_by(lift(phi[name][k][j],i))
   ims.append(image)
  fmap=from_images(srcrow['F'],ims,target,srcrow['indices']).compose(dstrow['pi']);assert srcrow['d'].compose(fmap).is_zero
  sourceJ,targetJ=srcrow['J'],dstrow['J'];mats=[]
  for v in range(8):
   rr=[]
   for j in range(sourceJ.dimension_vector[v]):
    coords=[[f.element(0)]*d for d in sourceJ.dimension_vector];coords[v][j]=f.element(1)
    pre=srcrow['pi'].preimage_representative(sourceJ.element(coords));assert pre is not None
    rr.append(fmap.image(pre).external_representation[v])
   if not sourceJ.dimension_vector[v] or not targetJ.dimension_vector[v]:rr=[[0]*max(1,targetJ.dimension_vector[v]) for _ in range(max(1,sourceJ.dimension_vector[v]))]
   mats.append(rr)
  left[f'{name}_{i}']=sourceJ.homomorphism_to(targetJ,mats)
print('LEFT ACTIONS',len(left),flush=True)
for rel in rels:
 mats=None;sourceM=targetM=None
 for path,c in rel.terms:
  maps=[left[str(a)] for a in reversed(path.walk)];hom=maps[0]
  for h in maps[1:]:hom=hom.compose(h)
  sourceM,targetM=hom.source,hom.range
  if mats is None:mats=[[[f.element(0)]*len(row) for row in matrix] for matrix in hom.vertex_matrices]
  for v,mat in enumerate(hom.vertex_matrices):
   for a,row in enumerate(mat):
    for b,co in enumerate(row):mats[v][a][b]+=co*c
 assert sourceM.homomorphism_to(targetM,mats).is_zero
print('BIMODULE VALID',flush=True)
# Tensor the actual bimodule, including the induced output actions.
jrows=[rows[i,s]['J'] for i in range(4) for s in ['p_op','n_op']]
cols=[]
for t in range(8):
 dims=[r.dimension_vector[t] for r in jrows];acts=[]
 for a,b,name in arrows:
  i,j=vi[a],vi[b]
  if dims[i] and dims[j]:acts.append((name,[list(row) for row in zip(*left[name].vertex_matrices[t])]))
 cols.append(G.module_from_matrices(dims,acts))
rdual=[]
for ix,(a,b,name) in enumerate(arrows):
 i,j=vi[a],vi[b];mats=[]
 for r in jrows:
  if r.dimension_vector[i] and r.dimension_vector[j]:mats.append([list(row) for row in zip(*r.arrow_matrices[ix])])
  else:mats.append([[0]*max(1,r.dimension_vector[i]) for _ in range(max(1,r.dimension_vector[j]))])
 rdual.append(cols[j].homomorphism_to(cols[i],mats))
print('DUAL COLS', [c.dimension for c in cols],flush=True)
def tensor(n,d):
 if d==0:spaces=[n.hom_basis_with_coefficients_to(c) for c in cols]
 else:
  syz=n.nth_syzygy(d-1);spaces=[syz.ext1(c) for c in cols]
 dims=[space.dimension for space in spaces];acts=[]
 for (a,b,name),t in zip(arrows,rdual):
  i,j=vi[a],vi[b]
  if not dims[i] or not dims[j]:continue
  mat=[[f.element(0)]*dims[j] for _ in range(dims[i])]
  for k,h in enumerate(spaces[j].basis):
   co=spaces[i].coefficients(h.compose(t));assert co is not None
   for l,v in enumerate(co):mat[l][k]=v
  acts.append((name,mat))
 return G.module_from_matrices(dims,acts)

def family(m,sg):
 inds=[vi['0'+('p_op' if sg*((-1)**j)==1 else 'n_op')] for j in range(2*m+1)]
 target,gens=direct(inds);ims=[];dom=[]
 lookup={(s,a[0]):a for s,t,a in eq.arrows}
 for j in range(2*m+1):
  s='p_op' if inds[j]==0 else 'n_op'
  def act(k,letter):
   ss='p_op' if inds[k]==0 else 'n_op';return gens[k].act_by(G.element(p.element(q.path([lookup[ss,letter]+'_0']))))
  im=act(j,'h')+act(j,'c').scale_left(f.element(sg*(2*m+1),2))
  if j<2*m:im+=act(j+1,'x')
  co=j-(2*m+1)*(j%2)
  if j and co:im-=act(j-1,'y').scale_left(f.element(co))
  ims.append(im);dom.append(vi['1'+s])
 domain,_=direct(dom);return from_images(domain,ims,target,dom).cokernel()
from datetime import datetime
from importlib.metadata import version
from hashlib import sha256

def module_record(n):
 return {'dimension_vector':n.dimension_vector,'arrow_matrices':[[[str(c) for c in row] for row in mat] for mat in n.arrow_matrices]}

def iso_record(source,target):
 basis=source.hom_basis_to(target)
 assert len(basis)==1 and basis[0].is_isomorphism
 return {'hom_dimension':1,'matrices':[[[str(c) for c in row] for row in mat] for mat in basis[0].vertex_matrices]}

checks=[]
for m in range(4):
 N=family(m,1);assert N.projective_dimension(3)==3
 ts=[tensor(N,d) for d in range(4)]
 assert all(t.is_zero for t in ts[2:])
 record={'m':m,'input':module_record(N),'tor_modules':[module_record(t) for t in ts]}
 if m==0:assert all(t.is_zero for t in ts)
 else:
  lower=family(m-1,1);record['lowering_isomorphisms']=[iso_record(t,lower) for t in ts[:2]]
 checks.append(record);print('LOWERING CHECK',m,[t.dimension_vector for t in ts],flush=True)

# Detect the left projective dimension through all dual columns.
left_pd_tests=[]
for S in G.simple_modules():
 syz=S.nth_syzygy(1);left_pd_tests.append(syz.ext1_dimensions(cols))
assert all(value==0 for row in left_pd_tests for value in row)
print('LEFT PROJECTIVE DIMENSION AT MOST ONE',flush=True)

output=Path('data/openai-homological-counterexample-audit/cherednik-fusion-finite-bimodule.json')
record={'date':datetime.now().astimezone().isoformat(),'agent':'/root','field':'Q',
 'backend':'qpa-rust','version':version('qpa-rust'),
 'input':'data/openai-homological-counterexample-audit/cherednik-base64.json',
 'input_sha256':sha256(Path('data/openai-homological-counterexample-audit/cherednik-base64.json').read_bytes()).hexdigest(),
 'scope':'explicit 288-dimensional ordinary bimodule over a 64-dimensional base; all presentation identities; positive-family Tor checks m=0,1,2,3',
 'base_dimension':int(G.dimension()),'return_dimension':sum(r.dimension for r in jrows),
 'extension_dimension':int(G.dimension())+sum(r.dimension for r in jrows),
 'vertices':verts,'arrows':arrows,
 'base_relations':[[[str(c),[str(a) for a in w.walk]] for w,c in rel.terms] for rel in rels],
 'gamma_cartan':G.cartan_matrix(),'return_cartan':[r.dimension_vector for r in jrows],
 'Jrows':[module_record(r) for r in jrows],
 'projective_presentations':[{'left_vertex':v,'F':rows[i,s]['F'].dimension_vector,'Q':rows[i,s]['Q'].dimension_vector,
   'injection_matrices':[[[str(c) for c in row] for row in mat] for mat in rows[i,s]['d'].vertex_matrices]} for v,(i,s) in zip(verts,rows)],
 'left_maps':{name:[[[str(c) for c in row] for row in mat] for mat in hom.vertex_matrices] for name,hom in left.items()},
 'module_checks':checks,'Ext2_simples_dual_columns':left_pd_tests}
assert record['extension_dimension']==352 and record['return_dimension']==288
output.write_text(json.dumps(record,indent=2)+'\n');print(output,flush=True)
