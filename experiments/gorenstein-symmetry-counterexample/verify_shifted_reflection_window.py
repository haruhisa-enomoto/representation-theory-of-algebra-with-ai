"""Compute the Hilbert blocks and the one-layer reflection return over Q."""

import argparse
from collections import Counter
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa
import sympy as sp


# Products in the formulas act from right to left. QPA paths run from
# source to target, so word() reads a formula in reverse.
ARROWS = {
    "a": ("H", "L", 1), "c": ("H", "L", 1),
    "b": ("L", "H", 0), "d": ("L", "H", 0),
    "p": ("H", "L", 1), "q": ("H", "L", 1),
}
CENTRAL = "uxy"
RULES = [
    ("L", [(1, "ab"), (1, "cd"), (-1, "y")]),
    ("H", [(1, "ba"), (1, "dc"), (1, "x")]),
    ("L", [(1, "pb"), (-1, "u")]),
    ("H", [(1, "bp"), (1, "dq"), (-1, "u")]),
    ("H", [(1, "abp"), (-1, "ua")]),
    ("L", [(1, "uqb")]),
]


def hilbert_blocks(depth, sliced):
    vertices = [f"{v}{j}" for j in range(depth + 1) for v in "HL"]
    symbols = dict(ARROWS)
    symbols.update({c + v: (v, v, 1) for c in CENTRAL for v in "HL"})
    arrows = [
        (f"{s}{j}", f"{t}{j+step}", f"{name}{j}")
        for name, (s, t, step) in symbols.items()
        for j in range(depth + 1 - step)
    ]
    paths = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(vertices, arrows))

    def word(source, letters, layer):
        result = None
        for c in reversed(letters):
            name = c + source if c in CENTRAL else c
            start, target, step = symbols[name]
            assert start == source
            arrow = paths.generator(f"{name}{layer}")
            result = arrow if result is None else result * arrow
            source = target
            layer += step
        return result

    rules = list(RULES)
    if sliced:
        rules.extend((v, [(1, "x"), (1, "y"), (1, "u")]) for v in "HL")
    for c in CENTRAL:
        for label, (source, _, _) in symbols.items():
            a = label[0]
            if a in CENTRAL and a >= c:
                continue
            rules.append((source, [(1, c + a), (-1, a + c)]))

    relations = []
    for v, terms in rules:
        degree = sum(c not in "bd" for c in terms[0][1])
        for j in range(depth + 1 - degree):
            relation = word(v, terms[0][1], j)
            for sign, letters in terms[1:]:
                term = word(v, letters, j)
                relation = relation + term if sign == 1 else relation - term
            relations.append(relation)
    algebra = paths.quotient(relations)
    counts = Counter(
        (str(path.leading_monomial.source), str(path.leading_monomial.target))
        for path in algebra.canonical_basis()
    )
    blocks = [
        sp.Matrix([[counts[s + "0", f"{t}{j}"] for s in "HL"] for t in "HL"])
        for j in range(depth + 1)
    ]
    for i in range(depth + 1):
        for j in range(depth + 1):
            block = sp.Matrix([[counts[f"{s}{i}", f"{t}{j}"] for s in "HL"] for t in "HL"])
            assert block == (blocks[j-i] if j >= i else sp.zeros(2))
    dimension = int(algebra.dimension())
    assert dimension == sum((depth + 1 - j) * sum(g) for j, g in enumerate(blocks))
    return dimension, blocks


def block_window(blocks, depth, shift):
    return sp.Matrix.vstack(*[
        sp.Matrix.hstack(*[
            blocks[i-j+shift] if i-j+shift >= 0 else sp.zeros(2)
            for j in range(depth+1)
        ])
        for i in range(depth+1)
    ])


def literal_data(blocks, depth):
    g = block_window(blocks, depth, 0)
    n = block_window(blocks, depth, 1) * g.inv()
    constant_plane = sp.Matrix.vstack(*([sp.eye(2)] * (depth + 1)))
    return {
        "depth": depth, "det_return": int(n.det()),
        "last_rows": n[-2:, :].tolist(),
        "last_layer_on_constant_plane": (n * constant_plane)[-2:, :].tolist(),
        "det_inverse_partial_sum": int((g.inv() * constant_plane)[-2:, :].det()),
    }


def tuned_completion(blocks):
    g0, g1, g2 = blocks[:3]
    p0 = g0.inv()
    p1 = -p0 * g1 * p0
    p2 = -p0 * (g1 * p1 + g2 * p0)
    l2 = p0 + p1 + p2
    l3 = (l2.T * g0 * (g0 - g1).inv()).T
    p3 = l3 - l2
    g3 = -(g0 * p3 + g1 * p2 + g2 * p1) * g0
    last = [l3.inv().T * p.T for p in (p0, p1, p2, p3)]
    target = [g0, g1, g2, g3]
    target.append(sum((r*g for r, g in zip(last, target)), sp.zeros(2)))
    g = block_window(target, 3, 0)
    n = block_window(target, 3, 1) * g.inv()
    m = sp.diag(*([sp.Matrix([[2, -1], [1, 0]])] * 4))
    j = sp.Matrix.vstack(*([sp.eye(2)] * 4))
    assert n[-2:, :] == sp.Matrix.hstack(*last)
    assert n*j == j and n*g*n.T == g and m*g*m.T == g
    return {"target_degrees_3_4": [a.tolist() for a in target[-2:]],
            "required_additions": [(target[i]-blocks[i]).tolist() for i in (3,4)],
            "last_rows": n[-2:, :].tolist()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    result = {"field": "Q", "qpa-rust": version("qpa-rust"),
              "sympy": sp.__version__, "python": platform.python_version()}
    for name, depth, sliced in (("balanced", 3, False), ("central_slice", 4, True)):
        dimension, blocks = hilbert_blocks(depth, sliced)
        result[name] = {
            "auxiliary_depth": depth, "dimension": dimension,
            "hilbert_blocks": [g.tolist() for g in blocks],
            "literal_return": [literal_data(blocks, d) for d in range(1, depth)],
        }
        if sliced:
            result[name]["numerical_completion"] = tuned_completion(blocks)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, default=int) + "\n")


if __name__ == "__main__":
    main()
