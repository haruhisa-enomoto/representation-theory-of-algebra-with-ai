"""Check 24 compressed tensor seeds by exact native QPA Hom calculations."""
import argparse
from datetime import datetime
import importlib.metadata
import platform
import time,json
from pathlib import Path
import qpa
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from lib.module_linear_algebra_qpa import module_span_rank

ap = argparse.ArgumentParser()
ap.add_argument('--output', type=Path, default=Path('data/auslander-reiten-counterexample/compressed-tensor-seeds.json'))
args = ap.parse_args()
start = time.monotonic()
k = qpa.Field.rational()
names = ['x', 'y', 'z', 'w']
p = qpa.PathAlgebra(k, qpa.Quiver(['r'], [('r','r',a) for a in names]))
x, y, z, w = [p.generator(a) for a in names]
rels = [a*a for a in [x,y,z,w]]
rels += [x*y+(y*x).scale_left(k.element(2)), z*w+(w*z).scale_left(k.element(2))]
rels += [a*b-b*a for a in [x,y] for b in [z,w]]
r = p.quotient(rels)
assert int(r.dimension()) == 16
projective = r.indecomposable_projectives()[0]
generator = projective.minimal_generating_set()[0]
x, y, z, w = [r.generator(a) for a in names]
ds = [generator.act_by_quotient_element(a).hom_from_projective() for a in [x+y,z+w]]
two = qpa.MatrixModule.direct_sum([d.source for d in ds])
pi = two.direct_sum_projections()
d = pi[0].compose(ds[0])+pi[1].compose(ds[1])
n = d.cokernel()
rad = n.radical_inclusion().source
soc = n.socle_inclusion()
cosoc = soc.cokernel()
simple = n.top()
partials = [v.cokernel() for v in ds]
maps = [v.morphism_on_cokernel(d, inc, projective.identity())
        for v, inc in zip(ds, two.direct_sum_inclusions(), strict=True)]
assert all(v is not None and v.is_surjective for v in maps)
source = qpa.MatrixModule.direct_sum([m.source for m in maps])
pis = source.direct_sum_projections()
onto = pis[0].compose(maps[0])+pis[1].compose(maps[1])
fiber = onto.kernel()
ng=n.minimal_generating_set()[0]
images=[n.subrepresentation_inclusion([ng.act_by_quotient_element(v)]).source for v in [y,w]]
assert [v.dimension for v in images]==[2,2]


def report(*a):print(*a,'seconds',time.monotonic()-start,flush=True)
emb=[]
for partial in partials:
    hh=n.hom_basis_to(partial)
    found=next((f for f in hh if f.is_injective),None)
    assert found is not None
    emb.append(found)
into=n.zero_map_to(source)
for f,inc in zip(emb,source.direct_sum_inclusions(),strict=True):into+=f.compose(inc)
cofiber=into.cokernel()
choices={'fiber':[fiber],'cofiber':[cofiber],
         'fiber_rad':[fiber,rad], 'cofiber_cosoc':[cofiber,cosoc],
         'first_image':[images[0]], 'second_image':[images[1]],
         'both_images':images, 'fiber_images':[fiber]+images}

end=n.endomorphism_algebra()
rad_maps=[n.homomorphism_to(n,[m]) for m in end.radical_basis_matrices]
assert len(rad_maps)==3
rad2=[f.compose(g) for f in rad_maps for g in rad_maps]
ng=n.minimal_generating_set()[0]
def first_ext(parts):
    composites=list(rad2)
    for m in parts[:-1]:
        composites += [f.compose(g) for f in n.hom_basis_to(m) for g in m.hom_basis_to(n)]
    return 3-module_span_rank(n,[f.image(ng) for f in composites])

def smaller(partial,arrows):
    pg=partial.minimal_generating_set()[0]
    a,b=[r.generator(z) for z in arrows]
    sub=partial.subrepresentation_inclusion([pg.act_by_quotient_element(a),pg.act_by_quotient_element(b)]).source
    quo=partial.subrepresentation_inclusion([pg.act_by_quotient_element(a*b)]).cokernel()
    # Quotient by the radical of this factor, keeping the other factor fixed.
    top=partial.subrepresentation_inclusion([pg.act_by_quotient_element(a),pg.act_by_quotient_element(b)]).cokernel()
    return {'regular':partial,'radical':sub,'cosocle':quo,'simple':top}
first=smaller(partials[0],['z','w']);second=smaller(partials[1],['x','y'])
for la,a in first.items():
    for lb,b in second.items():
        choices['tensor_'+la+'_'+lb]=[a,b]
rows=[]
for name,middle in choices.items():
    parts=[projective]+middle+[n]
    # The chosen summands must be basic for the radical-square formula.
    residues=[]
    for m in parts:
        ee=m.endomorphism_algebra();residues.append(len(m.hom_basis_to(m))-len(ee.radical_basis_matrices))
    iso=all(a.isomorphism_to(b) is None for i,a in enumerate(parts) for b in parts[i+1:])
    hom=[[len(m.hom_basis_to(nn)) for nn in parts] for m in parts]
    row={'name':name,'dimensions':[m.dimension for m in parts],'Cartan':hom,'End_dimension':sum(map(sum,hom)), 'endomorphism_residue_dimensions':residues,'pairwise_nonisomorphic':iso}
    if all(x==1 for x in residues) and iso:
        row['self_Ext1']=first_ext(parts)
        if row['self_Ext1']==0:
            duals=[m.dual() for m in parts]
            f=qpa.MatrixModule.radical_right_approximation_by_add(duals,len(parts)).dual()
            assert f.is_injective
            ident=n.isomorphism_to(f.source);assert ident is not None
            f=ident.compose(f)
            cur=n
            row['regular_Ext_prefix']=[]
            for degree in range(2,5):
                co=f.cokernel()
                ext=[len(m.hom_basis_to(co))-len(m.hom_basis_to(f.range))+len(m.hom_basis_to(cur)) for m in parts]
                assert all(x>=0 for x in ext)
                row['regular_Ext_prefix'].append({'degree':degree,'row':ext,'source_dimension':cur.dimension,'approximation_dimension':f.range.dimension,'cokernel_dimension':co.dimension})
                report('regular Ext',name,degree,ext)
                if any(ext):break
                cur=co
                f=qpa.MatrixModule.right_approximation_by_add_list(duals,cur.dual()).dual()
                assert f.is_injective
                ident=cur.isomorphism_to(f.source);assert ident is not None
                f=ident.compose(f)
        report(name,row['dimensions'],'End',row['End_dimension'],'self Ext1',row['self_Ext1'])
    else:report('not basic',name,residues,iso)
    rows.append(row)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    output={
        'date':datetime.now().astimezone().isoformat(), 'agent':'/root',
        'backend':'Python QPA', 'qpa_version':importlib.metadata.version('qpa-rust'),
        'python_version':platform.python_version(), 'field':'Q', 'parameter':'2',
        'conventions':'Right modules; traversal-order paths; endomorphisms compose in row order.',
        'scope':'24 specified endomorphism generators; self Ext1 and first nonzero regular Ext in degrees 2 through 4. No final ARC pair.',
        'cases':rows, 'elapsed_seconds':time.monotonic()-start,
    }
    args.output.write_text(json.dumps(output,indent=2)+'\n')
assert len(rows)==24
assert all(row['pairwise_nonisomorphic'] and set(row['endomorphism_residue_dimensions'])=={1} for row in rows)
control=next(row for row in rows if row['name']=='tensor_regular_regular')
assert control['End_dimension']==100
assert [r['row'] for r in control['regular_Ext_prefix']]==[[0,0,0,0],[0,0,0,0],[0,0,0,1]]
for row in rows:
    if row is control:continue
    assert row['self_Ext1']>0 or row['regular_Ext_prefix'][-1]['degree']<4
report('PASS: original control and 23 specified replacements checked')
