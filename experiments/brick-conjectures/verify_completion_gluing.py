"""Replay separating-node gluing on the certified gentle rank-four catalog.

All algebra/module data are reused QPA results. This program checks the new
torsion-fiber and collection formulas by finite-set operations only.
"""

from datetime import datetime, timezone
from itertools import combinations
import json
from pathlib import Path
import platform

from lib.finite_semibrick_completion import finite_completion_from_hom


SOURCE = Path("data/brick-conjectures/gentle-rank-four-completion.json")
MODULES = Path("data/g-fan-classification/rank-four-finite-gentle-gf5.json")
OUT = Path("data/brick-conjectures/completion-gluing.verification.json")


def main():
    source = json.loads(SOURCE.read_text())
    module_source = json.loads(MODULES.read_text())
    rows = source["cases"]
    modules = module_source["cases"]
    assert len(rows) == len(modules) == 268
    cuts = []
    deletion_facets = 0
    for row, module_row in zip(rows, modules):
        assert row["index"] == module_row["index"]
        dimensions = [m["dimension_vector"] for m in module_row["modules"]]
        N = len(dimensions)
        for v in range(4):
            simple = next(i for i, d in enumerate(dimensions)
                          if d == [int(j == v) for j in range(4)])
            if not any(a == v for a, b in row["arrows"]):
                high = [set(f) for t, f in zip(row["torsion_classes"], row["facets"])
                        if t >> simple & 1]
                low = [set(f) for t, f in zip(row["torsion_classes"], row["facets"])
                       if not t >> simple & 1]
                for facet in high:
                    assert simple in facet
                    assert all(dimensions[i % N][v] == 0 for i in facet - {simple})
                    assert any(facet - {simple} <= other for other in low)
                    deletion_facets += 1
            rest = sorted(set(range(4)) - {v})
            for size in (1, 2):
                for left_rest in combinations(rest, size):
                    left = set(left_rest) | {v}
                    right = set(range(4)) - set(left_rest)
                    arrows = row["arrows"]
                    if any(not ({a, b} <= left or {a, b} <= right) for a, b in arrows):
                        continue
                    if any(a == v and b in left or b == v and a in right for a, b in arrows):
                        continue
                    incoming = [a for a, b in arrows if b == v]
                    outgoing = [b for a, b in arrows if a == v]
                    if not incoming or not outgoing:
                        continue
                    if any([a, v, b] not in row["relations"] for a in incoming for b in outgoing):
                        continue
                    sides = []
                    side_indices = []
                    for vertices in (left, right):
                        indices = [i for i, d in enumerate(dimensions)
                                   if all(not d[j] for j in range(4) if j not in vertices)]
                        side_indices.append(set(indices))
                        hom = [[row["hom"][i][j] for j in indices] for i in indices]
                        bricks = [i for i, original in enumerate(indices) if original in row["bricks"]]
                        side = finite_completion_from_hom(hom, bricks, len(vertices))
                        s = indices.index(simple)
                        facets = []
                        for t, f in zip(side["torsion_classes"], side["facets"]):
                            mapped = {indices[i % len(indices)] + (N if i >= len(indices) else 0) for i in f}
                            torsion = sum(1 << indices[i] for i in range(len(indices)) if t >> i & 1)
                            facets.append((bool(t >> s & 1), torsion, mapped))
                        sides.append(facets)
                    assert side_indices[0] | side_indices[1] == set(range(N))
                    assert side_indices[0] & side_indices[1] == {simple}
                    predicted = set()
                    predicted_torsion = set()
                    for level, tl, fl in sides[0]:
                        for other_level, tr, fr in sides[1]:
                            if level != other_level:
                                continue
                            if level:
                                assert simple in fl
                                facet = (fl - {simple}) | fr
                            else:
                                assert simple + N in fr
                                facet = fl | (fr - {simple + N})
                            assert len(facet) == 4
                            predicted.add(tuple(sorted(facet)))
                            predicted_torsion.add(tl | tr)
                    assert predicted == {tuple(f) for f in row["facets"]}
                    assert predicted_torsion == set(row["torsion_classes"])
                    cuts.append({"case": row["index"], "vertex": v,
                                 "left": sorted(left), "right": sorted(right),
                                 "collections": len(predicted)})
    result = {"date": datetime.now(timezone.utc).isoformat(), "agent": "/root",
              "status": "verified-computationally", "field": source["field"],
              "side": source["side"], "python": platform.python_version(),
              "source": str(SOURCE), "module_source": str(MODULES),
              "source_engine": source["engine"],
              "source_engine_version": source["engine_version"],
              "simple_projective_deletion_facets": deletion_facets,
              "separating_node_cuts": cuts}
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "separating_node_cuts"}))
    print("separating node cuts", len(cuts))


if __name__ == "__main__":
    main()
