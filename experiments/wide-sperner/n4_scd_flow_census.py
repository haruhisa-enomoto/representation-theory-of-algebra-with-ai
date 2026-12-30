"""Exact symmetric-chain-decomposition test on the existing n=4 string corpus.

For a bounded graded rank-4 poset with Whitney vector (1,a,b,a,1), b >= a,
an SCD exists iff the cover graph has a vertex-disjoint saturated path packing
from every rank-1 element to every rank-3 element through distinct rank-2
elements.  This is one integral max-flow problem.  A packing of size a gives
one 5-chain (attach bottom/top to one path), a-1 3-chains, and b-a singleton
middle chains.

Algebra/module data come only from the owner's Kotlin FD-applet.  The source
corpus is the 654 applet-certified v=4, status=checked cases in
data/wide-sperner/sb_zoo_sweep_v1.json.  Poset processing after /subcat/wide
and /module/sbrick is ordinary combinatorics.

Run at repo root:
  bash tools/uv-run python experiments/wide-sperner/n4_scd_flow_census.py
"""

from __future__ import annotations

import json
import time
import urllib.request
from collections import Counter
from pathlib import Path

import networkx as nx

from subcat.paths import REPO_ROOT


BASE = "http://127.0.0.1:8080/api"
CID = "wide-n4-scd-flow"
LABELS = "abcdefghij"
DATE = "2026-07-11"
SOURCE = Path(REPO_ROOT) / "data/wide-sperner/sb_zoo_sweep_v1.json"
JSON_OUT = Path(REPO_ROOT) / "data/wide-sperner/n4_scd_flow_census_v1.json"
MD_OUT = Path(REPO_ROOT) / "results/wide-sperner/n4_scd_flow_census_v1.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/wide-sperner/n4_scd_flow_census.py"
)


def post(path: str, body: dict) -> tuple[int, str]:
    req = urllib.request.Request(
        f"{BASE}{path}?client_id={CID}",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=180) as response:
        return response.status, response.read().decode()


def get_raw(path: str) -> tuple[int, str]:
    with urllib.request.urlopen(
        f"{BASE}{path}?client_id={CID}", timeout=180
    ) as response:
        return response.status, response.read().decode()


def get(path: str):
    return json.loads(get_raw(path)[1])


def algebra_body(case: dict) -> dict:
    return {
        "quiver": {
            "vertices": [str(i + 1) for i in range(case["v"])],
            "arrows": [
                {
                    "label": LABELS[t],
                    "from": str(source + 1),
                    "to": str(target + 1),
                }
                for t, (source, target) in enumerate(case["arrows"])
            ],
        },
        "monoRelations": case["mono_relations"],
        "biRelations": [],
    }


def ranks_from_semibricks(
    wides: list[frozenset[str]], sbricks: list[frozenset[str]]
) -> list[int]:
    order = sorted(range(len(wides)), key=lambda i: len(wides[i]))
    ranks: list[int | None] = [None] * len(wides)
    for semibrick in sbricks:
        hits = [i for i in order if semibrick <= wides[i]]
        if not hits:
            raise AssertionError(f"semibrick has no containing wide: {semibrick}")
        index = hits[0]
        if ranks[index] is not None:
            raise AssertionError("semibrick-to-minimal-wide map is not injective")
        ranks[index] = len(semibrick)
    if len(sbricks) != len(wides) or any(rank is None for rank in ranks):
        raise AssertionError("semibrick-to-wide map is not a bijection")
    return [int(rank) for rank in ranks]


def scd_flow(
    wides: list[frozenset[str]], ranks: list[int]
) -> tuple[int, int, list[list[int]], list[int]]:
    levels = [[i for i, rank in enumerate(ranks) if rank == k] for k in range(5)]
    whitney = [len(level) for level in levels]
    if whitney[0] != 1 or whitney[4] != 1 or whitney[1] != whitney[3]:
        raise AssertionError(f"not bounded/rank-symmetric: {whitney}")
    if whitney[2] < whitney[1]:
        raise AssertionError(f"not rank-unimodal: {whitney}")

    source, sink = ("source",), ("sink",)
    graph = nx.DiGraph()
    for x in levels[1]:
        graph.add_edge(source, (1, x), capacity=1)
        for y in levels[2]:
            if wides[x] < wides[y]:
                graph.add_edge((1, x), (2, y, "in"), capacity=1)
    for y in levels[2]:
        graph.add_edge((2, y, "in"), (2, y, "out"), capacity=1)
        for z in levels[3]:
            if wides[y] < wides[z]:
                graph.add_edge((2, y, "out"), (3, z), capacity=1)
    for z in levels[3]:
        graph.add_edge((3, z), sink, capacity=1)

    value, flow = nx.maximum_flow(graph, source, sink)
    paths = []
    if value == whitney[1]:
        for x in levels[1]:
            ys = [
                y
                for y in levels[2]
                if flow.get((1, x), {}).get((2, y, "in"), 0) == 1
            ]
            if len(ys) != 1:
                raise AssertionError("flow does not choose one middle per rank-1")
            y = ys[0]
            zs = [
                z
                for z in levels[3]
                if flow.get((2, y, "out"), {}).get((3, z), 0) == 1
            ]
            if len(zs) != 1:
                raise AssertionError("flow does not choose one rank-3 successor")
            paths.append([x, y, zs[0]])
        flat = [vertex for path in paths for vertex in path]
        if len(flat) != len(set(flat)):
            raise AssertionError("flow paths are not vertex-disjoint")
        if set(path[0] for path in paths) != set(levels[1]):
            raise AssertionError("flow misses rank 1")
        if set(path[2] for path in paths) != set(levels[3]):
            raise AssertionError("flow misses rank 3")
        if not all(wides[x] < wides[y] < wides[z] for x, y, z in paths):
            raise AssertionError("reported path is not a chain")

        # Construct and verify the resulting SCD/profile-exact partition.
        bottom, top = levels[0][0], levels[4][0]
        decomposition = [[bottom, *paths[0], top]]
        decomposition.extend(paths[1:])
        used_middle = {path[1] for path in paths}
        decomposition.extend([[y] for y in levels[2] if y not in used_middle])
        flattened = [vertex for chain in decomposition for vertex in chain]
        if sorted(flattened) != list(range(len(wides))):
            raise AssertionError("constructed chains do not partition the poset")
        expected = Counter({5: 1, 3: whitney[1] - 1, 1: whitney[2] - whitney[1]})
        actual = Counter(map(len, decomposition))
        if actual != +expected:
            raise AssertionError(f"wrong SCD profile: {actual} != {+expected}")
    return whitney[1], value, paths, whitney


def analyze(case: dict) -> dict:
    body = algebra_body(case)
    status, _ = post("/algebra", body)
    if status not in range(200, 300):
        raise AssertionError(f"POST /algebra returned {status}")
    status, _ = get_raw("/rf-algebra")
    if status != 201:
        raise AssertionError(f"GET /rf-algebra returned {status}")
    info = get("/algebra-info")
    class_name = info.get("className", "")
    if "Representation-finite" not in class_name:
        raise AssertionError(f"not applet-certified rep-finite: {class_name}")
    wides = [frozenset(wide) for wide in get("/subcat/wide")]
    sbricks = [frozenset(semibrick) for semibrick in get("/module/sbrick")]
    ranks = ranks_from_semibricks(wides, sbricks)
    demand, flow, paths, whitney = scd_flow(wides, ranks)
    if whitney != case["whitney"] or len(wides) != case["n_wides"]:
        raise AssertionError("fresh wide data disagree with source corpus")
    return {
        "idx": case["idx"],
        "key": case["key"],
        "n_wides": len(wides),
        "whitney": whitney,
        "flow": flow,
        "demand": demand,
        "scd": flow == demand,
        "paths": paths,
        **({"algebra_body": body} if flow != demand else {}),
    }


def write_summary(output: dict) -> None:
    records = output["records"]
    failures = [record for record in records if not record["scd"]]
    max_case = max(records, key=lambda record: record["n_wides"])
    lines = [
        "# Rank-4 SCD flow census (v1)",
        "",
        f"- Date: {output['date']}  Agent: {output['agent']}  Thread: wide-sperner",
        f"- Script: `{output['script']}`",
        f"- Command: `{output['command']}`",
        f"- Source: `{output['source']}`",
        f"- Scope: {len(records)} applet-certified representation-finite "
        "quadratic-monomial special-biserial/string algebras with 4 simples",
        f"- Result: **{len(records) - len(failures)}/{len(records)} admit an "
        "explicit symmetric chain decomposition; "
        f"{len(failures)} failures**",
        f"- Runtime: {output['elapsed_s']} seconds",
        "",
        "## Criterion and certificate",
        "",
        "For Whitney vector `(1,a,b,a,1)`, the script builds the unit-capacity "
        "layered network rank 1 -> rank 2 -> rank 3.  Flow value `a` is "
        "equivalent to `a` vertex-disjoint saturated 3-vertex paths covering "
        "ranks 1 and 3.  Attaching bottom/top to one path gives chain profile "
        "`1 x length 5, (a-1) x length 3, (b-a) x length 1`, hence an SCD.  "
        "Every stored path certificate is rechecked against exact inclusion "
        "of the applet wide-member sets on rerun.",
        "",
        "## Size stress",
        "",
        f"Largest case: idx {max_case['idx']}, {max_case['n_wides']} wides, "
        f"Whitney `{max_case['whitney']}`, flow "
        f"{max_case['flow']}/{max_case['demand']}.",
        "",
        "## Failures",
        "",
        "None." if not failures else json.dumps(failures, indent=2),
    ]
    MD_OUT.write_text("\n".join(lines) + "\n")


def main() -> None:
    source = json.loads(SOURCE.read_text())
    cases = [
        case
        for case in source["cases"]
        if case["status"] == "checked" and case["v"] == 4
    ]
    start = time.time()
    records = []
    for count, case in enumerate(cases, 1):
        records.append(analyze(case))
        if count % 100 == 0:
            print(f"processed {count}/{len(cases)}")
    output = {
        "date": DATE,
        "agent": "codex",
        "thread": "wide-sperner",
        "script": "experiments/wide-sperner/n4_scd_flow_census.py",
        "command": COMMAND,
        "source": "data/wide-sperner/sb_zoo_sweep_v1.json",
        "conventions": {
            "algebra_data": "owner Kotlin FD-applet only",
            "order": "wide subcategories ordered by inclusion of indecomposable-member sets",
            "rank": "cardinality of the corresponding semibrick",
            "criterion": "rank-4 SCD iff full vertex-disjoint rank1-rank2-rank3 path packing",
        },
        "scope": {
            "v": 4,
            "status": "checked",
            "cases": len(cases),
            "corpus_class": "existing quadratic-monomial special-biserial/string corpus",
        },
        "elapsed_s": round(time.time() - start, 2),
        "counts": {
            "passes": sum(record["scd"] for record in records),
            "failures": sum(not record["scd"] for record in records),
        },
        "records": records,
    }
    JSON_OUT.write_text(json.dumps(output, indent=2) + "\n")
    write_summary(output)
    print(json.dumps({"counts": output["counts"], "elapsed_s": output["elapsed_s"]}))


if __name__ == "__main__":
    main()
