"""Exact QPA checks of the Mayer-Vietoris triangle for a pushout of module pairs.

Note: threads/auslander-reiten-counterexample/notes/
2026-12-10-075348-a-mayer-vietoris-triangle-for-gluing-module-pairs-along-exact-functors.md

Input pair.  The circle pair (C_q, Z_q): C_q = M_h(Q[a]/(a^2)) is the mapping torus of
the dual numbers for the twist a |-> q a (dimension 8), Z_q = (Q, Q, 1, 1).

Gluing.  Two copies of (C_q, Z_q) are glued along the exact functors U |-> e_u U

  * to the point A_0 = Q               (cases figure_eight_q2, glued_q1), or
  * to the dual numbers A_0 = Q[a]/(a^2) (case over_dual_numbers_q2).

The glued algebra T has the two circle quivers, one new vertex w (with a loop a_w,
a_w^2 = 0, in the second gluing) and one arrow g_i : u_i -> w from each circle, with
relations a_{u_i} g_i = g_i a_w in the second gluing and no new relations in the first.
The module is Z = (Z_q, Z_q, Q; 1, 1).

Predictions of the note (E ordinary, S singular self-maps, R = RHom(Z, T)):

  figure_eight_q2:       E = 1,2,0,...      S = 2,2 in degrees 0,1      R = 9 in degree 1
  glued_q1:              E = 1,4,4,4,...                                 R = 9 in degree 1
  over_dual_numbers_q2:  E = 1,2,1,1,1,...  S = 1,1,2,2,1,1 in -2..3     R = 7 in degree 1

Conventions as in verify_mapping_torus_join_and_cones.py: QPA right modules encode the
left modules of the note, and a path product is written in traversal order.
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

FIELD = qpa.Field.rational()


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


def circle_arrows(i: str):
    return [
        (f"u{i}", f"u{i}", f"au{i}"),
        (f"v{i}", f"v{i}", f"av{i}"),
        (f"u{i}", f"v{i}", f"al{i}"),
        (f"u{i}", f"v{i}", f"be{i}"),
    ]


def circle_relations(G, i: str, q):
    au, av, al, be = G[f"au{i}"], G[f"av{i}"], G[f"al{i}"], G[f"be{i}"]
    return [au * au, av * av, al * av - au * al, be * av - (au * be).scale_left(q)]


def build(verts, arrows, relations_fn, singular_degrees):
    zero, one = FIELD.element(0), FIELD.element(1)
    pa = qpa.PathAlgebra(FIELD, qpa.Quiver(verts, arrows))
    G = {n: pa.generator(n) for _, _, n in arrows}
    alg = pa.quotient(relations_fn(G))
    qa = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    acts = [(n, [[zero if n.startswith("a") and n[1] in "uvw" else one]]) for _, _, n in arrows]
    Z = qa.right_module_over_path_algebra_with_dimensions([1] * len(verts), acts)
    reg = qpa.MatrixModule.direct_sum(alg.indecomposable_projectives())
    out = {
        "algebra_dimension": int(alg.dimension()),
        "module_dimension": Z.dimension,
        "is_projective": Z.is_projective,
        "endomorphism_dimension": Z.hom_dimension_to(Z),
        "ext_Z_Z_0_to_6": ext_dimensions(Z, Z, 6),
        "ext_Z_reg_0_to_6": ext_dimensions(Z, reg, 6),
    }
    if singular_degrees:
        out["singular_base_shift"] = 5
        out["singular_self_hom"] = singular_self_hom(Z, 5, singular_degrees)
    return out


def circle(q_int: int, singular_degrees):
    q = FIELD.element(q_int)
    return build(["u1", "v1"], circle_arrows("1"), lambda G: circle_relations(G, "1", q), singular_degrees)


def glued(q_int: int, base: str, singular_degrees):
    q = FIELD.element(q_int)
    verts = ["u1", "v1", "u2", "v2", "w"]
    arrows = circle_arrows("1") + circle_arrows("2")
    arrows += [("u1", "w", "g1"), ("u2", "w", "g2")]
    if base == "dual_numbers":
        arrows += [("w", "w", "aw")]

    def relations(G):
        rels = circle_relations(G, "1", q) + circle_relations(G, "2", q)
        if base == "dual_numbers":
            rels += [G["aw"] * G["aw"]]
            rels += [G[f"au{i}"] * G[f"g{i}"] - G[f"g{i}"] * G["aw"] for i in "12"]
        return rels

    return build(verts, arrows, relations, singular_degrees)


def main() -> None:
    results = {
        "circle_q2": circle(2, [-2, -1, 0, 1, 2, 3]),
        "circle_q1": circle(1, []),
        "figure_eight_q2": glued(2, "point", [-2, -1, 0, 1, 2, 3]),
        "glued_q1": glued(1, "point", []),
        "over_dual_numbers_q2": glued(2, "dual_numbers", [-2, -1, 0, 1, 2, 3]),
    }
    expected = {
        "circle_q2": {
            "algebra_dimension": 8,
            "ext_Z_Z_0_to_6": [1, 1, 0, 0, 0, 0, 0],
            "ext_Z_reg_0_to_6": [0, 2, 0, 0, 0, 0, 0],
            "singular_self_hom": {"-2": 0, "-1": 0, "0": 1, "1": 1, "2": 0, "3": 0},
        },
        "circle_q1": {
            "algebra_dimension": 8,
            "ext_Z_Z_0_to_6": [1, 2, 2, 2, 2, 2, 2],
        },
        "figure_eight_q2": {
            "algebra_dimension": 21,
            "ext_Z_Z_0_to_6": [1, 2, 0, 0, 0, 0, 0],
            "ext_Z_reg_0_to_6": [0, 9, 0, 0, 0, 0, 0],
            "singular_self_hom": {"-2": 0, "-1": 0, "0": 2, "1": 2, "2": 0, "3": 0},
        },
        "glued_q1": {
            "algebra_dimension": 21,
            "ext_Z_Z_0_to_6": [1, 4, 4, 4, 4, 4, 4],
        },
        "over_dual_numbers_q2": {
            "algebra_dimension": 22,
            "ext_Z_Z_0_to_6": [1, 2, 1, 1, 1, 1, 1],
            "ext_Z_reg_0_to_6": [0, 7, 0, 0, 0, 0, 0],
            "singular_self_hom": {"-2": 1, "-1": 1, "0": 2, "1": 2, "2": 1, "3": 1},
        },
    }
    mismatches = [
        {"case": c, "key": k, "expected": v, "computed": results[c].get(k)}
        for c, exp in expected.items()
        for k, v in exp.items()
        if results[c].get(k) != v
    ]
    payload = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "qpa_rust_version": importlib.metadata.version("qpa-rust"),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "field": "Q",
        "results": results,
        "expected": expected,
        "mismatches": mismatches,
        "all_predictions_confirmed": not mismatches,
    }
    out_path = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "auslander-reiten-counterexample"
        / "pushout-mayer-vietoris.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, indent=2) + "\n"
    out_path.write_text(text, encoding="utf-8")
    for case, res in results.items():
        print(case, json.dumps(res))
    print("mismatches", json.dumps(mismatches))
    print("sha256", hashlib.sha256(text.encode("utf-8")).hexdigest(), len(text))
    if mismatches:
        raise SystemExit("prediction mismatch")


if __name__ == "__main__":
    main()
