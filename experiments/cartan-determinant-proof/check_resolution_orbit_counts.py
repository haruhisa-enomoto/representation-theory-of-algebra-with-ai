"""Exact arithmetic on existing formal tables; no algebra realization asserted."""

CASES = {
    "claim12": (
        [[2, 3], [3, 4]],
        [
            [[1, 0], [0, 1]],
            [[0, 2], [2, 0]],
            [[5, 1], [1, 3]],
            [[6, 0], [0, 5]],
            [[0, 4], [4, 0]],
            [[4, 0], [0, 1]],
        ],
    ),
    "claim48": (
        [[15, 14], [14, 13]],
        [
            [[1, 0], [0, 1]],
            [[0, 3], [3, 0]],
            [[4, 3], [17, 5]],
            [[18, 0], [0, 21]],
            [[0, 14], [0, 0]],
        ],
    ),
}


def col(matrix, i):
    return [row[i] for row in matrix]


def pairing(cartan, x, y):
    return sum(x[i] * cartan[i][j] * y[j] for i in range(2) for j in range(2))


for name, (cartan, betti) in CASES.items():
    boundary = [[0, 0], [0, 0]]
    capacity = [[0, 0], [0, 0]]
    for i in range(2):
        for j in range(2):
            radical = sum(
                pairing(cartan, col(b, i), col(b, j))
                - sum(x * y for x, y in zip(col(b, i), col(b, j)))
                for b in betti
            )
            boundary[i][j] = sum(
                (-1) ** (ell - k - 1)
                * pairing(cartan, col(betti[k], i), col(betti[ell], j))
                for k in range(len(betti))
                for ell in range(k + 1, len(betti))
            )
            capacity[i][j] = radical - boundary[i][j]
    print(name, "N =", boundary, "L =", capacity)
    assert all(value >= 0 for row in boundary + capacity for value in row)
