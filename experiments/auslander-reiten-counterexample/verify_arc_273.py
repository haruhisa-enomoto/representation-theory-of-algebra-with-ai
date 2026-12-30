"""Rational multiplication and descent in the skew Kronecker tip of the 273-dimensional algebra."""

import argparse
from collections import Counter
from fractions import Fraction
from importlib.metadata import version
from itertools import product
import json
from pathlib import Path

import qpa


def new_factor(field, sources=False):
    vertices = ["0", "1"]
    arrows = [("1", "0", "x"), ("1", "0", "y"), ("0", "0", "a0"), ("1", "1", "a1")]
    if sources:
        vertices += ["p", "q"]
        arrows.extend([("0", t, "m" + t) for t in ("p", "q")])
    paths = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    x, y, a0, a1 = [paths.generator(w) for w in ("x", "y", "a0", "a1")]
    rel = [a0*a0, a1*a1, a1*x - (x*a0).scale_left(field.element(2)), a1*y - y*a0]
    if sources:
        for t, slope in (("p", 1), ("q", -1)):
            m = paths.generator("m" + t)
            rel.extend([a0*m, y*m - (x*m).scale_left(field.element(slope))])
    return paths.quotient(rel)


def add(row, other, scalar):
    for key, v in other.items():
        x = row.get(key, 0) + scalar*v
        if x:
            row[key] = x
        else:
            row.pop(key, None)


def reduce(row, basis):
    out = dict(row)
    for j in sorted(basis):
        if j in out:
            add(out, basis[j], -out[j])
    return out


def insert(basis, row):
    v = reduce(row, basis)
    if v:
        p = min(v)
        d = v[p]
        v = {j: Fraction(x,d) for j,x in v.items()}
        basis[p] = v
        return v
    return None


def calculate():
    k = qpa.Field.rational()
    source = new_factor(k, sources=True)
    labels = [tuple(a.name for a in z.representative.terms[0][0].walk_or_vertex())
              for z in source.canonical_basis_object().basis_vectors]
    assert len(labels) == 14
    quantum = new_factor(k)
    cb = quantum.canonical_basis_object()
    reps = cb.basis_vectors
    keys = []
    for z in reps:
        path = z.representative.terms[0][0]
        letters = tuple(a.name for a in path.walk_or_vertex()) if path.length else ()
        hor = next((a for a in letters if a in ("x","y")), "e")
        skew = int(any(t.startswith("a") for t in letters))
        # Normalize to the representative in horizontal-then-skew order.
        scalar = 2 if len(letters)==2 and letters[0]=="a1" and letters[1]=="x" else 1
        keys.append(((int(path.source),hor,skew),scalar))
    factor = {}
    for (i,(p,s)),(j,(q,t)) in product(enumerate(keys),repeat=2):
        coords = cb.coefficients(reps[i]*reps[j])
        factor[p,q] = {r:Fraction(int(c.numerator)*z,int(c.denominator)*s*t)
                       for (r,z),c in zip(keys,coords) if not c.is_zero}
    vertices = list(product(range(2),repeat=2))
    paths = [(i,j,w,a,z) for (i,w,a),_ in keys for j,z in product(range(2),repeat=2)]
    paths.sort()

    def end(u):
        i,j,w,a,z = u
        return i-int(w!="e"),j^z

    def multiply(left,right):
        out = {}
        for (i,j,w,a,z),b in left.items():
            for (l,h,w1,a1,z1),d in right.items():
                if h!=j^z or z+z1>1:
                    continue
                for (i2,w2,a2),n in factor[(i,w,a),(l,w1,a1)].items():
                    add(out,{(i2,j,w2,a2,z+z1):n},b*d)
        return out

    def action(v):
        return {p:(-x if (int(p[2]=="y")+p[4])%2 else x) for p,x in v.items()}

    ids = [{(i,j,"e",0,0):1 for i,j in vertices if i+j==d} for d in range(3)]
    gs = dict()
    for d in (1,2):
        y,x = {},{}
        for i,j in vertices:
            if i+j!=d:
                continue
            if i:
                y[i,j,"y",0,0]=1
                x[i,j,"x",0,0]=1
            if j:
                y[i,j,"e",0,1]=(-1)**i
        gs["Y",d]=y
        gs["X",d]=x
    for d in (0,1):
        gs["up",d]={(i,j,"e",0,1):(-1)**i for i,j in vertices if i+j==d and not j}
    for d in range(3):
        gs["a",d]={(i,j,"e",1,0):1 for i,j in vertices if i+j==d}

    basis = {}
    todo = []
    for row in [*ids,*gs.values()]:
        if v:=insert(basis,row):
            todo.append(v)
    while todo:
        u = todo.pop()
        for v in gs.values():
            if z:=insert(basis,multiply(u,v)):
                todo.append(z)
    assert len(paths)==32 and len(basis)==24
    assert all(not reduce(action(v),basis) for v in basis.values())
    def corner(u):
        return sum(u[:2]),sum(end(u))
    cartan = Counter(corner(p) for p in basis)
    assert all(len({corner(p) for p in row})==1 for row in basis.values())
    assert all(len({p[2]=="x" for p in row})==1 for row in basis.values())
    residue = [p for p in paths if p not in basis]
    tests = {}
    for side in ("right","left"):
        direction = 1 if side=="right" else 0
        terms=[[p for p in residue if corner(p)[direction]==d] for d in range(3)]
        ranks=[]
        for d in (1,2):
            arrow=dict(gs["Y",d])
            add(arrow,gs["X",d],-1)
            im={}
            for p in terms[d if direction else d-1]:
                value=multiply({p:1},arrow) if direction else multiply(arrow,{p:1})
                insert(im,reduce(value,basis))
            ranks.append(len(im))
        dims=list(map(len,terms))
        assert dims==[ranks[0],sum(ranks),ranks[1]]
        tests[side]={"term_dimensions":dims,"differential_ranks":ranks}
    cubic = 152+160+192+208
    difference = 14*(len(paths)-len(basis))
    h_saving = 2*27
    assert (cubic-difference-h_saving)//2==273
    return {"field":"Q","qpa_rust":version("qpa-rust"),"second_source_basis":labels,
            "tip_dimension":len(paths),"paired_subalgebra_dimension":len(basis),
            "paired_cartan":[[cartan[i,j] for j in range(3)] for i in range(3)],
            "discrepancy_dimension":len(residue),"odd_step_tests_at_parameter_one":tests,
            "cubic_dimension":cubic,"tensor_discrepancy":difference,
            "unused_auxiliary_cost":h_saving,"dimension_before_orbit":cubic-difference-h_saving,
            "basic_simple_count":9,"basic_dimension":(cubic-difference-h_saving)//2}


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",required=True,type=Path)
    p.add_argument("--check",action="store_true")
    args=p.parse_args()
    result=json.loads(json.dumps(calculate()))
    if args.check:
        old=json.loads(args.output.read_text())
        old.pop("qpa_rust")
        result.pop("qpa_rust")
        assert result==old
    else:
        args.output.write_text(json.dumps(result,indent=2)+"\n")
    print("Paired tip",result["paired_subalgebra_dimension"],"basic algebra",result["basic_dimension"])
