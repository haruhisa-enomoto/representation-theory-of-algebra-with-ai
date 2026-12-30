"""Verify the rational presentations and marked corners of the four-block ARC algebras."""

import argparse
from collections import defaultdict
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa
from sympy import Rational, SparseMatrix, eye, kronecker_product


def path_word(path):
    return tuple(step.name for step in path.walk_or_vertex())


def coordinates(element):
    return {
        path_word(path): Rational(int(c.numerator), int(c.denominator))
        for path, c in element.representative.terms
    }


def matrix(columns, output_basis):
    rows = {key: i for i, key in enumerate(output_basis)}
    entries = {(rows[key], j): x for j, col in enumerate(columns)
               for key, x in col.items() if x}
    return SparseMatrix(len(rows), len(columns), entries)


def rank_over_qpa(field, matrix_value):
    # Each connected row/column block of the sparse rational matrix is
    # independent. QPA computes the rank of its map of vector spaces.
    blocks = defaultdict(set)
    entries = matrix_value.todok()
    for i, j in entries:
        blocks[i].add(~j)
        blocks[~j].add(i)
    spaces = qpa.PathAlgebra(field, qpa.Quiver(["v"], []))
    unseen = set(blocks)
    rank = 0
    while unseen:
        root = unseen.pop()
        component = {root}
        pending = [root]
        while pending:
            new = blocks[pending.pop()] & unseen
            unseen.difference_update(new)
            component.update(new)
            pending.extend(new)
        rows = sorted(i for i in component if i >= 0)
        cols = sorted(~j for j in component if j < 0)
        source = spaces.module_from_matrices([len(cols)], [])
        target = spaces.module_from_matrices([len(rows)], [])
        # QPA acts on row vectors, while the certificate uses columns.
        values = []
        for j in cols:
            column = [matrix_value[i, j] for i in rows]
            values.append([field.element(int(x.p), int(x.q)) for x in column])
        rank += source.homomorphism_to(target, [values]).image_module().dimension
    return rank


def encode(matrix_value):
    return {"shape": list(matrix_value.shape), "entries": [
        [i, j, str(x)] for (i, j), x in sorted(matrix_value.todok().items())
    ]}


def certificate(reduce_balancings=False, marked_corner=False, syzygy_trace=False):
    marked_corner = marked_corner or syzygy_trace
    reduce_balancings = reduce_balancings or marked_corner
    k = qpa.Field.rational()
    p = qpa.PathAlgebra(k, qpa.Quiver(
        ["e", "f"], [("e", "e", "x"), ("e", "f", "u"), ("f", "e", "t")]))
    x, u, t = (p.generator(a) for a in ("x", "u", "t"))
    C = p.quotient([x*x, u*t*u - (x*u).scale_left(k.element(3)),
                    t*u*t - (t*x).scale_left(k.element(6))])
    x, u, t = (C.generator(a) for a in ("x", "u", "t"))
    y = u*t - x.scale_left(k.element(2))
    basis = C.canonical_basis()
    word = [path_word(v.representative.terms[0][0]) for v in basis]
    left = [v.representative.terms[0][0].source for v in basis]
    right = [v.representative.terms[0][0].target for v in basis]
    ce = [i for i in range(len(basis)) if right[i] == "e"]
    ec = [i for i in range(len(basis)) if left[i] == "e"]
    fc = [i for i in range(len(basis)) if left[i] == "f"]
    pc = [(i, j) for i in ce for j in ec]
    pf = [(i, j) for i in fc for j in fc]
    lf = [(i, j) for i in ce for j in fc]
    assert (len(basis), len(ce), len(ec), len(fc)) == (10, 6, 6, 4)
    top = ("x", "u", "t")
    jw = ("t", "x")

    def tau(v):
        return 2 * coordinates(v).get(top, 0)

    def jstar(v):
        return coordinates(v).get(jw, 0)

    assert tau(u*t*x) == 1
    assert all(tau(u*v) == jstar(v) for v in basis)
    pi = matrix([{c: tau(basis[j]*v*basis[i]) for c, v in enumerate(basis)}
                 for i, j in pc], range(10))
    relations = []
    for h, mu in [(x, x.scale_left(k.element(1, 2))),
                  (y, y.scale_left(k.element(2)))]:
        assert all(tau(v*h) == tau(mu*v) for v in basis)
        for i, j in pc:
            col = defaultdict(int)
            for key, val in coordinates(basis[i]*h).items():
                col[word.index(key), j] += val
            for key, val in coordinates(mu*basis[j]).items():
                col[i, word.index(key)] -= val
            relations.append(col)
    rho = matrix(relations, pc)
    if reduce_balancings:
        # Each balancing image has a right-module basis indexed by three
        # free generators of Ce over the corresponding dual numbers.
        chosen = []
        for offset, generators in [(0, {("e",), ("t",), ("u", "t")}),
                                   (36, {("e",), ("t",), ("x",)})]:
            indices = [offset + n for n, (i, _) in enumerate(pc)
                       if word[i] in generators]
            assert len(indices) == 18
            assert rank_over_qpa(k, rho[:, offset:offset + 36]) == 18
            assert rank_over_qpa(k, rho[:, indices]) == 18
            chosen.extend(indices)
        rho = rho[:, chosen]
    mul = matrix([{l: coordinates(basis[j]*v).get(word[i], 0)
                   for l, v in enumerate(basis)} for i, j in pf], range(10))
    # Images of a (tensor) b in Ce (tensor) fC under the three
    # single-factor maps used to lift the cover of D(pB) (tensor) pB.
    ell = matrix([{(t0, j): jstar(basis[t0]*basis[i]) for t0 in fc}
                  for i, j in lf], pf)
    lift = matrix([{(i, word.index(w)): c
                    for w, c in coordinates(u*basis[j]).items()} for i, j in lf], pc)
    last = mul * ell
    assert pi * lift == last

    def norm(sign_twist):
        cols = []
        for v in basis:
            col = {}
            for j in fc:
                sign = (-1)**sum(a in ("x", "t") for a in word[j]) if sign_twist else 1
                for i in fc:
                    value = coordinates(basis[i]*v).get(word[j], 0)
                    if value:
                        col[i, j] = sign * value
            cols.append(col)
        return matrix(cols, pf)

    z1, z2 = norm(True), norm(False)
    second_mul = mul
    second_t = [(right[i], right[j]) for i, j in pf]
    if syzygy_trace:
        # w = eC / u fC, with basis the images of e and x.  Multiplication
        # by u identifies fC with the complementary four path vectors.
        ew = [word.index(("e",)), word.index(("x",))]
        image_u = matrix([coordinates(u*basis[j]) for j in fc], word)
        assert rank_over_qpa(k, image_u) == 4
        assert all(not image_u[i, j] for i in ew for j in range(4))
        actions = [[coordinates(basis[i]*v) for v in basis] for i in ew]
        wt = [(i, j) for i in range(2) for j in range(2)]
        second_mul = matrix([{n: actions[j][n].get(word[ew[i]], 0)
                              for n in range(10)} for i, j in wt], range(10))
        z2 = matrix([{(i, j): actions[i][n].get(word[ew[j]], 0)
                      for i, j in wt} for n in range(10)], wt)
        second_t = [("e", "e")] * 4

    def kron(a, b):
        return SparseMatrix(kronecker_product(a, b))

    augment = kron(pi, eye(10)).row_join(kron(mul, second_mul))
    first = kron(rho, eye(10)).col_join(SparseMatrix.zeros(mul.cols * second_mul.cols, rho.cols * 10))
    if marked_corner:
        second = (-kron(lift, second_mul)).col_join(kron(ell, eye(second_mul.cols)))
    else:
        second = (-kron(lift, last)).col_join(kron(ell, ell))
    cover = first.row_join(second)
    trace = SparseMatrix.zeros(360, 100).col_join(kron(z1, z2))
    defining = cover.row_join(trace)
    assert augment * defining == SparseMatrix.zeros(100, defining.cols)
    assert z1[pf.index((word.index(("f",)), word.index(("f",)))), word.index(("f",))] == 1
    ranks = {name: rank_over_qpa(k, m) for name, m in
             [("pi", pi), ("rho", rho), ("ell", ell), ("augmentation", augment),
              ("cover", cover), ("defining", defining)]}
    kernel_rank = augment.cols - 100
    assert list(ranks.values()) == [10, 26, 16, 100, kernel_rank, kernel_rank]
    coefficient = defining.cols - ranks["defining"]
    diagonal = [200, 100, 200, 100]
    off_diagonal = [200, 400, 200, coefficient, 200]
    total = sum(diagonal) + sum(off_diagonal)
    if syzygy_trace:
        assert (coefficient, total) == (232, 1832)
    elif marked_corner:
        assert (coefficient, total) == (328, 1928)
    elif reduce_balancings:
        assert (coefficient, total) == (520, 2120)
    else:
        assert (coefficient, total) == (880, 2480)
    record = {
        "field": "Q", "q": 2, "qpa_rust": version("qpa-rust"),
        "python": platform.python_version(), "sympy": version("sympy"),
        "basis_of_C": word, "Ce": ce, "eC": ec, "fC": fc,
        "matrix_convention": "columns, lexicographic tensor bases; zero-based indices",
        "augmentation_P0_to_DB": encode(augment),
        "defining_P1_plus_Btheta_to_P0": encode(defining),
        "h": "project the kernel onto the last 100 domain coordinates",
        "ranks": ranks, "J_dimension": coefficient, "diagonal": diagonal,
        "off_diagonal_in_order_12_13_14_24_34": off_diagonal,
        "algebra_dimension": total,
        "boundary_twists": ["beta tensor identity", "(beta tensor identity) times dual scaling 2"],
        "witness_construction": {
            "marked_vertex_of_B": ["f", "f"], "cone_map_at_vertex_3": [1, 1],
            "projective_cokernel_degrees": [-17, -16],
        },
        "scope": "finite coefficient maps, ranks and algebra dimension",
    }
    if reduce_balancings:
        record["balancing_basis_columns"] = chosen
    if marked_corner:
        # Each basis element has one left and one right endpoint in C.
        # Combining two factors gives a pair of endpoints in B = C ⊗ C.
        corner_p = [(left[i], right[j]) for i, j in pc]
        corner_t = [(right[i], right[j]) for i, j in pf]
        corner_q = [(left[i], right[j]) for i, j in lf]
        corner_c = list(zip(left, right))
        corner_d = list(zip(right, left))
        corner_rel = [corner_p[n % 36] for n in chosen]

        def retained(first_basis, second_basis):
            return [i * len(second_basis) + j
                    for i, (a, b) in enumerate(first_basis)
                    for j, (c, d) in enumerate(second_basis)
                    if (a, c) != ("f", "f") and (b, d) != ("f", "f")]

        source = (retained(corner_rel, corner_d)
                  + [first.cols + n for n in retained(corner_q, second_t)]
                  + [cover.cols + n for n in retained(corner_c, corner_c)])
        target = (retained(corner_p, corner_d)
                  + [360 + n for n in retained(corner_t, second_t)])
        restricted = defining.extract(target, source)
        selected_targets = set(target)
        assert all(i in selected_targets for i, _ in defining[:, source].todok())
        corner_rank = rank_over_qpa(k, restricted)
        corner_j = len(source) - corner_rank
        corner_b = len(retained(corner_c, corner_c))
        corner_r = sum((a, c) != ("f", "f") for a, _ in corner_c for c, _ in corner_c)
        corner_r += sum((a, c) != ("f", "f") for a, _ in corner_d for c, _ in corner_d)
        if syzygy_trace:
            record["second_right_trace_factor"] = "eC/u fC with basis the images of e and x"
        record["corner"] = {
            "deleted": "the f tensor f simple at blocks 2 and 4",
            "selected_domain": source, "selected_codomain": target,
            "kernel_matrix": encode(restricted), "rank": corner_rank,
            "J_dimension": corner_j, "diagonal": [200, corner_b, 200, corner_b],
            "off_diagonal": [corner_r, 400, corner_r, corner_j, corner_r],
            "algebra_dimension": 800 + 2 * corner_b + 3 * corner_r + corner_j,
        }
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true",
                        help="compare the saved mathematical data to a reconstruction")
    parser.add_argument("--reduce-balancings", action="store_true",
                        help="use the two balancing images for the 2120-dimensional algebra")
    parser.add_argument("--marked-corner", action="store_true",
                        help="factor the lift in its second tensor factor and remove the two auxiliary marks")
    parser.add_argument("--syzygy-trace", action="store_true",
                        help="use a two-dimensional trace factor in the marked-corner construction")
    args = parser.parse_args()
    record = certificate(args.reduce_balancings, args.marked_corner, args.syzygy_trace)
    if args.check:
        saved = json.loads(args.output.read_text())
        for key in ("python", "qpa_rust", "sympy"):
            saved.pop(key)
            record.pop(key)
        if saved != json.loads(json.dumps(record)):
            raise ValueError("the saved finite certificate differs from the reconstruction")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(f"Verified the coefficient dimension {record['J_dimension']} "
          f"and algebra dimension {record['algebra_dimension']} over Q.")

    if "corner" in record:
        print("Verified the marked corner dimension", record["corner"]["algebra_dimension"])


if __name__ == "__main__":
    main()
