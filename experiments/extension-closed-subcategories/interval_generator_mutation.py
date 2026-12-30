"""Verify generator mutation on every quotient interval system through four vertices.

Pure finite implication/endpoint-graph operations, using the proved interval
extension formula; no new QPA algebra or module computation.
"""

from datetime import datetime
from itertools import product
import json
from pathlib import Path
import platform


def reach(edges, n):
    relation = [[False] * (n + 2) for _ in range(n + 2)]
    for a, b in edges:
        relation[a][b] = True
    for k in range(1, n + 2):
        for i in range(1, k):
            for j in range(k + 1, n + 2):
                relation[i][j] |= relation[i][k] and relation[k][j]
    return relation


def reduce(edges, n):
    relation = reach(edges, n)
    return {edge for edge in edges if not any(
        relation[edge[0]][k] and relation[k][edge[1]]
        for k in range(edge[0] + 1, edge[1]))}


def complete(edges, n, bounds):
    generators = reduce(set(edges), n)
    rounds = 0
    while True:
        relation = reach(generators, n)
        missing = set()
        for i, j in generators:
            for k, l in generators:
                if i < k < j < l <= bounds[i - 1]:
                    if not relation[i][l]:
                        missing.add((i, l))
                    if not relation[k][j]:
                        missing.add((k, j))
        if not missing:
            return generators, rounds
        generators = reduce(generators | missing, n)
        rounds += 1


def support_closure(support, bounds):
    """Reference saturation of all pairs, including adjacent intervals."""
    support = set(support)
    while True:
        enlarged = set(support)
        for i, j in support:
            for k, l in support:
                if i < k <= j < l <= bounds[i - 1]:
                    enlarged.add((i, l))
                    if k < j:
                        enlarged.add((k, j))
        if enlarged == support:
            return support
        support = enlarged


def generator_cover_test(lower, candidate, n, bounds, roots):
    """Queries intervals individually; never constructs the lower support."""
    old = reach(lower, n)
    upper, _ = complete(lower | {candidate}, n, bounds)
    new = reach(upper, n)
    if all(old[i][j] for i, j in upper):
        return False
    for y in roots:
        if new[y[0]][y[1]] and not old[y[0]][y[1]]:
            generated, _ = complete(lower | {y}, n, bounds)
            relation = reach(generated, n)
            if not all(relation[i][j] for i, j in upper):
                return False
    return True


def main():
    records = []
    for n in range(1, 5):
        for bounds in product(*(range(i + 1, n + 2) for i in range(1, n + 1))):
            if any(a > b for a, b in zip(bounds, bounds[1:])):
                continue
            roots = [(i, j) for i in range(1, n + 1)
                     for j in range(i + 1, bounds[i - 1] + 1)]
            closed = []
            max_rounds = 0
            for mask in range(1 << len(roots)):
                family = {x for k, x in enumerate(roots) if mask >> k & 1}
                expected = support_closure(family, bounds)
                output, rounds = complete(family, n, bounds)
                max_rounds = max(max_rounds, rounds)
                relation = reach(output, n)
                assert {x for x in roots if relation[x[0]][x[1]]} == expected
                expected_simples = {x for x in expected if not any(
                    (x[0], k) in expected and (k, x[1]) in expected
                    for k in range(x[0] + 1, x[1]))}
                assert output == expected_simples
                if family == expected:
                    closed.append(frozenset(family))
            covers = 0
            candidate_tests = 0
            for lower in closed:
                larger = sorted((s for s in closed if lower < s), key=len)
                uppers = []
                for upper in larger:
                    if not any(middle <= upper for middle in uppers):
                        uppers.append(upper)
                covers += len(uppers)
                generators = reduce(lower, n)
                for x in roots:
                    if x in lower:
                        continue
                    target = support_closure(lower | {x}, bounds)
                    expected = frozenset(target) in uppers
                    assert generator_cover_test(generators, x, n, bounds, roots) == expected
                    candidate_tests += 1
            records.append({"n": n, "projective_endpoints": bounds,
                            "valid_intervals": len(roots),
                            "input_families": 1 << len(roots),
                            "closed_supports": len(closed), "covers": covers,
                            "candidate_cover_tests": candidate_tests,
                            "maximum_repair_rounds": max_rounds})
    result = {"date": datetime.now().astimezone().isoformat(), "agent": "Codex /root",
              "python": platform.python_version(),
              "backend": "Exact Python finite sets and Boolean reachability",
              "complete": True, "cases": records,
              "totals": {key: sum(r[key] for r in records) for key in
                         ("input_families", "closed_supports", "covers", "candidate_cover_tests")}}
    path = Path("data/extension-closed-subcategories/interval-generator-mutation.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"systems": len(records), **result["totals"]}))


if __name__ == "__main__":
    main()
