"""Exact bounded checks for the signed ten-dimensional seed over Q, q=2.

The companion note proves the all-degree statements. This computation only
checks the multiplication table, the dual dimensions, and the stated Ext range.
All algebra and module operations are performed by the QPA Python binding.
"""

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    field = qpa.Field.rational()
    path = qpa.PathAlgebra(
        field,
        qpa.Quiver(["e", "f"], [("e", "e", "x"), ("e", "f", "u"), ("f", "e", "t")]),
    )
    x, u, t = (path.generator(a) for a in ("x", "u", "t"))
    algebra = path.quotient([
        x * x,
        u * t * u - (x * u).scale_left(field.element(3)),
        t * u * t - (t * x).scale_left(field.element(6)),
    ])
    assert algebra.dimension() == "10"
    basis = {a: algebra.generator(a) for a in ("e", "f", "x", "u", "t")}
    x, u, t = (basis[a] for a in ("x", "u", "t"))
    basis.update({
        "y": u * t - x.scale_left(field.element(2)),
        "z": u * t * x,
        "v": x * u,
        "j": t * x,
        "n": (t * u).scale_left(field.element(1, 3)),
    })
    corners = {a: ij for letters, ij in [
        ("exyz", ("e", "e")), ("uv", ("e", "f")),
        ("tj", ("f", "e")), ("fn", ("f", "f")),
    ] for a in letters}
    table = {}
    for a, (left, right) in corners.items():
        table[left, a] = basis[a]
        table[a, right] = basis[a]
    for a, b, c, coefficient in [
        ("x", "y", "z", 2), ("y", "x", "z", 1),
        ("x", "u", "v", 1), ("y", "u", "v", 1),
        ("t", "x", "j", 1), ("t", "y", "j", 4),
        ("v", "t", "z", 2), ("u", "j", "z", 1),
        ("t", "u", "n", 3), ("n", "t", "j", 2), ("u", "n", "v", 1),
    ]:
        table[a, b] = basis[c].scale_left(field.element(coefficient))
    table["u", "t"] = basis["y"] + x.scale_left(field.element(2))
    for a in basis:
        for b in basis:
            assert basis[a] * basis[b] == table.get((a, b), algebra.zero()), (a, b)
    assert not (u * t * u * t).is_zero

    # QPA uses right modules, so the opposite realizes the paper's left modules.
    opposite = algebra.opposite()
    simple = opposite.simple_modules()[1]
    projectives = opposite.indecomposable_projectives()
    syzygy = simple
    base_ext = []
    for degree in range(1, 9):
        values = [syzygy.ext1(target).dimension for target in [simple, *projectives]]
        assert values == [0, 0, int(degree == 2)], (degree, values)
        base_ext.append({"degree": degree, "source_syzygy_dimension_vector": syzygy.dimension_vector,
                         "to_simple_and_projectives": values})
        if degree < 8:
            syzygy = syzygy.first_syzygy()
    dual_pd = []
    for side in [algebra, opposite]:
        values = [m.projective_dimension(2) for m in side.indecomposable_injectives()]
        assert values == [0, 2], values
        dual_pd.append(values)

    trivial = qpa.QuiverAlgebra.from_quotient_algebra(opposite).trivial_extension().quotient_algebra
    assert trivial.dimension() == "20"
    simple = trivial.simple_modules()[1]
    assert not simple.is_projective
    syzygy = simple
    trivial_ext = []
    for degree in range(1, 10):
        value = syzygy.ext1(simple).dimension
        assert value == int(degree % 3 == 0), (degree, value)
        trivial_ext.append({"degree": degree, "source_syzygy_dimension_vector": syzygy.dimension_vector,
                            "self_ext_dimension": value})
        if degree < 9:
            syzygy = syzygy.first_syzygy()
    output = {
        "schema": 1, "agent": "/root", "date": datetime.now().astimezone().isoformat(),
        "backend": {"name": "qpa-rust", "version": version("qpa-rust"), "python": platform.python_version()},
        "field": "Q", "q": 2, "conventions": "left modules via QPA right modules over the opposite; paths in traversal order",
        "base_dimension": 10, "trivial_extension_dimension": 20, "table_products_checked": 100,
        "dual_projective_dimensions_right_then_left": dual_pd,
        "base_ext": base_ext, "trivial_ext": trivial_ext,
        "scope": "bounded Ext dimensions only; the all-degree argument and Yoneda products are in the mathematical note",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"output": str(args.output), "base_degrees": 8, "trivial_extension_degrees": 9, "passed": True}))


if __name__ == "__main__":
    main()
