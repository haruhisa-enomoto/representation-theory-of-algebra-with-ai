"""Two-term silting fans of five two-vertex algebras with a local corner.

Exact rational certificates through QPA.  For each algebra the script finds,
by bisection of consecutive rays, rational differentials whose shifted Hom
vanishes on every listed ray and on every pair of consecutive rays.  Such a
list of unimodular cones covering a quadrant is the fan in that quadrant.
Vanishing is a certificate; the bisection only decides where to look.

Run from the repository root:
    uv run python experiments/brick-semibrick-bicompact/verify_corner_fold_glue_fans.py
"""

from __future__ import annotations

from importlib.metadata import version
from pathlib import Path
import random
import sys

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.two_term_complexes_qpa import two_term_shifted_hom_dimension as shifted_hom

FIELD = qpa.Field.rational()


def fold():
    """k<x,a>/(x^3): one loop, corner k[x]/(x^3)."""
    path = qpa.PathAlgebra(FIELD, qpa.Quiver(["s", "h"], [("s", "h", "a"), ("h", "h", "x")]))
    x = path.generator("x")
    return path.quotient([x * x * x])


def glue():
    """k^2 + rad k(1 -> 2 -> 3 -> 4) with the vertices 2,3,4 identified."""
    path = qpa.PathAlgebra(
        FIELD, qpa.Quiver(["s", "h"], [("s", "h", "a"), ("h", "h", "u"), ("h", "h", "v")])
    )
    a, u, v = (path.generator(n) for n in "auv")
    return path.quotient([a * v, u * u, v * u, v * v])


def string():
    """k<x,y,a>/(x^2, y^2, x a y) with x at 1, a: 1 -> 2, y at 2."""
    path = qpa.PathAlgebra(
        FIELD, qpa.Quiver(["1", "2"], [("1", "1", "x"), ("1", "2", "a"), ("2", "2", "y")])
    )
    x, a, y = (path.generator(n) for n in "xay")
    return path.quotient([x * x, y * y, x * a * y])


def glue_four():
    """k^2 + rad k(1 -> 2 -> 3 -> 4 -> 5) with the vertices 2,...,5 identified."""
    path = qpa.PathAlgebra(
        FIELD,
        qpa.Quiver(["s", "h"], [("s", "h", "a"), ("h", "h", "u"), ("h", "h", "v"), ("h", "h", "w")]),
    )
    a, u, v, w = (path.generator(n) for n in "auvw")
    return path.quotient([a * v, a * w, u * u, u * w, v * u, v * v, w * u, w * v, w * w])


def identified():
    """Corner k[t]/(t^4) + k w inside k + n_4, w the matrix unit of shift two at the start.

    Travel-order relations: w t = t^3, t w = 0, w^2 = 0, a w = a t^2.
    """
    path = qpa.PathAlgebra(
        FIELD, qpa.Quiver(["s", "h"], [("s", "h", "a"), ("h", "h", "t"), ("h", "h", "w")])
    )
    a, t, w = (path.generator(n) for n in "atw")
    return path.quotient([t * t * t * t, w * w, t * w, w * t - t * t * t, a * w - a * t * t])


def terms(algebra, projectives, g):
    def summed(sign):
        parts = [p for i, p in enumerate(projectives) for _ in range(max(sign * g[i], 0))]
        return qpa.MatrixModule.direct_sum(parts) if parts else algebra.zero_module()
    return summed(-1), summed(1)


def witness(algebra, projectives, g, rng):
    source, target = terms(algebra, projectives, g)
    basis = source.hom_basis_to(target) or []
    best = None
    for _ in range(12):
        d = source.zero_map_to(target)
        for h in basis:
            d = d + h.scale(FIELD.element(rng.randrange(1, 32)))
        e = shifted_hom(d, d)
        if best is None or e < best[0]:
            best = (e, d)
        if e == 0:
            break
    return best


def quadrant(algebra, start, end, rng, depth=8):
    """Bisect between two unit rays of a mixed quadrant; return rays and certificates."""
    projectives = algebra.indecomposable_projectives()
    found = {}

    def get(g):
        if g not in found:
            found[g] = witness(algebra, projectives, list(g), rng)
        return found[g]

    rays = [start, end]
    for _ in range(depth):
        new, changed = [rays[0]], False
        for u, v in zip(rays, rays[1:]):
            du, dv = get(u)[1], get(v)[1]
            if shifted_hom(du, dv) or shifted_hom(dv, du):
                new.append(tuple(p + q for p, q in zip(u, v)))
                changed = True
            new.append(v)
        rays = new
        if not changed:
            break
    certified = all(get(g)[0] == 0 for g in rays) and all(
        shifted_hom(get(u)[1], get(v)[1]) == 0 and shifted_hom(get(v)[1], get(u)[1]) == 0
        for u, v in zip(rays, rays[1:])
    )
    return rays, certified


# coordinates: (multiplicity of the first projective, of the second), signs as g-vectors
EXPECTED = {
    "fold": [(1, 0), (3, -1), (2, -1), (3, -2), (1, -1), (0, -1)],
    "glue": [(1, 0), (3, -1), (2, -1), (1, -1), (0, -1)],
    "string": [(1, 0), (2, -1), (1, -1), (1, -2), (0, -1)],
    "glue_four": [(1, 0), (4, -1), (3, -1), (2, -1), (1, -1), (0, -1)],
    "identified": [(1, 0), (4, -1), (3, -1), (5, -2), (2, -1), (3, -2), (1, -1), (0, -1)],
}
DIMENSION = {"fold": 7, "glue": 8, "string": 7, "glue_four": 12, "identified": 10}


def main():
    print("engine: qpa-rust", version("qpa-rust"), "; field Q; right modules")
    rng = random.Random(20261128)
    for name, make in (("fold", fold), ("glue", glue), ("string", string),
                       ("glue_four", glue_four), ("identified", identified)):
        algebra = make()
        assert int(algebra.dimension()) == DIMENSION[name], (name, algebra.dimension())
        cartan = [[len(p.hom_basis_to(q) or []) for q in algebra.indecomposable_projectives()]
                  for p in algebra.indecomposable_projectives()]
        mixed, opposite = quadrant(algebra, (1, 0), (0, -1), rng), quadrant(algebra, (0, 1), (-1, 0), rng)
        # one of the two mixed quadrants has zero presentation space; report both
        print(name, "dim", algebra.dimension(), "Hom(P_i,P_j) dims", cartan)
        print("   quadrant (+,-):", mixed)
        print("   quadrant (-,+):", opposite)
        assert mixed[1] and opposite[1], (name, "a listed cone is not certified")
        assert mixed[0] == EXPECTED[name], (name, mixed[0])
        assert opposite[0] == [(0, 1), (-1, 0)], (name, opposite[0])
        print("   chambers in the whole fan:", (len(mixed[0]) - 1) + (len(opposite[0]) - 1) + 2)
    print("all assertions passed")


if __name__ == "__main__":
    main()
