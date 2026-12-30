"""Construct the integral swapped-tensor detector and verify every determinant."""

import argparse
from collections import deque
from itertools import product
from math import isqrt
from pathlib import Path
import json

from sympy import Matrix, eye, zeros, ones
from sympy.polys.matrices import DomainMatrix
from sympy import ZZ


def mul(h, k):
    """Multiply the normal forms i^b j^c r^d s^e in the central product."""
    b, c, d, e = h
    B, C, D, E = k
    carry = c * B + b * B + c * C + e * E
    return ((b + B) % 2, (c + C) % 2, (d + (-1) ** e * D + 3 * carry) % 6, (e + E) % 2)


G = list(product(range(2), range(2), range(6), range(2)))
one = (0, 0, 0, 0)
i, j, r, s = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)
gens = [i, j, r, s]
w, c, z = mul(i, s), mul(r, r), mul(r, mul(r, r))


def coset(g):
    return min(g, mul(g, w))


def hmul(g, x):
    return coset(mul(g, x))


def diagonal_pair_lift(A, B):
    """Integral elementary lift of diag(Abar,Bbar) if Abar*Bbar=Bbar*Abar=1."""
    identity_matrix = eye(A.rows)
    return (
        (2 * A - A * B * A)
        .row_join(A * B - identity_matrix)
        .col_join((identity_matrix - B * A).row_join(B))
    )


def positive_lift(Q):
    # Source z-negative signed lattice of X, then C3-coinvariants and Phi3-quotient.
    S = Q[:12, :12] - Q[12:, :12]
    coin = zeros(4, 12)
    cyclo = zeros(8, 12)
    for t in range(4):
        for k in range(3):
            coin[t, 3 * t + k] = 1
        cyclo[2 * t, 3 * t] = cyclo[2 * t + 1, 3 * t + 1] = 1
        cyclo[2 * t, 3 * t + 2] = cyclo[2 * t + 1, 3 * t + 2] = -1
    pivots = [3 * t for t in range(4)]
    tpivots = [3 * t + j0 for t in range(4) for j0 in range(2)]
    QP = (coin * S)[:, pivots]
    QT = (cyclo * S)[:, tpivots]
    assert coin * S == QP * coin
    assert cyclo * S == QT * cyclo
    assert (QT - eye(8)) ** 2 == 2 * eye(8)
    E3 = diagonal_pair_lift(QP, QP - 2 * eye(4))
    # The change of rational coordinates lists (T, P, extra P).
    J3 = cyclo.col_join(coin)
    J3 = Matrix.diag(J3, eye(4))
    D = J3.inv() * Matrix.diag(QT, E3) * J3
    assert all(v.is_Integer for v in D) and D.det() == 1

    # z-pair order for X disjoint union Y=X/C3: positive representatives X,Y,
    # followed by the negative representatives X,Y.
    A2 = D.applyfunc(lambda v: int(v) % 2)
    B2 = D.inv().applyfunc(lambda v: int(v) % 2)
    E2 = diagonal_pair_lift(A2, B2)
    identity_matrix = eye(16)
    J2 = identity_matrix.row_join(-identity_matrix).col_join(
        identity_matrix.row_join(identity_matrix)
    )
    J2 = Matrix.diag(J2, identity_matrix)
    C0 = J2.inv() * Matrix.diag(D, E2) * J2
    assert all(v.is_Integer for v in C0)
    t = isqrt(max(0, -min(C0))) + 1
    C = (C0 + t * t * ones(48)).row_join(t * ones(48, 1))
    C = C.col_join((t * ones(1, 48)).row_join(eye(1)))
    return C


def sparse_lift(Q, xlabels, index, alternative):
    """Glue the cyclotomic and central quotients by the asymmetric lift."""
    projection = zeros(8, 24)
    right_i, right_z = zeros(8), zeros(8)
    for xnumber, x in enumerate(xlabels):
        y = (xnumber % 12) // 3 + 4 * (xnumber // 12)
        projection[y, xnumber] = 1
        for generator, action in [(i, right_i), (z, right_z)]:
            target = index[coset(mul(x, generator))]
            y_target = (target % 12) // 3 + 4 * (target // 12)
            action[y_target, y] = 1

    if alternative:
        top, bottom = right_i, 2 * eye(8) + right_i
    else:
        top, bottom = right_z, 2 * right_z + right_i + eye(8)
    lift = Q.row_join(projection.T * top).col_join(projection.row_join(bottom))
    # Order the two z-sheets consecutively, including X and Y in each.
    order = (
        list(range(12))
        + list(range(24, 28))
        + list(range(12, 24))
        + list(range(28, 32))
    )
    lift = lift.extract(order, order)
    fold = eye(16).row_join(eye(16))
    unsigned = (fold * lift)[:, :16]
    inverse = unsigned.inv_mod(2)
    for a in range(16):
        if inverse[a, a] == 0:
            inverse[a, a] = 2
    correction = (unsigned * inverse - eye(16)) / 2
    assert all(v.is_Integer and v >= 0 for v in correction)
    return lift.row_join(fold.T * correction).col_join(fold.row_join(inverse))


def construct(variant="positive"):
    # Four orbits of <c,z>, each listed in c-order before its z-opposite.
    xs = {coset(g) for g in G}
    first = []
    while xs:
        a = min(xs)
        block = [a, hmul(c, a), hmul(mul(c, c), a)]
        first.extend(block)
        xs.difference_update(block + [hmul(z, x) for x in block])
    xlabels = first + [hmul(z, x) for x in first]
    index = {x: t for t, x in enumerate(xlabels)}
    right = [one, i, mul(j, r), mul(j, c)]
    Q = zeros(24)
    for a, x in enumerate(xlabels):
        for f in right:
            Q[index[coset(mul(x, f))], a] += 1

    if variant == "positive":
        C = positive_lift(Q)
    else:
        C = sparse_lift(Q, xlabels, index, variant == "alternative")
    M = [[int(x) for x in C.row(row)] for row in range(C.rows)]

    def perm(g):
        """Permutation on X disjoint union Y disjoint union X/z,Y/z, and one point."""

        def xindex(j0):
            return index[hmul(g, xlabels[j0])]

        def label(block, ordinal, side):
            return 16 * side + (ordinal if block == "x" else 12 + ordinal)

        im = [None] * 49
        for ordinal in range(12):
            a = xindex(ordinal)
            for side in range(2):
                im[label("x", ordinal, side)] = label("x", a % 12, (a // 12 + side) % 2)
            im[32 + ordinal] = 32 + a % 12
        for ordinal in range(4):
            a = xindex(3 * ordinal)
            for side in range(2):
                im[label("y", ordinal, side)] = label(
                    "y", (a % 12) // 3, (a // 12 + side) % 2
                )
            im[44 + ordinal] = 44 + (a % 12) // 3
        im[48] = 48
        return im

    return {"matrix": M, "generator_permutations": [perm(g)[: C.rows] for g in gens]}


def compose(p, q):
    return tuple(p[i] for i in q)


def closure(generators, identity, operation):
    seen = {identity}
    pending = [identity]
    while pending:
        item = pending.pop()
        for g in generators:
            new = operation(item, g)
            if new not in seen:
                seen.add(new)
                pending.append(new)
    return frozenset(seen)


def orbits(labels, actions):
    remaining = set(labels)
    answer = []
    while remaining:
        first = min(remaining)
        orbit = closure(actions, first, lambda x, action: action(x))
        answer.append(sorted(orbit))
        remaining.difference_update(orbit)
    return answer


def fixed_determinant(blocks, entry):
    """Columns are orbit sums. One representative recovers each row."""
    rows = [
        [sum(entry(block[0], y) for y in column) for column in blocks]
        for block in blocks
    ]
    return int(DomainMatrix.from_list(rows, ZZ).det())


def positive_checks(matrix):
    labels = range(len(matrix))
    # The unique scalar vertex gives a further restriction on every possible
    # multiplication. The last inverse column tests modules supported away from it.
    euler = Matrix(matrix).inv()
    scalar = len(labels) - 1
    if [i for i in labels if matrix[i][i] == 1] != [scalar]:
        raise ValueError("The last label must be the only scalar vertex.")
    if any(matrix[i][scalar] != 4 or matrix[scalar][i] != 4 for i in range(scalar)):
        raise ValueError("The scalar vertex must have four-dimensional crossings.")
    column_values = sorted({int(euler[i, scalar]) for i in range(scalar)})
    if column_values != [28, 44, 364, 564] or euler[scalar, scalar] != -38015:
        raise ValueError("The inverse Cartan column differs from the certificate.")
    kernel_lower = [
        [max(0, 16 - matrix[i][j] + int(i == j)) for j in range(scalar)]
        for i in range(scalar)
    ]
    kernel_dimension = sum(map(sum, kernel_lower))
    kernel_even_ext = sum(
        kernel_lower[i][j] * int(euler[j, scalar])
        for i, j in product(range(scalar), repeat=2)
    )
    if (kernel_dimension, kernel_even_ext) != (6932, 286832):
        raise ValueError("The lower bounds at the scalar vertex do not match.")
    for i in labels:
        if all(euler[j, i] <= int(i == j) for j in labels):
            raise ValueError("A left simple passes the projective-dimension-one test.")
        if all(euler[i, j] <= int(i == j) for j in labels):
            raise ValueError("A right simple passes the projective-dimension-one test.")

    return {
        "off_diagonal_scalar_inverse_column": column_values,
        "scalar_inverse_diagonal": int(euler[scalar, scalar]),
        "minimum_kernel_dimension": kernel_dimension,
        "minimum_even_ext_from_kernel": kernel_even_ext,
    }


def sparse_checks(matrix, group):
    """Check all possible primitive paths into the six retained double slots."""
    labels = range(len(matrix))
    if any(matrix[i][i] != 1 for i in labels) or sum(map(sum, matrix)) != 712:
        raise ValueError("The sparse scalar-corner table has changed.")
    allowed = {
        (a, b)
        for a, b in product(labels, repeat=2)
        if a != b and matrix[a][b] and not any(p[a] == b and p[b] == a for p in group)
    }

    def paths(prefix, target):
        last = prefix[-1]
        if last == target:
            yield prefix
            return
        for nxt in labels:
            if (last, nxt) not in allowed or nxt in prefix:
                continue
            if (nxt == target or matrix[nxt][target]) and all(
                matrix[x][nxt] for x in prefix
            ):
                yield from paths(prefix + (nxt,), target)

    expected = {
        (32, 39): {(32, 0, 39), (32, 16, 39)},
        (39, 32): {(39, 7, 32), (39, 23, 32)},
        (0, 7): {(0, 39, 7)},
        (7, 0): {(7, 32, 0)},
        (16, 23): {(16, 39, 23)},
        (23, 16): {(23, 32, 16)},
    }
    for (a, b), value in expected.items():
        if matrix[a][b] != 1 or set(paths((a,), b)) != value:
            raise ValueError(f"Unexpected paths for the retained slot {(a, b)}.")
        for path in value:
            if any(matrix[i][j] != 1 for i, j in zip(path, path[1:])):
                raise ValueError("A retained arrow slot is not one-dimensional.")
    if any(matrix[i][j] for i, j in [(0, 23), (23, 0), (16, 7), (7, 16)]):
        raise ValueError("The unmatched branches must have zero Hom.")
    vertices = (32, 39, 0, 16, 7, 23)
    if not any(tuple(p[v] for v in vertices) == (32, 39, 16, 0, 23, 7) for p in group):
        raise ValueError("Missing simultaneous branch exchange.")
    return {
        "permitted_primitive_slots": len(allowed),
        "double_product_slots": len(expected),
    }


def alternative_checks(matrix):
    """Check the two nonscalar ends with a common unique reciprocal neighbor."""
    labels = range(len(matrix))
    for end in (12, 28):
        neighbors = [
            i for i in labels if i != end and matrix[end][i] and matrix[i][end]
        ]
        if matrix[end][end] != 2 or neighbors != [44]:
            raise ValueError("Unexpected radical corner or reciprocal neighbors.")
        if matrix[end][44] != 1 or matrix[44][end] != 1:
            raise ValueError("The two crossings at each end must be one-dimensional.")
    if matrix[44][44] != 1 or matrix[12][28] or matrix[28][12]:
        raise ValueError("The two ends must be orthogonal and their neighbor scalar.")
    dimension = sum(map(sum, matrix))
    if dimension != 900:
        raise ValueError("Unexpected dimension for the alternative lift.")
    return {"dimension": dimension, "ends": [12, 28], "unique_neighbor": 44}


def verify(certificate, variant="positive"):
    matrix = certificate["matrix"]
    permutations = [tuple(p) for p in certificate["generator_permutations"]]
    labels = tuple(range(49 if variant == "positive" else 48))
    if len(matrix) != len(labels) or any(len(row) != len(labels) for row in matrix):
        raise ValueError(f"Expected a square matrix on {len(labels)} labels.")
    if any(
        type(x) is not int or x < (1 if variant == "positive" else 0)
        for row in matrix
        for x in row
    ):
        raise ValueError("Invalid Cartan matrix entry.")
    for p in permutations:
        if sorted(p) != list(labels):
            raise ValueError("Invalid label permutation.")
        if any(
            matrix[p[a]][p[b]] != matrix[a][b] for a, b in product(labels, repeat=2)
        ):
            raise ValueError("A generator does not preserve the matrix.")

    # Enumerate subgroups of the actual permutation group supplied in the
    # certificate. The central-product presentation is only used to generate it.
    group = sorted(closure(permutations, labels, compose))
    if len(group) != 48:
        raise ValueError("Expected a group of order 48.")
    index = {p: i for i, p in enumerate(group)}
    table = [[index[compose(p, q)] for q in group] for p in group]
    identity = index[labels]
    trivial = frozenset([identity])
    todo = deque([((), trivial)])
    found = {trivial}
    while todo:
        generators, subgroup = todo.popleft()
        blocks = orbits(labels, [group[g].__getitem__ for g in generators])
        if fixed_determinant(blocks, lambda a, b: matrix[a][b]) != 1:
            raise ValueError(
                f"A seed subgroup of order {len(subgroup)} has determinant different from one."
            )
        for g in range(len(group)):
            if g in subgroup:
                continue
            extended = generators + (g,)
            larger = closure(extended, identity, lambda x, y: table[x][y])
            if larger not in found:
                found.add(larger)
                todo.append((extended, larger))

    def pair_action(p):
        return lambda x: (p[x[0]], p[x[1]])

    actions = [pair_action(p) for p in permutations]
    actions.append(lambda x: (x[1], x[0]))
    blocks = orbits(product(labels, repeat=2), actions)
    determinant = fixed_determinant(
        blocks, lambda x, y: matrix[x[0]][y[0]] * matrix[x[1]][y[1]]
    )
    if (len(found), len(blocks), determinant) != (
        80,
        64 if variant == "positive" else 59,
        -1,
    ):
        raise ValueError(
            "Incorrect subgroup count, square orbit count or square determinant."
        )
    if variant == "sparse":
        details = sparse_checks(matrix, group)
    elif variant == "alternative":
        details = alternative_checks(matrix)
    else:
        details = positive_checks(matrix)
    return {
        "labels": len(labels),
        "minimum": min(min(row) for row in matrix),
        "maximum": max(max(row) for row in matrix),
        "group_order": len(group),
        "subgroups": len(found),
        "all_subgroup_determinants": 1,
        **details,
        "square_orbits": len(blocks),
        "swapped_square_determinant": determinant,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--verify", action="store_true", help="check an existing certificate"
    )
    variant = parser.add_mutually_exclusive_group()
    variant.add_argument(
        "--sparse",
        dest="variant",
        action="store_const",
        const="sparse",
        help="use the 48-vertex table with scalar corners",
    )
    variant.add_argument(
        "--alternative",
        dest="variant",
        action="store_const",
        const="alternative",
        help="use the 48-vertex table of total dimension 900",
    )
    parser.set_defaults(variant="positive")
    parser.add_argument("--certificate", type=Path)
    args = parser.parse_args()
    if args.certificate is None:
        prefix = "integral" if args.variant == "positive" else args.variant
        filename = f"{prefix}-swap-detector.json"
        args.certificate = (
            Path(__file__).resolve().parents[2]
            / "data/cartan-determinant-counterexample"
            / filename
        )
    if args.verify:
        certificate = json.loads(args.certificate.read_text())
    else:
        certificate = construct(args.variant)
    result = verify(certificate, args.variant)
    if not args.verify:
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(
            json.dumps(certificate, separators=(",", ":")) + "\n"
        )
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
