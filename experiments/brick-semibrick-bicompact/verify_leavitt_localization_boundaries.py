"""Verify the finite data for two Leavitt-encoding boundary calculations.

The infinite-module and all-field theorems are proved in the linked research
note. This program checks only the displayed finite modules and resolutions
across Q, F2, and F3; it is not a counterexample search.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from importlib.metadata import version
from pathlib import Path

import qpa


def kronecker(field: qpa.Field) -> dict:
    q = qpa.Quiver(["u", "v"], [("u", "v", a) for a in ("a", "b", "c")])
    a = qpa.PathAlgebra(field, q)
    inputs = {
        "M_c": ([1, 2], {"a": [[1, 0]], "b": [[0, 1]]}),
        "M_rho": ([2, 5], {
            "a": [[1, 0, 0, 0, 0], [0, 0, 0, 1, 0]],
            "b": [[0, 1, 0, 0, 0], [-1, 0, 0, 0, 0]],
            "c": [[0, 0, 1, 0, 0], [0, 0, 0, 0, 1]],
        }),
        "N_c": ([2, 1], {"a": [[1], [0]], "b": [[0], [1]]}),
        "N_rho": ([1, 1], {"c": [[1]]}),
    }
    mods = {
        name: a.module_from_integer_matrices(d, list(actions.items()))
        for name, (d, actions) in inputs.items()
    }
    labels = list(mods)
    hom = [[mods[x].hom_dimension_to(mods[y]) for y in labels] for x in labels]
    ext = [[mods[x].ext1_dimension(mods[y]) for y in labels] for x in labels]
    samples = []
    for lam in (0, 1, 2):
        p = a.module_from_integer_matrices([1, 2], [
            ("a", [[1, 0]]), ("b", [[0, 1]]), ("c", [[1, lam]]),
        ])
        samples.append({
            "lambda": lam,
            "end": p.hom_dimension_to(p),
            "self_ext1": p.ext1_dimension(p),
            "Hom_Mc_P": mods["M_c"].hom_dimension_to(p),
            "Hom_Mrho_P": mods["M_rho"].hom_dimension_to(p),
            "Hom_P_Nrho": p.hom_dimension_to(mods["N_rho"]),
        })
    # Explicit quotient M_rho -> N_c: top diag(1,-1), and sink images
    # a1 -> 1, b1 -> 0, c1 -> 0, a2 -> 0, c2 -> 0.
    epi = mods["M_rho"].homomorphism_to(mods["N_c"], [
        [[1, 0], [0, -1]], [[1], [0], [0], [0], [0]],
    ])
    assert epi.cokernel().is_zero
    assert hom[0][2:] == [2, 0]
    assert hom[1][2:] == [3, 2]
    assert all(hom[i][i] == 1 and ext[i][i] == 2 for i in range(4))
    assert all(s["end"] == 1 and s["Hom_Mc_P"] == 0
               and s["Hom_Mrho_P"] == 0 and s["Hom_P_Nrho"] == 0
               for s in samples)
    return {
        "algebra_dimension": len(a.canonical_basis()),
        "inputs": inputs, "labels": labels, "hom": hom, "ext1": ext,
        "samples": samples, "Mrho_to_Nc_surjective": True,
    }


def homogenized(field: qpa.Field) -> dict:
    names = ("t", "x1", "x2", "y1", "y2")
    q = qpa.Quiver(["u", "v", "w"], [
        (s, t, f"{g}_{i}")
        for i, (s, t) in enumerate((("u", "v"), ("v", "w")), start=1)
        for g in names
    ])
    p = qpa.PathAlgebra(field, q)
    g = lambda name, layer: p.generator(f"{name}_{layer}")
    tt = g("t", 1) * g("t", 2)
    rel = [g("t", 1) * g(name, 2) - g(name, 1) * g("t", 2)
           for name in names[1:]]
    for i in (1, 2):
        for j in (1, 2):
            r = g(f"y{i}", 1) * g(f"x{j}", 2)
            if i == j:
                r = r - tt
            rel.append(r)
    rel.append(g("x1", 1) * g("y1", 2) + g("x2", 1) * g("y2", 2) - tt)
    a = p.quotient(rel)
    s = a.simple_modules()[0]
    resolution = s.projective_resolution()
    profile = [resolution.object(i).dimension_vector for i in range(4)]
    assert int(a.dimension()) == 29
    assert profile == [[1, 5, 16], [0, 5, 25], [0, 0, 9], [0, 0, 0]]
    partial = []
    for m in (1, 2, 3):
        actions = []
        for layer, d in ((1, m), (2, 2*m)):
            for name in names:
                rows = [[0] * (2*d) for _ in range(d)]
                for i in range(d):
                    if name == "t":
                        j = i
                    elif name == "y1":
                        j = 2*i
                    elif name == "y2":
                        j = 2*i + 1
                    elif name == "x1" and i % 2 == 0:
                        j = i // 2
                    elif name == "x2" and i % 2 == 1:
                        j = i // 2
                    else:
                        continue
                    rows[i][j] = 1
                actions.append((f"{name}_{layer}", rows))
        module = a.module_from_integer_matrices([m, 2*m, 4*m], actions)
        partial.append({"m": m, "dimension_vector": module.dimension_vector,
                        "end": module.hom_dimension_to(module),
                        "self_ext1": module.ext1_dimension(module)})
    return {"algebra_dimension": int(a.dimension()), "relations": len(rel),
            "source_simple_projective_resolution": profile,
            "partial_modules": partial}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    out = {
        "backend": "qpa-rust", "version": version("qpa-rust"),
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "module_side": "right", "path_order": "traversal", "fields": {},
    }
    for name, field in (("Q", qpa.Field.rational()),
                        ("F2", qpa.Field.prime(2)),
                        ("F3", qpa.Field.prime(3))):
        out["fields"][name] = {"kronecker": kronecker(field),
                                "homogenized": homogenized(field)}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(out, indent=2) + "\n")
    print(f"Verified all displayed finite data over Q, F2, F3; wrote {args.output}")
