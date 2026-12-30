"""Test two specified subgraphs of wide containment, with matching certificates.

Generate: uv run python experiments/wide-sperner/two_shadow_probe.py
Verify:   uv run python experiments/wide-sperner/two_shadow_probe.py --verify

Algebra/module operations use Python QPA over F_2. Python enumerates finite
set systems and containment graphs. This is a bounded route diagnostic.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import sys

import networkx as nx

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib"))
OUTPUT = ROOT / "data/wide-sperner/two_shadow_probe.json"

# (number of vertices, arrows, truncation length); zero selects relations below.
CASES = {
    "outfork": (4, [(1, 2), (2, 3), (2, 4)], 2),
    "linear_a4": (4, [(1, 2), (2, 3), (3, 4)], 4),
    "linear_a4_l3": (4, [(1, 2), (2, 3), (3, 4)], 3),
    "star_d4": (4, [(1, 2), (1, 3), (1, 4)], 2),
    "cycle4_l3": (4, [(1, 2), (2, 3), (3, 4), (4, 1)], 3),
    "linear_a5": (5, [(1, 2), (2, 3), (3, 4), (4, 5)], 5),
    "fork5_rad2": (5, [(1, 2), (2, 3), (2, 4), (4, 5)], 2),
    "d5": (5, [(3, 2), (2, 1), (3, 4), (3, 5)], 5),
    "preproj_a3_k": (4, [(1, 2), (2, 1), (2, 3), (3, 2)], 0),
    "preproj_a4": (4, [(1, 2), (2, 1), (2, 3), (3, 2), (3, 4), (4, 3)], 0),
    "commutative_square": (4, [(1, 2), (1, 3), (2, 4), (3, 4)], 0),
    "e6": (6, [(3, 2), (2, 1), (3, 4), (4, 5), (3, 6)], 6),
}


def faces(vertices, compatible, accept, max_size):
    """Enumerate a hereditary family inside a compatibility clique complex."""
    answer = []

    def grow(current, remaining):
        if not accept(current):
            return
        answer.append(current)
        if len(current) == max_size:
            return
        for index, x in enumerate(remaining):
            grow(current + (x,), [y for y in remaining[index + 1:] if compatible(x, y)])

    grow((), list(vertices))
    return answer


def matching_certificate(left, right, edges):
    graph = nx.Graph()
    lnodes = [(0, u) for u in left]
    graph.add_nodes_from(lnodes)
    graph.add_nodes_from((1, v) for v in right)
    graph.add_edges_from(((0, u), (1, v)) for u, v in edges)
    match = nx.algorithms.bipartite.maximum_matching(graph, top_nodes=lnodes)
    cover = nx.algorithms.bipartite.to_vertex_cover(graph, match, top_nodes=lnodes)
    return {
        "matching": [[u, match[(0, u)][1]] for u in left if (0, u) in match],
        "cover_left": sorted(u for side, u in cover if side == 0),
        "cover_right": sorted(v for side, v in cover if side == 1),
    }


def graphs(record, i):
    g = [set(x) for x in record["genminimal_faces"]]
    s = [set(x) for x in record["semibricks"]]
    w = [set(x) for x in record["wides"]]
    n = record["vertices"]
    left = [u for u in range(len(s)) if len(s[u]) == i]
    right = [v for v in range(len(s)) if len(s[v]) == n - i]
    upper = {(u, v) for u in left for v in right if g[v] <= g[u]}
    lower = {(u, v) for u in left for v in right if s[u] <= s[v]}
    full = {(u, v) for u in left for v in right if w[u] <= w[v]}
    assert upper | lower <= full
    return left, right, {"upper": upper, "lower": lower, "union": upper | lower, "full": full}


def generate(name):
    import qpa
    from ar_knitting_qpa import knit_indecomposables

    n, edges, loewy = CASES[name]
    quiver = qpa.Quiver.indexed(n, [(a, b, f"a{i}") for i, (a, b) in enumerate(edges)])
    field = qpa.Field.prime(2)
    relation_words = []
    if loewy:
        algebra = qpa.QuotientAlgebra.truncated(field, quiver, loewy)
    else:
        path = qpa.PathAlgebra(field, quiver)
        g = [path.generator(f"a{i}") for i in range(len(edges))]
        if name == "commutative_square":
            relations = [g[0] * g[2] - g[1] * g[3]]
            relation_words = ["a0*a2-a1*a3"]
        else:
            relations = [g[0] * g[1], g[-1] * g[-2]]
            relation_words = ["a0*a1", f"a{len(g)-1}*a{len(g)-2}"]
            for j in range(2, len(g), 2):
                relations.append(g[j - 1] * g[j - 2] - g[j] * g[j + 1])
                relation_words.append(f"a{j-1}*a{j-2}-a{j}*a{j+1}")
        algebra = path.quotient(relations)
    knit = knit_indecomposables(algebra)
    assert knit.complete and knit.cap is None
    modules = list(knit.modules)
    hom = [[len(a.hom_basis_to(b) or []) for b in modules] for a in modules]
    tau = [m.d_tr() for m in modules]
    hom_tau = [[len(a.hom_basis_to(b) or []) for b in tau] for a in modules]
    end_rad = [len(m.endomorphism_algebra().radical_basis_matrices) for m in modules]
    bricks = [x for x, r in enumerate(end_rad) if r == 0]
    rigid = [x for x in range(len(modules)) if hom_tau[x][x] == 0]
    semibricks = faces(bricks, lambda x, y: hom[x][y] == hom[y][x] == 0,
                      lambda _: True, n)

    def gen_minimal(summands):
        for x in summands:
            rest = qpa.MatrixModule.direct_sum([modules[y] for y in summands if y != x])
            if rest is not None and rest.right_fac_approximation(modules[x]).is_surjective:
                return False
        return True

    generators = faces(rigid, lambda x, y: hom_tau[x][y] == hom_tau[y][x] == 0,
                       gen_minimal, n)
    wides = [set(y for y in range(len(modules))
                 if all(hom[x][y] == hom_tau[y][x] == 0 for x in s)) for s in generators]
    assert len(set(map(frozenset, wides))) == len(generators) == len(semibricks)
    simples = []
    for generator, wide in zip(generators, wides):
        candidates = [s for s in semibricks if len(s) == n - len(generator) and set(s) <= wide]
        assert len(candidates) == 1
        simples.append(candidates[0])
    result = {
        "case": name, "vertices": n, "arrows": edges,
        "truncation_length": loewy or None, "relations": relation_words,
        "ar_queue_exhausted": True, "cap": None,
        "module_dimensions": [m.dimension_vector for m in modules],
        "hom_dimensions": hom, "hom_to_tau_dimensions": hom_tau,
        "endomorphism_radical_dimensions": end_rad,
        "genminimal_faces": generators, "semibricks": simples,
        "wides": list(map(sorted, wides)), "rank_pairs": [],
    }
    for i in range(1, (n + 1) // 2):
        left, right, edge_sets = graphs(result, i)
        assert len(left) == len(right)
        certificates = {kind: matching_certificate(left, right, sorted(es))
                        for kind, es in edge_sets.items()}
        result["rank_pairs"].append({"i": i, "size": len(left), "certificates": certificates})
    return result


def verify(record):
    """Check the finite categorical tables and primal/dual graph certificates.

    This trusts the recorded QPA Hom and AR tables. Regeneration checks their
    provenance. Gen-minimality is checked here by a different criterion from
    generation: Gen(N) = ^perp(N^perp) for tau-rigid N.
    """
    n = record["vertices"]
    hom, ht = record["hom_dimensions"], record["hom_to_tau_dimensions"]
    m = len(hom)
    assert record["ar_queue_exhausted"] and record["cap"] is None
    assert all(len(row) == m for row in hom + ht)
    bricks = [x for x, r in enumerate(record["endomorphism_radical_dimensions"]) if r == 0]
    all_s = faces(bricks, lambda x, y: hom[x][y] == hom[y][x] == 0, lambda _: True, n)
    gs = [set(x) for x in record["genminimal_faces"]]
    ss = [set(x) for x in record["semibricks"]]
    ws = [set(x) for x in record["wides"]]
    assert len(gs) == len(ss) == len(ws) == len(all_s)
    assert {frozenset(s) for s in ss} == {frozenset(s) for s in all_s}
    assert len(set(map(frozenset, gs))) == len(gs)
    assert len(set(map(frozenset, ws))) == len(ws)
    for g, s, w in zip(gs, ss, ws):
        assert len(g) + len(s) == n and s <= w
        assert all(ht[x][y] == 0 for x in g for y in g)
        assert w == {y for y in range(m) if all(hom[x][y] == ht[y][x] == 0 for x in g)}
        for x in g:
            assert any(hom[x][y] > 0 and all(hom[z][y] == 0 for z in g - {x})
                       for y in range(m)), (record["case"], g, x, "nonminimal generator")
    for row in record["rank_pairs"]:
        left, right, edge_sets = graphs(record, row["i"])
        assert len(left) == len(right) == row["size"]
        for kind, es in edge_sets.items():
            cert = row["certificates"][kind]
            pairs = [tuple(p) for p in cert["matching"]]
            cl, cr = set(cert["cover_left"]), set(cert["cover_right"])
            assert cl <= set(left) and cr <= set(right)
            assert len({u for u, _ in pairs}) == len({v for _, v in pairs}) == len(pairs)
            assert all(p in es for p in pairs)
            assert all(u in cl or v in cr for u, v in es)
            assert len(pairs) == len(cl) + len(cr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    if args.verify:
        data = json.loads(args.output.read_text())
    else:
        data = {
            "schema": "wide-two-shadow-probe-v1", "date": datetime.now().astimezone().isoformat(),
            "agent": "codex", "field": "F_2", "qpa_version": version("qpa-rust"),
            "networkx_version": version("networkx"),
            "conventions": "Right modules; path products in traversal order; arrows and vertices one-based mathematically, stored module and wide indices zero-based.",
            "cases": [generate(name) for name in CASES],
        }
    for record in data["cases"]:
        verify(record)
        for row in record["rank_pairs"]:
            counts = {k: len(v["matching"]) for k, v in row["certificates"].items()}
            print(record["case"], "rank", row["i"], "size", row["size"], counts)
    if not args.verify:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(data, indent=2) + "\n")
    print("Verified", len(data["cases"]), "presentations and",
          sum(len(r["rank_pairs"]) for r in data["cases"]), "rank pairs.")


if __name__ == "__main__":
    main()
