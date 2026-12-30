"""Integer circuit construction, checked against the existing mesh-weight test.

Run from the repository root with uv run python <this path>. This is a
combinatorial matrix experiment; no algebra/module operations are performed.
"""

import json
import platform
import sys
from datetime import datetime
from importlib.metadata import version
from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.finite_ar_reconstruction import FiniteARGraph


def integer_circuits(matrix):
    """Enumerate primitive minimal dependencies using integer minors only."""
    n, total = matrix.shape
    for size in range(1, min(n + 1, total) + 1):
        for columns in combinations(range(total), size):
            sub = matrix[:, columns]
            for rows in combinations(range(n), size - 1):
                minor = sub[rows, :]
                coefficients = [
                    (-1) ** j * int(minor[:, [i for i in range(size) if i != j]].det(
                        method="bareiss"))
                    for j in range(size)
                ]
                if not any(coefficients):
                    continue
                # A nonzero cofactor gives rank >= size-1. The following
                # two conditions give rank = size-1 and minimal support.
                if all(coefficients) and sub * sp.Matrix(coefficients) == sp.zeros(n, 1):
                    divisor = gcd(*coefficients)
                    coefficients = [c // divisor for c in coefficients]
                    if coefficients[0] < 0:
                        coefficients = [-c for c in coefficients]
                    full = [0] * total
                    for j, c in zip(columns, coefficients):
                        full[j] = c
                    yield full
                break


def circuit_rules(mesh):
    """Mesh-positive circuits of [mesh|-I], retaining integer witnesses."""
    n, m = mesh.shape
    result = []
    total_circuits = 0
    for circuit in integer_circuits(mesh.row_join(-sp.eye(n))):
        total_circuits += 1
        a = circuit[:m]
        if not any(a) or (any(c > 0 for c in a) and any(c < 0 for c in a)):
            continue
        if any(c < 0 for c in a):
            circuit = [-c for c in circuit]
        a, z = circuit[:m], circuit[m:]
        assert mesh * sp.Matrix(a) == sp.Matrix(z)
        positive = [i for i, c in enumerate(z) if c > 0]
        negative = [i for i, c in enumerate(z) if c < 0]
        if negative:
            result.append({"premise": positive, "conclusion": negative,
                           "mesh_coefficients": a, "signed_output": z})
    return total_circuits, result


def fixtures():
    right = ((0, 0, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0),
             (0, 0, 0, 0, 1, 0), (1, 0, 0, 0, 0, 0),
             (0, 1, 0, 0, 0, 1), (0, 0, 0, 1, 0, 0))
    tau = ((0, 0, 0, 0, 0, 0), (1, 0, 0, 0, 0, 0),
           (0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0),
           (0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 0, 0))
    yield "linear_A3", ["S1", "S2", "S3", "L12", "P2", "P1"], right, tau, 34
    yield "local_length_3", ["L1", "L2", "L3"], (
        (0, 1, 0), (1, 0, 1), (0, 1, 0)), (
        (1, 0, 0), (0, 1, 0), (0, 0, 0)), 3
    yield "semisimple_2", ["S1", "S2"], ((0, 0), (0, 0)), ((0, 0), (0, 0)), 4


def run_case(name, labels, right, tau, expected_closed):
    n = len(labels)
    graph = FiniteARGraph(right, tuple(zip(*right)), tau, tuple(zip(*tau)))
    nonprojectives = [j for j in range(n) if any(row[j] for row in tau)]
    mesh = sp.zeros(n, len(nonprojectives))
    for k, j in enumerate(nonprojectives):
        for i in range(n):
            mesh[i, k] = int(i == j) - right[i][j] + tau[i][j]
    total_circuits, rules = circuit_rules(mesh)
    universe = frozenset(range(n))
    supports = [frozenset(i for i in range(n) if mask >> i & 1) for mask in range(1 << n)]
    # This old solver is a verifier only, never part of circuit construction.
    weight_closed = {s for s in supports if graph.extension_closure_test(s).closed}
    assert len(weight_closed) == expected_closed
    records = []
    for s in supports:
        direct = s.union(*(r["conclusion"] for r in rules if set(r["premise"]) <= s))
        expected = universe.intersection(*(t for t in weight_closed if s <= t))
        assert direct == expected, (name, s, direct, expected)
        records.append({"support": sorted(s), "closure": sorted(direct), "closed": direct == s})
    single_rules = {(tuple(r["premise"]), x) for r in rules for x in r["conclusion"]}
    primes = [(p, x) for p, x in sorted(single_rules)
              if not any(y == x and set(q) < set(p) for q, y in single_rules)]
    # Check all minimal forcing premises independently from the closed family.
    for s in supports:
        for x in universe - s:
            forces = all(x in t for t in weight_closed if s <= t)
            minimal = forces and all(
                any(x not in t for t in weight_closed if s - {y} <= t) for y in s)
            assert minimal == ((tuple(sorted(s)), x) in primes)
    return {"name": name, "labels": labels, "right": right, "tau": tau,
            "nonprojective_columns": nonprojectives,
            "mesh_matrix": [[int(c) for c in row] for row in mesh.tolist()],
            "all_circuits": total_circuits, "rules": rules,
            "prime_implications": [{"premise": p, "conclusion": x} for p, x in primes],
            "supports": records, "closed_count": len(weight_closed)}


def main():
    cases = [run_case(*fixture) for fixture in fixtures()]
    output = ROOT / "data/enomoto-questions/finite-ar-circuit-implications.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    report = {"date": datetime.now().astimezone().isoformat(), "agent": "/root",
              "python": platform.python_version(), "sympy": version("sympy"),
              "z3_solver": version("z3-solver"), "cases": cases}
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"output": str(output), "cases": [
        {"name": c["name"], "all_circuits": c["all_circuits"],
         "rules": len(c["rules"]), "prime_implications": len(c["prime_implications"]),
         "supports_checked": len(c["supports"]), "closed": c["closed_count"]}
        for c in cases]}, indent=2))


if __name__ == "__main__":
    main()
