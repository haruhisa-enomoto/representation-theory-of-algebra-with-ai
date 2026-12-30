"""Exact principal-Green states for packet-restoration fibers.

The ambient matrix convention is the plus AR Euler matrix used in the OP
campaign.  A closed base is represented by a bitmask of kept indecomposables;
its complement is the principal deleted pattern on which the Green solve is
performed.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from typing import Iterable


def bits(mask: int) -> list[int]:
    return [index for index in range(mask.bit_length()) if mask >> index & 1]


def exact(value: Fraction) -> int | str:
    if value.denominator == 1:
        return int(value)
    return f"{value.numerator}/{value.denominator}"


def inverse(matrix: list[list[int]]) -> list[list[Fraction]] | None:
    n = len(matrix)
    if n == 0:
        return []
    augmented = [
        [Fraction(value) for value in row]
        + [Fraction(i == j) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for column in range(n):
        pivot = next(
            (row for row in range(column, n) if augmented[row][column]), None
        )
        if pivot is None:
            return None
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        value = augmented[column][column]
        augmented[column] = [entry / value for entry in augmented[column]]
        for row in range(n):
            if row == column or not augmented[row][column]:
                continue
            value = augmented[row][column]
            augmented[row] = [
                left - value * right
                for left, right in zip(augmented[row], augmented[column])
            ]
    return [row[n:] for row in augmented]


def restrict(matrix: list[list[int]], vertices: Iterable[int]) -> list[list[int]]:
    selected = list(vertices)
    return [[matrix[i][j] for j in selected] for i in selected]


def row_vector(vector, matrix):
    return [
        sum(vector[i] * matrix[i][j] for i in range(len(vector)))
        for j in range(len(matrix))
    ]


def column_vector(matrix, vector):
    return [
        sum(row[j] * vector[j] for j in range(len(vector))) for row in matrix
    ]


def ambient_phi(mesh: dict) -> list[list[int]]:
    n = mesh["n"]
    matrix = [[int(i == j) for j in range(n)] for i in range(n)]
    for target in range(n):
        incoming = mesh["radp"][target] if mesh["proj"][target] else mesh["mid"][target]
        for source in incoming:
            matrix[source][target] -= 1
        if target in mesh["tau"]:
            matrix[mesh["tau"][target]][target] += 1
    return matrix


def arrow_graph(mesh: dict) -> dict[int, set[int]]:
    graph = {vertex: set() for vertex in range(mesh["n"])}
    for target in range(mesh["n"]):
        incoming = mesh["radp"][target] if mesh["proj"][target] else mesh["mid"][target]
        for source in incoming:
            graph[source].add(target)
            graph[target].add(source)
    return graph


def neighborhood(
    graph: dict[int, set[int]], starts: Iterable[int], radius: int
) -> list[int]:
    seen = set(starts)
    frontier = set(starts)
    for _ in range(radius):
        frontier = set().union(*(graph[vertex] for vertex in frontier)) - seen
        seen |= frontier
    return sorted(seen)


def _green_extended(
    principal_inverse: list[list[Fraction]],
    deleted: list[int],
    mesh: dict,
    base: int,
    side: str,
) -> tuple[Fraction, ...]:
    if side == "Q":
        wall = [int(mesh["proj"][vertex]) for vertex in deleted]
        solution = row_vector(wall, principal_inverse)
    else:
        wall = [int(mesh["inj"][vertex]) for vertex in deleted]
        solution = column_vector(principal_inverse, wall)
    if not all(value > 0 for value in solution):
        raise AssertionError((side, bits(base), solution))
    by_vertex = dict(zip(deleted, solution))
    return tuple(
        by_vertex.get(vertex, Fraction(0)) for vertex in range(mesh["n"])
    )


def _fiber_rows(family: list[int], residual: int, packet: int):
    grouped: dict[int, set[int]] = defaultdict(set)
    for state in family:
        grouped[state & residual].add(state & packet)
    return {base: tuple(sorted(fiber)) for base, fiber in grouped.items()}


def _serialized_fiber(fiber: tuple[int, ...]) -> list[list[int]]:
    return [bits(state) for state in fiber]


def _first_collision(items: list[dict], signature_key):
    groups: dict[object, dict[tuple[int, ...], dict]] = defaultdict(dict)
    for item in items:
        groups[signature_key(item)].setdefault(item["fiber"], item)
    for signature, representatives in groups.items():
        if len(representatives) > 1:
            return signature, list(representatives.values())
    return None


def _signature_repetition(items: list[dict], signature_key):
    groups: dict[object, list[dict]] = defaultdict(list)
    for item in items:
        groups[signature_key(item)].append(item)
    repeated = [group for group in groups.values() if len(group) > 1]
    return len(repeated), sum(len(group) - 1 for group in repeated)


def scan_packet_fibers(
    mesh: dict,
    q_family: list[int],
    s_family: list[int],
    packet_cap: int,
) -> dict:
    """Compare exact Q/S fibers with zero-extended one-shell Green states.

    Only complements of bi-closed residuals are packets.  Every projected
    base and every exact packet intersection is retained.  The return value
    stores aggregate collision counts and the first reproducible witness.
    """
    n = mesh["n"]
    full = (1 << n) - 1
    phi = ambient_phi(mesh)
    graph = arrow_graph(mesh)
    bi_closed = sorted(set(q_family) & set(s_family))
    inverse_cache: dict[int, tuple[list[int], list[list[Fraction]]]] = {}
    green_cache: dict[str, dict[int, tuple[Fraction, ...]]] = {
        "Q": {},
        "S": {},
    }

    def green(base: int, side: str):
        cached = green_cache[side].get(base)
        if cached is not None:
            return cached
        if base not in inverse_cache:
            deleted = [vertex for vertex in range(n) if not (base >> vertex & 1)]
            principal_inverse = inverse(restrict(phi, deleted))
            if principal_inverse is None:
                raise AssertionError((side, bits(base), "singular closed complement"))
            inverse_cache[base] = deleted, principal_inverse
        deleted, principal_inverse = inverse_cache[base]
        value = _green_extended(principal_inverse, deleted, mesh, base, side)
        green_cache[side][base] = value
        return value

    sides = {
        side: {
            "packet_count": 0,
            "base_fiber_count": 0,
            "shell_collision_count": 0,
            "repeated_shell_signature_group_count": 0,
            "shell_signature_base_compression": 0,
            "support_only_collision_count": 0,
            "shell_collision_witness": None,
            "support_only_collision_witness": None,
        }
        for side in ("Q", "S")
    }

    for residual in bi_closed:
        packet = full ^ residual
        if not packet or packet.bit_count() > packet_cap:
            continue
        packet_vertices = bits(packet)
        shell_vertices = neighborhood(graph, packet_vertices, 1)
        shell_mask = sum(1 << vertex for vertex in shell_vertices)
        for side, family in (("Q", q_family), ("S", s_family)):
            fibers = _fiber_rows(family, residual, packet)
            items = [
                {"base": base, "fiber": fiber, "green": green(base, side)}
                for base, fiber in fibers.items()
            ]
            side_row = sides[side]
            side_row["packet_count"] += 1
            side_row["base_fiber_count"] += len(items)

            shell_collision = _first_collision(
                items,
                lambda item: tuple(
                    item["green"][vertex] for vertex in shell_vertices
                ),
            )
            repeated_groups, compressed_bases = _signature_repetition(
                items,
                lambda item: tuple(
                    item["green"][vertex] for vertex in shell_vertices
                ),
            )
            side_row["repeated_shell_signature_group_count"] += repeated_groups
            side_row["shell_signature_base_compression"] += compressed_bases
            if shell_collision:
                side_row["shell_collision_count"] += 1
                if side_row["shell_collision_witness"] is None:
                    signature, representatives = shell_collision
                    side_row["shell_collision_witness"] = {
                        "side": side,
                        "packet": packet_vertices,
                        "residual": bits(residual),
                        "shell": shell_vertices,
                        "signature": [exact(value) for value in signature],
                        "states": [
                            {
                                "base": bits(item["base"]),
                                "fiber": _serialized_fiber(item["fiber"]),
                            }
                            for item in representatives
                        ],
                    }

            support_collision = _first_collision(
                items, lambda item: item["base"] & shell_mask
            )
            if support_collision:
                side_row["support_only_collision_count"] += 1
                if side_row["support_only_collision_witness"] is None:
                    signature, representatives = support_collision
                    side_row["support_only_collision_witness"] = {
                        "side": side,
                        "packet": packet_vertices,
                        "residual": bits(residual),
                        "shell": shell_vertices,
                        "selected_shell_support": bits(signature),
                        "states": [
                            {
                                "base": bits(item["base"]),
                                "fiber": _serialized_fiber(item["fiber"]),
                                "green_shell": [
                                    exact(item["green"][vertex])
                                    for vertex in shell_vertices
                                ],
                            }
                            for item in representatives
                        ],
                    }

    return {
        "module_count": n,
        "Q_closed_count": len(q_family),
        "S_closed_count": len(s_family),
        "bi_closed_residual_count": len(bi_closed),
        "packet_cap": packet_cap,
        "principal_inverses_solved": len(inverse_cache),
        "Q": sides["Q"],
        "S": sides["S"],
    }
