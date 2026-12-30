"""Exact four-phase Cartan comparison for the two point-ideal augmentations."""

import argparse
import json
from math import comb
from pathlib import Path

import sympy as sp


def hilbert_space(degree):
    return comb(degree + 3, 3) if degree >= 0 else 0


def proper_hom(source, target):
    kind, a, b = source
    other, c, d = target
    h = max(0, c - a + 1) * max(0, d - b + 1)
    if kind in ("O", "I") and other in ("O", "I"):
        return hilbert_space(c - a) - int(kind == "O" and other == "I" and c >= a)
    if other in ("O", "I"):
        return 0
    if kind in ("O", "I"):
        if other == "D":
            return h
        if other == "E":
            return h + (3 if kind == "I" else 1)
        if other == "k":
            return 3 if kind == "I" else 1
        if other == "K":
            return 8 if kind == "I" else 2
        return 3 * (h + (3 if kind == "I" else 1)) - 1
    if other == "k":
        return 3 if kind in ("K", "T") else 1
    if kind == "k":
        return {"D": 0, "E": 1, "K": 2, "T": 2}[other]
    if kind == "K":
        return 7 if other == "K" else 0
    if other == "K":
        return 3
    if kind == "T":
        return 16 if other == "T" else 3 * (h + int(other == "E"))
    if other == "T":
        return 3 * max(1, h) if kind == "D" else 5 + 3 * h - 3 * int(h > 0)
    if kind == "D" and other == "E":
        return max(1, h)
    return h + int(kind == other == "E")


def euler(old, mark):
    kind, a, b = mark
    if kind in ("O", "I"):
        n = a - old
        return (n + 3) * (n + 2) * (n + 1) // 6 - int(kind == "I")
    if kind in ("k", "K"):
        return 1 if kind == "k" else 2
    value = (a - old + 1) * (b - old + 1)
    if kind == "T":
        return 3 * value + 2
    return value + int(kind == "E")


def verify():
    g = sp.Matrix(4, 4, lambda i, j: hilbert_space(j - i))
    data = {}
    for enlarged in (False, True):
        lines = (
            [(-1, -1), (0, -1), (0, 0)]
            if not enlarged
            else [(-1, -1), (-1, 0), (0, -1), (0, 0)]
        )
        marks = [("D", a, b) for a, b in lines]
        marks += (
            [("E", -1, -1), ("k", 0, 0), ("T", -1, -1)]
            if enlarged
            else [("k", 0, 0), ("K", 0, 0)]
        )
        marks += [("I", -1, -1), ("I", 0, 0), ("O", 1, 1)]
        h = sp.Matrix([[proper_hom(x, y) for y in marks] for x in marks])
        j = g.inv() * sp.Matrix(
            [[euler(old, x) for x in marks] for old in [-3, -2, -1, 0]]
        )
        assert h.det() == 1
        ranks = []
        for gram, proper in [(g, h), (g.T, h.T)]:
            p = sp.eye(4) - j * proper.inv() * j.T * gram
            assert p**4 == sp.zeros(4)
            obstruction = p**4 * (
                p * gram.inv() * gram.T * j + j * proper.inv() * proper.T
            )
            assert obstruction == sp.zeros(4, len(marks))
            ranks.append(p.rank())
        assert ranks == [3, 3]
        data["embedded" if enlarged else "smooth"] = dict(
            marks=marks, residual_ranks=ranks, proper_determinant=1
        )
    return dict(field="Q", sympy=sp.__version__, configurations=data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = json.dumps(verify(), indent=2) + "\n"
    if args.output:
        args.output.write_text(result)
    else:
        print(result, end="")
