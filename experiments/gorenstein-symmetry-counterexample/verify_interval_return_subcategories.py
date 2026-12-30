"""Verify the fixed-column subcategory obstruction over the rational five-vertex algebra."""
import argparse
import json
import platform
from fractions import Fraction
from importlib.metadata import version
from itertools import product
from pathlib import Path

import numpy as np
import qpa
import sympy as sp


SEED = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")
U_MAX = (8,20,20,10,2)
B_MIN = (30,50,35,13,2)
B_MAX = (43,91,85,41,8)
H = (1,4,6,4,1)
W = (1,-1,1,-1,1)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def modules(manifest):
    data = json.loads(manifest.read_text())
    quiver = qpa.Quiver(list("01234"),[tuple(a) for a in data["arrows"]])
    path = qpa.PathAlgebra(qpa.Field.rational(),quiver)
    relations = []
    for terms in data["relations"]:
        relation = path.zero()
        for c, word in terms:
            relation += path.element(quiver.path(word)).scale_left(path.field.element(c))
        relations.append(relation)
    algebra = path.quotient(relations)
    interval = algebra.module_from_integer_matrices([0,0,0,1,1],[("s3",[[1]])]).dual()
    inclusion = interval.projective_cover().kernel_inclusion()
    old = algebra.opposite()
    extra = [old.simple_modules()[4],inclusion.source]
    return [*old.indecomposable_projectives(),*extra],inclusion


def coordinates(space, morphisms):
    rows = [[sp.Rational(str(c)) for c in space.coefficients(g)] for g in morphisms]
    return sp.Matrix(rows) if rows else sp.zeros(0,space.dimension)


def fixed_data(manifest):
    objects, inclusion = modules(manifest)
    hom = [[a.hom_basis_with_coefficients_to(b) for b in objects] for a in objects]
    full = sp.Matrix([[space.dimension for space in row] for row in hom])
    require(tuple(full[5,:5]) == U_MAX and tuple(full[6,:5]) == B_MAX,"full return spaces")
    lifts = [[inclusion.compose(a) for a in hom[3][i].basis] for i in range(7)]
    lift_ranks = [coordinates(hom[6][i],lifts[i]).rank() for i in range(7)]
    require(tuple(lift_ranks) == (*B_MIN,0,12),"extensions through the cover")
    whole_s4 = []
    for i in range(5):
        maps = [a.compose(b) for a in hom[5][4].basis for b in hom[4][i].basis]
        whole_s4.append(coordinates(hom[5][i],maps).rank())
    require(tuple(whole_s4)==U_MAX,"maps generated at P4 from S")
    old_to_bottom = hom[3][0].basis[29]
    rank_s = coordinates(hom[5][0],[a.compose(old_to_bottom) for a in hom[5][3].basis]).rank()
    require(rank_s==8 and hom[5][3].dimension==10,"S row from 3 to 0")
    map_to_bottom = hom[4][0].basis[9]
    after = [a.compose(map_to_bottom) for a in hom[6][4].basis]
    rank_k = coordinates(hom[6][0],[*lifts[0],*after]).rank()-lift_ranks[0]
    require(rank_k==6 and hom[6][4].dimension-lift_ranks[4]==6,"nonextending maps from 4 to 0")

    # From S use its indicated two maps to P1. From K also use two maps to S.
    # No retained S-to-K component exists, so these compositions exhaust the closure.
    s_generators = [hom[5][1].basis[i] for i in (0,10)]
    from_s = [[a.compose(b) for a in s_generators for b in hom[1][j].basis] for j in range(7)]
    from_s[5] += hom[5][5].basis
    require(not any(not a.is_zero for a in from_s[6]),"S to K vanishes")
    extra_to_p0 = hom[6][0].basis[2]
    from_k = [[*lifts[j],*[extra_to_p0.compose(a) for a in hom[0][j].basis],
               *[q.compose(a) for q in hom[6][5].basis[:2] for a in from_s[j]]] for j in range(7)]
    from_k[6].append(next(a for a in hom[6][6].basis if a.is_isomorphism))
    generated = full[:5,:].col_join(sp.Matrix([
        [coordinates(hom[i][j],maps[j]).rank() for j in range(7)] for i,maps in [(5,from_s),(6,from_k)]]))
    require(generated.det()==1,"selected subcategory determinant")
    return full, {"full_cartan":[list(map(int,row)) for row in full.tolist()],
        "rows_extending_through_P3":list(map(int,lift_ranks)), "S4_generates":list(map(int,whole_s4)),
        "S_rank_3_to_0":int(rank_s),"K_quotient_rank_4_to_0":int(rank_k),
        "selected_cartan":[list(map(int,row)) for row in generated.tolist()],
        "selected_dimension":int(sum(generated)), "selected_determinant":int(generated.det()),
        "selected_interval_test_row":[int(x) for x in (generated.inv()*generated.T)[5,:5]]}


def enumerate_rows(full):
    old = full[:5,:5]
    fixed = full[:5,5:]
    require(old.det()==1,"old determinant")
    inverse = old.inv()
    transform = inverse*old.T
    require(sp.Matrix([H])*transform==sp.Matrix([H]),"fixed exterior dimension vector")
    X,Y = [tuple(int(x) for x in row) for row in (fixed.T*transform.inv()).tolist()]
    r = tuple(int(x) for x in (inverse*fixed)[:,1])
    require(X==(201,710,960,585,135) and Y==(124,390,500,298,68),"eliminated columns")
    require(r==(8,-12,18,-26,40),"second inverse column")
    old = np.array(old.tolist(),dtype=np.int64)
    inv = np.array(inverse.tolist(),dtype=np.int64)
    fixed = np.array(fixed.tolist(),dtype=np.int64)
    tested = 0
    remaining = [0]*4
    for u4,b4,u3,b3 in product(range(3),range(2,9),range(11),range(13,42)):
        t = Fraction(26-b3+4*b4,45-u3+4*u4)
        if not 0<t<1:
            continue
        l,m = t.numerator,t.denominator
        v = b4-68+t*(135-u4)
        options = []
        for i in range(3):
            choices = []
            for a in range(U_MAX[i]+1):
                b = Y[i]-t*(X[i]-a)+v*H[i]
                if b.denominator==1 and B_MIN[i]<=b<=B_MAX[i]:
                    choices.append((a,int(b)))
            options.append(choices)
        for f in range(5):
            denominator = m*(b4-28-f)+l*(55-u4)
            if denominator==0 or (m*v)%denominator:
                continue
            for pairs in product(*options):
                u = tuple(a for a,_ in pairs)+(u3,u4)
                b = tuple(a for _,a in pairs)+(b3,b4)
                for c in range(11):
                    entry = c-dot(r,u)
                    if entry==0 or entry%m:
                        continue
                    d = 12+4*b4+t*(c-18-4*u4)
                    if d.denominator!=1 or not 13<=d<=41 or (1-dot(u,W))%entry:
                        continue
                    if dot(b,W)+(1-dot(u,W))//entry*(d-dot(b,r))!=4:
                        continue
                    U = np.array([u,b],dtype=np.int64)
                    F = np.array([[1,c],[f,int(d)]],dtype=np.int64)
                    schur = F-U@inv@fixed
                    n1,n2,n3,n4 = schur.ravel()
                    det = n1*n4-n2*n3
                    require(det==denominator*entry//m,"Schur determinant")
                    adj = np.array([[n4,-n2],[-n3,n1]],dtype=np.int64)
                    test = adj@np.column_stack((fixed.T-U@inv@old.T,F.T-U@inv@U.T))
                    if np.any(test%det):
                        continue
                    tested += 1
                    conditions = [c<=u3,u4!=2 or u==U_MAX,u[0]>=u3-2,b[0]-30>=b4-2]
                    for i,condition in enumerate(conditions):
                        if not condition:
                            break
                        remaining[i] += 1
    singular_pairs = [(f,u4) for f,u4 in product(range(5),range(3))
                      if 68-Fraction(40-f,80)*(135-u4) in range(2,9)]
    require(tested==1086 and remaining[-1]==0 and not singular_pairs,"final classification")
    return {"nonsingular_before_closure":tested,"remaining_after_four_closure_tests":remaining,
            "singular_boundary_pairs":singular_pairs}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--seed",type=Path,default=SEED)
    output=parser.add_mutually_exclusive_group(required=True)
    output.add_argument("--output",type=Path)
    output.add_argument("--verify",type=Path)
    args=parser.parse_args()
    full,finite=fixed_data(args.seed)
    record={"field":"Q","scope":"Subalgebras retaining all maps from old projectives, two full old right modules and the natural K to P3 inclusion; obstruction to finite left regular injective dimension",
            "order":["P0","P1","P2","P3","P4","S4","K4"],"orientation":"rows of maps out of the indicated ordinary right R-modules; input bound quiver represents paper-left modules",
            "source_generators":{"S4_to_P1":[0,10],"K_to_P3":"syzygy inclusion","K_to_S4":[0,1],"K_to_P0":[2],"indices":"zero-based QPA Hom bases"},
            "qpa-rust":version("qpa-rust"),"python":platform.python_version(),"sympy":sp.__version__,"numpy":np.__version__,
            "fixed":finite,"enumeration":enumerate_rows(full)}
    if args.verify:
        stored=json.loads(args.verify.read_text())
        require(all(stored[k]==record[k] for k in ("field","order","orientation","source_generators","fixed","enumeration")),"stored calculation")
    else:
        args.output.write_text(json.dumps(record,indent=2)+"\n")
    print(record["enumeration"])


if __name__=="__main__":
    main()
