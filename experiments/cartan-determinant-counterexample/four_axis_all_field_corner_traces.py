"""Rational commutator and radical-product ranks give lower bounds after all specializations."""

import json
import sys
from functools import reduce
from math import gcd, lcm
from pathlib import Path
from importlib.metadata import version

import qpa

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.four_axis_qpa import four_axis
from lib.four_axis_integral_qpa import generator_models, realize


class SparseSpan:
    def __init__(self):
        self.rows = {}

    def add(self, row):
        row = dict(row)
        while row:
            key = min(row)
            if key not in self.rows:
                self.rows[key] = row
                return
            pivot = self.rows[key]
            a, b = row[key], pivot[key]
            row = {
                k: b * row.get(k, 0) - a * pivot.get(k, 0)
                for k in row.keys() | pivot.keys()
            }
            row = {k: v for k, v in row.items() if v}
            divisor = reduce(gcd, row.values(), 0)
            if divisor > 1:
                row = {k: v // divisor for k, v in row.items()}


def joint_rank(spaces):
    span = SparseSpan()
    for space in spaces:
        for row in space:
            span.add(row)
    return len(span.rows)


def coordinates(components, tops):
    entries = []
    for i, f, sign in components:
        mat = f.underlying_linear_matrix()
        for j, row in enumerate(mat[: tops[i]]):
            for k, v in enumerate(row):
                if not v.is_zero:
                    entries.append(
                        ((i, j, k), sign * int(v.numerator), int(v.denominator))
                    )
    scale = lcm(*(d for _, _, d in entries))
    result = {}
    for k, v, d in entries:
        result[k] = result.get(k, 0) + v * (scale // d)
    return {k: v for k, v in result.items() if v}


def main():
    screen, words, returns = (json.loads(Path(v).read_text()) for v in sys.argv[1:])
    word_masks = set(map(int, words["witnesses"]))
    cycle_masks = set(map(int, returns["verified_masks"]))
    assert (
        len(word_masks) == 119
        and len(cycle_masks) == 107
        and word_masks.isdisjoint(cycle_masks)
    )
    remaining = sorted(set(screen["arithmetic_masks"]) - word_masks - cycle_masks)
    assert len(remaining) == 27
    names, spec = generator_models()
    algebra = four_axis(qpa.Field.rational())
    mods = [realize(algebra, s) for s in spec[:16]]
    assert names[:16] == screen["labels"]
    tops = [m.top().dimension for m in mods]
    hom = [[m.hom_basis_to(n) for n in mods] for m in mods]
    traces = {}
    for i in range(16):
        for j in range(i, 16):
            span = SparseSpan()
            for k, u in enumerate(hom[i][j]):
                for v in hom[j][i][:k] if i == j else hom[j][i]:
                    span.add(
                        coordinates([(i, u.compose(v), 1), (j, v.compose(u), -1)], tops)
                    )
            traces[i, j] = list(span.rows.values())
    results = {}
    for mask in remaining:
        ids = [i for i in range(16) if mask >> i & 1]
        radical_trace = sum(len(hom[i][i]) - 1 for i in ids) - joint_rank(
            traces[i, j] for i in ids for j in ids if i <= j
        )
        assert radical_trace > 0
        results[mask] = radical_trace
    assert set(screen["arithmetic_masks"]) == set(results) | word_masks | cycle_masks
    print(
        json.dumps(
            {
                "qpa_rust": version("qpa-rust"),
                "input_arithmetic_orbits": 253,
                "Ext_word_orbits": len(word_masks),
                "integral_syzygy_orbits": len(cycle_masks),
                "rational_radical_HH0_dimensions": results,
                "nonempty_corners": 65535,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
