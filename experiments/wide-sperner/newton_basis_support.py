"""Certify the Newton-product-basis support obstruction on the outfork.

Generate: uv run python experiments/wide-sperner/newton_basis_support.py
Verify:   uv run python experiments/wide-sperner/newton_basis_support.py --verify

This reuses frozen, previously verified QPA module and fan certificates.
All new operations are rational fan localization and linear algebra.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/wide-sperner/newton_basis_support.json"
INPUTS = {
    "two_shadow_probe": "f823a53085c247f0e1630d7fde5dcaca97e22f0215ffe5cfc329adecb0c3e080",
    "dual_perpendicular_basis": "530186581be373f0656e08639da66c02360d7592b2b3df9c9e61382c14851053",
}
NAMES = ["1", "2", "3", "4", "a", "b", "c", "f"]
DIMENSIONS = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1],
              [1, 1, 0, 0], [0, 1, 1, 0], [0, 1, 0, 1], [0, 1, 1, 1]]
WITNESSES = [("f", ["2", "4"]), ("f", ["2", "3"]),
             ("c", ["1", "4"]), ("a", ["1", "4"]), ("a", ["1", "c"])]


def inputs():
    loaded = {}
    for name, expected in INPUTS.items():
        raw = (ROOT / "data/wide-sperner" / f"{name}.json").read_bytes()
        assert sha256(raw).hexdigest() == expected, (name, "input hash mismatch")
        loaded[name] = json.loads(raw)
    rec = next(r for r in loaded["two_shadow_probe"]["cases"] if r["case"] == "outfork")
    fc = next(r for r in loaded["dual_perpendicular_basis"]["cases"] if r["case"] == "outfork")
    assert rec["vertices"] == 4 and rec["truncation_length"] == 2
    assert rec["ar_queue_exhausted"] and rec["cap"] is None
    assert len(rec["module_dimensions"]) == 8
    assert rec["endomorphism_radical_dimensions"] == [0] * 8
    return rec, fc["fan"], loaded["dual_perpendicular_basis"]["qpa_version"]


def ring(rec, fan, evaluation):
    """Multiply in the prescribed Newton basis, using the stored fan only."""
    rays = list(map(tuple, fan["rays"]))
    cones = fan["maximal_cones"]
    values = sp.zeros(len(rays), len(cones))
    weights = []
    for j, cone in enumerate(cones):
        matrix = sp.Matrix.hstack(*(sp.Matrix(rays[v]) for v in cone))
        assert abs(matrix.det()) == 1
        local = matrix.inv() * sp.Matrix(evaluation)
        assert all(a != 0 for a in local)
        for v, a in zip(cone, local):
            values[v, j] = a
        weights.append(1 / sp.prod(local))
    diagonal = sp.diag(*weights)
    rigid = fan["rigid_module_indices"]
    ray_of = {i: rays.index(tuple(fan["module_g_vectors"][i])) for i in rigid}
    bricks = [rec["module_dimensions"].index(d) for d in DIMENSIONS]
    position = {b: i for i, b in enumerate(bricks)}
    z = sp.Matrix([[sum(rec["hom_dimensions"][i][b] * values[v, j]
                        for i, v in ray_of.items()) for j in range(len(cones))]
                   for b in bricks])
    ranks = [[w for w, s in enumerate(rec["semibricks"]) if len(s) == d] for d in range(5)]
    basis = {d: sp.Matrix([[sp.prod(z[position[b], j] for b in rec["semibricks"][w])
                            for j in range(len(cones))] for w in ranks[d]]) for d in range(5)}
    dual = {d: sp.Matrix([[sp.prod(values[ray_of[i], j] for i in rec["genminimal_faces"][w])
                           for j in range(len(cones))] for w in ranks[d]]) for d in range(5)}
    pairings = {d: dual[d] * diagonal * basis[d].T for d in range(5)}
    assert all(abs(p.det()) == 1 for p in pairings.values())
    ops = {}
    for d in range(4):
        transform = pairings[d + 1].inv() * dual[d + 1] * diagonal
        ops[d] = [transform * sp.diag(*list(z[b, :])) * basis[d].T for b in range(8)]
    return {"ranks": ranks, "bricks": bricks, "operators": ops}


def selected_constraints(rec, data):
    selected = []
    for source, target in WITNESSES:
        s = data["bricks"][NAMES.index(source)]
        t = {data["bricks"][NAMES.index(x)] for x in target}
        u = next(i for i, face in enumerate(rec["semibricks"]) if face == [s])
        v = next(i for i, face in enumerate(rec["semibricks"]) if set(face) == t)
        assert not set(rec["wides"][u]) <= set(rec["wides"][v])
        r, c = data["ranks"][2].index(v), data["ranks"][1].index(u)
        selected.append([op[r, c] for op in data["operators"][1]])
    return sp.Matrix(selected)


def verify(certificate):
    rec, fan, qpa_version = inputs()
    assert certificate["schema"] == "wide-newton-basis-support-v1"
    assert certificate["input_sha256"] == INPUTS
    assert certificate["module_input_field"] == "F_2" and certificate["chow_field"] == "Q"
    assert certificate["qpa_input_version"] == qpa_version
    assert certificate["brick_order"] == NAMES
    assert certificate["witnesses"] == [[s, t] for s, t in WITNESSES]
    data = ring(rec, fan, [1, 2, 3, 4])
    alternate = ring(rec, fan, [1, 1, 1, 1])
    assert data["operators"] == alternate["operators"]
    selected = selected_constraints(rec, data)
    assert selected.tolist() == certificate["constraint_matrix"]
    columns = certificate["minor_columns"]
    assert columns == [1, 4, 5, 6, 7]
    minor = selected[:, columns]
    inverse = sp.Matrix(certificate["minor_inverse"])
    assert minor * inverse == inverse * minor == sp.eye(5)
    kernel = sp.eye(8)[:, [0, 2, 3]]
    assert kernel.tolist() == certificate["support_kernel_basis"]
    wides = list(map(set, rec["wides"]))
    for d, operators in data["operators"].items():
        for r, v in enumerate(data["ranks"][d + 1]):
            for c, u in enumerate(data["ranks"][d]):
                if not wides[u] <= wides[v]:
                    row = sp.Matrix([[op[r, c] for op in operators]])
                    assert row * kernel == sp.zeros(1, 3)
    for name in ["1", "3", "4"]:
        b = NAMES.index(name)
        atom = next(u for u, face in enumerate(rec["semibricks"])
                    if face == [data["bricks"][b]])
        col = data["ranks"][1].index(atom)
        assert data["operators"][1][b][:, col] == sp.zeros(14, 1)
    print("Verified: five forbidden coefficients force the multiplier into span(z_1,z_3,z_4).")
    print("Verified: this span satisfies all cover-support constraints; its generators square to zero.")
    print("Hence every supported linear class has fourth power zero.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    if args.verify:
        certificate = json.loads(OUTPUT.read_text())
    else:
        rec, fan, qpa_version = inputs()
        data = ring(rec, fan, [1, 2, 3, 4])
        selected = selected_constraints(rec, data)
        columns = [1, 4, 5, 6, 7]
        certificate = {
            "schema": "wide-newton-basis-support-v1",
            "date": datetime.now().astimezone().isoformat(timespec="seconds"),
            "agent": "codex", "module_input_field": "F_2", "chow_field": "Q",
            "qpa_input_version": qpa_version, "sympy_version": sp.__version__,
            "input_sha256": INPUTS, "brick_order": NAMES, "witnesses": WITNESSES,
            "constraint_matrix": selected.tolist(), "minor_columns": columns,
            "minor_inverse": selected[:, columns].inv().tolist(),
            "support_kernel_basis": sp.eye(8)[:, [0, 2, 3]].tolist(),
        }
        certificate = json.loads(json.dumps(certificate, default=int))
    verify(certificate)
    if not args.verify:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(json.dumps(certificate, indent=2) + "\n")
    raw = OUTPUT.read_bytes()
    print(f"{OUTPUT.relative_to(ROOT)}: {len(raw)} bytes; sha256 {sha256(raw).hexdigest()}")


if __name__ == "__main__":
    main()
