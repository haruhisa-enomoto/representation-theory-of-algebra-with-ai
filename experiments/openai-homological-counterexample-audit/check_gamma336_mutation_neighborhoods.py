"""Check three complete one-step tilting mutation neighborhoods over Q.

The original algebra and actual tilting replacements of dimensions 336
and 1111 each have 60 left/right simultaneous-subset mutations. Every
Euler candidate below 336 has a negative entry and hence cannot be tilting.
QPA computes all quotients, kernels, images, and Hom-complex cohomology;
host matrices encode projective classes and the Euler pairing only.
"""
from fractions import Fraction
import qpa,json
from pathlib import Path
from itertools import combinations
import sympy as sp
cert=json.loads(Path('data/openai-homological-counterexample-audit/gamma336-verification.json').read_text());f=qpa.Field.rational()
q=qpa.Quiver([str(i) for i in range(5)],[tuple(a) for a in cert['arrows']]);p=qpa.PathAlgebra(f,q);rels=[]
for terms in cert['relations']:
 r=p.zero()
 for c,w in terms:r+=p.element(q.path(w)).scale_left(f.element(c))
 rels.append(r)
A=p.quotient(rels);C=sp.Matrix(A.cartan_matrix());basis=[b.leading_monomial for b in A.canonical_basis()];records=[]
for count in range(1,5):
 for subset in combinations(range(5),count):
  remain=[j for j in range(5) if j not in subset]
  killed=[w for w in basis if w.length and int(w.source) in remain and int(w.target) in remain]
  B=p.quotient(rels+[p.element(w) for w in killed]);D=sp.zeros(5)
  for b in B.canonical_basis():
   w=b.leading_monomial;D[int(w.source),int(w.target)]+=1
  for direction in ['left','right']:
   M=sp.eye(5)
   for i in subset:
    for j in range(5):M[i,j]=(D[j,i] if direction=='left' else D[i,j]) if j in remain else -(i==j)
   EC=M*C*M.T
   rec={'subset':list(subset),'direction':direction,'quotient_cartan':D.tolist(),'classes':M.tolist(),'euler_cartan':EC.tolist(),'euler_dimension':int(sum(EC)),'nonnegative':all(x>=0 for x in EC)};records.append(rec)
   print(subset,direction,rec['euler_dimension'],rec['nonnegative'],flush=True)

first_screen=records
assert int(A.dimension())==336
assert len(first_screen)==60
assert sum(not r['nonnegative'] for r in first_screen)==14
assert sum(r['euler_dimension']<336 for r in first_screen)==8
assert min(r['euler_dimension'] for r in first_screen if r['nonnegative'])==336

def analyze_tilting(mutated):
    qk=qpa.PathAlgebra(f,qpa.Quiver(['k'],[]));zero=A.zero()
    def vs(n):return qk.module_from_matrices([n],[])
    def lin(src,dst,rows):
     if not src.dimension or not dst.dimension:rows=[[0]*max(1,dst.dimension) for _ in range(max(1,src.dimension))]
     return src.homomorphism_to(dst,[rows])
    def scalar(c):
     c=Fraction(str(c));return f.element(c.numerator,c.denominator)
    blocks={(a,b):[A.element(p.element(w)) for w in basis if int(w.source)==a and int(w.target)==b] for a in range(5) for b in range(5)}
    positions={(a,b):{tuple(str(x) for x in z.leading_monomial.walk):i for i,z in enumerate(blocks[a,b])} for a,b in blocks}
    def coeffs(z,a,b):
     out=[f.element(0)]*len(blocks[a,b])
     for w,c in z.representative.terms:out[positions[a,b][tuple(str(x) for x in w.walk)]]=c
     return out
    remain=[j for j in range(5) if j not in mutated]
    killed=[w for w in basis if w.length and int(w.source) in remain and int(w.target) in remain];QB=p.quotient(rels+[p.element(w) for w in killed])
    diffs={};qvertices={}
    for i in range(5):
     if i in mutated:
      pp=[b for b in QB.canonical_basis() if int(b.leading_monomial.source) in remain and b.leading_monomial.target==str(i)]
      diffs[i]=[A.element(b.representative) for b in pp];qvertices[i]=[int(b.leading_monomial.source) for b in pp]
     else:diffs[i]=[];qvertices[i]=[i]
    dimq={i:len(qvertices[i]) for i in range(5)}
    print('FIRST MUTATION',mutated,'target vertices',qvertices,flush=True)
    Ps=A.indecomposable_projectives();generators={};approximation_records=[]
    for j in remain:
     coordinates=[[f.element(0)]*d for d in Ps[j].dimension_vector];coordinates[j][0]=f.element(1)
     generators[j]=Ps[j].element(coordinates)
     assert generators[j].hom_from_projective().is_isomorphism
    for i in mutated:
     maps=[generators[j].act_by(w).hom_from_projective() for j,w in zip(qvertices[i],diffs[i])]
     target=qpa.MatrixModule.direct_sum([Ps[j] for j in qvertices[i]]);matrices=[]
     for v in range(5):
      rows=[sum([h.vertex_matrices[v][r][:h.range.dimension_vector[v]] for h in maps],[]) for r in range(Ps[i].dimension_vector[v])]
      if not Ps[i].dimension_vector[v] or not target.dimension_vector[v]:rows=[[0]*max(1,target.dimension_vector[v]) for _ in range(max(1,Ps[i].dimension_vector[v]))]
      matrices.append(rows)
     approximation=Ps[i].homomorphism_to(target,matrices)
     assert approximation.kernel().is_zero
     approximation_records.append({'source':i,'target_vertices':qvertices[i],
      'paths':[[str(a) for a in w.leading_monomial.walk] for w in diffs[i]],'kernel_dimension':0})
    
    
    def decode(i,j,coordinates):
     ff=zero;gg={};at=0
     if i in mutated and j in mutated:
      for b in blocks[j,i]:
       c=coordinates[at];at+=1
       if str(c)!='0':ff+=b.scale_left(c)
     for a in range(dimq[j]):
      for b in range(dimq[i]):
       z=zero
       for bb in blocks[qvertices[j][a],qvertices[i][b]]:
        c=coordinates[at];at+=1
        if str(c)!='0':z+=bb.scale_left(c)
       if z!=zero:gg[a,b]=z
     return ff,gg
    
    def encode(i,j,ff,gg):
     row=coeffs(ff,j,i) if i in mutated and j in mutated else []
     for a in range(dimq[j]):
      for b in range(dimq[i]):row.extend(coeffs(gg.get((a,b),zero),qvertices[j][a],qvertices[i][b]))
     return row
    
    hom={};records=[]
    for i in range(5):
     for j in range(5):
      n0=(len(blocks[j,i]) if i in mutated and j in mutated else 0)+sum(len(blocks[aa,bb]) for aa in qvertices[j] for bb in qvertices[i])
      n1=sum(len(blocks[aa,i]) for aa in qvertices[j]) if i in mutated else 0
      nm=sum(len(blocks[j,bb]) for bb in qvertices[i]) if j in mutated else 0
      v0,v1,vm=vs(n0),vs(n1),vs(nm);rows=[]
      for k in range(n0):
       e=[f.element(0)]*n0;e[k]=f.element(1);ff,gg=decode(i,j,e);out=[]
       if i in mutated:
        for a in range(dimq[j]):
         z=diffs[j][a]*ff if j in mutated else zero
         for b in range(dimq[i]):
          if (a,b) in gg:z-=gg[a,b]*diffs[i][b]
         out.extend(coeffs(z,qvertices[j][a],i))
       rows.append(out)
      d0=lin(v0,v1,rows);assert d0.cokernel().is_zero;inc=d0.kernel_inclusion();
      rows=[]
      if j in mutated:
       for b in range(dimq[i]):
        for h in blocks[j,qvertices[i][b]]:
         ff=h*diffs[i][b] if i in mutated else zero
         gg={(a,b):diffs[j][a]*h for a in range(dimq[j])}
         rows.append(encode(i,j,ff,gg))
      dm=lin(vm,v0,rows);assert dm.compose(d0).is_zero;assert dm.kernel().is_zero
      br=[]
      for row in rows:
       pre=inc.preimage_representative(v0.element([row]));assert pre is not None;br.append(pre.external_representation[0])
      into=lin(vm,inc.source,br);proj=into.cokernel_projection();hh=[]
      for d in range(proj.range.dimension):
       row=[f.element(0)]*proj.range.dimension;row[d]=f.element(1)
       pre=proj.preimage_representative(proj.range.element([row]));assert pre is not None
       hh.append(decode(i,j,inc.image(pre).external_representation[0]))
      im=inc.vertex_matrices[0];unitcols={}
      for col in range(n0):
       nz=[(row,im[row][col]) for row in range(inc.source.dimension) if str(im[row][col])!='0']
       if len(nz)==1 and str(nz[0][1])=='1':unitcols.setdefault(nz[0][0],col)
      assert len(unitcols)==inc.source.dimension
      rr=[[0]*inc.source.dimension for _ in range(n0)]
      for row,col in unitcols.items():rr[col][row]=1
      ret=lin(v0,inc.source,rr)
      check=inc.compose(ret).vertex_matrices[0]
      assert all(str(check[a][b])==str(int(a==b)) for a in range(inc.source.dimension) for b in range(inc.source.dimension))
      hom[i,j]={'basis':hh,'projection':proj,'inclusion':inc,'v0':v0,'dim':len(hh),'fast_projection':ret.compose(proj)}
      expected=int(C[(i+1)%5,(j+1)%5]) # End orientation is transpose of path Cartan.
      # Compare below after collecting, without guessing the Hom convention.
      print('HOM',i,j,len(hh),'ambient',n0,flush=True)
      records.append({'source':i,'target':j,'dimension':len(hh),'ambient_dimension':n0})
    hom_records=records
    print('TOTAL',sum(r['dimension'] for r in records),flush=True)
    
    # Multiplication in Hom modulo chain homotopy, computed by QPA arithmetic
    # and QPA preimages. Each product is cached only after its cycle check.
    from functools import lru_cache
    
    def project(i,j,ff,gg):
     h=hom[i,j];row=encode(i,j,ff,gg)
     return h['fast_projection'].image(h['v0'].element([row])).external_representation[0]
    
    @lru_cache(None)
    def product(i,k,j,a,b):
     ff,gg=hom[i,k]['basis'][a];fff,ggg=hom[k,j]['basis'][b]
     out={}
     for (aa,bb),z in ggg.items():
      for (cc,dd),w in gg.items():
       if bb==cc:out[aa,dd]=out.get((aa,dd),zero)+z*w
     return project(i,j,fff*ff,out)
    
    def constant(z):
     return sum((Fraction(str(c)) for w,c in z.representative.terms if w.length==0),Fraction(0))
    
    traces={};idcoords={}
    for i in range(5):
     ident=A.element(p.element(q.vertex_path(str(i)))) if i in mutated else zero
     units={a:A.element(p.element(q.vertex_path(str(v)))) for a,v in enumerate(qvertices[i])}
     idcoords[i]=project(i,i,ident,{(a,a):u for a,u in units.items()})
     dim_pi=int(sum(C[i,:])) if i in mutated else 0;dim_qi=sum(int(sum(C[v,:])) for v in qvertices[i]);dim_ti=dim_qi-dim_pi
     traces[i]=[(sum((Fraction(int(sum(C[qvertices[i][a],:])))*constant(z) for (a,b),z in gg.items() if a==b),Fraction(0))-dim_pi*constant(ff))/dim_ti for ff,gg in hom[i,i]['basis']]
     assert sum(Fraction(str(a))*b for a,b in zip(idcoords[i],traces[i]))==1
    
    # QPA ranks of radical-composition subspaces give minimal approximation
    # multiplicities for all proper nonempty simultaneous mutations.
    BC=sp.Matrix(5,5,lambda i,j:hom[j,i]['dim']);result=[]
    for count in range(1,5):
     for subset in combinations(range(5),count):
      remain=[j for j in range(5) if j not in subset]
      for direction in ['left','right']:
       M=sp.eye(5)
       for i in subset:
        for j in remain:
         src,dst=(i,j) if direction=='left' else (j,i)
         rows=[]
         for k in remain:
          for a in range(hom[src,k]['dim']):
           for b in range(hom[k,dst]['dim']):
            row=list(product(src,k,dst,a,b))
            if direction=='left' and k==dst:
             lam=traces[k][b]
             if lam:
              row[a]=row[a]-scalar(lam)
            if direction=='right' and k==src:
             lam=traces[k][a]
             if lam:
              row[b]=row[b]-scalar(lam)
            rows.append(row)
         target=vs(hom[src,dst]['dim']);source=vs(len(rows));image=lin(source,target,rows).image_module()
         M[i,j]=target.dimension-image.dimension
        for j in subset:M[i,j]=-(i==j)
       EC=M*BC*M.T
       record={'subset':list(subset),'direction':direction,'classes':M.tolist(),'euler_cartan':EC.tolist(),'euler_dimension':int(sum(EC)),'nonnegative':all(x>=0 for x in EC)};result.append(record)
       print('MUTATION',subset,direction,record['euler_dimension'],record['nonnegative'],flush=True)
    
    print('PRODUCTS',product.cache_info(),flush=True)
    
    assert len(result)==60
    assert all(not r['nonnegative'] for r in result if r['euler_dimension']<336)
    expected=next(r for r in first_screen if tuple(r['subset'])==mutated and r['direction']=='left')
    assert BC.tolist()==expected['euler_cartan']
    return {'first_mutation':list(mutated),'dimension':int(sum(BC)),'cartan':BC.tolist(),
     'approximations':approximation_records,'hom_complex_dimensions':hom_records,
     'screen':result,'cached_products':product.cache_info().currsize}

replacements=[analyze_tilting((0,1,2,3)),analyze_tilting((0,))]
assert [r['dimension'] for r in replacements]==[336,1111]
lookup={(tuple(r['subset']),r['direction']):r for r in first_screen}
for r in replacements[0]['screen']:
 expected=lookup[(tuple(sorted((i+1)%5 for i in r['subset'])),r['direction'])]
 assert r['euler_dimension']==expected['euler_dimension']
 assert r['nonnegative']==expected['nonnegative']
from datetime import datetime
from importlib.metadata import version
from hashlib import sha256
out=Path('data/openai-homological-counterexample-audit/gamma336-mutation-neighborhoods.json')
data={'date':datetime.now().astimezone().isoformat(),'agent':'/root','field':'Q',
 'backend':'qpa-rust','version':version('qpa-rust'),
 'input':'data/openai-homological-counterexample-audit/gamma336-verification.json',
 'input_sha256':sha256(Path('data/openai-homological-counterexample-audit/gamma336-verification.json').read_bytes()).hexdigest(),
 'script_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
 'original_cartan':C.tolist(),'first_screen':first_screen,'replacements':replacements}
out.write_text(json.dumps(data,indent=2,default=int)+'\n');print(out)
