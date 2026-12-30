"""Verify the two overlapping-ternary-operation graph presentations over GF(2)."""

import argparse
from collections import defaultdict
from functools import reduce
from importlib.metadata import version
import json
from operator import add, mul
from pathlib import Path
import platform

import qpa
from sympy import Matrix


def coefficient_tables(repaired):
    """The Peirce basis and binary and ternary values, in traversal order."""
    vertices = ["r", "p", "u", "v", "v0", "v1", "v2", "v3", "v4", "v5", "z"]
    arrows = {
        "a": ("v0", "v1"),
        "b": ("v1", "v2"),
        "c1": ("v2", "v3"),
        "c2": ("v2", "v3"),
        "d": ("v3", "v4"),
        "e": ("v4", "v5"),
        "h": ("r", "v5"),
        "k": ("r", "p"),
        "l1": ("r", "v0"),
        "l2": ("r", "v0"),
        "m1": ("r", "v2"),
        "m2": ("r", "v2"),
        "o": ("v0", "z"),
        "q": ("v3", "z"),
        "t": ("v5", "z"),
        "vA": ("r", "u"),
        "vB": ("u", "v"),
        "vC": ("v", "v5"),
    }
    blocks = {
        "V": ("v5", "v0"),
        "A": ("p", "v0"),
        "B": ("p", "v3"),
        "C": ("p", "v5"),
        "F1": ("v0", "v3"),
        "F2": ("v0", "v3"),
        "G1": ("v2", "v5"),
        "G2": ("v2", "v5"),
        "D1": ("r", "v2"),
        "D2": ("r", "v2"),
        "DD": ("r", "v4"),
        "L": ("v4", "v0"),
        "W": ("r", "v0"),
        "T": ("p", "z"),
        "Z": ("r", "v3"),
        "ZZ": ("r", "v5"),
    }
    left = {
        ("e", "V"): "L",
        ("h", "V"): "W",
        ("k", "A"): "W",
        ("k", "B"): "Z",
        ("k", "C"): "ZZ",
    }
    right = {("A", "o"): "T", ("B", "q"): "T", ("C", "t"): "T", ("DD", "e"): "ZZ"}
    ternary = {("vA", "vB", "vC"): "ZZ"}
    socle = ["L", "W", "T", "Z", "ZZ"]
    for i in ("1", "2"):
        left["l" + i, "F" + i] = right["D" + i, "c" + i] = "Z"
        left["m" + i, "G" + i] = "ZZ"
        ternary["a", "b", "c" + i] = "F" + i
        ternary["c" + i, "d", "e"] = "G" + i
        ternary["l" + i, "a", "b"] = "D" + i
        ternary["m" + i, "c" + i, "d"] = "DD"
        if repaired:
            blocks.update(
                {"E" + i: ("v1", "v4"), "U" + i: ("v0", "v4"), "W" + i: ("v1", "v5")}
            )
            left["a", "E" + i] = right["F" + i, "d"] = "U" + i
            left["b", "G" + i] = right["E" + i, "e"] = "W" + i
            ternary["b", "c" + i, "d"] = "E" + i
            socle.extend(["U" + i, "W" + i])
    return vertices, arrows, blocks, left, right, ternary, socle


def build_quotient(repaired):
    old_vertices, old_arrows, blocks, left, right, ternary, socle = coefficient_tables(
        repaired
    )
    arrows = dict(old_arrows)
    vertices = old_vertices + ["f" + name for name in socle]
    relations = []
    external_bases = []
    lifted_products = defaultdict(list)
    kernel_relations = defaultdict(list)

    for slot in socle:
        source, target = blocks[slot]
        new = "f" + slot
        outgoing = [a for a, (i, _) in old_arrows.items() if i == source]
        incoming = [a for a, (_, j) in old_arrows.items() if j == target]
        # None labels the dual of the idempotent. When it lies in the radical of an
        # external factor, choose a two-arrow representative from its first top.
        columns = {}
        rows = {}
        for index, path in enumerate(outgoing or [None]):
            name = f"x{slot}_{index}"
            arrows[name] = (old_arrows[path][1] if path else source, new)
            columns[path] = (name,)
        if outgoing:
            columns[None] = (outgoing[0],) + columns[outgoing[0]]
        for index, path in enumerate(incoming or [None]):
            name = f"y{slot}_{index}"
            arrows[name] = (new, old_arrows[path][0] if path else target)
            rows[path] = (name,)
        if incoming:
            rows[None] = rows[incoming[0]] + (incoming[0],)
        external_bases.append((columns, rows))

        # Old-arrow actions on D(e_source O) and D(O e_target).
        for a, (i, j) in old_arrows.items():
            for path, word in columns.items():
                if j == (old_arrows[path][1] if path else source):
                    terms = [(a,) + word]
                    if a == path:
                        terms.append(columns[None])
                    relations.append(terms)
            for path, word in rows.items():
                if i == (old_arrows[path][0] if path else target):
                    terms = [word + (a,)]
                    if a == path:
                        terms.append(rows[None])
                    relations.append(terms)

        for p, column_word in columns.items():
            for q, row_word in rows.items():
                word = column_word + row_word
                block = (
                    old_arrows[p][1] if p else source,
                    old_arrows[q][0] if q else target,
                )
                for basis, endpoints in blocks.items():
                    if endpoints != block:
                        continue
                    value = left.get((p, basis)) if p else basis
                    if q:
                        value = right.get((value, q))
                    if value == slot:  # coordinate of p·basis·q
                        kernel_relations[basis].append(word)
                for (first, a, b), value in ternary.items():
                    if first == p and (right.get((value, q)) if q else value) == slot:
                        lifted_products[a, b].append(word)

    relations.extend(kernel_relations.values())
    for a, (_, end) in old_arrows.items():
        for b, (start, _) in old_arrows.items():
            if end == start:
                relations.append([(a, b), *lifted_products[a, b]])
    for _, rows in external_bases:
        for columns, _ in external_bases:
            for row in rows.values():
                for column in columns.values():
                    if arrows[row[-1]][1] == arrows[column[0]][0]:
                        relations.append(
                            [row + column]
                        )  # VU=0, including all old actions

    algebra = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(vertices, [(i, j, a) for a, (i, j) in arrows.items()]),
    )
    generators = {a: algebra.generator(a) for a in arrows}
    distinct = set()
    polynomials = []
    for relation in relations:
        paths = tuple(sorted(w for w in set(relation) if relation.count(w) % 2))
        if not paths or paths in distinct:
            continue
        distinct.add(paths)
        polynomials.append(
            reduce(add, [reduce(mul, [generators[a] for a in path]) for path in paths])
        )
    return vertices, algebra.quotient(polynomials)


def verify(repaired):
    vertices, quotient = build_quotient(repaired)
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    cartan = [[int(entry) for entry in row] for row in algebra.cartan_matrix()]
    dimension = int(quotient.dimension())
    determinant = int(Matrix(cartan).det())
    expected = (200, 1) if repaired else (152, -1)
    if (dimension, determinant) != expected:
        raise ValueError(
            f"Expected dimension and determinant {expected}, got {(dimension, determinant)}"
        )
    result = {
        "vertices": vertices,
        "dimension": dimension,
        "cartan": cartan,
        "determinant": determinant,
    }
    simples = quotient.simple_modules()
    if repaired:
        pds = []
        for vertex, simple in zip(vertices, simples, strict=True):
            pd = simple.projective_dimension(10)
            if pd is None:
                raise ValueError(
                    f"Resolution at {vertex} exceeds the expected global dimension"
                )
            resolution = simple.projective_resolution()
            if resolution.object(pd).is_zero or not resolution.object(pd + 1).is_zero:
                raise ValueError(f"Invalid last nonzero term at {vertex}")
            pds.append(pd)
        result["right_simple_projective_dimensions"] = pds
        result["global_dimension"] = max(pds)
        if max(pds) != 10:
            raise ValueError("Expected a right simple of projective dimension 10")
    else:
        resolution = simples[vertices.index("v0")].projective_resolution()
        betti = [
            int(resolution.object(j).top().dimension_vector[vertices.index("v5")])
            for j in range(11)
        ]
        if betti != [0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 4]:
            raise ValueError(f"Unexpected (0,5) simple Tor dimensions: {betti}")
        result["simple_tor_0_to_5_through_degree_10"] = betti
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    path = parser.parse_args().output
    record = {
        "engine": "qpa-rust",
        "engine_version": version("qpa-rust"),
        "python": platform.python_version(),
        "field": "GF(2)",
        "convention": "traversal-order paths and QPA right simples, Cartan rows projective",
        "before": verify(False),
        "after": verify(True),
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=2) + "\n")
    print(
        f"Verified both Cartan determinants and global dimension {record['after']['global_dimension']}."
    )
