"""Targeted n=6 one-vertex extensions of the five highest-risk n=5 cases.

This is the deterministic REFUTE arm requested in the owner-approved
wide-Sperner campaign.  Algebra/module data come only from the owner's Kotlin
FD-applet.  Local work before the applet is presentation combinatorics:

* recover the base algebra's nonzero quadratic continuations;
* attach vertex 6 by every legal one-arrow orientation;
* enumerate every compatible continuation choice extending the base matching;
* retain exactly finite-dimensional monomial special-biserial presentations;
* deduplicate by a six-vertex presentation canonical form.

For every applet-certified representation-finite algebra, fetch wide(A) and
all semibricks, validate the semibrick<->wide rank dictionary, rank symmetry,
and full-height grading, then test every symmetric-rank linkage flow.  A failed
linkage triggers the exact Greene--Kleitman d_k battery and stores its primal
antichain certificate if strong Sperner actually fails.

The optional ``--max-added-arrows 2`` enumerates the corresponding complete
two-arrow family (both arrows incident with vertex 6); it is not used in the
recorded v1 one-arrow run unless explicitly requested.

Run at repository root with the owner applet listening::

    bash tools/uv-run python \
      experiments/wide-sperner/n6_risk_extension_linkage.py
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import os
import sys
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict, deque
from datetime import datetime
from pathlib import Path

from subcat.paths import REPO_ROOT
from subcat.sperner import strongly_sperner_report


SCRIPT = "experiments/wide-sperner/n6_risk_extension_linkage.py"
SOURCE = Path(REPO_ROOT) / "data/wide-sperner/sb_zoo_sweep_v1.json"
DEFAULT_JSON = Path(REPO_ROOT) / "data/wide-sperner/n6_risk_extension_linkage_v1.json"
DEFAULT_MD = Path(REPO_ROOT) / "results/wide-sperner/n6_risk_extension_linkage_v1.md"
BASE = os.environ.get("FD_APPLET_URL", "http://127.0.0.1:8080/api")
CID = "wsp-codex-n6-risk-ext-v1"
LABELS = "abcdefghijklmnopqrstuvwxyz"
NEW_VERTEX = 5
BASE_PRIORITY = (26185, 37694, 83877, 134102, 158550)
CONVENTIONS = (
    "wide(A) is ordered by inclusion of its indecomposable-member sets; "
    "rk(W)=|S(W)| through the applet semibrick<->minimal-wide bijection; "
    "A is retained only after the owner Kotlin FD-applet reports "
    "Representation-finite; field is the applet default. Peckness is tested "
    "by the campaign-central symmetric-rank linkage flows: for every "
    "i<6/2, |wide(A)_i| vertex-disjoint saturated cover paths must join "
    "ranks i and 6-i."
)


def atomic_write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text)
    tmp.replace(path)


def request(path: str, data: dict | list | None = None, timeout: float = 600.0):
    url = f"{BASE}{path}?client_id={CID}"
    raw = None if data is None else json.dumps(data).encode()
    req = urllib.request.Request(
        url,
        data=raw,
        headers={"Content-Type": "application/json"} if raw is not None else {},
    )
    last = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as response:
                return response.status, response.read().decode()
        except urllib.error.HTTPError as error:
            return error.code, error.read().decode(errors="replace")
        except (urllib.error.URLError, OSError) as error:
            last = error
            if attempt < 2:
                time.sleep(1.0)
    raise RuntimeError(f"request failed after 3 attempts: {path}: {last}")


def get_json(path: str):
    status, body = request(path)
    if status // 100 != 2:
        raise RuntimeError(f"GET {path} -> HTTP {status}: {body[:300]}")
    return json.loads(body)


# ---------------------------------------------------------------------------
# Presentation generator.  Allowed pairs are arrow indices (a,b) for a
# nonzero composition a then b.  At each vertex they form a partial matching.
# ---------------------------------------------------------------------------


def base_allowed(case: dict) -> frozenset[tuple[int, int]]:
    arrows = [tuple(pair) for pair in case["arrows"]]
    label_index = {LABELS[i]: i for i in range(len(arrows))}
    relations = {
        (label_index[first], label_index[second])
        for first, second in case["mono_relations"]
    }
    allowed = {
        (i, j)
        for i, (_, target) in enumerate(arrows)
        for j, (source, _) in enumerate(arrows)
        if target == source and (i, j) not in relations
    }
    return frozenset(allowed)


def degree_legal(arrows: tuple[tuple[int, int], ...], vertices: int = 6) -> bool:
    indegree = Counter(target for _, target in arrows)
    outdegree = Counter(source for source, _ in arrows)
    parallels = Counter(arrows)
    return (
        all(indegree[v] <= 2 and outdegree[v] <= 2 for v in range(vertices))
        and all(mult <= 2 for mult in parallels.values())
        and all(not (source == target and mult > 1) for (source, target), mult in parallels.items())
    )


def continuation_matchings(
    arrows: tuple[tuple[int, int], ...],
    inherited: frozenset[tuple[int, int]],
    n_base_arrows: int,
    vertices: int = 6,
):
    """All partial matchings extending ``inherited`` without changing the base.

    A newly allowed pair must contain a newly attached arrow.  Thus restriction
    along deletion of vertex 6 is exactly the original base presentation.
    """
    used_in = {incoming for incoming, _ in inherited}
    used_out = {outgoing for _, outgoing in inherited}
    per_vertex: list[list[tuple[tuple[int, int], ...]]] = []
    for vertex in range(vertices):
        incoming = [
            i for i, (_, target) in enumerate(arrows)
            if target == vertex and i not in used_in
        ]
        outgoing = [
            j for j, (source, _) in enumerate(arrows)
            if source == vertex and j not in used_out
        ]
        options: list[tuple[tuple[int, int], ...]] = []

        def rec(position: int, used: set[int], current: list[tuple[int, int]]) -> None:
            if position == len(incoming):
                options.append(tuple(current))
                return
            inc = incoming[position]
            rec(position + 1, used, current)
            for out in outgoing:
                if out in used:
                    continue
                if inc < n_base_arrows and out < n_base_arrows:
                    continue
                used.add(out)
                current.append((inc, out))
                rec(position + 1, used, current)
                current.pop()
                used.remove(out)

        rec(0, set(), [])
        per_vertex.append(options)
    for pieces in itertools.product(*per_vertex):
        extra = frozenset(pair for piece in pieces for pair in piece)
        yield inherited | extra


def is_string_fd(
    arrows: tuple[tuple[int, int], ...], allowed: frozenset[tuple[int, int]]
) -> bool:
    if not degree_legal(arrows):
        return False
    predecessor = Counter(second for _, second in allowed)
    successor = Counter(first for first, _ in allowed)
    if any(value > 1 for value in predecessor.values()):
        return False
    if any(value > 1 for value in successor.values()):
        return False
    for first, second in allowed:
        if arrows[first][1] != arrows[second][0]:
            return False

    # For a quadratic monomial presentation, nonzero paths are walks in this
    # allowed-continuation digraph.  Finite dimensionality is exactly acyclicity.
    next_arrow = [-1] * len(arrows)
    for first, second in allowed:
        next_arrow[first] = second
    color = [0] * len(arrows)
    for start in range(len(arrows)):
        if color[start]:
            continue
        trail = []
        current = start
        while current != -1 and color[current] == 0:
            color[current] = 1
            trail.append(current)
            current = next_arrow[current]
        if current != -1 and color[current] == 1:
            return False
        for arrow in trail:
            color[arrow] = 2
    return True


def canonical_presentation(
    arrows: tuple[tuple[int, int], ...], allowed: frozenset[tuple[int, int]]
) -> tuple[tuple[tuple[int, int], ...], tuple[tuple[int, int], ...]]:
    """Exact canonical form under vertex and parallel-arrow permutations."""
    best = None
    for permutation in itertools.permutations(range(6)):
        mapped = [(permutation[s], permutation[t]) for s, t in arrows]
        groups: dict[tuple[int, int], list[int]] = defaultdict(list)
        for index, endpoints in enumerate(mapped):
            groups[endpoints].append(index)
        sorted_arrows = tuple(sorted(mapped))
        target_groups: dict[tuple[int, int], list[int]] = defaultdict(list)
        for index, endpoints in enumerate(sorted_arrows):
            target_groups[endpoints].append(index)
        group_items = sorted(groups.items())
        assignments = [
            list(itertools.permutations(target_groups[endpoints]))
            for endpoints, _ in group_items
        ]
        for choices in itertools.product(*assignments):
            sigma = [0] * len(arrows)
            for (_, originals), targets in zip(group_items, choices, strict=True):
                for old, new in zip(originals, targets, strict=True):
                    sigma[old] = new
            mapped_allowed = tuple(sorted((sigma[a], sigma[b]) for a, b in allowed))
            key = (sorted_arrows, mapped_allowed)
            if best is None or key < best:
                best = key
    assert best is not None
    return best


def presentation_key(canonical) -> str:
    encoded = json.dumps(canonical, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def relation_pairs(
    arrows: tuple[tuple[int, int], ...], allowed: frozenset[tuple[int, int]]
) -> list[tuple[int, int]]:
    return [
        (first, second)
        for first, (_, target) in enumerate(arrows)
        for second, (source, _) in enumerate(arrows)
        if target == source and (first, second) not in allowed
    ]


def algebra_body(case: dict) -> dict:
    arrows = case["arrows"]
    allowed = frozenset(tuple(pair) for pair in case["allowed"])
    return {
        "quiver": {
            "vertices": [str(i + 1) for i in range(6)],
            "arrows": [
                {
                    "label": LABELS[i],
                    "from": str(source + 1),
                    "to": str(target + 1),
                }
                for i, (source, target) in enumerate(arrows)
            ],
        },
        "monoRelations": [
            [LABELS[first], LABELS[second]]
            for first, second in relation_pairs(tuple(arrows), allowed)
        ],
        "biRelations": [],
    }


def added_arrow_multisets(count: int):
    orientations = tuple(
        [(NEW_VERTEX, old) for old in range(5)]
        + [(old, NEW_VERTEX) for old in range(5)]
    )
    yield from itertools.combinations_with_replacement(orientations, count)


def load_bases() -> list[dict]:
    source = json.loads(SOURCE.read_text())
    by_index = {row["idx"]: row for row in source["cases"]}
    bases = []
    for index in BASE_PRIORITY:
        row = by_index.get(index)
        if row is None or row.get("status") != "checked" or row.get("v") != 5:
            raise RuntimeError(f"missing certified five-vertex base case {index}")
        row = dict(row)
        row["arrows"] = tuple(tuple(pair) for pair in row["arrows"])
        row["allowed_reconstructed"] = base_allowed(row)
        if not is_string_fd(row["arrows"], row["allowed_reconstructed"]):
            raise RuntimeError(f"base case {index} fails reconstructed string/FD gate")
        bases.append(row)
    return bases


def enumerate_extensions(max_added_arrows: int) -> tuple[list[dict], dict]:
    bases = load_bases()
    unique: dict[tuple, dict] = {}
    stats = {
        "raw_arrow_multisets": Counter(),
        "degree_legal_arrow_multisets": Counter(),
        "raw_continuation_presentations": Counter(),
        "string_fd_presentations": Counter(),
        "canonical_duplicates": Counter(),
        "unique_by_added_arrow_count": Counter(),
    }
    for base_position, base in enumerate(bases):
        inherited = base["allowed_reconstructed"]
        n_base = len(base["arrows"])
        for added_count in range(1, max_added_arrows + 1):
            stat_key = f"base{base['idx']}_add{added_count}"
            for added in added_arrow_multisets(added_count):
                stats["raw_arrow_multisets"][stat_key] += 1
                arrows = base["arrows"] + tuple(added)
                if not degree_legal(arrows):
                    continue
                stats["degree_legal_arrow_multisets"][stat_key] += 1
                for allowed in continuation_matchings(arrows, inherited, n_base):
                    stats["raw_continuation_presentations"][stat_key] += 1
                    if not is_string_fd(arrows, allowed):
                        continue
                    stats["string_fd_presentations"][stat_key] += 1
                    canonical = canonical_presentation(arrows, allowed)
                    provenance = {
                        "base_idx": base["idx"],
                        "base_priority": base_position,
                        "added_arrow_count": added_count,
                        "added_arrows": [list(pair) for pair in added],
                        "new_allowed_pairs": [
                            list(pair) for pair in sorted(allowed - inherited)
                        ],
                    }
                    if canonical in unique:
                        stats["canonical_duplicates"][stat_key] += 1
                        unique[canonical]["provenance"].append(provenance)
                        continue
                    unique[canonical] = {
                        "canonical_key": presentation_key(canonical),
                        "arrows": [list(pair) for pair in arrows],
                        "allowed": [list(pair) for pair in sorted(allowed)],
                        "added_arrow_count": added_count,
                        "provenance": [provenance],
                    }
    cases = list(unique.values())
    cases.sort(
        key=lambda case: (
            case["added_arrow_count"],
            min(row["base_priority"] for row in case["provenance"]),
            -max(len(row["new_allowed_pairs"]) for row in case["provenance"]),
            case["canonical_key"],
        )
    )
    for position, case in enumerate(cases):
        case["extension_id"] = position
        stats["unique_by_added_arrow_count"][str(case["added_arrow_count"])] += 1
    return cases, {
        name: dict(values) if isinstance(values, Counter) else values
        for name, values in stats.items()
    }


# ---------------------------------------------------------------------------
# Applet extraction and poset validation.
# ---------------------------------------------------------------------------


def canonical_wides(raw_wides: list[list[str]]) -> list[frozenset[str]]:
    wides = [frozenset(map(str, wide)) for wide in raw_wides]
    if len(wides) != len(set(wides)):
        raise AssertionError("duplicate wide-member sets from applet")
    return sorted(wides, key=lambda wide: tuple(sorted(wide)))


def ranks_from_semibricks(
    wides: list[frozenset[str]], semibricks: list[frozenset[str]]
) -> list[int]:
    order = sorted(range(len(wides)), key=lambda i: len(wides[i]))
    ranks: list[int | None] = [None] * len(wides)
    for semibrick in semibricks:
        index = next((i for i in order if semibrick <= wides[i]), None)
        if index is None:
            raise AssertionError(f"semibrick has no containing wide: {sorted(semibrick)}")
        if ranks[index] is not None:
            raise AssertionError("semibrick-to-minimal-wide map is not injective")
        ranks[index] = len(semibrick)
    if len(semibricks) != len(wides) or any(rank is None for rank in ranks):
        raise AssertionError("semibrick-to-wide map is not a bijection")
    return [int(rank) for rank in ranks]


def fetch_applet_once(case: dict):
    body = algebra_body(case)
    status, text = request("/algebra", body)
    if status // 100 != 2:
        return "applet-rejected", None, None, None, f"POST /algebra HTTP {status}: {text[:250]}"
    status, text = request("/rf-algebra")
    if status // 100 != 2:
        state = "not-representation-finite" if "Not representation-finite" in text else "applet-rejected"
        return state, None, None, None, f"GET /rf-algebra HTTP {status}: {text[:250]}"
    info = get_json("/algebra-info")
    class_name = str(info.get("className", ""))
    if "Representation-finite" not in class_name:
        return "not-representation-finite", class_name, None, None, None
    wides = canonical_wides(get_json("/subcat/wide"))
    semibricks = [frozenset(map(str, row)) for row in get_json("/module/sbrick")]
    ranks = ranks_from_semibricks(wides, semibricks)
    return "checked", class_name, wides, ranks, None


def fetch_applet(case: dict):
    """Strict shared-applet retry gate.

    With several campaign clients active, the applet can very occasionally
    return one stale endpoint payload.  Re-posting and requiring a fresh
    semibrick<->wide bijection rejects that payload rather than accepting it.
    Stable algebra rejections/rep-infinite verdicts are returned immediately.
    """
    errors = []
    for attempt in range(1, 5):
        try:
            result = fetch_applet_once(case)
            if result[0] != "checked":
                return result
            return result
        except (AssertionError, json.JSONDecodeError, RuntimeError) as error:
            errors.append(f"attempt {attempt}: {type(error).__name__}: {error}")
            if attempt < 4:
                time.sleep(0.25)
    raise AssertionError("owner-applet consistency gate failed: " + "; ".join(errors))


def levels_and_covers(wides: list[frozenset[str]], ranks: list[int]):
    if not ranks or min(ranks) != 0 or max(ranks) != 6:
        raise AssertionError(f"rank range is not 0..6: {min(ranks)}..{max(ranks)}")
    levels = [[v for v, rank in enumerate(ranks) if rank == i] for i in range(7)]
    whitney = [len(level) for level in levels]
    if whitney[0] != 1 or whitney[6] != 1:
        raise AssertionError(f"wide poset is not bounded: {whitney}")
    if whitney != list(reversed(whitney)):
        raise AssertionError(f"wide poset is not rank-symmetric: {whitney}")
    covers: list[tuple[int, int]] = []
    for rank in range(6):
        covers.extend(
            (lower, upper)
            for lower in levels[rank]
            for upper in levels[rank + 1]
            if wides[lower] < wides[upper]
        )
    incoming = Counter(upper for _, upper in covers)
    outgoing = Counter(lower for lower, _ in covers)
    if any(incoming[v] == 0 for rank in range(1, 7) for v in levels[rank]):
        raise AssertionError("some non-bottom wide has no rank-adjacent predecessor")
    if any(outgoing[v] == 0 for rank in range(6) for v in levels[rank]):
        raise AssertionError("some non-top wide has no rank-adjacent successor")

    # Strong grading gate: every vertex lies on a saturated chain from the
    # unique bottom and to the unique top, using the semibrick-cardinality rank.
    reached = {levels[0][0]}
    for rank in range(6):
        reached.update(
            upper for lower, upper in covers
            if ranks[lower] == rank and lower in reached
        )
    if len(reached) != len(wides):
        raise AssertionError("not every wide is reached by a full-height saturated chain")
    coreached = {levels[6][0]}
    for rank in range(5, -1, -1):
        coreached.update(
            lower for lower, upper in covers
            if ranks[lower] == rank and upper in coreached
        )
    if len(coreached) != len(wides):
        raise AssertionError("not every wide reaches the top by a saturated chain")
    return levels, whitney, sorted(covers)


class Dinic:
    def __init__(self, vertices: int):
        self.adj: list[list[list[int]]] = [[] for _ in range(vertices)]

    def add(self, source: int, target: int, capacity: int) -> list[int]:
        forward = [target, capacity, len(self.adj[target]), capacity]
        reverse = [source, 0, len(self.adj[source]), 0]
        self.adj[source].append(forward)
        self.adj[target].append(reverse)
        return forward

    def maxflow(self, source: int, target: int) -> int:
        total = 0
        while True:
            level = [-1] * len(self.adj)
            level[source] = 0
            queue = deque([source])
            while queue:
                vertex = queue.popleft()
                for neighbor, capacity, _, _ in self.adj[vertex]:
                    if capacity and level[neighbor] < 0:
                        level[neighbor] = level[vertex] + 1
                        queue.append(neighbor)
            if level[target] < 0:
                return total
            pointer = [0] * len(self.adj)

            def send(vertex: int, amount: int) -> int:
                if vertex == target:
                    return amount
                while pointer[vertex] < len(self.adj[vertex]):
                    edge = self.adj[vertex][pointer[vertex]]
                    neighbor, capacity, reverse, _ = edge
                    if capacity and level[neighbor] == level[vertex] + 1:
                        pushed = send(neighbor, min(amount, capacity))
                        if pushed:
                            edge[1] -= pushed
                            self.adj[neighbor][reverse][1] += pushed
                            return pushed
                    pointer[vertex] += 1
                return 0

            while True:
                pushed = send(source, 10**12)
                if not pushed:
                    break
                total += pushed

    def reachable(self, source: int) -> set[int]:
        seen = {source}
        queue = deque([source])
        while queue:
            vertex = queue.popleft()
            for neighbor, capacity, _, _ in self.adj[vertex]:
                if capacity and neighbor not in seen:
                    seen.add(neighbor)
                    queue.append(neighbor)
        return seen


def linkage_flow(
    wides: list[frozenset[str]],
    ranks: list[int],
    covers: list[tuple[int, int]],
    index: int,
):
    top_rank = 6 - index
    active = [v for v, rank in enumerate(ranks) if index <= rank <= top_rank]
    local = {vertex: position for position, vertex in enumerate(active)}
    source = 2 * len(active)
    sink = source + 1
    network = Dinic(sink + 1)
    split_edges = {}
    for vertex in active:
        position = local[vertex]
        split_edges[vertex] = network.add(2 * position, 2 * position + 1, 1)
    starts = [vertex for vertex in active if ranks[vertex] == index]
    targets = [vertex for vertex in active if ranks[vertex] == top_rank]
    source_edges = {}
    sink_edges = {}
    for vertex in starts:
        source_edges[vertex] = network.add(source, 2 * local[vertex], 1)
    for vertex in targets:
        sink_edges[vertex] = network.add(2 * local[vertex] + 1, sink, 1)
    cover_edges = {}
    for lower, upper in covers:
        if lower in local and upper in local:
            cover_edges[(lower, upper)] = network.add(
                2 * local[lower] + 1, 2 * local[upper], 1
            )
    flow = network.maxflow(source, sink)
    target = len(starts)
    reachable = network.reachable(source)
    cut_vertices = [
        vertex for vertex in active
        if 2 * local[vertex] in reachable and 2 * local[vertex] + 1 not in reachable
    ]

    used_next = {
        lower: upper
        for (lower, upper), edge in cover_edges.items()
        if edge[3] - edge[1] == 1
    }
    paths = []
    for start in starts:
        if source_edges[start][3] - source_edges[start][1] != 1:
            continue
        path = [start]
        current = start
        while ranks[current] < top_rank:
            if current not in used_next:
                raise AssertionError("flow decomposition lost a used cover edge")
            current = used_next[current]
            path.append(current)
        if sink_edges[current][3] - sink_edges[current][1] != 1:
            raise AssertionError("flow decomposition does not end in a used sink edge")
        paths.append(path)
    used_vertices = [vertex for path in paths for vertex in path]
    if len(used_vertices) != len(set(used_vertices)):
        raise AssertionError("linkage flow paths are not vertex-disjoint")
    if any(
        len(path) != 7 - 2 * index
        or [ranks[vertex] for vertex in path] != list(range(index, top_rank + 1))
        for path in paths
    ):
        raise AssertionError("linkage flow contains a non-saturated path")
    encoded_paths = json.dumps(paths, separators=(",", ":")).encode()
    return {
        "i": index,
        "target_rank": top_rank,
        "flow": flow,
        "target": target,
        "deficit": target - flow,
        "active_vertices": len(active),
        "active_cover_edges": len(cover_edges),
        "min_cut_capacity": flow,
        "min_cut_vertices": cut_vertices,
        "min_cut_wides": [sorted(wides[vertex]) for vertex in cut_vertices] if flow < target else [],
        "path_count": len(paths),
        "path_digest_sha256": hashlib.sha256(encoded_paths).hexdigest(),
    }


def interior_separator_capacity(
    ranks: list[int], covers: list[tuple[int, int]], index: int
) -> int:
    """Diagnostic robustness: endpoints are free; only interior vertices count."""
    top_rank = 6 - index
    active = [v for v, rank in enumerate(ranks) if index <= rank <= top_rank]
    local = {vertex: position for position, vertex in enumerate(active)}
    source = 2 * len(active)
    sink = source + 1
    network = Dinic(sink + 1)
    infinity = len(active) + 1
    for vertex in active:
        capacity = infinity if ranks[vertex] in (index, top_rank) else 1
        network.add(2 * local[vertex], 2 * local[vertex] + 1, capacity)
    for vertex in active:
        if ranks[vertex] == index:
            network.add(source, 2 * local[vertex], infinity)
        if ranks[vertex] == top_rank:
            network.add(2 * local[vertex] + 1, sink, infinity)
    for lower, upper in covers:
        if lower in local and upper in local:
            network.add(2 * local[lower] + 1, 2 * local[upper], infinity)
    value = network.maxflow(source, sink)
    return value


def poset_digest(wides: list[frozenset[str]], ranks: list[int]) -> str:
    payload = [
        {"members": sorted(wide), "rank": rank}
        for wide, rank in zip(wides, ranks, strict=True)
    ]
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def exact_failure_battery(
    wides: list[frozenset[str]], covers: list[tuple[int, int]]
) -> dict:
    # strongly_sperner_report independently invokes the P x C_k matching
    # algorithm and stores an explicit antichain family on every true failure.
    return strongly_sperner_report(
        len(wides), covers, cross_check_limit=max(6000, 7 * len(wides))
    )


def analyze_checked(case: dict, class_name: str, wides, ranks) -> dict:
    levels, whitney, covers = levels_and_covers(wides, ranks)
    linkages = []
    for index in range(3):
        row = linkage_flow(wides, ranks, covers, index)
        interior = interior_separator_capacity(ranks, covers, index)
        row["interior_separator_capacity"] = interior
        row["interior_separator_slack"] = interior - row["target"]
        linkages.append(row)
    linkage_pass = all(row["deficit"] == 0 for row in linkages)
    exact_report = None
    if not linkage_pass:
        exact_report = exact_failure_battery(wides, covers)
        for failure in exact_report["failures"]:
            failure["family_wides"] = [
                [sorted(wides[vertex]) for vertex in antichain]
                for antichain in failure["family"]
            ]
    return {
        "status": "checked",
        "className": class_name,
        "n_wides": len(wides),
        "n_covers": len(covers),
        "whitney": whitney,
        "graded_full_height": True,
        "rank_symmetric": whitney == list(reversed(whitney)),
        "rank_unimodal": all(whitney[i] <= whitney[i + 1] for i in range(3)),
        "semibrick_wide_bijection": True,
        "poset_digest_sha256": poset_digest(wides, ranks),
        "linkages": linkages,
        "all_symmetric_linkages": linkage_pass,
        "exact_dk_triggered": exact_report is not None,
        "exact_strong_sperner_report": exact_report,
        "true_strong_sperner_failure": bool(
            exact_report is not None and not exact_report["strongly_sperner"]
        ),
    }


def render_md(state: dict) -> str:
    records = state["cases"]
    status_counts = Counter(row["status"] for row in records)
    checked = [row for row in records if row["status"] == "checked"]
    failed_linkages = [row for row in checked if not row["all_symmetric_linkages"]]
    true_failures = [row for row in checked if row["true_strong_sperner_failure"]]
    if state["max_added_arrows"] == 1:
        family_description = (
            "For every listed five-vertex base, vertex 6 is attached by every legal "
            "oriented arrow. The base nonzero quadratic continuations are retained. "
            "At the old endpoint, the new arrow is either unmatched or matched to "
            "each still-free incident arrow in turn; every other composable pair is "
            "a monomial zero relation. Thus this is the complete labelled one-arrow "
            "continuation family, followed by exact six-vertex presentation "
            "deduplication. No random selection is used."
        )
    else:
        family_description = (
            "For every listed five-vertex base, vertex 6 is attached by every legal "
            "multiset of one or two oriented incident arrows (including legal "
            "parallel and opposite-direction pairs). The base nonzero quadratic "
            "continuations are retained, and every partial matching of the still-free "
            "incoming/outgoing arrows that uses a new arrow is allowed, including "
            "continuations through vertex 6. All other composable pairs are monomial "
            "zero relations. The exact allowed-continuation cycle test removes the "
            "infinite-dimensional presentations, followed by six-vertex canonical "
            "deduplication. No random selection is used."
        )
    lines = [
        "# Targeted n=6 risk-extension symmetric-linkage census",
        "",
        f"- Date: {state['date']}",
        f"- Agent: {state['agent']}",
        f"- Script: `{state['script']}`",
        f"- Command: `{state['command']}`",
        f"- Status: {'partial' if state['partial'] else 'complete'}",
        f"- Source bases: `{state['source']}` cases {state['base_priority']}",
        "",
        "## Conventions",
        "",
        state["conventions"],
        "",
        "## Closed family",
        "",
        family_description,
        "",
        f"- Maximum added arrows requested: {state['max_added_arrows']}",
        f"- Canonically distinct generated presentations: {state['scope_generated']}",
        f"- Presentations actually processed: {len(records)}",
        f"- Generator statistics: `{json.dumps(state['generator_stats'], sort_keys=True)}`",
        "",
        "## Applet certification and linkage verdict",
        "",
        "| applet/result status | count |",
        "|---|---:|",
    ]
    for name, count in sorted(status_counts.items()):
        lines.append(f"| {name} | {count} |")
    lines.extend(
        [
            "",
            f"- Applet-certified representation-finite cases: {len(checked)}",
            f"- Rank/semibrick validation passes: {sum(row['graded_full_height'] and row['rank_symmetric'] for row in checked)}/{len(checked)}",
            f"- All symmetric-linkage passes: {sum(row['all_symmetric_linkages'] for row in checked)}/{len(checked)}",
            f"- Failed-linkage candidates: {len(failed_linkages)}",
            f"- Exact d_k counterexamples: {len(true_failures)}",
            "",
        ]
    )
    if true_failures:
        lines.append("**CERTIFIED STRONG-SPERNER FAILURE(S) ARE STORED IN THE JSON.**")
        lines.append("")
    elif failed_linkages:
        lines.append("Some linkage tests failed, but the exact d_k battery did not certify a counterexample; inspect the JSON.")
        lines.append("")
    else:
        lines.append("No symmetric-rank linkage failed in the certified scope.")
        lines.append("")
    lines.extend(
        [
            "## Hardest flow diagnostics",
            "",
            "A saturated linkage has forced endpoint min-cut value equal to its "
            "target, so its ordinary numerical flow margin is always zero. The "
            "nontrivial robustness column makes endpoints free and counts only a "
            "minimum interior vertex separator; `interior slack` is that capacity "
            "minus the required linkage size.",
            "",
            "The automatic `i=0` bottom--top linkage is excluded below. Exact "
            "algebra bodies and full canonical keys are stored with the named "
            "extension records in the paired JSON.",
            "",
            "Smallest interior slack separately for each nontrivial linkage:",
            "",
            "| i | extension | exact algebra identifier | attachment data | Whitney | flow / target | interior separator | interior slack |",
            "|---:|---:|---|---|---|---|---:|---:|",
        ]
    )
    nontrivial = [
        (row, flow)
        for row in checked
        for flow in row["linkages"]
        if flow["i"] > 0
    ]
    for index in (1, 2):
        scoped = [(row, flow) for row, flow in nontrivial if flow["i"] == index]
        if not scoped:
            continue
        minimum = min(flow["interior_separator_slack"] for _, flow in scoped)
        for row, flow in scoped:
            if flow["interior_separator_slack"] != minimum:
                continue
            provenance = row["provenance"][0]
            attachment = (
                f"base {provenance['base_idx']}; add {provenance['added_arrows']}; "
                f"new allowed {provenance['new_allowed_pairs']}"
            )
            lines.append(
                f"| {index} | {row['extension_id']} | `{row['canonical_key']}` | "
                f"{attachment} | {row['whitney']} | {flow['flow']} / {flow['target']} | "
                f"{flow['interior_separator_capacity']} | {minimum} |"
            )
    lines.extend(
        [
            "",
            "Twenty smallest nontrivial interior slacks:",
            "",
            "| extension | base provenance | wides | Whitney | i | flow / target | interior separator | interior slack |",
            "|---:|---|---:|---|---:|---|---:|---:|",
        ]
    )
    hardest = []
    for row in checked:
        for flow in row["linkages"]:
            if flow["i"] > 0:  # i=0 is the automatic bounded-poset linkage
                hardest.append((flow["interior_separator_slack"], row, flow))
    for _, row, flow in sorted(hardest, key=lambda item: (item[0], item[1]["extension_id"], item[2]["i"]))[:20]:
        bases = sorted({p["base_idx"] for p in row["provenance"]})
        lines.append(
            f"| {row['extension_id']} | {bases} | {row['n_wides']} | {row['whitney']} | "
            f"{flow['i']} | {flow['flow']} / {flow['target']} | "
            f"{flow['interior_separator_capacity']} | {flow['interior_separator_slack']} |"
        )
    lines.extend(
        [
            "",
            "## Scope limitation",
            "",
            "This is a deterministic closed extension family around five selected "
            "high-risk bases. It is bounded counterexample evidence, not a proof of "
            "the campaign conjecture.",
            "",
            "## Timing",
            "",
        ]
    )
    for name, value in sorted(state["timing"].items()):
        lines.append(f"- {name}: {value}")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-added-arrows", type=int, choices=(1, 2), default=1)
    parser.add_argument("--limit", type=int, default=None, help="deterministic smoke prefix")
    parser.add_argument("--enumerate-only", action="store_true")
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--out", default=str(DEFAULT_JSON.relative_to(REPO_ROOT)))
    parser.add_argument("--result-out", default=str(DEFAULT_MD.relative_to(REPO_ROOT)))
    args = parser.parse_args()
    start = time.monotonic()
    cases, generator_stats = enumerate_extensions(args.max_added_arrows)
    print(
        f"generated {len(cases)} canonical presentations through "
        f"{args.max_added_arrows} added arrow(s)",
        flush=True,
    )
    if args.enumerate_only:
        print(json.dumps(generator_stats, indent=2, sort_keys=True))
        return 0
    full_scope = len(cases)
    if args.limit is not None:
        cases = cases[:args.limit]
    json_out = Path(REPO_ROOT) / args.out
    md_out = Path(REPO_ROOT) / args.result_out
    state = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex/n6_extensions",
        "thread": "wide-sperner",
        "script": SCRIPT,
        "command": "bash tools/uv-run python " + " ".join([SCRIPT] + sys.argv[1:]),
        "source": str(SOURCE.relative_to(REPO_ROOT)),
        "base_priority": list(BASE_PRIORITY),
        "conventions": CONVENTIONS,
        "max_added_arrows": args.max_added_arrows,
        "generator_stats": generator_stats,
        "scope_generated": full_scope,
        "partial": True,
        "cases": [],
        "timing": {},
    }
    completed = set()
    if args.resume and json_out.exists():
        old = json.loads(json_out.read_text())
        if old.get("max_added_arrows") != args.max_added_arrows:
            raise RuntimeError("resume output has a different extension family")
        state["cases"] = old.get("cases", [])
        completed = {row["canonical_key"] for row in state["cases"]}

    def flush() -> None:
        state["timing"]["elapsed_s"] = round(time.monotonic() - start, 3)
        atomic_write(json_out, json.dumps(state, indent=1))
        atomic_write(md_out, render_md(state))

    for position, case in enumerate(cases, start=1):
        if case["canonical_key"] in completed:
            continue
        case_start = time.monotonic()
        record = {
            "extension_id": case["extension_id"],
            "canonical_key": case["canonical_key"],
            "added_arrow_count": case["added_arrow_count"],
            "provenance": case["provenance"],
            "algebra_body": algebra_body(case),
        }
        try:
            status, class_name, wides, ranks, message = fetch_applet(case)
            if status == "checked":
                record.update(analyze_checked(case, class_name, wides, ranks))
            else:
                record.update(
                    {
                        "status": status,
                        "className": class_name,
                        "message": message,
                    }
                )
        except Exception as error:
            record.update(
                {
                    "status": "error",
                    "message": f"{type(error).__name__}: {error}",
                }
            )
            state["cases"].append(record)
            flush()
            raise
        record["wall_s"] = round(time.monotonic() - case_start, 4)
        state["cases"].append(record)
        flush()
        print(
            f"[{position}/{len(cases)}] ext={case['extension_id']} "
            f"status={record['status']} wides={record.get('n_wides')} "
            f"link={record.get('all_symmetric_linkages')} "
            f"elapsed={time.monotonic() - start:.1f}s",
            flush=True,
        )
        if record.get("true_strong_sperner_failure"):
            print("TRUE STRONG-SPERNER COUNTEREXAMPLE CERTIFIED; stopping.", flush=True)
            state["partial"] = True
            flush()
            return 3

    state["partial"] = args.limit is not None
    state["scope_processed"] = len(state["cases"])
    state["status_counts"] = dict(Counter(row["status"] for row in state["cases"]))
    state["timing"]["total_wall_s"] = round(time.monotonic() - start, 3)
    flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
