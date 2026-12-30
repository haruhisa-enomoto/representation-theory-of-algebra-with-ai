"""Exact graded Cartan comparisons for point decorations of the twisted fork product."""

import argparse
import json
from dataclasses import dataclass
from functools import cache
from itertools import combinations, product
from pathlib import Path

import flint
from flint import fmpq as Rational, fmpq_mat as Matrix


KINDS = ("P", "L", "R", "E", "a", "b")
PROJECTIVES = ("P", "L", "R")
EXCHANGE = dict(zip(KINDS, ("P", "R", "L", "E", "b", "a")))
DIMENSIONS = dict(zip(KINDS, ((0, 0, 1), (1, 0, 1), (0, 1, 1),
                              (1, 1, 1), (1, 0, 0), (0, 1, 0))))


@dataclass(frozen=True)
class Label:
    disk: bool
    fork: str
    curve: int | str
    shift: int = 0


def fork_hom(source, target):
    if source in PROJECTIVES:
        vertex = {"P": 2, "L": 0, "R": 1}[source]
        return DIMENSIONS[target][vertex]
    if source in ("a", "b"):
        return int(source == target)
    return int(target in ("E", "a", "b"))


def fork_resolution(kind):
    if kind in PROJECTIVES:
        return [(0, kind)]
    leaves = {"a": ["L"], "b": ["R"], "E": ["L", "R"]}
    return [(-1, "P"), *((0, leaf) for leaf in leaves[kind])]


def curve_ext(source, target, sheet):
    if source == target == "point":
        return (int(sheet == 0),) * 2
    if source == "point":
        return 0, 1
    if target == "point":
        return 1, 0
    return max(0, target - source + 1), max(0, source - target - 1)


def complex_terms(label):
    if label.disk:
        return [(i, label.fork, label.curve) for i in (label.shift, label.shift + 1)]
    curve = [(-1, 0), (0, 1)] if label.curve == "point" else [(0, label.curve)]
    return [(i + j - label.shift, a, b)
            for i, a in fork_resolution(label.fork) for j, b in curve]


def sign(power):
    return -1 if power % 2 else 1


@cache
def strict_entry(source, target, sheet):
    """Dimension of degree-4n cocycles from cochain and cohomology dimensions."""
    cutoff = 4 * sheet

    def transport(a):
        return EXCHANGE[a] if sheet % 2 else a

    value = sum(
        sign(cutoff - 1 - j + i) * fork_hom(a, transport(c)) * max(0, d - b + 1)
        for i, a, b in complex_terms(source) for j, c, d in complex_terms(target)
        if j - i < cutoff
    )
    if not source.disk and not target.disk:
        c = transport(target.fork)
        hom = fork_hom(source.fork, c)
        euler = sum(sign(i) * fork_hom(a, c) for i, a in fork_resolution(source.fork))
        for i, multiplicity in enumerate((hom, hom - euler)):
            for j, count in enumerate(curve_ext(source.curve, target.curve, sheet)):
                degree = i + j + source.shift - target.shift
                if degree <= cutoff:
                    value += sign(cutoff - degree) * multiplicity * count
    assert value >= 0
    return value


DISKS = [Label(True, a, c, i) for i, a, c in product(range(4), PROJECTIVES, (0, 1))]
UNIFORM = [Label(False, a, c) for a, c in product(("E", "P"), (0, 1))]


def powers_containing_maps(labels):
    degrees = [i for label in labels for i, _, _ in complex_terms(label)]
    span = max(degrees) - min(degrees)
    return range(-(span // 4), span // 4 + 1)


def coefficients(labels):
    return {n: Matrix([[strict_entry(x, y, n) for y in labels] for x in labels])
            for n in powers_containing_maps(labels)}


def obstruction(matrix, prime):
    for i in range(matrix.nrows()):
        for j in range(matrix.ncols()):
            entry = matrix[i, j]
            rest = int(entry.denominator)
            while rest % prime == 0:
                rest //= prime
            if rest != 1:
                return dict(row=i, column=j, value=str(entry))
    return None


def certify(labels):
    c = coefficients(labels)
    size = len(labels)
    zero = Matrix(size, size)

    def evaluate(z):
        return sum((m * z**n for n, m in c.items()), zero)

    @cache
    def comparisons(value):
        z = Rational(value)
        matrix = evaluate(z)
        dual = evaluate(1 / z).transpose()
        inverse = matrix.inv()
        return inverse * dual, dual * inverse

    for prime in (7, 11, 13, 5, 3, 2):
        witnesses = [obstruction(m, prime) for m in comparisons(prime)]
        if all(witnesses):
            return dict(evaluation=prime, preferred=witnesses[0], opposite=witnesses[1])

    # Interpolation suggests a degree bound. An exact Laurent identity proves it.
    samples = (2, 3, 5, 7, 11, 13, 17, 19, 23)
    for radius in (2, 3, 4):
        powers = range(-radius, radius + 1)
        values = samples[:len(powers)]
        interpolator = Matrix([[Rational(x)**n for n in powers] for x in values]).inv()
        supports = []
        for side in (0, 1):
            coeff = {n: sum((comparisons(x)[side] * interpolator[i, j]
                             for j, x in enumerate(values)), zero)
                     for i, n in enumerate(powers)}
            if any(v.denominator != 1 for m in coeff.values() for v in m.entries()):
                break
            for degree in range(min(c) - radius, max(c) + radius + 1):
                pairs = [(m, coeff[degree - i]) for i, m in c.items() if degree - i in coeff]
                actual = sum((a*b if side == 0 else b*a for a, b in pairs), zero)
                if actual != c.get(-degree, zero).transpose():
                    break
            else:
                supports.append([n for n, m in coeff.items() if m != zero])
        if len(supports) == 2:
            return dict(integral_laurent=True, intersecting_powers=supports)
    raise AssertionError(f"Neither obstruction nor identity proved for {labels}")


def verify():
    rows = []
    for count in range(7):
        for chosen in combinations(KINDS, count):
            labels = DISKS + UNIFORM + [Label(False, a, "point") for a in chosen]
            rows.append(dict(points=list(chosen), **certify(labels)))
    assert len(rows) == 64
    return dict(python_flint=flint.__version__, field="Q", parameter=1, return_factor=2,
                fork_vertices=["left", "right", "centre"], cases=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = json.dumps(verify(), indent=2) + "\n"
    if args.output:
        args.output.write_text(result)
    else:
        print(result, end="")
