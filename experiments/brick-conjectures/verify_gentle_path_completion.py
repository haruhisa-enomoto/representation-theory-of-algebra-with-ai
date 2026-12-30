"""Check the local criterion used in the all-rank gentle-path theorem.

The complete rank-four presentation and completion certificates are reused.
This verifies finite combinatorics, not new algebra/module calculations.
"""

from datetime import datetime, timezone
import json
from pathlib import Path
import platform


SOURCE = Path("data/brick-conjectures/gentle-rank-four-completion.json")
OUT = Path("data/brick-conjectures/gentle-path-completion.verification.json")


def main():
    source = json.loads(SOURCE.read_text())
    assert source["status"] == "complete"
    assert [r["index"] for r in source["cases"]] == list(range(268))
    checked = []
    incidences = []
    for row in source["cases"]:
        arrows = set(map(tuple, row["arrows"]))
        relations = set(map(tuple, row["relations"]))
        if any(a != b and (b, a) in arrows for a, b in arrows):
            continue
        neighbours = [set() for _ in range(4)]
        for a, b in arrows:
            if a != b:
                neighbours[a].add(b)
                neighbours[b].add(a)
        if sorted(map(len, neighbours)) != [1, 1, 2, 2]:
            continue
        violations = []
        for v in range(4):
            if (v, v) not in arrows or len(neighbours[v]) != 2:
                continue
            for u in sorted(neighbours[v]):
                if len(neighbours[u]) != 2:
                    continue
                incoming = [a for a, b in arrows if b == u]
                outgoing = [b for a, b in arrows if a == u]
                node = ((u, u) not in arrows and len(incoming) == 1
                        and len(outgoing) == 1
                        and (incoming[0], u, outgoing[0]) in relations)
                if not node:
                    violations.append([v, u])
                elif row["pairwise_completion"]:
                    incidences.append([row["index"], v, u])
        assert (not violations) == row["pairwise_completion"]
        checked.append({"case": row["index"], "arrows": row["arrows"],
                        "relations": row["relations"], "violations": violations,
                        "pairwise_completion": row["pairwise_completion"],
                        "failure": row["failure"]})
    assert len(checked) == 22
    assert [r["case"] for r in checked if r["violations"]] == [96, 106]
    assert incidences == [[70, 2, 1], [95, 0, 1]]
    result = {"date": datetime.now(timezone.utc).isoformat(), "agent": "/root",
              "status": "verified-computationally", "field": source["field"],
              "side": source["side"], "python": platform.python_version(),
              "source": str(SOURCE), "source_engine": source["engine"],
              "source_engine_version": source["engine_version"],
              "cases": checked, "positive_internal_loop_incidences": incidences}
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print("Verified 22 path presentations: 20 pass; cases 96 and 106 fail.")
    print("Every extended neighbour of an internal loop in a passing case is a zero node.")


if __name__ == "__main__":
    main()
