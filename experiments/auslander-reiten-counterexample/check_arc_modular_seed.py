"""Construct the modular dimension-116 seed and test two derivation actions.

This is a GF(64) calculation. It makes no claim over an infinite field and
establishes no all-degree vanishing. Native QPA supplies algebra products,
presentations, syzygies, derivation kernels, and comparison liftings.
"""

import qpa
import json
import time
import signal
import resource
from pathlib import Path
from importlib.metadata import version
import argparse
import sys
import hashlib
from datetime import datetime
from collections import deque

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument(
    "--output-dir",
    type=Path,
    default=Path("data/auslander-reiten-counterexample/arc-modular-seed"),
)
ap.add_argument("--timeout", type=int, default=300)
args = ap.parse_args()
args.output_dir.mkdir(parents=True, exist_ok=True)
signal.alarm(args.timeout)
resource.setrlimit(resource.RLIMIT_AS, (10 * 1024**3,) * 2)
start = time.monotonic()


def log(*v):
    print(round(time.monotonic() - start, 3), *v, flush=True)


k = qpa.Field.extension(2, 6)
q = k.primitive_element()
zero = k.element(0)
one = k.element(1)
linear = qpa.PathAlgebra(k, qpa.Quiver(["v"], []))


def space(n):
    return linear.module_from_matrices([n], [])


def scalar(c):
    return c.numerator if c.denominator == "1" else c.numerator + "/" + c.denominator


p = qpa.PathAlgebra(
    k, qpa.Quiver(["e", "f"], [("e", "e", "x"), ("e", "f", "u"), ("f", "e", "t")])
)
x, u, t = [p.generator(s) for s in ["x", "u", "t"]]
C = p.quotient(
    [
        x * x,
        u * t * u - (x * u).scale_left((q + one)),
        t * u * t - (t * x).scale_left((q * (q + one))),
    ]
)
assert C.dimension() == "10"
e, f, x, u, t = [C.generator(s) for s in ["e", "f", "x", "u", "t"]]
cbase = [
    e,
    f,
    x,
    u * t - x.scale_left(q),
    u * t * x,
    u,
    x * u,
    t,
    t * x,
    (t * u).scale_left((one / (q + one))),
]
par = [0, 0, 1, 1, 0, 0, 1, 1, 0, 1]
degrees = [0, 0, 2, 2, 4, 1, 3, 1, 3, 2]
ends = [(0, 0), (1, 1), (0, 0), (0, 0), (0, 0), (0, 1), (0, 1), (1, 0), (1, 0), (1, 1)]
cb = C.canonical_basis_object()
cs = space(10)
change = cs.homomorphism_to(cs, [[cb.coefficients(c) for c in cbase]])
assert change.is_isomorphism
cmul = []
for a in cbase:
    row = []
    for b in cbase:
        image = change.preimage_representative(cs.element([cb.coefficients(a * b)]))
        assert image is not None
        row.append(
            [(i, c) for i, c in enumerate(image.basis_coefficients) if not c.is_zero]
        )
    cmul.append(row)
log("native C table ready")
reps = [(0, 0), (0, 1), (1, 1)]
selection = []
for i in range(10):
    for j in range(10):
        for g in range(2):
            source = (ends[i][0], ends[j][0])
            target = (ends[i][1], ends[j][1]) if not g else (ends[j][1], ends[i][1])
            if source in reps and target in reps:
                selection.append((i, j, g))
assert len(selection) == 116
idx = {v: i for i, v in enumerate(selection)}
table = []
for i, j, g in selection:
    row = []
    for a, b, h in selection:
        if g:
            a, b = b, a
        value = [zero] * 116
        for r, c in cmul[i][a]:
            for t, d in cmul[j][b]:
                assert (r, t, g ^ h) in idx
                value[idx[r, t, g ^ h]] += c * d
        row.append(value)
    table.append(row)
E = qpa.StructureConstantsAlgebra(k, table)
log("modular corner table", E.dimension)

verts = ["ee", "ef", "ff"]
arr = [
    ("ee", "ee", "rho0"),
    ("ee", "ee", "x0"),
    ("ee", "ef", "u0"),
    ("ef", "ee", "t0"),
    ("ef", "ef", "x1"),
    ("ef", "ff", "u1"),
    ("ff", "ef", "t1"),
    ("ff", "ff", "rho2"),
]


def basis_element(triple):
    return E.basis_elements[idx[triple]]


idempotents = [basis_element(v) for v in [(0, 0, 0), (0, 1, 0), (1, 1, 0)]]


def addition(a, b):
    return E.element([c + d for c, d in zip(a.coordinates, b.coordinates)])


gens = [
    addition(basis_element((0, 0, 0)), basis_element((0, 0, 1))),
    basis_element((2, 0, 0)),
    basis_element((0, 5, 0)),
    basis_element((0, 7, 0)),
    basis_element((2, 1, 0)),
    basis_element((5, 1, 0)),
    basis_element((7, 1, 0)),
    addition(basis_element((1, 1, 0)), basis_element((1, 1, 1))),
]
Q = qpa.PathAlgebra(k, qpa.Quiver(verts, arr))
ambient = space(116)


def vec(a):
    return ambient.element([a.coordinates])


def wordpoly(ww):
    a = Q.generator(ww[0])
    for letter in ww[1:]:
        a = a * Q.generator(letter)
    return a


blocks = {(i, j): [] for i in verts for j in verts}
spans = {key: ambient.element_space([]) for key in blocks}
queue = deque()
for v, e in zip(verts, idempotents):
    blocks[v, v] = [(e, [v])]
    spans[v, v] = ambient.element_space([vec(e)])
    queue.append((v, v, e, [v]))
relations = []
while queue:
    source, target, b, ww = queue.popleft()
    for g, (u, v, name) in zip(gens, arr):
        if target != u:
            continue
        product = b * g
        newword = ww + [name]
        if spans[source, v].contains(vec(product)):
            existing = blocks[source, v]
            rows = [a.coordinates for a, w in existing]
            if rows:
                matrix = space(len(rows)).homomorphism_to(ambient, [rows])
                lift = matrix.preimage_representative(vec(product))
                assert lift is not None
                coefficients = lift.basis_coefficients
            else:
                assert product == E.zero()
                coefficients = []
            relation = wordpoly(newword)
            for c, (a, oldword) in zip(coefficients, existing):
                if not c.is_zero:
                    relation -= wordpoly(oldword).scale_left(c)
            relations.append(relation)
        else:
            blocks[source, v].append((product, newword))
            spans[source, v] = ambient.element_space(
                [vec(a) for a, w in blocks[source, v]]
            )
            queue.append((source, v, product, newword))
log("generated corner", sum(map(len, blocks.values())), len(relations))
assert sum(map(len, blocks.values())) == 116
A = Q.quotient(relations)
assert int(A.dimension()) == 116
log("native presentation", A.quiver.vertices, A.quiver.arrows, A.cartan_matrix())
images = [a.coordinates for a in idempotents + gens]
vertices = A.quiver.vertices
arrows = A.quiver.arrows
V = space(2)


def action(row):
    a = row[idx[1, 1, 0]]
    b = row[idx[1, 1, 1]]
    return V.homomorphism_to(V, [[[a, b], [b, a]]])


inc = [action(r).image_inclusion() for r in images[: len(vertices)]]
dims = [i.source.dimension for i in inc]
acts = []
for (source, target, name), row in zip(arrows, images[len(vertices) :]):
    i = vertices.index(source)
    j = vertices.index(target)
    if not dims[i] or not dims[j]:
        continue
    f = inc[i].compose(action(row))
    pr, im = f.image_projection_inclusion()
    lift = inc[j].lift_inclusion(im)
    assert lift is not None
    matrix = pr.compose(lift).underlying_linear_matrix()
    acts.append((name, matrix))
U = A.module_from_matrices(dims, acts)
log(
    "induced marked module",
    U.dimension_vector,
    "top",
    U.top().dimension_vector,
    "End",
    len(U.hom_basis_to(U)),
)


def encode(matrices):
    return [[[[*c.coefficients] for c in row] for row in matrix] for matrix in matrices]


def element(e):
    return [
        [[a.name for a in path.walk_or_vertex()], c.coefficients]
        for path, c in (e.representative if hasattr(e, "representative") else e).terms
    ]


profile = []
N = U
for degree in range(5):
    record = {
        "degree": degree,
        "dimension_vector": N.dimension_vector,
        "top": N.top().dimension_vector,
    }
    profile.append(record)
    log(record)
    if degree < 4:
        N = N.nth_syzygy(1)
assert N.dimension_vector == [56, 32, 18] and N.ext1_dimension(N) == 0
result_data = {
    "field": {"prime": 2, "degree": 6, "q": q.coefficients},
    "dimension": 116,
    "vertices": vertices,
    "arrows": arrows,
    "cartan": A.cartan_matrix(),
    "relations": [element(r) for r in A.relations],
    "generator_images": [[c.coefficients for c in row] for row in images],
    "selection": selection,
    "profile": profile,
    "fourth_syzygy_Ext1": 0,
    "U": {"dimension_vector": dims, "actions": encode(U.arrow_matrices)},
    "fourth_syzygy": {
        "dimension_vector": N.dimension_vector,
        "actions": encode(N.arrow_matrices),
    },
}
E = A
vs = vertices
ad = {a: (vs.index(s), vs.index(t)) for s, t, a in arrows}
cb = E.canonical_basis_object()
basis = E.canonical_basis()
ids = [E.generator(v) for v in vs]
variables = []
for a, (s, t) in ad.items():
    for j, b in enumerate(basis):
        if ids[s] * b * ids[t] == b:
            variables.append((a, j))


def word(ww):
    v = E.one()
    for a in ww:
        v *= E.generator(a)
    return v


rels = []
for rel in E.relations:
    rels.append([([a.name for a in path.walk_or_vertex()], c) for path, c in rel.terms])
rows = []
for a, j in variables:
    row = []
    for rel in rels:
        val = E.zero()
        for ww, c in rel:
            for r, b in enumerate(ww):
                if b == a:
                    val += (word(ww[:r]) * basis[j] * word(ww[r + 1 :])).scale_left(c)
        row.extend(cb.coefficients(val))
    rows.append(row)
log("derivation equations", len(rows), len(rows[0]))
der = space(len(rows)).homomorphism_to(space(len(rows[0])), [rows]).kernel_inclusion()
params = der.underlying_linear_matrix()
log("all normalized derivations", len(params))

result_data["derivations"] = {
    "variables": variables,
    "dimension": len(params),
    "parameters": [[c.coefficients for c in row] for row in params],
}
assert len(variables) == 132 and len(params) == 53
deg = {"rho0": 0, "rho2": 0, "x0": 2, "x1": 2, "u0": 1, "t0": 1, "u1": 1, "t1": 1}
bdeg = []
bwords = []
for b in basis:
    terms = b.representative.terms
    assert len(terms) == 1
    ww = [a.name for a in terms[0][0].walk_or_vertex()]
    bwords.append(ww)
    bdeg.append(sum(deg.get(a, 0) for a in ww))
ambient = space(len(variables))
projected = []
for row in params:
    projected.append(
        ambient.element(
            [[c if bdeg[j] == deg[a] else zero for c, (a, j) in zip(row, variables)]]
        )
    )
D = ambient.element_space(projected)
inner = []
for h, d in zip(basis, bdeg):
    if d:
        continue
    if not any(e * h * e == h for e in ids):
        continue
    delta = {a: E.generator(a) * h - h * E.generator(a) for a in ad}
    coeff = {a: cb.coefficients(v) for a, v in delta.items()}
    inner.append(ambient.element([[coeff[a][j] for a, j in variables]]))
inner_space = ambient.element_space(inner)


def linear_rank(vectors):
    return (
        space(len(vectors))
        .homomorphism_to(ambient, [[v.basis_coefficients for v in vectors]])
        .image_inclusion()
        .source.dimension
    )


dim_D = linear_rank(projected)
dim_I = linear_rank(inner)
assert dim_D == 6 and dim_I == 4
assert all(D.contains(v) for v in inner)
log("degree-zero derivations", dim_D, "inner", dim_I)
span = inner_space
chosen = []
for index, v in enumerate(projected):
    if not span.contains(v):
        chosen.append(index)
        inner.append(v)
        span = ambient.element_space(inner)
        delta = {a: E.zero() for a in ad}
        for c, (a, j) in zip(v.basis_coefficients, variables):
            if not c.is_zero:
                delta[a] += basis[j].scale_left(c)
        log(
            "outer representative",
            index,
            {a: str(v) for a, v in delta.items() if not v.is_zero},
        )
log("chosen", chosen)

assert len(chosen) == 2
result_data["degree_zero"] = {
    "dimension": dim_D,
    "inner_dimension": dim_I,
    "indices": chosen,
    "parameters": [
        [c.coefficients for c in projected[j].basis_coefficients] for j in chosen
    ],
}
params = [projected[j].basis_coefficients for j in chosen]
indices = chosen
result = []
M = U.nth_syzygy(2)
log("marked module", M.dimension_vector)
c0 = M.projective_cover()
i0 = c0.kernel_inclusion()
c1 = i0.source.projective_cover()
i1 = c1.kernel_inclusion()
ext = i1.source.ext1(M)
assert ext.dimension == 2
i2 = ext.syzygy_inclusion
cover = i1.source.projective_cover()
c2 = i2.range.homomorphism_to(i1.source, cover.vertex_matrices)
assert c2.is_surjective and i2.compose(c2).is_zero
log("third differential ready")
diffs = [c0, c1.compose(i0), c2.compose(i1)]
complex_M = M.finite_complex(0, diffs)
assert all(complex_M.is_exact_in_degree(j) for j in [-1, 0, 1])


def into(inclusion, mapping):
    mapping = mapping.source.homomorphism_to(inclusion.range, mapping.vertex_matrices)
    proj, image = mapping.image_projection_inclusion()
    factor = inclusion.lift_inclusion(image)
    assert factor is not None
    result = proj.compose(factor)
    assert result.compose(inclusion) == mapping
    return result


log("module and Ext3 representative ready")

for number, row in enumerate(params):
    delta = {a: E.zero() for a in ad}
    for c, (a, j) in zip(row, variables):
        if not c.is_zero:
            delta[a] += basis[j].scale_left(c)
    log("starting tangent", indices[number])
    cache = []

    def tangent(N):
        for original, image in cache:
            if original.is_identical(N):
                return image
        nn = N.dimension_vector
        bb = N.basis_elements()
        off = [0]
        for n in nn:
            off.append(off[-1] + n)
        aa = []
        for (a, (s, t)), R in zip(ad.items(), N.arrow_matrices):
            if not nn[s] or not nn[t]:
                continue
            D = [
                v.act_by(delta[a]).external_representation[t]
                for v in bb[off[s] : off[s + 1]]
            ]
            mm = [[zero] * (2 * nn[t]) for _ in range(2 * nn[s])]
            for i in range(nn[s]):
                for j in range(nn[t]):
                    mm[i][j] = R[i][j]
                    mm[i][nn[t] + j] = D[i][j]
                    mm[nn[s] + i][nn[t] + j] = R[i][j]
            aa.append((a, mm))
        image = E.module_from_matrices([2 * n for n in nn], aa)
        cache.append((N, image))
        return image

    def tangent_map(h):
        source, target = tangent(h.source), tangent(h.range)
        nn = h.source.dimension_vector
        mm = h.range.dimension_vector
        aa = []
        for n, m, R in zip(nn, mm, h.vertex_matrices):
            if not n or not m:
                aa.append([[zero] * max(1, 2 * m) for _ in range(max(1, 2 * n))])
                continue
            mat = [[zero] * (2 * m) for _ in range(2 * n)]
            for i in range(n):
                for j in range(m):
                    mat[i][j] = R[i][j]
                    mat[n + i][m + j] = R[i][j]
            aa.append(mat)
        return source.homomorphism_to(target, aa)

    T = tangent(M)
    ii = []
    pp = []
    for n in M.dimension_vector:
        inc = [[zero] * (2 * n) for _ in range(n)]
        proj = [[zero] * n for _ in range(2 * n)]
        for i in range(n):
            inc[i][n + i] = one
            proj[i][i] = one
        ii.append(inc)
        pp.append(proj)
    inclusion = M.homomorphism_to(T, ii)
    projection = T.homomorphism_to(M, pp)
    log("tangent ready", T.dimension)
    section = projection.left_inverse()
    assert section is not None and section.compose(projection) == M.identity()
    direct = qpa.MatrixModule.direct_sum([M, M])
    projs = direct.direct_sum_projections()
    splitting = projs[0].compose(section).add(projs[1].compose(inclusion))
    assert splitting.is_isomorphism
    retract = splitting.inverse().compose(projs[1])
    assert (
        inclusion.compose(retract) == M.identity() and section.compose(retract).is_zero
    )
    log("split marked extension")
    td = [tangent_map(d) for d in diffs]
    TC = T.finite_complex(0, td)
    assert all(TC.is_exact_in_degree(j) for j in [-1, 0, 1])
    log("tangent complex ready")
    comparison = section.comparison_lifting(complex_M, TC)
    omega_section = into(tangent_map(i2), i2.compose(comparison.morphism(2)))
    matrix = []
    for j, b in enumerate(ext.basis):
        transformed = omega_section.compose(tangent_map(b))
        diag = ext.coefficients(transformed.compose(projection))
        offdiag = ext.coefficients(transformed.compose(retract))
        assert diag == [one if r == j else zero for r in range(ext.dimension)]
        matrix.append([c.coefficients for c in offdiag])
    record = {"index": indices[number], "action": matrix}
    log("derivation Ext3 action", record)
    result.append(record)


matrices = [
    [[k.element_from_coefficients(c) for c in row] for row in r["action"]]
    for r in result
]
combined = [[c for matrix in matrices for c in matrix[i]] for i in range(2)]
common = (
    space(2).homomorphism_to(space(2 * len(matrices)), [combined]).kernel_inclusion()
)
assert common.source.dimension == 1
result_data["Ext3"] = {
    "module_dimension_vector": M.dimension_vector,
    "dimension": ext.dimension,
    "actions": result,
    "common_kernel": encode(common.vertex_matrices),
    "basis_maps": [encode(f.vertex_matrices) for f in ext.basis],
}
result_data["_provenance"] = {
    "backend": "qpa-rust",
    "version": version("qpa-rust"),
    "python_version": sys.version.split()[0],
    "date": datetime.now().astimezone().isoformat(),
    "command": sys.argv,
    "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "conventions": "Right modules, row actions, traversal-order paths. GF(64) only.",
}
result_data["complete"] = True
(args.output_dir / "certificate.json").write_text(
    json.dumps(result_data, indent=2) + "\n"
)
log("PASS: finite modular seed and common invariant Ext3 line")
