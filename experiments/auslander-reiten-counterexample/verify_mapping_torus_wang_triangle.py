"""Exact QPA checks of the Wang triangle for the mapping torus of a graded algebra.

For a finite-dimensional graded algebra L = kQ/I with homogeneous relations, a unit q
and h(x) = q^{deg x} x, the mapping torus M_h(L) is the triangular algebra with diagonal
blocks L, L and corner L + L^h.  For a graded L-module M concentrated in one degree,
Z = (M, M, 1, 1).  The note
threads/auslander-reiten-counterexample/notes/2026-12-10-*-the-mapping-torus-takes-the-fibre-*.md
predicts, for each n,

    dim Ext^n(Z, Z)        = inv(E^n) + inv(E^{n-1}),
    dim Hom_sg(Z, Z[n])    = inv(S^n) + inv(S^{n-1}),

where E = Ext_L(M, M), S is its singular (Tate) version, and inv is the part on which
h acts with eigenvalue 1.  This script checks four cases over Q that are outside the
connected self-injective case with q of infinite order:

1. L = T(B), B the Auslander algebra of k[x]/(x^2), M the simple with
   Ext*_B(M, M) = (1, 0, 1), q = 2.  Prediction: Ext and singular self-maps are
   (1, 1, 1, 1) in degrees 0..3 and zero elsewhere (a 2-sphere times a circle with
   empty interior).
2. L = B with the path-length grading (finite global dimension), q = 2.
   Prediction: Ext = (1, 1, 0, 0, ...), singular self-maps zero.
3. L = B with h = identity (q = 1).  Prediction: Ext = (1, 1, 1, 1, 0, ...).
4. L = Q[a]/(a^m), q = -1, m = 2, 3 (a root of unity, so the interior survives).
   Prediction for m = 2: Ext = (1, 1, 1, ...), singular = 1 in every degree.
   Prediction for m = 3: Ext^{0..6} = (1, 1, 0, 1, 2, 1, 0), singular self-maps in
   degrees -2..2 are (0, 1, 2, 1, 0).

Conventions as in verify_mapping_torus_join_and_cones.py: QPA path products are in
traversal order and QPA right modules encode the paper's left modules.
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
    """dim of stable Hom(Omega^s M, Omega^{s-n} M); valid when every syzygy used has
    no positive Ext into the algebra."""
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


def mapping_torus(field, vertices, arrows, degrees, relations_fn, q_int):
    """Build M_h(kQ/I).

    arrows: list of (source, target, name); degrees: name -> integer degree;
    relations_fn(gen) returns the relations of I, where gen(name) is the generator of
    the arrow `name` in the copy being built.
    """
    verts = [f"{x}_u" for x in vertices] + [f"{x}_v" for x in vertices]
    arrs = []
    for s, t, n in arrows:
        arrs.append((f"{s}_u", f"{t}_u", f"{n}_u"))
        arrs.append((f"{s}_v", f"{t}_v", f"{n}_v"))
    for x in vertices:
        arrs.append((f"{x}_u", f"{x}_v", f"al_{x}"))
        arrs.append((f"{x}_u", f"{x}_v", f"be_{x}"))
    pa = qpa.PathAlgebra(field, qpa.Quiver(verts, arrs))
    gen = {n: pa.generator(n) for _, _, n in arrs}
    rels = []
    for copy in ("u", "v"):
        rels += relations_fn(lambda name, c=copy: gen[f"{name}_{c}"])
    for s, t, n in arrows:
        scale = field.element(q_int) ** degrees[n] if degrees[n] else field.element(1)
        rels.append(gen[f"al_{s}"] * gen[f"{n}_v"] - gen[f"{n}_u"] * gen[f"al_{t}"])
        rels.append(
            gen[f"be_{s}"] * gen[f"{n}_v"]
            - (gen[f"{n}_u"] * gen[f"be_{t}"]).scale_left(scale)
        )
    alg = pa.quotient(rels)
    return alg, arrs


def torus_module(field, alg, vertices, arrs, support):
    """Z = (S, S, 1, 1) for the simple S at the vertex `support`."""
    zero, one = field.element(0), field.element(1)
    qa = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    dims = [1 if x == support else 0 for x in vertices] * 2
    acts = []
    for s, t, n in arrs:
        if n in (f"al_{support}", f"be_{support}"):
            acts.append((n, [[one]]))
        elif s.rsplit("_", 1)[0] == support and t.rsplit("_", 1)[0] == support:
            acts.append((n, [[zero]]))
    return qa.right_module_over_path_algebra_with_dimensions(dims, acts)


def report(alg, Z, ext_top: int, sing: tuple[int, list[int]] | None):
    reg = qpa.MatrixModule.direct_sum(alg.indecomposable_projectives())
    out = {
        "algebra_dimension": int(alg.dimension()),
        "module_dimension": Z.dimension,
        "is_indecomposable": Z.is_indecomposable,
        "is_projective": Z.is_projective,
        f"ext_Z_Z_0_to_{ext_top}": ext_dimensions(Z, Z, ext_top),
        f"ext_Z_reg_0_to_{ext_top}": ext_dimensions(Z, reg, ext_top),
    }
    if sing is not None:
        shift, degs = sing
        out["singular_base_shift"] = shift
        out["singular_self_hom"] = singular_self_hom(Z, shift, degs)
    return out


def auslander_relations(g):
    a, b = g("a"), g("b")
    return [a * b]


def trivial_extension_relations(g):
    a, b, c = g("a"), g("b"), g("c")
    return [a * b, c * c, c * b * a - b * a * c, a * c * b * a, b * a * c * b]


def main() -> None:
    field = qpa.Field.rational()
    results: dict[str, object] = {}

    # Case 1: T(B), c in degree 1, q = 2.
    verts = ["1", "2"]
    arrows = [("1", "2", "a"), ("2", "1", "b"), ("2", "2", "c")]
    alg, arrs = mapping_torus(
        field, verts, arrows, {"a": 0, "b": 0, "c": 1}, trivial_extension_relations, 2
    )
    Z = torus_module(field, alg, verts, arrs, "1")
    results["case1_trivial_extension_q2"] = report(
        alg, Z, 6, (5, [-3, -2, -1, 0, 1, 2, 3, 4])
    )

    # Case 2: B with path-length grading, q = 2.
    arrows_b = [("1", "2", "a"), ("2", "1", "b")]
    alg, arrs = mapping_torus(
        field, verts, arrows_b, {"a": 1, "b": 1}, auslander_relations, 2
    )
    Z = torus_module(field, alg, verts, arrs, "1")
    results["case2_auslander_path_length_q2"] = report(
        alg, Z, 6, (5, [-2, -1, 0, 1, 2])
    )

    # Case 3: B with h = identity.
    alg, arrs = mapping_torus(
        field, verts, arrows_b, {"a": 0, "b": 0}, auslander_relations, 1
    )
    Z = torus_module(field, alg, verts, arrs, "1")
    results["case3_auslander_identity"] = report(alg, Z, 6, (5, [-2, -1, 0, 1, 2]))

    # Case 4: Q[a]/(a^m), q = -1.
    for m in (2, 3):

        def trunc(g, m=m):
            p = g("a")
            for _ in range(m - 1):
                p = p * g("a")
            return [p]

        alg, arrs = mapping_torus(
            field, ["x"], [("x", "x", "a")], {"a": 1}, trunc, -1
        )
        Z = torus_module(field, alg, ["x"], arrs, "x")
        results[f"case4_truncated_polynomial_m{m}_q_minus1"] = report(
            alg, Z, 6, (5, [-2, -1, 0, 1, 2])
        )

    expected = {
        "case1_trivial_extension_q2": {
            "algebra_dimension": 40,
            "ext_Z_Z_0_to_6": [1, 1, 1, 1, 0, 0, 0],
            "singular_self_hom": {
                "-3": 0, "-2": 0, "-1": 0, "0": 1, "1": 1, "2": 1, "3": 1, "4": 0
            },
        },
        "case2_auslander_path_length_q2": {
            "algebra_dimension": 20,
            "ext_Z_Z_0_to_6": [1, 1, 0, 0, 0, 0, 0],
            "singular_self_hom": {"-2": 0, "-1": 0, "0": 0, "1": 0, "2": 0},
        },
        "case3_auslander_identity": {
            "algebra_dimension": 20,
            "ext_Z_Z_0_to_6": [1, 1, 1, 1, 0, 0, 0],
            "singular_self_hom": {"-2": 0, "-1": 0, "0": 0, "1": 0, "2": 0},
        },
        "case4_truncated_polynomial_m2_q_minus1": {
            "algebra_dimension": 8,
            "ext_Z_Z_0_to_6": [1, 1, 1, 1, 1, 1, 1],
            "singular_self_hom": {"-2": 1, "-1": 1, "0": 1, "1": 1, "2": 1},
        },
        "case4_truncated_polynomial_m3_q_minus1": {
            "algebra_dimension": 12,
            "ext_Z_Z_0_to_6": [1, 1, 0, 1, 2, 1, 0],
            "singular_self_hom": {"-2": 0, "-1": 1, "0": 2, "1": 1, "2": 0},
        },
    }
    mismatches = []
    for case, exp in expected.items():
        for key, value in exp.items():
            if results[case].get(key) != value:
                mismatches.append(
                    {"case": case, "key": key, "expected": value,
                     "computed": results[case].get(key)}
                )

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
        / "mapping-torus-wang-triangle.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, indent=2) + "\n"
    out_path.write_text(text, encoding="utf-8")
    print(text)
    print("sha256", hashlib.sha256(text.encode("utf-8")).hexdigest(), len(text))
    if mismatches:
        raise SystemExit("prediction mismatch")


if __name__ == "__main__":
    main()
