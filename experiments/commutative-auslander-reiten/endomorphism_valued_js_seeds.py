"""Universal JS action identities and a rational End-valued coupled module.

The universal test uses the faithful regular module of
Q[e]<C,J,K>/(all monomials of total degree four). The action identities
have coefficient degree at most three, so this is an exact polynomial
identity certificate, not a sample of parameter triples. Native QPA
also checks a 240-dimensional module and its three explicit extensions.
Nontriviality of those extensions is the separate trace proof in the note.
"""

import argparse
import json
from fractions import Fraction
from importlib.metadata import version
from itertools import product
from pathlib import Path

import qpa


# Slots: a,b,va,wa,za,ta,ub,wb,zb,tb,gamma,delta.
# Entries mean (source slot, target slot, scalar coefficient, coefficient map).
TABLE = {
    "u": [(0,8,-1,"I"), (0,5,-1,"J"), (1,6,1,"I"), (2,11,-1,"J"),
          (4,10,1,"I"), (7,11,"1/2","C"), (7,3,"1/2","eC"), (9,10,1,"I")],
    "v": [(0,2,1,"I"), (1,3,-1,"C"), (1,9,-1,"K"), (4,10,-1,"I"),
          (5,11,1,"I"), (6,10,-1,"K"), (7,11,-1,"C"), (7,3,-1,"eC")],
    "w": [(0,3,1,"I"), (1,7,1,"I"), (3,11,1,"I"), (3,3,1,"e"),
          (6,11,"1/2","C"), (6,3,"1/2","eC"), (7,10,-2,"I"), (7,7,1,"e")],
    "z": [(0,4,1,"I"), (1,8,1,"I"), (2,10,-1,"I"), (4,11,1,"I"), (8,10,-1,"I")],
    "t": [(0,5,1,"I"), (1,9,1,"I"), (2,11,1,"I"), (6,10,1,"I")],
}


def scalar(field, value):
    value = Fraction(value)
    return field.element(value.numerator, value.denominator)


def sparse(matrix):
    return [[[j, str(c)] for j, c in enumerate(row) if not c.is_zero] for row in matrix]


def ring(field, base):
    base_names = ["b", "x", "y", "s"] if base == "B8" else ["b"]
    names = base_names + list(TABLE)
    path = qpa.PathAlgebra(field, qpa.Quiver(["p"], [("p", "p", n) for n in names]))
    variables = [path.generator(n) for n in names]
    b = variables[0]
    if base == "B8":
        b, x, y, s = variables[:4]
        relations = [b*b, s*s, x*y, b*x+(x*s).scale_left(scalar(field,2)),
                     b*y+y*s, b*x+y*y, b*y-x*x]
    else:
        relations = [b**4]
    u, v, w, z, t = variables[len(base_names):]
    relations += [u*u, v*v, w*z, (u*w).scale_left(scalar(field,2))+v*w,
                  u*z+v*z, w*w+(u*t).scale_left(scalar(field,2))-v*t-b*w,
                  z*z+u*t-v*t, w*t, z*t, t*t]
    relations += [variables[j]*variables[i]-variables[i]*variables[j]
                  for i in range(len(names)) for j in range(i+1,len(names))]
    result = path.quotient(relations)
    assert result.dimension() == ("96" if base == "B8" else "48")
    return result, base_names


def coupled_module(R, base_names, W, C, J, K):
    field = R.field
    n = W.dimension
    e = W.homomorphism_to(W, [W.arrow_matrices[0]])
    operators = {"I": W.identity(), "C": C, "J": J, "K": K,
                 "e": e, "eC": e.compose(C)}
    matrices = {key: op.underlying_linear_matrix() for key, op in operators.items()}

    def blocks(terms):
        zero = scalar(field, 0)
        result = [[zero for _ in range(12*n)] for _ in range(12*n)]
        for source, target, coefficient, matrix in terms:
            coefficient = scalar(field, coefficient)
            for i, row in enumerate(matrix):
                for j, value in enumerate(row):
                    if not value.is_zero:
                        result[source*n+i][target*n+j] = (
                            result[source*n+i][target*n+j] + coefficient*value
                        )
        return result

    actions = [(name, blocks([(i,i,1,matrix) for i in range(12)]))
               for name, matrix in zip(base_names, W.arrow_matrices)]
    actions += [(name, blocks([(i,j,c,matrices[op]) for i,j,c,op in terms]))
                for name, terms in TABLE.items()]
    # The checked constructor verifies all ring relations natively.
    return R.module_from_matrices([12*n], actions)


def universal_certificate(field):
    degrees = {"I": 0, "C": 1, "J": 1, "K": 1, "e": 1, "eC": 2}
    product_degrees = {}
    for left, right in product(TABLE, repeat=2):
        product_degrees[left+right] = max([
            degrees[x]+degrees[y]
            for i,j,c,x in TABLE[left] for a,b,d,y in TABLE[right] if j == a
        ], default=0)
    bound = max(max(product_degrees.values()), 1+max(degrees[x] for *_,x in TABLE["w"]))
    assert bound == 3

    names = ["e", "C", "J", "K"]
    path = qpa.PathAlgebra(field, qpa.Quiver(["p"], [("p", "p", n) for n in names]))
    variables = [path.generator(n) for n in names]
    relations = [variables[0]*x-x*variables[0] for x in variables[1:]]
    for word in product(range(4), repeat=4):
        term = path.one()
        for i in word:
            term = term*variables[i]
        relations.append(term)
    S = path.quotient(relations)
    assert S.dimension() == "58"
    regular = S.indecomposable_projectives()[0]
    coefficient_path = qpa.PathAlgebra(field, qpa.Quiver(["p"], [("p", "p", "b")]))
    b = coefficient_path.generator("b")
    D = coefficient_path.quotient([b**4])
    W = D.module_from_matrices([58], [("b", regular.arrow_matrices[0])])
    parameters = [W.homomorphism_to(W, [matrix]) for matrix in regular.arrow_matrices[1:]]
    R, base_names = ring(field, "D4")
    M = coupled_module(R, base_names, W, *parameters)
    assert M.dimension == 696
    return {
        "truncation_degree": 4, "central_coefficient": "e",
        "free_noncommuting_parameters": ["C", "J", "K"],
        "coefficient_algebra_dimension": 58, "coefficient_Hilbert_function": [1,4,13,40],
        "pair_product_degree_bounds": product_degrees,
        "identity_degree_bound": bound, "acting_ring_dimension": 48,
        "checked_module_dimension": M.dimension,
        "all_presentation_relations_checked": True,
    }


def rational_input(field):
    names = ["b", "x", "y", "s"]
    path = qpa.PathAlgebra(field, qpa.Quiver(["p"], [("p", "p", n) for n in names]))
    b,x,y,s = variables = [path.generator(n) for n in names]
    relations = [b*b,s*s,x*y,b*x+(x*s).scale_left(scalar(field,2)),b*y+y*s,b*x+y*y,b*y-x*x]
    relations += [variables[j]*variables[i]-variables[i]*variables[j]
                  for i in range(4) for j in range(i+1,4)]
    B = path.quotient(relations)
    b,x,y,s = [B.generator(n) for n in names]
    a = Fraction(1,6859)
    presentation = [
        [b,-x,y.scale_left(scalar(field,a))],
        [-y.scale_left(scalar(field,2)),b+s.scale_left(scalar(field,3)),x],
        [-x.scale_left(scalar(field,Fraction(12,7))),y,b+s.scale_left(scalar(field,5))],
        [b*x,B.zero(),B.zero()],
    ]
    regular = B.indecomposable_projectives()[0]
    generator = regular.minimal_generating_set()[0]
    free = qpa.MatrixModule.direct_sum([regular]*4)
    generators = [inc.image(generator) for inc in free.direct_sum_inclusions()]
    images = []
    for column in range(3):
        image = free.zero_element()
        for row in range(4):
            image = image + generators[row].act_by(presentation[row][column])
        images.append(image)
    projection = free.subrepresentation_inclusion(images).cokernel_projection()
    N = projection.range
    generators = [projection.image(g) for g in generators]
    assert N.dimension == 20 and N.top().dimension == 4
    E = N.endomorphism_algebra()
    linear = qpa.PathAlgebra(field, qpa.Quiver(["p"], []))
    source = linear.module_from_matrices([60], [])
    target = linear.module_from_matrices([80], [])
    homs = [N.homomorphism_to(N, [matrix]) for matrix in E.basis_matrices]
    evaluate = source.homomorphism_to(target, [[
        [c for g in generators for c in h.image(g).basis_coefficients] for h in homs
    ]])

    def endomorphism(images):
        value = target.element([[c for image in images for c in image.basis_coefficients]])
        preimage = evaluate.preimage_representative(value)
        assert preimage is not None
        return N.homomorphism_to(N, [E.matrix_from_coefficients(preimage.basis_coefficients)])

    zero = N.zero_element()
    g1 = endomorphism([zero,zero,zero,generators[0]])
    g2 = endomorphism([zero,zero,zero,generators[1]])
    f = generators[3]
    H = endomorphism([
        f.act_by(b.scale_left(scalar(field,-6))),
        f.act_by(x.scale_left(scalar(field,2*(a+4)))),
        f.act_by(y.scale_left(scalar(field,2-a))), zero,
    ])
    return N, [N.identity()+g1, H, g2]


def explicit_certificate(field):
    N, parameters = rational_input(field)
    C,J,K = parameters
    commutator_rank = (C.compose(J)+J.compose(C).scale(scalar(field,-1))).image_module().dimension
    assert commutator_rank == 7
    R, base_names = ring(field, "B8")
    M = coupled_module(R, base_names, N, *parameters)
    assert M.dimension == 240
    doubled = qpa.MatrixModule.direct_sum([N,N])
    inclusions = doubled.direct_sum_inclusions()
    projections = doubled.direct_sum_projections()

    def diagonal(T):
        return (projections[0].compose(T).compose(inclusions[0])
                + projections[1].compose(T).compose(inclusions[1]))

    epsilon = projections[0].compose(inclusions[1])
    lifted_parameters = [diagonal(T) for T in parameters]
    extensions = []
    for direction, name in enumerate(["C","J","K"]):
        changed = list(lifted_parameters)
        changed[direction] = changed[direction]+epsilon
        middle = coupled_module(R, base_names, doubled, *changed)
        injection = [[scalar(field,0) for _ in range(480)] for _ in range(240)]
        surjection = [[scalar(field,0) for _ in range(240)] for _ in range(480)]
        for block in range(12):
            for i in range(20):
                injection[block*20+i][block*40+20+i] = scalar(field,1)
                surjection[block*40+i][block*20+i] = scalar(field,1)
        inc = M.homomorphism_to(middle, [injection])
        sur = middle.homomorphism_to(M, [surjection])
        assert inc.is_injective and sur.is_surjective
        assert inc.compose(sur).image_module().dimension == 0
        assert sur.kernel().dimension == 240
        extensions.append({"translated_parameter": name, "middle_dimension": middle.dimension,
                           "injection_rank": 240, "surjection_rank": 240,
                           "kernel_dimension": 240, "composite_rank": 0})
    return {
        "coefficient_parameter": "1/6859", "coefficient_dimension": 20,
        "coefficient_top_dimension": 4, "acting_ring_dimension": 96,
        "module_dimension": 240, "coefficient_copy_count": 12,
        "parameter_order": ["C","J","K"], "C_J_commutator_rank": commutator_rank,
        "coefficient_action_matrices": [sparse(matrix) for matrix in N.arrow_matrices],
        "parameter_matrices": [sparse(T.underlying_linear_matrix()) for T in parameters],
        "extensions": extensions,
        "nontriviality_source": "graded presentation comparison and trace, proved in the note",
    }


def calculate():
    field = qpa.Field.rational()
    return {"schema": "endomorphism-valued-js-seeds-v1", "engine": version("qpa-rust"),
            "field": "Q", "action_table": TABLE,
            "universal": universal_certificate(field), "rational_example": explicit_certificate(field)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--generate", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = calculate()
    # Normalize tuples to the JSON representation before reconstruction comparison.
    result = json.loads(json.dumps(result))
    if args.generate:
        args.generate.parent.mkdir(parents=True, exist_ok=True)
        args.generate.write_text(json.dumps(result, indent=2)+"\n")
        print(f"Wrote {args.generate}")
    else:
        expected = json.loads(args.verify.read_text())
        expected.pop("engine",None)
        result.pop("engine",None)
        assert result == expected, "Reconstructed mathematical data differ"
        print(f"Verified {args.verify}")


if __name__ == "__main__":
    main()
