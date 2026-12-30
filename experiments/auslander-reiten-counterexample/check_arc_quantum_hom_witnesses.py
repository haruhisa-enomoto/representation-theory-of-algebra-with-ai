"""Native QPA construction of the bounded Hom-module ARC candidates over Q.

Endomorphism multiplication applies the left map and then the right map.
Thus Hom(M,G) is right E and Hom(G,M) is right E^op. Native Hom bases and
composition give every matrix. Native products/spans extract a finite bound
quiver presentation with arrow maps retained. The all-integer self-Ext
pruning is proved separately in the accompanying mathematical note.
"""

import argparse
from collections import deque
from datetime import datetime
from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path
import resource
import signal
import time
import qpa

ap = argparse.ArgumentParser()
ap.add_argument("--indices", type=int, nargs="+", default=[0])
ap.add_argument("--output-dir", type=Path, required=True)
ap.add_argument("--all", action="store_true")
ap.add_argument("--degree", type=int, default=6)
args = ap.parse_args()
assert args.indices in [[0], [0, 1]]
resource.setrlimit(resource.RLIMIT_AS, (8 * 1024**3, 8 * 1024**3))
signal.alarm(900)
start = time.monotonic()
root = args.output_dir
root.mkdir(parents=True, exist_ok=True)
suffix = "-".join(map(str, args.indices))
stream = (root / f"hom-witnesses-{suffix}.jsonl").open("w")
records = []


def emit(**record):
    record["elapsed"] = round(time.monotonic() - start, 3)
    records.append(record)
    row = json.dumps(record)
    print(row, flush=True)
    stream.write(row + "\n")
    stream.flush()


k = qpa.Field.rational()


def sc(x):
    x = Fraction(x)
    return k.element(x.numerator, x.denominator)


p = qpa.PathAlgebra(k, qpa.Quiver(["v"], [("v", "v", t) for t in "xyz"]))
x, y, z = [p.generator(t) for t in "xyz"]
B = p.quotient(
    [
        x * x,
        y * y,
        z * z,
        y * x + (x * y).scale_left(sc(2)),
        z * x + (x * z).scale_left(sc(4)),
        z * y + (y * z).scale_left(sc(2)),
    ]
)
assert int(B.dimension()) == 8 and B.is_selfinjective_algebra()
P = B.indecomposable_projectives()[0]


def line(j):
    w = (
        B.generator("x")
        + B.generator("y").scale_left(sc(Fraction(2) ** j))
        + B.generator("z").scale_left(sc(Fraction(4) ** j))
    )
    return (
        P.minimal_generating_set()[0]
        .act_by(w)
        .hom_from_projective()
        .cokernel_projection()
        .range
    )


pool = {j: line(j) for j in range(-4, 5)}
parts = [P] + [pool[j] for j in args.indices]
G = qpa.MatrixModule.direct_sum(parts)
inc = G.direct_sum_inclusions()
proj = G.direct_sum_projections()
endo = G.endomorphism_algebra()
E = endo.structure_constants_algebra()
eid = [
    E.element(endo.coefficients(q.compose(i).underlying_linear_matrix()))
    for i, q in zip(inc, proj)
]
rad = [E.element(endo.coefficients(m)) for m in endo.radical_basis_matrices]
assert len(rad) == E.dimension - len(parts)
linear = qpa.PathAlgebra(k, qpa.Quiver(["v"], []))
V = linear.module_from_matrices([E.dimension], [])


def vec(a):
    return V.element([a.coordinates])


rad2 = [vec(a * b) for a in rad for b in rad if a * b != E.zero()]
span = V.element_space(rad2)
gens = []
arrows = []
for i in range(len(parts)):
    for j in range(len(parts)):
        for b in rad:
            a = eid[i] * b * eid[j]
            if not span.contains(vec(a)):
                gens.append(a)
                arrows.append((i, j, f"a{len(arrows)}"))
                span = V.element_space(rad2 + [vec(g) for g in gens])
names = ["B"] + [f"M{j}" for j in args.indices]
Q = qpa.PathAlgebra(
    k, qpa.Quiver(names, [(names[i], names[j], a) for i, j, a in arrows])
)
blocks = {(i, j): [] for i in range(len(parts)) for j in range(len(parts))}
spans = {ij: V.element_space([]) for ij in blocks}
queue = deque()
for i, e in enumerate(eid):
    blocks[i, i] = [(e, [names[i]])]
    spans[i, i] = V.element_space([vec(e)])
    queue.append((i, i, e, [names[i]]))


def wordpoly(word):
    f = Q.generator(word[0])
    for a in word[1:]:
        f = f * Q.generator(a)
    return f


rels = []
while queue:
    s, t, b, word = queue.popleft()
    for a, (u, v, name) in zip(gens, arrows):
        if t != u:
            continue
        product = b * a
        newword = word + [name]
        if spans[s, v].contains(vec(product)):
            co = spans[s, v].basis().coefficients(vec(product))
            rebuilt = [k.element(0)] * E.dimension
            rel = wordpoly(newword)
            for c, (old, oldword) in zip(co, blocks[s, v]):
                if not c.is_zero:
                    rebuilt = [u + c * d for u, d in zip(rebuilt, old.coordinates)]
                    rel = rel - wordpoly(oldword).scale_left(c)
            assert rebuilt == product.coordinates, "Native span basis changed order"
            rels.append(rel)
        else:
            blocks[s, v].append((product, newword))
            spans[s, v] = V.element_space([vec(b) for b, _ in blocks[s, v]])
            queue.append((s, v, product, newword))
assert sum(map(len, blocks.values())) == E.dimension
A = Q.quotient(rels)
assert int(A.dimension()) == E.dimension
O = A.opposite()
maps = [
    inc[i]
    .compose(G.endomorphism_from_matrix(endo.matrix_from_coefficients(a.coordinates)))
    .compose(proj[j])
    for a, (i, j, _) in zip(gens, arrows)
]
emit(
    type="setup",
    field="Q",
    qpa=version("qpa-rust"),
    indices=args.indices,
    date=datetime.now().astimezone().isoformat(),
    agent="OpenAI coding agent; constructing subagent /root/char_p",
    dimension=E.dimension,
    arrows=arrows,
    cartan=A.cartan_matrix(),
    complete_presentation=True,
    relation_count=len(rels),
)


def natural(N, precompose):
    # Precomposition: Hom(G,N) over E^op; postcomposition: Hom(N,G) over E.
    hh = [
        T.hom_basis_with_coefficients_to(N)
        if precompose
        else N.hom_basis_with_coefficients_to(T)
        for T in parts
    ]
    dimensions = [h.dimension for h in hh]
    actions = []
    for f, (i, j, name) in zip(maps, arrows):
        if precompose:
            mat = [hh[i].coefficients(f.compose(h)) for h in hh[j].basis]
            arrow = name + "_op"
        else:
            mat = [hh[j].coefficients(h.compose(f)) for h in hh[i].basis]
            arrow = name
        assert all(row is not None for row in mat)
        if any(any(not c.is_zero for c in row) for row in mat):
            actions.append((arrow, mat))
    return (O if precompose else A).module_from_matrices(dimensions, actions)


def profile(M, label):
    record = dict(
        type="case",
        indices=args.indices,
        label=label,
        dimension_vector=M.dimension_vector,
        projective=M.is_projective,
        injective=M.is_injective,
        rows=[],
    )
    if M.is_projective:
        record["result"] = "projective; not a witness"
        emit(**record)
        return
    projs = M.right_acting_algebra.indecomposable_projectives()
    sy = M
    for d in range(1, args.degree + 1):
        vals = sy.ext1_dimensions([M] + projs)
        record["rows"].append(
            dict(
                degree=d,
                syzygy_dimension=sy.dimension,
                self_ext=vals[0],
                regular_ext=vals[1:],
            )
        )
        if any(vals):
            record["result"] = "positive Ext obstruction"
            emit(**record)
            return
        sy = sy.first_syzygy()
        if sy.is_zero:
            record["result"] = "finite projective resolution terminated"
            emit(**record)
            return
    record["result"] = "finite-window survivor; all-degree argument required"
    emit(**record)


for t in range(-4, 5):
    for contra in [True, False]:
        # Inherited orbit formulas exclude other outside indices by an
        # injective 2-space of selfextensions; only construct them on --all.
        exception = (t + 1 in args.indices) if contra else (t - 1 in args.indices)
        if not args.all and t not in args.indices and not exception:
            emit(
                type="theoretical_pruning",
                t=t,
                family="Hom(G,M)" if contra else "Hom(M,G)",
                obstruction="2-dimensional self-Ext1 subspace, also after duality",
            )
            continue
        M = natural(pool[t], contra)
        family = "Hom(G,M)" if contra else "Hom(M,G)"
        profile(M, dict(t=t, family=family, dual=False))
        profile(M.dual(), dict(t=t, family=family, dual=True))
if not args.all:
    cases = [r for r in records if r["type"] == "case"]
    assert len(cases) == (8 if args.indices == [0] else 12)
    assert sum(r["projective"] for r in cases) == 2 * len(args.indices)
    nonprojectives = [r for r in cases if not r["projective"]]
    assert all(r["result"] == "positive Ext obstruction" for r in nonprojectives)
    assert all(any(r["rows"][-1]["regular_ext"]) for r in nonprojectives)
emit(type="done")
