"""Check one nonprojective attachment and its finite arrow contraction over Q.

This verifies the specified finite module calculations. The complete local
model, openness over C and exclusion of canonical completions are proved
separately; none follows from a finite scan of modules.
"""
from __future__ import annotations

import json
import platform
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


LETTERS = ("e", "s", "t", "u", "v", "z")


def multiple(n, value):
    result = value
    for _ in range(n - 1):
        result = result + value
    return result


def build(contracted=False):
    vertices = ["1", "2", "3"] if contracted else ["0", "1", "2", "3"]
    arrows = [(str(i), str(i + 1), f"{letter}{i}")
              for i in (1, 2) for letter in LETTERS]
    arrows += [("1", "2", "w")] if contracted else [("0", "1", "a"), ("0", "2", "b")]
    path = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(vertices, arrows))
    g = {name: path.generator(name) for _, _, name in arrows}
    e, s, t, u, v, z = ([g[f"{letter}{i}"] for i in (1, 2)] for letter in LETTERS)
    relations = [e[0] * g[f"{letter}2"] - g[f"{letter}1"] * e[1]
                 for letter in LETTERS[1:]]
    relations += [
        t[0] * s[1] - s[0] * u[1], t[0] * t[1] - s[0] * v[1],
        v[0] * s[1] - u[0] * u[1], v[0] * t[1] - u[0] * v[1],
        u[0] * u[1] + s[0] * v[1] + multiple(3, u[0] * t[1]) + multiple(2, s[0] * s[1]),
        v[0] * u[1] + t[0] * v[1] + multiple(3, u[0] * v[1]) + multiple(2, s[0] * u[1]),
        s[0] * t[1] + u[0] * s[1] + multiple(3, s[0] * u[1]) + multiple(2, u[0] * v[1]),
        s[0] * v[1] + u[0] * u[1] + multiple(3, t[0] * u[1]) + multiple(2, v[0] * v[1]),
        z[0] * e[1] - s[0] * e[1] - s[0] * z[1],
        z[0] * s[1] - s[0] * z[1],
    ]
    relations += ([g["w"] * e[1] - s[0] * s[1]] if contracted
                  else [g["b"] * e[1] - g["a"] * s[0] * s[1]])
    return path.quotient(relations), arrows


def thin(algebra, arrows, dimensions, identity_arrows):
    vertex_order = ["0", "1", "2", "3"] if len(dimensions) == 4 else ["1", "2", "3"]
    dims = dict(zip(vertex_order, dimensions, strict=True))
    return algebra.module_from_integer_matrices(dimensions, [
        (name, [[int(name in identity_arrows)]])
        for source, target, name in arrows if dims[source] and dims[target]])


def hom(source, target):
    return len(source.hom_basis_to(target))


def unique_epic_kernel(source, target):
    basis = source.hom_basis_to(target)
    assert len(basis) == 1
    assert basis[0].cokernel().is_zero
    return basis[0].kernel()


def verify_attachment():
    algebra, arrows = build()
    projectives = algebra.indecomposable_projectives()
    simples = algebra.simple_modules()
    brick = thin(algebra, arrows, [1, 1, 1, 1], {"a", "e1", "e2"})
    old_brick = thin(algebra, arrows, [0, 1, 1, 1], {"e1", "e2"})
    old_tail = thin(algebra, arrows, [0, 0, 1, 1], {"e2"})
    coordinate_rows = {f"{letter}2": [[int(j == i) for j in range(5)]]
                       for i, letter in enumerate(LETTERS[1:])}
    quotient = algebra.module_from_integer_matrices([0, 0, 1, 5],
        [("e2", [[0] * 5]), *coordinate_rows.items()])
    partner = algebra.module_from_integer_matrices([1, 1, 1, 5], [
        ("a", [[1]]), ("b", [[1]]),
        *[(f"{letter}1", [[0]]) for letter in LETTERS],
        ("e2", [[0] * 5]), *coordinate_rows.items()])
    kernel = unique_epic_kernel(projectives[0], brick)
    old_kernel = unique_epic_kernel(projectives[1], old_brick)
    old_radical = unique_epic_kernel(projectives[1], simples[1])
    attaching_module = unique_epic_kernel(projectives[0], simples[0])
    partner_kernel = unique_epic_kernel(projectives[0], partner)
    record = {
        "dimension": algebra.dimension(),
        "projectives": [p.dimension_vector for p in projectives],
        "attaching_module": attaching_module.dimension_vector,
        "attaching_module_is_projective": attaching_module.is_projective,
        "K": kernel.dimension_vector,
        "K_top": kernel.top().dimension_vector,
        "partner_cover_kernel": partner_kernel.dimension_vector,
        "End_B": hom(brick, brick), "Ext1_B_B": brick.ext1(brick).dimension,
        "End_U": hom(partner, partner), "Ext1_U_U": partner.ext1(partner).dimension,
        "Hom_B_U": hom(brick, partner), "Ext1_B_U": brick.ext1(partner).dimension,
        "Hom_radB_U": hom(old_brick, partner), "Hom_old_tail_U": hom(old_tail, partner),
        "Hom_old_K_Q": hom(old_kernel, quotient),
        "Hom_old_radP_Q": hom(old_radical, quotient),
        "Hom_K_Q": hom(kernel, quotient),
        "Hom_M_B0": hom(attaching_module, old_brick),
        "Ext1_M_B0": attaching_module.ext1(old_brick).dimension,
        "Hom_K_radB": hom(kernel, old_brick),
        "K_to_radB_basis_images": [f.image_module().dimension_vector
                                    for f in kernel.hom_basis_to(old_brick)],
    }
    expected = {
        "dimension": "71", "projectives": [[1, 1, 7, 26], [0, 1, 6, 21], [0, 0, 1, 6], [0, 0, 0, 1]],
        "attaching_module": [0, 1, 7, 26], "attaching_module_is_projective": False,
        "K": [0, 0, 6, 25], "K_top": [0, 0, 6, 0],
        "partner_cover_kernel": [0, 0, 6, 21],
        "End_B": 1, "Ext1_B_B": 4, "End_U": 1, "Ext1_U_U": 0,
        "Hom_B_U": 0, "Ext1_B_U": 0, "Hom_radB_U": 1, "Hom_old_tail_U": 0,
        "Hom_old_K_Q": 0, "Hom_old_radP_Q": 0, "Hom_K_Q": 1,
        "Hom_M_B0": 1, "Ext1_M_B0": 0, "Hom_K_radB": 4,
        "K_to_radB_basis_images": [[0, 0, 1, 1]] * 4,
    }
    assert record == expected, record
    print(json.dumps(record, sort_keys=True), flush=True)
    return record


def verify_contraction():
    algebra, arrows = build(contracted=True)
    brick = thin(algebra, arrows, [1, 1, 1], {"e1", "e2"})
    tail = thin(algebra, arrows, [0, 1, 1], {"e2"})
    projectives = algebra.indecomposable_projectives()
    kernel = unique_epic_kernel(projectives[0], brick)
    record = {
        "dimension": algebra.dimension(),
        "projectives": [p.dimension_vector for p in projectives],
        "K": kernel.dimension_vector, "K_top": kernel.top().dimension_vector,
        "End_B": hom(brick, brick), "Ext1_B_B": brick.ext1(brick).dimension,
        "Hom_K_radB": hom(kernel, tail),
        "K_to_radB_basis_images": [f.image_module().dimension_vector
                                    for f in kernel.hom_basis_to(tail)],
    }
    expected = {
        "dimension": "42", "projectives": [[1, 7, 26], [0, 1, 6], [0, 0, 1]],
        "K": [0, 6, 25], "K_top": [0, 6, 0],
        "End_B": 1, "Ext1_B_B": 4, "Hom_K_radB": 4,
        "K_to_radB_basis_images": [[0, 1, 1]] * 4,
    }
    assert record == expected, record
    print(json.dumps(record, sort_keys=True), flush=True)
    return record


def main():
    records = {"attachment": verify_attachment(), "contraction": verify_contraction()}
    output = {
        "date": datetime.now().astimezone().isoformat(), "agent": "/root",
        "status": "complete", "field": "Q",
        "scope": "The specified 71-dimensional attachment, 42-dimensional contraction and listed module invariants",
        "engine": "QPA Rust port through Python qpa", "qpa_rust_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "conventions": "Right modules, row actions, traversal-order paths; vertices 0,1,2,3 before contraction",
        "records": records,
    }
    destination = Path("data/brick-semibrick-bicompact/nonprojective-elliptic-attachment.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(destination, flush=True)


if __name__ == "__main__":
    main()
