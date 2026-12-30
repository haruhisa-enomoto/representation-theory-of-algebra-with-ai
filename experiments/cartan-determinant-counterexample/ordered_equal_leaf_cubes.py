"""Exact ordered-path calculation for two nonzero diagonal radical cubes."""

from collections import Counter, defaultdict
import json

TEXT = (
    "31 30 23 02 30 20 12 32 32 30 30 13 31 01 32 32 13 10 "
    "10 30 01 20 13 31 12 30 12 23 32 03 13 03 13"
)
WORD = [tuple(map(int, edge)) for edge in TEXT.split()]
C = [[21, 22, 102, 143], [22, 21, 102, 143], [56, 56, 265, 372], [88, 88, 417, 585]]


def ordered(decreasing=False):
    table = defaultdict(list)
    for i in range(4):
        table[i, i] = [()]
    for a in reversed(range(len(WORD))) if decreasing else range(len(WORD)):
        s, t = WORD[a]
        for i in range(4):
            table[i, t].extend(w + (a,) for w in table[i, s])
    return table


def layers(tab):
    max_length = max(map(len, (w for ww in tab.values() for w in ww)))
    return [
        [[sum(len(w) == n for w in tab[i, j]) for j in range(4)] for i in range(4)]
        for n in range(max_length + 1)
    ]


def corner(i, table):
    basis = [w for w in table[i, i] if w]
    powers = []
    length_count = Counter()
    for w in basis:
        length_count[sum(WORD[a][1] == i for a in w)] += 1
    for n in range(1, max(length_count) + 2):
        powers.append(sum(count for m, count in length_count.items() if m >= n))
    left = {u for u in basis if any(u[-1] < v[0] for v in basis)}
    right = {v for v in basis if any(u[-1] < v[0] for u in basis)}
    triple = min(
        (w for w in basis if sum(WORD[a][1] == i for a in w) >= 3),
        key=lambda w: (len(w), w),
        default=(),
    )
    witness = []
    if triple:
        p = []
        for a in triple:
            p.append(a)
            if WORD[a][1] == i:
                witness.append(p)
                p = []
    return {
        "dim": len(basis) + 1,
        "radical_power_dimensions": powers,
        "multiplication_left_support": len(left),
        "multiplication_right_support": len(right),
        "shortest_triple_factors": witness,
    }


def relative_layers(vertices, table):
    counts = {
        (i, j): Counter(sum(WORD[a][1] in vertices for a in w) for w in table[i, j])
        for i in vertices
        for j in vertices
    }
    highest = max(max(c) for c in counts.values())
    return [
        [[counts[i, j][n] for j in vertices] for i in vertices]
        for n in range(highest + 1)
    ]


def multiply(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def linear_dual_betti(h, limit):
    result = [h[0]]
    for n in range(1, limit + 1):
        layer = [[0] * len(h[0]) for _ in h[0]]
        for k in range(1, min(len(h), n + 1)):
            term = multiply(h[k], result[n - k])
            for i, row in enumerate(term):
                for j, x in enumerate(row):
                    layer[i][j] += (-1) ** (k + 1) * x
        assert min(map(min, layer)) >= 0
        result.append(layer)
    return result


def simultaneous(a, b):
    indices = range(len(a[0]))
    delta = [[0 for j in indices] for i in indices]
    high = []
    for x, y in zip(a, b):
        next_delta = [
            [x[i][j] - y[i][j] - delta[i][j] for j in indices] for i in indices
        ]
        h = [
            [x[i][j] - max(0, delta[i][j]) - max(0, next_delta[i][j]) for j in indices]
            for i in indices
        ]
        assert min(map(min, h)) >= 0
        high.append(h)
        delta = next_delta
    return high


def top_capacity(h, c):
    size = [[int(i == j) for j in range(len(c))] for i in range(len(c))]
    for layer in h:
        assert all(
            size[i][j] >= layer[i][j] for i in range(len(c)) for j in range(len(c))
        )
        projective = multiply(layer, c)
        size = [
            [projective[i][j] - size[i][j] for j in range(len(c))]
            for i in range(len(c))
        ]
    assert not any(any(row) for row in size)


def return_atoms(i, table):
    atoms = [w for w in table[i, i] if w and sum(WORD[a][1] == i for a in w) == 1]
    pairs = [
        (a, b) for a, x in enumerate(atoms) for b, y in enumerate(atoms) if x[-1] < y[0]
    ]
    triples = [
        (a, b, c) for a, b in pairs for c in range(len(atoms)) if (b, c) in pairs
    ]
    return {"atoms": atoms, "pairs": pairs, "triples": triples}


def main():
    table = ordered()
    matrix = [[len(table[i, j]) for j in range(4)] for i in range(4)]
    assert matrix == C
    rad = layers(table)
    tor = layers(ordered(True))
    pd = [max(n for n, h in enumerate(tor) if any(h[i])) for i in range(4)]
    corners = [corner(i, table) for i in range(4)]
    assert all(c["radical_power_dimensions"] == [20, 12, 3, 0] for c in corners[:2])
    assert pd == [13, 13, 11, 12]
    g = [1, 0, 2, 3]
    dual = [[[layer[g[i]][g[j]] for j in range(4)] for i in range(4)] for layer in tor]
    high = simultaneous(tor, dual)
    top_capacity(high, C)
    top_capacity([list(zip(*h)) for h in high], list(zip(*C)))
    proper = {}
    for mask in range(1, 15):
        vertices = [i for i in range(4) if (mask >> i) & 1]
        layers_here = relative_layers(vertices, table)
        translated = relative_layers([g[i] for i in vertices], table)
        simultaneous(
            linear_dual_betti(layers_here, 55), linear_dual_betti(translated, 55)
        )
        proper["".join(map(str, vertices))] = layers_here
    local = [return_atoms(i, table) for i in (0, 1)]
    permutation = {a: (4 if a == 3 else 3 if a == 4 else a) for a in range(8)}
    renamed_pairs = {tuple(permutation[a] for a in w) for w in local[1]["pairs"]}
    renamed_triples = {tuple(permutation[a] for a in w) for w in local[1]["triples"]}
    assert set(local[0]["triples"]) == renamed_triples == {(0, b, 7) for b in (1, 2, 3)}
    assert set(local[0]["pairs"]) - renamed_pairs == {(0, 5)}
    assert renamed_pairs - set(local[0]["pairs"]) == {(4, 7)}
    print(
        json.dumps(
            {
                "leaf_return_tables": local,
                "word": TEXT,
                "cartan": matrix,
                "ambient_radical_layers": rad,
                "proper_corner_radical_layers": proper,
                "single_corners": corners,
                "right_simple_pd": pd,
                "betti_matrices": tor,
                "balanced_betti_totals": [sum(map(sum, h)) for h in high],
                "proper_corner_numeric_comparison_through": 55,
            },
            indent=1,
        )
    )


if __name__ == "__main__":
    main()
