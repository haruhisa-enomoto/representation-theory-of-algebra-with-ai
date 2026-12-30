"""Exact QPA verification of mapping-torus circles, the 156-dim join, and point-cones.

Verifies over Q (via qpa-rust):
1. Mapping-torus circles M_h(Q[a]/(a^2)) (dim 8) and M_h(Q[b]/(b^3)) (dim 12) at q = 2
   (Proposition 7.6 / Claim 251), confirming Ext*(Z, Z) = Q + Q[-1] in degrees 0..6 and
   Ext*(Z, M_h) = Q^2[-1] concentrated purely in degree 1.
2. Their 8-vertex, 156-dimensional join algebra T_156 and 8-dimensional join module X
   (Section 7 check in 2026-12-06-165933), confirming Ext^{0..5}(X, X) = [1, 0, 0, 1, 0, 0]
   and Ext^{0..5}(X, T_156) = [0, 0, 0, 8, 0, 0] (purely in degree 3, matching Proposition 7.4),
   together with stable singular self-Hom of Omega^4 X in degrees -2..3 ([0, 0, 1, 0, 0, 1]).
3. The 8-dimensional point-cone T_8 on (Q[a]/(a^2), Q) (Proposition 8.3 / Claim 259),
   confirming Ext^{0..6}(X_8, X_8) = [1, 0, 0, 0, 0, 0, 0] and
   Ext^{0..6}(X_8, T_8) = [0, 1, 1, 1, 1, 1, 1].
4. The 27-dimensional point-cone T_27 on the circle (M_h(Q[a]/(a^2)), Z_1) (Remark 8.4),
   confirming Ext^{0..5}(X_27, X_27) = [1, 0, 0, 0, 0, 0], Ext^{0..5}(X_27, T_27) = [0, 0, 3, 0, 0, 0],
   and singular self-Hom Hom_{D_sg}(X_27, X_27[n]) = [0, 0, 1, 1, 0] for n = -2, -1, 0, 1, 2.

Conventions: Paper modules are finitely generated left modules (morphisms compose right-to-left).
In QPA, path multiplication p * q is traversal order (first p: u -> v, then q: v -> w), so
keeping arrow directions u -> v makes a left module action v |-> f(v) into a QPA right module
row action v * f = f(v), and left relation g o f = 0 becomes traversal relation f * g = 0.
"""

from __future__ import annotations

from datetime import datetime, timezone
import importlib.metadata
import json
from pathlib import Path
import platform
import sys

import qpa


def ext_dimensions(
    source: qpa.MatrixModule, target: qpa.MatrixModule, max_deg: int
) -> list[int]:
    """Compute [dim Hom(source, target), dim Ext^1, ..., dim Ext^{max_deg}] via QPA syzygies."""
    dims = [source.hom_dimension_to(target)]
    cur = source
    for d in range(1, max_deg + 1):
        if d > 1:
            cur = cur.first_syzygy()
        dims.append(cur.ext1_dimension(target))
    return dims


def singular_self_hom_via_syzygies(
    module: qpa.MatrixModule, base_shift: int, degrees: list[int]
) -> dict[str, int]:
    """Compute dim Hom_{D_sg}(M, M[n]) = dim underline{Hom}(Omega^s M, Omega^{s-n} M)
    once Ext^{>0}(Omega^k M, A) = 0 for all k >= min(s, s - max(degrees)).
    """
    max_needed = max([base_shift] + [base_shift - n for n in degrees])
    syzygies = [module]
    for _ in range(max_needed):
        syzygies.append(syzygies[-1].first_syzygy())
    out: dict[str, int] = {}
    src = syzygies[base_shift]
    for n in degrees:
        dst = syzygies[base_shift - n]
        total_hom = src.hom_dimension_to(dst)
        proj_hom = len(src.hom_factoring_through_projectives_to(dst))
        out[str(n)] = total_hom - proj_hom
    return out


def verify_mapping_torus_circle(trunc_exp: int, q_int: int = 2) -> dict[str, object]:
    """Verify M_h(Q[a]/(a^m)) at h(a) = q * a and Z = (Q, Q, 1, 1)."""
    field = qpa.Field.rational()
    zero = field.element(0)
    one = field.element(1)
    q_sc = field.element(q_int)

    quiver = qpa.Quiver(
        ["u", "v"],
        [("u", "u", "au"), ("v", "v", "av"), ("u", "v", "al"), ("u", "v", "be")],
    )
    pa = qpa.PathAlgebra(field, quiver)
    au, av, al, be = [pa.generator(n) for n in ("au", "av", "al", "be")]

    au_pow = au
    av_pow = av
    for _ in range(trunc_exp - 1):
        au_pow = au_pow * au
        av_pow = av_pow * av

    alg = pa.quotient(
        [
            au_pow,
            av_pow,
            al * av - au * al,
            be * av - (au * be).scale_left(q_sc),
        ]
    )
    qa = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    Z = qa.right_module_over_path_algebra_with_dimensions(
        [1, 1],
        [("au", [[zero]]), ("av", [[zero]]), ("al", [[one]]), ("be", [[one]])],
    )
    reg = qpa.MatrixModule.direct_sum(alg.indecomposable_projectives())
    return {
        "truncation_exponent": trunc_exp,
        "q": q_int,
        "algebra_dimension": alg.dimension(),
        "module_dimension": Z.dimension,
        "is_indecomposable": Z.is_indecomposable,
        "is_projective": Z.is_projective,
        "ext_Z_Z_0_to_6": ext_dimensions(Z, Z, 6),
        "ext_Z_reg_0_to_6": ext_dimensions(Z, reg, 6),
        "singular_self_hom_minus2_to_2": singular_self_hom_via_syzygies(
            Z, 4, [-2, -1, 0, 1, 2]
        ),
    }


def verify_join_156(q_int: int = 2) -> dict[str, object]:
    """Verify the 156-dim join T of M_h(Q[a]/(a^2)) and M_h(Q[b]/(b^3))."""
    field = qpa.Field.rational()
    zero = field.element(0)
    one = field.element(1)
    q_sc = field.element(q_int)

    v1s = ["s1", "u1", "v1"]
    v2s = ["s2", "u2", "v2"]
    verts = [f"{x}_{y}" for x in v1s for y in v2s if not (x == "s1" and y == "s2")]
    arrs1 = [
        ("s1", "u1", "g1"),
        ("u1", "u1", "au"),
        ("v1", "v1", "av"),
        ("u1", "v1", "a1"),
        ("u1", "v1", "b1"),
    ]
    arrs2 = [
        ("s2", "u2", "g2"),
        ("u2", "u2", "bu"),
        ("v2", "v2", "bv"),
        ("u2", "v2", "a2"),
        ("u2", "v2", "b2"),
    ]
    arrows: list[tuple[str, str, str]] = []
    for x, x2, n1 in arrs1:
        for y in v2s:
            if f"{x}_{y}" in verts and f"{x2}_{y}" in verts:
                arrows.append((f"{x}_{y}", f"{x2}_{y}", f"{n1}__{y}"))
    for x in v1s:
        for y, y2, n2 in arrs2:
            if f"{x}_{y}" in verts and f"{x}_{y2}" in verts:
                arrows.append((f"{x}_{y}", f"{x}_{y2}", f"{x}__{n2}"))

    pa = qpa.PathAlgebra(field, qpa.Quiver(verts, arrows))
    G = {name: pa.generator(name) for _, _, name in arrows}
    rels = []
    for y in v2s:
        au_y, av_y = G[f"au__{y}"], G[f"av__{y}"]
        a1_y, b1_y = G[f"a1__{y}"], G[f"b1__{y}"]
        rels += [
            au_y * au_y,
            av_y * av_y,
            a1_y * av_y - au_y * a1_y,
            b1_y * av_y - (au_y * b1_y).scale_left(q_sc),
        ]
        if f"s1_{y}" in verts:
            g1_y = G[f"g1__{y}"]
            rels += [g1_y * au_y, g1_y * a1_y - g1_y * b1_y]
    for x in v1s:
        bu_x, bv_x = G[f"{x}__bu"], G[f"{x}__bv"]
        a2_x, b2_x = G[f"{x}__a2"], G[f"{x}__b2"]
        rels += [
            bu_x * bu_x * bu_x,
            bv_x * bv_x * bv_x,
            a2_x * bv_x - bu_x * a2_x,
            b2_x * bv_x - (bu_x * b2_x).scale_left(q_sc),
        ]
        if f"{x}_s2" in verts:
            g2_x = G[f"{x}__g2"]
            rels += [g2_x * bu_x, g2_x * a2_x - g2_x * b2_x]
    for x, x2, n1 in arrs1:
        for y, y2, n2 in arrs2:
            if f"{x}_{y}" in verts:
                rels.append(
                    G[f"{n1}__{y}"] * G[f"{x2}__{n2}"]
                    - G[f"{x}__{n2}"] * G[f"{n1}__{y2}"]
                )

    alg = pa.quotient(rels)
    qa = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    act = [
        (
            name,
            [
                [
                    zero
                    if any(lp in name for lp in ("au__", "av__", "__bu", "__bv"))
                    else one
                ]
            ],
        )
        for _, _, name in arrows
    ]
    X = qa.right_module_over_path_algebra_with_dimensions([1] * len(verts), act)
    reg = qpa.MatrixModule.direct_sum(alg.indecomposable_projectives())
    return {
        "q": q_int,
        "num_vertices": len(verts),
        "num_arrows": len(arrows),
        "algebra_dimension": alg.dimension(),
        "module_dimension": X.dimension,
        "is_indecomposable": X.is_indecomposable,
        "is_projective": X.is_projective,
        "ext_X_X_0_to_5": ext_dimensions(X, X, 5),
        "ext_X_reg_0_to_5": ext_dimensions(X, reg, 5),
        "singular_self_hom_minus1_to_3": singular_self_hom_via_syzygies(
            X, 6, [-1, 0, 1, 2, 3]
        ),
    }


def verify_point_cones(q_int: int = 2) -> dict[str, object]:
    """Verify Proposition 8.3 (T_8) and Remark 8.4 (T_27)."""
    field = qpa.Field.rational()
    zero = field.element(0)
    one = field.element(1)
    q_sc = field.element(q_int)

    # T_8:
    pa8 = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["p", "c", "d"],
            [("p", "d", "x"), ("c", "d", "y"), ("c", "c", "a"), ("d", "d", "ap")],
        ),
    )
    x8, y8, a8, ap8 = [pa8.generator(n) for n in ("x", "y", "a", "ap")]
    alg8 = pa8.quotient([a8 * a8, ap8 * ap8, y8 * ap8 - a8 * y8, x8 * ap8])
    qa8 = qpa.QuiverAlgebra.from_quotient_algebra(alg8)
    X8 = qa8.right_module_over_path_algebra_with_dimensions(
        [1, 1, 1],
        [("x", [[one]]), ("y", [[one]]), ("a", [[zero]]), ("ap", [[zero]])],
    )
    reg8 = qpa.MatrixModule.direct_sum(alg8.indecomposable_projectives())

    # T_27:
    vp = ["s0", "u0"]
    vc = ["s1", "u1", "v1"]
    verts27 = [f"{x}_{y}" for x in vp for y in vc if not (x == "s0" and y == "s1")]
    ap0 = [("s0", "u0", "g0")]
    ac1 = [
        ("s1", "u1", "g1"),
        ("u1", "u1", "au"),
        ("v1", "v1", "av"),
        ("u1", "v1", "a1"),
        ("u1", "v1", "b1"),
    ]
    arr27: list[tuple[str, str, str]] = []
    for x, x2, n0 in ap0:
        for y in vc:
            if f"{x}_{y}" in verts27 and f"{x2}_{y}" in verts27:
                arr27.append((f"{x}_{y}", f"{x2}_{y}", f"{n0}__{y}"))
    for x in vp:
        for y, y2, n1 in ac1:
            if f"{x}_{y}" in verts27 and f"{x}_{y2}" in verts27:
                arr27.append((f"{x}_{y}", f"{x}_{y2}", f"{x}__{n1}"))
    pa27 = qpa.PathAlgebra(field, qpa.Quiver(verts27, arr27))
    G27 = {name: pa27.generator(name) for _, _, name in arr27}
    rels27 = []
    for x in vp:
        au_x, av_x = G27[f"{x}__au"], G27[f"{x}__av"]
        a1_x, b1_x = G27[f"{x}__a1"], G27[f"{x}__b1"]
        rels27 += [
            au_x * au_x,
            av_x * av_x,
            a1_x * av_x - au_x * a1_x,
            b1_x * av_x - (au_x * b1_x).scale_left(q_sc),
        ]
        if f"{x}_s1" in verts27:
            g1_x = G27[f"{x}__g1"]
            rels27 += [g1_x * au_x, g1_x * a1_x - g1_x * b1_x]
    for x, x2, n0 in ap0:
        for y, y2, n1 in ac1:
            if f"{x}_{y}" in verts27:
                rels27.append(
                    G27[f"{n0}__{y}"] * G27[f"{x2}__{n1}"]
                    - G27[f"{x}__{n1}"] * G27[f"{n0}__{y2}"]
                )
    alg27 = pa27.quotient(rels27)
    qa27 = qpa.QuiverAlgebra.from_quotient_algebra(alg27)
    act27 = [
        (name, [[zero if any(lp in name for lp in ("__au", "__av")) else one]])
        for _, _, name in arr27
    ]
    X27 = qa27.right_module_over_path_algebra_with_dimensions([1] * len(verts27), act27)
    reg27 = qpa.MatrixModule.direct_sum(alg27.indecomposable_projectives())

    return {
        "T_8": {
            "algebra_dimension": alg8.dimension(),
            "module_dimension": X8.dimension,
            "is_indecomposable": X8.is_indecomposable,
            "is_projective": X8.is_projective,
            "ext_X_X_0_to_6": ext_dimensions(X8, X8, 6),
            "ext_X_reg_0_to_6": ext_dimensions(X8, reg8, 6),
        },
        "T_27": {
            "q": q_int,
            "algebra_dimension": alg27.dimension(),
            "module_dimension": X27.dimension,
            "is_indecomposable": X27.is_indecomposable,
            "is_projective": X27.is_projective,
            "ext_X_X_0_to_5": ext_dimensions(X27, X27, 5),
            "ext_X_reg_0_to_5": ext_dimensions(X27, reg27, 5),
            "singular_self_hom_minus2_to_2": singular_self_hom_via_syzygies(
                X27, 5, [-2, -1, 0, 1, 2]
            ),
        },
    }


def main() -> None:
    repo_root = Path(__file__).resolve().parents[2]
    out_path = (
        repo_root
        / "data"
        / "auslander-reiten-counterexample"
        / "mapping-torus-join-and-cones.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)

    payload = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "agent": "Antigravity (Gemini 4 Carbon)",
        "engine": {
            "package": "qpa-rust",
            "version": importlib.metadata.version("qpa-rust"),
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "field": "Q (exact rationals)",
            "module_convention": "Left modules encoded as QPA right modules over A^op (traversal order)",
        },
        "mapping_torus_circles": [
            verify_mapping_torus_circle(2, 2),
            verify_mapping_torus_circle(3, 2),
        ],
        "join_156": verify_join_156(2),
        "point_cones": verify_point_cones(2),
    }

    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
