"""Certify a 64-dimensional spherical-corner failure and finite-pd samples on a 48-dimensional corner.

Every quotient, subspace, module, syzygy and splitting map is computed by QPA
with exact rational coefficients. SymPy handles only Cartan linear algebra.
"""
from pathlib import Path
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
from fractions import Fraction
import json
import qpa
import sympy as sp

f=qpa.Field.rational()
INPUT=Path('data/openai-homological-counterexample-audit/cherednik-shift-windows.json')
raw=INPUT.read_bytes()
assert sha256(raw).hexdigest() == '2a785154e675e4c8b030a4f58f30496659ad748cab5b988a2eff6b64631bb9be'
source=json.loads(raw)
q=qpa.Quiver(source['triangular_source_vertices'],[tuple(a) for a in source['triangular_source_arrows']])
p=qpa.PathAlgebra(f,q)
def relation(path,terms):
    value=path.zero()
    for c,word in terms:
        c=Fraction(c)
        value+=path.element(path.quiver.path(word)).scale_left(f.element(c.numerator,c.denominator))
    return value
rels=[relation(p,r) for r in source['triangular_source_relations']]
dp,dr=p.quadratic_perpendicular_of_path_algebra_ideal(rels)
draw=[[(str(c),[str(a) for a in w.walk]) for w,c in r.terms] for r in dr]
assert len(rels)==47 and len(draw)==57
bridge={a[2]+'_op' for a in source['triangular_source_arrows'] if a[0][0]!=a[1][0]}
def collapse(name):return name if name in bridge else name[1:]
def parity(vertex):return vertex[1:]

def candidate(lev, jump):
    fold = {collapse(n): (parity(a), parity(b), jump if n in bridge else -1) for a, b, n in dp.quiver.arrows}
    farrows = [(str(i) + a, str(i + shift) + b, f'{name}_{i}') for name, (a, b, shift) in fold.items() for i in range(lev) if 0 <= i + shift < lev]
    vertices = [str(i) + v + '_op' for i in range(lev) for v in 'pn']
    fq = qpa.Quiver(vertices, farrows)
    fp = qpa.PathAlgebra(f, fq)
    fraw = []
    for terms in draw:
        for i in range(lev):
            out = []
            for c, ww in terms:
                current = i
                wordout = []
                for name in ww:
                    name = collapse(name)
                    delta = fold[name][2]
                    if not 0 <= current + delta < lev:
                        break
                    wordout.append(f'{name}_{current}')
                    current += delta
                else:
                    out.append((c, wordout))
            if out:
                fraw.append(out)
    ups = [a for a in farrows if a[2].rsplit('_', 1)[0] in bridge]
    downs = [a for a in farrows if a not in ups]
    names = {a[2] for a in downs}
    gq = qpa.Quiver(vertices, downs)
    gp = qpa.PathAlgebra(f, gq)
    gr = []
    for rr in fraw:
        r = [(c, w) for c, w in rr if all((x in names for x in w))]
        if r:
            gr.append(relation(gp, r))
    g = gp.quotient(gr)
    paths = [b.leading_monomial for b in g.canonical_basis()]
    for a, b, u in ups:
        for path in paths:
            if str(path.source) != b:
                continue
            for c, d, v in ups:
                if c == str(path.target):
                    fraw.append([('1', [u] + [str(x) for x in path.walk] + [v])])
    A = fp.quotient([relation(fp, r) for r in fraw])
    return (A, g, {'vertices': vertices, 'arrows': farrows, 'relations': fraw})


def build_corner(lev,jump,par):
    A,g,pres=candidate(lev,jump);selected=list(range(par,2*lev,2));verts=[pres['vertices'][i] for i in selected];vi={v:i for i,v in enumerate(pres['vertices'])};basis=[b for b in A.canonical_basis() if str(b.leading_monomial.source) in verts and str(b.leading_monomial.target) in verts and b.leading_monomial.length>0]
    nv=len(verts);dim=nv+len(basis);print('corner basis',dim,flush=True)
    idents=[A.element(A.original_path_algebra.element(A.quiver.vertex_path(v))) for v in verts]
    full=idents+basis
    pos={(str(b.leading_monomial.source),tuple(str(x) for x in b.leading_monomial.walk)):i for i,b in enumerate(full)}
    products=[]
    for b in full:
     row=[]
     for c in full:
      coeff=[f.element(0)]*len(full)
      for w,co in (b*c).representative.terms:coeff[pos[str(w.source),tuple(str(x) for x in w.walk)]]=co
      row.append(coeff)
     products.append(row)
    scalar=qpa.PathAlgebra(f,qpa.Quiver(['k'],[]))
    def space(n):return scalar.module_from_matrices([n],[])
    def morph(rows,width):
     domain,target=space(len(rows)),space(width)
     return domain.homomorphism_to(target,[rows if rows and width else [[0]*max(1,width) for _ in range(max(1,len(rows)))]])
    radrows=[row[nv:] for rs in products[nv:] for row in rs[nv:] if any(str(x)!='0' for x in row)]
    radmap=morph(radrows,dim-nv);quot=radmap.cokernel_projection();ngen=quot.range.dimension;print('RAD GENERATORS',ngen,flush=True)
    chosen=[];rows=[];span=morph(rows,ngen)
    for j,row in enumerate(quot.vertex_matrices[0]):
     v=span.range.element([row]);pre=span.preimage_representative(v)
     if pre is None:
      chosen.append(j+nv);rows.append(row);span=morph(rows,ngen)
    assert len(chosen)==ngen
    images=[full[j] for j in chosen]
    q=qpa.Quiver(verts,[(str(b.leading_monomial.source),str(b.leading_monomial.target),f'b{i}') for i,b in enumerate(images)]);p=qpa.PathAlgebra(f,q)
    def coords(v):
     row=[f.element(0)]*dim
     for w,c in v.representative.terms:row[pos[str(w.source),tuple(str(x) for x in w.walk)]]=c
     return row
    normal=[([],v,idents[i]) for i,v in enumerate(verts)];rows=[coords(x[2]) for x in normal];span=morph(rows,dim);rels=[];current=0
    while current<len(normal):
     ww,origin,elt=normal[current];current+=1
     for i,im in enumerate(images):
      if elt.leading_monomial.target!=im.leading_monomial.source:continue
      word=ww+[f'b{i}'];value=elt*im;row=coords(value);pre=span.preimage_representative(span.range.element([row]))
      if pre is None:
       normal.append((word,origin,value));rows.append(row);span=morph(rows,dim)
      else:
       relation=p.element(q.path(word))
       for co,(nw,nv,ne) in zip(pre.external_representation[0],normal):
        if str(co)!='0':relation-=p.element(q.path(nw) if nw else q.vertex_path(nv)).scale_left(co)
       if not relation.is_zero:rels.append(relation)
    assert len(normal)==dim
    image_by_name={f'b{i}':value for i,value in enumerate(images)}
    for rel in rels:
        value=A.zero()
        for word,co in rel.terms:
            term=A.element(A.original_path_algebra.element(A.quiver.vertex_path(str(word.source))))
            for arrow in word.walk:term=term*image_by_name[str(arrow)]
            value+=term.scale_left(co)
        assert value.is_zero
    B=p.quotient(rels)
    assert int(B.dimension())==dim
    assert B.cartan_matrix()==[[A.cartan_matrix()[i][j] for j in selected] for i in selected]
    assert all(w.length>=2 for r in rels for w,c in r.terms)
    print('MINIMAL CORNER',B.dimension(),'generators',len(images),'relations',len(rels),flush=True)
    basis=images
    def family(m,sign):
     projectives=g.indecomposable_projectives();indices=[2*lev-2+(j%2 if sign==1 else 1-j%2) for j in range(2*m+1)];summands=[projectives[i] for i in indices];target=qpa.MatrixModule.direct_sum(summands);generators=[]
     for i,summand,inc in zip(indices,summands,target.direct_sum_inclusions()):
      coords=[[f.element(0)]*d for d in summand.dimension_vector];coords[i]=[f.element(1)];generators.append(inc.image(summand.element(coords)))
     maps=[]
     for j in range(2*m+1):
      parity='p' if indices[j]==2*lev-2 else 'n'
      def action(k,x):return generators[k].act_by(g.element(g.original_path_algebra.element(g.quiver.path([f'{x}{parity}_op_{lev-1}']))))
      r=action(j,'h')+action(j,'c').scale_left(f.element(sign*(2*m+1),2))
      if j<2*m:r+=action(j+1,'x')
      co=j-(2*m+1)*(j%2)
      if j and co:r+=action(j-1,'y').scale_left(f.element(co))
      maps.append(r.hom_from_projective())
     domain=qpa.MatrixModule.direct_sum([x.source for x in maps]);matrices=[]
     for v in range(2*lev):
      rows=[row[:target.dimension_vector[v]] for x in maps for row in x.vertex_matrices[v][:x.source.dimension_vector[v]]]
      if not domain.dimension_vector[v] or not target.dimension_vector[v]:rows=[[0]*max(1,target.dimension_vector[v]) for _ in range(max(1,domain.dimension_vector[v]))]
      matrices.append(rows)
     N=domain.homomorphism_to(target,matrices).cokernel();ambient=A.module_from_matrices(N.dimension_vector,[(a[2],mat) for a,mat in zip(g.quiver.arrows,N.arrow_matrices) if N.dimension_vector[vi[str(a[0])]] and N.dimension_vector[vi[str(a[1])]]])
     acts=[]
     for k,b in enumerate(basis):
      i,j=[vi[str(x)] for x in [b.leading_monomial.source,b.leading_monomial.target]]
      if not ambient.dimension_vector[i] or not ambient.dimension_vector[j]:continue
      rows=[]
      for l in range(ambient.dimension_vector[i]):
       coords=[[f.element(0)]*d for d in ambient.dimension_vector];coords[i][l]=f.element(1);v=ambient.element(coords).act_by(b);rows.append(v.external_representation[j])
      acts.append((f'b{k}',rows))
     return B.module_from_matrices([ambient.dimension_vector[i] for i in selected],acts)

    certificate={'levels':lev,'jump':jump,'selected_vertices':selected,
     'dimension':dim,'ambient_dimension':int(A.dimension()),'base_dimension':sum(g.cartan_matrix()[i][j] for i in selected for j in selected),
     'vertices':verts,'arrows':q.arrows,
     'relations':[[[str(co),[str(x) for x in w.walk]] for w,co in r.terms] for r in rels],
     'generator_images':[[[str(co),[str(x) for x in w.walk]] for w,co in x.representative.terms] for x in images],
     'normal_words':[x[0] for x in normal], 'cartan':B.cartan_matrix()}
    return A,g,B,family,certificate

def module_record(N):
    return {'dimension_vector':N.dimension_vector,
            'arrow_matrices':[[[str(x) for x in row] for row in matrix] for matrix in N.arrow_matrices]}

def finite_resolution(N,expected):
    dimensions=[]
    for degree in range(expected+1):
        dimensions.append(N.dimension_vector)
        assert N.is_projective==(degree==expected)
        if degree<expected:N=N.nth_syzygy(1)
    return {'projective_dimension':expected,'syzygy_dimensions':dimensions}

def obstruction(B,N):
    syz=N.nth_syzygy(2)
    assert syz.dimension_vector==[16,20,16,8]
    end=syz.hom_basis_to(syz)
    assert len(end)==80
    u=end[0];image=u.image_module()
    assert image.dimension_vector==[0,1,0,0]
    assert u.compose(u).image_module().dimension==image.dimension==1
    coords=sp.Matrix([image.dimension_vector])*sp.Matrix(B.cartan_matrix()).inv()
    assert list(coords)==[-4,3,-2,sp.Rational(4,3)]
    return {'second_syzygy':module_record(syz),'endomorphism_basis_dimension':len(end),
            'endomorphism_index':0,'endomorphism_matrices':[[[str(x) for x in row] for row in mat] for mat in u.vertex_matrices],
            'stable_image_dimension':image.dimension_vector,'stable_image_rank':1,
            'image_cartan_coordinates':[str(x) for x in coords]}

def main():
    A,g,B,family,corner64=build_corner(4,1,1)
    assert int(A.dimension())==257 and int(B.dimension())==64
    records=[]
    for m,sign in [(0,1),(1,-1)]:
        N=family(m,sign)
        records.append({'m':m,'sign':sign,'module':module_record(N),'infinite_pd_certificate':obstruction(B,N)})
    terminal=family(0,-1)
    corner64['module_checks']=records
    corner64['negative_terminal']={'module':module_record(terminal),**finite_resolution(terminal,3)}
    C,G=sp.Matrix(A.cartan_matrix()),sp.Matrix(g.cartan_matrix())
    slope=[1,1,3,3,3,3,1,1]
    bases=[[1,0,1,2,1,2,1,0],[0,1,2,1,2,1,0,1]]
    corners=[];survivors=[]
    for mask in range(1,255):
        ix=[i for i in range(8) if mask>>i&1]
        cc,gg=C.extract(ix,ix),G.extract(ix,ix)
        operator=gg.inv()*(cc-gg);power=operator**len(ix)
        sr=sp.Matrix([[slope[i] for i in ix]])*power
        br=[sp.Matrix([[row[i] for i in ix]])*power for row in bases]
        passes=[not any(sr) and not any(row) for row in br]
        if any(passes):survivors.append(ix)
        corners.append({'vertices':ix,'dimension':int(sum(cc)),
                        'slope_residue':[str(x) for x in sr],
                        'base_residues':[[str(x) for x in row] for row in br],
                        'passes':passes})
    assert survivors==[[1],[6],[1,6],[1,3,5,7]]
    for ix in survivors[:3]:
        cc=C.extract(ix,ix)
        assert all(cc[i,j]==0 for i in range(len(ix)) for j in range(i+1,len(ix)))
        assert all(cc[i,i]==1 for i in range(len(ix)))
    _,_,B48,family48,corner48=build_corner(5,3,1)
    assert int(B48.dimension())==48
    corner48['module_checks']=[]
    for sign in [1,-1]:
        for m in range(3):
            N=family48(m,sign);pd=4 if (sign,m)==(-1,0) else 5
            corner48['module_checks'].append({'m':m,'sign':sign,'module':module_record(N),**finite_resolution(N,pd)})
    result={'date':datetime.now().astimezone().isoformat(),'agent':'/root',
            'backend':'qpa-rust','version':version('qpa-rust'),'sympy_version':sp.__version__,
            'field':'Q','convention':'right modules; QPA traversal products',
            'input':str(INPUT),'input_sha256':sha256(raw).hexdigest(),
            'scope':'254 proper corners of the 257-dimensional window, two module obstructions on its 64-dimensional corner, and six finite-pd modules on a 48-dimensional corner',
            'corner_screen':corners,'corner64':corner64,'corner48':corner48}
    out=Path('data/openai-homological-counterexample-audit/cherednik-spherical-corners.json')
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(out,flush=True)

if __name__=='__main__':main()
