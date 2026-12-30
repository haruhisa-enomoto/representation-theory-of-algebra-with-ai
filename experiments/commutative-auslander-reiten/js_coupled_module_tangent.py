"""Native JS ring/module lifts for three residual negative tangent directions."""
import argparse,json,time
from fractions import Fraction
from pathlib import Path
from importlib.metadata import version
import qpa

ap=argparse.ArgumentParser(description=__doc__)
mode=ap.add_mutually_exclusive_group()
mode.add_argument('--generate','--output',dest='generate',type=Path)
mode.add_argument('--verify',type=Path)
args=ap.parse_args()
expected=json.loads(args.verify.read_text()) if args.verify else None
k=qpa.Field.rational()
alpha=Fraction(expected['alpha']) if expected else Fraction(2)
a=Fraction(expected['a']) if expected else Fraction(1)
assert alpha==2 and a==1, 'This finite certificate has Q, alpha=2, a=1 scope.'
if expected:assert expected['field']=='Q'
sc=lambda x:k.element(Fraction(x).numerator,Fraction(x).denominator)
K=qpa.PathAlgebra(k,qpa.Quiver(['k'],[]))
spaces={}
def space(n):
    if n not in spaces:spaces[n]=K.module_from_matrices([n],[])
    return spaces[n]
def rank(rows,n):return space(len(rows)).homomorphism_to(space(n),[rows]).image_module().dimension
start=time.monotonic();outputs=[]
for direction in ['A','B','D']:
    names=['u','v','w','z','t','eps']
    P=qpa.PathAlgebra(k,qpa.Quiver(['p'],[('p','p',n) for n in names]))
    u,v,w,z,t,e=xs=[P.generator(n) for n in names]
    f=[P.zero() for _ in range(5)]
    if direction=='A':f[0]=w
    if direction=='B':f[1]=z
    if direction=='D':f[1]=u-v;f[2]=w;f[4]=t
    relations=[u*u,v*v,w*z,(u*w).scale_left(sc(alpha))+v*w,u*z+v*z,
               w*w+(u*t).scale_left(sc(alpha))-v*t-e*f[0],
               z*z+u*t-v*t-e*f[1],w*t-e*f[2],z*t-e*f[3],t*t-e*f[4],e*e]
    relations += [xs[j]*xs[i]-xs[i]*xs[j] for i in range(6) for j in range(i+1,6)]
    R=P.quotient(relations)
    assert R.dimension()=='24'
    u,v,w,z,t,e=[R.generator(n) for n in names]
    regular=R.indecomposable_projectives()[0]
    free=qpa.MatrixModule.direct_sum([regular,regular])
    g=regular.minimal_generating_set()[0]
    e1,e2=[inc.image(g) for inc in free.direct_sum_inclusions()]
    relation=free.subrepresentation_inclusion([e1.act_by(u)+e2.act_by(z),e1.act_by(w).scale_left(sc(a))+e2.act_by(v)])
    projection=relation.cokernel_projection();M=projection.range
    assert M.dimension==24
    mbasis=M.basis_elements()
    epsrank=rank([b.act_by(e).basis_coefficients for b in mbasis],24)
    assert epsrank==12
    words=[(0,R.one()),(1,R.one()),(0,u),(0,v),(0,w),(0,z),(0,t),
           (1,u),(1,w),(1,t),(0,u*z),(0,v*t)]
    lift=[projection.image([e1,e2][side].act_by(word)) for side,word in words]
    change=space(24).homomorphism_to(space(24),[[b.basis_coefficients for b in lift+[b.act_by(e) for b in lift]]])
    assert change.is_isomorphism
    inverse=change.inverse()
    action={}
    for name,generator in zip(names[:5],[u,v,w,z,t]):
        action[name]=[]
        for b in lift:
            row=inverse.image(space(24).element([b.act_by(generator).basis_coefficients])).basis_coefficients
            action[name].append([str(c) for c in row])
    rank_cache={}
    def hom_rank(c):
        if c in rank_cache:return rank_cache[c]
        rows=[]
        for b in mbasis:
            rows.append(b.act_by(u).basis_coefficients+b.act_by(w).scale_left(sc(c)).basis_coefficients)
        for b in mbasis:
            rows.append(b.act_by(z).basis_coefficients+b.act_by(v).basis_coefficients)
        value=rank(rows,48)
        rank_cache[c]=value
        return value
    ranks=[hom_rank(a*alpha**i) for i in range(7)]
    sample_coefficients=list(range(18))
    sample_ranks=[hom_rank(Fraction(c)) for c in sample_coefficients]
    assert all(r<=16 for r in sample_ranks)
    result={'direction':direction,'R_dimension':24,'R_layers':regular.radical_series(),
            'M_dimension':24,'M_layers':M.radical_series(),'M_socle':M.socle().dimension,
            'eps_rank':epsrank,'Hom_coefficients':[str(a*alpha**i) for i in range(7)],
            'Hom_ranks':ranks,'Ext_degrees':list(range(1,7)),
            'Ext_dimensions':[48-ranks[i]-ranks[i+1] for i in range(6)],
            'polynomial_rank_sample_coefficients':sample_coefficients,
            'polynomial_rank_sample_ranks':sample_ranks,
            'Hom_matrix_size':48,'Hom_matrix_parameter_degree':1,
            'maximal_minor_size':17,'maximal_minor_degree_bound':17}
    outputs.append(result)
    print(json.dumps(dict(seconds=round(time.monotonic()-start,3),**result)),flush=True)
    result['epsilon_free_actions']=action
out={'schema':'js-coupled-module-tangent-v1','engine':version('qpa-rust'),'field':'Q','alpha':'2','a':'1','results':outputs}
if expected:
    for key,value in out.items():
        if key!='engine' and expected[key]!=value:raise ValueError(f'certificate mismatch: {key}')
    print(json.dumps({'stage':'verified','seconds':round(time.monotonic()-start,3)}),flush=True)
else:
    output=args.generate or Path(__file__).with_name('output.json')
    output.write_text(json.dumps(out,separators=(',',':'))+'\n')
