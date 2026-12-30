"""Verify the graded obstruction and the two regular tests for the mixed 528-dimensional algebra."""
import argparse
import json
import platform
from importlib.metadata import version
from pathlib import Path

import qpa
import sympy as sp


SEED = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")
def require(condition, message):
    if not condition:
        raise ValueError(message)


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
    return [*old.indecomposable_projectives(),*extra],inclusion,old


def coordinates(space, morphisms):
    rows = [[sp.Rational(str(c)) for c in space.coefficients(g)] for g in morphisms]
    return sp.Matrix(rows) if rows else sp.zeros(0,space.dimension)


def component_degrees(algebra, module, vertex):
    # Start with the standard trivial path in the projective and follow the arrow matrices.
    vertex_at = {v:i for i,v in enumerate(algebra.quiver.vertices)}
    directions = [(vertex_at[a],vertex_at[b],int(name.startswith(("u","v"))))
                  for a,b,name in algebra.quiver.arrows]
    grades = [[None]*dim for dim in module.dimension_vector]
    grades[vertex][0] = 0
    pending = [(vertex,0)]
    while pending:
        source, basis = pending.pop()
        for (first,last,weight),matrix in zip(directions,module.arrow_matrices,strict=True):
            if first!=source or not grades[last]:
                continue
            degree=grades[first][basis]+weight
            for i,coefficient in enumerate(matrix[basis]):
                if str(coefficient)=="0":
                    continue
                if grades[last][i] is None:
                    grades[last][i]=degree
                    pending.append((last,i))
                require(grades[last][i]==degree,"homogeneous projective basis")
    require(all(d in (0,1) for row in grades for d in row),"covered projective")
    return grades


def morphism_degree(morphism, source, target):
    degrees=set()
    for i,matrix in enumerate(morphism.vertex_matrices):
        if not source[i] or not target[i]:
            continue
        for j,row in enumerate(matrix):
            for k,coefficient in enumerate(row):
                if str(coefficient)!="0":
                    degrees.add(target[i][k]-source[i][j])
    require(len(degrees)==1,"homogeneous basis morphism")
    return degrees.pop()


def morphism_basis(space, maps):
    if not maps:
        return []
    indices=coordinates(space,maps).T.rref()[1]
    return [maps[i] for i in indices]


def get_data(manifest):
    objects,inclusion,algebra=modules(manifest)
    grades=[component_degrees(algebra,p,i) for i,p in enumerate(objects[:5])]
    grades.append([[],[],[],[],[0]])
    kernel_grades=[]
    for i,matrix in enumerate(inclusion.vertex_matrices):
        component=[]
        for j in range(objects[6].dimension_vector[i]):
            degree={grades[3][i][k] for k,c in enumerate(matrix[j]) if str(c)!="0"}
            require(len(degree)==1,"homogeneous kernel basis")
            component.append(degree.pop())
        kernel_grades.append(component)
    grades.append(kernel_grades)
    hom=[[a.hom_basis_with_coefficients_to(b) for b in objects] for a in objects]
    degree_matrices=[sp.zeros(7),sp.zeros(7)]
    for i,row in enumerate(hom):
        for j,space in enumerate(row):
            for g in space.basis:
                degree=morphism_degree(g,grades[i],grades[j])
                require(degree in (0,1),"unsupported degree")
                degree_matrices[degree][i,j]+=1
    return hom,grades,degree_matrices,inclusion,algebra


def trial(hom, grades, ambient):
    full_row=[*[(j,n) for j in range(3) for n in range(hom[5][j].dimension)],
              *[(3,n) for n in range(7)]]
    inputs=[full_row,[(0,0),(0,1),(0,2)],
            [(1,0),(1,1),(1,2),(0,3),(0,7)],
            [*[(2,j) for j in range(7)],(1,7),(1,8),(1,9)]]
    buckets=[]
    for indices in inputs:
        bucket=[]
        for j in range(7):
            composites=[hom[5][i].basis[n].compose(g)
                        for i,n in indices for g in hom[i][j].basis]
            bucket.append(morphism_basis(hom[5][j],composites))
        require(not bucket[5] and not bucket[6],"old returns to the new labels vanish")
        buckets.append(bucket)
    q=hom[6][5].basis
    require(len(q)==4,"four simple quotients")
    require(all(g.compose(t).is_zero for g in hom[5][6].basis for t in q),
            "composites S to K to S")
    from_k=[[q[i].compose(g) for i,bucket in enumerate(buckets) for g in bucket[j]] for j in range(7)]
    from_k[6]=[q[0].compose(g) for g in hom[5][6].basis[:2]]
    row_s=[len(x) for x in buckets[0]]
    row_k=[coordinates(hom[6][j],maps).rank() for j,maps in enumerate(from_k)]
    require(row_k[6]==2,"two independent radical endomorphisms")
    for j,maps in enumerate(from_k):
        require(all(morphism_degree(g,grades[6],grades[j])==1 for g in maps),"trial radical grading")
    char0=ambient[0][:5,:].col_join(sp.Matrix([[0,0,0,0,0,1,0],[0,0,0,0,0,0,1]]))
    char1=ambient[1][:5,:].col_join(sp.Matrix([row_s,row_k]))
    z=sp.symbols("z")
    char=char0+z*char1
    ordinary=char.subs(z,1)
    polynomial=sp.Poly(char.det(method="domain-ge"),z)
    require(ordinary.det()==1,"ungraded determinant")
    require(list((ordinary.inv()*ordinary.T)[5,:5])==[1,4,6,4,1],"ungraded interval row")
    return {"input_S_return_basis_indices":[[list(x) for x in group] for group in inputs],"K_loops":[[0,0],[0,1]],
            "generator_profiles":[[len(a) for a in t[:5]] for t in buckets],
            "cartan":integer_rows(ordinary),"dimension":int(sum(ordinary)),
            "determinant":int(ordinary.det()),"graded_determinant_ascending":
                [int(polynomial.nth(i)) for i in range(polynomial.degree()+1)]}


def mixed_trial(hom, grades, inclusion, inputs, reference):
    qs=hom[6][5].basis
    selected=(1,0,2)
    n=hom[6][0].basis[32]
    m=qs[1].compose(hom[5][0].basis[2])
    require(morphism_degree(n,grades[6],grades[0])==0,"degree-zero component")
    require(morphism_degree(m,grades[6],grades[0])==1,"degree-one component")
    combined=m.add(n)
    others=[(j,qs[i].compose(hom[5][j].basis[a])) for i,group in enumerate(inputs)
            for j,a in group if (i,j,a)!=selected]
    # Hom spaces in the old columns are closed under all old postcomposition.
    generators=[*others,(0,combined)]
    closure=[[g.compose(h) for j,g in generators for h in hom[j][y].basis] for y in range(7)]
    loops=[qs[0].compose(t) for t in hom[5][6].basis[:2]]
    require(not any(not g.is_zero for g in closure[5]+closure[6]),
            "old composites into either new label")
    require(all(a.compose(b).is_zero for a in loops for b in loops),"radical square zero at K")
    closure[6]+=loops
    spaces=[morphism_basis(hom[6][j],a) for j,a in enumerate(closure)]
    # These checks also verify closure under multiplication by the new endomorphisms.
    for j in range(5):
        extra=[l.compose(g) for l in loops for g in spaces[j]]
        require(coordinates(hom[6][j],spaces[j]+extra).rank()==len(spaces[j]),
                "old returns after new endomorphisms")
    dimensions=[len(space)+int(j==6) for j,space in enumerate(spaces)]
    require(dimensions==reference["cartan"][6],"unchanged ordinary K row")
    W=morphism_basis(hom[6][0],[g.compose(t) for j,g in others for t in hom[j][0].basis])
    require(len(W)==26,"unchanged subspace at P0")
    radical_k=[g for g in hom[6][6].basis if morphism_degree(g,grades[6],grades[6])==1]
    radical_old=[g for g in hom[0][0].basis if morphism_degree(g,grades[0],grades[0])==1]
    corrections=[g.compose(n) for g in radical_k]+[n.compose(g) for g in radical_old]
    rank=lambda source: int(coordinates(hom[6][0],source).rank())
    gauge=[rank(W+corrections),rank(W+corrections+[m])]
    require(gauge==[28,29],"mixed component modulo the object units")
    extending=[inclusion.compose(t) for t in hom[3][0].basis]
    extends=[rank(extending+addition) for addition in ([],[n],[m],[combined])]
    require(extends==[30,30,31,31],"extension to P3")
    factor=[q.compose(v) for q in qs for v in hom[5][0].basis]
    factor_ranks=[rank(factor),rank(factor+spaces[0])]
    require(factor_ranks==[32,33],"return maps modulo maps factoring through S")
    return {"removed_generator":{"functional_K_to_S":1,"S_to_P0_basis":2},
            "added_degree_zero_K_to_P0_basis":32,"cartan":reference["cartan"],
            "dimension":reference["dimension"],"determinant":reference["determinant"],
            "unchanged_degree_one_space_P0":26,"object_unit_ranks":gauge,
            "ranks_with_maps_extending_to_P3":extends,"ranks_with_maps_factoring_through_S":factor_ranks}


def first_ext_groups(hom, inclusion, right_algebra):
    # Reversing paths turns a right map P4 -> Pi into its element of the left projective Re4.
    left_algebra = right_algebra.opposite()
    projectives = left_algebra.indecomposable_projectives()
    p4 = projectives[4]
    generator = p4.basis_elements()[sum(p4.dimension_vector[:4])]
    simple_cover = hom[5][5].basis[0].source.projective_cover()
    generators = []
    for morphism in hom[5][3].basis[:7]:
        result = p4.zero_element()
        polynomial = simple_cover.compose(morphism).projective_matrix()[0][0]
        for path, coefficient in polynomial.terms:
            names = [arrow.name.removesuffix("_op") for arrow in reversed(path.walk_or_vertex())]
            result = result.add(generator.act_by(left_algebra.path(left_algebra.quiver.path(names))).scale_left(coefficient))
        generators.append(result)
    row = p4.subrepresentation(generators)
    require(row.dimension_vector == [8,20,20,7,0] and row.top().dimension_vector == [0,0,0,7,0],
            "seven generators of the S return row")
    simple = simple_cover.range
    dual_rows = qpa.MatrixModule.direct_sum([simple.dual(), inclusion.source.dual()])
    annihilators = []
    for projective in projectives:
        maps = projective.hom_basis_to(dual_rows)
        annihilator = projective
        if maps:
            annihilator = qpa.ModuleHomomorphism.intersection_list([m.kernel_inclusion() for m in maps]).source
        annihilators.append(annihilator)
    hom_first = [row.hom_dimension_to(t) for t in annihilators]
    require(hom_first == [0,0,0,0,1], "Hom from the first syzygy into old columns")

    # The square-zero ideal in Re3 is generated by the paths with a return arrow.
    # Starting from all pure Gamma paths, append a return, then close as a submodule.
    p3 = projectives[3]
    gen3 = p3.basis_elements()[sum(p3.dimension_vector[:3])]
    returns = []
    for path in left_algebra.canonical_basis():
        for word, coefficient in path.representative.terms:
            arrows = word.walk_or_vertex()
            if any(a.name.startswith(("u","v")) for a in arrows):
                value = gen3.act_by(left_algebra.path(word))
                if not value.is_zero:
                    returns.append(value)
    quotient = p3.subrepresentation_inclusion(returns).cokernel()
    require(quotient.dimension_vector == [10,10,5,1,0], "return-free projective at vertex three")
    evaluation_maps = quotient.hom_basis_to(row)
    require(len(evaluation_maps) == 7, "evaluation basis at three")
    domain = qpa.MatrixModule.direct_sum([quotient] * 7)
    evaluation = domain.zero_map_to(row)
    for projection, morphism in zip(domain.direct_sum_projections(), evaluation_maps, strict=True):
        evaluation = evaluation.add(projection.compose(morphism))
    require(evaluation.is_surjective, "evaluation onto the row")
    lower_kernel = evaluation.kernel()
    upper_kernel = row.projective_cover().kernel()
    extremes = [[kernel.hom_dimension_to(t) for t in projectives[:2]]
                for kernel in (lower_kernel, upper_kernel)]
    require(extremes == [[4,20],[4,20]], "two bounds for Hom of the second syzygy")
    require([p3.hom_dimension_to(t) for t in projectives[:2]] == [0,0],
            "no boundaries from the first old projectives")
    return {"old_row": row.dimension_vector, "annihilator_columns": [a.dimension_vector for a in annihilators],
            "first_syzygy_hom": hom_first, "ext1_old": [0,0,0,0,0],
            "old_kernel": upper_kernel.dimension_vector, "quotient_kernel": lower_kernel.dimension_vector,
            "kernel_hom_bounds": extremes, "ext2_old_0_and_1": [4,20]}


def integer_rows(matrix):
    return [[int(x) for x in row] for row in matrix.tolist()]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--seed",type=Path,default=SEED)
    files=parser.add_mutually_exclusive_group(required=True)
    files.add_argument("--output",type=Path)
    files.add_argument("--verify",type=Path)
    args=parser.parse_args()
    hom,grades,ambient,inclusion,old=get_data(args.seed)
    record={"field":"Q","qpa-rust":version("qpa-rust"),"python":platform.python_version(),
            "sympy":sp.__version__,"order":["P0","P1","P2","P3","P4","S4","K4"],
            "scope":"seven-object return gradings, two 528-dimensional subcategories, and the degree-two Ext obstruction for the fixed simple row",
            "degree_0":integer_rows(ambient[0]),"degree_1":integer_rows(ambient[1]),"other_degrees":[],
            "example":trial(hom,grades,ambient)}
    record["mixed_example"]=mixed_trial(hom,grades,inclusion,record["example"]["input_S_return_basis_indices"],record["example"])
    record["old_ext"]=first_ext_groups(hom,inclusion,old)
    if args.verify:
        stored=json.loads(args.verify.read_text())
        require(all(stored[k]==record[k] for k in ("field","order","degree_0","degree_1","other_degrees","example","mixed_example","old_ext")),"stored calculation")
    else:
        args.output.write_text(json.dumps(record,indent=2)+"\n")
    print("verified both ambient degrees and dimension",record["example"]["dimension"])


if __name__=="__main__":
    main()
