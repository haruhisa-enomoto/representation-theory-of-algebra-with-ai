"""Exact finite tip multiplication, quotient-action and dimension certificate for the ARC tensor reduction to dimension 428."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import product
from importlib.metadata import version
from pathlib import Path
import json
import qpa

def add(out,vector,scalar=1):
    for a,c in vector.items():
        u=out.get(a,0)+scalar*c
        if u:out[a]=u
        elif a in out:del out[a]

def echelon(rows):
    piv={}
    for r in rows:
        row=dict(r)
        for v in sorted(piv):
            if v in row:add(row,piv[v],-row[v])
        if row:
            v=min(row);c=row[v]
            piv[v]={i:Q(z,c) for i,z in row.items()}
    return piv

def compute():
    k=qpa.Field.rational()
    p=qpa.PathAlgebra(k,qpa.Quiver(['e'],[('e','e','x'),('e','e','y')]))
    x,y=[p.generator(w) for w in ('x','y')]
    alg=p.quotient([x*x,y*y,y*x-(x*y).scale_left(k.element(2))])
    can=alg.canonical_basis_object(); vs=can.basis_vectors
    ws=[''.join(z.name for z in v.representative.terms[0][0].walk_or_vertex()) for v in vs]
    pro={}
    for (i,l),(j,r) in product(enumerate(ws),repeat=2):
        arr=can.coefficients(vs[i]*vs[j])
        pro[l,r]={ws[h]:Q(int(c.numerator),int(c.denominator)) for h,c in enumerate(arr) if not c.is_zero}
    verts=['r','q','p','s']
    coords={'r':(0,0),'q':(0,1),'p':(1,0),'s':(1,1)}
    labels={u:v for v,u in coords.items()}
    paths=list(product(verts,ws,range(2)))
    def end(p):
        v,w,b=p;i,j=coords[v]
        return labels[(i+(0 if w=='e' else len(w)))%2,(j+b)%2]
    def mul(a,b):
        out={}
        for (u,w,t),c in a.items():
            for (v,z,s),d in b.items():
                if end((u,w,t))==v and s+t<2:
                    add(out,{(u,j,s+t):c*d*l for j,l in pro[w,z].items()})
        return out
    def unit(v,a):
        return {(v,'e',1):Q(1)} if a=='z' else {(v,a,0):Q(1)}
    def comb(*terms):
        out={}
        for v,a,c in terms:add(out,unit(v,a),c)
        return out
    g={'r':unit('r','e'),'s':unit('s','e'),'f':comb(('p','e',1),('q','e',1))}
    for v,ars in [('r','xyz'),('q','xy'),('p','zx'),('s','x')]:
        for a in ars:g[v+a]=unit(v,a)
    g['d_sf']=comb(('s','y',1),('s','z',-1))
    g['d_fr']=comb(('p','y',1),('q','z',1))
    space=echelon(g.values())
    while True:
        nxt=echelon([*space.values(),*(mul(v,t) for v,t in product(space.values(),g.values()))])
        if len(space)==len(nxt):break
        space=nxt
    def reduce(row):
        row=dict(row)
        for v in sorted(space):
            if v in row:add(row,space[v],-row[v])
        return row
    u=unit('p','e');v=mul(u,g['d_fr']);w=mul(g['d_sf'],u);t=mul(w,g['d_fr'])
    bas={'u':u,'v':v,'w':w,'t':t}
    res={name:reduce(expr) for name,expr in bas.items()}
    assert len(space)==28 and len(echelon(res.values()))==4
    actions={}
    for side in ('left','right'):
        arr={}
        for name,gen in g.items():
            if name in ('r','s','f'):continue
            for b,expr in bas.items():
                new=reduce(mul(gen,expr) if side=='left' else mul(expr,gen))
                if not new:continue
                tgt=next(z for z in bas if new==res[z])
                arr[f'{name},{b}']=tgt
        actions[side]=arr
    assert actions['left']=={'d_sf,u':'w','d_sf,v':'t'}
    assert actions['right']=={'d_fr,u':'v','d_fr,w':'t'}
    return {'field':'Q','scope':'Exact finite quantum-tip multiplication and quotient bimodule actions. The all-degree tensor resolution and descent are proved separately.','source_dimension':472,'quantum_basis':ws,'tip_dimension':len(paths),'tip_subalgebra_dimension':len(space),'quotient_dimension':len(res),'quotient_basis':['u=bar p','v=u d_fr','w=d_sf u','t=d_sf u d_fr'],'generator_actions_on_quotient':actions,'arc_dimension':472-len(res)}
if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--parent", type=Path, default=Path("data/auslander-reiten-counterexample/arc-472.json"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    parent = json.loads(args.parent.read_text())
    result = compute()
    first = len(parent["seed_basis"])
    defect = result["quotient_dimension"]
    result["qpa_rust"] = version("qpa-rust")
    result["first_factor_dimension"] = first
    result["convex_arm_dimension"] = result.pop("arc_dimension")
    result["source_dimension"] = parent["algebra_dimension"]
    result["tensor_quotient_dimension"] = first * defect
    result["algebra_dimension"] = result["source_dimension"] - first * defect
    assert result["convex_arm_dimension"] == 468 and result["algebra_dimension"] == 428
    result = json.loads(json.dumps(result))
    if args.check:
        saved = json.loads(args.output.read_text())
        saved.pop("qpa_rust")
        result.pop("qpa_rust")
        assert saved == result, "Tensor quotient certificate differs"
    else:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print("Single-arm dimension", result["convex_arm_dimension"], "and tensor reduction", result["algebra_dimension"])
