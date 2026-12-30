"""Stratum Y-orbit-1: cyclic homogeneous lifts over Z_r covers of QCI(s,t,q).

Exact finite case list over GF(13):
  base shapes (s,t) in {(2,2), (3,2), (4,2), (3,3)};
  q of multiplicative order 1, 2, 3, 4, 6, 12;
  cover rank r in {2, 3}; gradings (d1,d2) with gcd(d1,d2,r) = 1,
  reduced modulo unit scaling of Z_r;
  w-catalog per grading (homogeneous only):
    pure powers x^u, y^v; monomials x^u y^v;
    binomials x^u + a y^v (a in {1,2});
    mixed binomials x^u + a x^{u'} y^{v'} (a = 1);
    trinomials x^u + y^v + b x^{u'} y^{v'} (b in {1,2}).
Profile depth 16.  Output: TSV, one row per case.
"""

from __future__ import annotations

import sys
import time

sys.path.insert(0, ".")
from cover_lib import (
    algebra_is_selfinjective,
    build_cover,
    cyclic_module,
    ext_profile,
    monomial_lift,
    phi_from_profile,
)

P = 13
Q_BY_ORDER = {1: 1, 2: 12, 3: 3, 4: 5, 6: 4, 12: 2}
SHAPES = [(2, 2), (3, 2), (4, 2), (3, 3)]
DEPTH = 16


def reduced_gradings(r: int) -> list[tuple[int, int]]:
    units = [u for u in range(1, r) if _gcd(u, r) == 1]
    seen: set[tuple[int, int]] = set()
    result = []
    for d1 in range(r):
        for d2 in range(r):
            if _gcd(_gcd(d1, d2), r) != 1:
                continue
            orbit = {((u * d1) % r, (u * d2) % r) for u in units}
            key = min(orbit)
            if key in seen:
                continue
            seen.add(key)
            result.append(key)
    return result


def _gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


def w_catalog(s: int, t: int, r: int, d1: int, d2: int):
    """Yield (label, [(coeff, u, v), ...]) with all terms homogeneous of equal degree."""

    def deg(u: int, v: int) -> int:
        return (u * d1 + v * d2) % r

    monos = [(u, v) for u in range(s) for v in range(t) if (u, v) != (0, 0)]
    for u, v in monos:
        yield f"x^{u}y^{v}", [(1, u, v)]
    for u in range(1, s):
        for v in range(1, t):
            if deg(u, 0) == deg(0, v):
                for a in (1, 2):
                    yield f"x^{u}+{a}y^{v}", [(1, u, 0), (a, 0, v)]
    for u in range(1, s):
        for u2 in range(u):
            for v2 in range(1, t):
                if (u2, v2) != (u, 0) and deg(u, 0) == deg(u2, v2):
                    yield f"x^{u}+x^{u2}y^{v2}", [(1, u, 0), (1, u2, v2)]
    for u in range(1, s):
        for v in range(1, t):
            if deg(u, 0) != deg(0, v):
                continue
            for u2 in range(u):
                for v2 in range(1, t):
                    if (u2, v2) in ((u, 0), (0, v)):
                        continue
                    if deg(u2, v2) == deg(u, 0):
                        for b in (1, 2):
                            yield (
                                f"x^{u}+y^{v}+{b}x^{u2}y^{v2}",
                                [(1, u, 0), (1, 0, v), (b, u2, v2)],
                            )


def build_w(cover, field, r, d1, d2, terms):
    total = None
    for coeff, u, v in terms:
        mono, _ = monomial_lift(cover, r, d1, d2, u, v)
        piece = mono if coeff == 1 else mono.scale_left(field.element(coeff))
        total = piece if total is None else total + piece
    return total


def main() -> None:
    import qpa

    out_path = sys.argv[1] if len(sys.argv) > 1 else "sweep_cyclic.tsv"
    only_pilot = "--pilot" in sys.argv

    field = qpa.Field.prime(P)
    rows = []
    started = time.perf_counter()
    cases = 0

    shapes = SHAPES[:1] if only_pilot else SHAPES
    orders = [12] if only_pilot else sorted(Q_BY_ORDER)
    ranks = [2] if only_pilot else [2, 3]

    with open(out_path, "w", encoding="utf-8") as out:
        out.write(
            "s\tt\tq_order\tq\tr\td1\td2\tw\tselfinj\tM_dimvec\tM_dim\t"
            "indec\tprojective\tprofile\tphi\telapsed_s\n"
        )
        for s, t in shapes:
            for order in orders:
                q_val = Q_BY_ORDER[order]
                for r in ranks:
                    for d1, d2 in reduced_gradings(r):
                        cover = build_cover(P, s, t, q_val, r, d1, d2)
                        selfinj = algebra_is_selfinjective(cover)
                        for label, terms in w_catalog(s, t, r, d1, d2):
                            case_start = time.perf_counter()
                            w = build_w(cover, field, r, d1, d2, terms)
                            lift = cyclic_module(cover, w)
                            if lift is None:
                                continue
                            module = lift.module
                            if module.is_zero or module.is_projective:
                                row = (
                                    f"{s}\t{t}\t{order}\t{q_val}\t{r}\t{d1}\t{d2}\t"
                                    f"{label}\t{int(selfinj)}\t"
                                    f"{module.dimension_vector}\t{module.dimension}\t"
                                    f"-\t{int(module.is_projective)}\t-\t-\t"
                                    f"{time.perf_counter() - case_start:.2f}\n"
                                )
                                out.write(row)
                                continue
                            profile = ext_profile(module, DEPTH)
                            phi = phi_from_profile(profile)
                            indec = module.is_indecomposable
                            elapsed = time.perf_counter() - case_start
                            out.write(
                                f"{s}\t{t}\t{order}\t{q_val}\t{r}\t{d1}\t{d2}\t"
                                f"{label}\t{int(selfinj)}\t"
                                f"{module.dimension_vector}\t{module.dimension}\t"
                                f"{indec}\t0\t"
                                f"{','.join(map(str, profile))}\t"
                                f"{phi if phi is not None else 'inf'}\t"
                                f"{elapsed:.2f}\n"
                            )
                            out.flush()
                            cases += 1
    print(f"{cases} profiled cases in {time.perf_counter() - started:.1f}s -> {out_path}")


if __name__ == "__main__":
    main()
