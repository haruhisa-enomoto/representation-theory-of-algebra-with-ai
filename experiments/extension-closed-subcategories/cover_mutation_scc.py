"""Check SCC completion for cover mutation against preserved closure lattices.

All operations are on finite implication tables and bitsets. No new algebra
or module computation is performed, and no field extension is inferred.
"""

from datetime import datetime
import hashlib
import json
from pathlib import Path
import platform


def components(vertices, adjacency):
    """Reachability implementation, convenient for the small certified inputs."""
    reach = {v: adjacency[v] | (1 << v) for v in vertices}
    for k in vertices:
        for v in vertices:
            if reach[v] >> k & 1:
                reach[v] |= reach[k]
    blocks = sorted({sum(1 << w for w in vertices
                         if reach[v] >> w & 1 and reach[w] >> v & 1)
                     for v in vertices})
    owner = {v: block for block in blocks for v in vertices if block >> v & 1}
    return blocks, owner


def mutate(lower, n, rules):
    vertices = [v for v in range(n) if not lower >> v & 1]
    graph = {v: 1 << v for v in vertices}
    for premise, conclusion in rules:
        remaining = premise & ~lower
        if remaining == 0:
            assert conclusion & ~lower == 0, "lower support is not closed"
        elif remaining & (remaining - 1) == 0:
            graph[remaining.bit_length() - 1] |= conclusion & ~lower
    raw_blocks, _ = components(vertices, graph)
    raw_sinks = [b for b in raw_blocks
                 if all(graph[v] & ~b == 0 for v in vertices if b >> v & 1)]
    repairs = []
    while True:
        blocks, owner = components(vertices, graph)
        additions = []
        for premise, conclusion in rules:
            remaining = premise & ~lower
            if remaining == 0:
                continue
            first = (remaining & -remaining).bit_length() - 1
            block = owner[first]
            if remaining & ~block:
                continue
            representative = (block & -block).bit_length() - 1
            new = conclusion & ~lower & ~graph[representative]
            if new:
                additions.append((representative, new, premise, block))
        if not additions:
            break
        for representative, new, premise, block in additions:
            graph[representative] |= new
            repairs.append({"source": representative, "targets": new,
                            "premise": premise, "component": block})
    sinks = [b for b in blocks
             if all(graph[v] & ~b == 0 for v in vertices if b >> v & 1)]
    for block in sinks:
        support = lower | block
        assert all(p & support != p or q & ~support == 0 for p, q in rules)
    return {"lower": lower, "raw_sinks": raw_sinks, "blocks": sinks,
            "repairs": repairs, "final_graph": graph}


def check_case(name, n, rules, closed):
    closed = sorted(closed)
    records = []
    changed = 0
    for lower in closed:
        record = mutate(lower, n, rules)
        supersets = [s for s in closed if s != lower and s & lower == lower]
        expected = sorted(s & ~lower for s in supersets
                          if not any(t != s and t & s == t for t in supersets))
        assert record["blocks"] == expected, (name, lower, record["blocks"], expected)
        changed += record["raw_sinks"] != record["blocks"]
        records.append(record)
    return {"name": name, "n": n, "closed_supports": len(closed),
            "covers": sum(len(r["blocks"]) for r in records),
            "lower_supports_requiring_sink_change": changed,
            "records": records}


def main():
    # This Horn fixture forces a genuine SCC merger through a two-input rule.
    fixture = [(1, 2), (2, 1), (3, 4), (4, 1)]
    test = mutate(0, 3, fixture)
    assert test["raw_sinks"] == [3] and test["blocks"] == [7]

    sources = [Path("data/enomoto-questions/eno011-extension-check.json"),
               Path("data/extension-closed-subcategories/d2-extension-tables.json"),
               Path("data/extension-closed-subcategories/cover-orthogonality-from-tables.json")]
    raw = [p.read_bytes() for p in sources]
    base, d2, d2closed = map(json.loads, raw)
    assert base["complete"] and d2["complete"] and d2closed["complete"]
    output = {"date": datetime.now().astimezone().isoformat(), "agent": "Codex /root",
              "python": platform.python_version(), "complete": True,
              "backend": "Python integer and implication-table postprocessing",
              "inputs": [{"path": str(p), "sha256": hashlib.sha256(b).hexdigest()}
                         for p, b in zip(sources, raw)], "cases": []}
    for case in base["cases"]:
        rules = [((1 << e["quotient"]) | (1 << e["submodule"]),
                  sum(1 << i for i, x in enumerate(e["middle"]) if x))
                 for e in case["extensions"]]
        closed = [r["support_mask"] for r in case["certificates"] if r["closed"]]
        result = check_case(case["name"], case["indecomposables"], rules, closed)
        result["source_field"] = case["field"]
        output["cases"].append(result)
    for case, prior in zip(d2["cases"], d2closed["cases"], strict=True):
        assert (case["field"], case["nonstandard"]) == (prior["field"], prior["nonstandard"])
        rules = [((1 << e["u"]) | (1 << e["v"]),
                  sum(1 << i for i, x in enumerate(m) if x))
                 for e in case["middles"] for m in e["m"]]
        name = f"D2 field={case['field']} nonstandard={case['nonstandard']}"
        output["cases"].append(check_case(name, len(case["dimensions"]), rules,
                                          prior["closed_supports"]))
    for case in output["cases"]:
        print(json.dumps({k: v for k, v in case.items() if k != "records"}))
    path = Path("data/extension-closed-subcategories/cover-mutation-scc.json")
    path.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
