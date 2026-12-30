"""Screen finite punctual additions to the two repaired line configurations over Q."""

import argparse
from fractions import Fraction
from importlib.metadata import version
from itertools import combinations
import json
from pathlib import Path
from flint import fmpq_mat as M
import qpa


def models(record):
    vertices = ["0", "1", "2"]
    arrows = [(str(v), str(v + 1), f"x{v}{i}.0") for v in range(2) for i in range(3)]
    quiver = qpa.Quiver(vertices, arrows)
    paths = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    source = [paths.generator(a[2]) for a in arrows[:3]]
    target = [paths.generator(a[2]) for a in arrows[3:]]
    algebra = paths.quotient(
        [
            source[i] * target[j] - source[j] * target[i]
            for i in range(3)
            for j in range(i + 1, 3)
        ]
    )
    marks = []
    for d, matrices in zip(record["base_dims"], record["base_arrows"], strict=True):
        action = [
            (arrow[2], [[Fraction(c) for c in row] for row in rows])
            for arrow, rows in zip(arrows, matrices, strict=True)
            if d[int(arrow[0])] and d[int(arrow[1])]
        ]
        marks.append(algebra.module_from_matrices(d, action))
    return algebra, marks


def points(F, m):
    out = []
    names = []

    def add(label, x, y):
        s = len(x)
        identity = [[int(i == j) for j in range(s)] for i in range(s)]
        arrows = [
            identity,
            [[a + b for a, b in zip(r, z)] for r, z in zip(x, identity)],
            [[a + b for a, b in zip(r, z)] for r, z in zip(y, identity)],
        ]
        module = F.module_from_integer_matrices(
            [s] * 3,
            [(f"x{v}{i}.0", arr) for v in range(2) for i, arr in enumerate(arrows)],
        )
        out.append(module)
        names.append(label)

    for h in range(2, 5):
        b = [(i, n - i) for n in range(h) for i in range(n + 1)]
        x = [[int(i + 1 == k and j == second) for k, second in b] for i, j in b]
        y = [[int(i == k and j + 1 == second) for k, second in b] for i, j in b]
        if h > m - 2:
            add(f"E{h}", list(map(list, zip(*x))), list(map(list, zip(*y))))
        add(f"U{h}", x, y)
    dirs = [(0, 1), (1, 0)] + [(j + 1, 1) for j in range(1, m - 1)] + [(1, 1)]
    for i, (a, b) in enumerate(dirs):
        for second in (2, 3):
            J = [[int(j == i + 1) for j in range(second)] for i in range(second)]
            add(
                f"J{second}.{i}",
                [[a * c for c in r] for r in J],
                [[b * c for c in r] for r in J],
            )
    for a, b, key in [
        (2, 3, "P2"),
        (3, 2, "I2"),
        (3, 4, "P3"),
        (4, 3, "I3"),
        (2, 2, "R20"),
    ]:
        x = [[0] * (a + b) for _ in range(a + b)]
        y = [r[:] for r in x]
        for i in range(min(a, b)):
            x[i][a + i] = 1
        if a < b:
            for i in range(a):
                y[i][a + i + 1] = 1
        elif a > b:
            for i in range(b):
                y[i + 1][a + i] = 1
        else:
            y[0][a + 1] = 1
        add(key, x, y)
    return out, names


def long_points(F):
    marks = []
    nn = []

    def add(name, x, y):
        n = len(x)
        o = [[int(i == j) for j in range(n)] for i in range(n)]
        a = [
            o,
            [[i + j for i, j in zip(r, s)] for r, s in zip(x, o)],
            [[i + j for i, j in zip(r, s)] for r, s in zip(y, o)],
        ]
        marks.append(
            F.module_from_integer_matrices(
                [n] * 3, [(f"x{v}{i}.0", z) for v in range(2) for i, z in enumerate(a)]
            )
        )
        nn.append(name)

    for h in [3, 4, 5, 6, 7]:
        for alpha, beta, name in [(1, 1, "off"), (0, 1, "on"), (1, -1, "off2")]:
            j = [[int(k == i + 1) for k in range(h)] for i in range(h)]
            add(
                f"{name}.{h}",
                [[alpha * c for c in row] for row in j],
                [[beta * c for c in row] for row in j],
            )
        # Two cyclic non-uniserial modules head length h, plus a transverse socle, and their duals
        x = [[int(j == i + 1 and j < h) for j in range(h + 1)] for i in range(h + 1)]
        y = [
            [int(i == 0 and j == h) + x[i][j] for j in range(h + 1)]
            for i in range(h + 1)
        ]
        add(f"whisker.{h}", x, y)
        add(f"dual-whisker.{h}", list(map(list, zip(*x))), list(map(list, zip(*y))))
    return marks, nn


def vertical(a, b):
    return M(a.tolist() + b.tolist())


def horizontal(a, b):
    return M([x + y for x, y in zip(a.tolist(), b.tolist(), strict=True)])


def screen(record, m, mode):
    algebra, base = models(record)
    additions, labels = points(algebra, m) if mode == "small" else long_points(algebra)
    marks = base + additions
    H = [[a.hom_dimension_to(b) for b in marks] for a in marks]
    old = len(base)
    assert record["base_hom"] == [r[:old] for r in H[:old]]
    lengths = [x.dimension_vector[0] for x in marks]
    curves = list(range(m - 2, old))

    def block(rows, cols):
        return M([[H[i][j] for j in cols] for i in rows])

    T = block(curves, curves)
    r = M([[marks[i].dimension_vector[1] - lengths[i]] for i in curves])
    b = M([[lengths[i]] for i in curves])
    c = T.inv().transpose() * (b + (3 - m) * r)
    t = b + T * c
    counts = {
        "regular_failure": 0,
        "singular_radical_failure": 0,
        "singular_reduced_failure": 0,
    }
    survivors = []
    for number in range(5):
        for members in combinations(range(old, len(marks)), number):
            point = list(range(m - 2)) + list(members)
            G = block(point, point)
            L = block(curves, point)
            d = M([[lengths[i]] for i in point])
            if G.det():
                w = G.inv() * d
                if L * w != t or G.transpose() * w != L.transpose() * c - d:
                    counts["regular_failure"] += 1
                    continue
            else:
                rank = G.rank()
                if (
                    vertical(G, G.transpose()).rank() > rank
                    or vertical(G, L).rank() > rank
                ):
                    counts["singular_radical_failure"] += 1
                    continue
                if horizontal(G, d).rank() == rank:
                    coefficient = vertical(vertical(G, G.transpose()), L)
                    value = vertical(vertical(d, L.transpose() * c - d), t)
                    if horizontal(coefficient, value).rank() > coefficient.rank():
                        counts["singular_reduced_failure"] += 1
                        continue
            survivors.append([labels[i - old] for i in members])
    assert not survivors
    return {
        "addition_names": labels,
        "subset_size_at_most": 4,
        "verified_counts": counts,
        "total": sum(counts.values()),
        "survivors": survivors,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("certificates", nargs=2, type=Path)
    dest = parser.add_mutually_exclusive_group(required=True)
    dest.add_argument("--output", type=Path)
    dest.add_argument("--verify", type=Path)
    args = parser.parse_args()
    cases = [json.loads(p.read_text()) for p in args.certificates]
    records = {str(case["branches"]): case["stalk_input"] for case in cases}
    result = {
        "field": "Q",
        "qpa-rust": version("qpa-rust"),
        "python-flint": version("python-flint"),
        "cases": {
            f"{m}-{mode}": screen(records[str(m)], m, mode)
            for m in (3, 4)
            for mode in ("small", "long")
        },
    }
    text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(text)
    elif result != json.loads(args.verify.read_text()):
        raise ValueError(
            "Punctual addition results differ from the stored certificate."
        )
