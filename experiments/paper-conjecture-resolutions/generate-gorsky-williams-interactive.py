#!/usr/bin/env python3
"""Generate the self-contained interactive Gorsky--Williams counterexample.

The existing exact verifier supplies the algebra and support-tau-tilting
combinatorics.  This program adds the canonical brick label to every Hasse
cover and embeds the resulting two linked graphs in one offline HTML file.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
from collections import Counter, defaultdict, deque
from pathlib import Path
from typing import Any, Callable


REPO = Path(__file__).resolve().parents[2]
DEFAULT_CERTIFICATE = (
    REPO / "data/paper-conjecture-resolutions/gorsky-williams-counterexample.json"
)
DEFAULT_OUTPUT = (
    REPO
    / "paper/maximal-green-orders-counterexample/interactive-counterexample.html"
)
VERIFIER = (
    REPO
    / "experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample.py"
)
TEMPLATE_PATH = (
    REPO
    / "experiments/paper-conjecture-resolutions/gorsky-williams-interactive-template.html"
)

H_RECORDS = [
    {"modules": [2, 3, 7, 13], "shifted_projectives": []},
    {"modules": [2, 7, 10, 13], "shifted_projectives": []},
    {"modules": [7, 10, 13, 16], "shifted_projectives": []},
    {"modules": [7, 10, 12, 16], "shifted_projectives": []},
    {"modules": [8, 10, 12, 16], "shifted_projectives": []},
    {"modules": [4, 8, 10, 12], "shifted_projectives": []},
    {"modules": [4, 8, 10, 15], "shifted_projectives": []},
    {"modules": [4, 6, 8, 15], "shifted_projectives": []},
    {"modules": [4, 6, 8], "shifted_projectives": [2]},
    {"modules": [0, 4, 6], "shifted_projectives": [2]},
    {"modules": [0, 4], "shifted_projectives": [2, 3]},
    {"modules": [0], "shifted_projectives": [1, 2, 3]},
    {"modules": [], "shifted_projectives": [0, 1, 2, 3]},
]


def load_verifier():
    spec = importlib.util.spec_from_file_location("gw_verifier", VERIFIER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load verifier from {VERIFIER}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def compact_pair(state: dict[str, Any]) -> str:
    modules = ",".join(str(index) for index in sorted(state["modules"])) or "-"
    shifted = ",".join(str(index) for index in sorted(state["shifted"])) or "-"
    return f"({modules} | {shifted})"


def dag_layout(
    node_ids: list[int],
    edges: list[tuple[int, int]],
    sort_key: Callable[[int], Any],
    *,
    x_gap: int,
    y_gap: int,
    margin_x: int = 100,
    margin_y: int = 80,
) -> dict[str, Any]:
    """Give a deterministic layered layout with a few barycentric sweeps."""
    predecessors: dict[int, list[int]] = {node: [] for node in node_ids}
    successors: dict[int, list[int]] = {node: [] for node in node_ids}
    indegree = {node: 0 for node in node_ids}
    for source, target in edges:
        successors[source].append(target)
        predecessors[target].append(source)
        indegree[target] += 1

    queue = deque(sorted((node for node in node_ids if indegree[node] == 0), key=sort_key))
    topological = []
    while queue:
        source = queue.popleft()
        topological.append(source)
        for target in sorted(successors[source], key=sort_key):
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    require(len(topological) == len(node_ids), "interactive graph is not acyclic")

    layer = {node: 0 for node in node_ids}
    for source in topological:
        for target in successors[source]:
            layer[target] = max(layer[target], layer[source] + 1)
    groups: dict[int, list[int]] = defaultdict(list)
    for node in node_ids:
        groups[layer[node]].append(node)
    for nodes in groups.values():
        nodes.sort(key=sort_key)

    def positions_in_layers() -> dict[int, int]:
        return {
            node: position
            for layer_nodes in groups.values()
            for position, node in enumerate(layer_nodes)
        }

    for _ in range(6):
        order = positions_in_layers()
        for level in range(1, max(groups) + 1):
            groups[level].sort(
                key=lambda node: (
                    sum(order[parent] for parent in predecessors[node])
                    / max(1, len(predecessors[node])),
                    sort_key(node),
                )
            )
        order = positions_in_layers()
        for level in range(max(groups) - 1, -1, -1):
            groups[level].sort(
                key=lambda node: (
                    sum(order[child] for child in successors[node])
                    / max(1, len(successors[node])),
                    sort_key(node),
                )
            )

    largest_layer = max(len(nodes) for nodes in groups.values())
    width = max(1100, 2 * margin_x + max(0, largest_layer - 1) * x_gap)
    height = 2 * margin_y + max(groups) * y_gap
    coordinates = {}
    for level, nodes in groups.items():
        span = max(0, len(nodes) - 1) * x_gap
        start = (width - span) / 2
        for position, node in enumerate(nodes):
            coordinates[str(node)] = {
                "x": round(start + position * x_gap, 2),
                "y": margin_y + level * y_gap,
                "layer": level,
            }
    return {"width": width, "height": height, "positions": coordinates}


def build_data(certificate_path: Path) -> dict[str, Any]:
    gw = load_verifier()
    certificate = json.loads(certificate_path.read_text(encoding="utf-8"))
    field_record = next(
        record for record in certificate["fields"] if record["name"] == "Q"
    )
    algebra = gw.build_algebra(
        gw.field_from_record(field_record), certificate["presentation"]
    )
    modules = gw.explicit_module_catalog(algebra, certificate["module_catalog"])
    require(len(modules) == 19, "module catalog is not the certified catalog")
    require(
        [gw.module_signature(module) for module in modules]
        == certificate["expected"]["module_signatures"],
        "module signatures differ from the certificate",
    )

    projectives, projective_indices, states = gw.enumerate_support_tau_tilting(
        algebra, modules
    )
    memberships = gw.fac_memberships(projectives, states, modules)
    hasse_edges = sorted(gw.hasse_edges(memberships))
    top = next(index for index, members in enumerate(memberships) if len(members) == 19)
    bottom = next(index for index, members in enumerate(memberships) if not members)
    chains = gw.all_maximal_chains(top, bottom, set(hasse_edges))
    faces = gw.rank_two_faces(states, set(hasse_edges))
    (
        chain_classes,
        summand_sets,
        squares,
        oriented,
        unoriented,
        deformation_edges,
    ) = gw.quotient_maximal_green_sequences(states, chains, faces)
    deformation_edges = sorted(deformation_edges)

    expected = certificate["expected"]
    require(len(states) == expected["support_tau_tilting_states"], "state count")
    require(len(hasse_edges) == expected["hasse_edges"], "Hasse-edge count")
    require(len(chains) == expected["maximal_green_sequences"], "MGS count")
    require(len(faces) == expected["rank_two_polygons"], "polygon count")
    require(len(squares) == expected["square_polygons"], "square count")
    require(len(oriented) == expected["oriented_polygons"], "oriented count")
    require(len(unoriented) == expected["unoriented_polygons"], "unoriented count")
    require(len(summand_sets) == expected["equivalence_classes"], "class count")
    require(
        len(deformation_edges) == expected["elementary_deformation_edges"],
        "deformation-edge count",
    )
    require(all(source != target for source, target in deformation_edges), "class loop")

    hom_dimensions = [
        [gw.hom_dimension(source, target) for target in modules] for source in modules
    ]
    brick_indices = {
        index for index in range(len(modules)) if hom_dimensions[index][index] == 1
    }
    edge_labels = {}
    for source, target in hasse_edges:
        candidates = [
            index
            for index in sorted(memberships[source] - memberships[target])
            if index in brick_indices
            and all(
                hom_dimensions[lower_index][index] == 0
                for lower_index in memberships[target]
            )
        ]
        require(
            len(candidates) == 1,
            f"cover {source}->{target} does not have one canonical brick label",
        )
        edge_labels[(source, target)] = candidates[0]

    source_chain = tuple(
        gw.state_from_record(record, states) for record in certificate["source_chain"]
    )
    target_chain = tuple(
        gw.state_from_record(record, states) for record in certificate["target_chain"]
    )
    h_chain = tuple(gw.state_from_record(record, states) for record in H_RECORDS)
    require(source_chain in chains and target_chain in chains and h_chain in chains, "witness")

    length_four_classes = {
        class_id
        for chain, class_id in zip(chains, chain_classes, strict=True)
        if len(chain) == 5
    }
    require(len(length_four_classes) == 1, "canonical length-four class")
    gmax_class = next(iter(length_four_classes))

    representatives: dict[int, tuple[int, ...]] = {}
    class_chain_counts = Counter(chain_classes)
    class_lengths: dict[int, set[int]] = defaultdict(set)
    for chain, class_id in zip(chains, chain_classes, strict=True):
        representatives.setdefault(class_id, chain)
        class_lengths[class_id].add(len(chain) - 1)
    require(
        all(len(lengths) == 1 for lengths in class_lengths.values()),
        "square class changes chain length",
    )
    gmax_chain = representatives[gmax_class]

    source_class = chain_classes[chains.index(source_chain)]
    target_class = chain_classes[chains.index(target_chain)]
    h_class = chain_classes[chains.index(h_chain)]
    reachable_from_source = gw.reachable_from(source_class, set(deformation_edges))
    reaching_gmax = {
        class_id
        for class_id in representatives
        if gmax_class in gw.reachable_from(class_id, set(deformation_edges))
    }
    missing_gmax = set(representatives) - reaching_gmax
    require(len(reachable_from_source) == 9, "source reachability")
    require(target_class not in reachable_from_source, "target is reachable")
    require(missing_gmax == {h_class}, "H is not the unique missing class")

    module_data = []
    for index, record in enumerate(certificate["module_catalog"]):
        signature = expected["module_signatures"][index]
        module_data.append(
            {
                "id": index,
                "label": f"M{index}",
                "dimension": signature["dimension"],
                "top": signature["top"],
                "socle": signature["socle"],
                "maps": record["maps"],
                "brick": index in brick_indices,
                "projective_vertex": (
                    projective_indices.index(index) if index in projective_indices else None
                ),
            }
        )

    state_data = []
    for index, state in enumerate(states):
        state_data.append(
            {
                "id": index,
                "modules": sorted(state["modules"]),
                "shifted": sorted(state["shifted"]),
                "pair": compact_pair(state),
                "fac": sorted(memberships[index]),
                "fac_size": len(memberships[index]),
                "top": index == top,
                "bottom": index == bottom,
            }
        )

    hasse_edge_data = [
        {
            "id": index,
            "source": source,
            "target": target,
            "brick": edge_labels[(source, target)],
        }
        for index, (source, target) in enumerate(hasse_edges)
    ]

    class_data = []
    for class_id in sorted(representatives):
        representative = representatives[class_id]
        special = []
        if class_id == source_class:
            special.append("G")
        if class_id == target_class:
            special.append("Gprime")
        if class_id == h_class:
            special.append("H")
        if class_id == gmax_class:
            special.append("Gmax")
        class_data.append(
            {
                "id": class_id,
                "length": next(iter(class_lengths[class_id])),
                "chain_count": class_chain_counts[class_id],
                "representative": list(representative),
                "summands": sorted(summand_sets[class_id] or []),
                "special": special,
                "reachable_from_G": class_id in reachable_from_source,
                "reaches_Gmax": class_id in reaching_gmax,
            }
        )

    deformation_edge_data = [
        {
            "id": index,
            "source": source,
            "target": target,
            "length_drop": next(iter(class_lengths[source]))
            - next(iter(class_lengths[target])),
        }
        for index, (source, target) in enumerate(deformation_edges)
    ]
    require(
        all(edge["length_drop"] > 0 for edge in deformation_edge_data),
        "an increasing deformation did not shorten its representative",
    )

    hasse_layout = dag_layout(
        list(range(len(states))),
        hasse_edges,
        lambda node: (tuple(sorted(memberships[node])), compact_pair(states[node])),
        x_gap=170,
        y_gap=100,
    )
    deformation_layout = dag_layout(
        list(range(len(representatives))),
        deformation_edges,
        lambda node: (next(iter(class_lengths[node])), node),
        x_gap=135,
        y_gap=100,
    )

    return {
        "schema": "gorsky-williams-interactive-v1",
        "algebra": {
            "field": "Q",
            "module_side": certificate["module_side"],
            "path_multiplication": certificate["path_multiplication"],
            "vertices": certificate["presentation"]["vertices"],
            "arrows": certificate["presentation"]["arrows"],
            "relations": certificate["presentation"]["monomial_relations"],
            "dimension": expected["algebra_dimension"],
        },
        "counts": {
            "modules": len(modules),
            "bricks": len(brick_indices),
            "states": len(states),
            "hasse_edges": len(hasse_edges),
            "maximal_green_sequences": len(chains),
            "polygons": len(faces),
            "squares": len(squares),
            "oriented_polygons": len(oriented),
            "unoriented_polygons": len(unoriented),
            "classes": len(representatives),
            "deformation_edges": len(deformation_edges),
        },
        "modules": module_data,
        "states": state_data,
        "hasse_edges": hasse_edge_data,
        "classes": class_data,
        "deformation_edges": deformation_edge_data,
        "paths": {
            "G": list(source_chain),
            "Gprime": list(target_chain),
            "H": list(h_chain),
            "Gmax": list(gmax_chain),
        },
        "special_classes": {
            "G": source_class,
            "Gprime": target_class,
            "H": h_class,
            "Gmax": gmax_class,
        },
        "reachability": {
            "from_G": sorted(reachable_from_source),
            "to_Gmax": sorted(reaching_gmax),
            "missing_Gmax": sorted(missing_gmax),
        },
        "layouts": {"hasse": hasse_layout, "deformation": deformation_layout},
    }


LEGACY_HTML_TEMPLATE = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Interactive Gorsky–Williams counterexample</title>
<style>
:root {
  color-scheme: light;
  --ink: #18212f;
  --muted: #5f6b7a;
  --paper: #f7f4ed;
  --panel: #fffdf8;
  --line: #b5bdc9;
  --blue: #2563eb;
  --orange: #ea580c;
  --purple: #9333ea;
  --green: #15803d;
  --red: #b91c1c;
  --gold: #b7791f;
  --shadow: 0 12px 32px rgba(31, 41, 55, .10);
}
* { box-sizing: border-box; }
body {
  margin: 0;
  background: var(--paper);
  color: var(--ink);
  font: 15px/1.45 Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont,
    "Segoe UI", sans-serif;
}
header {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 340px;
  gap: 24px;
  padding: 26px 30px 22px;
  color: white;
  background: linear-gradient(125deg, #172033 0%, #27395f 58%, #315b72 100%);
}
h1 { margin: 0 0 8px; font: 700 30px/1.15 Georgia, serif; }
header p { margin: 0; max-width: 920px; color: #dce7f4; }
.algebra-card {
  align-self: center;
  display: flex;
  gap: 15px;
  align-items: center;
  padding: 12px 14px;
  border: 1px solid rgba(255,255,255,.2);
  border-radius: 12px;
  background: rgba(255,255,255,.08);
}
.algebra-card svg { width: 145px; height: 92px; flex: none; }
.algebra-card strong { display: block; margin-bottom: 4px; font: 600 18px Georgia, serif; }
.algebra-card small { color: #dce7f4; }
.summary {
  display: grid;
  grid-template-columns: repeat(6, minmax(110px, 1fr));
  gap: 10px;
  padding: 14px 22px;
  border-bottom: 1px solid #d7d3ca;
  background: #ede8de;
}
.stat { padding: 8px 10px; border-radius: 9px; background: rgba(255,255,255,.66); }
.stat b { display: block; font-size: 18px; }
.stat span { color: var(--muted); font-size: 12px; }
.workspace {
  display: grid;
  grid-template-columns: 315px minmax(0, 1fr);
  min-height: 720px;
}
aside {
  padding: 18px;
  border-right: 1px solid #d7d3ca;
  background: var(--panel);
  overflow: auto;
}
aside h2 { margin: 0 0 10px; font: 700 19px Georgia, serif; }
aside h3 { margin: 18px 0 6px; font-size: 14px; }
aside p { margin: 6px 0; }
.detail-list { margin: 6px 0 0; padding-left: 19px; }
.detail-list li { margin: 4px 0; }
.code {
  padding: 8px;
  border-radius: 7px;
  background: #f0ede6;
  font: 12px/1.45 ui-monospace, SFMono-Regular, Menlo, monospace;
  overflow-wrap: anywhere;
}
.canvas-column { min-width: 0; display: flex; flex-direction: column; }
.toolbar {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px 12px;
  padding: 11px 14px;
  border-bottom: 1px solid #d7d3ca;
  background: #fffdf8;
}
button, select, input[type="search"] {
  min-height: 34px;
  border: 1px solid #b8bec8;
  border-radius: 7px;
  background: white;
  color: var(--ink);
  font: inherit;
}
button { padding: 6px 11px; cursor: pointer; }
button:hover { background: #f2f5f8; }
button.active { border-color: #274e85; background: #274e85; color: white; }
select { padding: 5px 28px 5px 8px; }
input[type="search"] { width: 185px; padding: 5px 9px; }
.toolbar label { color: #424b59; font-size: 13px; white-space: nowrap; }
.toolbar .spacer { flex: 1; }
.graph-wrap {
  position: relative;
  flex: 1;
  min-height: 650px;
  background-color: #fbfaf6;
  background-image: radial-gradient(#d9d5cb 0.7px, transparent 0.7px);
  background-size: 18px 18px;
  overflow: hidden;
}
#graph { display: block; width: 100%; height: 100%; min-height: 650px; touch-action: none; }
.edge { stroke: #98a3b3; stroke-width: 1.5; fill: none; }
.edge.reach { stroke: #5d7ea8; stroke-width: 2.3; }
.edge.path { stroke-width: 5; }
.edge-hit { stroke: transparent; stroke-width: 14; fill: none; cursor: pointer; }
.edge-label text { font-size: 12px; font-weight: 700; fill: #334155; text-anchor: middle; }
.edge-label rect { fill: #fbfaf6; stroke: #d4d8df; rx: 4; }
.node { cursor: grab; }
.node:active { cursor: grabbing; }
.node rect { fill: #fff; stroke: #667386; stroke-width: 1.5; rx: 9; filter: drop-shadow(0 2px 2px rgba(20,30,45,.10)); }
.node text { pointer-events: none; text-anchor: middle; fill: #172033; }
.node .main-label { font-size: 12px; font-weight: 650; }
.node .sub-label { font-size: 10px; fill: #596577; }
.node.path rect { stroke-width: 4; }
.node.reach rect { fill: #eaf2ff; stroke: #4d78ad; }
.node.search-hit rect { fill: #fff3bf; stroke: #a16207; stroke-width: 4; }
.node.selected rect { stroke: #111827; stroke-width: 4; }
.node.special-G rect { stroke: var(--blue); stroke-width: 4; }
.node.special-Gprime rect { stroke: var(--orange); stroke-width: 4; }
.node.special-H rect { stroke: var(--purple); stroke-width: 4; }
.node.special-Gmax rect { stroke: var(--green); stroke-width: 4; }
.tooltip {
  position: absolute;
  z-index: 5;
  max-width: 310px;
  padding: 8px 10px;
  border: 1px solid #707b8b;
  border-radius: 7px;
  background: rgba(255,255,255,.97);
  box-shadow: var(--shadow);
  pointer-events: none;
  font-size: 12px;
  opacity: 0;
}
.legend { display: flex; flex-wrap: wrap; gap: 10px 16px; padding: 8px 14px; border-top: 1px solid #ddd7ce; background: #fffdf8; font-size: 12px; }
.swatch { display: inline-block; width: 12px; height: 12px; margin-right: 5px; vertical-align: -2px; border-radius: 3px; }
.explanation { padding: 24px 30px 34px; background: #fff; border-top: 1px solid #d7d3ca; }
.explanation h2 { margin: 0 0 10px; font: 700 22px Georgia, serif; }
.explanation-grid { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 24px; }
.explanation h3 { margin: 10px 0 5px; font-size: 15px; }
.explanation p { margin: 5px 0; color: #394454; }
.tiny { color: var(--muted); font-size: 12px; }
.action { margin-top: 10px; border-color: #7c3aed; color: #5b21b6; }
@media (max-width: 980px) {
  header { grid-template-columns: 1fr; }
  .summary { grid-template-columns: repeat(3, 1fr); }
  .workspace { grid-template-columns: 1fr; }
  aside { border-right: 0; border-bottom: 1px solid #d7d3ca; max-height: 360px; }
  .explanation-grid { grid-template-columns: 1fr; }
}
</style>
</head>
<body>
<header>
  <div>
    <h1>Three orders on maximal green sequences need not coincide</h1>
    <p>An interactive, exact presentation of the Gorsky–Williams counterexample. Explore the complete support-τ-tilting Hasse quiver and the directed graph of square-equivalence classes under increasing polygonal deformation.</p>
  </div>
  <div class="algebra-card">
    <svg viewBox="0 0 160 95" aria-label="Quiver of the algebra">
      <defs><marker id="quiverArrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#e6eef8"/></marker></defs>
      <g stroke="#e6eef8" stroke-width="1.8" fill="none" marker-end="url(#quiverArrow)">
        <path d="M30 47 L74 18"/><path d="M31 47 L122 47"/><path d="M30 48 L74 78"/><path d="M87 18 L122 42"/>
      </g>
      <g fill="#172033" stroke="#fff" stroke-width="1.5">
        <circle cx="24" cy="48" r="11"/><circle cx="82" cy="14" r="11"/><circle cx="132" cy="48" r="11"/><circle cx="82" cy="82" r="11"/>
      </g>
      <g fill="#fff" font-size="12" text-anchor="middle" dominant-baseline="middle"><text x="24" y="48">0</text><text x="82" y="14">1</text><text x="132" y="48">2</text><text x="82" y="82">3</text></g>
      <g fill="#fff" font-size="10"><text x="49" y="24">a</text><text x="72" y="43">b</text><text x="50" y="76">c</text><text x="105" y="24">d</text></g>
    </svg>
    <div><strong>Λ = KQ/(ad)</strong><small>dim Λ = 8 · rad²Λ = 0<br>right modules · paths multiply left-to-right</small></div>
  </div>
</header>

<section class="summary" id="summary"></section>

<main class="workspace">
  <aside id="details">
    <h2>How to explore</h2>
    <p>Drag any vertex. Drag the background to pan and use the mouse wheel to zoom. Click a vertex or arrow for exact data.</p>
    <p>Use the path selector to display the witnesses inside the Hasse quiver. In the deformation graph, select a class and send its representative back to the Hasse view.</p>
    <p class="tiny">All graph data are embedded in this file; no network connection is used.</p>
  </aside>

  <section class="canvas-column">
    <div class="toolbar">
      <button id="hasseTab" class="active">Hasse quiver</button>
      <button id="deformationTab">Deformation graph</button>
      <label id="pathControl">Path
        <select id="pathSelect">
          <option value="none">None</option>
          <option value="G">G (length 11)</option>
          <option value="Gprime">G′ (length 5)</option>
          <option value="H">H (length 12)</option>
          <option value="Gmax">Gmax (length 4)</option>
          <option value="custom" hidden>Selected representative</option>
        </select>
      </label>
      <label id="reachControl" hidden>Highlight
        <select id="reachSelect">
          <option value="none">None</option>
          <option value="fromG">Reachable from [G] (9)</option>
          <option value="toGmax">Reaching [Gmax] (69)</option>
          <option value="missing">Missing [Gmax] (1)</option>
        </select>
      </label>
      <label><input id="edgeLabels" type="checkbox" checked> <span id="edgeLabelCaption">brick labels</span></label>
      <input id="search" type="search" placeholder="Find M12, state, class…">
      <span class="spacer"></span>
      <button id="resetLayout">Reset layout</button>
      <button id="fitGraph">Fit</button>
    </div>
    <div class="graph-wrap" id="graphWrap">
      <svg id="graph" role="img" aria-label="Interactive graph"></svg>
      <div class="tooltip" id="tooltip"></div>
    </div>
    <div class="legend">
      <span><i class="swatch" style="background:#2563eb"></i>G / [G]</span>
      <span><i class="swatch" style="background:#ea580c"></i>G′ / [G′]</span>
      <span><i class="swatch" style="background:#9333ea"></i>H / [H]</span>
      <span><i class="swatch" style="background:#15803d"></i>Gmax / [Gmax]</span>
      <span id="viewDescription">Arrows point from larger to smaller torsion classes.</span>
    </div>
  </section>
</main>

<section class="explanation">
  <h2>What the two views certify</h2>
  <div class="explanation-grid">
    <div>
      <h3>Complete Hasse quiver</h3>
      <p>The 64 vertices are all basic support-τ-tilting pairs. The 128 arrows are all covers under inclusion of the corresponding torsion classes. For a cover U ⊂ T, its label is the unique brick B in T ∩ U<sup>⊥</sup>; the exact Hom calculation gives one label on every arrow.</p>
    </div>
    <div>
      <h3>Summand versus deformation</h3>
      <p>The displayed paths G and G′ satisfy S<sub>τ</sub>(G) ⊃ S<sub>τ</sub>(G′). Nevertheless, only nine of the 70 square-equivalence classes are reachable from [G] by increasing elementary polygonal deformations, and [G′] is not among them.</p>
    </div>
    <div>
      <h3>HN versus deformation</h3>
      <p>The canonical length-four class [Gmax] is the unique Harder–Narasimhan maximum for this acyclic quiver. Exactly 69 classes reach it in the deformation graph. The explicit length-12 class [H] is the unique exception.</p>
    </div>
  </div>
  <p class="tiny">Exact source: the rational instance of the certified integral module catalog, computed with the qpa-rust 0.1.0 Python binding to the source-faithful Rust QPA port. The underlying verifier also records identical decisive combinatorics over GF(q) for q ∈ {2,3,4,5,7,8,9,11,101,1009}. This HTML is an explanatory view; the Python and GAP/QPA verifiers remain the computational certificates.</p>
</section>

<script>
const DATA = __DATA__;
const NS = "http://www.w3.org/2000/svg";
const svg = document.getElementById("graph");
const details = document.getElementById("details");
const tooltip = document.getElementById("tooltip");
const graphWrap = document.getElementById("graphWrap");
const hasseTab = document.getElementById("hasseTab");
const deformationTab = document.getElementById("deformationTab");
const pathSelect = document.getElementById("pathSelect");
const reachSelect = document.getElementById("reachSelect");
const edgeLabelsToggle = document.getElementById("edgeLabels");
const searchBox = document.getElementById("search");
const COLORS = {G:"#2563eb", Gprime:"#ea580c", H:"#9333ea", Gmax:"#15803d", custom:"#7c3aed"};

let mode = "hasse";
let positions = {};
let initialPositions = {};
let transform = {x:0, y:0, k:1};
let viewport = null;
let currentNodes = [];
let currentEdges = [];
let nodeElements = new Map();
let edgeElements = new Map();
let selectedNode = null;
let selectedEdge = null;
let customChain = null;
let customChainName = "Selected representative";
let draggingNode = null;
let panning = null;

const moduleById = new Map(DATA.modules.map(module => [module.id, module]));
const stateById = new Map(DATA.states.map(state => [state.id, state]));
const classById = new Map(DATA.classes.map(item => [item.id, item]));

function escapeHtml(value) {
  return String(value).replace(/[&<>'"]/g, character => ({"&":"&amp;", "<":"&lt;", ">":"&gt;", "'":"&#39;", '"':"&quot;"})[character]);
}
function vector(values) { return `(${values.join(",")})`; }
function moduleList(indices) { return indices.length ? indices.map(index => `M${index}`).join(", ") : "–"; }
function shiftedList(indices) { return indices.length ? indices.map(index => `P${index}[1]`).join(", ") : "–"; }
function edgeKey(source, target) { return `${source}>${target}`; }
function chainEdgeSet(chain) {
  const result = new Set();
  if (!chain) return result;
  for (let index = 0; index + 1 < chain.length; index += 1) result.add(edgeKey(chain[index], chain[index + 1]));
  return result;
}
function svgElement(name, attributes={}) {
  const element = document.createElementNS(NS, name);
  for (const [key, value] of Object.entries(attributes)) element.setAttribute(key, value);
  return element;
}

function buildSummary() {
  const items = [
    [DATA.counts.modules, "indecomposable modules"],
    [DATA.counts.states, "support-τ-tilting pairs"],
    [DATA.counts.hasse_edges, "Hasse arrows"],
    [DATA.counts.maximal_green_sequences, "maximal green sequences"],
    [DATA.counts.classes, "square classes"],
    [DATA.counts.deformation_edges, "deformation arrows"]
  ];
  document.getElementById("summary").innerHTML = items.map(([number, label]) => `<div class="stat"><b>${number}</b><span>${label}</span></div>`).join("");
}

function currentChain() {
  const selection = pathSelect.value;
  if (selection === "custom") return customChain;
  return DATA.paths[selection] || null;
}
function currentPathColor() { return COLORS[pathSelect.value] || COLORS.custom; }

function configureMode() {
  const hasse = mode === "hasse";
  hasseTab.classList.toggle("active", hasse);
  deformationTab.classList.toggle("active", !hasse);
  document.getElementById("pathControl").hidden = !hasse;
  document.getElementById("reachControl").hidden = hasse;
  document.getElementById("edgeLabelCaption").textContent = hasse ? "brick labels" : "length drops";
  document.getElementById("viewDescription").textContent = hasse
    ? "Arrows point from larger to smaller torsion classes."
    : "Arrows are increasing elementary polygonal deformations (long side → short side).";
  searchBox.placeholder = hasse ? "Find M12 or state…" : "Find C69, H, length…";
}

function graphData() {
  if (mode === "hasse") return {
    nodes: DATA.states,
    edges: DATA.hasse_edges,
    layout: DATA.layouts.hasse,
    nodeWidth: 142,
    nodeHeight: 44
  };
  return {
    nodes: DATA.classes,
    edges: DATA.deformation_edges,
    layout: DATA.layouts.deformation,
    nodeWidth: 106,
    nodeHeight: 42
  };
}

function setTransform() {
  if (viewport) viewport.setAttribute("transform", `translate(${transform.x} ${transform.y}) scale(${transform.k})`);
}

function fitGraph() {
  transform = {x:0, y:0, k:1};
  setTransform();
}

function renderGraph() {
  configureMode();
  const graph = graphData();
  currentNodes = graph.nodes;
  currentEdges = graph.edges;
  positions = JSON.parse(JSON.stringify(graph.layout.positions));
  initialPositions = JSON.parse(JSON.stringify(graph.layout.positions));
  selectedNode = null;
  selectedEdge = null;
  nodeElements = new Map();
  edgeElements = new Map();
  svg.replaceChildren();
  svg.setAttribute("viewBox", `0 0 ${graph.layout.width} ${graph.layout.height}`);

  const defs = svgElement("defs");
  const marker = svgElement("marker", {id:"graphArrow", viewBox:"0 0 10 10", refX:"9", refY:"5", markerWidth:"7", markerHeight:"7", orient:"auto-start-reverse"});
  marker.appendChild(svgElement("path", {d:"M 0 0 L 10 5 L 0 10 z", fill:"#7d8999"}));
  defs.appendChild(marker);
  svg.appendChild(defs);
  viewport = svgElement("g", {id:"viewport"});
  const edgeLayer = svgElement("g");
  const labelLayer = svgElement("g");
  const nodeLayer = svgElement("g");
  viewport.append(edgeLayer, labelLayer, nodeLayer);
  svg.appendChild(viewport);

  for (const edge of currentEdges) {
    const group = svgElement("g");
    const line = svgElement("line", {class:"edge", "marker-end":"url(#graphArrow)"});
    const hit = svgElement("line", {class:"edge-hit"});
    group.append(line, hit);
    edgeLayer.appendChild(group);
    hit.addEventListener("click", event => { event.stopPropagation(); showEdgeDetails(edge); });
    hit.addEventListener("pointerenter", event => showEdgeTooltip(event, edge));
    hit.addEventListener("pointerleave", hideTooltip);
    const label = svgElement("g", {class:"edge-label"});
    const labelRect = svgElement("rect", {x:-19, y:-10, width:38, height:19});
    const labelText = svgElement("text", {y:4});
    labelText.textContent = mode === "hasse" ? `M${edge.brick}` : `−${edge.length_drop}`;
    label.append(labelRect, labelText);
    labelLayer.appendChild(label);
    edgeElements.set(edge.id, {group, line, hit, label, edge});
  }

  for (const node of currentNodes) {
    const group = svgElement("g", {class:"node", tabindex:"0"});
    const rect = svgElement("rect", {x:-graph.nodeWidth/2, y:-graph.nodeHeight/2, width:graph.nodeWidth, height:graph.nodeHeight});
    const text = svgElement("text");
    if (mode === "hasse") {
      const first = svgElement("tspan", {class:"main-label", x:0, y:-3});
      first.textContent = `M: ${node.modules.join(",") || "–"}`;
      const second = svgElement("tspan", {class:"sub-label", x:0, y:13});
      second.textContent = `P[1]: ${node.shifted.join(",") || "–"} · Fac ${node.fac_size}`;
      text.append(first, second);
    } else {
      const first = svgElement("tspan", {class:"main-label", x:0, y:-3});
      first.textContent = `[C${node.id}]${specialShort(node)}`;
      const second = svgElement("tspan", {class:"sub-label", x:0, y:13});
      second.textContent = `ℓ=${node.length} · ${node.chain_count} chain${node.chain_count === 1 ? "" : "s"}`;
      text.append(first, second);
      for (const special of node.special) group.classList.add(`special-${special}`);
    }
    group.append(rect, text);
    nodeLayer.appendChild(group);
    group.addEventListener("pointerdown", event => beginNodeDrag(event, node.id));
    group.addEventListener("click", event => { event.stopPropagation(); showNodeDetails(node); });
    group.addEventListener("pointerenter", event => showNodeTooltip(event, node));
    group.addEventListener("pointerleave", hideTooltip);
    group.addEventListener("keydown", event => { if (event.key === "Enter" || event.key === " ") showNodeDetails(node); });
    nodeElements.set(node.id, group);
  }
  fitGraph();
  updateAllGeometry();
  updateHighlights();
}

function specialShort(node) {
  if (!node.special || !node.special.length) return "";
  return ` · ${node.special.map(value => ({G:"G", Gprime:"G′", H:"H", Gmax:"Gmax"})[value]).join("/")}`;
}

function boundaryPoint(from, to, width, height) {
  const dx = to.x - from.x;
  const dy = to.y - from.y;
  if (Math.abs(dx) < 1e-9 && Math.abs(dy) < 1e-9) return {x:from.x, y:from.y};
  const scale = 1 / Math.max(Math.abs(dx)/(width/2), Math.abs(dy)/(height/2));
  return {x:from.x + dx*scale, y:from.y + dy*scale};
}

function updateAllGeometry() {
  const graph = graphData();
  for (const node of currentNodes) {
    const position = positions[String(node.id)];
    nodeElements.get(node.id).setAttribute("transform", `translate(${position.x} ${position.y})`);
  }
  for (const edge of currentEdges) {
    const source = positions[String(edge.source)];
    const target = positions[String(edge.target)];
    const start = boundaryPoint(source, target, graph.nodeWidth, graph.nodeHeight);
    const end = boundaryPoint(target, source, graph.nodeWidth, graph.nodeHeight);
    const elements = edgeElements.get(edge.id);
    for (const line of [elements.line, elements.hit]) {
      line.setAttribute("x1", start.x); line.setAttribute("y1", start.y);
      line.setAttribute("x2", end.x); line.setAttribute("y2", end.y);
    }
    elements.label.setAttribute("transform", `translate(${(start.x+end.x)/2} ${(start.y+end.y)/2})`);
  }
  updateLabelVisibility();
}

function updateLabelVisibility() {
  for (const elements of edgeElements.values()) elements.label.style.display = edgeLabelsToggle.checked ? "" : "none";
}

function updateHighlights() {
  const query = searchBox.value.trim().toLowerCase();
  const chain = mode === "hasse" ? currentChain() : null;
  const pathNodes = new Set(chain || []);
  const pathEdges = chainEdgeSet(chain);
  const pathColor = currentPathColor();
  let reachSet = new Set();
  if (mode === "deformation") {
    if (reachSelect.value === "fromG") reachSet = new Set(DATA.reachability.from_G);
    if (reachSelect.value === "toGmax") reachSet = new Set(DATA.reachability.to_Gmax);
    if (reachSelect.value === "missing") reachSet = new Set(DATA.reachability.missing_Gmax);
  }
  for (const node of currentNodes) {
    const element = nodeElements.get(node.id);
    element.classList.toggle("path", pathNodes.has(node.id));
    element.classList.toggle("reach", reachSet.has(node.id));
    element.classList.toggle("selected", selectedNode === node.id);
    const rect = element.querySelector("rect");
    if (pathNodes.has(node.id)) rect.style.stroke = pathColor; else rect.style.removeProperty("stroke");
    const haystack = mode === "hasse"
      ? `${node.id} state${node.id} ${node.pair} ${node.modules.map(index=>`m${index}`).join(" ")} ${node.shifted.map(index=>`p${index}`).join(" ")}`
      : `c${node.id} class${node.id} ${node.length} length${node.length} ${node.special.join(" ")} ${node.summands.join(" ")}`;
    element.classList.toggle("search-hit", Boolean(query) && haystack.toLowerCase().includes(query));
  }
  for (const edge of currentEdges) {
    const elements = edgeElements.get(edge.id);
    const onPath = pathEdges.has(edgeKey(edge.source, edge.target));
    elements.line.classList.toggle("path", onPath);
    elements.line.classList.toggle("reach", reachSet.has(edge.source) && reachSet.has(edge.target));
    elements.line.style.stroke = onPath ? pathColor : "";
  }
}

function eventPoint(event) {
  const point = svg.createSVGPoint();
  point.x = event.clientX; point.y = event.clientY;
  return point.matrixTransform(svg.getScreenCTM().inverse());
}
function worldPoint(event) {
  const point = eventPoint(event);
  return {x:(point.x-transform.x)/transform.k, y:(point.y-transform.y)/transform.k};
}
function beginNodeDrag(event, nodeId) {
  event.stopPropagation();
  const point = worldPoint(event);
  const position = positions[String(nodeId)];
  draggingNode = {id:nodeId, dx:point.x-position.x, dy:point.y-position.y};
  svg.setPointerCapture(event.pointerId);
}
svg.addEventListener("pointerdown", event => {
  if (event.target === svg || event.target === viewport) {
    const point = eventPoint(event);
    panning = {x:point.x, y:point.y, tx:transform.x, ty:transform.y};
    svg.setPointerCapture(event.pointerId);
  }
});
svg.addEventListener("pointermove", event => {
  if (draggingNode) {
    const point = worldPoint(event);
    positions[String(draggingNode.id)].x = point.x-draggingNode.dx;
    positions[String(draggingNode.id)].y = point.y-draggingNode.dy;
    updateAllGeometry();
  } else if (panning) {
    const point = eventPoint(event);
    transform.x = panning.tx + point.x-panning.x;
    transform.y = panning.ty + point.y-panning.y;
    setTransform();
  }
});
svg.addEventListener("pointerup", () => { draggingNode = null; panning = null; });
svg.addEventListener("pointercancel", () => { draggingNode = null; panning = null; });
svg.addEventListener("wheel", event => {
  event.preventDefault();
  const point = eventPoint(event);
  const world = {x:(point.x-transform.x)/transform.k, y:(point.y-transform.y)/transform.k};
  const newScale = Math.min(4, Math.max(.25, transform.k*Math.exp(-event.deltaY*.0012)));
  transform.x = point.x-world.x*newScale;
  transform.y = point.y-world.y*newScale;
  transform.k = newScale;
  setTransform();
}, {passive:false});
svg.addEventListener("click", () => { selectedNode=null; selectedEdge=null; updateHighlights(); });

function showTooltip(event, html) {
  tooltip.innerHTML = html;
  const bounds = graphWrap.getBoundingClientRect();
  tooltip.style.left = `${Math.min(event.clientX-bounds.left+12, bounds.width-320)}px`;
  tooltip.style.top = `${Math.min(event.clientY-bounds.top+12, bounds.height-120)}px`;
  tooltip.style.opacity = 1;
}
function hideTooltip() { tooltip.style.opacity = 0; }
function showNodeTooltip(event, node) {
  if (mode === "hasse") showTooltip(event, `<b>State ${node.id}</b> ${escapeHtml(node.pair)}<br>Fac contains ${node.fac_size} indecomposables.`);
  else showTooltip(event, `<b>[C${node.id}]${escapeHtml(specialShort(node))}</b><br>Length ${node.length}; ${node.chain_count} maximal green sequence${node.chain_count===1?"":"s"}.`);
}
function showEdgeTooltip(event, edge) {
  if (mode === "hasse") {
    const module = moduleById.get(edge.brick);
    showTooltip(event, `<b>Brick label M${edge.brick}</b><br>dim ${vector(module.dimension)}; cover ${edge.source} → ${edge.target}.`);
  } else showTooltip(event, `<b>Elementary deformation</b><br>[C${edge.source}] → [C${edge.target}], length drops by ${edge.length_drop}.`);
}

function showNodeDetails(node) {
  selectedNode = node.id; selectedEdge = null; updateHighlights();
  if (mode === "hasse") {
    details.innerHTML = `<h2>Support-τ-tilting state ${node.id}</h2>
      <p class="code">${escapeHtml(node.pair)}</p>
      <h3>Module summands</h3><p>${moduleList(node.modules)}</p>
      <h3>Shifted projectives</h3><p>${shiftedList(node.shifted)}</p>
      <h3>Torsion class Fac(M)</h3><p>${moduleList(node.fac)}</p>
      <p class="tiny">${node.fac_size} of the 19 indecomposable modules lie in this torsion class.${node.top?" This is mod Λ.":""}${node.bottom?" This is {0}.":""}</p>`;
  } else {
    const special = node.special.length ? node.special.map(value=>({G:"[G]",Gprime:"[G′]",H:"[H]",Gmax:"[Gmax]"})[value]).join(", ") : "none";
    const chainText = node.representative.map(id=>stateById.get(id).pair).join(" → ");
    details.innerHTML = `<h2>Square class [C${node.id}]</h2>
      <p><b>Special designation:</b> ${special}</p>
      <p><b>Sequence length:</b> ${node.length}<br><b>Chains in class:</b> ${node.chain_count}<br><b>Reachable from [G]:</b> ${node.reachable_from_G?"yes":"no"}<br><b>Reaches [Gmax]:</b> ${node.reaches_Gmax?"yes":"no"}</p>
      <h3>Two-term-silting summands</h3><p class="code">${escapeHtml(node.summands.join(", "))}</p>
      <h3>Displayed representative</h3><p class="code">${escapeHtml(chainText)}</p>
      <button class="action" onclick="showClassRepresentative(${node.id})">Show this representative in the Hasse quiver</button>`;
  }
}

function showEdgeDetails(edge) {
  selectedEdge = edge.id; selectedNode = null; updateHighlights();
  if (mode === "hasse") {
    const module = moduleById.get(edge.brick);
    const maps = Object.entries(module.maps).map(([arrow, matrix])=>`${arrow}: ${JSON.stringify(matrix)}`).join("; ") || "all arrow maps zero";
    details.innerHTML = `<h2>Hasse cover ${edge.source} → ${edge.target}</h2>
      <p>The canonical brick label is <b>M${module.id}</b>, the unique brick in T ∩ U<sup>⊥</sup> for the lower torsion class U covered by T.</p>
      <p><b>Dimension:</b> ${vector(module.dimension)}<br><b>Top:</b> ${vector(module.top)}<br><b>Socle:</b> ${vector(module.socle)}</p>
      <h3>Integral arrow matrices</h3><p class="code">${escapeHtml(maps)}</p>`;
  } else {
    const source = classById.get(edge.source), target = classById.get(edge.target);
    details.innerHTML = `<h2>Elementary deformation</h2><p><b>[C${source.id}] → [C${target.id}]</b></p><p>The long side of an oriented rank-two polygon is replaced by its length-two side. The maximal-green-sequence length drops from ${source.length} to ${target.length}, a change of ${edge.length_drop}.</p>`;
  }
}

window.showClassRepresentative = function(classId) {
  const item = classById.get(classId);
  customChain = item.representative.slice();
  customChainName = `[C${classId}] representative`;
  const option = pathSelect.querySelector('option[value="custom"]');
  option.hidden = false; option.textContent = customChainName;
  pathSelect.value = "custom";
  mode = "hasse";
  renderGraph();
  details.innerHTML = `<h2>${escapeHtml(customChainName)}</h2><p>The selected class representative is highlighted in purple inside the complete Hasse quiver.</p>`;
};

hasseTab.addEventListener("click", () => { if (mode!=="hasse") { mode="hasse"; renderGraph(); } });
deformationTab.addEventListener("click", () => { if (mode!=="deformation") { mode="deformation"; renderGraph(); } });
pathSelect.addEventListener("change", updateHighlights);
reachSelect.addEventListener("change", updateHighlights);
edgeLabelsToggle.addEventListener("change", updateLabelVisibility);
searchBox.addEventListener("input", updateHighlights);
document.getElementById("resetLayout").addEventListener("click", () => { positions=JSON.parse(JSON.stringify(initialPositions)); updateAllGeometry(); });
document.getElementById("fitGraph").addEventListener("click", fitGraph);

buildSummary();
renderGraph();
</script>
</body>
</html>
'''


def replace_template_fragment(
    template: str, old: str, new: str, description: str
) -> str:
    """Replace one checked fragment so template drift fails loudly."""
    occurrences = template.count(old)
    require(
        occurrences == 1,
        f"expected one {description} fragment in HTML template, found {occurrences}",
    )
    return template.replace(old, new, 1)


def enhance_interactive_template(template: str) -> str:
    """Add the explanatory controls and multi-path highlighting to the base page.

    Keeping these transformations here makes the checked-in HTML a reproducible
    output of this generator; it should never need hand editing.
    """
    template = replace_template_fragment(
        template,
        ".graph-shell { border: 1px solid #c9cfd7; border-radius: 11px; overflow: hidden; background: var(--panel); }",
        r'''.graph-shell { border: 1px solid #c9cfd7; border-radius: 11px; overflow: hidden; background: var(--panel); }
.graph-guide {
  padding: 11px 13px;
  border-bottom: 1px solid #d5d9df;
  background: #eef4fb;
  color: #334155;
}
.graph-guide p { margin: 3px 0; }
.path-controls {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px 10px;
  min-width: min(100%, 490px);
  margin: 0;
  padding: 5px 8px 7px;
  border: 1px solid #cbd2dc;
  border-radius: 7px;
  background: white;
}
.path-controls legend { padding: 0 4px; color: #334155; font-size: 12px; font-weight: 700; }
.path-choice { display: inline-flex; align-items: center; gap: 4px; font-weight: 650; }
.path-choice[hidden] { display: none; }
.path-choice input { margin: 0; }
.path-dot { width: 10px; height: 10px; border-radius: 50%; }
.control-status { color: var(--muted); font-size: 12px; }
button.compact { min-height: 28px; padding: 3px 8px; font-size: 12px; }
.path-overlay { fill: none; stroke-width: 4; pointer-events: none; }
.node-path-band { fill: none; stroke-width: 5; stroke-linecap: round; pointer-events: none; }
.node { outline: none; }
.node-selection-ring { fill: none; stroke: #111827; stroke-width: 3; opacity: 0; pointer-events: none; }
.node:focus-visible .node-selection-ring { opacity: 1; stroke-dasharray: 7 4; }
.node.selected .node-selection-ring { opacity: 1; stroke-dasharray: none; }
.loaded-message { padding: 9px 10px; border-left: 4px solid #7c3aed; background: #f5f3ff; }
.loaded-message h3 { margin: 0 0 4px; }
.loaded-message p { margin: 0; }
.details .action { width: 100%; }
.exact-chain { margin-top: 11px; }
.exact-chain summary { cursor: pointer; color: #4c1d95; font-weight: 700; }
.exact-chain[open] summary { margin-bottom: 7px; }''',
        "graph-control styles",
    )

    template = replace_template_fragment(
        template,
        r'''  <div class="graph-shell">
    <div class="toolbar">
      <label>Path <select id="hassePath"><option value="none">None</option><option value="G">G (length 11)</option><option value="Gprime">G′ (length 5)</option><option value="H">H (length 12)</option><option value="Gmax">Gmax (length 4)</option><option value="custom" hidden>Selected representative</option></select></label>
      <label><input id="hasseLabels" type="checkbox" checked> brick labels</label>
      <input id="hasseSearch" type="search" placeholder="Find M12 or state…">
      <span class="spacer"></span><button id="hasseReset">Reset layout</button><button id="hasseFit">Fit</button>
    </div>''',
        r'''  <div class="graph-shell">
    <div class="graph-guide">
      <p><b>Using this graph.</b> A maximal green sequence is a directed path from the top state (mod Λ) to the bottom state {0}. The four distinguished paths are highlighted initially; use the checkboxes to compare them or inspect one at a time.</p>
      <p class="tiny"><b>Find a state</b> only marks matching vertices—it does not filter or recompute the quiver. For example, <span class="code">M12</span> finds states having M<sub>12</sub> as a summand, <span class="code">P2</span> finds states containing P<sub>2</sub>[1], and <span class="code">state 37</span> finds that exact state.</p>
    </div>
    <div class="toolbar">
      <fieldset class="path-controls" id="hassePathControls">
        <legend>Highlighted paths</legend>
        <label class="path-choice"><input type="checkbox" data-path="G" checked><i class="path-dot" style="background:#2563eb"></i>G</label>
        <label class="path-choice"><input type="checkbox" data-path="Gprime" checked><i class="path-dot" style="background:#ea580c"></i>G′</label>
        <label class="path-choice"><input type="checkbox" data-path="H" checked><i class="path-dot" style="background:#9333ea"></i>H</label>
        <label class="path-choice"><input type="checkbox" data-path="Gmax" checked><i class="path-dot" style="background:#15803d"></i>Gmax</label>
        <label class="path-choice" id="hasseCustomPathLabel" hidden><input type="checkbox" data-path="custom"><i class="path-dot" style="background:#7c3aed"></i><span>Selected representative</span></label>
        <button class="compact" type="button" id="hasseShowPaths">Show all</button>
        <button class="compact" type="button" id="hasseClearPaths">Clear all</button>
      </fieldset>
      <label><input id="hasseLabels" type="checkbox" checked> show brick labels</label>
      <label>Find a state <input id="hasseSearch" type="search" placeholder="M12, P2, or state 37"></label>
      <span class="control-status" id="hasseSearchStatus" aria-live="polite"></span>
      <span class="spacer"></span><button id="hasseReset">Reset layout</button><button id="hasseFit">Fit</button>
    </div>
    <div class="legend" id="hassePathStatus" aria-live="polite"></div>''',
        "Hasse controls",
    )

    template = replace_template_fragment(
        template,
        r'''  <div class="graph-shell">
    <div class="toolbar">
      <label>Highlight <select id="deformationReach"><option value="none">None</option><option value="fromG">Reachable from [G] (9)</option><option value="toGmax">Reaching [Gmax] (69)</option><option value="missing">Missing [Gmax] (1)</option></select></label>
      <label><input id="deformationLabels" type="checkbox" checked> length drops</label>
      <input id="deformationSearch" type="search" placeholder="Find C69, H, length…">
      <span class="spacer"></span><button id="deformationReset">Reset layout</button><button id="deformationFit">Fit</button>
    </div>''',
        r'''  <div class="graph-shell">
    <div class="graph-guide">
      <p><b>Using this graph.</b> Each vertex [C<sub>i</sub>] is a square-equivalence class of maximal green sequences. An arrow labelled −k is an increasing polygonal deformation that shortens the displayed representative by k steps.</p>
      <p class="tiny"><b>Click</b> a class to load its representative into Section 2 without leaving this graph; <b>drag</b> a class to reposition it. The <b>Highlight</b> menu marks exact reachability sets. <b>Find a class</b> only marks matching vertices; try <span class="code">C69</span>, <span class="code">H</span>, <span class="code">Gmax</span>, or <span class="code">length 12</span>.</p>
    </div>
    <div class="toolbar">
      <label>Highlight <select id="deformationReach"><option value="none">None</option><option value="fromG">Reachable from [G] (9)</option><option value="toGmax">Reaching [Gmax] (69)</option><option value="missing">Missing [Gmax] (1)</option></select></label>
      <label><input id="deformationLabels" type="checkbox" checked> show length drops</label>
      <label>Find a class <input id="deformationSearch" type="search" placeholder="C69, H, or length 12"></label>
      <span class="control-status" id="deformationSearchStatus" aria-live="polite"></span>
      <span class="spacer"></span><button id="deformationReset">Reset layout</button><button id="deformationFit">Fit</button>
    </div>''',
        "deformation controls",
    )

    template = replace_template_fragment(
        template,
        r'''    this.search=document.getElementById(ids.search);
    this.selector=document.getElementById(ids.selector);
    this.graph=kind==="hasse" ? {nodes:DATA.states,edges:DATA.hasse_edges,layout:DATA.layouts.hasse,width:142,height:44} : {nodes:DATA.classes,edges:DATA.deformation_edges,layout:DATA.layouts.deformation,width:106,height:42};
    this.positions={}; this.initial={}; this.transform={x:0,y:0,k:1}; this.viewport=null;
    this.nodeElements=new Map(); this.edgeElements=new Map(); this.selectedNode=null; this.customChain=null;
    document.getElementById(ids.reset).addEventListener("click",()=>this.resetLayout());
    document.getElementById(ids.fit).addEventListener("click",()=>this.fit());
    this.labels.addEventListener("change",()=>this.updateLabelVisibility());
    this.search.addEventListener("input",()=>this.updateHighlights());
    this.selector.addEventListener("change",()=>this.updateHighlights());''',
        r'''    this.search=document.getElementById(ids.search);
    this.searchStatus=document.getElementById(ids.searchStatus);
    this.selector=ids.selector ? document.getElementById(ids.selector) : null;
    this.pathControls=ids.pathControls ? document.getElementById(ids.pathControls) : null;
    this.pathStatus=ids.pathStatus ? document.getElementById(ids.pathStatus) : null;
    this.pathInputs=this.pathControls ? Array.from(this.pathControls.querySelectorAll("input[data-path]")) : [];
    this.graph=kind==="hasse" ? {nodes:DATA.states,edges:DATA.hasse_edges,layout:DATA.layouts.hasse,width:142,height:44} : {nodes:DATA.classes,edges:DATA.deformation_edges,layout:DATA.layouts.deformation,width:106,height:42};
    this.positions={}; this.initial={}; this.transform={x:0,y:0,k:1}; this.viewport=null;
    this.nodeElements=new Map(); this.edgeElements=new Map(); this.selectedNode=null; this.customChain=null; this.customChainName=null; this.activePathData=[];
    document.getElementById(ids.reset).addEventListener("click",()=>this.resetLayout());
    document.getElementById(ids.fit).addEventListener("click",()=>this.fit());
    this.labels.addEventListener("change",()=>this.updateLabelVisibility());
    this.search.addEventListener("input",()=>this.updateHighlights());
    if(this.selector)this.selector.addEventListener("change",()=>this.updateHighlights());
    for(const input of this.pathInputs)input.addEventListener("change",()=>this.updateHighlights());
    if(ids.showPaths)document.getElementById(ids.showPaths).addEventListener("click",()=>{for(const input of this.pathInputs){if(!input.closest("label").hidden)input.checked=true;}this.updateHighlights();});
    if(ids.clearPaths)document.getElementById(ids.clearPaths).addEventListener("click",()=>{for(const input of this.pathInputs)input.checked=false;this.updateHighlights();});''',
        "GraphView control wiring",
    )

    template = replace_template_fragment(
        template,
        r'''    const defs=svgElement("defs"),marker=svgElement("marker",{id:`arrow-${this.kind}`,viewBox:"0 0 10 10",refX:"9",refY:"5",markerWidth:"7",markerHeight:"7",orient:"auto-start-reverse"});marker.appendChild(svgElement("path",{d:"M0 0 L10 5 L0 10 z",fill:"#7d8999"}));defs.appendChild(marker);this.svg.appendChild(defs);
    this.viewport=svgElement("g");const edgeLayer=svgElement("g"),labelLayer=svgElement("g"),nodeLayer=svgElement("g");this.viewport.append(edgeLayer,labelLayer,nodeLayer);this.svg.appendChild(this.viewport);''',
        r'''    const defs=svgElement("defs"),marker=svgElement("marker",{id:`arrow-${this.kind}`,viewBox:"0 0 10 10",refX:"9",refY:"5",markerWidth:"7",markerHeight:"7",orient:"auto-start-reverse"});marker.appendChild(svgElement("path",{d:"M0 0 L10 5 L0 10 z",fill:"#7d8999"}));defs.appendChild(marker);
    for(const [name,color] of Object.entries(COLORS)){const pathMarker=svgElement("marker",{id:`arrow-${this.kind}-${name}`,viewBox:"0 0 10 10",refX:"9",refY:"5",markerWidth:"6",markerHeight:"6",orient:"auto-start-reverse"});pathMarker.appendChild(svgElement("path",{d:"M0 0 L10 5 L0 10 z",fill:color}));defs.appendChild(pathMarker);}this.svg.appendChild(defs);
    this.viewport=svgElement("g");const edgeLayer=svgElement("g"),pathLayer=svgElement("g"),labelLayer=svgElement("g"),nodeLayer=svgElement("g");this.viewport.append(edgeLayer,pathLayer,labelLayer,nodeLayer);this.svg.appendChild(this.viewport);''',
        "SVG path layer",
    )

    template = replace_template_fragment(
        template,
        r'''      const label=svgElement("g",{class:"edge-label"}),rect=svgElement("rect",{x:-19,y:-10,width:38,height:19}),text=svgElement("text",{y:4});text.textContent=this.kind==="hasse"?`M${edge.brick}`:`−${edge.length_drop}`;label.append(rect,text);labelLayer.appendChild(label);this.edgeElements.set(edge.id,{line,hit,label,edge});''',
        r'''      const label=svgElement("g",{class:"edge-label"}),rect=svgElement("rect",{x:-19,y:-10,width:38,height:19}),text=svgElement("text",{y:4});text.textContent=this.kind==="hasse"?`M${edge.brick}`:`−${edge.length_drop}`;label.append(rect,text);labelLayer.appendChild(label);
      const pathLines=new Map();for(const [name,color] of Object.entries(COLORS)){const pathLine=svgElement("line",{class:"path-overlay",stroke:color,"marker-end":`url(#arrow-${this.kind}-${name})`});pathLine.style.display="none";pathLayer.appendChild(pathLine);pathLines.set(name,pathLine);}this.edgeElements.set(edge.id,{line,hit,label,edge,pathLines});''',
        "edge path overlays",
    )

    template = replace_template_fragment(
        template,
        r'''      text.append(first,second);group.append(rect,text);nodeLayer.appendChild(group);''',
        r'''      text.append(first,second);group.setAttribute("role","button");group.setAttribute("aria-label",this.kind==="hasse"?`Support-tau-tilting state ${node.id}`:`Square class C${node.id}, length ${node.length}; activate to load its representative`);group.appendChild(rect);group.pathBands=new Map();for(const [name,color] of Object.entries(COLORS)){const band=svgElement("rect",{class:"node-path-band",x:-this.graph.width/2,y:-this.graph.height/2,width:this.graph.width,height:this.graph.height,rx:9,stroke:color});band.style.display="none";group.appendChild(band);group.pathBands.set(name,band);}group.appendChild(svgElement("rect",{class:"node-selection-ring",x:-this.graph.width/2-5,y:-this.graph.height/2-5,width:this.graph.width+10,height:this.graph.height+10,rx:12}));group.appendChild(text);nodeLayer.appendChild(group);''',
        "node path bands",
    )

    template = replace_template_fragment(
        template,
        r'''    this.svg.addEventListener("pointerdown",event=>{ if (event.target===this.svg || event.target===this.viewport) { const p=this.eventPoint(event); this.panning={x:p.x,y:p.y,tx:this.transform.x,ty:this.transform.y}; this.svg.setPointerCapture(event.pointerId); } });
    this.svg.addEventListener("pointermove",event=>{ if (this.dragging) { const p=this.worldPoint(event),pos=this.positions[String(this.dragging.id)]; pos.x=p.x-this.dragging.dx; pos.y=p.y-this.dragging.dy; this.updateGeometry(); } else if (this.panning) { const p=this.eventPoint(event); this.transform.x=this.panning.tx+p.x-this.panning.x; this.transform.y=this.panning.ty+p.y-this.panning.y; this.setTransform(); } });
    this.svg.addEventListener("pointerup",()=>{this.dragging=null;this.panning=null;});
    this.svg.addEventListener("pointercancel",()=>{this.dragging=null;this.panning=null;});
    this.svg.addEventListener("wheel",event=>{ event.preventDefault(); const p=this.eventPoint(event),world={x:(p.x-this.transform.x)/this.transform.k,y:(p.y-this.transform.y)/this.transform.k}; const k=Math.min(4,Math.max(.25,this.transform.k*Math.exp(-event.deltaY*.0012))); this.transform.x=p.x-world.x*k; this.transform.y=p.y-world.y*k; this.transform.k=k; this.setTransform(); },{passive:false});
    this.svg.addEventListener("click",()=>{this.selectedNode=null;this.updateHighlights();});''',
        r'''    this.svg.addEventListener("pointerdown",event=>{if(event.target===this.svg||event.target===this.viewport){event.preventDefault();const p=this.eventPoint(event);this.panning={x:p.x,y:p.y,tx:this.transform.x,ty:this.transform.y,startX:event.clientX,startY:event.clientY,moved:false,pointerId:event.pointerId};this.svg.setPointerCapture(event.pointerId);}});
    this.svg.addEventListener("pointermove",event=>{if(this.dragging&&event.pointerId===this.dragging.pointerId){if(Math.hypot(event.clientX-this.dragging.startX,event.clientY-this.dragging.startY)>5)this.dragging.moved=true;if(this.dragging.moved){const p=this.worldPoint(event),pos=this.positions[String(this.dragging.id)];pos.x=p.x-this.dragging.dx;pos.y=p.y-this.dragging.dy;this.updateGeometry();}}else if(this.panning&&event.pointerId===this.panning.pointerId){if(Math.hypot(event.clientX-this.panning.startX,event.clientY-this.panning.startY)>5)this.panning.moved=true;if(this.panning.moved){const p=this.eventPoint(event);this.transform.x=this.panning.tx+p.x-this.panning.x;this.transform.y=this.panning.ty+p.y-this.panning.y;this.setTransform();}}});
    this.svg.addEventListener("pointerup",event=>{if(this.dragging&&event.pointerId===this.dragging.pointerId){const gesture=this.dragging;this.dragging=null;if(this.svg.hasPointerCapture(event.pointerId))this.svg.releasePointerCapture(event.pointerId);if(!gesture.moved)this.showNodeDetails(gesture.node);}else if(this.panning&&event.pointerId===this.panning.pointerId){const gesture=this.panning;this.panning=null;if(this.svg.hasPointerCapture(event.pointerId))this.svg.releasePointerCapture(event.pointerId);if(!gesture.moved){this.selectedNode=null;this.updateHighlights();}}});
    this.svg.addEventListener("pointercancel",event=>{if(this.svg.hasPointerCapture(event.pointerId))this.svg.releasePointerCapture(event.pointerId);this.dragging=null;this.panning=null;});
    this.svg.addEventListener("wheel",event=>{ event.preventDefault(); const p=this.eventPoint(event),world={x:(p.x-this.transform.x)/this.transform.k,y:(p.y-this.transform.y)/this.transform.k}; const k=Math.min(4,Math.max(.25,this.transform.k*Math.exp(-event.deltaY*.0012))); this.transform.x=p.x-world.x*k; this.transform.y=p.y-world.y*k; this.transform.k=k; this.setTransform(); },{passive:false});''',
        "pointer gesture handling",
    )

    template = replace_template_fragment(
        template,
        r'''      group.addEventListener("pointerdown",event=>{event.stopPropagation();const p=this.worldPoint(event),pos=this.positions[String(node.id)];this.dragging={id:node.id,dx:p.x-pos.x,dy:p.y-pos.y};this.svg.setPointerCapture(event.pointerId);});
      group.addEventListener("click",event=>{event.stopPropagation();this.showNodeDetails(node);});group.addEventListener("pointerenter",event=>this.showNodeTooltip(event,node));group.addEventListener("pointerleave",()=>this.hideTooltip());group.addEventListener("keydown",event=>{if(event.key==="Enter"||event.key===" ")this.showNodeDetails(node);});this.nodeElements.set(node.id,group);''',
        r'''      group.addEventListener("pointerdown",event=>{event.preventDefault();event.stopPropagation();group.focus({preventScroll:true});const p=this.worldPoint(event),pos=this.positions[String(node.id)];this.dragging={id:node.id,node,dx:p.x-pos.x,dy:p.y-pos.y,startX:event.clientX,startY:event.clientY,moved:false,pointerId:event.pointerId};this.svg.setPointerCapture(event.pointerId);});
      group.addEventListener("click",event=>{event.stopPropagation();if(event.detail===0)this.showNodeDetails(node);});group.addEventListener("pointerenter",event=>this.showNodeTooltip(event,node));group.addEventListener("pointerleave",()=>this.hideTooltip());group.addEventListener("keydown",event=>{if(event.key==="Enter"||event.key===" "){event.preventDefault();this.showNodeDetails(node);}});this.nodeElements.set(node.id,group);''',
        "node pointer activation",
    )

    template = replace_template_fragment(
        template,
        r'''  updateGeometry() {
    for(const node of this.graph.nodes){const p=this.positions[String(node.id)];this.nodeElements.get(node.id).setAttribute("transform",`translate(${p.x} ${p.y})`);}
    for(const edge of this.graph.edges){const s=this.positions[String(edge.source)],t=this.positions[String(edge.target)],start=this.boundary(s,t),end=this.boundary(t,s),elements=this.edgeElements.get(edge.id);for(const line of[elements.line,elements.hit]){line.setAttribute("x1",start.x);line.setAttribute("y1",start.y);line.setAttribute("x2",end.x);line.setAttribute("y2",end.y);}elements.label.setAttribute("transform",`translate(${(start.x+end.x)/2} ${(start.y+end.y)/2})`);}this.updateLabelVisibility();
  }
  updateLabelVisibility(){for(const elements of this.edgeElements.values())elements.label.style.display=this.labels.checked?"":"none";}
  currentChain(){if(this.kind!=="hasse")return null;return this.selector.value==="custom"?this.customChain:(DATA.paths[this.selector.value]||null);}
  updateHighlights(){const query=this.search.value.trim().toLowerCase(),chain=this.currentChain(),pathNodes=new Set(chain||[]),pathEdges=chainEdges(chain),pathColor=COLORS[this.selector.value]||COLORS.custom;let reach=new Set();if(this.kind==="deformation"){if(this.selector.value==="fromG")reach=new Set(DATA.reachability.from_G);if(this.selector.value==="toGmax")reach=new Set(DATA.reachability.to_Gmax);if(this.selector.value==="missing")reach=new Set(DATA.reachability.missing_Gmax);}
    for(const node of this.graph.nodes){const element=this.nodeElements.get(node.id),onPath=pathNodes.has(node.id);element.classList.toggle("path",onPath);element.classList.toggle("reach",reach.has(node.id));element.classList.toggle("selected",this.selectedNode===node.id);const rect=element.querySelector("rect");if(onPath)rect.style.stroke=pathColor;else rect.style.removeProperty("stroke");const haystack=this.kind==="hasse"?`${node.id} state${node.id} ${node.pair} ${node.modules.map(i=>`m${i}`).join(" ")} ${node.shifted.map(i=>`p${i}`).join(" ")}`:`c${node.id} class${node.id} ${node.length} length${node.length} ${node.special.join(" ")} ${node.summands.join(" ")}`;element.classList.toggle("search-hit",Boolean(query)&&haystack.toLowerCase().includes(query));}
    for(const edge of this.graph.edges){const elements=this.edgeElements.get(edge.id),onPath=pathEdges.has(edgeKey(edge.source,edge.target));elements.line.classList.toggle("path",onPath);elements.line.classList.toggle("reach",reach.has(edge.source)&&reach.has(edge.target));elements.line.style.stroke=onPath?pathColor:"";}
  }''',
        r'''  updateGeometry() {
    const perimeter=2*(this.graph.width+this.graph.height);
    for(const node of this.graph.nodes){const p=this.positions[String(node.id)],element=this.nodeElements.get(node.id);element.setAttribute("transform",`translate(${p.x} ${p.y})`);const matches=this.activePathData.filter(path=>path.nodes.has(node.id));for(const band of element.pathBands.values())band.style.display="none";matches.forEach((path,index)=>{const band=element.pathBands.get(path.name),segment=perimeter/matches.length;band.style.display="";band.setAttribute("stroke-dasharray",matches.length===1?`${perimeter-3} 3`:`${Math.max(2,segment-3)} ${perimeter-segment+3}`);band.setAttribute("stroke-dashoffset",String(-index*segment));});}
    for(const edge of this.graph.edges){const s=this.positions[String(edge.source)],t=this.positions[String(edge.target)],start=this.boundary(s,t),end=this.boundary(t,s),elements=this.edgeElements.get(edge.id);for(const line of[elements.line,elements.hit]){line.setAttribute("x1",start.x);line.setAttribute("y1",start.y);line.setAttribute("x2",end.x);line.setAttribute("y2",end.y);}elements.label.setAttribute("transform",`translate(${(start.x+end.x)/2} ${(start.y+end.y)/2})`);for(const line of elements.pathLines.values())line.style.display="none";const matches=this.activePathData.filter(path=>path.edges.has(edgeKey(edge.source,edge.target))),dx=end.x-start.x,dy=end.y-start.y,length=Math.hypot(dx,dy)||1;matches.forEach((path,index)=>{const line=elements.pathLines.get(path.name),offset=(index-(matches.length-1)/2)*4,nx=-dy/length,ny=dx/length;line.style.display="";line.setAttribute("x1",start.x+nx*offset);line.setAttribute("y1",start.y+ny*offset);line.setAttribute("x2",end.x+nx*offset);line.setAttribute("y2",end.y+ny*offset);});}this.updateLabelVisibility();
  }
  updateLabelVisibility(){for(const elements of this.edgeElements.values())elements.label.style.display=this.labels.checked?"":"none";}
  pathData(){if(this.kind!=="hasse")return[];return this.pathInputs.filter(input=>input.checked).map(input=>{const name=input.dataset.path,chain=name==="custom"?this.customChain:DATA.paths[name];return chain?{name,chain,nodes:new Set(chain),edges:chainEdges(chain)}:null;}).filter(Boolean);}
  updateHighlights(){const query=this.search.value.trim().toLowerCase();this.activePathData=this.pathData();let reach=new Set(),matchCount=0;if(this.kind==="deformation"){if(this.selector.value==="fromG")reach=new Set(DATA.reachability.from_G);if(this.selector.value==="toGmax")reach=new Set(DATA.reachability.to_Gmax);if(this.selector.value==="missing")reach=new Set(DATA.reachability.missing_Gmax);}
    for(const node of this.graph.nodes){const element=this.nodeElements.get(node.id);element.classList.toggle("reach",reach.has(node.id));element.classList.toggle("selected",this.selectedNode===node.id);const haystack=this.kind==="hasse"?`${node.id} state${node.id} state ${node.id} ${node.pair} ${node.modules.map(i=>`m${i}`).join(" ")} ${node.shifted.map(i=>`p${i}`).join(" ")}`:`c${node.id} class${node.id} ${node.length} length${node.length} length ${node.length} ${node.special.join(" ")} ${node.summands.join(" ")}`;const matches=Boolean(query)&&haystack.toLowerCase().includes(query);element.classList.toggle("search-hit",matches);if(matches)matchCount+=1;}
    for(const edge of this.graph.edges){const elements=this.edgeElements.get(edge.id);elements.line.classList.toggle("reach",reach.has(edge.source)&&reach.has(edge.target));elements.line.style.removeProperty("stroke");}
    if(this.searchStatus)this.searchStatus.textContent=query?`${matchCount} matching ${this.kind==="hasse"?(matchCount===1?"state":"states"):(matchCount===1?"class":"classes")}`:"";
    if(this.pathStatus){if(this.activePathData.length){const names={G:"G",Gprime:"G′",H:"H",Gmax:"Gmax",custom:this.customChainName||"selected representative"};this.pathStatus.innerHTML=`<b>Showing ${this.activePathData.length} highlighted path${this.activePathData.length===1?"":"s"}:</b> ${this.activePathData.map(path=>`<span><i class="swatch" style="background:${COLORS[path.name]}"></i>${names[path.name]} (${path.chain.length-1} arrows)</span>`).join("")} <span>Shared arrows are drawn as parallel coloured strokes.</span>`;}else this.pathStatus.innerHTML='<b>No paths highlighted.</b> Check a path above or choose <b>Show all</b>. The complete quiver remains visible.';}
    this.updateGeometry();
  }''',
        "multi-path highlighting logic",
    )

    template = replace_template_fragment(
        template,
        r'''      <div class="details" id="deformationDetails"><h3>How to explore</h3><p>Click a class to see a representative maximal green sequence. It can then be highlighted directly in the Hasse quiver above.</p></div>''',
        r'''      <div class="details" id="deformationDetails"><h3>How to explore</h3><p>Click a class to load its displayed representative into Section 2. The details box appears above or beside the graph, depending on the window width.</p><p class="tiny">Selecting a class does not move you away from this graph. Use the button that appears here when you are ready to view the highlighted path.</p></div>''',
        "deformation details instructions",
    )

    template = replace_template_fragment(
        template,
        r'''  showNodeDetails(node){this.selectedNode=node.id;this.updateHighlights();if(this.kind==="hasse")this.details.innerHTML=`<h3>Support-τ-tilting state ${node.id}</h3><p class="code">${escapeHtml(node.pair)}</p><p><b>Module summands:</b><br>${moduleButtons(node.modules)}</p><p><b>Shifted projectives:</b><br>${node.shifted.length?node.shifted.map(i=>`P${i}[1]`).join(", "):"–"}</p><p><b>Fac(M):</b><br>${moduleButtons(node.fac)}</p><p class="tiny">${node.fac_size} of the 19 indecomposables.${node.top?" This is mod Λ.":""}${node.bottom?" This is {0}.":""}</p>`;else{const special=node.special.length?node.special.map(value=>({G:"[G]",Gprime:"[G′]",H:"[H]",Gmax:"[Gmax]"})[value]).join(", "):"none",chain=node.representative.map(id=>stateById.get(id).pair).join(" → ");this.details.innerHTML=`<h3>Square class [C${node.id}]</h3><p><b>Designation:</b> ${special}<br><b>Length:</b> ${node.length}<br><b>Chains in class:</b> ${node.chain_count}<br><b>Reachable from [G]:</b> ${node.reachable_from_G?"yes":"no"}<br><b>Reaches [Gmax]:</b> ${node.reaches_Gmax?"yes":"no"}</p><p><b>Summands:</b></p><p class="code">${escapeHtml(node.summands.join(", "))}</p><p><b>Representative:</b></p><p class="code">${escapeHtml(chain)}</p><button class="action" onclick="showClassRepresentative(${node.id})">Highlight this representative in Section 2</button>`;}}''',
        r'''  showNodeDetails(node){this.selectedNode=node.id;this.updateHighlights();if(this.kind==="hasse")this.details.innerHTML=`<h3>Support-τ-tilting state ${node.id}</h3><p class="code">${escapeHtml(node.pair)}</p><p><b>Module summands:</b><br>${moduleButtons(node.modules)}</p><p><b>Shifted projectives:</b><br>${node.shifted.length?node.shifted.map(i=>`P${i}[1]`).join(", "):"–"}</p><p><b>Fac(M):</b><br>${moduleButtons(node.fac)}</p><p class="tiny">${node.fac_size} of the 19 indecomposables.${node.top?" This is mod Λ.":""}${node.bottom?" This is {0}.":""}</p>`;else{window.showClassRepresentative(node.id);const special=node.special.length?node.special.map(value=>({G:"[G]",Gprime:"[G′]",H:"[H]",Gmax:"[Gmax]"})[value]).join(", "):"none",chain=node.representative.map(id=>stateById.get(id).pair).join(" → "),classCount=`${node.chain_count} maximal green sequence${node.chain_count===1?"":"s"} in this square class`;this.details.innerHTML=`<div class="loaded-message"><h3>Representative of [C${node.id}] loaded</h3><p><b>${node.length} arrows</b> · ${classCount}</p></div><button class="action" type="button" onclick="viewClassRepresentative()">View highlighted path in Section 2</button><p><b>Special designation:</b> ${special}<br><b>Reachable from [G]:</b> ${node.reachable_from_G?"yes":"no"}<br><b>Reaches [Gmax]:</b> ${node.reaches_Gmax?"yes":"no"}</p><p><b>Two-term-silting summands:</b></p><p class="code">${escapeHtml(node.summands.join(", "))}</p><details class="exact-chain"><summary>Show exact representative</summary><p class="code">${escapeHtml(chain)}</p></details>`;}}''',
        "immediate class representative loading",
    )

    template = replace_template_fragment(
        template,
        r'''  showCustomChain(chain,label){this.customChain=chain.slice();const option=this.selector.querySelector('option[value="custom"]');option.hidden=false;option.textContent=label;this.selector.value="custom";this.updateHighlights();this.details.innerHTML=`<h3>${escapeHtml(label)}</h3><p>This representative is highlighted in purple. The complete Hasse quiver remains visible around it.</p>`;}''',
        r'''  showCustomChain(chain,label){this.customChain=chain.slice();this.customChainName=label;const customLabel=document.getElementById("hasseCustomPathLabel"),customInput=customLabel.querySelector("input"),customText=customLabel.querySelector("span");customLabel.hidden=false;customText.textContent=label;for(const input of this.pathInputs)input.checked=false;customInput.checked=true;this.updateHighlights();this.details.innerHTML=`<h3>${escapeHtml(label)}</h3><p>This representative is highlighted in purple. The complete Hasse quiver remains visible around it. Use the path checkboxes to compare it with G, G′, H, or Gmax.</p>`;}''',
        "custom representative control",
    )

    template = replace_template_fragment(
        template,
        r'''const hasseView=new GraphView("hasse",{svg:"hasseGraph",wrap:"hasseWrap",tooltip:"hasseTooltip",details:"hasseDetails",labels:"hasseLabels",search:"hasseSearch",selector:"hassePath",reset:"hasseReset",fit:"hasseFit"});
const deformationView=new GraphView("deformation",{svg:"deformationGraph",wrap:"deformationWrap",tooltip:"deformationTooltip",details:"deformationDetails",labels:"deformationLabels",search:"deformationSearch",selector:"deformationReach",reset:"deformationReset",fit:"deformationFit"});''',
        r'''const hasseView=new GraphView("hasse",{svg:"hasseGraph",wrap:"hasseWrap",tooltip:"hasseTooltip",details:"hasseDetails",labels:"hasseLabels",search:"hasseSearch",searchStatus:"hasseSearchStatus",pathControls:"hassePathControls",pathStatus:"hassePathStatus",showPaths:"hasseShowPaths",clearPaths:"hasseClearPaths",reset:"hasseReset",fit:"hasseFit"});
const deformationView=new GraphView("deformation",{svg:"deformationGraph",wrap:"deformationWrap",tooltip:"deformationTooltip",details:"deformationDetails",labels:"deformationLabels",search:"deformationSearch",searchStatus:"deformationSearchStatus",selector:"deformationReach",reset:"deformationReset",fit:"deformationFit"});''',
        "GraphView construction",
    )

    template = replace_template_fragment(
        template,
        r'''window.showClassRepresentative=function(classId){const item=classById.get(classId);hasseView.showCustomChain(item.representative,`[C${classId}] representative`);document.getElementById("hasse").scrollIntoView({behavior:"smooth",block:"start"});};''',
        r'''window.showClassRepresentative=function(classId){const item=classById.get(classId);hasseView.showCustomChain(item.representative,`[C${classId}] representative`);};
window.viewClassRepresentative=function(){document.getElementById("hasse").scrollIntoView({behavior:"smooth",block:"start"});};''',
        "separate representative loading and navigation",
    )
    return template


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--certificate", type=Path, default=DEFAULT_CERTIFICATE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    data = build_data(args.certificate)
    encoded = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace(
        "</", "<\\/"
    )
    template = enhance_interactive_template(TEMPLATE_PATH.read_text(encoding="utf-8"))
    html = template.replace("__DATA__", encoded)
    require("__DATA__" not in html, "HTML data placeholder was not replaced")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(html, encoding="utf-8")
    print(
        json.dumps(
            {
                "status": "generated",
                "output": str(args.output),
                "bytes": len(html.encode("utf-8")),
                "counts": data["counts"],
                "special_classes": data["special_classes"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
