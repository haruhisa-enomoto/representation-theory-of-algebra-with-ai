"""Verify the horizontal Kronecker square and both discrepancy complexes over Q."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from importlib.metadata import version
from itertools import product
from pathlib import Path
import json

import qpa


def add(out, other, scalar=1):
    for p,v in other.items():
        x=out.get(p,0)+scalar*v
        if x:
            out[p]=x
        else:
            out.pop(p,None)


def reduce(row, space):
    row=dict(row)
    for key in sorted(space):
        if key in row:
            add(row,space[key],-row[key])
    return row


def insert(space, row):
    row=reduce(row,space)
    if not row:
        return None
    key=min(row)
    row={p:Fraction(v,row[key]) for p,v in row.items()}
    space[key]=row
    return row


def calculate(parent):
    field=qpa.Field.rational()
    quiver=qpa.Quiver(["0","1"],[("1","0","x"),("1","0","y")])
    alg=qpa.PathAlgebra(field,quiver).quotient([])
    basis=alg.canonical_basis_object()
    paths=[z.representative.terms[0][0] for z in basis.basis_vectors]
    names=[p.walk_or_vertex()[0].name for p in paths]
    ends={name:(int(p.source),int(p.target)) for name,p in zip(names,paths)}
    tab={}
    for (i,w),(j,v) in product(enumerate(names),repeat=2):
        coeffs=basis.coefficients(basis.basis_vectors[i]*basis.basis_vectors[j])
        tab[w,v]={n:Fraction(int(c.numerator),int(c.denominator))
                  for n,c in zip(names,coeffs) if not c.is_zero}

    def mult(f,g):
        out={}
        for (a,b),v in f.items():
            for (s,t),w in g.items():
                for (r,x),(q,y) in product(tab[a,s].items(),tab[b,t].items()):
                    add(out,{(r,q):x*y},v*w)
        return out

    def corner(p):
        return tuple(ends[p[0]][j]+ends[p[1]][j] for j in (0,1))

    vertices=list(product(range(2),repeat=2))
    ids=[{tuple(map(str,v)):1 for v in vertices if sum(v)==d} for d in range(3)]
    coefficients={}
    for d in (1,2):
        y={}
        for axis in (0,1):
            xx={}
            for v in vertices:
                if sum(v)!=d or not v[axis]:
                    continue
                sign=(-1)**sum(v[:axis])
                for letter, col in (("x",xx),("y",y)):
                    p=list(map(str,v))
                    p[axis]=letter
                    col[tuple(p)]=sign
            coefficients["x",d,axis]=xx
        coefficients["y",d]=y
    space={}
    todo=[]
    for row in [*ids,*coefficients.values()]:
        if r:=insert(space,row):
            todo.append(r)
    while todo:
        t=todo.pop()
        for g in coefficients.values():
            if v:=insert(space,mult(t,g)):
                todo.append(v)
    assert len(space)==12
    for row in space.values():
        assert len({corner(p) for p in row})==1
        assert len({tuple(v=="x" for v in p) for p in row})==1
        signed={p:(-v if (int(p[0] in ("x","y"))+int(p[1]=="y"))%2 else v)
                for p,v in row.items()}
        assert not reduce(signed,space)
    missing=[p for p in product(names,repeat=2) if p not in space]
    assert len(missing)==4
    corners=Counter(map(corner,missing))
    tests={}
    for side in ("right","left"):
        direction=int(side=="right")
        bydegree=[[p for p in missing if corner(p)[direction]==d] for d in range(3)]
        ranks=[]
        for d in (1,2):
            t=dict(coefficients["y",d])
            for axis in (0,1):
                add(t,coefficients["x",d,axis],-1)
            image={}
            for p in bydegree[d if direction else d-1]:
                value=mult({p:1},t) if direction else mult(t,{p:1})
                insert(image,reduce(value,space))
            ranks.append(len(image))
        dims=list(map(len,bydegree))
        assert dims==[ranks[0],sum(ranks),ranks[1]]
        tests[side]={"terms":dims,"ranks":ranks}
    core=4*4*4*4
    defect=4*4*len(missing)
    assert parent["glued_dimension"]==528 and core==256 and defect==64
    return {"field":"Q","qpa_rust":version("qpa-rust"),"horizontal_algebra":16,
            "horizontal_subalgebra":len(space),"horizontal_discrepancy":{
                f"{i}/{j}":n for (i,j),n in sorted(corners.items())},
            "tests_with_unit_pencils":tests,"old_core":core,"new_core":core-defect,
            "glued_parent":parent["glued_dimension"],"before_basic":parent["glued_dimension"]-defect,
            "basic_simples":8,"basic_dimension":(parent["glued_dimension"]-defect)//2}


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--parent",type=Path,default=Path("data/auslander-reiten-counterexample/arc-264.json"))
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    result=calculate(json.loads(args.parent.read_text()))
    if args.check:
        old=json.loads(args.output.read_text())
        result.pop("qpa_rust")
        old.pop("qpa_rust")
        assert result==old
    else:
        args.output.write_text(json.dumps(result,indent=2)+"\n")
    print("Horizontal dimension",result["horizontal_subalgebra"],"basic dimension",result["basic_dimension"])
