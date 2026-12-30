"""Nine-bit coefficient, completion, and three-bit face records for the rational rank-23 cube."""

from collections import Counter
from itertools import combinations

EDGES = [(0, 1), (1, 0), (0, 2), (2, 3), (3, 0), (1, 2), (3, 2), (2, 1), (3, 0), (2, 1)]
FACES = [(1, 3, 4, 5), (0, 4, 5, 6), (1, 2, 7), (0, 6, 7, 8), (1, 3, 8, 9), (0, 2, 9)]
MARK = {1, 3, 10, 12, 14}
CODE = [
    390,
    30,
    213,
    281,
    300,
    43,
    393,
    203,
    332,
    339,
    319,
    431,
    223,
    463,
    351,
    471,
    4,
    2,
    1,
    264,
    24,
    464,
    496,
    503,
]
M, R, T, B = 15, 21, 22, 23


def sub(a, b):
    return a & ~b == 0


def coeff(i, j):
    if i == j:
        return True
    if i == 20:
        return j in MARK
    if j == 20:
        return False
    if i < 10 <= j < 16:
        return i in FACES[j - 10]
    if 16 <= i and j < 10:
        return i - 16 in EDGES[j]
    return 16 <= i and 10 <= j < 16 and any(i - 16 in EDGES[e] for e in FACES[j - 10])


def expanded(i, j):
    if i == j:
        return True
    if i < 21:
        return coeff(i, j) if j < 21 else j == B and coeff(i, M)
    return (i == R and j in (M, T, B)) or (i == T and j == B)


def completion():
    counts = Counter()
    sizes = Counter()
    residuals = set()
    for mask in range(512):
        below = [i for i in range(21) if sub(CODE[i], mask)]
        if mask in CODE[:21] or all(
            coeff(i, j) or coeff(j, i) for i, j in combinations(below, 2)
        ):
            counts["completed"] += 1
            counts["empty below"] += int(not below)
            continue
        above = frozenset(i for i in range(21) if sub(mask, CODE[i]))
        residuals.add(above)
    for above in residuals:
        unseen = set(above)
        shape = []
        while unseen:
            component = {next(iter(unseen))}
            while True:
                step = {
                    i
                    for i in above
                    if any(coeff(i, j) or coeff(j, i) for j in component)
                }
                if step == component:
                    break
                component = step
            unseen -= component
            assert any(all(coeff(i, j) for j in component) for i in component)
            shape.append(len(component))
        sizes[tuple(sorted(shape))] += 1
    assert counts == {"completed": 192, "empty below": 40}
    assert len(residuals) == 61
    print(
        "Completed masks",
        counts,
        "residual upsets",
        len(residuals),
        "component sizes",
        sizes,
    )


def verify_fibres():
    # The source code distinguishes cells over the anchor; at ordinary sites only V,c,e,f occur.
    types = ("V", "c", "e", "f", "t", "w", "h", "r", "D", "L", "bc", "be", "bf")
    fac = {
        "V": 7,
        "c": 3,
        "e": 5,
        "f": 6,
        "t": 7,
        "w": 6,
        "h": 3,
        "r": 7,
        "D": 6,
        "L": 3,
        "bc": 3,
        "be": 5,
        "bf": 6,
    }
    faceup = {
        "V": {"V"},
        "c": {"c", "V", "bc"},
        "e": {"e", "V", "be"},
        "f": {"f", "V", "bf"},
        "t": {"t"},
        "w": {"w", "t", "bf"},
        "h": {"h", "t", "bc"},
        "r": {"r", "t", "V"},
        "D": {"D", "w", "r", "f", "t", "V", "bf"},
        "L": {"L", "h", "r", "c", "t", "V", "bc"},
        "bc": {"bc"},
        "be": {"be"},
        "bf": {"bf"},
    }
    cells = []
    for q in range(21):
        for x in types:
            if q != M and x not in ("V", "c", "e", "f", "bc", "be", "bf"):
                continue
            col = q
            if q == M:
                if x in ("r", "D", "L"):
                    col = R
                elif x in ("t", "w", "h"):
                    col = T
                elif x.startswith("b"):
                    col = B
            cells.append((q, x, CODE[col], fac[x], x.startswith("b")))
    for q, x, num, f, isb in cells:
        for qq, y, num1, g, jsb in cells:
            assert (sub(num, num1) and sub(f, g) and (not isb or jsb)) == (
                coeff(q, qq) and y in faceup[x]
            )
    assert len(cells) ** 2 == 23_409
    print("Source and face comparisons checked", len(cells) ** 2)


if __name__ == "__main__":
    assert all(
        expanded(i, j) == sub(CODE[i], CODE[j]) for i in range(24) for j in range(24)
    )
    completion()
    verify_fibres()
