#!/usr/bin/env python3
"""Mix letter pools of two different hosts into words over A1 (x) A2.

Reads tensor-word scanner JSONs (positive/strong directed graphs on
certified elementary letter pools) and searches for mixed families of
words (x, y), x from host 1, y from host 2, pairwise admissible under
the claim-20 criterion, larger than rank1 * rank2.  Pure combinatorics
on recorded data; any hit must then be engine-verified via
lib/tensor_words_qpa.py over the actual tensor algebra.
"""

from __future__ import annotations

import argparse
import itertools
import json
import time
from pathlib import Path


def load_hosts(paths):
    hosts = {}
    for path in paths:
        data = json.loads(Path(path).read_text())
        for result in data["results"]:
            if result.get("status") != "ok":
                continue
            name = result["host"]
            letters = sorted(result["letters"])
            positive = set()
            for edge in result["positive"]:
                r, s = edge.split("->")
                positive.add((r, s))
            strong = set()
            for edge in result["strong"]:
                r, s = edge.split("->")
                strong.add((r, s))
            for letter in letters:
                positive.add((letter, letter))
            hosts[name] = {
                "letters": letters,
                "rank": result["rank"],
                "positive": positive,
                "strong": strong,
            }
    return hosts


def max_clique(nodes, adjacency, seconds):
    best = []
    deadline = time.perf_counter() + seconds

    def expand(candidates, current):
        nonlocal best
        if time.perf_counter() > deadline:
            return
        if len(current) + len(candidates) <= len(best):
            return
        if not candidates:
            if len(current) > len(best):
                best = list(current)
            return
        pivot = max(candidates, key=lambda n: len(adjacency[n] & candidates))
        for node in list(candidates - adjacency[pivot]):
            expand(candidates & adjacency[node], current + [node])
            candidates = candidates - {node}
            if len(current) + len(candidates) <= len(best):
                return

    expand(set(nodes), [])
    return best


def mix(host1, host2, seconds):
    words = list(itertools.product(host1["letters"], host2["letters"]))

    def direction(u, v):
        if (u[0], v[0]) in host1["strong"] or (u[1], v[1]) in host2["strong"]:
            return True
        return ((u[0], v[0]) in host1["positive"]
                and (u[1], v[1]) in host2["positive"])

    adjacency = {w: set() for w in words}
    for u, v in itertools.combinations(words, 2):
        if direction(u, v) and direction(v, u):
            adjacency[u].add(v)
            adjacency[v].add(u)
    family = max_clique(words, adjacency, seconds)
    return words, family


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jsons", nargs="+", type=Path)
    parser.add_argument("--clique-seconds", type=float, default=60.0)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    hosts = load_hosts(args.jsons)
    print(f"{len(hosts)} host pools: {sorted(hosts)}", flush=True)
    results = []
    for n1, n2 in itertools.combinations_with_replacement(sorted(hosts), 2):
        h1, h2 = hosts[n1], hosts[n2]
        target = h1["rank"] * h2["rank"]
        words, family = mix(h1, h2, args.clique_seconds)
        found = len(family) > target
        flag = "  *** MIXED TENSOR CANDIDATE ***" if found else ""
        print(f"{n1} (x) {n2}: {len(words)} words, max family "
              f"{len(family)} (target > {target}){flag}", flush=True)
        results.append({
            "factors": [n1, n2],
            "words": len(words),
            "max_family": len(family),
            "target": target,
            "family": ["*".join(w) for w in family],
            "candidate": found,
        })
    if args.output:
        args.output.write_text(json.dumps({"results": results}, indent=2,
                                          sort_keys=True))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
