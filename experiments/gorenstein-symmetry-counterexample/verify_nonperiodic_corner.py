"""Check two rational Morita-context quotients with a four-dimensional Frobenius corner."""
import argparse
import json
import platform
from datetime import datetime, timezone
from fractions import Fraction
from importlib.metadata import version
from itertools import product
from pathlib import Path

import qpa
import sympy as sp


VERTICES = ["P0", "P1", "P2", "S1", "U", "I"]
CARTAN = [
    [1, 0, 1, 0, 4, 0],
    [4, 1, 0, 1, 0, 4],
    [1, 4, 1, 0, 0, 1],
    [0, 0, 0, 1, 0, 0],
    [0, 16, 16, 0, 4, 0],
    [1, 0, 0, 4, 0, 1],
]


def require(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def generator(rank):
    vertices = list("012")
    arrows = [(str(i), str((i+1)%3), a+str(i)) for i in range(3) for a in "xyzt"]
    path = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(vertices, arrows))
    relations = []
    for i in range(3):
        first = [path.generator(a+str(i)) for a in "xyzt"]
        second = [path.generator(a+str((i+1)%3)) for a in "xyzt"]
        for j, k in product(range(4), repeat=2):
            if j == k == 0:
                continue
            value = first[j]*second[k]
            relations.append(value-first[0]*second[0] if j == k else value)
    base = path.quotient(relations)
    require(int(base.dimension()) == 18, "dimension of the three-vertex base")
    x, y = sp.zeros(4), sp.zeros(4)
    x[0,1] = x[2,3] = y[0,2] = y[1,3] = 1
    identity = sp.eye(4)
    diagonal = sp.diag(x, identity+y, 2*identity, 3*identity)
    cycle = sp.kronecker_product(sp.Matrix(4, 4, lambda i,j: int((i+1)%4 == j)), identity)
    last = sp.diag(*(x*y if i < rank else sp.zeros(4) for i in range(4)))
    special = base.module_from_integer_matrices([16,16,0], [
        (a+"0", matrix.tolist()) for a, matrix in zip("xyzt", (sp.eye(16), diagonal, cycle, last), strict=True)])
    adjacent = base.module_from_integer_matrices([0,4,1], [
        (a+"1", [[int(i == j)] for i in range(4)]) for j,a in enumerate("xyzt")])
    return [*base.indecomposable_projectives(), base.simple_modules()[1], special, adjacent]


def quotient(rank):
    modules = generator(rank)
    spaces = [[u.hom_basis_with_coefficients_to(v) for v in modules] for u in modules]
    maps = []
    for morphism in spaces[0][4].basis:
        vector = [int(str(x)) for x in morphism.underlying_linear_matrix()[0][:16]]
        require(vector.count(1) == 1 and sum(abs(x) for x in vector) == 1, "P0 to U basis")
        if vector.index(1)%4:
            maps.append((0, morphism))
    require(len(maps) == 12, "twelve radical top vectors")
    maps.extend((3, g) for g in spaces[3][4].basis)
    require(len(maps) == 28, "sixteen bottom vectors")
    projections, kept = {}, {}
    for i, j in product(range(6), repeat=2):
        space = spaces[i][j]
        rows = set()
        for k, g in maps:
            for u in spaces[i][k].basis:
                ug = u.compose(g)
                for v in spaces[4][j].basis:
                    row = tuple(sp.Rational(str(x)) for x in space.coefficients(ug.compose(v)))
                    if any(row):
                        rows.add(row)
        ideal = sp.Matrix(sorted(rows)) if rows else sp.zeros(0, space.dimension)
        reduced, pivots = ideal.rref()
        free = [l for l in range(space.dimension) if l not in pivots]
        projection = sp.zeros(space.dimension, len(free))
        for h, l in enumerate(free):
            projection[l,h] = 1
        for h, l in enumerate(pivots):
            for t, m in enumerate(free):
                projection[l,t] = -reduced[h,m]
        projections[i,j] = projection
        kept[i,j] = [space.basis[l] for l in free]
    cartan = sp.Matrix(6, 6, lambda i,j: len(kept[i,j]))
    require(cartan.tolist() == CARTAN, "quotient Cartan matrix")
    # The composition P0 -> U -> P2 takes values in a one-dimensional space.
    pairing = []
    for u in kept[0,4]:
        row = []
        for v in kept[4,2]:
            coefficients = sp.Matrix([[sp.Rational(str(x)) for x in spaces[0][2].coefficients(u.compose(v))]])
            row.append((coefficients*projections[0,2])[0])
        pairing.append(row)
    require(sp.Matrix(pairing).rank() == rank, "rank of the surviving multiplication")
    return modules, spaces, kept, projections


def presentation(spaces, kept, projections):
    field = qpa.Field.rational()
    arrows = []
    for (i,j), basis in kept.items():
        for n, morphism in enumerate(basis):
            arrows.append((i,j,morphism,f"g{i}_{j}_{n}"))
    quiver = qpa.Quiver(VERTICES, [(VERTICES[i],VERTICES[j],name) for i,j,_,name in arrows])
    path = qpa.PathAlgebra(field, quiver)
    represented = []
    for i in range(6):
        actions = []
        for j, k, v, name in arrows:
            if not kept[i,j] or not kept[i,k]:
                continue
            matrix = []
            for u in kept[i,j]:
                row = sp.Matrix([[sp.Rational(str(c)) for c in spaces[i][k].coefficients(u.compose(v))]])
                result = list(row*projections[i,k])
                require(all(x.q == 1 for x in result), "integral composition basis")
                matrix.append([int(x) for x in result])
            if any(any(row) for row in matrix):
                actions.append((name, matrix))
        represented.append(path.module_from_integer_matrices(CARTAN[i],actions))
    result = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(represented,10)
    require(not result.relations_may_be_incomplete, "presentation relation bound")
    algebra = result.quotient_algebra.opposite()
    return {"v": algebra.quiver.vertices, "a": algebra.quiver.arrows, "r": [
        [(str(c), [str(a) for a in word.walk]) for word,c in relation.terms] for relation in algebra.relations]}


def check_presentation(packet):
    field = qpa.Field.rational()
    path = qpa.PathAlgebra(field, qpa.Quiver(packet["v"], [tuple(a) for a in packet["a"]]))
    relations = []
    for terms in packet["r"]:
        relation = path.zero()
        for c, word in terms:
            monomial = path.generator(word[0])
            for a in word[1:]:
                monomial *= path.generator(a)
            coeff = Fraction(c)
            scalar = field.element(coeff.numerator)/field.element(coeff.denominator)
            relation += monomial.scale_left(scalar)
        relations.append(relation)
    algebra = path.quotient(relations)
    require(int(algebra.dimension()) == 66, "quiver quotient dimension")
    require([p.dimension_vector for p in algebra.indecomposable_projectives()] == CARTAN, "right projective ordering")
    dual = algebra.indecomposable_injectives()[4]
    kernel = dual.nth_syzygy(1)
    return {"opposite_U_injective": dual.dimension_vector,
            "first_syzygy": kernel.dimension_vector,
            "corner_simple_splits": algebra.simple_modules()[4].is_direct_summand_of(kernel)}


def cartan_test():
    z = sp.symbols("z")
    colors = [0,1,2,1,0,1]
    H = sp.Matrix(6,6,lambda i,j: CARTAN[i][j]*z**int(colors[i] < colors[j]))
    # Each Hom space above is homogeneous in this nonnegative three-cycle grading.
    dual = H.subs(z, 1/z).T
    denominators = sorted({str(sp.cancel(c).as_numer_denom()[1]) for c in H.inv(method="DM")*dual})
    require(H.det(method="domain-ge") == 4 and set(denominators) <= {"1","z"}, "Laurent denominator")
    return {"determinant":4, "denominators":denominators}


def source_manifest():
    return {
        "field": "Q",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "convention": "rows are source Hom spaces, path products left-to-right; right modules and projectives in the natural Hom row algebra",
        "vertices": VERTICES,
        "cartan": CARTAN,
        "graded_cartan": cartan_test(),
        "versions": {"qpa-rust": version("qpa-rust"), "sympy": sp.__version__},
        "python": platform.python_version(),
        "scope": "two rank variants, exact rational multiplication, first opposite injective syzygy and a corner-simple summand test",
        "cases": {},
    }


def check_case(rank, observations):
    require(observations["opposite_U_injective"] == [4,0,0,0,4,0], "corner injective")
    require(observations["first_syzygy"] == [0,16,20,0,16,0], "injective syzygy")
    require(observations["corner_simple_splits"] == (rank == 1), "corner-simple summand")


def main():
    parser = argparse.ArgumentParser()
    files = parser.add_mutually_exclusive_group(required=True)
    files.add_argument("--verify", type=Path, help="recompute and check a recorded manifest")
    files.add_argument("--output", type=Path, help="construct both quotients from scratch and write a new manifest")
    parser.add_argument("--fresh-presentation", action="store_true",
                        help="also reconstruct the bound quivers when verifying a manifest")
    args = parser.parse_args()
    if args.output:
        manifest = source_manifest()
    else:
        manifest = json.loads(args.verify.read_text())
        require(manifest["field"] == "Q" and manifest["vertices"] == VERTICES, "conventions")
        require(manifest["cartan"] == CARTAN, "recorded Cartan")
        require(cartan_test() == manifest["graded_cartan"], "graded Cartan record")
    for rank in (1,4):
        _, spaces, kept, projections = quotient(rank)
        if args.output or args.fresh_presentation:
            rebuilt = presentation(spaces,kept,projections)
            actual = check_presentation(rebuilt)
            check_case(rank, actual)
            if args.output:
                manifest["cases"][str(rank)] = {"bound_quiver": rebuilt, "checks": actual}
            else:
                require(actual == manifest["cases"][str(rank)]["checks"], "fresh presentation calculation")
        if args.verify:
            case = manifest["cases"][str(rank)]
            actual = check_presentation(case["bound_quiver"])
            check_case(rank, actual)
            require(actual == case["checks"], "stored presentation calculation")
        print("rank", rank, actual, flush=True)
    if args.output:
        args.output.write_text(json.dumps(manifest, indent=2) + "\n")
    print("verified", "Q", "qpa-rust", version("qpa-rust"), "SymPy", sp.__version__, "Python", platform.python_version())


if __name__ == "__main__":
    main()
