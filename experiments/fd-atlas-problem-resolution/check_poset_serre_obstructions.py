"""Screen small incidence algebras using only their posets and integer matrices."""

import argparse
import json
import platform
from pathlib import Path

from sage.all import Posets, QQ, ZZ, matrix
from sage.version import version as sage_version


def cover_obstruction(n, edges, triangle_boundaries, sheets):
    """Gauge a prime-order edge cocycle to zero on a spanning tree."""
    from sage.all import GF, Graph

    graph = Graph([list(range(n)), edges], format="vertices_and_edges")
    tree = graph.min_spanning_tree()
    edge_index = {edge: i for i, edge in enumerate(edges)}
    equations = list(triangle_boundaries)
    for i, j, _ in tree:
        row = [0] * len(edges)
        row[edge_index[tuple(sorted((i, j)))]] = 1
        equations.append(row)
    cocycles = matrix(GF(sheets), len(equations), len(edges), equations).right_kernel()
    for weights in cocycles:
        if weights.is_zero():
            continue
        cover = matrix.identity(ZZ, sheets * n)
        for (i, j), weight in zip(edges, weights):
            for sheet in range(sheets):
                cover[sheets*i + sheet, sheets*j + (sheet + int(weight)) % sheets] = 1
        polynomial = (cover.inverse() * cover.transpose()).minpoly()
        if any(e != 1 or not f.is_cyclotomic() for f, e in polynomial.factor()):
            return {"sheets": sheets, "weights": list(map(int, weights)),
                    "minimal_polynomial": str(polynomial)}
    return None


def screen(poset):
    if not poset.is_connected():
        return "disconnected", None

    vertices = list(poset.linear_extension())
    n = len(vertices)
    zeta = matrix(ZZ, n, n, lambda i, j: int(poset.le(vertices[i], vertices[j])))
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if zeta[i, j]]
    edge_index = {edge: i for i, edge in enumerate(edges)}
    triangle_boundaries = []
    for i, j in edges:
        for k in range(j + 1, n):
            if (j, k) in edge_index:
                boundary = [0] * len(edges)
                for edge, sign in [((i, j), 1), ((j, k), 1), ((i, k), -1)]:
                    boundary[edge_index[edge]] = sign
                triangle_boundaries.append(boundary)
    rank_two = matrix(QQ, len(triangle_boundaries), len(edges), triangle_boundaries).rank()
    betti = len(edges) - n + 1 - rank_two
    if betti == 0:
        return "finite_character_group_exponent", None

    serre = zeta.inverse() * zeta.transpose()
    factors = serre.minpoly().factor()
    if any(power != 1 or not factor.is_cyclotomic() for factor, power in factors):
        return "infinite_order_on_K0", None
    witness = {"vertices": n, "strict_comparabilities": edges, "betti": int(betti)}
    for sheets in (2, 3):
        cover = cover_obstruction(n, edges, triangle_boundaries, sheets)
        if cover is not None:
            witness["cover"] = cover
            return f"infinite_order_on_{sheets}_cover", witness
    return "survives", witness


def replay_covers(path):
    """Check stored exclusions by modular matrix powers instead of factorization."""
    from math import lcm

    from sage.all import GF, euler_phi

    report = json.loads(path.read_text())
    for witness in report["base_screen_candidates"]:
        certificate = witness.get("cover")
        if certificate is None:
            continue
        n, r = witness["vertices"], certificate["sheets"]
        edges = list(map(tuple, witness["strict_comparabilities"]))
        weights = dict(zip(edges, certificate["weights"], strict=True))
        for i, j in edges:
            for k in range(j + 1, n):
                if (j, k) in weights:
                    if (weights[i, j] + weights[j, k] - weights[i, k]) % r:
                        raise ValueError("Inconsistent cover triangle")
        size = n * r
        # A finite-order rational eigenvalue has order u with phi(u) <= size.
        exponent = lcm(*(u for u in range(1, 2 * size**2 + 1)
                         if euler_phi(u) <= size))
        field = GF(1009)
        def comparable(i, j):
            x, a = divmod(i, r)
            y, b = divmod(j, r)
            if x == y:
                return int(a == b)
            return int((x, y) in weights and (b - a - weights[x, y]) % r == 0)
        zeta = matrix(field, size, size, comparable)
        if (zeta.inverse() * zeta.transpose())**exponent == matrix.identity(field, size):
            raise ValueError("Modular replay did not certify infinite order")
        print(f"Confirmed {n}-point candidate, {r}-sheet certificate")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=7)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--replay", action="store_true", help="Verify covers in the existing output")
    args = parser.parse_args()
    if args.replay:
        replay_covers(args.output)
        return
    rows, certificates = [], []
    for n in range(1, args.max_n + 1):
        counts = {name: 0 for name in (
            "disconnected", "finite_character_group_exponent", "infinite_order_on_K0", "infinite_order_on_2_cover", "infinite_order_on_3_cover", "survives"
        )}
        for poset in Posets(n):
            outcome, witness = screen(poset)
            counts[outcome] += 1
            if witness is not None:
                certificates.append(witness)
        rows.append({"n": n, "total": sum(counts.values()), **counts})
        print(rows[-1], flush=True)
    report = {"sage": sage_version, "python": platform.python_version(),
              "rows": rows, "base_screen_candidates": certificates}
    args.output.write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
