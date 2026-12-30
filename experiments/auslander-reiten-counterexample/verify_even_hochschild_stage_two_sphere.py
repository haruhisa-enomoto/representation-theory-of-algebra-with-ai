"""Exact QPA check of a first-order even Hochschild stage on a two-sphere pair.

B = Q(a : 1 -> 2, b : 2 -> 1) / (ab) has dimension 5 and global dimension 2.  Its simple
S_1 has Ext^*_B(S_1, S_1) = Q in degrees 0 and 2: a two-sphere.

Gamma = Q(a, b, loop c at 2) / ((ab)^2, c^2, aba - ac, cb - bab) has dimension 10.  The
element eps = ab + c is central with eps^2 = 0, Gamma / (eps) = B and eps Gamma = B eps
has dimension 5.  So Gamma is a square-zero extension of B by the regular bimodule in
which the relation ab = 0 is deformed to ab = eps e_1: a first-order stage for a class
in HH^2(B).

Checked here over Q:

  * Ext^n_Gamma(S_1, S_1) has dimension 1, 0, 1, 1, 1, ... for n = 0..12, the Poincare
    series of k[w_2] tensor Lambda(y_3);
  * the syzygies of S_1 satisfy Omega^(n+2) = Omega^n for n = 2..8 (isomorphism test).

Since Ext^n(S_1, S_1) = Hom(Omega^n S_1, S_1) for a simple module, the isomorphism
Omega^4 = Omega^2 alone proves dim Ext^n = 1 for every n >= 2.

Conventions as in verify_mapping_torus_join_and_cones.py.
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


def build(arrows, relations_fn):
    pa = qpa.PathAlgebra(FIELD, qpa.Quiver(["1", "2"], arrows))
    G = {n: pa.generator(n) for _, _, n in arrows}
    alg = pa.quotient(relations_fn(G))
    return alg, qpa.QuiverAlgebra.from_quotient_algebra(alg)


def ext_dimensions(source, target, max_deg: int) -> list[int]:
    dims = [source.hom_dimension_to(target)]
    cur = source
    for d in range(1, max_deg + 1):
        if d > 1:
            cur = cur.first_syzygy()
        dims.append(cur.ext1_dimension(target))
    return dims


def main() -> None:
    base, q_base = build(
        [("1", "2", "a"), ("2", "1", "b")], lambda G: [G["a"] * G["b"]]
    )
    stage, q_stage = build(
        [("1", "2", "a"), ("2", "1", "b"), ("2", "2", "c")],
        lambda G: [
            G["a"] * G["b"] * G["a"] * G["b"],
            G["c"] * G["c"],
            G["a"] * G["b"] * G["a"] - G["a"] * G["c"],
            G["c"] * G["b"] - G["b"] * G["a"] * G["b"],
        ],
    )
    s_base = q_base.right_module_over_path_algebra_with_dimensions([1, 0], [])
    s_stage = q_stage.right_module_over_path_algebra_with_dimensions([1, 0], [])
    syz = [s_stage]
    for _ in range(10):
        syz.append(syz[-1].first_syzygy())
    results = {
        "base_dimension": int(base.dimension()),
        "base_ext_S1_S1_0_to_6": ext_dimensions(s_base, s_base, 6),
        "stage_dimension": int(stage.dimension()),
        "stage_ext_S1_S1_0_to_12": ext_dimensions(s_stage, s_stage, 12),
        "stage_syzygy_dimensions_0_to_10": [m.dimension for m in syz],
        "stage_syzygy_period_two_from_n": {
            str(n): bool(syz[n + 2].isomorphic_to(syz[n])) for n in range(0, 9)
        },
    }
    expected = {
        "base_dimension": 5,
        "base_ext_S1_S1_0_to_6": [1, 0, 1, 0, 0, 0, 0],
        "stage_dimension": 10,
        "stage_ext_S1_S1_0_to_12": [1, 0] + [1] * 11,
        "stage_syzygy_period_two_from_n": {
            **{"0": False, "1": False},
            **{str(n): True for n in range(2, 9)},
        },
    }
    mismatches = [
        {"key": k, "expected": v, "computed": results.get(k)}
        for k, v in expected.items()
        if results.get(k) != v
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
        / "even-hochschild-stage-two-sphere.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, indent=2) + "\n"
    out_path.write_text(text, encoding="utf-8")
    print(json.dumps(results))
    print("mismatches", json.dumps(mismatches))
    print("sha256", hashlib.sha256(text.encode("utf-8")).hexdigest(), len(text))
    if mismatches:
        raise SystemExit("prediction mismatch")


if __name__ == "__main__":
    main()
