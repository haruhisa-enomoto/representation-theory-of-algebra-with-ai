"""Bounded diagnostic: both orientations of module tilts, depth six, three seeds.

QPA performs all algebra/module calculations. Vertices in the JSONL output
are path-labelled and may represent isomorphic algebras. No classification
of the whole derived class or result over another field is asserted.
"""

import json

import qpa

f = qpa.Field.prime(5)
arrows = [("1", "2", "a"), ("2", "1", "b"), ("2", "3", "c"), ("3", "2", "d")]
paths2 = [(x[2], y[2]) for x in arrows for y in arrows if x[1] == y[0]]
paths3 = [
    (x[2], y[2], z[2])
    for x in arrows
    for y in arrows
    for z in arrows
    if x[1] == y[0] and y[1] == z[0]
]


def make(mask):
    p = qpa.PathAlgebra(f, qpa.Quiver(["1", "2", "3"], arrows))

    def elem(w):
        v = p.generator(w[0])
        for a in w[1:]:
            v = v * p.generator(a)
        return v

    return p.quotient(
        [elem(w) for j, w in enumerate(paths2) if mask >> j & 1]
        + [elem(w) for w in paths3]
    )


def mutants(A):
    P = A.indecomposable_projectives()
    for i, pi in enumerate(P):
        rest = qpa.MatrixModule.direct_sum(P[:i] + P[i + 1 :])
        approx = pi.minimal_left_add_approximation(rest)
        if not approx.kernel().is_zero:
            continue
        new = approx.cokernel()
        T = qpa.MatrixModule.direct_sum([rest, new])
        assert T.ext1(T).dimension == 0
        E = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
            P[:i] + [new] + P[i + 1 :]
        )
        assert not E.relations_may_be_incomplete
        B = (E.quotient_algebra or E.path_algebra).opposite()
        gd = B.global_dimension_bounded(16)
        assert gd is not None and gd.isdecimal(), (
            "finite tilting step exceeded diagnostic bound"
        )
        yield i, B, int(gd)


from collections import deque

for seed in [12, 14, 27]:
    A = make(seed)
    g = int(A.global_dimension_bounded(5))
    queue = deque([(A, (), g)])
    while queue:
        A, path, g = queue.popleft()
        print(
            json.dumps(
                {
                    "seed": seed,
                    "path": path,
                    "gldim": g,
                    "dimension": int(A.dimension()),
                }
            ),
            flush=True,
        )
        if len(path) == 6:
            continue
        for i, B, gd in mutants(A):
            queue.append((B, path + ("L" + str(i),), gd))
        for i, B, gd in mutants(A.opposite()):
            queue.append((B.opposite(), path + ("R" + str(i),), gd))
