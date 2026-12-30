"""Verify the branching obstruction using the certified rank-four Hom tables.

This replay reconstructs the torsion lattice from Hom vanishing, independently
of the saved support-tau-tilting fan used in the original completion census.
It performs finite-set operations only; the input Hom spaces were computed
with QPA. The accompanying proof transfers the conclusion to every field.
"""

from collections import Counter
from datetime import datetime, timezone
from itertools import combinations
import json
from pathlib import Path
import platform
import time

from lib.finite_semibrick_completion import finite_completion_from_hom


SOURCE = Path("data/brick-conjectures/gentle-rank-four-completion.json")
OUT = Path("data/brick-conjectures/gentle-completion-branching.verification.json")


def main():
    saved = json.loads(SOURCE.read_text())
    assert saved["status"] == "complete"
    cases = saved["cases"]
    assert [row["index"] for row in cases] == list(range(268))
    counts = Counter()
    witnesses = []
    started = time.monotonic()
    for row in cases:
        replay = finite_completion_from_hom(row["hom"], row["bricks"], 4)
        assert set(replay["torsion_classes"]) == set(row["torsion_classes"])
        assert {tuple(f) for f in replay["facets"]} == {
            tuple(f) for f in row["facets"]}
        assert (replay["failure"] is None) == row["pairwise_completion"]
        neighbours = [set() for _ in range(4)]
        for a, b in row["arrows"]:
            if a != b:
                neighbours[a].add(b)
                neighbours[b].add(a)
        degree = max(map(len, neighbours))
        counts[f"degree_{degree}_" + (
            "passes" if row["pairwise_completion"] else "fails")] += 1
        if degree >= 3:
            assert not row["pairwise_completion"]
            failure = row["failure"]
            assert len(failure) == 3
            facets = [set(f) for f in row["facets"]]
            assert not any(set(failure) <= f for f in facets)
            pair_facets = []
            for pair in combinations(failure, 2):
                containing = next(i for i, f in enumerate(facets) if set(pair) <= f)
                pair_facets.append({"pair": list(pair), "facet_index": containing})
            witnesses.append({"index": row["index"], "arrows": row["arrows"],
                              "relations": row["relations"], "failure": failure,
                              "pair_completions": pair_facets})
        if row["index"] % 50 == 0:
            print(row["index"], round(time.monotonic() - started, 2), flush=True)
    assert len(witnesses) == 80
    result = {"date": datetime.now(timezone.utc).isoformat(), "agent": "/root",
              "status": "verified-computationally", "field": saved["field"],
              "side": saved["side"], "python": platform.python_version(),
              "source": str(SOURCE), "source_engine": saved["engine"],
              "source_engine_version": saved["engine_version"],
              "cases": len(cases), "degree_counts": dict(sorted(counts.items())),
              "branching_witnesses": witnesses,
              "seconds": time.monotonic() - started}
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "branching_witnesses"}))


if __name__ == "__main__":
    main()
