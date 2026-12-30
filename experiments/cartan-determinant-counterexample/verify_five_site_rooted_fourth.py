"""Replay mixed fifth cochains against the physical layout-6 coefficient table.

Run with uv run from any directory in this checkout. The existing canonical
verifier is loaded for its physical data and its integer sparse arithmetic.
"""

from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
from runpy import run_path

from sympy import zeros


UNITS = Path(__file__).with_name("verify_five_site_rotated_units.py")
core = run_path(str(UNITS))
PRIME = 65521
MODES = {0: "AL AL AL AL", 2: "AL AR DL AL", 3: "AL AL AL AL", 4: "DL AR DL DL"}


def physical_table():
    openings = [
        (site, p, d, modes.split()[2 * p + d])
        for site, modes in MODES.items()
        for p, d in product(range(2), repeat=2)
    ]
    tops = core["split_core"](openings)
    core["opposite_image_actions"](tops, 16)
    return tops


@cache
def sixth_reader(legal_bonds):
    """A linear functional on dimer configurations for a rooted word."""
    word_length = len(legal_bonds) + 1
    dimer_count = word_length - 6
    bonds = [i for i, legal in enumerate(legal_bonds) if legal]

    def faces(k):
        if k < 0:
            return []
        return [
            f
            for f in combinations(bonds, k)
            if all(j - i > 1 for i, j in zip(f, f[1:]))
        ]

    def splitting(k):
        source = faces(k)
        target = {f: i for i, f in enumerate(faces(k - 1))}
        matrix = zeros(len(target), len(source))
        for col, f in enumerate(source):
            for t, j in enumerate(f):
                matrix[target[f[:t] + f[t + 1 :]], col] = (-1) ** (j - t)
        return matrix

    upper = splitting(dimer_count + 1)
    lower_boundaries = splitting(dimer_count).T
    rank = lower_boundaries.rank()
    readers = {}
    for candidate in upper.T.nullspace():
        if lower_boundaries.row_join(candidate).rank() > rank:
            assert all(x.is_Integer for x in candidate)
            readers = {f: int(x) for f, x in zip(faces(dimer_count), candidate) if x}
            break
    assert int(bool(readers)) == len(faces(dimer_count)) - upper.rank() - rank
    return readers


def cuts(word):
    if len(word) == 3:
        return [(k, (-1,)) for k in range(4)]
    result = [(0, core["basis"](word)), (4, core["basis"](word))]
    for i, positions in ((3, (0, 1)), (1, (1, 2))):
        if all(core["legal"](word[k], word[k + 1]) for k in positions):
            result.append((i, positions))
    return result


@cache
def obstruction(forward, returning, cut, return_dimers):
    prefix, suffix = returning[:cut], returning[cut:]
    word = suffix + forward + prefix
    bonds = tuple(core["legal"](a, b) for a, b in zip(word, word[1:]))
    evaluation = sixth_reader(bonds)
    value = 0
    for i, j in product(core["basis"](forward), return_dimers):
        dimers = []
        if i >= 0:
            dimers.append(len(suffix) + i)
        if j >= 0:
            dimers.append(j - cut if j >= cut else len(suffix) + len(forward) + j)
        value += evaluation.get(tuple(sorted(dimers)), 0)
    suffix_degree = len(suffix) - int(return_dimers[0] >= cut)
    return word, (-1) ** suffix_degree * value


@cache
def parameter_value(key):
    return 1 + int(sha256(repr((1, key)).encode()).hexdigest(), 16) % (PRIME - 1)


def charts(tops, parameters):
    rows = {}
    sites = {}
    for u, (i, j, _) in tops.items():
        for returning in core["generators"](j, i):
            for cut, dimers in cuts(returning):
                key = u, returning, cut
                sites[key] = returning[cut][0] if cut < len(returning) else i
                row = {}
                for forward in core["generators"](i, j):
                    parameter = parameters[u, forward]
                    if parameter is None:
                        continue
                    word, c = obstruction(forward, returning, cut, dimers)
                    if c:
                        assert word not in row
                        name, sign = parameter
                        row[word] = c * sign * parameter_value(name)
                rows[key] = row
    return rows, sites


def relations(tops, parameters):
    result = defaultdict(Counter)
    for u, (i, j, actions) in tops.items():
        for side, arrow, image in actions:
            x, y = (i, (j + arrow[1]) % 5) if side == "R" else (arrow[0], j)
            for h in core["second_returns"](x, y):
                word = (arrow,) + h if side == "R" else h + (arrow,)
                if core["basis"](word) is not None:
                    result["image", repr(image), h][u, word] += 1
    for u, (i, j, _) in tops.items():
        for z, (t, k, _) in tops.items():
            if u > z or (i, j) != (k, t):
                continue
            for a, b in ((u, z), (z, u)):
                for word in core["generators"](*tops[b][:2]):
                    parameter = parameters[b, word]
                    if parameter:
                        name, sign = parameter
                        result["square", u, z][a, word] += sign * parameter_value(name)
    return result


def measure(rows, sites, quotient, roots):
    selected = {k: r for k, r in rows.items() if sites[k] in roots}
    augmented = {
        (0, k): {(1, w): c for w, c in vals.items()} | {(0, k[:2]): 1}
        for k, vals in selected.items()
    }
    for key, row in quotient.items():
        augmented[1, key] = {(0, s): c for s, c in row.items()}
    support_cap = sum(
        len(
            core["matching"]({s: list(r) for s, r in selected.items() if sites[s] == i})
        )
        for i in roots
    )
    stack_rank = len(core["independent_row_indices"](augmented))
    return dict(
        vertices=roots,
        charts=len(selected),
        support_cap=support_cap,
        stack_rank=stack_rank,
        cyclic_lower=stack_rank - support_cap - 1323,
    )


def main():
    tops = physical_table()
    parameters = core["variable_components"](tops)
    rows, sites = charts(tops, parameters)
    quotient = relations(tops, parameters)
    roots_to_test = [(i,) for i in range(5)] + [(3, 4), tuple(range(5))]
    results = [measure(rows, sites, quotient, roots) for roots in roots_to_test]
    quotient_rank = len(core["independent_row_indices"](quotient))
    assert quotient_rank == 1323
    assert [r["cyclic_lower"] for r in results] == [328, 294, 159, 201, 278, 329, 512]
    arm_counts = [
        ("R", 1, 0, 4),
        ("R", 4, 0, 4),
        ("L", 1, 0, 4),
        ("L", 1, 2, 6),
        ("L", 1, 3, 108),
    ]
    one_arm = [arm_quotas(tops, side, x, y) for side, x, y, _ in arm_counts]
    fourth = sum(c["one"] * arm[3] for c, arm in zip(one_arm, arm_counts))
    fifth = sum(c["two_lower"] * arm[3] for c, arm in zip(one_arm, arm_counts))
    assert (fourth, fifth) == (3392, 11528)
    print(
        json.dumps(
            {
                "layout": 6,
                "prime": PRIME,
                "seed": 1,
                "quotient_rank": quotient_rank,
                "single_arm_quotas": one_arm,
                "single_arm_fourth": fourth,
                "single_arm_fifth_lower": fifth,
                "ranks": results,
            },
            indent=2,
        )
    )


def arm_quotas(tops, side, x, y):
    w = y if side == "L" else x
    summands = {}
    acted_images = set()
    equations = {}
    for u, (i, j, actions) in tops.items():
        if side == "L" and j == x:
            summands[u] = i
        if side == "R" and i == y:
            summands[u] = j
        for kind, e, s in actions:
            src, dst = (e[0], j) if kind == "L" else (i, (e[0] + e[1]) % 5)
            if (side == "L" and dst != x) or (side == "R" and src != y):
                continue
            summands[repr(s)] = src if side == "L" else dst
            if kind != side:
                continue
            a = e if side == "L" else ((e[0] + e[1]) % 5, -e[1], e[2])
            acted_images.add(repr(s))
            for sg, c in product([1, -1], range(2)):
                b = (w, sg, c)
                if (w + sg) % 5 != a[0] or core["legal"](b, a):
                    continue
                equations.setdefault((repr(s), b), Counter())[u, a, b] += 1
    top_counts = Counter(i for u, i in summands.items() if u not in acted_images)
    image_counts = Counter(summands[u] for u in acted_images)

    def first(c):
        return 2 * (c[(w - 1) % 5] + c[(w + 1) % 5])

    d2 = len(core["independent_row_indices"](equations))
    # Each top/acting-arrow/retained-arrow column has at most one image.
    assert sum(len(c) for c in equations.values()) == len(
        {i for row in equations.values() for i in row}
    )
    assert d2 == len(equations)
    one = first(top_counts) - image_counts[w] + first(image_counts) - d2
    two = 4 * sum(top_counts.values()) - d2
    return dict(
        side=side,
        x=x,
        y=y,
        root=w,
        top_counts=[top_counts[i] for i in range(5)],
        image_counts=[image_counts[i] for i in range(5)],
        delta2=d2,
        one=one,
        two_lower=two,
    )


if __name__ == "__main__":
    main()
