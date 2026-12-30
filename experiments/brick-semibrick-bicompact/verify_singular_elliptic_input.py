"""Check the two specified singular elliptic encodings over Q.

This finite check does not establish the global elliptic presentation,
the finite-simple assertion, or existence of a bicompact torsion pair.
Those first two assertions have a separate mathematical proof.
"""
from __future__ import annotations

import json
import platform
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


def twice(a):
    return a + a


def thrice(a):
    return a + a + a


def verify(two_sided: bool) -> dict:
    names = ("e", "s", "t", "u", "v", "z")
    path = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver.indexed(
        3, [(i, i + 1, f"{a}{i}") for i in (1, 2) for a in names]))
    arrows = {a: [path.generator(f"{a}{i}") for i in (1, 2)] for a in names}
    e, s, t, u, v, z = (arrows[a] for a in names)
    relations = [e[0] * arrows[a][1] - arrows[a][0] * e[1] for a in names[1:]]
    relations += [
        t[0] * s[1] - s[0] * u[1], t[0] * t[1] - s[0] * v[1],
        v[0] * s[1] - u[0] * u[1], v[0] * t[1] - u[0] * v[1],
        u[0] * u[1] + s[0] * v[1] + thrice(u[0] * t[1]) + twice(s[0] * s[1]),
        v[0] * u[1] + t[0] * v[1] + thrice(u[0] * v[1]) + twice(s[0] * u[1]),
        s[0] * t[1] + u[0] * s[1] + thrice(s[0] * u[1]) + twice(u[0] * v[1]),
        s[0] * v[1] + u[0] * u[1] + thrice(t[0] * u[1]) + twice(v[0] * v[1]),
        z[0] * e[1] - s[0] * e[1] - s[0] * z[1],
    ]
    if two_sided:
        relations.append(z[0] * s[1] - s[0] * z[1])
    algebra = path.quotient(relations)
    brick = algebra.module_from_integer_matrices([1, 1, 1], [
        (f"{a}{i}", [[int(a == "e")]]) for i in (1, 2) for a in names])
    tail = algebra.module_from_integer_matrices([0, 1, 1], [
        (f"{a}2", [[int(a == "e")]]) for a in names])
    projectives = algebra.indecomposable_projectives()
    covering_maps = projectives[0].hom_basis_to(brick)
    assert len(covering_maps) == 1
    cover = covering_maps[0]
    assert cover.cokernel().is_zero
    kernel = cover.kernel()
    q_basis = kernel.hom_basis_to(tail)
    n = [[[-algebra.generator(f"t{i}"), algebra.generator(f"s{i}")],
          [-algebra.generator(f"v{i}"), algebra.generator(f"u{i}")]] for i in (1, 2)]
    record = {
        "two_sided": two_sided,
        "dimension": algebra.dimension(),
        "End_B": len(brick.hom_basis_to(brick)),
        "Ext1_B_B": brick.ext1(brick).dimension,
        "projectives": [m.dimension_vector for m in projectives],
        "K": kernel.dimension_vector,
        "Hom_K_V": len(q_basis),
        "q_basis_images": [q.image_module().dimension_vector for q in q_basis],
        "matrix_square_zero": [
            (n[0][i][0] * n[1][0][j] + n[0][i][1] * n[1][1][j]).is_zero
            for i in range(2) for j in range(2)],
        "nonzero_linear_trace": not (algebra.generator("u1") - algebra.generator("t1")).is_zero,
    }
    last = 21 if two_sided else 22
    assert record["dimension"] == ("36" if two_sided else "37"), record
    assert record["End_B"] == 1 and record["Ext1_B_B"] == 4, record
    assert record["projectives"] == [[1, 6, last], [0, 1, 6], [0, 0, 1]], record
    assert record["K"] == [0, 5, last - 1], record
    assert record["Hom_K_V"] == 4, record
    assert record["q_basis_images"] == [[0, 1, 1]] * 4, record
    assert record["matrix_square_zero"] == [True] * 4, record
    assert record["nonzero_linear_trace"], record
    print(json.dumps(record, sort_keys=True), flush=True)
    return record


def main() -> None:
    records = [verify(False), verify(True)]
    output = {
        "date": datetime.now().astimezone().isoformat(), "agent": "/root",
        "status": "complete", "field": "Q",
        "scope": "The two specified finite algebras, augmentation bricks, cover kernels, and tail maps",
        "engine": "QPA Rust port through Python qpa", "qpa_rust_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "conventions": "Right modules, row actions, traversal-order products",
        "records": records,
    }
    destination = Path("data/brick-semibrick-bicompact/singular-elliptic-input.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(destination, flush=True)


if __name__ == "__main__":
    main()
