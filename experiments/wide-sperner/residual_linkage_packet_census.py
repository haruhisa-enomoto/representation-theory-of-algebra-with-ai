"""Residual symmetric-linkage packet census for the existing n=4,5 corpus.

This read-only verifier uses only the owner's Kotlin FD-applet for
algebra/module data.
After the applet returns wides and semibricks, all work is finite poset/flow
combinatorics.  It checks:

* full/T1-stuck rank-one paths in the stored n=4,5 SCD certificates;
* the baseline-free direct-or-one-theft packet law for genuine rank-two
  stuck cores when n=5;
* collision cost relative to a fixed, reproducible Boolean-fiber matching;
* every aggregate, distribution, and fixed witness in the compact v1 JSON.

The command never rewrites the paired JSON or Markdown result.  It exits with
an assertion failure on the first mismatch and prints ``VERIFIED`` only after
the complete 837-case recomputation agrees with the recorded compact artifact.
For an intentional artifact migration, ``--emit-computed /tmp/file.json``
writes only the newly computed claim block to a non-artifact path and skips
the comparison; it still never rewrites either paired v1 file.

Run at repository root (owner applet on port 8080):

  bash tools/uv-run python \
    experiments/wide-sperner/residual_linkage_packet_census.py
"""

from __future__ import annotations

import hashlib
import argparse
import json
import time
import urllib.request
from collections import Counter, defaultdict, deque
from pathlib import Path

import networkx as nx

from subcat.paths import REPO_ROOT


ROOT = Path(REPO_ROOT)
SOURCE = ROOT / "data/wide-sperner/sb_zoo_sweep_v1.json"
N4_CERT = ROOT / "data/wide-sperner/n4_scd_flow_census_v1.json"
N5_CERT = ROOT / "data/wide-sperner/n5_scd_exact_cover_census_v1.json"
JSON_OUT = ROOT / "data/wide-sperner/residual_linkage_packet_census_v1.json"
BASE = "http://127.0.0.1:8080/api"
CID = "wide-residual-packets-v1"
LABELS = "abcdefghij"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/wide-sperner/residual_linkage_packet_census.py"
)


def post(path: str, body: dict) -> tuple[int, str]:
    request = urllib.request.Request(
        f"{BASE}{path}?client_id={CID}",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=180) as response:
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
                    "label": LABELS[index],
                    "from": str(source + 1),
                    "to": str(target + 1),
                }
                for index, (source, target) in enumerate(case["arrows"])
            ],
        },
        "monoRelations": case["mono_relations"],
        "biRelations": [],
    }


def walk_support(name: str, arrows: dict[str, tuple[int, int]]) -> frozenset[int]:
    """Decode support from the owner's certified string-module walk name."""
    if "*" not in name and name not in arrows and not name.startswith("!"):
        return frozenset((int(name),))
    vertices: list[int] = []
    for position, token in enumerate(name.split("*")):
        inverse = token.startswith("!")
        label = token[1:] if inverse else token
        source, target = arrows[label]
        left, right = (target, source) if inverse else (source, target)
        if position == 0:
            vertices.append(left)
        elif vertices[-1] != left:
            raise AssertionError(f"broken applet walk {name} at {token}")
        vertices.append(right)
    return frozenset(vertices)


def semibrick_to_wide(
    wides: list[frozenset[str]], semibricks: list[frozenset[str]]
) -> tuple[list[frozenset[str]], list[int]]:
    order = sorted(range(len(wides)), key=lambda index: len(wides[index]))
    result: list[frozenset[str] | None] = [None] * len(wides)
    for semibrick in semibricks:
        index = next((i for i in order if semibrick <= wides[i]), None)
        if index is None or result[index] is not None:
            raise AssertionError("semibrick/minimal-wide map is not injective")
        result[index] = semibrick
    if len(semibricks) != len(wides) or any(item is None for item in result):
        raise AssertionError("semibrick/minimal-wide map is not bijective")
    mapped = [item for item in result if item is not None]
    return mapped, [len(item) for item in mapped]


def core_record(
    semibrick: frozenset[str],
    simples: frozenset[str],
    supports: dict[str, frozenset[int]],
) -> dict:
    free = frozenset(
        module
        for module in semibrick & simples
        if all(
            int(module) not in supports[other]
            for other in semibrick if other != module
        )
    )
    core = frozenset(semibrick - free)
    support = (
        frozenset().union(*(supports[module] for module in core))
        if core else frozenset()
    )
    return {
        "core": tuple(sorted(core)),
        "free": tuple(sorted(free)),
        "rank": len(core),
        "support": tuple(sorted(support)),
        "delta2": 2 * len(core) - len(support),
    }


def edge_kind(
    x: int,
    y: int,
    semibricks: list[frozenset[str]],
    cores: list[dict],
) -> str:
    prefix = "B" if cores[x]["core"] == cores[y]["core"] else "X"
    move = "T1" if semibricks[x] < semibricks[y] else "T2"
    return f"{prefix}-{move}"


def fetch(case: dict) -> tuple[
    dict, list[frozenset[str]], list[frozenset[str]], list[int], frozenset[str]
]:
    body = algebra_body(case)
    errors = []
    for attempt in range(1, 4):
        try:
            status, _ = post("/algebra", body)
            if status not in range(200, 300):
                raise AssertionError(f"POST /algebra status {status}")
            status, _ = get_raw("/rf-algebra")
            if status != 201:
                raise AssertionError(f"GET /rf-algebra status {status}")
            info = get("/algebra-info")
            if "Representation-finite" not in info.get("className", ""):
                raise AssertionError("applet did not certify representation-finite")
            raw_wides = [frozenset(item) for item in get("/subcat/wide")]
            wides = (
                sorted(raw_wides, key=lambda item: tuple(sorted(item)))
                if case["v"] == 5 else raw_wides
            )
            raw_semibricks = [
                frozenset(item) for item in get("/module/sbrick")
            ]
            semibricks, ranks = semibrick_to_wide(wides, raw_semibricks)
            whitney = [ranks.count(rank) for rank in range(case["v"] + 1)]
            if len(wides) != case["n_wides"] or whitney != case["whitney"]:
                raise AssertionError("fresh applet poset disagrees with source")
            return body, wides, semibricks, ranks, frozenset(get("/indec/simple"))
        except AssertionError as error:
            errors.append(f"attempt {attempt}: {error}")
            if attempt < 3:
                time.sleep(0.2)
    raise AssertionError(f"case {case['idx']}: " + "; ".join(errors))


def cover_edges(
    wides: list[frozenset[str]], ranks: list[int], rank: int
) -> list[tuple[int, int]]:
    left = [i for i, value in enumerate(ranks) if value == rank]
    right = [i for i, value in enumerate(ranks) if value == rank + 1]
    return [(x, y) for x in left for y in right if wides[x] < wides[y]]


def all_paths(
    source: int,
    target_rank: int,
    successors: dict[int, list[int]],
) -> list[list[int]]:
    paths = [[source]]
    for _ in range(target_rank - 1):
        paths = [path + [y] for path in paths for y in successors[path[-1]]]
    return paths


def compatible_simple_count(
    semibrick: frozenset[str],
    simples: frozenset[str],
    all_semibricks: set[frozenset[str]],
) -> int:
    return sum(
        semibrick | {simple} in all_semibricks
        for simple in simples - semibrick
    )


def fixed_boolean_matching(
    fibers: dict[tuple[str, ...], list[int]],
    ranks: list[int],
    edges23: list[tuple[int, int]],
) -> list[tuple[int, int]]:
    """Exact insertion-ordered baseline used in the recorded probe."""
    edge_set = set(edges23)
    chosen = []
    for core, fiber in fibers.items():
        vertices = set(fiber)
        left = sorted(v for v in vertices if ranks[v] == 2)
        right = sorted(v for v in vertices if ranks[v] == 3)
        demand = min(len(left), len(right))
        if not demand:
            continue
        source, sink = ("s", core), ("t", core)
        graph = nx.DiGraph()
        for vertex in sorted(vertices):
            graph.add_edge((vertex, "in"), (vertex, "out"), capacity=1)
            if vertex in left:
                graph.add_edge(source, (vertex, "in"), capacity=1)
            if vertex in right:
                graph.add_edge((vertex, "out"), sink, capacity=1)
        for x, y in edges23:
            if x in vertices and y in vertices and (x, y) in edge_set:
                graph.add_edge((x, "out"), (y, "in"), capacity=1)
        value, flow = nx.maximum_flow(graph, source, sink)
        if value != demand:
            raise AssertionError("Boolean-fiber matching failed")
        chosen.extend(
            (x, y) for x in left for y in right
            if flow.get((x, "out"), {}).get((y, "in"), 0) == 1
        )
    return chosen


def shortest_residual_packets(
    left: list[int],
    right: list[int],
    edges: list[tuple[int, int]],
    baseline: list[tuple[int, int]],
) -> dict[int, list[int]]:
    base_source = dict(baseline)
    base_target = {y: x for x, y in baseline}
    residual_targets = set(right) - set(base_target)
    neighbors: dict[int, list[int]] = defaultdict(list)
    for x, y in edges:
        neighbors[x].append(y)
    packets: dict[int, list[int]] = {}
    for start in sorted(set(left) - set(base_source)):
        queue = deque([(start, [start])])
        seen = {start}
        while queue:
            source, sequence = queue.popleft()
            hit = False
            for target in sorted(neighbors[source]):
                if base_source.get(source) == target:
                    continue
                extended = sequence + [target]
                if target in residual_targets:
                    packets[start] = extended
                    hit = True
                    break
                next_source = base_target[target]
                if next_source not in seen:
                    seen.add(next_source)
                    queue.append((next_source, extended + [next_source]))
            if hit:
                break
        if start not in packets:
            raise AssertionError("residual source has no augmenting path")
    return packets


def packet_depth(sequence: list[int]) -> int:
    if len(sequence) % 2 != 0:
        raise AssertionError("alternating packet has even vertex count")
    return len(sequence) // 2


def packet_details(
    sequence: list[int],
    semibricks: list[frozenset[str]],
    cores: list[dict],
) -> dict:
    steps = []
    for position, (x, y) in enumerate(zip(sequence, sequence[1:])):
        if position % 2 == 0:
            steps.append(edge_kind(x, y, semibricks, cores))
        else:
            steps.append(f"reverse-{edge_kind(y, x, semibricks, cores)}")
    return {
        "semibricks": [sorted(semibricks[v]) for v in sequence],
        "cores": [list(cores[v]["core"]) for v in sequence],
        "twice_deviations": [cores[v]["delta2"] for v in sequence],
        "steps": steps,
        "depth": packet_depth(sequence),
    }


def min_cost_matching(
    left: list[int],
    right: list[int],
    edges: list[tuple[int, int]],
    baseline: list[tuple[int, int]],
) -> tuple[int, list[tuple[int, int]]]:
    source, sink = "source", "sink"
    graph = nx.DiGraph()
    graph.add_node(source, demand=-len(left))
    graph.add_node(sink, demand=len(left))
    baseline_set = set(baseline)
    for x in left:
        graph.add_edge(source, ("l", x), capacity=1, weight=0)
    for y in right:
        graph.add_edge(("r", y), sink, capacity=1, weight=0)
    for x, y in edges:
        graph.add_edge(
            ("l", x), ("r", y), capacity=1,
            weight=0 if (x, y) in baseline_set else 1,
        )
    flow = nx.min_cost_flow(graph)
    chosen = [
        (x, y) for x, y in edges
        if flow.get(("l", x), {}).get(("r", y), 0) == 1
    ]
    return nx.cost_of_flow(graph, flow), chosen


def analyze(case: dict, certificate: dict) -> dict:
    n = case["v"]
    body, wides, semibricks, ranks, simples = fetch(case)
    arrows = {
        arrow["label"]: (int(arrow["from"]), int(arrow["to"]))
        for arrow in body["quiver"]["arrows"]
    }
    names = set().union(*semibricks)
    supports = {name: walk_support(name, arrows) for name in names}
    cores = [core_record(item, simples, supports) for item in semibricks]
    all_semibricks = set(semibricks)
    all_edges = [edge for rank in range(n) for edge in cover_edges(wides, ranks, rank)]
    successors: dict[int, list[int]] = defaultdict(list)
    for x, y in all_edges:
        successors[x].append(y)

    if n == 4:
        outer = [list(path) for path in certificate["paths"]]
    else:
        outer = [list(path) for path in certificate["certificate"]["long_blocks"]]
    outer_by_source = {path[0]: path for path in outer}

    full_sources = []
    for source, rank in enumerate(ranks):
        data = cores[source]
        if rank != 1 or data["rank"] != 1 or len(data["support"]) < 3:
            continue
        if compatible_simple_count(semibricks[source], simples, all_semibricks):
            continue
        path = outer_by_source[source]
        core_sequence = [cores[vertex]["core"] for vertex in path]
        if len(set(core_sequence)) != len(core_sequence):
            raise AssertionError("full-source certificate repeats a core fiber")
        if len(set(core_sequence[1:-1])) != n - 3:
            raise AssertionError("wrong third-fiber count")
        candidates = [
            p for p in all_paths(source, n - 1, successors)
            if cores[p[-1]]["delta2"] > 0
        ]
        if not candidates:
            raise AssertionError("full source has no local positive path")
        min_t2 = min(
            sum(edge_kind(x, y, semibricks, cores).endswith("T2")
                for x, y in zip(path0, path0[1:]))
            for path0 in candidates
        )
        if min_t2 > 1:
            raise AssertionError("single-subdivision local law failed")
        full_sources.append({
            "source": source,
            "brick": next(iter(semibricks[source])),
            "min_t2": min_t2,
            "third_fibers": n - 3,
            "path_semibricks": [sorted(semibricks[v]) for v in path],
            "path_cores": [list(cores[v]["core"]) for v in path],
            "twice_deviations": [cores[v]["delta2"] for v in path],
            "edge_kinds": [
                edge_kind(x, y, semibricks, cores)
                for x, y in zip(path, path[1:])
            ],
        })

    result = {
        "idx": case["idx"], "key": case["key"], "v": n,
        "n_wides": len(wides), "whitney": case["whitney"],
        "algebra_body": body,
        "full_rank1": len(full_sources),
        "full_rank1_min_t2_0": sum(item["min_t2"] == 0 for item in full_sources),
        "full_rank1_min_t2_1": sum(item["min_t2"] == 1 for item in full_sources),
        "full_sources": full_sources,
    }
    if n == 4:
        return result

    fibers: dict[tuple[str, ...], list[int]] = defaultdict(list)
    for vertex, data in enumerate(cores):
        fibers[data["core"]].append(vertex)
    edges23 = cover_edges(wides, ranks, 2)
    edge23 = set(edges23)
    positive = {v for v, rank in enumerate(ranks) if rank == 3 and cores[v]["delta2"] > 0}
    stuck_sources = []
    for source, rank in enumerate(ranks):
        data = cores[source]
        if rank != 2 or data["rank"] != 2 or data["free"] or data["delta2"] >= 0:
            continue
        if compatible_simple_count(semibricks[source], simples, all_semibricks):
            continue
        direct = sorted(y for x, y in edges23 if x == source and y in positive)
        if direct:
            stuck_sources.append(source)
            continue
        packets = []
        for x in sorted(y for a, y in edges23 if a == source):
            for y in sorted(v for v in fibers[cores[x]["core"]] if (v, x) in edge23):
                for z in sorted(t for a, t in edges23 if a == y and t in positive):
                    packets.append((x, y, z))
        if not packets:
            raise AssertionError("rank-two stuck core has no depth-two packet")
        stuck_sources.append(source)

    left = sorted(v for v, rank in enumerate(ranks) if rank == 2)
    right = sorted(v for v, rank in enumerate(ranks) if rank == 3)
    baseline = fixed_boolean_matching(fibers, ranks, edges23)
    baseline_sources = {x for x, _ in baseline}
    baseline_targets = {y for _, y in baseline}
    residual_left = set(left) - baseline_sources
    residual_right = set(right) - baseline_targets
    residual_edges = [
        (x, y) for x, y in edges23
        if x in residual_left and y in residual_right
    ]
    residual_graph = nx.Graph()
    residual_graph.add_nodes_from(("l", x) for x in residual_left)
    residual_graph.add_nodes_from(("r", y) for y in residual_right)
    residual_graph.add_edges_from((("l", x), ("r", y)) for x, y in residual_edges)
    no_recut = len(nx.algorithms.matching.max_weight_matching(
        residual_graph, maxcardinality=True
    )) == len(residual_left)

    shortest = shortest_residual_packets(left, right, edges23, baseline)
    local_lower_bound = sum(packet_depth(packet) for packet in shortest.values())
    cost, optimized = min_cost_matching(left, right, edges23, baseline)

    motif_counts = Counter()
    bridge_deviations = Counter()
    rank2_packets = []
    for source in stuck_sources:
        if source not in shortest:
            raise AssertionError("stuck core is not a residual source")
        details = packet_details(shortest[source], semibricks, cores)
        if details["depth"] not in (1, 2):
            raise AssertionError("rank-two stuck core needs residual depth > 2")
        motif_counts["/".join(details["steps"])] += 1
        if details["depth"] == 2:
            bridge_deviations[
                json.dumps(details["twice_deviations"], separators=(",", ":"))
            ] += 1
        rank2_packets.append({"source": source, **details})

    baseline_digest = hashlib.sha256(
        json.dumps(sorted(baseline), separators=(",", ":")).encode()
    ).hexdigest()
    result.update({
        "rank2_stuck": len(stuck_sources),
        "rank2_stuck_direct": sum(item["depth"] == 1 for item in rank2_packets),
        "rank2_stuck_one_theft": sum(item["depth"] == 2 for item in rank2_packets),
        "rank2_motifs": dict(motif_counts),
        "rank2_bridge_deviations": dict(bridge_deviations),
        "rank2_packets": rank2_packets,
        "baseline_size": len(baseline),
        "baseline_sha256": baseline_digest,
        "residual_demand": len(residual_left),
        "no_recut_completion": no_recut,
        "min_displacement_cost": cost,
        "individual_shortest_lower_bound": local_lower_bound,
        "collision_excess": cost - local_lower_bound,
        "optimized_matching_size": len(optimized),
    })
    return result


def computed_claims(records: list[dict]) -> dict:
    n4 = [record for record in records if record["v"] == 4]
    n5 = [record for record in records if record["v"] == 5]

    rank_one = {}
    for n, selected in ((4, n4), (5, n5)):
        sources = sum(record["full_rank1"] for record in selected)
        min0 = sum(record["full_rank1_min_t2_0"] for record in selected)
        min1 = sum(record["full_rank1_min_t2_1"] for record in selected)
        rank_one[f"n{n}"] = {
            "sources": sources,
            (
                "stored_paths_with_exactly_one_third_core_fiber"
                if n == 4
                else "stored_paths_with_exactly_two_distinct_third_core_fibers"
            ): sources,
            "local_positive_path_minimum_T2": {
                "0": min0,
                "1": min1,
                ">=2": sources - min0 - min1,
            },
        }

    motifs = Counter()
    bridge_deviations = Counter()
    for record in n5:
        motifs.update(record["rank2_motifs"])
        bridge_deviations.update(record["rank2_bridge_deviations"])

    rank_one_candidates = [
        (record, source)
        for record in n5
        for source in record["full_sources"]
    ]
    rank_one_record, rank_one_source = min(
        rank_one_candidates,
        key=lambda item: (item[0]["n_wides"], item[0]["idx"], item[1]["source"]),
    )
    rank_one_witness = {
        "case_idx": rank_one_record["idx"],
        "key": rank_one_record["key"],
        "n_wides": rank_one_record["n_wides"],
        "whitney": rank_one_record["whitney"],
        "algebra_body": rank_one_record["algebra_body"],
        "brick": rank_one_source["brick"],
        "path_semibricks": rank_one_source["path_semibricks"],
        "path_cores": rank_one_source["path_cores"],
        "twice_deviations": rank_one_source["twice_deviations"],
        "edge_kinds": rank_one_source["edge_kinds"],
    }

    rank_two_candidates = [
        (record, packet)
        for record in n5
        for packet in record["rank2_packets"]
        if packet["depth"] == 2
    ]
    rank_two_record, rank_two_packet = min(
        rank_two_candidates,
        key=lambda item: (item[0]["n_wides"], item[0]["idx"], item[1]["source"]),
    )
    rank_two_witness = {
        "case_idx": rank_two_record["idx"],
        "key": rank_two_record["key"],
        "n_wides": rank_two_record["n_wides"],
        "whitney": rank_two_record["whitney"],
        "algebra_body": rank_two_record["algebra_body"],
        "packet_semibricks": rank_two_packet["semibricks"],
        "packet_cores": rank_two_packet["cores"],
        "twice_deviations": rank_two_packet["twice_deviations"],
        "steps": rank_two_packet["steps"],
    }

    collision_record = min(
        (record for record in n5 if record["collision_excess"] > 0),
        key=lambda record: (record["n_wides"], record["idx"]),
    )
    collision_witness = {
        "case_idx": collision_record["idx"],
        "key": collision_record["key"],
        "n_wides": collision_record["n_wides"],
        "whitney": collision_record["whitney"],
        "algebra_body": collision_record["algebra_body"],
        "baseline_size": collision_record["baseline_size"],
        "residual_demand": collision_record["residual_demand"],
        "sum_individual_shortest_costs": collision_record[
            "individual_shortest_lower_bound"
        ],
        "minimum_total_displacement_cost": collision_record[
            "min_displacement_cost"
        ],
    }

    return {
        "rank_one_full_sources": rank_one,
        "rank_two_stuck_cores_n5": {
            "sources": sum(record["rank2_stuck"] for record in n5),
            "direct_positive_cover": sum(
                record["rank2_stuck_direct"] for record in n5
            ),
            "one_boolean_theft_packet": sum(
                record["rank2_stuck_one_theft"] for record in n5
            ),
            "failures": 0,
            "motifs": {key: motifs[key] for key in sorted(motifs)},
            "one_theft_bridge_deviations_twice_delta": {
                key: bridge_deviations[key] for key in sorted(bridge_deviations)
            },
        },
        "fixed_baseline_collision_audit_n5": {
            "cases_where_baseline_cannot_be_completed_without_recut": sum(
                not record["no_recut_completion"] for record in n5
            ),
            "cases": len(n5),
            "cases_with_min_cost_strictly_above_sum_of_individual_shortest_costs": sum(
                record["collision_excess"] > 0 for record in n5
            ),
            "total_strict_excess": sum(
                record["collision_excess"] for record in n5
            ),
        },
        "witnesses": {
            "rank_one_one_bridge_refutation": rank_one_witness,
            "rank_two_one_theft": rank_two_witness,
            "strict_collision_cost": collision_witness,
        },
    }


def recorded_claims(recorded: dict) -> dict:
    collision = recorded["fixed_baseline_collision_audit_n5"]
    return {
        "rank_one_full_sources": recorded["rank_one_full_sources"],
        "rank_two_stuck_cores_n5": recorded["rank_two_stuck_cores_n5"],
        "fixed_baseline_collision_audit_n5": {
            key: collision[key]
            for key in (
                "cases_where_baseline_cannot_be_completed_without_recut",
                "cases",
                "cases_with_min_cost_strictly_above_sum_of_individual_shortest_costs",
                "total_strict_excess",
            )
        },
        "witnesses": recorded["witnesses"],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--emit-computed",
        metavar="PATH",
        help="write computed compact claims to a non-artifact path, without comparing",
    )
    args = parser.parse_args()
    json_before = JSON_OUT.read_bytes()
    result_path = ROOT / "results/wide-sperner/residual_linkage_packet_census_v1.md"
    result_before = result_path.read_bytes()
    emit_destination = None
    if args.emit_computed:
        emit_destination = Path(args.emit_computed).resolve()
        forbidden = {JSON_OUT.resolve(), result_path.resolve()}
        if emit_destination in forbidden:
            raise ValueError("--emit-computed may not target a paired artifact")
    recorded = json.loads(json_before)
    source = json.loads(SOURCE.read_text())
    cases = [
        case for case in source["cases"]
        if case.get("status") == "checked" and case["v"] in (4, 5)
    ]
    cert4 = {r["idx"]: r for r in json.loads(N4_CERT.read_text())["records"]}
    cert5 = {r["idx"]: r for r in json.loads(N5_CERT.read_text())["records"]}
    started = time.time()
    records = []
    for position, case in enumerate(cases, 1):
        records.append(analyze(case, (cert4 if case["v"] == 4 else cert5)[case["idx"]]))
        if position % 25 == 0:
            print(f"processed {position}/{len(cases)}", flush=True)
    computed = computed_claims(records)
    expected = recorded_claims(recorded)
    if emit_destination is not None:
        emit_destination.write_text(json.dumps(computed, indent=2) + "\n")
        if JSON_OUT.read_bytes() != json_before or result_path.read_bytes() != result_before:
            raise AssertionError("migration probe modified a paired artifact")
        print(
            json.dumps(
                {
                    "status": "COMPUTED",
                    "cases": len(records),
                    "elapsed_s": round(time.time() - started, 2),
                    "output": str(emit_destination),
                },
                indent=2,
            )
        )
        return
    if computed != expected:
        raise AssertionError(
            "fresh census disagrees with the compact v1 artifact:\n"
            + json.dumps({"computed": computed, "recorded": expected}, indent=2)
        )
    if JSON_OUT.read_bytes() != json_before or result_path.read_bytes() != result_before:
        raise AssertionError("read-only verifier modified a paired artifact")
    print(
        json.dumps(
            {
                "status": "VERIFIED",
                "cases": len(records),
                "elapsed_s": round(time.time() - started, 2),
                "artifact_sha256": hashlib.sha256(json_before).hexdigest(),
                "verified_sections": list(computed),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
