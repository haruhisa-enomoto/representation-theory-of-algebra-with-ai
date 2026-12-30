"""Verify both sides of the local receiver correction and the 151-dimensional Cartan."""
import argparse
import json
import platform
from datetime import datetime, timezone
from importlib.metadata import version
from itertools import product
from pathlib import Path

import qpa
import sympy as sp

POINTS = [[1,0,0],[0,1,0],[0,0,1],[1,1,1]]
EDGES = [(0,1),(1,0),(1,2),(2,3),(3,2)]
NAMES = ["01","10","12","23","32","A2"]


def require(condition,message):
    if not condition:
        raise ValueError(message)


def matrices():
    result = []
    for i,j in EDGES:
        top,bottom = POINTS[i],POINTS[j]
        extension = next(w for w in POINTS if sp.Matrix([top,bottom,w]).det())
        result.append([[[a,c],[0,b]] for a,b,c in zip(top,bottom,extension,strict=True)])
    result.append([[[c]] for c in POINTS[2]])
    return result


def local_model(kronecker, reflected):
    blocks = matrices()
    if reflected:
        blocks = [[[list(col) for col in zip(*matrix)] for matrix in triple] for triple in blocks]
    modules = [kronecker.module_from_integer_matrices(
        [len(triple[0]),len(triple[0][0])],list(zip("xyz",triple,strict=True))
    ) for triple in blocks]
    edges = [(v,u) for u,v in EDGES] if reflected else EDGES
    # Arrows of the ordinary-composition right-module quiver run opposite to natural maps.
    arrows = []
    compositions = {}
    for source in range(6):
        for target in range(6):
            if source<5 and target<5:
                selected = edges[source][0]==edges[target][1] and edges[source][0]!=2
            elif source<5 and target==5:
                selected = edges[source][0]==2
            elif source==5 and target<5:
                selected = edges[target][1]==2
            else:
                selected = False
            if selected:
                tag = f"f{source}_{target}"
                arrows.append((str(target),str(source),tag))
                morphism, = modules[source].hom_basis_to(modules[target])
                compositions[tag] = morphism
    path = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver([str(i) for i in range(6)],arrows))
    relations = [path.generator(f)*path.generator(g)
                 for _,v,f in arrows for w,_,g in arrows if v==w and v!="5"]
    end = path.quotient(relations)
    hom = [[a.hom_dimension_to(b) for b in modules] for a in modules]
    require(int(end.dimension())==sum(map(sum,hom))==15,"local dimension")
    require([p.dimension_vector for p in end.indecomposable_projectives()]
            ==[list(row) for row in zip(*hom)],"local Cartan orientation")

    def hom_module(target):
        bases = [a.hom_basis_with_coefficients_to(target) for a in modules]
        actions = []
        for source,destination,tag in arrows:
            old,new = bases[int(source)],bases[int(destination)]
            if old.dimension and new.dimension:
                # QPA compose applies the receiver, then its argument.
                rows = [new.coefficients(compositions[tag].compose(f)) for f in old.basis]
                require(all(r is not None for r in rows),"Hom precomposition coordinates")
                actions.append((tag,rows))
        return end.module_from_matrices([b.dimension for b in bases],actions)

    for m,p in zip(modules,end.indecomposable_projectives(),strict=True):
        require(hom_module(m).isomorphic_to(p),"represented projective")
    return modules,hom_module,hom


def periodic(module,first,vector):
    left,right = module.nth_syzygy(first),module.nth_syzygy(first+2)
    require(left.dimension_vector==vector==right.dimension_vector,"candidate periodic dimension vectors")
    require(not left.is_projective and left.isomorphic_to(right),"nonprojective periodic isomorphism")
    return {"module":module.dimension_vector,"first_degree":first,"period":2,
            "nonprojective_syzygy":vector}


def local_certificates():
    kronecker = qpa.PathAlgebra(qpa.Field.rational(),
                                qpa.Quiver(["a","b"],[("a","b",c) for c in "xyz"]))
    modules,hom,cartan = local_model(kronecker,False)
    i0,i1 = kronecker.indecomposable_injectives()
    targets = [*(m.d_tr() for m in modules),i1,i0.d_tr()]
    tests = [hom(t) for t in targets]
    bridge = periodic(tests[2],2,[1,0,0,1,0,1])
    for j,test in enumerate(tests):
        if j==2:
            continue
        require(test.projective_dimension(1)==1 and not test.is_projective
                and test.nth_syzygy(1).is_projective,"finite Kronecker test")
    dual,dual_hom,_ = local_model(kronecker,True)
    dual_targets = [*(m.d_tr() for m in dual),i1,i0.d_tr()]
    dual_tests = [dual_hom(t) for t in dual_targets]
    dual_periods = {}
    for index,first,at,multiplicity in ((0,1,0,3),(1,1,0,2),(2,2,1,2),(3,1,0,2),
                                       (4,1,0,1),(6,1,0,1),(7,1,0,2)):
        expected = [0]*6
        expected[at] = multiplicity
        name = [*NAMES,"I1","I2"][index]
        dual_periods[name] = periodic(dual_tests[index],first,expected)
    require(dual_tests[5].projective_dimension(1)==1 and not dual_tests[5].is_projective
            and dual_tests[5].nth_syzygy(1).is_projective,"finite reflected point test")
    return {"local_hom_matrix":cartan,"order":[*NAMES,"I1","I2"],
            "pd_original":[1,1,"infinity",1,1,1,1,1],"bridge":bridge,
            "pd_reflected":["infinity"]*5+[1,"infinity","infinity"],
            "reflected_periodic_isomorphisms":dual_periods}


def global_cartan():
    vertices = ["0","1","2"]
    arrows = [(str(i),str((i+1)%3),f"{a}{i}") for i in range(3) for a in "xyz"]
    path = qpa.PathAlgebra(qpa.Field.rational(),qpa.Quiver(vertices,arrows))
    relations = []
    for i in range(3):
        first = [path.generator(f"{a}{i}") for a in "xyz"]
        second = [path.generator(f"{a}{(i+1)%3}") for a in "xyz"]
        for j,k in product(range(3),repeat=2):
            if j==k==0:
                continue
            relation = first[j]*second[k]
            relations.append(relation-first[0]*second[0] if j==k else relation)
    algebra = path.quotient(relations)
    require(int(algebra.dimension())==15,"cyclic Frobenius dimension")
    modules = [*algebra.indecomposable_projectives(),*algebra.simple_modules()]
    blocks = [*matrices(),[[[int(i==j)] for i in range(3)] for j in range(3)]]
    for index,triple in enumerate(blocks):
        edge = int(index==6)
        dims = [0,0,0]
        dims[edge],dims[edge+1] = len(triple[0]),len(triple[0][0])
        modules.append(algebra.module_from_integer_matrices(
            dims,[(f"{a}{edge}",m) for a,m in zip("xyz",triple,strict=True)]))
    hom = sp.Matrix([[a.hom_dimension_to(b) for b in modules] for a in modules])
    y = sp.zeros(1,13)
    y[6],y[7] = 1,-1
    pairing = list(y*hom.T)
    require(int(sum(hom))==151 and hom.rank()==12,"global Cartan size or rank")
    require(not any(y*hom) and [i for i,v in enumerate(pairing) if v]==[8],"isolated bridge column")
    return {"dimension":151,"rank":12,"order":["P0","P1","P2","S0","S1","S2",*NAMES,"I1@1"],
            "projective_annihilator":[int(v) for v in y],
            "injective_pairings":[int(v) for v in pairing]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--verify",type=Path)
    mode.add_argument("--output",type=Path)
    args = parser.parse_args()
    result = {"format_version":1,"field":"Q","points":POINTS,"edges":[list(e) for e in EDGES],
              "edge_matrices":matrices(),"receiver":2,"local":local_certificates(),
              "global":global_cartan()}
    if args.verify:
        saved = json.loads(args.verify.read_text())
        saved.pop("run")
        require(saved==result,"saved certificate differs")
        print("Verified the eight finite local tests, eight periodic isomorphisms and the global Cartan.")
        return
    result["run"] = {"date_utc":datetime.now(timezone.utc).isoformat(timespec="seconds"),
                     "qpa_rust":version("qpa-rust"),"sympy":version("sympy"),
                     "python":platform.python_version(),"os":platform.system(),
                     "architecture":platform.machine(),"agent":"Codex /root/finite_side"}
    args.output.write_text(json.dumps(result,separators=(",",":"))+"\n")


if __name__=="__main__":
    main()
