"""Generate and check chain-cover certificates for the finite gentle catalog.

NetworkX finds matchings; the verifier checks the matching edges, cardinality,
and incidence directly. The existing QPA Hom/torsion catalog is the input.
"""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

import networkx as nx

from lib.finite_wide_lattice import wide_lattice_from_torsion

SOURCE = Path("data/brick-conjectures/gentle-rank-four-completion.json")
BASE = Path("data/brick-conjectures/gentle-rank-four-sperner")


def check_matching(wide, k, matching, expected):
    size = len(wide)
    assert len(matching) == size*k-expected
    assert len({a for a, b in matching}) == len(matching)
    assert len({b for a, b in matching}) == len(matching)
    for a, b in matching:
        assert 0 <= a < size*k and 0 <= b < size*k and a != b
        i, t = divmod(a, k)
        j, u = divmod(b, k)
        assert t <= u and wide[i]["mask"] & wide[j]["mask"] == wide[i]["mask"]
    # A matching in the strict product order gives vertex-disjoint chains:
    # every vertex has at most one predecessor/successor and there is no cycle.


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    source = json.loads(SOURCE.read_text())["cases"]
    assert len(source) == 268 and [c["index"] for c in source] == list(range(268))
    cert_path = BASE.with_suffix(".certificate.json")
    certificate = [] if args.generate else json.loads(cert_path.read_text())["cases"]
    if not args.generate:
        assert len(certificate) == 268
    for c in source:
        wide = wide_lattice_from_torsion(c["hom"], c["torsion_classes"], c["covers"])
        ranks = [sum(w["rank"] == r for w in wide) for r in range(5)]
        assert ranks == ranks[::-1] and ranks[0] == ranks[-1] == 1
        assert all(x["rank"] < y["rank"] for x in wide for y in wide
                   if x != y and x["mask"] & y["mask"] == x["mask"])
        row = {"index": c["index"], "ranks": ranks, "matchings": []}
        size = len(wide)
        for k in range(1, 5):
            expected = sum(sorted(ranks, reverse=True)[:k])
            if args.generate:
                graph = nx.Graph()
                graph.add_nodes_from(range(size*k), bipartite=0)
                graph.add_nodes_from(range(size*k, 2*size*k), bipartite=1)
                for i, w in enumerate(wide):
                    for j, v in enumerate(wide):
                        if w["mask"] & v["mask"] != w["mask"]:
                            continue
                        for t in range(k):
                            for u in range(t, k):
                                if i != j or t != u:
                                    graph.add_edge(i*k+t, size*k+j*k+u)
                found = nx.algorithms.bipartite.maximum_matching(graph, top_nodes=range(size*k))
                matching = [[a, found[a]-size*k] for a in range(size*k) if a in found]
            else:
                matching = certificate[c["index"]]["matchings"][k-1]
            check_matching(wide, k, matching, expected)
            row["matchings"].append(matching)
        if args.generate:
            certificate.append(row)
        else:
            assert row == certificate[c["index"]]
    metadata = {"date": datetime.now(timezone.utc).isoformat(), "agent": "/root",
                "source": str(SOURCE), "field": "F5", "module_side": "right",
                "algebra_engine": "qpa-rust 0.1.0 (source catalog)",
                "networkx": nx.__version__, "cases": 268, "status": "verified"}
    if args.generate:
        cert_path.write_text(json.dumps({"metadata": metadata, "cases": certificate}, indent=2)+"\n")
    BASE.with_suffix(".verification.json").write_text(json.dumps(metadata, indent=2)+"\n")
    print("Verified 268 finite gentle wide lattices over F5; all are strongly Sperner.")


if __name__ == "__main__":
    main()
