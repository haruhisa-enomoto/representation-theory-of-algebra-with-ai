"""Enumerate covers from preserved complete binary extension tables.

This is integer/set postprocessing, not a new algebra or module computation.
The source manifest and mathematical completeness argument are in the result.
"""

import argparse
from collections import Counter
from datetime import datetime
from functools import cache
import hashlib
import json
from pathlib import Path
import platform


def analyze(case):
    n = len(case["dimensions"])
    hom = case["hom"]
    assert len(hom) == n and all(len(row) == n for row in hom)
    assert len(case["middles"]) == n * n
    assert {(r["u"], r["v"]) for r in case["middles"]} == {
        (u, v) for u in range(n) for v in range(n)
    }
    implications = {}
    cuts = []
    for row in case["middles"]:
        u, v = row["u"], row["v"]
        premise = (1 << u) | (1 << v)
        conclusion = 0
        split = [int(i == u) + int(i == v) for i in range(n)]
        assert split in row["m"]
        for middle in row["m"]:
            assert len(middle) == n and all(x >= 0 for x in middle)
            assert all(
                sum(middle[j] * case["dimensions"][j][i] for j in range(n))
                == case["dimensions"][u][i] + case["dimensions"][v][i]
                for i in range(len(case["dimensions"][u]))
            )
            conclusion |= sum(1 << i for i, value in enumerate(middle) if value)
            if sum(middle) == 1:
                cuts.append((premise, 1 << middle.index(1)))
        implications[premise] = implications.get(premise, 0) | conclusion
    rules = tuple(implications.items())

    @cache
    def close(support):
        while True:
            previous = support
            for premise, conclusion in rules:
                if support & premise == premise:
                    support |= conclusion
            if support == previous:
                return support

    def simples(support):
        result = support
        for premise, middle in cuts:
            if support & premise == premise:
                result &= ~middle
        return result

    supports = {0}
    queue = [0]
    covers = []
    for lower in queue:
        nexts = {close(lower | (1 << x)) for x in range(n) if not lower >> x & 1}
        for upper in sorted(nexts - supports):
            supports.add(upper)
            queue.append(upper)
        minimal = [d for d in nexts if not any(e != d and e & d == e for e in nexts)]
        for upper in sorted(minimal):
            new_simples = simples(upper) & ~lower
            assert new_simples
            labels = [
                x for x in range(n)
                if new_simples >> x & 1
                and all(hom[x][y] == 0 for y in range(n) if lower >> y & 1)
            ]
            assert all(hom[x][y] and hom[y][x] for x in labels for y in labels)
            covers.append({"lower": lower, "upper": upper,
                           "new_simple_mask": new_simples,
                           "left_orthogonal_labels": labels})

    # Check cover minimality against the completed list, not only nexts.
    for row in covers:
        lower, upper = row["lower"], row["upper"]
        assert not any(lower != s != upper and lower & s == lower and s & upper == s
                       for s in supports)
    assert all(close(s) == s for s in supports)
    histogram = Counter(len(row["left_orthogonal_labels"]) for row in covers)
    return {
        "field": case["field"], "nonstandard": case["nonstandard"],
        "indecomposables": n, "closed_supports": sorted(supports),
        "simple_masks": {str(s): simples(s) for s in sorted(supports)},
        "covers": covers, "label_count_histogram": dict(sorted(histogram.items())),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path(
        "data/extension-closed-subcategories/d2-extension-tables.json"))
    parser.add_argument("--out", type=Path, default=Path(
        "data/extension-closed-subcategories/cover-orthogonality-from-tables.json"))
    args = parser.parse_args()
    raw = args.input.read_bytes()
    source = json.loads(raw)
    assert source["complete"]
    output = {"date": datetime.now().astimezone().isoformat(), "agent": "Codex /root",
              "python": platform.python_version(), "backend": "Python integer/set postprocessing",
              "input": str(args.input), "input_sha256": hashlib.sha256(raw).hexdigest(),
              "complete": True, "cases": []}
    for case in source["cases"]:
        result = analyze(case)
        output["cases"].append(result)
        print(json.dumps({"field": result["field"], "nonstandard": result["nonstandard"],
                          "supports": len(result["closed_supports"]),
                          "covers": len(result["covers"]),
                          "label_counts": result["label_count_histogram"]}))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
