"""Finite combinatorics of legal bonds on pentagon necklaces, over Q."""

from itertools import combinations, product

from sympy import Matrix, zeros


def legal(a, b):
    if a[0] == b[0]:
        return a[1] != b[1]
    return a[0] == "+"


def arrows(signs, colors):
    return tuple(zip(signs, colors, strict=True))


def physical(start, word):
    steps = []
    for sign, color in word:
        steps.append((start, sign, color))
        start = (start + (1 if sign == "+" else -1)) % 5
    assert start == steps[0][0]
    return min(tuple(steps[h:] + steps[:h]) for h in range(len(steps)))


def visible(complement, remainder):
    """Test the product of the two open classes on matching homology."""
    word = complement + remainder
    n = len(word)
    bonds = [j for j in range(n) if legal(word[j], word[(j + 1) % n])]
    middle = len(complement)
    if middle == 3:
        if any(j in bonds for j in range(2)):
            return False
        d = 0
        chain = {(middle,): 1, (middle + 1,): -1}
    else:
        adjacent = [j for j in range(2) if j in bonds and j + 1 in bonds]
        if not adjacent:
            return False
        j = adjacent[0]
        d = 1
        chain = {
            (j, middle): 1,
            (j + 1, middle): -1,
            (j, middle + 1): -1,
            (j + 1, middle + 1): 1,
        }

    def faces(size):
        return [
            indices
            for indices in combinations(bonds, size)
            if all((v - u) % n not in (1, n - 1) for u, v in combinations(indices, 2))
        ]

    basis, bigger = faces(d + 1), faces(d + 2)
    assert set(chain) <= set(basis)
    boundary = zeros(len(basis), len(bigger))
    for col, simplex in enumerate(bigger):
        for i in range(len(simplex)):
            boundary[basis.index(simplex[:i] + simplex[i + 1 :]), col] = (-1) ** i
    v = Matrix([chain.get(simplex, 0) for simplex in basis])
    return boundary.row_join(v).rank() > boundary.rank()


def positive_return(color):
    return arrows("+++", (color, 1 - color, color))


def raw_counts():
    for t in (0, 1):
        ret = positive_return(t)
        counts = []
        for signs in ("---", "-+++", "+-++", "++-+", "+++-"):
            valid = [
                cols
                for cols in product((0, 1), repeat=len(signs))
                if visible(arrows(signs, cols), ret)
            ]
            counts.append(len(valid))
        assert counts == [2, 4, 0, 8, 8]
        print("Raw donors at return color", t, counts, flush=True)


def hall_counts():
    # Each of the eight 2-action tops has the same set of possible projected
    # readings into its fixed positive return. Count distinct physical sources.
    sources = set()
    for x, t, p, d, q in product((1, 2, 3), (0, 1), (0, 1), (0, 1), (0, 1)):
        comp = arrows("++-+", (p, 1 - p, d, q))
        sources.add(physical(x, comp + positive_return(t)))
    assert len(sources) == 48
    print("Double-action positive rows: 48 rows,", len(sources), "sources")
    for x, t, p, d in product((1, 2), (0, 1), (0, 1), (0, 1)):
        comp = arrows("+++-", (p, 1 - p, p, d))
        sources.add(physical(x, comp + positive_return(t)))
        comp = arrows("---", (d, d, d))
        sources.add(physical(x, comp + positive_return(t)))
    assert len(sources) == 64
    print("Add selected single-action positive rows: 64 rows,", len(sources), "sources")
    for z, p, d in product((3, 4), (0, 1), (0, 1)):
        comp = arrows("+++-", (p, 1 - p, p, d))
        sources.add(physical(z, comp + arrows("--", (d, d))))
        sources.add(physical(z, arrows("-----", (d,) * 5)))
    assert len(sources) == 66
    print("Add protected negative rows: 72 rows,", len(sources), "sources")
    print(
        "Totals by expanded length:",
        {n: sum(len(w) == n for w in sources) for n in (5, 6, 7)},
    )


def mixed_returns():
    # The new negative arrow starts at site 2; the two other blocks are
    # successively alternating positive triples. Their colors can be independent.
    sources = set()
    for negative, first, second in product((0, 1), repeat=3):
        comp = arrows("-+++", (negative, first, 1 - first, first))
        ret = positive_return(second)
        assert visible(comp, ret)
        sources.add(physical(2, comp + ret))
    assert len(sources) == 8
    assert all(
        next(site for site, sign, _ in word if sign == "-") == 2 for word in sources
    )
    print("New seven-arrow cyclic sources from the four shared actions:", len(sources))


if __name__ == "__main__":
    raw_counts()
    hall_counts()
    mixed_returns()
