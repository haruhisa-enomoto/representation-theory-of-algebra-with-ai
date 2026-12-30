"""Integer corner counts for the outer pairing algebra, independent of its pairings."""

from math import gcd
import json
from pathlib import Path

SOURCE = Path("data/gorenstein-symmetry-counterexample/schurian-hosts.json")


def cartan(base, satellites, r):
    C = [row.copy() for row in base]
    j = len(C) - 1
    q0 = [row[j] for row in C]
    for row, val in zip(C, q0):
        row.extend([val] * satellites)
    C += [q0 + [int(i == k) for k in range(satellites)] for i in range(satellites)]
    q = [row[j] for row in C]
    for row, val in zip(C, q):
        row.append(val)
    C.append([r * val for val in q] + [1])
    b = len(C) - 1
    new_columns = list(zip(C[j], C[b]))
    k = [row[b] for row in C]
    for row, vals in zip(C, new_columns):
        row.extend(vals)
    C += [k + [1, 1], k + [r, 1]]
    return C


def congruence_probe(A, B, n):
    """A row annihilating A but not B modulo prime power n, or None."""
    m, d = len(A), len(A[0])
    A = [[x % n for x in row] for row in A]
    U = [[int(i == j) for j in range(m)] for i in range(m)]
    for k in range(m):
        pivot = min(
            (
                (n if A[i][j] == 0 else gcd(n, A[i][j]), i, j)
                for i in range(k, m)
                for j in range(k, d)
            ),
            default=(n, k, k),
        )
        g, i, j = pivot
        if g < n:
            A[i], A[k] = A[k], A[i]
            U[i], U[k] = U[k], U[i]
            for row in A:
                row[j], row[k] = row[k], row[j]
            inv = pow(A[k][k] // g, -1, n)
            A[k] = [(x * inv) % n for x in A[k]]
            U[k] = [(x * inv) % n for x in U[k]]
            for i in range(k + 1, m):
                t = A[i][k] // g
                A[i] = [(x - t * y) % n for x, y in zip(A[i], A[k])]
                U[i] = [(x - t * y) % n for x, y in zip(U[i], U[k])]
            # The column operation clearing row k affects only this row.
            for j in range(k + 1, d):
                A[k][j] = 0
        w = [(n // g * x) % n for x in U[k]]
        values = [sum(x * y for x, y in zip(w, col)) % n for col in zip(*B)]
        if any(values):
            return w, next(i for i, x in enumerate(values) if x), values
    return None


def first_failure(C, moduli):
    Ct = list(zip(*C))
    for n in moduli:
        witness = congruence_probe(C, Ct, n)
        if witness:
            w, i, values = witness
            assert all(sum(x * y for x, y in zip(w, col)) % n == 0 for col in zip(*C))
            assert sum(x * y for x, y in zip(w, C[i])) % n == values[i] != 0
            return n, i, values[i]
    return None


def two_layers(cartan):
    transpose = list(map(list, zip(*cartan)))
    return [row + dual for row, dual in zip(cartan, transpose)] + [
        dual + row for row, dual in zip(cartan, transpose)
    ]


def select(cartan, order):
    return [[cartan[i][j] for j in order] for i in order]


def main():
    hosts = json.loads(SOURCE.read_text())["constructions"]
    report = {"satellite_tests": []}
    for name, host in hosts.items():
        for branching in range(2, 8):
            for count in range(branching, branching + 7):
                matrix = cartan(host["cartan"], count, branching)
                modulus = 5 if name == "5376" else 8
                failure = first_failure(matrix, [modulus])
                assert failure
                report["satellite_tests"].append(
                    {
                        "host": name,
                        "branching": branching,
                        "satellites": count,
                        "dimension": sum(map(sum, matrix)),
                        "witness_row": failure[1],
                        "modulus": failure[0],
                        "nonzero_residue": failure[2],
                    }
                )
                if name == "7708" and branching == count == 2:
                    for modulus in [2, 4]:
                        assert first_failure(matrix, [modulus]) is None
                        assert (
                            first_failure(list(map(list, zip(*matrix))), [modulus])
                            is None
                        )
    report["cyclic_one_mark_parity"] = {}
    for name, host in hosts.items():
        base = host["cartan"]
        upper = [
            i for i, label in enumerate(host["vertices"]) if label.startswith("U3")
        ]
        assert upper == list(range(35, 40))
        assert all(sum(base[i][j] for j in upper) % 2 == 0 for i in range(40))
        assert all(sum(base[i][j] for i in upper) % 2 == 0 for j in range(40))
        residues = [base[i][40] % 2 for i in upper]
        assert residues == [1, 0, 0, 0, 0]
        report["cyclic_one_mark_parity"][name] = {
            "support": upper,
            "marked_column_residues": residues,
        }
    both = two_layers(hosts["7708"]["cartan"])
    u, j = 16, 40
    counts = [
        both[u][j],
        both[j][u],
        sum(both[u]),
        sum(both[j]),
        sum(row[j] for row in both),
    ]
    assert counts == [1, 0, 1197, 1198, 1198]
    report["source_line_corner"] = {
        "source_attachment": u,
        "marked_vertex": j,
        "two_corner_entries_and_three_sums": counts,
    }
    order = list(range(40)) + list(range(41, 82)) + [40]
    ordered = select(both, order)
    double = cartan(ordered, 0, 2)
    assert sum(map(sum, double)) == 168542
    report["two_markers"] = {
        "vertices": len(double),
        "dimension": sum(map(sum, double)),
    }
    other_mark = order.index(81)
    marked = order.index(40)
    expanded = [row.copy() for row in double]
    for row in expanded[-2:]:
        for col, base_row in enumerate(ordered):
            row[col] += 2 * base_row[other_mark]
    assert sum(map(sum, expanded)) == 173334
    residual = []
    for row in expanded[-3:]:
        residual.append(
            [
                row[-3] - row[marked],
                row[-2] - row[other_mark],
                row[-1] - 2 * row[marked],
            ]
        )
    assert residual == [[-1, -1, -3], [-2, -2, -5], [-2, -1, -5]]
    report["full_return"] = {"dimension": 173334, "residual_matrix": residual}
    one = select(both, list(range(40)) + list(range(41, 81)) + [40])
    report["one_marker"] = []
    for count in [0, 2]:
        matrix = cartan(one, count, 2)
        failure = first_failure(matrix, [64])
        assert failure
        report["one_marker"].append(
            {
                "satellites": count,
                "dimension": sum(map(sum, matrix)),
                "modulus": 64,
                "witness_row": failure[1],
                "nonzero_residue": failure[2],
            }
        )
    # Keep the first mark in its original position for this certificate.
    original = select(both, list(range(81)))
    x = [a for a in (10, -2, 1, 12, -10, -2, 0, 0) for _ in range(5)] + [0]
    x += [a for a in (-4, 0, -1, 4, 0, 0, 0, 0) for _ in range(5)]
    assert all(sum(a * b for a, b in zip(x, col)) % 64 == 0 for col in zip(*original))
    assert sum(a * b for a, b in zip(x, original[40])) % 64 == 32
    assert original[10][40] == 2 and original[40][10] == 1
    report["one_marker_general_return_mod_64"] = x + [0, 32, -32]
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
