"""Check the exterior slice, its quadratic extensions and marked relative resolutions over Q."""

import argparse
import itertools
import importlib.metadata

import sympy as sp
import json
from pathlib import Path

import qpa

STEPS = {"x": (1, 0), "y": (1, 1), "z": (-2, 1)}


def algebras(length, slice_only):
    grades = list(itertools.product(range(length), range(2)))

    def step(g, letter):
        s = STEPS[letter]
        return ((g[0] + s[0]) % length, (g[1] + s[1]) % 2)

    def vertex(g):
        return f"v{g[0]}_{g[1]}"

    def arrow(g, letter):
        return f"{letter}_{g[0]}_{g[1]}"

    arrows = [
        (vertex(g), vertex(step(g, a)), arrow(g, a))
        for g in grades
        for a in STEPS
        if not slice_only or g[0] % 3 != 2
    ]
    quiver = qpa.Quiver([vertex(g) for g in grades], arrows)
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = []
    for g in grades:
        if slice_only and g[0] % 3:
            continue
        for a, b in itertools.combinations_with_replacement(STEPS, 2):
            left = path.element(quiver.path([arrow(g, a), arrow(step(g, a), b)]))
            if a != b:
                left += path.element(quiver.path([arrow(g, b), arrow(step(g, b), a)]))
            relations.append(left)
    return path.quotient(relations)


def point(a, projectives, grade):
    p = projectives[2 * grade]
    arrow = a.path(a.quiver.path([f"x_{grade}_0"]))
    image = p.minimal_generating_set()[0].act_by(arrow)
    return p.subrepresentation_inclusion([image]).cokernel()


def check_case(length, marks):
    r, b = algebras(length, False), algebras(length, True)
    assert [int(r.dimension()), int(b.dimension())] == [16 * length, 8 * length]
    projectives = r.indecomposable_projectives()
    orbit = [point(r, projectives, i) for i in range(length)]
    for i, u in enumerate(orbit):
        assert u.first_syzygy().isomorphic_to(orbit[(i + 1) % length])
        assert not u.is_projective
        assert [u.hom_dimension_to(v) for v in orbit] == [
            int(i == j or (i + 1) % length == j) for j in range(length)
        ]
    for i, p in enumerate(projectives):
        assert p.top().dimension_vector[i] == p.socle().dimension_vector[i] == 1
        assert list(p.socle().dimension_vector) == list(p.top().dimension_vector)
    bproj = b.indecomposable_projectives()
    pts = [point(b, bproj, i) for i in marks]
    slice_pds = [simple.projective_dimension(2) for simple in b.simple_modules()]
    assert max(slice_pds) == 2
    e1 = [[u.ext1_dimension(v) for v in pts] for u in pts]
    e2 = [[u.first_syzygy().ext1_dimension(v) for v in pts] for u in pts]
    assert e1 == [[0] * len(marks) for _ in marks]
    assert e2 == [[int((i + 3) % length == j) for j in marks] for i in marks]
    dim_end = int(r.dimension())
    for i in marks:
        dim_end += sum(
            orbit[i].hom_dimension_to(p) + p.hom_dimension_to(orbit[i])
            for p in projectives
        )
        dim_end += sum(orbit[i].hom_dimension_to(orbit[j]) for j in marks)

    def trace(points, sign):
        rows = []
        for i in marks:
            seen = []
            k = (i + 2 * sign) % length
            while k not in marks:
                assert len(seen) < length
                assert not any(points[j].hom_dimension_to(points[k]) for j in marks)
                assert (
                    points[k].first_syzygy().isomorphic_to(points[(k + sign) % length])
                )
                seen.append(k)
                k = (k + sign) % length
            rows.append(
                {
                    "index": i,
                    "unmarked": seen,
                    "last_mark": k,
                    "injective_pd": 2 + len(seen),
                }
            )
        return rows

    return {
        "L": length,
        "marked": marks,
        "dim_R": int(r.dimension()),
        "dim_B": int(b.dimension()),
        "dim_End": dim_end,
        "B_global_dimension": max(slice_pds),
        "Ext1_slice_matrix": e1,
        "Ext2_slice_matrix": e2,
        "right_End_primitive_checks": trace(orbit, 1),
        "right_End_op_primitive_checks": trace([p.dual() for p in orbit], -1),
    }


def vertex(i, weight=0):
    return 2 * (i % 9) + weight


def point_grades(i, degree):
    return {
        vertex(i): degree,
        vertex(i + 1, 1): degree + 1,
        vertex(i - 2, 1): degree + 1,
        vertex(i - 1): degree + 2,
    }


def middle_module(algebra, i=1):
    grades = point_grades(i, 2) | point_grades(i + 2, 1)
    actions = []
    for j in [i, i + 2]:
        for g, w, label, coefficient in [
            (j, 0, "y", 1),
            (j, 0, "z", 1),
            (j + 1, 1, "z", 1),
            (j - 2, 1, "y", -1),
        ]:
            actions.append((f"{label}_{g % 9}_{w}", [[coefficient]]))
    actions.append((f"x_{i % 9}_0", [[1]]))
    dimension = [int(k in grades) for k in range(18)]
    obj = algebra.module_from_integer_matrices(dimension, actions)
    return obj, grades


def graded_hom(source, target):
    module, source_degrees = source
    other, target_degrees = target
    grouped = {}
    for f in module.hom_basis_to(other):
        components = {}
        for k, matrix in enumerate(f.vertex_matrices):
            if matrix and matrix[0]:
                value = sp.Rational(str(matrix[0][0]))
                if value:
                    components[k] = value
        for degree in {target_degrees[k] - source_degrees[k] for k in components}:
            vector = [
                components.get(k, 0)
                if k in target_degrees
                and k in source_degrees
                and target_degrees[k] - source_degrees[k] == degree
                else 0
                for k in range(18)
            ]
            grouped.setdefault(degree, []).append(vector)
    result = {d: sp.Matrix(vs).rank() for d, vs in grouped.items()}
    assert sum(result.values()) == module.hom_dimension_to(other)
    return result


def cartan_at_2(items, expected, expected_opposite, dimension):
    hom = [[graded_hom(u, v) for v in items] for u in items]

    def shift(letter):
        matrix = sp.zeros(18)
        di, dw = STEPS[letter]
        for i, weight in itertools.product(range(9), range(2)):
            matrix[vertex(i + di, (weight + dw) % 2), vertex(i, weight)] = 1
        return matrix

    def old_to_new(t):
        return sp.Matrix(
            18, len(items), lambda k, h: t ** items[h][1][k] if k in items[h][1] else 0
        )

    def full(t):
        old = sp.eye(18)
        for letter in STEPS:
            old = old * (sp.eye(18) + t * shift(letter))
        proper = sp.Matrix(
            [
                [sum(mult * t**deg for deg, mult in e.items()) for e in row]
                for row in hom
            ]
        )
        return old.row_join(old_to_new(t)).col_join(
            (t**3 * old_to_new(1 / t).T).row_join(proper)
        )

    assert sum(full(sp.Rational(1))) == dimension
    c, d = full(sp.Rational(2)), full(sp.Rational(1, 2))
    right = c.inv() * d.T
    opposite = c.T.inv() * d

    def finite_test(x):
        return int(sp.denom(x)).bit_count() == 1

    result = {}
    for name, mat, want in [
        ("right", right, expected),
        ("opposite", opposite, expected_opposite),
    ]:
        block = [
            [str(mat[i, j]) for j in range(18, mat.cols)] for i in range(18, mat.rows)
        ]
        assert block == want
        fails = [
            j for j in range(mat.cols) if any(not finite_test(x) for x in mat[:, j])
        ]
        assert all(j >= 18 for j in fails)
        result[name] = {
            "new_by_new": block,
            "pole_marked_indices": [j - 18 for j in fails],
        }
    return result


def repaired_cases():
    algebra = algebras(9, False)
    projectives = algebra.indecomposable_projectives()
    orbit = [point(algebra, projectives, i) for i in range(9)]
    items = [(orbit[j], point_grades(j, 0)) for j in (0, 1, 3)]
    w, grades = middle_module(algebra)

    def stable(u, v):
        return u.hom_dimension_to(v) - len(u.hom_factoring_through_projectives_to(v))

    assert w.hom_dimension_to(w) == 1
    assert [stable(w, u) for u in orbit] == [int(i in (1, 4)) for i in range(9)]
    assert [stable(u, w) for u in orbit] == [int(i in (0, 3)) for i in range(9)]
    cover = orbit[2].projective_cover()
    (socle,) = orbit[1].hom_basis_to(orbit[2])
    domain = qpa.MatrixModule.direct_sum([cover.source, orbit[1]])
    first, second = domain.direct_sum_projections()
    comparison = first.compose(cover) + second.compose(socle)
    assert comparison.is_surjective and comparison.kernel().isomorphic_to(w)
    for j in (0, 1, 3):
        assert stable(orbit[j], orbit[2]) == int(j == 1)
    assert stable(w, orbit[2]) == 0 and orbit[2].hom_dimension_to(w) == 1
    assert not orbit[2].isomorphic_to(w)

    def cover_chain(start, sign, indices, last):
        modules = orbit if sign == 1 else [u.dual() for u in orbit]
        new = [modules[j] for j in (0, 1, 3)] + ([w] if sign == 1 else [w.dual()])
        k = (start + 2 * sign) % 9
        for expected in indices:
            assert k == expected and all(stable(u, modules[k]) == 0 for u in new)
            next_k = (k + sign) % 9
            assert modules[k].first_syzygy().isomorphic_to(modules[next_k])
            k = next_k
        assert k == last and k in (0, 1, 3)

    cover_chain(1, 1, [], 3)
    cover_chain(3, 1, [5, 6, 7, 8], 0)
    cover_chain(0, -1, [7, 6, 5, 4], 3)
    cover_chain(3, -1, [], 1)
    base = cartan_at_2(
        items,
        [["8/7", "0", "8"], ["2", "0", "0"], ["1/7", "1/2", "0"]],
        [["0", "2", "0"], ["0", "8/7", "1/2"], ["8", "16/7", "0"]],
        172,
    )
    enlarged = cartan_at_2(
        items + [(w, grades)],
        [
            ["0", "0", "8", "-144/7"],
            ["2", "0", "0", "0"],
            ["0", "1/2", "0", "0"],
            ["-1/2", "0", "0", "-8"],
        ],
        [
            ["0", "2", "0", "0"],
            ["0", "0", "1/2", "0"],
            ["8", "144/7", "0", "36/7"],
            ["0", "-32", "0", "-8"],
        ],
        192,
    )
    middle_orbit = [middle_module(algebra, i)[0] for i in range(9)]
    for i, module in enumerate(middle_orbit):
        assert module.first_syzygy().isomorphic_to(middle_orbit[(i + 1) % 9])
        # The epimorphism onto U_i with kernel U_(i+2) is the right almost-split map.
        epi = [f for f in module.hom_basis_to(orbit[i]) if f.is_surjective]
        assert len(epi) == 1 and epi[0].kernel().isomorphic_to(orbit[(i + 2) % 9])
    proper = [orbit[i] for i in (0, 1, 3)] + middle_orbit
    all_middle_dim = int(algebra.dimension()) + sum(
        u.hom_dimension_to(v) for u in proper for v in proper
    )
    all_middle_dim += sum(
        u.hom_dimension_to(p) + p.hom_dimension_to(u)
        for u in proper
        for p in projectives
    )
    assert all_middle_dim == 388

    def all_middle_pds(sign):
        degrees = []
        for start in (0, 1, 3):
            k = (start + 2 * sign) % 9
            degree = 2
            while k not in (0, 1, 3):
                k = (k + 2 * sign) % 9
                degree += 1
            degrees.append(degree)
        return degrees

    assert all_middle_pds(1) == [6, 2, 4] and all_middle_pds(-1) == [4, 6, 2]
    return {
        "172": {
            "labels": ["U0", "U1", "U3"],
            "Cartan_at_2": base,
            "right_pds": ["infinity", 2, 6],
            "opposite_pds": [6, "infinity", 2],
        },
        "192": {
            "labels": ["U0", "U1", "U3", "W"],
            "Cartan_at_2": enlarged,
            "right_pds": [3, 2, 6, "infinity"],
            "opposite_pds": [6, "infinity", 2, "infinity"],
            "W_dimension_vector": w.dimension_vector,
            "W_kernel_isomorphism": True,
            "stable_maps_from_W_to_point_indices": [1, 4],
            "stable_maps_from_points_to_W_indices": [0, 3],
        },
        "388": {
            "point_labels": ["U0", "U1", "U3"],
            "middle_labels": list(range(9)),
            "right_point_pds": all_middle_pds(1),
            "opposite_point_pds": all_middle_pds(-1),
            "all_middle_pds_each_orientation": 2,
        },
    }


MARKS = (0, 1, 3)


def schur_data(items):
    hom = [[graded_hom(source, target) for target in items] for source in items]

    def blocks(t):
        a = sp.Matrix(
            18, 12, lambda k, j: t ** items[j][1][k] if k in items[j][1] else 0
        )
        c = sp.eye(18)
        for di, dw in STEPS.values():
            shift = sp.zeros(18)
            for i, b in itertools.product(range(9), range(2)):
                shift[vertex(i + di, (b + dw) % 2), vertex(i, b)] = 1
            c = c * (sp.eye(18) + t * shift)
        b = sp.Matrix(
            [[sum(t**d * m for d, m in e.items()) for e in row] for row in hom]
        )
        return c, a, b

    c, a, b = blocks(sp.Rational(2))
    cdual, adual, bdual = blocks(sp.Rational(1, 2))
    all_sides = []
    for old, up, down, new, reciprocal in [
        (c, a, 8 * adual.T, b, bdual.T),
        (c.T, 8 * adual, a.T, b.T, bdual),
    ]:
        top = old.inv() * up
        # The old columns of the transition equal one-eighth times identity.
        # Bottom remainder in the marked columns is solved by this Schur complement.
        all_sides.append((new - down * top, reciprocal - new / 8, top))
    return all_sides


def denominator_witness(data, sel):
    schur, difference, top = data
    changed = schur[sel, sel].inv() * difference[sel, sel]
    marked = (-(top[:, sel] * changed)).col_join(changed + sp.eye(len(sel)) / 8)
    for j in range(marked.cols):
        for i in range(marked.rows):
            value = marked[i, j]
            if int(sp.denom(value)).bit_count() != 1:
                return [i, j, str(value)]
    return None


def longer_module(algebra, i, h):
    # h four-dimensional exterior quotient blocks. The x-arrow from the
    # top of each block to the socle of the next block gives the extension.
    indices = [(i + 2 * j) % 9 for j in range(h)]
    at_vertex = [[] for _ in range(18)]
    for m, g in enumerate(indices):
        for k in point_grades(g, 0):
            at_vertex[k].append(m)
    dims = [len(ms) for ms in at_vertex]
    actions = {}

    def add(g, weight, letter, block, target, sign):
        di, dw = STEPS[letter]
        v, v2 = vertex(g, weight), vertex(g + di, (weight + dw) % 2)
        name = f"{letter}_{g % 9}_{weight}"
        a = actions.setdefault(name, [[0] * dims[v2] for _ in range(dims[v])])
        a[at_vertex[v].index(block)][at_vertex[v2].index(target)] = sign

    for m, g in enumerate(indices):
        for k, wt, label, sign in [
            (g, 0, "y", 1),
            (g, 0, "z", 1),
            (g + 1, 1, "z", 1),
            (g - 2, 1, "y", -1),
        ]:
            add(k, wt, label, m, m, sign)
        if m + 1 < h:
            add(g, 0, "x", m, m + 1, 1)
    return algebra.module_from_integer_matrices(dims, list(actions.items()))


class RelativeResolutions:
    def __init__(self, algebra, projectives, points, middles):
        self.projectives = [projectives, [p.dual() for p in projectives]]
        self.by_dimension = {}
        self.modules = {}
        # Any inadequacy of this finite list raises an error on an actual
        # kernel. A list bound never certifies termination or divergence.
        for i in range(9):
            for h in range(1, 13):
                if h == 1:
                    module = points[i]
                elif h == 2:
                    module = middles[i]
                else:
                    module = longer_module(algebra, i, h)
                for side, obj in enumerate([module, module.dual()]):
                    self.modules[side, i, h] = obj
                    self.by_dimension.setdefault(
                        (side, tuple(obj.dimension_vector)), []
                    ).append(((i, h), obj))

    def recognize(self, module, side):
        key = (side, tuple(module.dimension_vector))
        for label, obj in self.by_dimension.get(key, []):
            if module.isomorphic_to(obj):
                return label
        return None

    def split(self, module, side):
        label = self.recognize(module, side)
        if label is not None:
            return [label]
        if not sum(module.dimension_vector) or module.is_projective:
            return []
        # Every successful split is witnessed by projection after inclusion
        # an isomorphism, followed by the actual complementary quotient.
        for (s, i, h), obj in self.modules.items():
            if s != side or any(
                a > b for a, b in zip(obj.dimension_vector, module.dimension_vector)
            ):
                continue
            inclusions = obj.hom_basis_to(module)
            if not inclusions:
                continue
            projections = module.hom_basis_to(obj)
            for inclusion in inclusions:
                if any(inclusion.compose(p).is_isomorphism for p in projections):
                    return [(i, h), *self.split(inclusion.cokernel(), side)]
        raise AssertionError(f"Unidentified relative kernel {module.dimension_vector}")

    def resolve(self, marked_middle, side):
        marks = [(i, 1) for i in MARKS] + [(i, 2) for i in marked_middle]
        objects = [
            *self.projectives[side],
            *[self.modules[side, i, h] for i, h in marks],
        ]
        completed = {k: 0 for k in marks}
        transitions = {}

        def visit(key, pending):
            if key in completed:
                return completed[key]
            assert key not in pending, "nonprojective relative cycle"
            i, h = key
            approx = qpa.MatrixModule.right_approximation_by_add_list(
                objects, self.modules[side, i, h]
            )
            minimal, _ = approx.right_minimal_version()
            assert minimal.is_surjective
            kernel = minimal.kernel()
            assert sum(kernel.dimension_vector) > 0
            labels = self.split(kernel, side)
            transitions[key] = labels
            completed[key] = 1 + max(
                (visit(other, pending | {key}) for other in labels), default=0
            )
            return completed[key]

        step = 2 if side == 0 else -2
        dimensions = [2 + visit(((i + step) % 9, h), set()) for i, h in marks]
        height = max(
            [h for i, h in transitions]
            + [h for row in transitions.values() for i, h in row]
            + [0]
        )
        return dimensions, height


def classify():
    algebra = algebras(9, False)
    projectives = algebra.indecomposable_projectives()
    points = [point(algebra, projectives, i) for i in range(9)]
    middle = [middle_module(algebra, i) for i in range(9)]
    for i, (module, _) in enumerate(middle):
        assert points[i].first_syzygy().isomorphic_to(points[(i + 1) % 9])
        assert module.first_syzygy().isomorphic_to(middle[(i + 1) % 9][0])
    items = [(points[j], point_grades(j, 0)) for j in MARKS] + middle
    schur = schur_data(items)
    relative = RelativeResolutions(algebra, projectives, points, [m for m, _ in middle])
    cases, hist, largest_height = [], {}, 0
    for mask in range(512):
        added = [j for j in range(9) if mask & (1 << j)]
        indices = [0, 1, 2] + [3 + j for j in added]
        witnesses = [denominator_witness(s, indices) for s in schur]
        if any(witnesses):
            assert all(witnesses), "one-sided specialization"
            cases.append(witnesses)
            continue
        dimensions = []
        for side in (0, 1):
            pds, height = relative.resolve(added, side)
            dimensions.append(pds)
            largest_height = max(largest_height, height)
        left, right = map(max, dimensions)
        assert left == right
        hist[str(left)] = hist.get(str(left), 0) + 1
        cases.append(dimensions)
    assert hist == {
        "4": 2,
        "5": 46,
        "6": 44,
        "7": 29,
        "8": 14,
        "9": 13,
        "10": 1,
        "11": 1,
        "12": 1,
    }
    return {
        "field": "Q",
        "qpa_rust": importlib.metadata.version("qpa-rust"),
        "sympy": sp.__version__,
        "ordering": "old vertex 2i+w; marked U0,U1,U3; then W_i by increasing index",
        "mask": "bit i selects W_i; rows are indexed by masks 0 to 511",
        "coding": "finite: primitive pds [right, opposite] on all marked summands; infinite: [right, opposite] witnesses, each [full row, marked-column position, exact rational entry of the transition Cartan at 2]",
        "both_infinite": 512 - sum(hist.values()),
        "both_finite": sum(hist.values()),
        "common_finite_dimension_histogram": hist,
        "largest_Jordan_block_length_used_in_relative_kernels": largest_height,
        "cases": cases,
    }


def extension(algebra, blocks, edges):
    # blocks (i,parity); edges source->target, letter y or z used by x
    at = [[] for _ in range(18)]
    coordinates = {}
    for t, (i, w) in enumerate(blocks):
        for b, k in [
            ("", vertex(i, w)),
            ("y", vertex(i + 1, w ^ 1)),
            ("z", vertex(i - 2, w ^ 1)),
            ("yz", vertex(i - 1, w)),
        ]:
            coordinates[t, b] = (k, len(at[k]))
            at[k].append(len(b))
    dims = [len(cs) for cs in at]
    actions = {}

    def arrow(source, letter, target, sign):
        k, i = coordinates[source]
        m, j = coordinates[target]
        ci, cw = divmod(k, 2)
        di, dw = STEPS[letter]
        assert vertex(ci + di, (cw + dw) % 2) == m
        a = actions.setdefault(
            f"{letter}_{ci}_{cw}", [[0] * dims[m] for _ in range(dims[k])]
        )
        a[i][j] += sign

    for t, b in enumerate(blocks):
        for source, letter, target, v in [
            ("", "y", "y", 1),
            ("", "z", "z", 1),
            ("y", "z", "yz", 1),
            ("z", "y", "yz", -1),
        ]:
            arrow((t, source), letter, (t, target), v)
    for u, v, letter in edges:
        arrow((u, ""), "x", (v, letter), 1)
        if letter == "y":
            arrow((u, "z"), "x", (v, "yz"), -1)
        else:
            arrow((u, "y"), "x", (v, "yz"), 1)
    obj = algebra.module_from_integer_matrices(dims, list(actions.items()))
    return obj, {k: d for k, d in enumerate(at) if d}


def corrections(algebra):
    for i in range(9):
        yield f"odd point {i}", extension(algebra, [(i, 1)], [])
    for i in (0, 1, 3):
        for reverse in (False, True):
            for letter, delta in [("y", 0), ("z", 3)]:
                blocks = (
                    [((i - delta) % 9, 1), (i, 0)]
                    if reverse
                    else [(i, 0), ((i + delta) % 9, 1)]
                )
                yield (
                    f"{blocks} via {letter}",
                    extension(algebra, blocks, [(0, 1, letter)]),
                )
    for blocks, edges in [
        ([(0, 0), (3, 0), (3, 1)], [(0, 2, "z"), (1, 2, "y")]),
        ([(0, 1), (0, 0), (3, 0)], [(0, 1, "y"), (0, 2, "z")]),
    ]:
        yield f"{blocks} fork", extension(algebra, blocks, edges)


def homogeneous_maps(source, target):
    obj, source_degrees = source
    other, target_degrees = target
    hom = obj.hom_basis_to(other)
    groups = {}
    for k in source_degrees.keys() & target_degrees.keys():
        for i, d in enumerate(source_degrees[k]):
            for j, e in enumerate(target_degrees[k]):
                row = [sp.Rational(str(f.vertex_matrices[k][i][j])) for f in hom]
                if any(row):
                    groups.setdefault(e - d, []).append(row)
    answer = {d: sp.Matrix(rows).rank() for d, rows in groups.items()}
    assert sum(answer.values()) == len(hom)
    return answer


def inspect(items):
    proper = [[homogeneous_maps(x, y) for y in items] for x in items]

    def up(q):
        return sp.Matrix(
            18, len(items), lambda k, j: sum(q**d for d in items[j][1].get(k, []))
        )

    def full(q):
        c = sp.eye(18)
        for di, dw in STEPS.values():
            shift = sp.zeros(18)
            for i, w in itertools.product(range(9), range(2)):
                shift[vertex(i + di, (w + dw) % 2), vertex(i, w)] = 1
            c = c * (sp.eye(18) + q * shift)
        marks = sp.Matrix(
            [[sum(q**d * v for d, v in e.items()) for e in row] for row in proper]
        )
        return c.row_join(up(q)).col_join((q**3 * up(1 / q).T).row_join(marks))

    a, b = full(sp.Rational(2)), full(sp.Rational(1, 2))
    witnesses = []
    for matrix in [a.inv() * b.T, a.T.inv() * b]:
        first = next(
            (
                [i, j - 18, str(matrix[i, j])]
                for j in range(18, matrix.cols)
                for i in range(matrix.rows)
                if int(sp.denom(matrix[i, j])).bit_count() != 1
            ),
            None,
        )
        assert first is not None, "Cartan survivor needs additional homological testing"
        witnesses.append(first)
    return [int(sum(full(sp.Rational(1)))), *witnesses]


def odd_additions():
    algebra = algebras(9, False)
    points = [extension(algebra, [(i, 0)], []) for i in (0, 1, 3)]
    w, grades = middle_module(algebra)
    middle = w, {k: [d] for k, d in grades.items()}
    result = {}
    for name, new in corrections(algebra):
        assert new[0].hom_dimension_to(new[0]) == 1
        result[name] = [inspect([*points, new]), inspect([*points, middle, new])]
    assert len(result) == 23
    return {
        "field": "Q",
        "qpa_rust": importlib.metadata.version("qpa-rust"),
        "sympy": sp.__version__,
        "convention": "old vertex 2i+w, marks U0,U1,U3,(W1 in the 192 base), then the added brick; right modules and ordinary composition End",
        "entries": "each pair lists the 172 and 192 generator cases; each entry gives algebra dimension and right/opposite witnesses [full row, marked-column position, reduced Cartan transition entry at 2]",
        "both_infinite": 46,
        "cases": result,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    opts = parser.add_mutually_exclusive_group()
    opts.add_argument("--output", type=Path)
    opts.add_argument("--verify", type=Path)
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--partial",
        action="store_true",
        help="Check all subsets of the nine almost-split middle terms.",
    )
    group.add_argument(
        "--odd",
        action="store_true",
        help="Check all 46 specified odd-parity additions.",
    )
    args = parser.parse_args()
    if args.odd:
        result = odd_additions()
    elif args.partial:
        result = classify()
    else:
        result = {
            "field": "Q",
            "qpa_rust": importlib.metadata.version("qpa-rust"),
            "sympy": sp.__version__,
            "convention": "ordinary right modules, paths traversed from left to right; ordinary composition End; old vertex (i,w) at position 2i+w",
            "finite_cases": [check_case(3, [0]), check_case(9, [0, 3])],
            "repair": repaired_cases(),
        }
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    elif args.verify:
        assert json.loads(args.verify.read_text()) == result
        print("Verified the chosen exterior-slice calculation.")
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
