"""The seven singular coordinate generators and the rational pencil over the 630-dimensional corner."""

import argparse
import importlib.metadata
import itertools
import json
from pathlib import Path

import qpa
import sympy as sp

DEGREES = (4, 1, 1)
LETTERS = "xyz"
FACES = tuple(itertools.product(range(8), range(6)))


def exterior_cover():
    arrows = [
        (str(g), str((g + d) % 6), f"{a}{g}")
        for g in range(6)
        for a, d in zip(LETTERS, DEGREES)
    ]
    quiver = qpa.Quiver([str(i) for i in range(6)], arrows)
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)

    def word(g, a, b):
        return path.element(
            quiver.path([f"{LETTERS[a]}{g}", f"{LETTERS[b]}{(g + DEGREES[a]) % 6}"])
        )

    relations = []
    for g in range(6):
        for a, b in itertools.combinations_with_replacement(range(3), 2):
            rel = word(g, a, b)
            if a != b:
                rel += word(g, b, a)
            relations.append(rel)
    return path.quotient(relations)


def coordinate_modules(algebra):
    projectives = algebra.indecomposable_projectives()
    modules = {}
    for f, g in FACES:
        p = projectives[g]
        top = p.minimal_generating_set()[0]
        images = [
            top.act_by(algebra.path(algebra.quiver.path([f"{a}{g}"])))
            for i, a in enumerate(LETTERS)
            if not f & (1 << i)
        ]
        modules[f, g] = (
            p.subrepresentation_inclusion(images).cokernel() if images else p
        )
    return modules


def cartan(t):
    degrees = [sum(d for i, d in enumerate(DEGREES) if j & (1 << i)) for j in range(8)]
    return sp.Matrix(
        [
            [
                sum(
                    t ** j.bit_count()
                    for j in range(8)
                    if not j & ~h and not h & ~f & ~j and (g - k - degrees[j]) % 6 == 0
                )
                for h, k in FACES
            ]
            for f, g in FACES
        ]
    )


def graded_hom(source, target):
    a, da = source
    b, db = target
    hom = a.hom_basis_to(b)
    matrices = [f.vertex_matrices for f in hom]
    grouped = {}
    for k in da.keys() & db.keys():
        for i in range(a.dimension_vector[k]):
            for j in range(b.dimension_vector[k]):
                row = [sp.Rational(str(m[k][i][j])) for m in matrices]
                if any(row):
                    grouped.setdefault(db[k] - da[k], []).append(row)
    result = {t: sp.Matrix(rows).rank() for t, rows in grouped.items()}
    assert sum(result.values()) == len(hom)
    return result


def subtract_marked(module, marks):
    if not sum(module.dimension_vector):
        return module
    for mark in marks:
        if any(a > b for a, b in zip(mark.dimension_vector, module.dimension_vector)):
            continue
        inclusions = mark.hom_basis_to(module)
        if not inclusions:
            continue
        projections = module.hom_basis_to(mark)
        for inclusion in inclusions:
            if any(inclusion.compose(p).is_isomorphism for p in projections):
                return subtract_marked(inclusion.cokernel(), marks)
    return module


OMITTED = ((0, 0), (0, 1), (0, 3), (0, 5), (1, 1), (1, 3), (1, 5))


def approximate(marks, target):
    approximation, _ = qpa.MatrixModule.right_approximation_by_add_list(
        marks, target
    ).right_minimal_version()
    assert approximation.is_surjective
    return approximation


def line_resolution(marks, target):
    trace = []
    for _ in range(4):
        target = subtract_marked(target, marks)
        trace.append(list(target.dimension_vector))
        if not any(target.dimension_vector):
            assert len(trace) == 4
            return trace
        target = approximate(marks, target).kernel()
    raise AssertionError("Three projective steps did not resolve the missing line")


def witness(matrix, column):
    for i, entry in enumerate(matrix[:, column]):
        if int(sp.denom(entry)).bit_count() != 1:
            return [i, str(entry)]
    return None


def cube_singletons(models, cubes):
    rows = []
    for restored in OMITTED:
        keep = [i for i, k in enumerate(FACES) if k not in OMITTED or k == restored]
        at_one, at_two, at_half = [m[keep, keep] for m in cubes]
        column = keep.index(FACES.index(restored))
        right = witness(at_two.inv() * at_half.T, column)
        opposite = witness(at_two.T.inv() * at_half, column)
        record = {
            "restored": restored,
            "dimension": int(sum(at_one)),
            "right_and_opposite_graded_entries": [right, opposite],
        }
        f, g = restored
        if f == 1:
            traces = []
            for dual in (False, True):
                families = {k: m.dual() if dual else m for k, m in models.items()}
                marks = [families[FACES[i]] for i in keep]
                target = families[1, (g + (-4 if dual else 4)) % 6]
                traces.append(line_resolution(marks, target))
            record["line_resolution_traces"] = traces
            assert right is opposite is None and record["dimension"] == 649
        elif g:
            assert right and opposite and record["dimension"] == 643
        else:
            assert right is opposite is None and record["dimension"] == 645
        rows.append(record)
    return rows


def ambient_ext_counts():
    counts = [0] * 7
    for f, g in OMITTED:
        for x, y, z in itertools.product(range(2 if f else 3), (0, 2), (0, 2)):
            target_f = int(x == 0) if f else int(x == 1)
            new_grade = (
                g + 4 * int(x >= (1 if f else 2)) + int(y == 2) + int(z == 2)
            ) % 6
            if (target_f, new_grade) in OMITTED:
                counts[x + y + z] += 1
    assert counts == [7, 6, 7, 4, 10, 6, 4]
    return counts


def stable_data(models, old):
    marks = [models[k] for k in old]
    duals = [m.dual() for m in marks]
    syzygies = [models[k] for k in OMITTED]
    left = [approximate(duals, x.dual()).dual() for x in syzygies]
    positive, negative = {}, {}
    for i in range(4):
        negative[i] = [
            [
                x.source.hom_dimension_to(y)
                - x.range.hom_dimension_to(y)
                + x.cokernel().hom_dimension_to(y)
                for y in syzygies
            ]
            for x in left
        ]
        if i == 3:
            for j, g in enumerate((1, 3, 5)):
                assert syzygies[j + 4].isomorphic_to(models[1, (g + 2) % 6])
            break
        approxs = [approximate(marks, x) for x in syzygies]
        kernels = [a.kernel() for a in approxs]
        positive[i + 1] = [
            [
                ker.hom_dimension_to(models[k])
                - a.source.hom_dimension_to(models[k])
                + a.range.hom_dimension_to(models[k])
                for k in OMITTED
            ]
            for a, ker in zip(approxs, kernels, strict=True)
        ]
        syzygies = kernels
    assert sum(map(sum, negative[0])) == 16
    assert not any(map(any, positive[1])) and not any(map(any, positive[2]))
    assert negative[1][1][0] == 2 and negative[2][1][0] == 0
    assert negative[2][1][3] == 3
    return {"positive_Hom": positive, "negative_Hom": negative}


def pencil_modules(r, models, old):
    marks = [models[k] for k in old]
    a = models[0, 1]
    b = approximate(marks, models[0, 0]).kernel()
    left = approximate([m.dual() for m in marks], a.dual()).dual()
    assert left.is_injective
    maps = a.hom_basis_to(b)
    assert len(maps) == 2 and b.dimension_vector == [2, 2, 0, 0, 1, 0]
    cones = []
    for f in (maps[0] + maps[1], maps[0], maps[1]):
        inclusion, _ = left.push_out_with(f)
        cones.append(subtract_marked(inclusion.range, marks))
    generic = r.module_from_integer_matrices(
        [2, 1, 0, 0, 1, 0],
        [("x0", [[1], [1]]), ("y0", [[1], [0]]), ("z0", [[0], [-1]])],
    )
    assert cones[0].isomorphic_to(generic)
    another = r.module_from_integer_matrices(
        [2, 1, 0, 0, 1, 0], [("x0", [[1], [1]]), ("y0", [[1], [0]]), ("z0", [[0], [2]])]
    )
    assert generic.hom_dimension_to(another) == another.hom_dimension_to(generic) == 0
    return cones


def pencil_schur(models, old, cubes, cones):
    projectives = [key for key in old if key[0] == 7]
    proper = [key for key in old if key[0] != 7]
    order = [FACES.index(key) for key in projectives + proper]
    indexed = [
        (
            models[f, g],
            {v: (v - g) % 3 for v, d in enumerate(models[f, g].dimension_vector) if d},
        )
        for f, g in proper
    ]
    new = [
        (m, {v: v % 3 for v, d in enumerate(m.dimension_vector) if d}) for m in cones
    ]
    objects = indexed + new
    size = len(indexed)
    polynomial = {
        (i, j): graded_hom(a, b)
        for i, a in enumerate(objects)
        for j, b in enumerate(objects)
        if i >= size or j >= size
    }

    def blocks(t, cube):
        core = cube[order, order]

        def entry(i, j):
            return sum(t**d * c for d, c in polynomial[i, j].items())

        up = sp.Matrix(
            6, 3, lambda i, j: new[j][0].dimension_vector[i] * t ** new[j][1].get(i, 0)
        )
        down = sp.Matrix(
            3,
            6,
            lambda i, j: new[i][0].dimension_vector[j] * t ** (3 - new[i][1].get(j, 0)),
        )
        east = sp.Matrix(size, 3, lambda i, j: entry(i, size + j))
        south = sp.Matrix(3, size, lambda i, j: entry(size + i, j))
        corner = sp.Matrix(3, 3, lambda i, j: entry(size + i, size + j))
        return core, up.col_join(east), down.row_join(south), corner

    one, two, half = [
        blocks(t, c)
        for t, c in zip(
            (sp.Integer(1), sp.Integer(2), sp.Rational(1, 2)), cubes, strict=True
        )
    ]
    c, u, v, z = one
    actual = [models[k] for k in projectives + proper] + cones
    assert c.row_join(u).col_join(v.row_join(z)) == sp.Matrix(
        [[a.hom_dimension_to(b) for b in actual] for a in actual]
    )
    sizes = [int(sum(c) + sum(u[:, j]) + sum(v[j, :]) + z[j, j]) for j in range(3)]
    assert sizes == [670, 692, 692]
    alpha, gamma = sp.Rational(136, 715), sp.Rational(472, 715)
    results = []
    for opp in (False, True):
        left, east, south, local = two
        _, eh, sh, zh = half
        if opp:
            left, east, south, local = left.T, south.T, east.T, local.T
            rhs_east, rhs_local = eh, zh
        else:
            rhs_east, rhs_local = sh.T, zh.T
        inv = left.inv()
        denominator = local - south * inv * east
        numerator = rhs_local - south * inv * rhs_east
        assert denominator == sp.eye(3) - alpha * sp.ones(3)
        assert numerator == sp.eye(3) - gamma * sp.ones(3)
        # Replacing one generic by a distinct generic changes its raw diagonal to zero.
        # The old row/column profiles agree. This supplies every generic/generic cross term.
        results.append({"denominator": str(alpha), "numerator": str(gamma)})
    return {
        "ordering": ["nonaxis", "axis_1", "axis_2"],
        "dimensions": sizes,
        "raw_self_Hom": one[3].tolist(),
        "Schur_coefficients_both_sides": results,
    }


def run():
    r = exterior_cover()
    mods = coordinate_modules(r)
    old = [k for k in FACES if k not in OMITTED]
    cubes = [cartan(t) for t in (sp.Integer(1), sp.Integer(2), sp.Rational(1, 2))]
    keep = [FACES.index(k) for k in old]
    assert sum(cubes[0]) == 750 and sum(cubes[0][keep, keep]) == 630
    result = {
        "field": "Q",
        "qpa_rust": importlib.metadata.version("qpa-rust"),
        "sympy": sp.__version__,
        "convention": "right modules, ordinary End, rows are sources",
        "omitted_order": OMITTED,
        "single_restorations": cube_singletons(mods, cubes),
        "ambient_Ext_dimensions": ambient_ext_counts(),
        "stable": stable_data(mods, old),
        "pencil": pencil_schur(mods, old, cubes, pencil_modules(r, mods, old)),
    }
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    dest = parser.parse_args().output
    data = json.dumps(run(), default=int, indent=2) + "\n"
    if dest:
        dest.write_text(data)
    else:
        print(data, end="")
