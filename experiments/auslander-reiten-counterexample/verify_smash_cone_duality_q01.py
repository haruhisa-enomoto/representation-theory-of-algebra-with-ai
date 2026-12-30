"""Exact QPA checks for ARC-Q01: suspension, mapping cones, smash products, and End_A(A + M) Koszul duality.

Verifies the five finite families of Section 6 of the note settling ARC-Q01 across Q and GF(2):
    1. Ordinary suspension T_Sigma^ord on (C_2, Z_2) over Q (dim 14: Ext = H*(S^2), Ext(-, T) = Q^4[-2],
       SingHom = H*(S^1)) and on (C_1, N_1) over Q and GF(2) (dim 10: Ext = H*(S^2), SingHom = 0).
    2. Ordinary mapping cones T_cone^ord over Q:
       - id : (C_2, Z_2) -> (C_2, Z_2) (dim 27: Ext = Q[0], Ext(-, T) = Q^3[-2], SingHom = H*(S^1));
       - p_1 : (C_2 x C_2, Z_2 x Z_2) -> (C_2, Z_2) (dim 91, half-smash S^1 v S^2:
         Ext = [1, 1, 1, 0, 0, 0], Ext(-, T) = Q^11[-2], SingHom = H*(S^1 x S^1)).
    3. 5-block zigzag smash product T_wedge^ord:
       - (C_2, Z_2) ^ (C_2, Z_2) over Q (dim 118: Ext = H*(S^2), Ext(-, T) = Q^18[-2], SingHom = H*(S^1 x S^1));
       - (C_1, N_1) ^ (B_{S^2}, S_1) over Q and GF(2) (dim 47: Ext = H*(S^1 ^ S^2) = H*(S^3)).
    4. Exact infinite-grade defect formula for B = End_A(A + M)^op over Q and GF(2):
       - A = k[x]/(x^2), M = k (M* != 0, d = 1, dim Ext^1_A(M, A + M) = 1 -> dim B = 5, Ext^2_B(S, B) = 1);
       - A = C_q (q-sphere algebra, q = 1, 2, 3), M = N_q (d = q, dim Ext^q_{C_q}(N_q, C_q + N_q) = 3 ->
         dim B_q = 2q + 5, Ext^{0..q}_{B_q}(S, B_q) = 0, dim Ext^{q+1}_{B_q}(S, B_q) = 3).
  5. Fibration-side vertex amalgamation B_{1 amalg 2} = B_1 x_k B_2 over Q and GF(2):
     - B_{S^2} x_k B_{S^2} (dim 9: Ext*(S_f, S_f) = k<u_2, v_2>/(u_2^2, v_2^2) -> [1, 0, 2, 0, 2, 0, 2]);
     - B_{S^2} x_k k[x]/(x^2) (dim 6: Ext*(S_f, S_f) = k[u_2]/(u_2^2) amalg_k k[t_1] -> [1, 1, 2, 3, 4, 6, 9]).

Conventions match verify_pushout_mayer_vietoris.py: QPA path products are in traversal order and QPA right
modules encode the note's left modules.
"""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform
import sys

import qpa


def ext_dimensions(source, target, max_deg: int) -> list[int]:
    dims = [source.hom_dimension_to(target)]
    cur = source
    for d in range(1, max_deg + 1):
        if d > 1:
            cur = cur.first_syzygy()
        dims.append(cur.ext1_dimension(target))
    return dims


def singular_self_hom(module, base_shift: int, degrees: list[int]) -> dict[str, int]:
    max_needed = max([base_shift] + [base_shift - n for n in degrees])
    syz = [module]
    for _ in range(max_needed):
        syz.append(syz[-1].first_syzygy())
    out: dict[str, int] = {}
    src = syz[base_shift]
    for n in degrees:
        dst = syz[base_shift - n]
        out[str(n)] = src.hom_dimension_to(dst) - len(
            src.hom_factoring_through_projectives_to(dst)
        )
    return out


def eval_pair(alg, Z, max_ext: int, singular_degrees: list[int] | None = None, base_shift: int = 4) -> dict[str, object]:
    reg = qpa.MatrixModule.direct_sum(alg.indecomposable_projectives())
    out: dict[str, object] = {
        "algebra_dimension": int(alg.dimension()),
        "module_dimension": int(Z.dimension),
        "is_projective": bool(Z.is_projective),
        "endomorphism_dimension": int(Z.hom_dimension_to(Z)),
        f"ext_Z_Z_0_to_{max_ext}": ext_dimensions(Z, Z, max_ext),
        f"ext_Z_reg_0_to_{max_ext}": ext_dimensions(Z, reg, max_ext),
    }
    if singular_degrees is not None:
        out["singular_base_shift"] = base_shift
        out["singular_self_hom"] = singular_self_hom(Z, base_shift, singular_degrees)
    return out


# ---------------------------------------------------------------------------
# Family 1: Ordinary suspension T_Sigma^ord
# ---------------------------------------------------------------------------


def build_suspension_c2(field):
    zero, one, two = field.element(0), field.element(1), field.element(2)
    verts = ["p1", "p2", "u", "v"]
    arrows = [
        ("u", "u", "au"),
        ("v", "v", "av"),
        ("u", "v", "al"),
        ("u", "v", "be"),
        ("p1", "u", "g1"),
        ("p2", "u", "g2"),
    ]
    pa = qpa.PathAlgebra(field, qpa.Quiver(verts, arrows))
    G = {n: pa.generator(n) for _, _, n in arrows}
    rels = [
        G["au"] * G["au"],
        G["av"] * G["av"],
        G["al"] * G["av"] - G["au"] * G["al"],
        G["be"] * G["av"] - (G["au"] * G["be"]).scale_left(two),
        G["g1"] * G["au"],
        G["g1"] * (G["al"] - G["be"]),
        G["g2"] * G["au"],
        G["g2"] * (G["al"] - G["be"]),
    ]
    alg = pa.quotient(rels)
    qa = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    acts = [
        ("au", [[zero]]),
        ("av", [[zero]]),
        ("al", [[one]]),
        ("be", [[one]]),
        ("g1", [[one]]),
        ("g2", [[one]]),
    ]
    Z = qa.right_module_over_path_algebra_with_dimensions([1, 1, 1, 1], acts)
    return eval_pair(alg, Z, 6, [-2, -1, 0, 1, 2, 3], base_shift=5)


def build_suspension_c1_kronecker(field):
    """T_Sigma^ord on the 4-dimensional Kronecker S^1 pair (C_1, N_1) over any field (dim = 10)."""
    zero, one = field.element(0), field.element(1)
    # C_1 = Kronecker 0 => 1 (arrows a, c : 0 -> 1), N_1 = P_0 / (k * a) (dim (1, 1) with a = 0, c = 1).
    verts = ["p1", "p2", "v0", "v1"]
    arrows = [
        ("v0", "v1", "a"),
        ("v0", "v1", "c"),
        ("p1", "v0", "g1"),
        ("p2", "v0", "g2"),
    ]
    pa = qpa.PathAlgebra(field, qpa.Quiver(verts, arrows))
    G = {n: pa.generator(n) for _, _, n in arrows}
    rels = [
        G["g1"] * G["a"],
        G["g2"] * G["a"],
    ]
    alg = pa.quotient(rels)
    qa = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    acts = [
        ("a", [[zero]]),
        ("c", [[one]]),
        ("g1", [[one]]),
        ("g2", [[one]]),
    ]
    Z = qa.right_module_over_path_algebra_with_dimensions([1, 1, 1, 1], acts)
    return eval_pair(alg, Z, 6, [-2, -1, 0, 1, 2, 3], base_shift=4)


# ---------------------------------------------------------------------------
# Family 2: Ordinary mapping cones T_cone^ord
# ---------------------------------------------------------------------------


def build_cone_id_c2(field):
    """Mapping cone of id : (C_2, Z_2) -> (C_2, Z_2) over Q (dim = 1 + 8 + 8 + 2 + 8 = 27)."""
    zero, one, two = field.element(0), field.element(1), field.element(2)
    verts = ["p1", "u2", "v2", "u0", "v0"]
    arrows = [
        ("u2", "u2", "au2"),
        ("v2", "v2", "av2"),
        ("u2", "v2", "al2"),
        ("u2", "v2", "be2"),
        ("u0", "u0", "au0"),
        ("v0", "v0", "av0"),
        ("u0", "v0", "al0"),
        ("u0", "v0", "be0"),
        ("p1", "u0", "g1"),
        ("u2", "u0", "iu"),
        ("v2", "v0", "iv"),
    ]
    pa = qpa.PathAlgebra(field, qpa.Quiver(verts, arrows))
    G = {n: pa.generator(n) for _, _, n in arrows}
    rels = [
        G["au2"] * G["au2"],
        G["av2"] * G["av2"],
        G["al2"] * G["av2"] - G["au2"] * G["al2"],
        G["be2"] * G["av2"] - (G["au2"] * G["be2"]).scale_left(two),
        G["au0"] * G["au0"],
        G["av0"] * G["av0"],
        G["al0"] * G["av0"] - G["au0"] * G["al0"],
        G["be0"] * G["av0"] - (G["au0"] * G["be0"]).scale_left(two),
        G["g1"] * G["au0"],
        G["g1"] * (G["al0"] - G["be0"]),
        G["au2"] * G["iu"] - G["iu"] * G["au0"],
        G["av2"] * G["iv"] - G["iv"] * G["av0"],
        G["al2"] * G["iv"] - G["iu"] * G["al0"],
        G["be2"] * G["iv"] - G["iu"] * G["be0"],
    ]
    alg = pa.quotient(rels)
    qa = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    acts = [
        (n, [[zero if ("au" in n or "av" in n) else one]])
        for _, _, n in arrows
    ]
    Z = qa.right_module_over_path_algebra_with_dimensions([1] * len(verts), acts)
    return eval_pair(alg, Z, 6, [-2, -1, 0, 1, 2, 3], base_shift=5)


def build_cone_proj_c2x2_to_c2(field):
    """Mapping cone of p_1 : (C_2 x C_2, Z_2 x Z_2) -> (C_2, Z_2) (half-smash S^1 v S^2, dim = 91)."""
    zero, one, two = field.element(0), field.element(1), field.element(2)
    verts = ["p1", "uu", "uv", "vu", "vv", "u0", "v0"]
    arrows = []
    for y in ("u", "v"):
        arrows += [
            (f"u{y}", f"u{y}", f"f1_au_{y}"),
            (f"v{y}", f"v{y}", f"f1_av_{y}"),
            (f"u{y}", f"v{y}", f"f1_al_{y}"),
            (f"u{y}", f"v{y}", f"f1_be_{y}"),
        ]
    for x in ("u", "v"):
        arrows += [
            (f"{x}u", f"{x}u", f"f2_au_{x}"),
            (f"{x}v", f"{x}v", f"f2_av_{x}"),
            (f"{x}u", f"{x}v", f"f2_al_{x}"),
            (f"{x}u", f"{x}v", f"f2_be_{x}"),
        ]
    arrows += [
        ("u0", "u0", "au0"),
        ("v0", "v0", "av0"),
        ("u0", "v0", "al0"),
        ("u0", "v0", "be0"),
        ("p1", "u0", "g1"),
        ("uu", "u0", "p1_u"),
        ("vu", "v0", "p1_v"),
    ]
    pa = qpa.PathAlgebra(field, qpa.Quiver(verts, arrows))
    G = {n: pa.generator(n) for _, _, n in arrows}
    rels = []
    for y in ("u", "v"):
        rels += [
            G[f"f1_au_{y}"] * G[f"f1_au_{y}"],
            G[f"f1_av_{y}"] * G[f"f1_av_{y}"],
            G[f"f1_al_{y}"] * G[f"f1_av_{y}"] - G[f"f1_au_{y}"] * G[f"f1_al_{y}"],
            G[f"f1_be_{y}"] * G[f"f1_av_{y}"] - (G[f"f1_au_{y}"] * G[f"f1_be_{y}"]).scale_left(two),
        ]
    for x in ("u", "v"):
        rels += [
            G[f"f2_au_{x}"] * G[f"f2_au_{x}"],
            G[f"f2_av_{x}"] * G[f"f2_av_{x}"],
            G[f"f2_al_{x}"] * G[f"f2_av_{x}"] - G[f"f2_au_{x}"] * G[f"f2_al_{x}"],
            G[f"f2_be_{x}"] * G[f"f2_av_{x}"] - (G[f"f2_au_{x}"] * G[f"f2_be_{x}"]).scale_left(two),
        ]
    specs = [("u", "u", "au"), ("v", "v", "av"), ("u", "v", "al"), ("u", "v", "be")]
    for sx1, tx1, nm1 in specs:
        for sy2, ty2, nm2 in specs:
            rels.append(
                G[f"f1_{nm1}_{sy2}"] * G[f"f2_{nm2}_{tx1}"]
                - G[f"f2_{nm2}_{sx1}"] * G[f"f1_{nm1}_{ty2}"]
            )
    rels += [
        G["au0"] * G["au0"],
        G["av0"] * G["av0"],
        G["al0"] * G["av0"] - G["au0"] * G["al0"],
        G["be0"] * G["av0"] - (G["au0"] * G["be0"]).scale_left(two),
        G["g1"] * G["au0"],
        G["g1"] * (G["al0"] - G["be0"]),
        G["f1_au_u"] * G["p1_u"] - G["p1_u"] * G["au0"],
        G["f1_av_u"] * G["p1_v"] - G["p1_v"] * G["av0"],
        G["f1_al_u"] * G["p1_v"] - G["p1_u"] * G["al0"],
        G["f1_be_u"] * G["p1_v"] - G["p1_u"] * G["be0"],
    ]
    alg = pa.quotient(rels)
    qa = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    acts = [(n, [[zero if ("au" in n or "av" in n) else one]]) for _, _, n in arrows]
    Z = qa.right_module_over_path_algebra_with_dimensions([1] * len(verts), acts)
    return eval_pair(alg, Z, 5, [-2, -1, 0, 1, 2, 3], base_shift=4)


# ---------------------------------------------------------------------------
# Family 3: 5-block zigzag smash product T_wedge^ord
# ---------------------------------------------------------------------------


def build_smash_c2_c2(field):
    """5-block zigzag T_wedge^ord on (C_2, Z_2) ^ (C_2, Z_2) over Q (dim = 118)."""
    zero, one, two = field.element(0), field.element(1), field.element(2)
    verts = ["p1", "uu", "uv", "vu", "vv", "p2", "u1", "v1", "u2", "v2"]
    arrows = []
    for y in ("u", "v"):
        arrows += [
            (f"u{y}", f"u{y}", f"f1_au_{y}"),
            (f"v{y}", f"v{y}", f"f1_av_{y}"),
            (f"u{y}", f"v{y}", f"f1_al_{y}"),
            (f"u{y}", f"v{y}", f"f1_be_{y}"),
        ]
    for x in ("u", "v"):
        arrows += [
            (f"{x}u", f"{x}u", f"f2_au_{x}"),
            (f"{x}v", f"{x}v", f"f2_av_{x}"),
            (f"{x}u", f"{x}v", f"f2_al_{x}"),
            (f"{x}u", f"{x}v", f"f2_be_{x}"),
        ]
    for i in ("1", "2"):
        arrows += [
            (f"u{i}", f"u{i}", f"au{i}"),
            (f"v{i}", f"v{i}", f"av{i}"),
            (f"u{i}", f"v{i}", f"al{i}"),
            (f"u{i}", f"v{i}", f"be{i}"),
        ]
    arrows += [
        ("p1", "u1", "g1"),
        ("p2", "u2", "g2"),
        ("uu", "u1", "p1_u"),
        ("vu", "v1", "p1_v"),
        ("uu", "u2", "p2_u"),
        ("uv", "v2", "p2_v"),
    ]
    pa = qpa.PathAlgebra(field, qpa.Quiver(verts, arrows))
    G = {n: pa.generator(n) for _, _, n in arrows}
    rels = []
    for y in ("u", "v"):
        rels += [
            G[f"f1_au_{y}"] * G[f"f1_au_{y}"],
            G[f"f1_av_{y}"] * G[f"f1_av_{y}"],
            G[f"f1_al_{y}"] * G[f"f1_av_{y}"] - G[f"f1_au_{y}"] * G[f"f1_al_{y}"],
            G[f"f1_be_{y}"] * G[f"f1_av_{y}"] - (G[f"f1_au_{y}"] * G[f"f1_be_{y}"]).scale_left(two),
        ]
    for x in ("u", "v"):
        rels += [
            G[f"f2_au_{x}"] * G[f"f2_au_{x}"],
            G[f"f2_av_{x}"] * G[f"f2_av_{x}"],
            G[f"f2_al_{x}"] * G[f"f2_av_{x}"] - G[f"f2_au_{x}"] * G[f"f2_al_{x}"],
            G[f"f2_be_{x}"] * G[f"f2_av_{x}"] - (G[f"f2_au_{x}"] * G[f"f2_be_{x}"]).scale_left(two),
        ]
    specs = [("u", "u", "au"), ("v", "v", "av"), ("u", "v", "al"), ("u", "v", "be")]
    for sx1, tx1, nm1 in specs:
        for sy2, ty2, nm2 in specs:
            rels.append(
                G[f"f1_{nm1}_{sy2}"] * G[f"f2_{nm2}_{tx1}"]
                - G[f"f2_{nm2}_{sx1}"] * G[f"f1_{nm1}_{ty2}"]
            )
    for i in ("1", "2"):
        rels += [
            G[f"au{i}"] * G[f"au{i}"],
            G[f"av{i}"] * G[f"av{i}"],
            G[f"al{i}"] * G[f"av{i}"] - G[f"au{i}"] * G[f"al{i}"],
            G[f"be{i}"] * G[f"av{i}"] - (G[f"au{i}"] * G[f"be{i}"]).scale_left(two),
            G[f"g{i}"] * G[f"au{i}"],
            G[f"g{i}"] * (G[f"al{i}"] - G[f"be{i}"]),
        ]
    rels += [
        G["f1_au_u"] * G["p1_u"] - G["p1_u"] * G["au1"],
        G["f1_av_u"] * G["p1_v"] - G["p1_v"] * G["av1"],
        G["f1_al_u"] * G["p1_v"] - G["p1_u"] * G["al1"],
        G["f1_be_u"] * G["p1_v"] - G["p1_u"] * G["be1"],
        G["f2_au_u"] * G["p2_u"] - G["p2_u"] * G["au2"],
        G["f2_av_u"] * G["p2_v"] - G["p2_v"] * G["av2"],
        G["f2_al_u"] * G["p2_v"] - G["p2_u"] * G["al2"],
        G["f2_be_u"] * G["p2_v"] - G["p2_u"] * G["be2"],
    ]
    alg = pa.quotient(rels)
    qa = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    acts = [(n, [[zero if ("au" in n or "av" in n) else one]]) for _, _, n in arrows]
    Z = qa.right_module_over_path_algebra_with_dimensions([1] * len(verts), acts)
    return eval_pair(alg, Z, 5, [-2, -1, 0, 1, 2, 3], base_shift=4)


def build_smash_s1_s2(field):
    """5-block zigzag T_wedge^ord on (C_1, N_1) ^ (B_{S^2}, S_1) over any field (dim = 47, S^1 ^ S^2 = S^3)."""
    zero, one = field.element(0), field.element(1)
    # Factor 1: C_1 on {0, 1} with arrows a, c : 0 -> 1, N_1 = P_0 / (k * a) (dim (1, 1), a = 0, c = 1).
    # Factor 2: B_{S^2} on {1, 2} with s : 1 -> 2, t : 2 -> 1, relation s * t = 0, S_1 at vertex 1 (dim (1, 0)).
    # Product C_1 x B_{S^2} on {x0y1, x0y2, x1y1, x1y2}.
    # Block 4: C_1 on {b4_0, b4_1}. Block 5: B_{S^2} on {b5_1, b5_2}.
    verts = ["p1", "x0y1", "x0y2", "x1y1", "x1y2", "p2", "b4_0", "b4_1", "b5_1", "b5_2"]
    arrows = [
        # Factor 1 x id:
        ("x0y1", "x1y1", "f1_a_1"),
        ("x0y1", "x1y1", "f1_c_1"),
        ("x0y2", "x1y2", "f1_a_2"),
        ("x0y2", "x1y2", "f1_c_2"),
        # id x Factor 2:
        ("x0y1", "x0y2", "f2_s_0"),
        ("x0y2", "x0y1", "f2_t_0"),
        ("x1y1", "x1y2", "f2_s_1"),
        ("x1y2", "x1y1", "f2_t_1"),
        # Block 4 (C_1):
        ("b4_0", "b4_1", "b4_a"),
        ("b4_0", "b4_1", "b4_c"),
        # Block 5 (B_{S^2}):
        ("b5_1", "b5_2", "b5_s"),
        ("b5_2", "b5_1", "b5_t"),
        # Corners:
        ("p1", "b4_0", "g1"),
        ("p2", "b5_1", "g2"),
        ("x0y1", "b4_0", "p1_0"),
        ("x1y1", "b4_1", "p1_1"),
        ("x0y1", "b5_1", "p2_1"),
        ("x0y2", "b5_2", "p2_2"),
    ]
    pa = qpa.PathAlgebra(field, qpa.Quiver(verts, arrows))
    G = {n: pa.generator(n) for _, _, n in arrows}
    rels = [
        # Factor 2 s * t = 0:
        G["f2_s_0"] * G["f2_t_0"],
        G["f2_s_1"] * G["f2_t_1"],
        # Product commutativity:
        G["f1_a_1"] * G["f2_s_1"] - G["f2_s_0"] * G["f1_a_2"],
        G["f1_c_1"] * G["f2_s_1"] - G["f2_s_0"] * G["f1_c_2"],
        G["f1_a_2"] * G["f2_t_1"] - G["f2_t_0"] * G["f1_a_1"],
        G["f1_c_2"] * G["f2_t_1"] - G["f2_t_0"] * G["f1_c_1"],
        # Block 5 s * t = 0:
        G["b5_s"] * G["b5_t"],
        # g1 -> N_1 = P_0 / (k * a) on block 4; g2 -> S_1 on block 5:
        G["g1"] * G["b4_a"],
        G["g2"] * G["b5_s"],
        # p1 intertwines factor 1 with block 4:
        G["f1_a_1"] * G["p1_1"] - G["p1_0"] * G["b4_a"],
        G["f1_c_1"] * G["p1_1"] - G["p1_0"] * G["b4_c"],
        # p2 intertwines factor 2 with block 5:
        G["f2_s_0"] * G["p2_2"] - G["p2_1"] * G["b5_s"],
        G["f2_t_0"] * G["p2_1"] - G["p2_2"] * G["b5_t"],
    ]
    alg = pa.quotient(rels)
    qa = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    dims_map = {
        "p1": 1,
        "x0y1": 1,
        "x0y2": 0,
        "x1y1": 1,
        "x1y2": 0,
        "p2": 1,
        "b4_0": 1,
        "b4_1": 1,
        "b5_1": 1,
        "b5_2": 0,
    }
    dims = [dims_map[v] for v in verts]
    acts = [
        ("f1_a_1", [[zero]]),
        ("f1_c_1", [[one]]),
        ("b4_a", [[zero]]),
        ("b4_c", [[one]]),
        ("g1", [[one]]),
        ("g2", [[one]]),
        ("p1_0", [[one]]),
        ("p1_1", [[one]]),
        ("p2_1", [[one]]),
    ]
    Z = qa.right_module_over_path_algebra_with_dimensions(dims, acts)
    return eval_pair(alg, Z, 5, None)


# ---------------------------------------------------------------------------
# Family 4: Infinite-grade defect theorem on B = End_A(A + M)^op
# ---------------------------------------------------------------------------


def check_defect_dual_numbers(field):
    """A = k[x]/(x^2), M = k (M* = k != 0, d = 1, Ext^1_A(M, A + M) = k):
    B = End_A(A + k)^op = k(e <-> f)/(alpha * beta = 0) (dim 5), S at f has Ext^2_B(S, B) = k.
    """
    pa_a = qpa.PathAlgebra(field, qpa.Quiver(["e"], [("e", "e", "x")]))
    gx = pa_a.generator("x")
    alg_a = pa_a.quotient([gx * gx])
    qa_a = qpa.QuiverAlgebra.from_quotient_algebra(alg_a)
    m_mod = qa_a.right_module_over_path_algebra_with_dimensions([1], [("x", [[field.element(0)]])])
    reg_a = qpa.MatrixModule.direct_sum(alg_a.indecomposable_projectives())

    # B = End_A(A + k)^op: vertices e, f; arrows al : f -> e (inclusion k -> k[x]/(x^2), x |-> x),
    # be : e -> f (projection k[x]/(x^2) ->> k). Composition f -> e -> f is 0 (al * be = 0 in QPA traversal order),
    # while e -> f -> e is x (be * al = x, automatically x^2 = be * al * be * al = 0!).
    pa_b = qpa.PathAlgebra(field, qpa.Quiver(["e", "f"], [("f", "e", "al"), ("e", "f", "be")]))
    gal, gbe = pa_b.generator("al"), pa_b.generator("be")
    alg_b = pa_b.quotient([gal * gbe])
    qa_b = qpa.QuiverAlgebra.from_quotient_algebra(alg_b)
    s_mod = qa_b.right_module_over_path_algebra_with_dimensions([0, 1], [])
    reg_b = qpa.MatrixModule.direct_sum(alg_b.indecomposable_projectives())

    return {
        "dim_A": int(alg_a.dimension()),
        "ext_M_A_0_to_4": ext_dimensions(m_mod, reg_a, 4),
        "ext_M_M_0_to_4": ext_dimensions(m_mod, m_mod, 4),
        "dim_B": int(alg_b.dimension()),
        "ext_S_B_0_to_4": ext_dimensions(s_mod, reg_b, 4),
        "ext_S_S_0_to_6": ext_dimensions(s_mod, s_mod, 6),
    }


def check_defect_cq_spheres(field, q: int):
    """A = C_q (dim 2q + 2), M = N_q = P_0 / (k * a_1) (d = q, dim Ext^q_{C_q}(N_q, C_q + N_q) = 2 + 1 = 3):
    B_q = End_{C_q}(C_q + N_q)^op (dim 2q + 5), S at f has Ext^{0..q}_{B_q}(S, B_q) = 0 and dim Ext^{q+1} = 3.
    """
    zero, one = field.element(0), field.element(1)
    verts_a = [str(i) for i in range(q + 1)]
    arrows_a = [(str(i - 1), str(i), f"a_{i}") for i in range(1, q + 1)] + [("0", str(q), "c")]
    pa_a = qpa.PathAlgebra(field, qpa.Quiver(verts_a, arrows_a))
    Ga = {n: pa_a.generator(n) for _, _, n in arrows_a}
    rels_a = [Ga[f"a_{i}"] * Ga[f"a_{i+1}"] for i in range(1, q)]
    alg_a = pa_a.quotient(rels_a)
    qa_a = qpa.QuiverAlgebra.from_quotient_algebra(alg_a)
    dims_nq = [1 if i in (0, q) else 0 for i in range(q + 1)]
    acts_nq = [("a_1", [[zero]]), ("c", [[one]])] if q == 1 else [("c", [[one]])]
    nq = qa_a.right_module_over_path_algebra_with_dimensions(dims_nq, acts_nq)
    reg_a = qpa.MatrixModule.direct_sum(alg_a.indecomposable_projectives())

    # B_q = End_{C_q}(C_q + N_q)^op: Hom_{C_q}(N_q, C_q) = 0, Hom_{C_q}(C_q, N_q) = N_q (dim 2, spanned by g and g * c).
    verts_b = ["f"] + verts_a
    arrows_b = [("f", "0", "g")] + arrows_a
    pa_b = qpa.PathAlgebra(field, qpa.Quiver(verts_b, arrows_b))
    Gb = {n: pa_b.generator(n) for _, _, n in arrows_b}
    rels_b = [Gb["g"] * Gb["a_1"]] + [Gb[f"a_{i}"] * Gb[f"a_{i+1}"] for i in range(1, q)]
    alg_b = pa_b.quotient(rels_b)
    qa_b = qpa.QuiverAlgebra.from_quotient_algebra(alg_b)
    s_mod = qa_b.right_module_over_path_algebra_with_dimensions([1] + [0] * (q + 1), [])
    reg_b = qpa.MatrixModule.direct_sum(alg_b.indecomposable_projectives())

    return {
        "q": q,
        "dim_Cq": int(alg_a.dimension()),
        "ext_Nq_Cq": ext_dimensions(nq, reg_a, q + 2),
        "ext_Nq_Nq": ext_dimensions(nq, nq, q + 2),
        "dim_Bq": int(alg_b.dimension()),
        "ext_S_Bq": ext_dimensions(s_mod, reg_b, q + 2),
    }


# ---------------------------------------------------------------------------
# Family 5: Fibration-side vertex amalgamation B_1 x_k B_2 -> free product L_1 amalg_k L_2
# ---------------------------------------------------------------------------


def check_amalgamated_loop_algebras(field):
    zero = field.element(0)
    # 5a: B_{S^2} x_k B_{S^2} at vertex f (dim = 5 + 5 - 1 = 9)
    pa1 = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["f", "e1", "e2"],
            [("f", "e1", "a1"), ("e1", "f", "b1"), ("f", "e2", "a2"), ("e2", "f", "b2")],
        ),
    )
    G1 = {n: pa1.generator(n) for n in ("a1", "b1", "a2", "b2")}
    # Fiber product B_1 x_k B_2 kills cross products between ker(eps_1) and ker(eps_2) as well as a_i * b_i = 0:
    alg1 = pa1.quotient(
        [
            G1["a1"] * G1["b1"],
            G1["a2"] * G1["b2"],
            G1["b1"] * G1["a2"],
            G1["b2"] * G1["a1"],
        ]
    )
    qa1 = qpa.QuiverAlgebra.from_quotient_algebra(alg1)
    sf1 = qa1.right_module_over_path_algebra_with_dimensions([1, 0, 0], [])

    # 5b: B_{S^2} x_k k[x]/(x^2) at vertex f (dim = 5 + 2 - 1 = 6)
    pa2 = qpa.PathAlgebra(
        field,
        qpa.Quiver(["f", "e1"], [("f", "e1", "a1"), ("e1", "f", "b1"), ("f", "f", "x")]),
    )
    G2 = {n: pa2.generator(n) for n in ("a1", "b1", "x")}
    alg2 = pa2.quotient(
        [
            G2["a1"] * G2["b1"],
            G2["x"] * G2["x"],
            G2["x"] * G2["a1"],
            G2["b1"] * G2["x"],
        ]
    )
    qa2 = qpa.QuiverAlgebra.from_quotient_algebra(alg2)
    sf2 = qa2.right_module_over_path_algebra_with_dimensions([1, 0], [("x", [[zero]])])

    return {
        "Bs2_amalg_Bs2": {
            "algebra_dimension": int(alg1.dimension()),
            "ext_Sf_Sf_0_to_6": ext_dimensions(sf1, sf1, 6),
        },
        "Bs2_amalg_dual_numbers": {
            "algebra_dimension": int(alg2.dimension()),
            "ext_Sf_Sf_0_to_6": ext_dimensions(sf2, sf2, 6),
        },
    }


def main() -> None:
    fq = qpa.Field.rational()
    f2 = qpa.Field.prime(2)

    results = {
        "family1_ordinary_suspension": {
            "C2_over_Q": build_suspension_c2(fq),
            "C1_over_Q": build_suspension_c1_kronecker(fq),
            "C1_over_GF2": build_suspension_c1_kronecker(f2),
        },
        "family2_ordinary_mapping_cones": {
            "cone_id_C2_Q": build_cone_id_c2(fq),
            "cone_proj_C2xC2_to_C2_Q": build_cone_proj_c2x2_to_c2(fq),
        },
        "family3_ordinary_smash_products": {
            "C2_smash_C2_Q": build_smash_c2_c2(fq),
            "S1_smash_S2_Q": build_smash_s1_s2(fq),
            "S1_smash_S2_GF2": build_smash_s1_s2(f2),
        },
        "family4_auslander_defect_theorem": {
            "dual_numbers_Q": check_defect_dual_numbers(fq),
            "dual_numbers_GF2": check_defect_dual_numbers(f2),
            "Cq_spheres_Q": {f"q{q}": check_defect_cq_spheres(fq, q) for q in (1, 2, 3)},
            "Cq_spheres_GF2": {f"q{q}": check_defect_cq_spheres(f2, q) for q in (1, 2, 3)},
        },
        "family5_amalgamated_loop_algebras": {
            "Q": check_amalgamated_loop_algebras(fq),
            "GF2": check_amalgamated_loop_algebras(f2),
        },
    }

    mismatches = []

    def expect(label: str, got, exp) -> None:
        if got != exp:
            mismatches.append({"label": label, "expected": exp, "computed": got})

    # Family 1 assertions
    s_c2 = results["family1_ordinary_suspension"]["C2_over_Q"]
    expect("f1_c2_dim", s_c2["algebra_dimension"], 14)
    expect("f1_c2_ext", s_c2["ext_Z_Z_0_to_6"], [1, 0, 1, 0, 0, 0, 0])
    expect("f1_c2_reg", s_c2["ext_Z_reg_0_to_6"], [0, 0, 4, 0, 0, 0, 0])
    expect("f1_c2_sg", s_c2["singular_self_hom"], {"-2": 0, "-1": 0, "0": 1, "1": 1, "2": 0, "3": 0})

    for fn in ("C1_over_Q", "C1_over_GF2"):
        s_c1 = results["family1_ordinary_suspension"][fn]
        expect(f"f1_{fn}_dim", s_c1["algebra_dimension"], 10)
        expect(f"f1_{fn}_ext", s_c1["ext_Z_Z_0_to_6"], [1, 0, 1, 0, 0, 0, 0])
        expect(f"f1_{fn}_sg", s_c1["singular_self_hom"], {"-2": 0, "-1": 0, "0": 0, "1": 0, "2": 0, "3": 0})

    # Family 2 assertions
    c_id = results["family2_ordinary_mapping_cones"]["cone_id_C2_Q"]
    expect("f2_id_dim", c_id["algebra_dimension"], 27)
    expect("f2_id_ext", c_id["ext_Z_Z_0_to_6"], [1, 0, 0, 0, 0, 0, 0])
    expect("f2_id_reg", c_id["ext_Z_reg_0_to_6"], [0, 0, 3, 0, 0, 0, 0])
    expect("f2_id_sg", c_id["singular_self_hom"], {"-2": 0, "-1": 0, "0": 1, "1": 1, "2": 0, "3": 0})

    c_pr = results["family2_ordinary_mapping_cones"]["cone_proj_C2xC2_to_C2_Q"]
    expect("f2_pr_dim", c_pr["algebra_dimension"], 91)
    expect("f2_pr_ext", c_pr["ext_Z_Z_0_to_5"], [1, 1, 1, 0, 0, 0])
    expect("f2_pr_reg", c_pr["ext_Z_reg_0_to_5"], [0, 0, 11, 0, 0, 0])
    expect("f2_pr_sg", c_pr["singular_self_hom"], {"-2": 0, "-1": 0, "0": 1, "1": 2, "2": 1, "3": 0})

    # Family 3 assertions
    sm_c2 = results["family3_ordinary_smash_products"]["C2_smash_C2_Q"]
    expect("f3_c2_dim", sm_c2["algebra_dimension"], 118)
    expect("f3_c2_ext", sm_c2["ext_Z_Z_0_to_5"], [1, 0, 1, 0, 0, 0])
    expect("f3_c2_reg", sm_c2["ext_Z_reg_0_to_5"], [0, 0, 18, 0, 0, 0])
    expect("f3_c2_sg", sm_c2["singular_self_hom"], {"-2": 0, "-1": 0, "0": 1, "1": 2, "2": 1, "3": 0})

    for fn in ("S1_smash_S2_Q", "S1_smash_S2_GF2"):
        sm_s3 = results["family3_ordinary_smash_products"][fn]
        expect(f"f3_{fn}_dim", sm_s3["algebra_dimension"], 47)
        expect(f"f3_{fn}_ext", sm_s3["ext_Z_Z_0_to_5"], [1, 0, 0, 1, 0, 0])

    # Family 4 assertions
    for fn in ("dual_numbers_Q", "dual_numbers_GF2"):
        dn = results["family4_auslander_defect_theorem"][fn]
        expect(f"f4_{fn}_dimB", dn["dim_B"], 5)
        expect(f"f4_{fn}_extSB", dn["ext_S_B_0_to_4"], [0, 0, 1, 0, 0])
        expect(f"f4_{fn}_extSS", dn["ext_S_S_0_to_6"], [1, 0, 1, 0, 0, 0, 0])

    for fn in ("Cq_spheres_Q", "Cq_spheres_GF2"):
        for q in (1, 2, 3):
            cq = results["family4_auslander_defect_theorem"][fn][f"q{q}"]
            expect(f"f4_{fn}_q{q}_dimB", cq["dim_Bq"], 2 * q + 5)
            exp_sb = [0] * (q + 1) + [3, 0]
            expect(f"f4_{fn}_q{q}_extSB", cq["ext_S_Bq"], exp_sb)

    # Family 5 assertions
    for fn in ("Q", "GF2"):
        am = results["family5_amalgamated_loop_algebras"][fn]
        expect(f"f5_{fn}_1_dim", am["Bs2_amalg_Bs2"]["algebra_dimension"], 9)
        expect(f"f5_{fn}_1_ext", am["Bs2_amalg_Bs2"]["ext_Sf_Sf_0_to_6"], [1, 0, 2, 0, 2, 0, 2])
        expect(f"f5_{fn}_2_dim", am["Bs2_amalg_dual_numbers"]["algebra_dimension"], 6)
        expect(f"f5_{fn}_2_ext", am["Bs2_amalg_dual_numbers"]["ext_Sf_Sf_0_to_6"], [1, 1, 2, 3, 4, 6, 9])

    payload = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "qpa_rust_version": importlib.metadata.version("qpa-rust"),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "fields": ["Q", "GF(2)"],
        "results": results,
        "mismatches": mismatches,
        "all_predictions_confirmed": not mismatches,
    }
    out_path = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "auslander-reiten-counterexample"
        / "smash-cone-duality-q01.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, indent=2) + "\n"
    out_path.write_text(text, encoding="utf-8")
    print(text)
    print("sha256", hashlib.sha256(text.encode("utf-8")).hexdigest(), len(text))
    if mismatches:
        raise SystemExit(f"prediction mismatch: {mismatches}")


if __name__ == "__main__":
    main()
