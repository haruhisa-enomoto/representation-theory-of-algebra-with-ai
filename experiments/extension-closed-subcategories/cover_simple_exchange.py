"""Check incident-cut simple updates and shortest labels on preserved covers."""

from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path
import platform


def analyze(name, dimensions, binary_middles, covers):
    n = len(dimensions)
    cuts = [(p, m.index(1)) for p, m in binary_middles if sum(m) == 1]

    def full_simples(support):
        result = support
        for premise, middle in cuts:
            if premise & support == premise:
                result &= ~(1 << middle)
        return result

    length = [sum(vector) for vector in dimensions]
    records = []
    label_counts = Counter()
    loss_counts = Counter()
    for lower, block in covers:
        upper = lower | block
        old = full_simples(lower)
        candidates = old | block
        removed = 0
        for premise, middle in cuts:
            if (candidates >> middle & 1 and premise & upper == premise
                    and premise & block):
                removed |= 1 << middle
        updated = candidates & ~removed
        assert updated == full_simples(upper), (name, lower, upper)
        added = [x for x in range(n) if block >> x & 1]
        minimum = min(length[x] for x in added)
        labels = [x for x in added if length[x] == minimum]
        assert all(updated >> x & 1 for x in labels)
        lost = old & ~updated
        assert all(length[x] > minimum for x in range(n) if lost >> x & 1)
        label_counts[len(labels)] += 1
        loss_counts[lost.bit_count()] += 1
        records.append({"lower": lower, "upper": upper, "block": block,
                        "old_simples": old, "upper_simples": updated,
                        "lost_simples": lost, "new_simples": updated & block,
                        "minimum_length": minimum, "shortest_labels": labels})
    return {"name": name, "covers": len(records),
            "shortest_label_count_histogram": dict(sorted(label_counts.items())),
            "lost_simple_count_histogram": dict(sorted(loss_counts.items())),
            "records": records}


def main():
    paths = [Path("data/enomoto-questions/eno011-extension-check.json"),
             Path("data/extension-closed-subcategories/d2-extension-tables.json"),
             Path("data/extension-closed-subcategories/cover-mutation-scc.json")]
    raw = [p.read_bytes() for p in paths]
    base, d2, mutations = map(json.loads, raw)
    assert base["complete"] and d2["complete"] and mutations["complete"]
    sources = []
    for case in base["cases"]:
        middles = [((1 << e["quotient"]) | (1 << e["submodule"]), e["middle"])
                   for e in case["extensions"]]
        sources.append((case["name"], case["dimension_vectors"], middles))
    for case in d2["cases"]:
        middles = [((1 << e["u"]) | (1 << e["v"]), m)
                   for e in case["middles"] for m in e["m"]]
        name = f"D2 field={case['field']} nonstandard={case['nonstandard']}"
        sources.append((name, case["dimensions"], middles))
    output = {"date": datetime.now().astimezone().isoformat(), "agent": "Codex /root",
              "python": platform.python_version(), "complete": True,
              "backend": "Python integer and implication-table postprocessing",
              "inputs": [{"path": str(p), "sha256": hashlib.sha256(b).hexdigest()}
                         for p, b in zip(paths, raw)], "cases": []}
    for (name, dims, middles), case in zip(sources, mutations["cases"], strict=True):
        assert name == case["name"]
        covers = [(r["lower"], b) for r in case["records"] for b in r["blocks"]]
        result = analyze(name, dims, middles, covers)
        output["cases"].append(result)
        print(json.dumps({k: v for k, v in result.items() if k != "records"}))
    Path("data/extension-closed-subcategories/cover-simple-exchange.json").write_text(
        json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
