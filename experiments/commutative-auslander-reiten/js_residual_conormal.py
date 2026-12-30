"""Residual weight -1 conormal directions of the JS G12 pair, native QPA."""
from pathlib import Path
from fractions import Fraction
from itertools import combinations_with_replacement
from importlib.metadata import version
import argparse,json,time
import qpa

ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('--alpha',default='2')
ap.add_argument('--verify',type=Path)
ap.add_argument('--output',type=Path,required=True)
args=ap.parse_args()
expected=json.loads(args.verify.read_text()) if args.verify else None
alpha=Fraction(expected['alpha'] if expected else args.alpha)
assert alpha not in (0,1,-1), 'The rational source parameter must have infinite multiplicative order.'
start=time.monotonic()
def report(stage,**kw):
    print(json.dumps(dict(stage=stage,seconds=round(time.monotonic()-start,3),**kw)),flush=True)
k=qpa.Field.rational()
sc=lambda x:k.element(Fraction(x).numerator,Fraction(x).denominator)
names=['u','v','w','z','t']
P=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',n) for n in names]))
x=[P.generator(n) for n in names]
comm=[x[j]*x[i]-x[i]*x[j] for i in range(5) for j in range(i+1,5)]
u,v,w,z,t=x
rels=[u*u,v*v,w*z,(u*w).scale_left(sc(alpha))+v*w,u*z+v*z,
      w*w+(u*t).scale_left(sc(alpha))-v*t,z*z+u*t-v*t,w*t,z*t,t*t]
trunc=[]
for inds in combinations_with_replacement(range(5),5):
    p=P.one()
    for i in inds:p=p*x[i]
    trunc.append(p)
S=P.quotient(comm+trunc)
G=P.quotient(comm+rels)
assert S.dimension()=='126' and G.dimension()=='12'

def normalize(path):return () if list(path)==[1] else tuple(i-2 for i in path)
def word(a):return normalize(a.external_representation[0][0])
sbasis={d:[a for a in S.canonical_basis() if len(word(a))==d] for d in range(5)}
gbasis={d:[a for a in G.canonical_basis() if len(word(a))==d] for d in range(4)}
assert [len(sbasis[d]) for d in range(5)]==[1,5,15,35,70]
assert [len(gbasis[d]) for d in range(4)]==[1,5,5,1]
def evaluate(poly,algebra):
    ans=algebra.zero()
    for path,c in poly.external_representation:
        term=algebra.one()
        for a in normalize(path):term=term*algebra.generator(names[a])
        ans=ans+term.scale_left(c)
    return ans
srels=[evaluate(p,S) for p in rels]
gvars=[G.generator(n) for n in names]
def coords(a,basis):
    pos={word(b):i for i,b in enumerate(basis)}
    out=[sc(0) for _ in basis]
    for path,c in a.external_representation:out[pos[normalize(path)]]=c
    return out
K=qpa.PathAlgebra(k,qpa.Quiver(['k'],[]))
def space(n):return K.module_from_matrices([n],[])
constraints=[[] for _ in range(25)]
syzygy_dims={}
for degree in [3,4]:
    mons=sbasis[degree-2]
    rows=[coords(r*m,sbasis[degree]) for r in srels for m in mons]
    phi=space(len(rows)).homomorphism_to(space(len(sbasis[degree])),[rows])
    inc=phi.kernel_inclusion()
    syz=[inc.image(b).basis_coefficients for b in inc.source.basis_elements()]
    syzygy_dims[str(degree)]=len(syz)
    gm=[evaluate(m,G) for m in mons]
    products=[[a*b for b in gvars] for a in gm]
    for relation in range(5,10):
        for variable in range(5):
            row=constraints[(relation-5)*5+variable]
            for s in syz:
                val=G.zero()
                for j in range(len(mons)):
                    coeff=s[relation*len(mons)+j]
                    if not coeff.is_zero:val=val+products[j][variable].scale_left(coeff)
                row.extend(coords(val,gbasis[degree-1]))
    report('syzygies',degree=degree,dimension=len(syz),constraint_columns=len(constraints[0]))

eq=space(25).homomorphism_to(space(len(constraints[0])),[constraints])
inc=eq.kernel_inclusion()
tangent=[inc.image(b).basis_coefficients for b in inc.source.basis_elements()]
gauge=[sc(c) for row in [[alpha,-1,0,0,0],[1,-1,0,0,0],[0,0,1,0,0],[0,0,0,1,0],[0,0,0,0,2]] for c in row]
assert eq.image(eq.source.element([gauge])).is_zero
report('residual_tangent',dimension=len(tangent),gauge_dimension=1,mod_gauge_dimension=len(tangent)-1)
out={'schema':'js-g12-residual-conormal-v1','engine':version('qpa-rust'),'field':'Q','alpha':str(alpha),
     'variables':names,'fixed_relations':['u^2','v^2','wz','alpha*uw+vw','uz+vz'],
     'varying_relations':['w^2+alpha*ut-vt','z^2+ut-vt','wt','zt','t^2'],
     'relation_corrections':'Each varying relation may map to an arbitrary linear form; coordinate order relation then u,v,w,z,t.',
     'syzygy_dimensions':syzygy_dims,'constraint_columns':len(constraints[0]),
     'tangent_dimension':len(tangent),'gauge_dimension':1,'quotient_dimension':len(tangent)-1,
     'tangent_basis':[[str(c) for c in row] for row in tangent],
     'translation_t_gauge':[str(c) for c in gauge],
     'constraint_matrix':[[str(c) for c in row] for row in constraints]}
if expected:
    assert {a:b for a,b in out.items() if a!='engine'}=={a:b for a,b in expected.items() if a!='engine'}
    report('verified',certificate=str(args.verify))
args.output.write_text(json.dumps(out,indent=2)+'\n')
report('saved',output=str(args.output))
