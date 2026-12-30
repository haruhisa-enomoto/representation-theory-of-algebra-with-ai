"""Certify a specified raising operator on the recorded wide lattices.

Generate: uv run python experiments/wide-sperner/two_shadow_lefschetz.py
Verify:   uv run python experiments/wide-sperner/two_shadow_lefschetz.py --verify

This reads the QPA-derived tables from two_shadow_probe.json. It performs
only finite set operations and exact linear algebra on the posets. The
module field is F_2; the raising operator acts on a rational vector space.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
import json
from math import isqrt
from pathlib import Path
import platform

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/wide-sperner/two_shadow_probe.json"
OUTPUT = ROOT / "data/wide-sperner/two_shadow_lefschetz.json"
PRIME = 1_000_003


def levels(record):
    simples = record["semibricks"]
    return [[u for u, s in enumerate(simples) if len(s) == i]
            for i in range(record["vertices"] + 1)]


def multiply(a, b):
    """Integer multiplication with an explicit int64 overflow guard."""
    assert a.shape[1] == b.shape[0]
    assert a.shape[1] * (PRIME - 1) ** 2 < np.iinfo(np.int64).max
    assert np.all((0 <= a) & (a < PRIME))
    assert np.all((0 <= b) & (b < PRIME))
    return a @ b % PRIME


def inverse_mod(matrix):
    size = len(matrix)
    assert matrix.shape == (size, size)
    augmented = np.concatenate((matrix.copy(), np.eye(size, dtype=np.int64)), axis=1)
    for col in range(size):
        pivots = np.flatnonzero(augmented[col:, col])
        assert len(pivots), ("singular endpoint map", size, col)
        pivot = col + pivots[0]
        augmented[[col, pivot]] = augmented[[pivot, col]]
        augmented[col] = augmented[col] * pow(int(augmented[col, col]), -1, PRIME) % PRIME
        factors = augmented[:, col].copy()
        factors[col] = 0
        augmented = (augmented - factors[:, None] * augmented[col]) % PRIME
    assert np.array_equal(augmented[:, :size], np.eye(size, dtype=np.int64))
    return augmented[:, size:]


def face_matrices(record):
    """Construct edges by deleting one element of either stored face."""
    ranks = levels(record)
    generators = list(map(frozenset, record["genminimal_faces"]))
    simples = list(map(frozenset, record["semibricks"]))
    by_g = {g: u for u, g in enumerate(generators)}
    by_s = {s: u for u, s in enumerate(simples)}
    assert len(by_g) == len(by_s) == len(simples)
    positions = [{u: j for j, u in enumerate(rank)} for rank in ranks]
    matrices = [np.zeros((len(ranks[i + 1]), len(ranks[i])), dtype=np.int64)
                for i in range(record["vertices"])]
    for u, g in enumerate(generators):
        i = len(simples[u])
        for x in g:
            v = by_g[g - {x}]
            matrices[i][positions[i + 1][v], positions[i][u]] += 1
    for v, s in enumerate(simples):
        i = len(s) - 1
        for x in s:
            u = by_s[s - {x}]
            matrices[i][positions[i + 1][v], positions[i][u]] += 1
    return matrices


def generate(record):
    n = record["vertices"]
    ranks = levels(record)
    matrices = face_matrices(record)
    endpoints = []
    for i in range((n + 1) // 2):
        assert len(ranks[i]) == len(ranks[n - i])
        matrix = np.eye(len(ranks[i]), dtype=np.int64)
        for j in range(i, n - i):
            matrix = multiply(matrices[j], matrix)
        inv = inverse_mod(matrix)
        endpoints.append({"i": i, "size": len(matrix), "inverse_mod_prime": inv.tolist()})
    return {"case": record["case"], "rank_sizes": list(map(len, ranks)), "endpoints": endpoints}


def verify(record, certificate):
    """Rebuild all adjacent edges by pair comparison, then count weighted paths.

    No elimination or determinant computation is used in this verifier.
    It trusts the parent QPA tables, whose separate verifier checks their
    categorical encodings. A checked modular inverse proves nonzero integer
    determinant and hence invertibility over Q.
    """
    assert certificate["case"] == record["case"]
    n = record["vertices"]
    ranks = levels(record)
    assert certificate["rank_sizes"] == list(map(len, ranks))
    g = list(map(set, record["genminimal_faces"]))
    s = list(map(set, record["semibricks"]))
    w = list(map(set, record["wides"]))
    edges = []
    for i in range(n):
        incoming = []
        for v in ranks[i + 1]:
            row = []
            for j, u in enumerate(ranks[i]):
                coefficient = int(g[v] < g[u]) + int(s[u] < s[v])
                if coefficient:
                    assert w[u] < w[v]
                    row.append((j, coefficient))
            incoming.append(row)
        edges.append(incoming)
    assert [x["i"] for x in certificate["endpoints"]] == list(range((n + 1) // 2))
    for endpoint in certificate["endpoints"]:
        i, size = endpoint["i"], endpoint["size"]
        assert size == len(ranks[i]) == len(ranks[n - i])
        paths = np.eye(size, dtype=np.int64)
        for j in range(i, n - i):
            following = np.zeros((len(ranks[j + 1]), size), dtype=np.int64)
            for v, incoming in enumerate(edges[j]):
                for u, coefficient in incoming:
                    following[v] = (following[v] + coefficient * paths[u]) % PRIME
            paths = following
        inv = np.array(endpoint["inverse_mod_prime"], dtype=np.int64)
        assert inv.shape == (size, size)
        identity = np.eye(size, dtype=np.int64)
        assert np.array_equal(multiply(inv, paths), identity)
        assert np.array_equal(multiply(paths, inv), identity)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--input", type=Path, default=INPUT)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    assert all(PRIME % d for d in range(2, isqrt(PRIME) + 1))
    source_bytes = args.input.read_bytes()
    source = json.loads(source_bytes)
    source_hash = sha256(source_bytes).hexdigest()
    assert source["field"] == "F_2"
    if args.verify:
        result = json.loads(args.output.read_text())
        assert result["schema"] == "wide-two-shadow-lefschetz-v1"
        assert result["input_sha256"] == source_hash
        assert result["prime"] == PRIME
    else:
        result = {
            "schema": "wide-two-shadow-lefschetz-v1",
            "date": datetime.now().astimezone().isoformat(),
            "agent": "codex",
            "input": str(args.input.resolve().relative_to(ROOT)),
            "input_sha256": source_hash,
            "module_field": "F_2",
            "operator_field": "Q",
            "prime": PRIME,
            "python_version": platform.python_version(),
            "numpy_version": version("numpy"),
            "operator": "L[V,U] = [G(V) proper-subset G(U)] + [S(U) proper-subset S(V)] for adjacent ranks",
            "cases": [generate(record) for record in source["cases"]],
        }
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    assert len(result["cases"]) == len(source["cases"])
    for record, cert in zip(source["cases"], result["cases"]):
        verify(record, cert)
        print(cert["case"], cert["rank_sizes"], "Lefschetz certificates checked")
    print("output_sha256", sha256(args.output.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
