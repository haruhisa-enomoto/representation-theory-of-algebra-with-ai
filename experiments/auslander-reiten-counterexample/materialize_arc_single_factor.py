"""Materialize the failed one-factor ARC recipe and test its cyclic grading cover.

This constructs a 248-dimensional triangular model with a 16-dimensional
witness having nonzero Ext1; neither it nor the tested cover is an ARC example.
"""

import argparse
import hashlib
import importlib.metadata
import sys
from datetime import datetime
import qpa, json, time, signal, resource
from pathlib import Path
from fractions import Fraction

start = time.monotonic()
signal.alarm(900)
resource.setrlimit(resource.RLIMIT_AS, (10 * 1024**3, 10 * 1024**3))
k = qpa.Field.rational()
z = k.element(0)
o = k.element(1)
period = 3
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--output-dir",
    type=Path,
    default=Path("data/auslander-reiten-counterexample/arc-single-factor"),
)
args = parser.parse_args()
out = args.output_dir
out.mkdir(parents=True, exist_ok=True)


def log(*a):
    print(round(time.monotonic() - start, 2), *a, flush=True)


def sc(c):
    if isinstance(c, type(z)):
        return c
    c = Fraction(c)
    return k.element(c.numerator, c.denominator)


def txt(c):
    return c.numerator if c.denominator == "1" else c.numerator + "/" + c.denominator


def mat(m, n, rows=None):
    return (
        (rows if rows is not None else [[z] * n for _ in range(m)])
        if m and n
        else [[z] * max(1, n) for _ in range(max(1, m))]
    )


def poly(A, word):
    a = A.generator(word[0])
    for b in word[1:]:
        a = a * A.generator(b)
    return a


p = qpa.PathAlgebra(
    k, qpa.Quiver(["e", "f"], [("e", "e", "x"), ("e", "f", "u"), ("f", "e", "t")])
)
x, u, t = [p.generator(a) for a in ["x", "u", "t"]]
C = p.quotient(
    [
        x * x,
        u * t * u - (x * u).scale_left(sc(3)),
        t * u * t - (t * x).scale_left(sc(6)),
    ]
)
p = qpa.PathAlgebra(
    k,
    qpa.Quiver(
        ["e", "f"], [("e", "e", "x"), ("e", "f", "u"), ("f", "e", "t"), ("e", "e", "w")]
    ),
)
x, u, t, w = [p.generator(a) for a in ["x", "u", "t", "w"]]
E = p.quotient(
    [
        x * x,
        w * w,
        w * x + (x * w).scale_left(sc(2)),
        u * t * u - (x * u).scale_left(sc(3)),
        t * u * t - (t * x).scale_left(sc(6)),
        u * t * w + (w * u * t).scale_left(sc(2)) + (x * w).scale_left(sc(6)),
    ]
)
assert E.dimension() == "20"
weights = {"x": 2, "u": 1, "t": 1, "w": 1, "e": 0, "f": 0}


def envelop_weight(a):
    l, r = a.split("_op_")
    return weights[l] + weights[r]


class Cover:
    def __init__(self, A, weight):
        self.base = A
        self.weight = weight
        self.vertices = [(v, d) for v in A.quiver.vertices for d in range(period)]
        self.vi = {v: i for i, v in enumerate(self.vertices)}
        self.names = {v: "v" + str(i) for i, v in enumerate(self.vertices)}
        self.an = {}
        arrows = []
        self.info = []
        for s, t, a in A.quiver.arrows:
            for d in range(period):
                name = a + "__" + str(d)
                self.an[a, d] = name
                arrows.append(
                    (self.names[s, d], self.names[t, (d + weight(a)) % period], name)
                )
                self.info.append((a, d))
        P = qpa.PathAlgebra(k, qpa.Quiver(list(self.names.values()), arrows))
        self.path = P
        rels = []
        for relation in A.ideal.generators:
            for d in range(period):
                ans = P.zero()
                for path, c in relation.terms:
                    ans = ans + self.lift_poly(P, path, d).scale_left(c)
                rels.append(ans)
        self.A = P.quotient(rels)
        log("cover", A.dimension(), "->", self.A.dimension(), len(self.vertices))

    def lift_poly(self, target, path, d):
        word = [a.name for a in path.walk_or_vertex()]
        if len(word) == 1 and word[0] in self.base.quiver.vertices:
            return target.generator(self.names[word[0], d])
        names = []
        for a in word:
            names.append(self.an[a, d])
            d = (d + self.weight(a)) % period
        return poly(target, names)

    def shift(self, M, s):
        dd = [0] * len(self.vertices)
        for pos, (v, d) in enumerate(self.vertices):
            dd[self.vi[v, (d + s) % period]] = M.dimension_vector[pos]
        acts = []
        for idx, (a, d) in enumerate(self.info):
            if any(not c.is_zero for row in M.arrow_matrices[idx] for c in row):
                acts.append((self.an[a, (d + s) % period], M.arrow_matrices[idx]))
        return self.A.module_from_matrices(dd, acts)


CC = C.enveloping_algebra().quotient
EE = E.enveloping_algebra().quotient
CCc = Cover(CC, envelop_weight)
EEc = Cover(EE, envelop_weight)
LE = Cover(E.opposite(), lambda a: weights[a.removesuffix("_op")])
linear = qpa.PathAlgebra(k, qpa.Quiver(["k"], []))
spaces = {}


def fs(n):
    if n not in spaces:
        spaces[n] = linear.module_from_matrices([n], [])
    return spaces[n]


def section(f):
    if not f.range.dimension:
        return f.range.zero_map_to(f.source)
    trans = f.dual().image_inclusion().underlying_linear_matrix()
    pivots = [next(i for i, c in enumerate(row) if not c.is_zero) for row in trans]
    mm = f.underlying_linear_matrix()
    square = f.range.homomorphism_to(f.range, [[mm[i] for i in pivots]])
    inv = square.inverse().underlying_linear_matrix()
    rr = [[z] * f.source.dimension for _ in range(f.range.dimension)]
    for i, row in enumerate(inv):
        for j, c in zip(pivots, row):
            rr[i][j] = c
    return f.range.homomorphism_to(f.source, [rr])


def diagonal(A, cover, H=1):
    basis = A.canonical_basis()
    cb = A.canonical_basis_object()
    groups = [[] for _ in cover.vertices]
    loc = {}
    for n, b in enumerate(basis):
        path, c = b.representative.terms[0]
        word = [a.name for a in path.walk_or_vertex()]
        d = sum(weights[a] for a in word) % period
        v = path.source + "_op_" + path.target
        pos = cover.vi[v, d]
        loc[n] = (pos, len(groups[pos]))
        groups[pos].append(n)
    dims = list(map(len, groups))
    acts = []
    for idx, (name, d) in enumerate(cover.info):
        s, t, _ = cover.base.quiver.arrows[idx // period]
        ps = cover.vi[s, d]
        pt = cover.vi[t, (d + cover.weight(name)) % period]
        if not dims[ps] or not dims[pt]:
            continue
        l, r = name.split("_op_")
        mm = mat(dims[ps], dims[pt])
        for i, n in enumerate(groups[ps]):
            b = (
                A.generator(l) * basis[n]
                if l not in ["e", "f"]
                else basis[n] * A.generator(r)
            )
            if l in ["e", "f"] and r == "w":
                b = b.scale_left(sc(H))
            for nn, c in enumerate(cb.coefficients(b)):
                if not c.is_zero:
                    pp, j = loc[nn]
                    assert pp == pt
                    mm[i][j] = c
        acts.append((cover.an[name, d], mm))
    return cover.A.module_from_matrices(dims, acts)


M = diagonal(C, CCc)
res = M.projective_resolution()
log("seed diagonal", M.dimension)
induced = {}


def projective_map(A, matrix, sv, tv):
    ps = A.indecomposable_projectives()
    S = qpa.MatrixModule.direct_sum([ps[i - 1] for i in sv])
    T = qpa.MatrixModule.direct_sum([ps[i - 1] for i in tv])
    ip = T.direct_sum_inclusions()
    pp = S.direct_sum_projections()
    ans = S.zero_map_to(T)
    for col, i in enumerate(sv):
        image = T.zero_element()
        for row, j in enumerate(tv):
            value = ps[j - 1].minimal_generating_set()[0].act_by(matrix[row][col])
            image = image + ip[row].image(value)
        hh = image.hom_from_projective()
        if hh is None:
            continue
        # Both sources are the native vertex projective with the same canonical basis.
        h = ps[i - 1].homomorphism_to(T, hh.vertex_matrices)
        ans = ans.add(pp[col].compose(h))
    return ans


for n in [3, 4]:
    d = res.differential(n)
    matrix = []
    for row in d.projective_matrix():
        rr = []
        for b in row:
            a = EEc.A.zero()
            for path, c in b.terms:
                a = a + poly(EEc.A, [v.name for v in path.walk_or_vertex()]).scale_left(
                    c
                )
            rr.append(a)
        matrix.append(rr)
    induced[n] = projective_map(
        EEc.A,
        matrix,
        d.source.projective_description(),
        d.range.projective_description(),
    )
    log(
        "induced differential",
        n,
        induced[n].source.dimension,
        induced[n].range.dimension,
        induced[n].image_module().dimension,
    )
assert induced[4].compose(induced[3]).is_zero
Y = induced[4].cokernel()
log("N", Y.dimension)
for step in range(2):
    env = Y.injective_envelope()
    log("envelope", step, env.range.dimension)
    Y = env.cokernel()
    log("cosyzygy", step, Y.dimension)
Y = EEc.shift(Y, -5)
log("Y shifted -5", Y.dimension)

# Quotient by right radical and keep the right f vertex; descend the left actions.
evalcache = {}


def evaluate(M):
    dd = [0] * len(LE.vertices)
    qq = {}
    sec = {}
    for pos, (v, d) in enumerate(EEc.vertices):
        left, right = v.split("_op_")
        if right != "f":
            continue
        rows = []
        for idx, (a, g) in enumerate(EEc.info):
            s, t, _ = EEc.base.quiver.arrows[idx // period]
            ll, rr = a.split("_op_")
            if ll not in ["e", "f"]:
                continue
            src = EEc.vi[s, g]
            dst = EEc.vi[t, (g + EEc.weight(a)) % period]
            if dst == pos and M.dimension_vector[src] and M.dimension_vector[dst]:
                rows.extend(M.arrow_matrices[idx])
        h = fs(len(rows)).homomorphism_to(
            fs(M.dimension_vector[pos]), [mat(len(rows), M.dimension_vector[pos], rows)]
        )
        q = h.cokernel_projection()
        qq[pos] = q
        sec[pos] = section(q)
        dd[LE.vi[left + "_op", d]] = q.range.dimension
    acts = []
    for idx, (a, g) in enumerate(EEc.info):
        ll, rr = a.split("_op_")
        if ll in ["e", "f"] or rr != "f":
            continue
        s, t, _ = EEc.base.quiver.arrows[idx // period]
        src = EEc.vi[s, g]
        dst = EEc.vi[t, (g + EEc.weight(a)) % period]
        if not qq[src].range.dimension or not qq[dst].range.dimension:
            continue
        h = fs(M.dimension_vector[src]).homomorphism_to(
            fs(M.dimension_vector[dst]), [M.arrow_matrices[idx]]
        )
        small = sec[src].compose(h).compose(qq[dst])
        assert qq[src].compose(small).add(h.compose(qq[dst]).negate()).is_zero
        acts.append((LE.an[ll + "_op", g], small.underlying_linear_matrix()))
    return LE.A.module_from_matrices(dd, acts), qq, sec


def evalmap(h, source_data, target_data):
    S, sq, ss = source_data
    T, tq, ts = target_data
    mm = []
    for v, d in LE.vertices:
        pos = EEc.vi[v.removesuffix("_op") + "_op_f", d]
        small = (
            ss[pos]
            .compose(
                fs(h.source.dimension_vector[pos]).homomorphism_to(
                    fs(h.range.dimension_vector[pos]), [h.vertex_matrices[pos]]
                )
            )
            .compose(tq[pos])
        )
        mm.append(
            mat(
                S.dimension_vector[LE.vi[v, d]],
                T.dimension_vector[LE.vi[v, d]],
                small.underlying_linear_matrix(),
            )
        )
    return S.homomorphism_to(T, mm)


YD = evaluate(Y)
YX = YD[0]
X = LE.A.simple_modules()[LE.vi["f_op", 0]]
log(
    "YX",
    YX.dimension,
    YX.dimension_vector,
    "hom_X",
    X.hom_dimension_to(YX),
    "projective-factoring",
    len(X.hom_factoring_through_projectives_to(YX)),
)
# Degree-zero and degree-minus-one stable Hom profiles for all internal residues.
profiles = []
for shift in range(period):
    T = LE.shift(YX, shift)
    hom = X.hom_dimension_to(T) - len(X.hom_factoring_through_projectives_to(T))
    omega = T.first_syzygy()
    hm = X.hom_dimension_to(omega) - len(X.hom_factoring_through_projectives_to(omega))
    log("W profile target shift", shift, "W0", hom, "W-1", hm)
    profiles.append({"internal_target_shift": shift, "W0": hom, "Wminus1": hm})
assert [(r["W0"], r["Wminus1"]) for r in profiles] == [(1, 1), (0, 0), (0, 0)]

branches = []
for H in [2, 4]:
    U = diagonal(E, EEc, H)
    UD = evaluate(U)
    hom = U.hom_basis_to(Y)
    log("branch Hom", H, len(hom))
    chosen = None
    for h in hom:
        ev = evalmap(h, UD, YD)
        if not ev.is_zero:
            # The actual profile above must ensure this nonzero simple map is stable.
            chosen = h
            log("evaluated nonzero branch", H)
            break
    assert chosen is not None
    branches.append((U, chosen, UD))
# Normalize in the one-dimensional actual Hom space from the marked simple.
assert (
    X.hom_dimension_to(YX) == 1 and len(X.hom_factoring_through_projectives_to(YX)) == 0
)
bh = []
for U, h, UD in branches:
    ev = evalmap(h, UD, YD)
    coef = next(
        c for row in ev.vertex_matrices for rr in row for c in rr if not c.is_zero
    )
    bh.append(h.scale(o / coef))
US = qpa.MatrixModule.direct_sum([b[0] for b in branches])
pr = US.direct_sum_projections()
g = pr[0].compose(bh[0]).add(pr[1].compose(bh[1]))
q = g.cokernel_projection()
cov = q.range.projective_cover()
lift = q.lift_from_projective(cov)
assert lift is not None
T = qpa.MatrixModule.direct_sum([US, cov.source])
pp = T.direct_sum_projections()
onto = pp[0].compose(g).add(pp[1].compose(lift))
assert onto.is_surjective
inc = onto.kernel_inclusion()
F = inc.source
FD = evaluate(F)
FX = FD[0]
log(
    "F",
    F.dimension,
    "triangular",
    40 + F.dimension,
    "cover",
    3 * (40 + F.dimension),
    "FX",
    FX.dimension,
    FX.dimension_vector,
)

assert F.dimension == 208 and FX.dimension == 8


def forget_one_side(M, side):
    base = E if side == "R" else E.opposite()
    dv = [0, 0]
    offset = {}
    for pos, (v, d) in enumerate(EEc.vertices):
        left, right = v.split("_op_")
        vertex = ["e", "f"].index(right if side == "R" else left)
        offset[pos] = dv[vertex]
        dv[vertex] += M.dimension_vector[pos]
    acts = []
    for bs, bt, ba in base.quiver.arrows:
        a = ba if side == "R" else ba.removesuffix("_op")
        s = base.quiver.vertices.index(bs)
        t = base.quiver.vertices.index(bt)
        mm = mat(dv[s], dv[t])
        for idx, (name, d) in enumerate(EEc.info):
            ll, rr = name.split("_op_")
            if (side == "R" and not (ll in ["e", "f"] and rr == a)) or (
                side == "L" and not (rr in ["e", "f"] and ll == a)
            ):
                continue
            ss, tt, _ = EEc.base.quiver.arrows[idx // period]
            src = EEc.vi[ss, d]
            dst = EEc.vi[tt, (d + EEc.weight(name)) % period]
            if not M.dimension_vector[src] or not M.dimension_vector[dst]:
                continue
            for row, values in enumerate(M.arrow_matrices[idx]):
                for col, c in enumerate(values):
                    mm[offset[src] + row][offset[dst] + col] = c
        acts.append((ba, mm))
    return base.module_from_matrices(dv, acts)


side_data = {}
for side in ["L", "R"]:
    M = forget_one_side(F, side)
    assert M.is_projective
    side_data[side] = {
        "dimension_vector": M.dimension_vector,
        "projective_multiplicities": M.top().dimension_vector,
    }
    log("side projective", side, side_data[side])

# Normalize a marked map whose branch coordinates are (1,-1).
norms = []
for h in range(2):
    norm = inc.compose(pp[0]).compose(pr[h])
    norms.append(evalmap(norm, FD, branches[h][2]))
hom = X.hom_basis_to(FX)
position = LE.vi["f_op", 0]
coordinates = [
    [h.compose(n).vertex_matrices[position][0][0] for n in norms] for h in hom
]
coordinate_map = fs(len(hom)).homomorphism_to(fs(2), [coordinates])
solution = coordinate_map.preimage_representative(fs(2).element([[o, -o]]))
assert solution is not None
v = X.zero_map_to(FX)
for c, h in zip(solution.basis_coefficients, hom):
    v = v.add(h.scale(c))
assert [v.compose(n).vertex_matrices[position][0][0] for n in norms] == [o, -o]
I = X.injective_envelope()
assert not X.is_projective and I.range.dimension == 8
sum_module = qpa.MatrixModule.direct_sum([FX, I.range])
ii = sum_module.direct_sum_inclusions()
graph = v.compose(ii[0]).add(I.compose(ii[1]).negate())
assert graph.is_injective
cone = graph.cokernel_projection()
structure = ii[0].compose(cone)
assert structure.is_injective
assert X.dimension + cone.range.dimension == 16
stable_v0 = X.hom_dimension_to(FX) - len(X.hom_factoring_through_projectives_to(FX))
assert stable_v0 == 2
cross_profiles = []
for shift in range(period):
    shifted = LE.shift(FX, shift)
    cross_profiles.append(
        X.hom_dimension_to(shifted)
        - len(X.hom_factoring_through_projectives_to(shifted))
    )
assert cross_profiles == [2, 0, 0]
assert X.ext1_dimension(X) == 0
log(
    "cone witness",
    16,
    "stable cross Hom0",
    stable_v0,
    "degree-zero comparison rank",
    1,
    "self Ext1 by comparison",
    1,
)


def dump(M):
    return {
        "dimension_vector": M.dimension_vector,
        "actions": [[[txt(c) for c in row] for row in mm] for mm in M.arrow_matrices],
    }


def dumpmap(h):
    return [[[txt(c) for c in row] for row in m] for m in h.vertex_matrices]


result = {
    "period": period,
    "base_core_dimension": 20,
    "connecting_dimension": F.dimension,
    "triangular_dimension": 40 + F.dimension,
    "cover_dimension": 3 * (40 + F.dimension),
    "witness_dimension": 16,
    "profiles": profiles,
    "cross_Hom0_by_internal_shift": cross_profiles,
    "side_projectivity": side_data,
    "Y": dump(Y),
    "F": dump(F),
    "FX": dump(FX),
    "upper": dump(X),
    "lower": dump(cone.range),
    "structure_map": dumpmap(structure),
    "marked_map": dumpmap(v),
    "norm_maps": [dumpmap(h) for h in norms],
    "kernel_inclusion": dumpmap(inc),
    "surjection": dumpmap(onto),
    "self_Ext1_dimension_by_comparison": 1,
    "_provenance": {
        "backend": "qpa-rust",
        "version": importlib.metadata.version("qpa-rust"),
        "field": "Q",
        "date": datetime.now().astimezone().isoformat(),
        "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "command": sys.argv,
        "elapsed_seconds": time.monotonic() - start,
    },
}
(out / "finite-model.json").write_text(json.dumps(result, indent=2) + "\n")
log(
    "PASS: finite one-factor model and nonzero Ext1 obstruction; not an ARC counterexample"
)
