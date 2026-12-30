"""Exact sign and commutant certificates for FD Atlas Problem 10.5."""
import argparse
import json
from collections import deque
from pathlib import Path

from sage.all import QQ, block_matrix, identity_matrix, matrix, zero_matrix


PRIMES = (2, 3, 5)
CYCLES = ((0, 1, 2, 3), (0, 4, 5, 6), (0, 7, 8, 9, 10, 11))


def make_edges():
    edges = []
    for polygon, vertices in enumerate(CYCLES):
        for index, start in enumerate(vertices):
            end = vertices[(index + 1) % len(vertices)]
            u, v = (end, start) if index % 2 else (start, end)
            twist = 1 << polygon if index + 1 == len(vertices) else 0
            edges.append((u, v, twist, polygon))
    return edges


def transport(edges, basis_mask):
    """Solve h_v = sigma_a(h_u) with a positive sign at vertex 0."""
    neighbors = [[] for _ in range(12)]
    for u, v, twist, _ in edges:
        factor = -1 if twist & basis_mask else 1
        neighbors[u].append((v, factor))
        neighbors[v].append((u, factor))
    signs = {0: 1}
    queue = deque([0])
    while queue:
        u = queue.popleft()
        for v, factor in neighbors[u]:
            value = signs[u] * factor
            if v in signs:
                if signs[v] != value:
                    return None
            else:
                signs[v] = value
                queue.append(v)
    assert len(signs) == 12
    return [signs[v] for v in range(12)]


def check_extension(p, conjugate):
    root = matrix(QQ, [[0, p], [1, 0]])
    z = zero_matrix(QQ, 2)
    eye = identity_matrix(QQ, 2)
    sign = -1 if conjugate else 1
    twist = matrix(QQ, [[1, 0], [0, sign]])
    x = block_matrix([[root, twist], [z, root]])
    y = block_matrix([[eye, z], [z, z]])
    generator = block_matrix([[sign * root, z], [z, root]])
    assert generator ** 2 == p * identity_matrix(QQ, 4)
    assert generator * x == x * generator and generator * y == y * generator
    columns = []
    for i in range(4):
        for j in range(4):
            unit = zero_matrix(QQ, 4)
            unit[i, j] = 1
            columns.append((unit * x - x * unit).list() +
                           (unit * y - y * unit).list())
    dim = int(16 - matrix(QQ, columns).rank())
    assert dim == 2
    return dim


def certificate():
    edges = make_edges()
    assert len(edges) == len({(u, v) for u, v, _, _ in edges}) == 14
    assert not ({u for u, _, _, _ in edges} & {v for _, v, _, _ in edges})
    tree = [edge for edge in edges if not edge[2]]
    assert len(tree) == 11 and transport(tree, 0) == [1] * 12
    assert [s for s in range(8) if transport(edges, s)] == [0]
    first_two_fixed = [s for s in range(8) if not (s & 3)]
    assert first_two_fixed == [0, 4]
    assert len({s ^ b for s in first_two_fixed for b in [0, 1, 2]}) == 6
    deletions = []
    for index, (_, _, _, polygon) in enumerate(edges):
        remaining = edges[:index] + edges[index + 1:]
        fixed = [s for s in range(8) if transport(remaining, s)]
        assert fixed == [0, 1 << polygon]
        deletions.append(dict(edge=index, prime=PRIMES[polygon],
                              signs=transport(remaining, 1 << polygon)))
    return dict(vertices=12, arrows=edges, dimension=8 * (12 + len(edges)),
                deletions=deletions, commutant_dimensions={
                    str(p): [check_extension(p, c) for c in (False, True)]
                    for p in PRIMES})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = certificate()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("Verified 14 arrow deletions and 6 rational commutants.")
