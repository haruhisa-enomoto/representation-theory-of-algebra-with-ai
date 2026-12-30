"""Compute the integral Cartan obstructions and the balanced bridge quotient."""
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


def generator():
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
    return algebra,modules

def quotient_cartan(bases,generators):
    count = len(bases)
    result = sp.zeros(count)
    for i in range(count):
        for j in range(count):
            target = bases[i][j]
            if not target.dimension:
                continue
            rows = []
            for source,destination,morphism in generators:
                for before in bases[i][source].basis:
                    two = before.compose(morphism)
                    for after in bases[destination][j].basis:
                        coefficients = target.coefficients(two.compose(after))
                        require(coefficients is not None,"component coordinates")
                        if any(str(c)!="0" for c in coefficients):
                            rows.append([sp.Rational(str(c)) for c in coefficients])
            result[i,j] = target.dimension - sp.Matrix(rows).rank()
    return result


def original_presentation(modules):
    result = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(modules,12)
    require(not result.relations_may_be_incomplete,"complete source presentation")
    source = result.quotient_algebra
    relations = [[(str(c),[str(a) for a in word.walk]) for word,c in rel.terms]
                 for rel in source.relations]
    return {"vertices":source.quiver.vertices,"arrows":source.quiver.arrows,"relations":relations}


def projected_algebra(data,modules):
    vertices,arrows,old = data["vertices"],data["arrows"],data["relations"]
    start = {tag:u for u,v,tag in arrows}
    finish = {tag:v for u,v,tag in arrows}
    removed, = [tag for u,v,tag in arrows if (u,v)==(vertices[8],vertices[6])]
    between, = [tag for u,v,tag in arrows if (u,v)==(vertices[6],vertices[7])]

    def presentation_without(omit):
        path = qpa.PathAlgebra(qpa.Field.rational(),
                               qpa.Quiver(vertices,[tuple(a) for a in arrows if a[2]!=omit]))

        def word(names):
            val = path.generator(names[0])
            for name in names[1:]:
                val *= path.generator(name)
            return val

        rels = []
        for relation in old:
            val = path.zero()
            for coefficient,names in relation:
                require(coefficient in ("1","-1") and names,"supported presentation coefficients")
                if omit not in names:
                    val += word(names) if coefficient=="1" else -word(names)
            if not val.is_zero:
                rels.append(val)
        return path,word,rels

    original,_,relations = presentation_without(None)
    source = original.quotient(relations)
    require(int(source.dimension())==151 and
            [p.dimension_vector for p in source.indecomposable_projectives()]==
            [[u.hom_dimension_to(v) for v in modules] for u in modules],
            "source algebra and generator orientation")
    path,word,relations = presentation_without(removed)
    for basis_element in source.canonical_basis():
        terms = basis_element.representative.terms
        require(len(terms)==1,"canonical path basis")
        names = [str(a) for a in terms[0][0].walk]
        if (names and removed not in names and start[names[0]] in (vertices[0],vertices[4])
                and finish[names[-1]]==vertices[6]):
            relations.append(word(names+[between]))
    balanced = path.quotient(relations)
    require(int(balanced.dimension())==126,"balanced presentation dimension")
    return balanced


def period_checks(raw,hom_matrix):
    require([p.dimension_vector for p in raw.indecomposable_projectives()]==hom_matrix,
            "balanced Hom orientation")
    conventional = raw.opposite()
    vertices = conventional.quiver.vertices
    arrows = [i for i,(a,b,tag) in enumerate(conventional.quiver.arrows)
              if {a,b}=={vertices[6],vertices[7]}]
    require(len(arrows)==2,"source cycle")
    def fibre(module):
        dims = module.dimension_vector
        total = 0
        for arrow in arrows:
            matrix = module.arrow_matrices[arrow]
            total += sp.Matrix([[sp.Rational(str(c)) for c in row] for row in matrix]).rank()
        return [dims[6],dims[7],int(total)]
    projectives = [fibre(p) for p in conventional.indecomposable_projectives()]
    injectives = [fibre(p) for p in conventional.indecomposable_injectives()]
    require(all(a==b==c for a,b,c in projectives),"restriction of a projective")
    require([i for i,(a,b,c) in enumerate(injectives) if not a==b==c]==[0,1,4,12],
            "restriction of injective witnesses")
    opposite_projectives = raw.indecomposable_projectives()
    opposite_injectives = raw.indecomposable_injectives()
    cycles = []
    for i,j in ((6,7),(7,6)):
        cross, = opposite_projectives[i].hom_basis_to(opposite_projectives[j])
        period = cross.kernel()
        require(not period.is_projective and period.nth_syzygy(2).isomorphic_to(period),
                "nonprojective period-two kernel")
        cycles.append(period)
    occurrences = {}
    for i,degree in ((2,2),(4,4),(6,2),(7,2),(8,4),(9,4),(10,4),(11,4),(12,4)):
        syzygy = opposite_injectives[i].nth_syzygy(degree)
        which = [j for j,period in enumerate(cycles) if period.is_direct_summand_of(syzygy)]
        require(which,"periodic direct summand of an injective syzygy")
        occurrences[str(i)]=[degree,which]
    return {"conventional_projective_fibres":projectives,"conventional_injective_fibres":injectives,
            "opposite_period_vectors":[p.dimension_vector for p in cycles],
            "opposite_summands_by_index":occurrences}


def remove_paired_attachments(raw):
    vertices = raw.quiver.vertices
    arrows = raw.quiver.arrows
    result = {}
    for tags,targets,dimension in (("S0",[3],118),("P2",[2],117),("P2_S0",[2,3],113)):
        retained = [(u,v,a) for u,v,a in arrows
                    if u not in (vertices[6],vertices[7]) or vertices.index(v) not in targets]
        names = {a for _,_,a in retained}
        path = qpa.PathAlgebra(qpa.Field.rational(),qpa.Quiver(vertices,retained))
        relations = []
        for definition in raw.relations:
            reduced = path.zero()
            for word,coefficient in definition.terms:
                source = [str(a) for a in word.walk]
                if all(a in names for a in source):
                    term = path.generator(source[0])
                    for a in source[1:]:
                        term *= path.generator(a)
                    reduced += term.scale_left(coefficient)
            if not reduced.is_zero:
                relations.append(reduced)
        algebra = path.quotient(relations)
        require(int(algebra.dimension())==dimension,"attachment quotient dimension")
        projectives = algebra.indecomposable_projectives()
        periodic = []
        for i,j in ((6,7),(7,6)):
            cross, = projectives[i].hom_basis_to(projectives[j])
            kernel = cross.kernel()
            require(not kernel.is_projective and kernel.nth_syzygy(2).isomorphic_to(kernel),
                    "period in the attachment quotient")
            periodic.append(kernel)
        witnesses = []
        injectives = algebra.indecomposable_injectives()
        for i in (6,7):
            syzygy = injectives[i].nth_syzygy(1)
            direct = [j for j,t in enumerate(periodic) if t.is_direct_summand_of(syzygy)]
            require(direct,"attachment quotient injective witness")
            witnesses.append(direct)
        result[tags]={"dimension":dimension,"periods_in_first_syzygies":witnesses}
    return result


def calculate(source_input):
    algebra,modules = generator()
    bases = [[u.hom_basis_with_coefficients_to(v) for v in modules] for u in modules]
    identity, = bases[8][8].basis
    outgoing, = bases[8][6].basis
    incoming, = bases[11][8].basis
    x_point = algebra.module_from_integer_matrices([1,1,0],[("x0",[[1]])])
    inclusion, = x_point.hom_basis_to(modules[7])
    extras = []
    for index in (0,4):
        initial, = modules[index].hom_basis_to(x_point)
        extras.append((index,7,initial.compose(inclusion)))
    source,receiver = [(8,6,outgoing)],[(11,8,incoming)]
    cases = {"identity": ([(8,8,identity)],107), "outgoing":(source,133),
             "incoming":(receiver,129), "both":(source+receiver,118),
             "balanced_only_projective":(source+extras[:1],129),
             "balanced_only_simple":(source+extras[1:],128),
             "balanced":(source+extras,126)}
    order = ["P0","P1","P2","S0","S1","S2",*NAMES,"I1@1"]
    colours = [0,1,2,0,1,2,0,0,0,0,0,0,1]
    result = {}
    for name,(generators,dimension) in cases.items():
        matrix = quotient_cartan(bases,generators)
        require(int(sum(matrix))==dimension,"trace quotient dimension")
        require(matrix[6,:]==matrix[7,:],"source-cycle rows")
        pairings = list(matrix[:,7]-matrix[:,6])
        record = {"dimension":dimension, "rank":matrix.rank(),
                  "source_column_difference":[int(p) for p in pairings]}
        if name=="balanced":
            require(not any(pairings),"balanced source columns")
            # Two identical rows and columns carry a common zero summand.
            keep = [i for i in range(len(modules)) if i!=7]
            z = sp.symbols("z")
            size = len(keep)
            # This is the path-length grading after diagonal deshifting, with z=x^3.
            reduced = sp.Matrix(size,size,lambda i,j: matrix[keep[i],keep[j]]
                                * z**int(colours[keep[i]]<colours[keep[j]]))
            require(reduced.det(method="domain-ge")==1,"graded reduced determinant")
            record["graded_reduced_determinant"]=1
            record["hom_matrix"]=[[int(c) for c in row] for row in matrix.tolist()]
        else:
            require(any(pairings),"source-column obstruction")
        result[name] = record
    source = source_input
    if source is None:
        source = original_presentation(modules)
    source = {name:source[name] for name in ("vertices","arrows","relations")}
    source = json.loads(json.dumps(source))
    balanced = projected_algebra(source,modules)
    period_data = period_checks(balanced,result["balanced"]["hom_matrix"])
    return {"format_version":2,"field":"Q","presentation_bound":12,"source_presentation":source,
            "balanced_regularity":period_data,"paired_attachments":remove_paired_attachments(balanced),
            "order":order,"colours":colours,
            "points":POINTS,"edge_modules":NAMES,"edge_matrices":matrices(),"cases":result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--verify",type=Path)
    mode.add_argument("--output",type=Path)
    parser.add_argument("--fresh-source",action="store_true",
                        help="derive the 151-dimensional source presentation again during replay")
    parser.add_argument("--source-cache",type=Path,
                        help="reuse a saved source presentation during generation")
    args = parser.parse_args()
    if args.verify:
        saved = json.loads(args.verify.read_text())
        saved.pop("run")
        result = calculate(None if args.fresh_source else saved["source_presentation"])
        if args.fresh_source:
            # Presentation choices may differ between QPA releases.
            saved.pop("source_presentation")
            result.pop("source_presentation")
        require(saved==result,"regenerated result differs")
        print("Verified seven Cartan calculations, restriction to the cycle, and periodic summands.")
        return
    cached = None if args.source_cache is None else json.loads(args.source_cache.read_text())
    if cached and "source_presentation" in cached:
        cached = cached["source_presentation"]
    result = calculate(cached)
    result["run"]={"date_utc":datetime.now(timezone.utc).isoformat(timespec="seconds"),
                   "qpa_rust":version("qpa-rust"),"sympy":version("sympy"),
                   "python":platform.python_version(),"os":platform.system(),
                   "architecture":platform.machine(),"agent":"Codex /root/finite_side"}
    args.output.write_text(json.dumps(result,separators=(",",":"))+"\n")


if __name__=="__main__":
    main()
