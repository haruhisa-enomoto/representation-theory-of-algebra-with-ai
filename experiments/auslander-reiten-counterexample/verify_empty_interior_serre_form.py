"""Exact QPA checks of the Serre form of the perfectly factoring self-maps.

Note: threads/auslander-reiten-counterexample/notes/
2026-12-10-093257-the-empty-interior-locus-is-the-isotropic-cone-of-the-pairing-of-perfectly-factoring-maps.md

Statement checked (Proposition 1(c) and Theorem 2 of the note).  For a module Z over a
finite-dimensional algebra A put I(Z,Z) = RHom_A(Z,A) (x)^L_A Z and nu Z = DA (x)^L_A Z.
Then D H^n I(Z,Z) = Hom(Z, nu Z[-n]), and Z has empty interior iff RHom_A(Z, nu Z) = 0.

In all cases below Ext^n_A(Z,A) = 0 for n != 1 (recomputed here), so nu Z = N'[1] with
N' = D Ext^1_A(Z,A), and

    dim H^{1-n} I(Z,Z) = dim Ext^n_A(Z, N')      for n >= 0.

N' is built as the kernel of nu(Omega Z -> P_0), nu = D Hom_A(-,A); this is D of the
cokernel of Hom(P_0,A) -> Hom(Omega Z,A), which is Ext^1_A(Z,A).

Cases: the circle pair (C_q, Z_q) for q = 2 and q = 1, and the two glued pairs of
verify_pushout_mayer_vietoris.py for q = 2 (base point Q, base Q[a]/(a^2)).

Predicted cohomology of I(Z,Z), from claims 74 and 75:

  circle_q2:             I = 0                        Ext^n(Z,N') = 0,0,0,...
  circle_q1:             H^1 = 1, H^n = 2 (n <= 0)    Ext^n(Z,N') = 1,2,2,...
  figure_eight_q2:       I = Q[-1]                    Ext^n(Z,N') = 1,0,0,...
  over_dual_numbers_q2:  H^n = 1 (n <= 1)             Ext^n(Z,N') = 1,1,1,...

The values for q = 2 were derived before the first run.  The row circle_q1 was derived
from claim 74 (return map 1 on I(k,k) over the dual numbers) after an exploratory run
had shown 1,2,2,2,2,2,2.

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
MAX_DEG = 6


def ext_dimensions(source, target, max_deg: int) -> list[int]:
    dims = [source.hom_dimension_to(target)]
    cur = source
    for d in range(1, max_deg + 1):
        if d > 1:
            cur = cur.first_syzygy()
        dims.append(cur.ext1_dimension(target))
    return dims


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


def analyse(verts, arrows, relations_fn):
    zero, one = FIELD.element(0), FIELD.element(1)
    pa = qpa.PathAlgebra(FIELD, qpa.Quiver(verts, arrows))
    G = {n: pa.generator(n) for _, _, n in arrows}
    alg = pa.quotient(relations_fn(G))
    qa = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    acts = [(n, [[zero if n.startswith("a") and n[1] in "uvw" else one]]) for _, _, n in arrows]
    Z = qa.right_module_over_path_algebra_with_dimensions([1] * len(verts), acts)
    reg = qpa.MatrixModule.direct_sum(alg.indecomposable_projectives())
    # N' = D Ext^1(Z,A) = ker( nu(Omega Z) -> nu(P_0) )
    syzygy_inclusion = Z.projective_cover().kernel_inclusion()
    n_prime = syzygy_inclusion.nakayama().kernel()
    return {
        "algebra_dimension": int(alg.dimension()),
        "ext_Z_reg_0_to_6": ext_dimensions(Z, reg, MAX_DEG),
        "ext_Z_Z_0_to_6": ext_dimensions(Z, Z, MAX_DEG),
        "dim_N_prime": n_prime.dimension,
        "ext_Z_N_prime_0_to_6": ext_dimensions(Z, n_prime, MAX_DEG),
    }


def circle(q_int: int):
    q = FIELD.element(q_int)
    return analyse(["u1", "v1"], circle_arrows("1"), lambda G: circle_relations(G, "1", q))


def glued(q_int: int, base: str):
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

    return analyse(verts, arrows, relations)


def main() -> None:
    results = {
        "circle_q2": circle(2),
        "circle_q1": circle(1),
        "figure_eight_q2": glued(2, "point"),
        "over_dual_numbers_q2": glued(2, "dual_numbers"),
    }
    expected = {
        "circle_q2": {
            "algebra_dimension": 8,
            "ext_Z_reg_0_to_6": [0, 2, 0, 0, 0, 0, 0],
            "dim_N_prime": 2,
            "ext_Z_N_prime_0_to_6": [0, 0, 0, 0, 0, 0, 0],
        },
        "circle_q1": {
            "algebra_dimension": 8,
            "ext_Z_reg_0_to_6": [0, 2, 0, 0, 0, 0, 0],
            "dim_N_prime": 2,
            "ext_Z_N_prime_0_to_6": [1, 2, 2, 2, 2, 2, 2],
        },
        "figure_eight_q2": {
            "algebra_dimension": 21,
            "ext_Z_reg_0_to_6": [0, 9, 0, 0, 0, 0, 0],
            "dim_N_prime": 9,
            "ext_Z_N_prime_0_to_6": [1, 0, 0, 0, 0, 0, 0],
        },
        "over_dual_numbers_q2": {
            "algebra_dimension": 22,
            "ext_Z_reg_0_to_6": [0, 7, 0, 0, 0, 0, 0],
            "dim_N_prime": 7,
            "ext_Z_N_prime_0_to_6": [1, 1, 1, 1, 1, 1, 1],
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
        / "empty-interior-serre-form.json"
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
