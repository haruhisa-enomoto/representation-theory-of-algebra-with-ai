"""Signed Cartan tests on the eight-phase cover of the embedded quadric algebra."""

import argparse
import json
from pathlib import Path

import sympy as sp


MARKS = [
    ("D", -1, -1),
    ("D", -1, 0),
    ("D", 0, -1),
    ("D", 0, 0),
    ("E", -1, -1),
    ("k", 0, 0),
    ("T", -1, -1),
    ("I", -1, -1),
    ("I", 0, 0),
    ("O", 1, 1),
]


def ambient_sections(degree):
    return degree // 2 + 1 if degree >= 0 and degree % 2 == 0 else 0


def euler_trace(mark, twist):
    kind, first, second = mark
    if kind in ("I", "O"):
        degree = first - twist
        value = degree // 2 + 1 if degree % 2 == 0 else 0
        return value - int(kind == "I")
    if kind == "k":
        return 1
    surface = int((first - twist) % 2 == (second - twist) % 2 == 0)
    if kind == "T":
        return -(surface + 1) - 1
    return surface + int(kind == "E")


def truncated_trace(source, target):
    kind, first, second = source
    other, dest_first, dest_second = target
    a, b = dest_first - first, dest_second - second
    has_sections = a >= 0 and b >= 0
    sections = int(has_sections and a % 2 == b % 2 == 0)
    if kind in ("I", "O") and other in ("I", "O"):
        correction = kind == "O" and other == "I" and a >= 0
        return ambient_sections(a) - int(correction)
    if other in ("I", "O"):
        return 0
    if kind in ("I", "O"):
        point = -1 if kind == "I" else 1
        return {
            "D": sections,
            "E": sections + point,
            "k": point,
            "T": -(sections + point) - 1,
        }[other]
    if other == "k":
        return -1 if kind == "T" else 1
    if kind == "k":
        return {"D": 0, "E": 1, "T": -2}[other]
    if kind == "T":
        return 4 if other == "T" else -(sections + int(other == "E"))
    if other == "T":
        if kind == "D":
            return -sections if has_sections else -1
        return -(1 + sections) + int(has_sections) - 2
    if kind == "D" and other == "E":
        return sections if has_sections else 1
    return sections + int(kind == other == "E")


def cartan(z, gram, columns, proper):
    """Four old labels in each phase followed by ten proper labels in sheets 0,1."""
    n = len(MARKS)
    matrix = sp.zeros(32 + 2 * n)
    for i in range(8):
        j = (i - 1) % 8
        matrix[4 * i : 4 * i + 4, 4 * i : 4 * i + 4] = gram
        matrix[4 * i : 4 * i + 4, 4 * j : 4 * j + 4] = (z if i == 0 else 1) * gram
    for i, coefficients in enumerate(columns):
        offset = 32 + n * i
        phase = 4 * i
        prev = (phase - 1) % 8
        matrix[4 * phase : 4 * phase + 4, offset : offset + n] = gram * coefficients
        matrix[offset : offset + n, 4 * prev : 4 * prev + 4] = (
            (1 if i else z) * coefficients.T * gram
        )
        matrix[offset : offset + n, offset : offset + n] = proper
    return matrix


def verify():
    gram = sp.Matrix(4, 4, lambda i, j: ambient_sections(j - i))
    euler = sp.Matrix([[euler_trace(mark, i) for mark in MARKS] for i in range(-3, 1)])
    first = gram.inv() * euler
    columns = [first, sp.diag(-1, 1, -1, 1) * first]
    proper = sp.Matrix([[truncated_trace(a, b) for b in MARKS] for a in MARKS])
    assert proper.det() == 1
    residuals = [sp.eye(4) - gram * j * proper.inv() * j.T for j in columns]
    z = sp.Symbol("z")
    determinant = sp.expand((sp.eye(4) - z * residuals[0] * residuals[1]).det())
    assert determinant == 1 - 4 * z + 16 * z**2 - 16 * z**3
    matrix = cartan(sp.Integer(2), gram, columns, proper)
    dual = cartan(sp.Rational(1, 2), gram, columns, proper).T
    assert matrix.det() == -71 and dual.det() == 1
    inverse = matrix.inv()
    data = {}
    for side, comparison in (
        ("preferred_columns", (inverse * dual).T),
        ("opposite_rows", dual * inverse),
    ):
        witnesses = []
        for i in range(32, 52):
            first_bad = next(
                (
                    (j, str(value))
                    for j, value in enumerate(comparison.row(i))
                    if value.q % 71 == 0
                ),
                None,
            )
            witnesses.append(first_bad)
        data[side] = witnesses
    assert [i for i, v in enumerate(data["preferred_columns"]) if v is None] == [5, 15]
    assert [i for i, v in enumerate(data["opposite_rows"]) if v is None] == [
        1,
        2,
        3,
        11,
        12,
        13,
    ]
    assert data["preferred_columns"][9] == (0, "-13/71")
    assert data["opposite_rows"][9] == (0, "173/71")
    return dict(
        field="Q",
        sympy=sp.__version__,
        marks=MARKS,
        deck_period=8,
        determinant=str(determinant),
        return_value=2,
        involution_value=-1,
        first_witness_on_each_lift=data,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = json.dumps(verify(), indent=2) + "\n"
    if args.output:
        args.output.write_text(report)
    else:
        print(report, end="")
