"""Stratum Y-orbit-2: triangular pair lifts (extensions of cyclics) over covers.

E = (P_{v1} (+) P_{v2}) / <G1.A1,  G1.B + G2.A2>
i.e. an extension of P_{v2}/A2 (binomial-orbit factor) by P_{v1}/A1
(pure-power drift factor), coupled through B.

Fast filter: dim Ext^1(E, E); deep-profile only rigid hits (Ext^1 = 0)
and record everything else's Ext^1 dimension.

Case list (exact): bases (3,2), (4,2), (3,3); q of order 3, 4, 6, 12 in
GF(13); r = 2 with gradings (1,0), (1,1); generator placements
(v1, v2) in {(0,0), (0,1)}; A1 = x^u pure powers (1 <= u <= s-1);
A2 = x^u' + a y^v' homogeneous binomials (a in {1, 2}); B a path of
length 1 or 2 from v1 ending at end(A2)'s vertex, or the empty slot
(B = 0 excluded: that is the split case, already closed).
"""

from __future__ import annotations

import sys
import time
from itertools import product

sys.path.insert(0, ".")
import qpa

from cover_lib import build_cover, ext_profile, monomial_lift, phi_from_profile

P = 13
Q_BY_ORDER = {3: 3, 4: 5, 6: 4, 12: 2}
SHAPES = [(3, 2), (4, 2), (3, 3)]
GRADINGS = [(1, 0), (1, 1)]
R = 2
DEPTH = 14


def paths_from(cover, r, d1, d2, start, max_len, s, t):
    """All monomial paths (as (label, element, end)) from `start`, length 1..max_len."""

    results = []
    for xs, ys in product(range(s), range(t)):
        length = xs + ys
        if not 1 <= length <= max_len:
            continue
        # path = x^xs then y^ys, starting at `start`
        elt = None
        pos = start
        ok = True
        for _ in range(xs):
            gen = cover.generator(f"x{pos}")
            elt = gen if elt is None else elt * gen
            pos = (pos + d1) % r
        for _ in range(ys):
            gen = cover.generator(f"y{pos}")
            elt = gen if elt is None else elt * gen
            pos = (pos + d2) % r
        if elt is None or elt.is_zero:
            ok = False
        if ok:
            results.append((f"x^{xs}y^{ys}", elt, pos))
    return results


def shifted_monomial(cover, r, d1, d2, start, u, v):
    """x^u y^v as a path starting at `start`; returns (element, end) or None."""

    elt = None
    pos = start
    for _ in range(u):
        gen = cover.generator(f"x{pos}")
        elt = gen if elt is None else elt * gen
        pos = (pos + d1) % r
    for _ in range(v):
        gen = cover.generator(f"y{pos}")
        elt = gen if elt is None else elt * gen
        pos = (pos + d2) % r
    return elt, pos


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "sweep_pairs.tsv"
    field = qpa.Field.prime(P)
    started = time.perf_counter()
    cases = 0
    rigid_hits = 0

    with open(out_path, "w", encoding="utf-8") as out:
        out.write(
            "s\tt\tq_order\td1\td2\tv1\tv2\tA1\tA2\ta\tB\t"
            "dimvec\tindec\text1\tprofile\tphi\n"
        )
        for (s, t), order in product(SHAPES, sorted(Q_BY_ORDER)):
            q_val = Q_BY_ORDER[order]
            for d1, d2 in GRADINGS:
                cover = build_cover(P, s, t, q_val, R, d1, d2)
                projectives = cover.indecomposable_projectives()
                for v1, v2 in [(0, 0), (0, 1)]:
                    p_sum = qpa.MatrixModule.direct_sum(
                        [projectives[v1], projectives[v2]]
                    )
                    inclusions = p_sum.direct_sum_inclusions()
                    gen1 = projectives[v1].minimal_generating_set()[0]
                    gen2 = projectives[v2].minimal_generating_set()[0]

                    for u1 in range(1, s):
                        a1_elt, _ = shifted_monomial(cover, R, d1, d2, v1, u1, 0)
                        col1 = inclusions[0].image(
                            gen1.act_by_quotient_element(a1_elt)
                        )
                        if col1.is_zero:
                            continue
                        for u2, v2p in product(range(1, s), range(1, t)):
                            if (u2 * d1 - v2p * d2) % R != 0:
                                continue
                            x_part, x_end = shifted_monomial(
                                cover, R, d1, d2, v2, u2, 0
                            )
                            y_part, y_end = shifted_monomial(
                                cover, R, d1, d2, v2, 0, v2p
                            )
                            if x_end != y_end:
                                continue
                            for a_c in (1, 2):
                                a2_elt = x_part + y_part.scale_left(
                                    field.element(a_c)
                                )
                                base2 = gen2.act_by_quotient_element(a2_elt)
                                if base2.is_zero:
                                    continue
                                for b_label, b_elt, b_end in paths_from(
                                    cover, R, d1, d2, v1, 2, s, t
                                ):
                                    if b_end != x_end:
                                        continue
                                    col2 = inclusions[1].image(base2) + inclusions[
                                        0
                                    ].image(gen1.act_by_quotient_element(b_elt))
                                    inclusion = p_sum.subrepresentation_inclusion(
                                        [col1, col2]
                                    )
                                    module = inclusion.cokernel()
                                    if module.is_zero or module.is_projective:
                                        continue
                                    ext1_dim = module.ext1(module).dimension
                                    cases += 1
                                    profile_str = "-"
                                    phi_str = "-"
                                    indec = "-"
                                    if ext1_dim == 0:
                                        rigid_hits += 1
                                        prof = ext_profile(module, DEPTH)
                                        profile_str = ",".join(map(str, prof))
                                        phi_str = str(phi_from_profile(prof))
                                        indec = str(module.is_indecomposable)
                                    out.write(
                                        f"{s}\t{t}\t{order}\t{d1}\t{d2}\t"
                                        f"{v1}\t{v2}\tx^{u1}\t"
                                        f"x^{u2}+{a_c}y^{v2p}\t{a_c}\t{b_label}\t"
                                        f"{module.dimension_vector}\t{indec}\t"
                                        f"{ext1_dim}\t{profile_str}\t{phi_str}\n"
                                    )
                                    out.flush()
    print(
        f"{cases} pair cases, {rigid_hits} rigid, "
        f"{time.perf_counter() - started:.1f}s -> {out_path}"
    )


if __name__ == "__main__":
    main()
