"""Exact active-defect and hereditary-corner exchange probe.

Run from the repository root:
  uv run python experiments/op-invariance/active_defect_corner_exchange_probe.py
"""
from __future__ import annotations

from collections import Counter, defaultdict, deque
from datetime import datetime
from fractions import Fraction
import json
from pathlib import Path
import sys

import networkx as nx

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))
sys.path.insert(0, str(ROOT / "experiments/faithful-coefficient"))

from faithful_orbit_graded_qpa import StratumMachine  # noqa: E402
from subcat.faithful_oracle import (  # noqa: E402
    FL1_CASES,
    oracle_program,
    parse_oracle,
    tau_orbits,
)
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402

OUT_JSON = ROOT / "data/op-invariance/active_defect_corner_exchange_probe.json"
OUT_MD = ROOT / "results/op-invariance/active_defect_corner_exchange_probe.md"
CASES = (
    "A3_zigzag",
    "D4_hereditary",
    "lollipop_r3",
    "comm_square",
    "crossing",
    "loop_two_exits",
    "star_tail",
)
HEREDITARY_BATCH = 128
ACTIVE_BATCH = 64
COMMAND = (
    "uv run python "
    "experiments/op-invariance/active_defect_corner_exchange_probe.py"
)
CONVENTIONS = (
    "Finite-dimensional right modules over GF(2), in canonical QPA oracle "
    "order. For R in the noninjective AR vertices, P_R=Proj union tau^-R. "
    "Heredity is tested by kernels of right add(P_R)-approximations. For "
    "L in Sub(P_R)-P_R, active Z are the simple contravariant-defect factors "
    "at tau^-Z of a universal left add(P_R)-approximation of L; splitting "
    "its redundant target summands gives the same defect as the minimal "
    "approximation. An edge "
    "R -> (R-Z) union {tau L} is retained only when Z is active and the "
    "target exact structure is hereditary. Masks and indices are zero-based."
)


def bits(value: int):
    while value:
        bit = value & -value
        yield bit.bit_length() - 1
        value ^= bit


def make_mask(items) -> int:
    return sum(1 << item for item in items)


def gap_rows(requests: list[list[int]]) -> str:
    return ",".join(
        "[" + ",".join(str(item + 1) for item in request) + "]"
        for request in requests
    )


def hereditary_program(config: dict, requests: list[list[int]]) -> str:
    base = oracle_program(config)
    marker = "\nQUIT;"
    extra = rf'''
HERED_REQUESTS := [{gap_rows(requests)}];;
testHereditary := function(rlist, tag)
  local selected, z, x, f, K, dec, N, idx;
  selected := ShallowCopy(projidx);
  for z in rlist do
    if IsInjectiveModule(mods[z]) then
      Error("R contains an injective vertex");
    fi;
    AddSet(selected, findidx(TrD(mods[z])));
  od;
  for x in [1..Length(mods)] do
    f := RightApproximationByAddM(List(selected, z -> mods[z]), mods[x]);
    if not IsSurjective(f) then
      Print("HERED ", tag, " 0 NONEPI ", x, "\n");
      return false;
    fi;
    K := Kernel(f);
    if Dimension(K) > 0 then
      dec := DecomposeModule(K);
      for N in dec do
        idx := findidx(N);
        if idx = 0 or not idx in selected then
          Print("HERED ", tag, " 0 WITNESS ", x, " ", idx, "\n");
          return false;
        fi;
      od;
    fi;
  od;
  Print("HERED ", tag, " 1\n");
  return true;
end;;
for j in [1..Length(HERED_REQUESTS)] do
  testHereditary(HERED_REQUESTS[j], j);
od;
'''
    return base.replace(marker, "\n" + extra + marker)


def active_program(
    config: dict, requests: list[tuple[list[int], int]]
) -> str:
    base = oracle_program(config)
    marker = "\nQUIT;"
    rows = ",".join(
        "[[" + ",".join(str(item + 1) for item in r) + f"],{ell + 1}]"
        for r, ell in requests
    )
    extra = rf'''
ACTIVE_REQUESTS := [{rows}];;
activeFactors := function(req, tag)
  local rlist, ell, selected, z, gens, approx, inclusions, u, c, N,
        endpoint, hn, hp, imagevectors, defectdim, active;
  rlist := req[1];
  ell := req[2];
  selected := ShallowCopy(projidx);
  for z in rlist do
    AddSet(selected, findidx(TrD(mods[z])));
  od;
  gens := Flat(List(selected, p -> HomOverAlgebra(mods[ell],mods[p])));
  approx := DirectSumOfQPAModules(List(gens, Range));
  inclusions := DirectSumInclusions(approx);
  u := Sum(List([1..Length(gens)], i -> gens[i]*inclusions[i]));
  if not IsInjective(u) then
    Print("ACTIVE ", tag, " NONMONO\n");
    return fail;
  fi;
  c := CoKernelProjection(u);
  N := Range(c);
  active := [];
  for z in rlist do
    endpoint := findidx(TrD(mods[z]));
    hn := HomOverAlgebra(mods[endpoint], N);
    hp := HomOverAlgebra(mods[endpoint], Source(c));
    imagevectors := List(hp * c,
      h -> Flat(MatricesOfPathAlgebraMatModuleHomomorphism(h)));
    if Length(imagevectors) = 0 then
      defectdim := Length(hn);
    else
      defectdim := Length(hn) - RankMat(imagevectors);
    fi;
    if defectdim > 0 then
      Add(active, z);
    fi;
  od;
  Print("ACTIVE ", tag, " Z ",
        JoinStringsWithSeparator(List(active,String),","), "\n");
  return active;
end;;
for j in [1..Length(ACTIVE_REQUESTS)] do
  activeFactors(ACTIVE_REQUESTS[j], j);
od;
'''
    return base.replace(marker, "\n" + extra + marker)


def parse_heredity(output: str, requests: list[list[int]]):
    verdict = {}
    for line in output.replace("\\\n", "").splitlines():
        if not line.startswith("HERED "):
            continue
        parts = line.split()
        tag = int(parts[1]) - 1
        ok = bool(int(parts[2]))
        record = {"hereditary": ok}
        if not ok:
            record["failure"] = parts[3]
            if parts[3] == "WITNESS":
                record["target"] = int(parts[4]) - 1
                record["kernel_summand"] = int(parts[5]) - 1
        verdict[tag] = record
    if len(verdict) != len(requests):
        raise AssertionError(("heredity parse", len(verdict), len(requests)))
    by_mask = {
        make_mask(requests[tag]): verdict[tag]
        for tag in range(len(requests))
    }
    hereditary = {
        state for state, record in by_mask.items() if record["hereditary"]
    }
    return hereditary, by_mask


def parse_active(output: str, requests: list[tuple[list[int], int]]):
    verdict = {}
    nonmonic = []
    for line in output.replace("\\\n", "").splitlines():
        if not line.startswith("ACTIVE "):
            continue
        parts = line.split()
        tag = int(parts[1]) - 1
        if parts[2] == "NONMONO":
            nonmonic.append(tag)
            continue
        pos = parts.index("Z") + 1
        text = parts[pos] if pos < len(parts) else ""
        verdict[tag] = {int(item) - 1 for item in text.split(",") if item}
    if nonmonic or len(verdict) != len(requests):
        raise AssertionError(("active parse", len(verdict), len(requests), nonmonic))
    return {
        (make_mask(r), ell): verdict[tag]
        for tag, (r, ell) in enumerate(requests)
    }


def batches(items, size):
    for start in range(0, len(items), size):
        yield items[start:start + size]


def matrix_ranks(rows: list[list[Fraction]], nvar: int) -> tuple[int, int]:
    """Exact ranks of a coefficient matrix and its augmentation."""
    matrix = [row[:] for row in rows]
    pivot = 0
    pivot_columns = []
    for col in range(nvar + 1):
        hit = next(
            (row for row in range(pivot, len(matrix)) if matrix[row][col]),
            None,
        )
        if hit is None:
            continue
        matrix[pivot], matrix[hit] = matrix[hit], matrix[pivot]
        scale = matrix[pivot][col]
        matrix[pivot] = [entry / scale for entry in matrix[pivot]]
        for row in range(len(matrix)):
            if row != pivot and matrix[row][col]:
                scale = matrix[row][col]
                matrix[row] = [
                    left - scale * right
                    for left, right in zip(matrix[row], matrix[pivot])
                ]
        pivot_columns.append(col)
        pivot += 1
    coefficient_rank = sum(col < nvar for col in pivot_columns)
    augmented_rank = len(pivot_columns)
    return coefficient_rank, augmented_rank


def componentwise_coordinate_duality(
    omega: list[int], components: list[set[int]], qstates: set[int],
    sstates: set[int]
):
    """Find a coordinate relabelling carrying Q to S inside each component."""
    graphs = []
    for boundary in (qstates, sstates):
        graph = nx.Graph()
        for vertex in omega:
            graph.add_node(("element", vertex), color=("element",))
        for component_index, component in enumerate(components):
            for position, mask in enumerate(sorted(component & boundary)):
                node = ("state", component_index, position)
                graph.add_node(
                    node,
                    color=("state", component_index, mask.bit_count()),
                )
                for vertex in bits(mask):
                    graph.add_edge(("element", vertex), node)
        graphs.append(graph)
    matcher = nx.algorithms.isomorphism.GraphMatcher(
        graphs[0], graphs[1],
        node_match=lambda left, right: left["color"] == right["color"],
    )
    if not matcher.is_isomorphic():
        return None
    return {
        vertex: matcher.mapping[("element", vertex)][1]
        for vertex in omega
    }


def reachable_sinks(source, edges, sinks):
    seen = {source}
    todo = [source]
    found = set()
    while todo:
        state = todo.pop()
        if state in sinks:
            found.add(state)
        for target in edges[state]:
            if target not in seen:
                seen.add(target)
                todo.append(target)
    return found


def path_to(source, sink, edges, labels):
    parent = {source: None}
    todo = deque([source])
    while todo and sink not in parent:
        state = todo.popleft()
        for target in sorted(edges[state]):
            if target not in parent:
                parent[target] = state
                todo.append(target)
    pairs = []
    state = sink
    while parent[state] is not None:
        pairs.append((parent[state], state))
        state = parent[state]
    pairs.reverse()
    answer = []
    for left, right in pairs:
        ell, z = min(labels[(left, right)])
        answer.append({
            "from_mask": left,
            "from_R": list(bits(left)),
            "L": ell,
            "Z": z,
            "to_mask": right,
            "to_R": list(bits(right)),
        })
    return answer


def analyze_case(name: str) -> dict:
    config = FL1_CASES[name]
    status, output = run_gap_program(oracle_program(config), 580)
    if status != "ok":
        raise RuntimeError((name, "oracle", output[-3000:]))
    parsed = parse_oracle(output)
    machine = StratumMachine(parsed)
    n = machine.n
    inj = make_mask(parsed["injectives"])
    proj = make_mask(parsed["projectives"])
    omega = [item for item in range(n) if item not in parsed["injectives"]]
    hrequests = [
        [omega[j] for j in range(len(omega)) if choice >> j & 1]
        for choice in range(1 << len(omega))
    ]
    hereditary = set()
    hrecords = {}
    for batch_index, batch in enumerate(batches(hrequests, HEREDITARY_BATCH)):
        status, output = run_gap_program(
            hereditary_program(config, batch), 1800
        )
        if status != "ok":
            raise RuntimeError(
                (name, "heredity", batch_index, output[-5000:])
            )
        batch_hereditary, batch_records = parse_heredity(output, batch)
        hereditary.update(batch_hereditary)
        hrecords.update(batch_records)

    tau = parsed["tau"]
    tau_minus = parsed["tau_minus"]

    def p_boundary(r: int) -> int:
        return proj | make_mask(tau_minus[z] for z in bits(r))

    def sdefect(r: int) -> int:
        p = p_boundary(r)
        return (machine.s_close(p) & ~p).bit_count()

    qstates = {
        r for r in hereditary
        if machine.q_close(inj | r) == inj | r
    }
    sstates = {r for r in hereditary if sdefect(r) == 0}

    arequests = []
    for r in sorted(hereditary):
        p = p_boundary(r)
        for ell in bits(machine.s_close(p) & ~p):
            arequests.append((list(bits(r)), ell))
    active = {}
    for batch_index, batch in enumerate(batches(arequests, ACTIVE_BATCH)):
        status, output = run_gap_program(active_program(config, batch), 1800)
        if status != "ok":
            raise RuntimeError(
                (name, "active", batch_index, output[-5000:])
            )
        active.update(parse_active(output, batch))

    edges = defaultdict(set)
    labels = defaultdict(set)
    active_candidate_labels = 0
    formal_hereditary_labels = 0
    legal_edge_labels = 0
    for (r, ell), active_z in active.items():
        image = tau[ell]
        for z in bits(r):
            if z == image:
                continue
            target = (r & ~(1 << z)) | (1 << image)
            if target in hereditary:
                formal_hereditary_labels += 1
            if z not in active_z:
                continue
            active_candidate_labels += 1
            if target in hereditary:
                legal_edge_labels += 1
                edges[r].add(target)
                labels[(r, target)].add((ell, z))

    neighbors = defaultdict(set)
    for source, targets in edges.items():
        for target in targets:
            neighbors[source].add(target)
            neighbors[target].add(source)
    unseen = set(hereditary)
    components = []
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        comp = {root}
        todo = [root]
        while todo:
            state = todo.pop()
            for target in sorted(neighbors[state] & unseen):
                unseen.remove(target)
                comp.add(target)
                todo.append(target)
        components.append(comp)

    component_rows = []
    for comp in components:
        qprofile = Counter(r.bit_count() for r in comp & qstates)
        sprofile = Counter(r.bit_count() for r in comp & sstates)
        component_rows.append({
            "size": len(comp),
            "min_mask": min(comp),
            "masks": sorted(comp),
            "q_masks": sorted(comp & qstates),
            "s_masks": sorted(comp & sstates),
            "q_profile": dict(sorted(qprofile.items())),
            "s_profile": dict(sorted(sprofile.items())),
            "balanced": qprofile == sprofile,
        })

    incoming = defaultdict(set)
    for source, targets in edges.items():
        for target in targets:
            incoming[target].add(source)
    divergence_mismatches = []
    label_divergence_mismatches = []
    for state in sorted(hereditary):
        boundary = int(state in qstates) - int(state in sstates)
        ordinary = len(edges[state]) - len(incoming[state])
        label_out = sum(len(labels[(state, target)]) for target in edges[state])
        label_in = sum(len(labels[(source, state)]) for source in incoming[state])
        if ordinary != boundary:
            divergence_mismatches.append({
                "mask": state,
                "R": list(bits(state)),
                "boundary": boundary,
                "out_degree": len(edges[state]),
                "in_degree": len(incoming[state]),
            })
        if label_out - label_in != boundary:
            label_divergence_mismatches.append({
                "mask": state,
                "R": list(bits(state)),
                "boundary": boundary,
                "out_labels": label_out,
                "in_labels": label_in,
            })

    pair_types = sorted({
        (z, tau[ell])
        for edge_labels in labels.values() for ell, z in edge_labels
    })
    pair_index = {pair: index for index, pair in enumerate(pair_types)}
    endpoint_index = {vertex: index for index, vertex in enumerate(omega)}
    pair_rows = []
    endpoint_rows = []
    for state in sorted(hereditary):
        boundary = int(state in qstates) - int(state in sstates)
        pair_row = [Fraction(0) for _ in pair_types]
        endpoint_row = [Fraction(0) for _ in omega]
        for (source, target), edge_labels in labels.items():
            sign = 1 if source == state else (-1 if target == state else 0)
            if not sign:
                continue
            for ell, z in edge_labels:
                image = tau[ell]
                pair_row[pair_index[(z, image)]] += sign
                endpoint_row[endpoint_index[image]] += sign
                endpoint_row[endpoint_index[z]] -= sign
        pair_rows.append(pair_row + [Fraction(boundary)])
        endpoint_rows.append(endpoint_row + [Fraction(boundary)])
    pair_rank, pair_augmented_rank = matrix_ranks(pair_rows, len(pair_types))
    endpoint_rank, endpoint_augmented_rank = matrix_ranks(
        endpoint_rows, len(omega)
    )

    component_of = {
        state: index
        for index, component in enumerate(components) for state in component
    }
    reflection = {}
    truncated_orbits = []
    injective_set = set(parsed["injectives"])
    for orbit in tau_orbits(parsed):
        truncated = [vertex for vertex in orbit if vertex not in injective_set]
        if truncated:
            truncated_orbits.append(truncated)
            reflection.update(zip(truncated, reversed(truncated)))

    def reflect(mask):
        return make_mask(reflection[vertex] for vertex in bits(mask))

    reflection_h = {reflect(state) for state in hereditary} == hereditary
    reflection_qs = {reflect(state) for state in qstates} == sstates
    reflection_componentwise = all(
        reflect(state) in hereditary
        and component_of[reflect(state)] == component_of[state]
        for state in hereditary
    )
    directed_edges = set(labels)
    undirected_edges = {frozenset((source, target)) for source, target in labels}
    reflection_edge_automorphism = reflection_h and all(
        frozenset((reflect(source), reflect(target))) in undirected_edges
        for source, target in labels
    )
    reflection_edge_antiautomorphism = reflection_h and all(
        (reflect(target), reflect(source)) in directed_edges
        for source, target in labels
    )
    coordinate_duality = componentwise_coordinate_duality(
        omega, components, qstates, sstates
    )

    q_normals = {r: reachable_sinks(r, edges, sstates) for r in qstates}
    q_no_sink = {r for r, sinks in q_normals.items() if not sinks}
    q_multi = {r: sinks for r, sinks in q_normals.items() if len(sinks) > 1}
    non_s_no_edge = {r for r in hereditary - sstates if not edges[r]}
    descending = defaultdict(set)
    for source, targets in edges.items():
        for target in targets:
            if sdefect(target) < sdefect(source):
                descending[source].add(target)
    q_desc_normals = {
        r: reachable_sinks(r, descending, sstates) for r in qstates
    }

    certificates = {}
    if name == "lollipop_r3":
        source = make_mask([4, 5])
        candidates = []
        for ell in (4, 5):
            for z in sorted(active[(source, ell)]):
                target = (source & ~(1 << z)) | (1 << tau[ell])
                candidates.append({
                    "L": ell,
                    "Z": z,
                    "target_mask": target,
                    "target_R": list(bits(target)),
                    **hrecords[target],
                })
        sinkset = reachable_sinks(source, edges, sstates)
        certificates["fixed_source"] = {
            "source_mask": source,
            "source_R": list(bits(source)),
            "active_candidates": candidates,
            "reachable_S_masks": sorted(sinkset),
            "paths": [
                path_to(source, sink, edges, labels)
                for sink in sorted(sinkset)
            ],
        }
    if name == "comm_square":
        source = make_mask([7, 10])
        sinkset = reachable_sinks(source, edges, sstates)
        certificates["nonconfluent_source"] = {
            "source_mask": source,
            "source_R": list(bits(source)),
            "reachable_S_masks": sorted(sinkset),
            "reachable_S_R": [list(bits(sink)) for sink in sorted(sinkset)],
            "paths": [
                path_to(source, sink, edges, labels)
                for sink in sorted(sinkset)
            ],
        }

    unique_edges = sum(len(targets) for targets in edges.values())
    return {
        "case": name,
        "n": n,
        "dimensions": parsed["dimensions"],
        "projectives": parsed["projectives"],
        "injectives": parsed["injectives"],
        "tau": {str(k): v for k, v in sorted(tau.items())},
        "tau_minus": {str(k): v for k, v in sorted(tau_minus.items())},
        "omega_size": len(omega),
        "hereditary_count": len(hereditary),
        "hereditary_masks": sorted(hereditary),
        "boolean_states_tested": len(hrequests),
        "quotient_boundary_count": len(qstates),
        "submodule_boundary_count": len(sstates),
        "active_requests": len(arequests),
        "active_candidate_labels": active_candidate_labels,
        "formal_hereditary_labels": formal_hereditary_labels,
        "legal_active_edge_labels": legal_edge_labels,
        "legal_active_unique_edges": unique_edges,
        "legal_active_undirected_edges": len(undirected_edges),
        "undirected_components": len(components),
        "undirected_forest": (
            len(undirected_edges) == len(hereditary) - len(components)
        ),
        "unbalanced_component_count": sum(
            not row["balanced"] for row in component_rows
        ),
        "quotient_boundary_masks": sorted(qstates),
        "submodule_boundary_masks": sorted(sstates),
        "components": component_rows,
        "ordinary_divergence_mismatch_count": len(divergence_mismatches),
        "ordinary_divergence_first_mismatch": (
            divergence_mismatches[0] if divergence_mismatches else None
        ),
        "label_divergence_mismatch_count": len(label_divergence_mismatches),
        "label_divergence_first_mismatch": (
            label_divergence_mismatches[0]
            if label_divergence_mismatches else None
        ),
        "pair_type_divergence": {
            "pair_types": [list(pair) for pair in pair_types],
            "variables": len(pair_types),
            "coefficient_rank": pair_rank,
            "augmented_rank": pair_augmented_rank,
            "consistent": pair_rank == pair_augmented_rank,
        },
        "endpoint_gradient_divergence": {
            "variables": len(omega),
            "coefficient_rank": endpoint_rank,
            "augmented_rank": endpoint_augmented_rank,
            "consistent": endpoint_rank == endpoint_augmented_rank,
        },
        "truncated_tau_orbits": truncated_orbits,
        "endpoint_reflection": {
            "permutation": {str(k): v for k, v in sorted(reflection.items())},
            "preserves_hereditary_locus": reflection_h,
            "maps_Q_to_S": reflection_qs,
            "preserves_each_component": reflection_componentwise,
            "undirected_edge_automorphism": reflection_edge_automorphism,
            "directed_edge_antiautomorphism": reflection_edge_antiautomorphism,
        },
        "componentwise_coordinate_duality": (
            {str(k): v for k, v in sorted(coordinate_duality.items())}
            if coordinate_duality is not None else None
        ),
        "legal_edges": [
            {
                "source_mask": source,
                "target_mask": target,
                "labels": [
                    {"L": ell, "Z": z, "inserted": tau[ell]}
                    for ell, z in sorted(labels[(source, target)])
                ],
            }
            for source, target in sorted(labels)
        ],
        "non_S_states_without_legal_edge": sorted(non_s_no_edge),
        "Q_states_without_S_normal": sorted(q_no_sink),
        "Q_states_with_multiple_S_normals": {
            str(r): sorted(sinks) for r, sinks in sorted(q_multi.items())
        },
        "Q_states_without_defect_decreasing_S_path": sorted(
            r for r, sinks in q_desc_normals.items() if not sinks
        ),
        "certificates": certificates,
    }


def render_markdown(payload: dict) -> str:
    lines = [
        "# Active-defect corner-exchange probe",
        "",
        f"Date: {payload['date']}",
        "",
        f"Command: {payload['command']}",
        "",
        payload["conventions"],
        "",
        "## Summary",
        "",
        "| case | H / Boolean | Q / S | edges | components | unbalanced | "
        "Q no S | Q multi-S | reflection Q->S | coordinate duality |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---|---|",
    ]
    for row in payload["cases"]:
        lines.append(
            f"| {row['case']} | {row['hereditary_count']} / "
            f"{row['boolean_states_tested']} | "
            f"{row['quotient_boundary_count']} / "
            f"{row['submodule_boundary_count']} | "
            f"{row['legal_active_unique_edges']} | "
            f"{row['undirected_components']} | "
            f"{row['unbalanced_component_count']} | "
            f"{len(row['Q_states_without_S_normal'])} | "
            f"{len(row['Q_states_with_multiple_S_normals'])} | "
            f"{row['endpoint_reflection']['maps_Q_to_S']} | "
            f"{row['componentwise_coordinate_duality'] is not None} |"
        )
    lines.extend([
        "",
        "Every displayed active component is rankwise Q/S-balanced and every "
        "Q state reaches at least one S state. This is exact evidence over "
        "GF(2), not a proof of a universal component theorem. Nonconfluence "
        "persists on the commutative square and crossing.",
        "",
        "## Divergence tests",
        "",
        "| case | raw mismatches | label mismatches | pair-type rank | "
        "pair flow | endpoint-gradient rank | endpoint flow |",
        "|---|---:|---:|---:|---|---:|---|",
    ])
    for row in payload["cases"]:
        pair = row["pair_type_divergence"]
        endpoint = row["endpoint_gradient_divergence"]
        lines.append(
            f"| {row['case']} | "
            f"{row['ordinary_divergence_mismatch_count']} | "
            f"{row['label_divergence_mismatch_count']} | "
            f"{pair['coefficient_rank']} / {pair['augmented_rank']} | "
            f"{pair['consistent']} | "
            f"{endpoint['coefficient_rank']} / "
            f"{endpoint['augmented_rank']} | {endpoint['consistent']} |"
        )
    lines.extend([
        "",
        "The pair-type ansatz gives one rational weight to each ordered "
        "exchange type (removed Z, inserted tau L). The endpoint-gradient "
        "ansatz restricts that weight to a_inserted-a_removed. A strict rank "
        "increase after adjoining the Q-minus-S column is an exact "
        "inconsistency certificate. These failures exclude the two natural "
        "local degree formulas, not every possible context-dependent flow.",
        "",
        "## Endpoint reflection and coordinate symmetry",
        "",
        "| case | truncated tau strings | reflection H | reflection Q->S | "
        "reflection componentwise | any componentwise coordinate duality |",
        "|---|---|---|---|---|---|",
    ])
    for row in payload["cases"]:
        reflection = row["endpoint_reflection"]
        lines.append(
            f"| {row['case']} | {row['truncated_tau_orbits']} | "
            f"{reflection['preserves_hereditary_locus']} | "
            f"{reflection['maps_Q_to_S']} | "
            f"{reflection['preserves_each_component']} | "
            f"{row['componentwise_coordinate_duality'] is not None} |"
        )
    lines.extend([
        "",
        "Endpoint reflection reverses each AR tau-string after its injective "
        "endpoint is deleted. It explains the lollipop, commutative-square, "
        "and crossing component balances, but it fails on D4, loop-two-exits, "
        "and star-tail. On those asymmetric controls the full incidence-graph "
        "isomorphism test finds no coordinate permutation carrying Q states "
        "to S states inside each component. Thus coordinate symmetry is not "
        "the general explanation for the observed balance.",
        "",
        "## Lollipop certificate",
        "",
    ])
    lollipop = next(
        row for row in payload["cases"] if row["case"] == "lollipop_r3"
    )
    cert = lollipop["certificates"]["fixed_source"]
    lines.append(f"Source R={cert['source_R']}. Active candidate swaps:")
    lines.append("")
    for candidate in cert["active_candidates"]:
        suffix = ""
        if not candidate["hereditary"] and candidate["failure"] == "WITNESS":
            suffix = (
                f"; failure target module {candidate['target']}, "
                f"kernel summand {candidate['kernel_summand']}"
            )
        lines.append(
            f"- L={candidate['L']}, Z={candidate['Z']} gives "
            f"R'={candidate['target_R']}; hereditary="
            f"{candidate['hereditary']}{suffix}."
        )
    lines.extend([
        "",
        "Both active choices for fixed L=4 are nonhereditary, whereas "
        "L=5,Z=5 is legal.",
        "",
        "## Commutative-square nonconfluence",
        "",
    ])
    square = next(
        row for row in payload["cases"] if row["case"] == "comm_square"
    )
    cert = square["certificates"]["nonconfluent_source"]
    lines.append(
        f"The Q source R={cert['source_R']} reaches distinct S normals "
        f"{cert['reachable_S_R']}."
    )
    lines.append("")
    for path in cert["paths"]:
        state_text = " -> ".join(
            [str(path[0]["from_R"])] + [str(edge["to_R"]) for edge in path]
        )
        label_text = ", ".join(
            f"(L={edge['L']},Z={edge['Z']})" for edge in path
        )
        lines.append(f"- {state_text}; labels {label_text}.")
    lines.extend([
        "",
        "## Exactness and scope",
        "",
        "QPA constructs right add(P_R)-approximations of all indecomposables. "
        "They are epic because P_R contains the ambient projectives; heredity "
        "is equivalent to every kernel summand lying in P_R. For activity, "
        "the script uses the universal evaluation map from L to copies of "
        "the indecomposables of P_R. It is a left approximation; after "
        "splitting redundant target summands it is the minimal left "
        "approximation plus a zero component. The same summands split from "
        "the cokernel, so the contravariant defect is unchanged. Its active "
        "S_Z multiplicity is "
        "the cokernel rank of Hom(tau^-Z,P0) -> Hom(tau^-Z,N). The graph uses "
        "both this factor test and a separately recomputed hereditary target.",
        "",
        "Scope: exactly the seven displayed GF(2) controls. Component balance "
        "and Q-to-S reachability remain computational observations. The "
        "lollipop legality failure and commutative-square nonconfluence are "
        "the certified negative statements already isolated above.",
    ])
    return "\n".join(lines) + "\n"


def main() -> None:
    rows = [analyze_case(name) for name in CASES]
    payload = {
        "name": "active-defect corner-exchange probe",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": list(CASES),
        "cases": rows,
        "checks": {
            "boundary_counts_match": all(
                row["quotient_boundary_count"]
                == row["submodule_boundary_count"]
                for row in rows
            ),
            "all_Q_reach_some_S": all(
                not row["Q_states_without_S_normal"] for row in rows
            ),
            "all_components_rankwise_balanced": all(
                not row["unbalanced_component_count"] for row in rows
            ),
            "lollipop_fixed_L_all_active_fail": all(
                not item["hereditary"]
                for item in next(
                    row for row in rows if row["case"] == "lollipop_r3"
                )["certificates"]["fixed_source"][
                    "active_candidates"
                ]
                if item["L"] == 4
            ),
            "comm_square_nonconfluent": len(
                next(
                    row for row in rows if row["case"] == "comm_square"
                )["certificates"]["nonconfluent_source"][
                    "reachable_S_masks"
                ]
            ) > 1,
        },
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUT_MD.write_text(render_markdown(payload))
    print(json.dumps({
        "output_json": str(OUT_JSON),
        "output_markdown": str(OUT_MD),
        "checks": payload["checks"],
        "summaries": [
            {
                "case": row["case"],
                "H": row["hereditary_count"],
                "Q": row["quotient_boundary_count"],
                "S": row["submodule_boundary_count"],
                "edges": row["legal_active_unique_edges"],
                "components": row["undirected_components"],
                "multiple_normals": len(
                    row["Q_states_with_multiple_S_normals"]
                ),
            }
            for row in rows
        ],
    }, indent=2))


if __name__ == "__main__":
    main()
