"""Test numerical simplicity using the preserved complete D2 extension tables.

This is exact integer/table postprocessing, not a new module computation.
The two-generator reduction avoids enumerating all closed subcategories.
"""

from datetime import datetime
import hashlib
from itertools import combinations_with_replacement
import json
from pathlib import Path
import platform


def analyze(case):
    dimensions, hom = case["dimensions"], case["hom"]
    n = len(dimensions)
    assert len(hom) == n and all(len(row) == n for row in hom)
    assert len(case["middles"]) == n * n
    assert {(e["u"], e["v"]) for e in case["middles"]} == {
        (u, v) for u in range(n) for v in range(n)
    }
    rules, cuts = [], []
    for entry in case["middles"]:
        u, v = entry["u"], entry["v"]
        premise = (1 << u) | (1 << v)
        for middle in entry["m"]:
            assert len(middle) == n and all(m >= 0 for m in middle)
            assert all(
                sum(middle[i] * dimensions[i][j] for i in range(n))
                == dimensions[u][j] + dimensions[v][j]
                for j in range(len(dimensions[u]))
            )
            assert all(sum(hom[t][i] * middle[i] for i in range(n))
                       <= hom[t][u] + hom[t][v] for t in range(n))
            rules.append((premise, sum(1 << i for i, m in enumerate(middle) if m)))
            if sum(middle) == 1:
                cuts.append((middle.index(1), u, v, premise))

    def close(support):
        while True:
            previous = support
            for premise, conclusion in rules:
                if premise & support == premise:
                    support |= conclusion
            if support == previous:
                return support

    records = []
    for u, v in combinations_with_replacement(range(n), 2):
        support = close((1 << u) | (1 << v))
        for x in range(n):
            if dimensions[x] != [a + b for a, b in zip(dimensions[u], dimensions[v])]:
                continue
            if not all(hom[t][x] <= hom[t][u] + hom[t][v] for t in range(n)):
                continue
            assert support >> x & 1, "numerical candidate missing from endpoint closure"
            witnesses = [(a, b) for y, a, b, p in cuts
                         if y == x and p & support == p]
            assert witnesses, (case["field"], case["nonstandard"], x, u, v)
            prescribed = any(sorted((a, b)) == [u, v] for a, b in witnesses)
            records.append({"middle": x, "numerical_endpoints": [u, v],
                            "generated_support": [i for i in range(n) if support >> i & 1],
                            "actual_cut": list(witnesses[0]),
                            "prescribed_unordered_pair_realized": prescribed})
    return {"field": case["field"], "nonstandard": case["nonstandard"],
            "indecomposables": n, "tested_triples": n * n * (n + 1) // 2,
            "numerical_candidates": len(records), "false_positives": 0,
            "prescribed_pair_failures": sum(not r["prescribed_unordered_pair_realized"]
                                             for r in records), "records": records}


def main():
    source = Path("data/extension-closed-subcategories/d2-extension-tables.json")
    raw = source.read_bytes()
    saved = json.loads(raw)
    assert saved["complete"]
    output = {"date": datetime.now().astimezone().isoformat(), "agent": "Codex /root",
              "python": platform.python_version(), "complete": True,
              "backend": "Python exact integer and saved extension-table postprocessing",
              "input": str(source), "input_sha256": hashlib.sha256(raw).hexdigest(),
              "cases": [analyze(case) for case in saved["cases"]]}
    for case in output["cases"]:
        print(json.dumps({k: v for k, v in case.items() if k != "records"}))
    target = Path("data/extension-closed-subcategories/d2-numerical-simplicity.json")
    target.write_text(json.dumps(output, indent=2) + "\n")
    print(target)


if __name__ == "__main__":
    main()
