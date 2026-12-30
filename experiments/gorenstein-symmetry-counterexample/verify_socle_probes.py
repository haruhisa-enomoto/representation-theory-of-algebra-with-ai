"""Check the socle probes and the syzygy cutoff over the rational 336-dimensional algebra."""
import argparse
from datetime import datetime, timezone
from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa
from sympy import Matrix, Rational, factor, symbols

SOURCE = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")


def presentation(data, old_only):
    arrows = [tuple(a) for a in data["arrows"] if not old_only or a[2][0] not in "uv"]
    quiver = qpa.Quiver([str(i) for i in data["vertices"]], arrows)
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = []
    for terms in data["relations"][:45] if old_only else data["relations"]:
        rel = path.zero()
        for weight, word in terms:
            rel += path.element(quiver.path(word)).scale_left(path.field.element(weight))
        relations.append(rel)
    return path.quotient(relations)


def interval(algebra, i):
    return algebra.module_from_matrices(
        [int(v in (i - 1, i)) for v in range(5)], [(f"s{i - 1}", [[1]])]
    )


def syzygy_map(f):
    a, b = f.source.projective_cover(), f.range.projective_cover()
    lift = b.lift_from_projective(a.compose(f))
    return a.morphism_on_kernel(b, lift, f)


def factor_certificate(ring, pi):
    f = syzygy_map(syzygy_map(pi))
    p = ring.indecomposable_projectives()[2]
    a, b = f.source.hom_basis_to(p), p.hom_basis_to(f.range)
    assert (len(a), len(b)) == (40, 110)
    # Indices are zero-based, and the last two entries are numerator and denominator.
    terms = [(1, 104, -4, 1), (6, 104, 1, 1), (6, 107, 1, 1), (7, 102, -2, 1),
             (12, 103, 1, 1), (12, 106, 1, 1), (20, 103, -1, 1), (26, 101, 1, 2),
             (27, 104, -1, 1), (27, 107, 1, 1), (33, 103, -1, 1), (33, 106, 1, 1)]
    z = f.source.zero_map_to(f.range)
    for i, j, num, den in terms:
        z = z.add(a[i].compose(b[j]).scale(ring.field.element(num) / ring.field.element(den)))
    assert z.add(f.negate()).is_zero
    return {"source": f.source.dimension_vector, "target": f.range.dimension_vector,
            "projective_vertex": 2, "copies": len({j for _, j, _, _ in terms}),
            "terms": [list(t) for t in terms]}


def induced_lowering(ring, m):
    """Induce the Γ-presentation with differential sI−Σ x ρ_m(x)."""
    p4 = ring.indecomposable_projectives()[4]
    free = p4.direct_sum([p4] * (m + 1))
    gens = free.minimal_generating_set()
    arrows = {x: ring.path(ring.quiver.path([x + "3"])) for x in "EFHts"}
    relations = []
    for j in range(m + 1):
        z = gens[j].act_by(arrows["s"])
        for x, k, c in (("E", j - 1, -j), ("F", j + 1, j - m),
                        ("H", j, 2 * j - m), ("t", j, m)):
            if c:
                z = z.add(gens[k].act_by(arrows[x]).scale_left(ring.field.element(c)))
        relations.append(z)
    mod = free.subrepresentation_inclusion(relations).cokernel()
    assert mod.dimension_vector == [(2 * m + 1) * n for n in (1, 4, 6, 4, 1)]
    return mod


def matrix(a):
    return Matrix([[str(v) for v in row] for row in a])


def probe_ranks(ring, ideal):
    maps, records = [], []
    for m in (1, 2):
        z = induced_lowering(ring, m)
        maps.extend(ideal.compose(h) for h in ideal.range.hom_basis_to(z))
        ranks = [Matrix.hstack(*(matrix(h.vertex_matrices[v]) for h in maps)).rank()
                 for v in range(5)]
        records.append({"through_m": m, "induced": z.dimension_vector, "ranks": ranks})
    assert [row["ranks"] for row in records] == [[2, 8, 12, 8, 2], [8, 20, 20, 10, 2]]
    return records


def transport(x, ring):
    """Transport a Γ path polynomial to R before forming the induced map."""
    path = ring.original_path_algebra
    out = path.zero()
    for word, coefficient in x.terms:
        letters = word.walk_or_vertex()
        term = path.generator(letters[0].name)
        for letter in letters[1:]:
            term *= path.generator(letter.name)
        out += term.scale_left(coefficient)
    return ring.element(out)


def induced_map(ring, f):
    return ring.homomorphism_of_projectives_from_matrix(
        [[transport(v, ring) for v in row] for row in f.projective_matrix()],
        f.source.projective_description(), f.range.projective_description()
    )


def ideal_part(ring, p):
    """Include JP by generating it from the images of all native return arrows."""
    gens = []
    dims, basis = p.dimension_vector, p.basis_elements()
    for s, _, name in ring.quiver.arrows:
        if name[0] in "uv":
            v = int(s)
            arrow = ring.path(ring.quiver.path([name]))
            for b in basis[sum(dims[:v]):sum(dims[:v + 1])]:
                z = b.act_by(arrow)
                if not z.is_zero:
                    gens.append(z)
    return p.subrepresentation_inclusion(gens)


def through(morphism, along, inclusion):
    """Factor through the indicated mono or epi, then check all arrow squares in QPA."""
    source = morphism.source if inclusion else along.range
    target = along.source if inclusion else morphism.range
    output = []
    for v, (a, b) in enumerate(zip(source.dimension_vector, target.dimension_vector, strict=True)):
        if not a or not b:
            output.append([[0] * max(b, 1) for _ in range(max(a, 1))])
            continue
        x, y = matrix(along.vertex_matrices[v]), matrix(morphism.vertex_matrices[v])
        if inclusion:
            piv = list(x.rref()[1])
            c = y[:, piv] * x[:, piv].inv()
            assert c * x == y
        else:
            piv = list(x.T.rref()[1])
            c = x[piv, :].inv() * y[piv, :]
            assert x * c == y
        output.append([[Fraction(str(t)) for t in row] for row in c.tolist()])
    return source.homomorphism_to(target, output)


def first_return(ring, gamma):
    t = interval(gamma, 4)
    inc = t.projective_cover().kernel_inclusion()
    cover = inc.source.projective_cover()
    inc2 = cover.kernel_inclusion()
    f1 = induced_map(ring, cover.compose(inc))
    f2 = induced_map(ring, inc2.source.projective_cover().compose(inc2))
    k0, k1, k2 = (ideal_part(ring, p) for p in (f1.range, f1.source, f2.source))
    d1 = through(k1.compose(f1), k0, True)
    d2 = through(k2.compose(f2), k1, True)
    assert d1.is_surjective and d2.compose(d1).is_zero
    e = through(d1, d2.cokernel_projection(), False)
    lifts = e.range.hom_basis_to(e.source)
    assert any(h.compose(e).is_isomorphism for h in lifts)
    k = e.kernel()
    assert k.dimension_vector == [2, 10, 20, 18, 6]
    return {"extension_middle": e.source.dimension_vector, "kernel": k.dimension_vector,
            "surjection_target": e.range.dimension_vector, "hom_to_middle": len(lifts),
            "split": True, "ordinary_J_tensor_T4_zero": True}


def induced_extension_map(morphism, syzygy, target):
    domain = morphism.range.ext1(target)
    codomain = morphism.source.ext1(target)
    rank = 0
    if domain.dimension and codomain.dimension:
        rows = [[str(c) for c in codomain.coefficients(syzygy.compose(h))] for h in domain.basis]
        rank = Matrix(rows).rank()
    return {"domain": domain.dimension, "codomain": codomain.dimension, "rank": rank}


def interval_extension_tests(ring, gamma, pi):
    old = [interval(gamma, i) for i in range(1, 5)]
    intervals = [interval(ring, i) for i in range(1, 5)]
    first = syzygy_map(pi)
    second = syzygy_map(first)
    records = []
    for quotient, left in enumerate(intervals, start=1):
        for submodule, right in enumerate(intervals, start=1):
            extensions = left.ext1(right)
            old_dimension = old[quotient - 1].ext1_dimension(old[submodule - 1])
            return_dimension = extensions.dimension - old_dimension
            record = {"quotient_index": quotient, "submodule_index": submodule,
                      "old_extension_dimension": old_dimension, "return_extension_dimension": return_dimension}
            if return_dimension:
                assert old_dimension == 0 and return_dimension == 2
                inclusion, _ = extensions.syzygy_inclusion.push_out_with(extensions.basis[0])
                middle = inclusion.range
                record["middle"] = middle.dimension_vector
                record["degree_1"] = induced_extension_map(pi, first, middle)
                record["degree_2"] = induced_extension_map(first, second, middle)
                assert record["degree_1"]["rank"] == record["degree_2"]["rank"] == 0
            records.append(record)
    pairs = {(x["quotient_index"], x["submodule_index"]) for x in records if x["return_extension_dimension"]}
    assert pairs == {(1, 2), (1, 3), (2, 3), (2, 4), (3, 4)}
    return records


def endomorphism_trace(module):
    basis = module.hom_basis_to(module)
    matrices = [matrix(h.endomorphism_matrix()).todok() for h in basis]
    def pairing(i, j):
        return sum(x * matrices[j].get((b, a), 0) for (a, b), x in matrices[i].items())
    return [len(basis), int(Matrix(len(basis), len(basis), pairing).rank())]


def composition_rank(source, projection):
    space = source.hom_basis_with_coefficients_to(projection.range)
    if not space.dimension:
        return [0, 0]
    rows = [[str(c) for c in space.coefficients(h.compose(projection))]
            for h in source.hom_basis_to(projection.source)]
    return [space.dimension, int(Matrix(rows).rank())]


def terminal_family(ring, six, pi, comparison, ws, simple, u, cartan):
    t4 = pi.range
    t3 = interval(ring, 3)
    extensions = t4.ext1(six)
    assert comparison == Matrix.zeros(4, 2).col_join(Matrix.eye(2))

    def coordinates(space, morphism):
        return [Rational(str(x)) for x in space.coefficients(morphism)]

    inclusion = t4.hom_basis_to(six)[0]
    kernel = Matrix([coordinates(extensions, h.compose(inclusion)) for h in t4.ext1(t4).basis])
    assert kernel.rank() == 4 and (kernel * comparison).is_zero_matrix
    projections = six.hom_basis_to(t3)
    target = t4.ext1(t3)
    projected = Matrix([[c for h in projections for c in coordinates(target, b.compose(h))]
                        for b in extensions.basis])
    assert projected.rank() == 2 and (kernel * projected).is_zero_matrix

    w6, w8 = ws
    maps = w6.hom_basis_with_coefficients_to(u)
    socle = simple.hom_basis_to(w6)
    eta = simple.hom_basis_with_coefficients_to(u)
    restriction = Matrix([[coordinates(eta, p.compose(h))[0] for p in socle] for h in maps.basis])
    assert restriction.rank() == 2
    endomorphisms = w6.hom_basis_to(w6)
    ranks = []
    for j, h in enumerate(maps.basis):
        if any(restriction.row(j)):
            products = Matrix([coordinates(maps, b.compose(h)) for b in endomorphisms])
            ranks.append([j, int(products.rank()), int((products * restriction).rank())])
            assert h.is_surjective and ranks[-1][1:] == [5, 1]
    assert len(ranks) == 2

    injection, _ = extensions.syzygy_inclusion.push_out_with(extensions.basis[5])
    other = injection.range.dual().first_syzygy()
    assert other.hom_dimension_to(w8) == w8.hom_dimension_to(other) == 36
    count = symbols("n")
    formulas = []
    for keep_interval in (False, True):
        for keep_six in (False, True):
            fixed = list(range(6))
            if keep_interval:
                fixed.append(6)
            if keep_six:
                fixed.append(7)
            block = cartan.extract(fixed, fixed)
            column = cartan.extract(fixed, [8])
            row = cartan.extract([8], fixed)
            inverse = block.inv()
            correction = 36 - (row * inverse * column)[0]
            scalar = 1 + count * correction
            determinant = factor(block.det() * scalar)
            fixed_product = inverse * block.T
            product = fixed_product - count * inverse * column * (column.T - row * fixed_product) / scalar
            entry = factor(product[0, 0])
            expected = -Rational(9, 49) if keep_six else (45 - 27 * count) / (11 + 19 * count)
            assert determinant == (49 if keep_six else 11 + 19 * count) and factor(entry - expected) == 0
            if not keep_six:
                assert product[0, 1].subs(count, 7) == -Rational(85, 18)
            formulas.append([keep_interval, keep_six, str(determinant), str(entry)])
    return {"precomposition_ranks": ranks, "Hom_between_distinct_lines": 36, "formulas": formulas}


def terminal_interval_resolution(ring, pi):
    actions = [("s2", [[0, 0], [1, 0], [0, 1]]), ("s3", [[1, 0, 0]]),
               ("u2", [[1, 0, 0], [0, 0, 0]]), ("v2", [[0, 0, 0], [1, 0, 0]]),
               ("u3", [[0], [-1], [0]]), ("v3", [[0], [0], [-1]])]
    six = ring.module_from_integer_matrices([0, 0, 2, 3, 1], actions)
    t = pi.range
    inclusion = next(h for h in t.hom_basis_to(six) if h.is_injective)
    quotient = inclusion.cokernel()
    assert quotient.dimension_vector == [0, 0, 2, 2, 0]
    for (_, _, name), values in zip(ring.quiver.arrows, quotient.arrow_matrices, strict=True):
        assert matrix(values).rank() == (2 if name == "s2" else 0)

    omega = syzygy_map(pi)
    domain = t.ext1(six)
    target = pi.source.ext1(six)
    comparison = Matrix([[str(c) for c in target.coefficients(omega.compose(h))] for h in domain.basis])
    assert comparison.shape == (6, 2) and comparison.rank() == 2
    index = next(i for i in range(comparison.rows) if not comparison.row(i).is_zero_matrix)
    injection, _ = domain.syzygy_inclusion.push_out_with(domain.basis[index])
    eight = injection.range
    eight_comparison = induced_extension_map(pi, omega, eight)
    assert eight_comparison == {"domain": 5, "codomain": 1, "rank": 1}

    opposite = ring.opposite()
    projectives = opposite.indecomposable_projectives()
    simple = opposite.simple_modules()[4]
    u = t.dual()
    ws = [z.dual().first_syzygy() for z in [six, eight]]
    assert [w.dimension_vector for w in ws] == [[0, 0, 0, 10, 14], [0, 0, 0, 9, 13]]
    socle_maps = []
    for w in ws:
        eta = simple.hom_basis_with_coefficients_to(u)
        nonzero = []
        for i, h in enumerate(simple.hom_basis_to(w)):
            for j, g in enumerate(w.hom_basis_to(u)):
                composite = h.compose(g)
                if not composite.is_zero:
                    nonzero.append([i, j, [str(c) for c in eta.coefficients(composite)]])
        assert eta.dimension == 1 and nonzero
        socle_maps.append(nonzero)

    w = ws[1]
    maps = w.hom_basis_to(u)
    projection_index = next(i for i, g in enumerate(maps) if g.is_surjective and g.kernel().is_projective)
    projection = maps[projection_index]
    kernel = projection.kernel()
    assert kernel.top().dimension_vector == [0, 0, 0, 0, 4]
    checks = [composition_rank(o, projection) for o in [*projectives, simple, w]]
    assert all(size == rank for size, rank in checks)
    assert composition_rank(u, projection) == [1, 0]
    assert composition_rank(ws[0], projection) == [6, 4]

    objects = [*projectives, simple, u, *ws]
    cartan = Matrix([[x.hom_dimension_to(y) for y in objects] for x in objects])
    traces = [endomorphism_trace(x) for x in [six, *ws]]
    assert traces == [[3, 1], [41, 1], [37, 1]]
    def first_bad(product):
        for i in range(product.rows):
            for j in range(product.cols):
                if product[i, j].q != 1:
                    return [i, j, str(product[i, j])]
        return None

    algebras = []
    for labels in [[*range(7), 7], [*range(7), 8], list(range(9)),
                   [*range(6), 7], [*range(6), 8], [*range(6), 7, 8]]:
        c = cartan.extract(labels, labels)
        determinant = int(c.det())
        result = {"labels": labels, "dimension": int(sum(c)), "determinant": determinant}
        if determinant:
            left = c.inv() * c.T
            right = c.T.inv() * c
            result["left_nonintegral"] = first_bad(left)
            result["right_nonintegral"] = first_bad(right)
            result["left_integral_columns"] = [labels[j] for j in range(c.cols) if all(v.q == 1 for v in left[:, j])]
            result["right_integral_columns"] = [labels[j] for j in range(c.cols) if all(v.q == 1 for v in right[:, j])]
        algebras.append(result)
    assert [a["determinant"] for a in algebras[:2]] == [49, 30]
    assert algebras[1]["left_integral_columns"] == [6]
    assert all(a.get("left_nonintegral") and a.get("right_nonintegral") for a in algebras)
    return {"Z6_nonzero_arrows": [[name, a] for name, a in actions],
            "Z6_comparison": [[str(c) for c in row] for row in comparison.tolist()],
            "Z8_extension_class": index, "Z8": eight.dimension_vector, "Z8_comparison": eight_comparison,
            "W6_W8": [x.dimension_vector for x in ws], "socle_composites": socle_maps,
            "End_dimension_and_trace_rank_for_Z6_W6_W8": traces,
            "W8_projection_index": projection_index, "kernel": kernel.dimension_vector,
            "kernel_top": kernel.top().dimension_vector, "relative_Hom_dimensions_ranks": checks,
            "labels": ["P0", "P1", "P2", "P3", "P4", "S", "DT4", "W6", "W8"],
            "cartan": [[int(c) for c in row] for row in cartan.tolist()], "algebras": algebras,
            "family": terminal_family(ring, six, pi, comparison, ws, simple, u, cartan)}


def compute(source):
    gamma, ring = presentation(source, True), presentation(source, False)
    assert (int(gamma.dimension()), int(ring.dimension())) == (80, 336)
    p4 = gamma.indecomposable_projectives()[4]
    g = ring.module_from_matrices(
        p4.dimension_vector,
        [(a[2], v) for a, v in zip(gamma.quiver.arrows, p4.arrow_matrices, strict=True)]
    )
    inc = g.projective_cover().kernel_inclusion()
    pi = g.hom_basis_to(interval(ring, 4))[0]
    assert pi.is_surjective
    p = ring.indecomposable_projectives()
    socles = [q.socle().dimension_vector for q in ring.opposite().indecomposable_projectives()]
    assert socles == [[0, 0, 0, 0, n] for n in inc.source.dimension_vector]
    hom = [inc.source.hom_dimension_to(q) for q in p]
    u = interval(ring, 4).dual()
    old_maps = [u.hom_dimension_to(q) for q in ring.opposite().indecomposable_projectives()]
    assert hom == [0, 0, 0, 0, 1] and old_maps == [0] * 5
    return {"field": "Q", "dimension": int(ring.dimension()), "right_projective_socles": socles,
            "old_Hom_from_Je4": hom, "old_Hom_from_DT4": old_maps,
            "factor": factor_certificate(ring, pi), "probes": probe_ranks(ring, inc),
            "return": first_return(ring, gamma), "interval_extensions": interval_extension_tests(ring, gamma, pi),
            "terminal_resolution": terminal_interval_resolution(ring, pi)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    arg = parser.add_mutually_exclusive_group()
    arg.add_argument("--output", type=Path)
    arg.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = compute(json.loads(args.source.read_text()))
    if args.output:
        args.output.write_text(json.dumps({"result": result, "field": "Q", "qpa_rust": version("qpa-rust"),
                                           "sympy": version("sympy"), "python": platform.python_version(),
                                           "run_utc": datetime.now(timezone.utc).isoformat()}, indent=2) + "\n")
    if args.verify:
        assert result == json.loads(args.verify.read_text())["result"], "certificate mismatch"
    print("Verified both lowering ranks, the six-copy projective factorization, the split first return, all sixteen interval pairs, and the terminal interval resolution.")


if __name__ == "__main__":
    main()
