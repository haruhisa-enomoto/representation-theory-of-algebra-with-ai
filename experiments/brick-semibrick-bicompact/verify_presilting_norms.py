"""Endomorphism dimensions (norms) of rigid two-term complexes in three examples.

Exact rational certificates through QPA.  A class g is accepted as rigid only
when the shifted Hom of an explicit complex with itself vanishes; such a
complex is the rigid object of its class, so all dimensions computed from it
are invariants of the class.

1. double: a two-vertex algebra with 8 chambers whose initial chamber has both
   exchange coefficients equal to 2.
2. square: the square quiver with one zero relation (scalar primitive
   corners).  The ray (1,1,0,-1) has a two-dimensional chain endomorphism ring.
3. index two: R = k[t]/(t^4), S = R + uR with tu = 0 = u^2, arrow bimodule S.
   The classes (4,-3) and (5,-3) next to the class (3,-2) are rigid, of norms 40 and 52.

Run from the repository root:
    uv run python experiments/brick-semibrick-bicompact/verify_presilting_norms.py
"""

from __future__ import annotations

from importlib.metadata import version
from pathlib import Path
import random
import sys

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.two_term_complexes_qpa import (
    two_term_homotopy_endomorphisms,
    two_term_shifted_hom_dimension as shifted_hom,
)

FIELD = qpa.Field.rational()


def algebra(vertices, arrows, relations):
    path = qpa.PathAlgebra(FIELD, qpa.Quiver(vertices, arrows))
    g = {name: path.generator(name) for _, _, name in arrows}
    return path.quotient(relations(g))


def terms(alg, projectives, g):
    def summed(sign):
        parts = [p for i, p in enumerate(projectives) for _ in range(max(sign * g[i], 0))]
        return qpa.MatrixModule.direct_sum(parts) if parts else alg.zero_module()
    return summed(-1), summed(1)


def witness(alg, projectives, g, rng, tries=12):
    source, target = terms(alg, projectives, list(g))
    basis = source.hom_basis_to(target) or []
    best = None
    for _ in range(tries):
        d = source.zero_map_to(target)
        for h in basis:
            d = d + h.scale(FIELD.element(rng.randrange(1, 32)))
        e = shifted_hom(d, d)
        if best is None or e < best[0]:
            best = (e, d)
        if e == 0:
            break
    return best


def cartan(alg):
    P = alg.indecomposable_projectives()
    return [[len(p.hom_basis_to(q) or []) for q in P] for p in P]


def form(g, hom):
    pos = [(i, x) for i, x in enumerate(g) if x > 0]
    neg = [(i, -x) for i, x in enumerate(g) if x < 0]
    value = sum(a * b * hom[i][j] for i, a in pos for j, b in pos)
    value += sum(a * b * hom[i][j] for i, a in neg for j, b in neg)
    return value - sum(a * b * hom[j][i] for i, a in pos for j, b in neg)


def quadrant(alg, start, end, rng, depth=8):
    P = alg.indecomposable_projectives()
    found = {}

    def get(g):
        if g not in found:
            found[g] = witness(alg, P, g, rng)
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
    assert all(get(g)[0] == 0 for g in rays), "a listed class is not rigid"
    assert all(shifted_hom(get(u)[1], get(v)[1]) == 0 and shifted_hom(get(v)[1], get(u)[1]) == 0
               for u, v in zip(rays, rays[1:])), "consecutive rays are not compatible"
    return rays


def double(rng):
    alg = algebra(["1", "2"], [("1", "2", "a"), ("2", "1", "b"), ("2", "2", "x"), ("1", "1", "y")],
                  lambda g: [g["x"] * g["x"], g["y"] * g["y"], g["a"] * g["b"], g["b"] * g["a"],
                             g["x"] * g["b"], g["y"] * g["a"]])
    assert int(alg.dimension()) == 8
    lower = quadrant(alg, (1, 0), (0, -1), rng)
    upper = quadrant(alg, (0, 1), (-1, 0), rng)
    assert lower == [(1, 0), (2, -1), (1, -1), (0, -1)], lower
    assert upper == [(0, 1), (-1, 2), (-1, 1), (-1, 0)], upper
    # neighbours of the chamber of the two projectives across its two walls
    assert tuple(2 * q - p for p, q in zip((1, 0), (0, 1))) == (-1, 2)
    assert tuple(2 * p - q for p, q in zip((1, 0), (0, 1))) == (2, -1)
    hom = cartan(alg)
    print("double: 8 chambers; mutations of P1+P2 give (-1,2) = -e1+2e2 and (2,-1) = 2e1-e2")
    print("   norms of the rays:", {g: form(g, hom) for g in lower + upper})


def square(rng):
    alg = algebra(["1", "2", "3", "4"],
                  [("1", "2", "a"), ("2", "4", "b"), ("1", "3", "c"), ("3", "4", "d")],
                  lambda g: [g["a"] * g["b"]])
    assert int(alg.dimension()) == 9
    hom = cartan(alg)
    assert all(hom[i][i] == 1 for i in range(4)) and max(max(r) for r in hom) == 1
    P = alg.indecomposable_projectives()
    for g in [(1, 1, 0, -1), (1, -1, 0, -1), (1, 0, 0, -1)]:
        e, d = witness(alg, P, g, rng)
        assert e == 0, (g, "not rigid")
        ends = two_term_homotopy_endomorphisms(d)
        chain = ends.chain_endomorphisms.dimension
        radical = len(ends.chain_endomorphisms.radical_basis_matrices)
        assert chain == form(g, hom), (g, chain, form(g, hom))
        print(f"square: class {g}: chain endomorphisms {chain}, radical {radical}, "
              f"modulo homotopy {ends.algebra.dimension}")
        if g != (1, 0, 0, -1):
            assert chain == 2 and radical == 1, (g, chain, radical)


def index_two(rng):
    # travel order: t at 1 (R), s and u at 2 (S), al: 1 -> 2; S-product s.u = 0 is the path u*s
    alg = algebra(["1", "2"], [("1", "1", "t"), ("1", "2", "al"), ("2", "2", "s"), ("2", "2", "u")],
                  lambda g: [g["t"] * g["t"] * g["t"] * g["t"], g["s"] * g["s"] * g["s"] * g["s"],
                             g["u"] * g["u"], g["u"] * g["s"], g["t"] * g["al"] - g["al"] * g["s"]])
    assert int(alg.dimension()) == 20, alg.dimension()
    hom = cartan(alg)
    assert hom == [[4, 0], [8, 8]] or hom == [[4, 8], [0, 8]], hom
    P = alg.indecomposable_projectives()
    rigid = [(1, -1), (4, -3), (5, -3), (2, -1)]
    for g in rigid:
        e, d = witness(alg, P, g, rng, tries=3)
        assert e == 0, (g, "not rigid")
    assert form((3, -2), hom) == 20
    coranks = [witness(alg, P, (3, -2), rng, tries=1)[0] for _ in range(6)]
    assert min(coranks) >= 1
    print("index two: form value at (3,-2):", form((3, -2), hom),
          "; shifted Hom at six random points:", coranks, "(evidence, not a certificate)")
    for g in rigid:
        print(f"   rigid class {g}: norm {form(g, hom)}, norm/|g|^2 = {form(g, hom) / (g[0] - g[1]) ** 2:.3f}")
    assert [form(g, hom) for g in rigid] == [4, 40, 52, 8]


def main():
    print("engine: qpa-rust", version("qpa-rust"), "; field Q; right modules")
    stages = sys.argv[1:] or ["double", "square", "index_two"]
    for name in stages:
        {"double": double, "square": square, "index_two": index_two}[name](random.Random(20261128))
        sys.stdout.flush()
    print("all assertions passed for", ", ".join(stages))


if __name__ == "__main__":
    main()
