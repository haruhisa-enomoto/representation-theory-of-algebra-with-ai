"""Audit the one-object long-approximation pivot on two fixed GF(2) controls.

This reconstructs only the asymmetric four-vertex Nakayama algebra and the
commutative diamond named in the raw long-pivot proposal.  Heredity is tested
by all right-approximation kernels.  A pivot removes ``tau^- Z`` from the
relative projective wall, approximates it by the complementary wall, and
uses the unique new basic kernel summand ``L``.  Edges are retained exactly
when the target is hereditary, ``Z`` lies in the target quotient hull, and
at least one of the two hull inclusions is strict.
"""
from __future__ import annotations

from collections import Counter, defaultdict, deque
from datetime import datetime
from itertools import combinations
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))
from subcat.faithful_oracle import oracle_program, parse_oracle  # noqa: E402
from subcat.qpa_closure import closure_families  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


OUTPUT_JSON = ROOT / "data/op-invariance/long_approximation_pivot_audit.json"
OUTPUT_MD = ROOT / "results/op-invariance/long_approximation_pivot_audit.md"
COMMAND = "uv run python experiments/op-invariance/long_approximation_pivot_audit.py"

CASES = {
    "asymmetric_nakayama": {
        "vertices": ["0", "1", "2", "3"],
        "arrows": [("a", "0", "1"), ("b", "1", "2"), ("c", "2", "3")],
        "mono": [["a", "b"]],
        "bi": [],
    },
    "commutative_diamond": {
        "vertices": ["0", "1", "2", "3"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "0", "2"),
            ("c", "1", "3"),
            ("d", "2", "3"),
        ],
        "mono": [],
        "bi": [(["a", "c"], ["b", "d"])],
    },
    "targeted_a3_line": {
        "vertices": ["0", "1", "2"],
        "arrows": [("a", "0", "1"), ("b", "1", "2")],
        "mono": [],
        "bi": [],
    },
    "targeted_a3_fork": {
        "vertices": ["0", "1", "2"],
        "arrows": [("a", "0", "1"), ("b", "2", "1")],
        "mono": [],
        "bi": [],
    },
    "targeted_lollipop": {
        "vertices": ["0", "1"],
        "arrows": [("a", "0", "1"), ("x", "1", "1")],
        "mono": [["a", "x"], ["x", "x", "x"]],
        "bi": [],
    },
}


def bits(mask: int):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def make_mask(vertices) -> int:
    return sum(1 << vertex for vertex in vertices)


def closure_in_family(family: set[frozenset[int]], seed_mask: int) -> int:
    seed = frozenset(bits(seed_mask))
    candidates = [closed for closed in family if seed <= closed]
    if not candidates:
        raise AssertionError("the full module set must be closed")
    return make_mask(frozenset.intersection(*candidates))


def gap_list(vertices: list[int]) -> str:
    return "[" + ",".join(str(vertex + 1) for vertex in vertices) + "]"


def audit_program(
    config: dict,
    hereditary_requests,
    pivot_requests,
    cross_requests,
    block_requests,
) -> str:
    base = oracle_program(config)
    marker = "\nQUIT;"
    hered_rows = ",".join(gap_list(row) for row in hereditary_requests)
    pivot_rows = ",".join(
        "[" + gap_list(row) + f",{z + 1}]" for row, z in pivot_requests
    )
    cross_rows = ",".join(
        "[" + gap_list(row) + f",{left + 1},{right + 1}]"
        for row, left, right in cross_requests
    )
    block_rows = ",".join(
        "[" + gap_list(row) + "," + gap_list(list(removed)) + "]"
        for row, removed in block_requests
    )
    extra = rf'''
AUDIT_HERED := [{hered_rows}];;
AUDIT_PIVOT := [{pivot_rows}];;
AUDIT_CROSS := [{cross_rows}];;
AUDIT_BLOCK := [{block_rows}];;
auditHereditary := function(rlist, tag)
  local selected, z, x, f, K, dec, N, idx;
  selected := ShallowCopy(projidx);
  for z in rlist do
    AddSet(selected, findidx(TrD(mods[z])));
  od;
  for x in [1..Length(mods)] do
    f := RightApproximationByAddM(List(selected, z -> mods[z]), mods[x]);
    if not IsSurjective(f) then
      Print("LPHERED ", tag, " 0 NONEPI ", x, "\n");
      return false;
    fi;
    K := Kernel(f);
    if Dimension(K) > 0 then
      dec := DecomposeModule(K);
      for N in dec do
        idx := findidx(N);
        if idx = 0 or not idx in selected then
          Print("LPHERED ", tag, " 0 WITNESS ", x, " ", idx, "\n");
          return false;
        fi;
      od;
    fi;
  od;
  Print("LPHERED ", tag, " 1\n");
  return true;
end;;
auditPivot := function(req, tag)
  local rlist, removed, selected, z, qidx, f, K, dec, indices, sourceindices;
  rlist := req[1];
  removed := req[2];
  selected := ShallowCopy(projidx);
  for z in rlist do
    if z <> removed then
      AddSet(selected, findidx(TrD(mods[z])));
    fi;
  od;
  qidx := findidx(TrD(mods[removed]));
  f := RightApproximationByAddM(List(selected, z -> mods[z]), mods[qidx]);
  if not IsSurjective(f) then
    Print("LPPIVOT ", tag, " NONEPI\n");
    return fail;
  fi;
  K := Kernel(f);
  sourceindices := List(DecomposeModule(Source(f)), findidx);
  indices := [];
  if Dimension(K) > 0 then
    dec := DecomposeModule(K);
    indices := List(dec, findidx);
  fi;
  Print("LPPIVOT ", tag, " Q ", qidx, " B");
  for z in sourceindices do Print(" ", z); od;
  Print(" K");
  for z in indices do Print(" ", z); od;
  Print("\n");
  return true;
end;;
factorRanks := function(L, f)
  local full, through, fullrank, throughrank;
  full := List(HomOverAlgebra(L, Range(f)),
               h -> Flat(MatricesOfPathAlgebraMatModuleHomomorphism(h)));
  through := List(HomOverAlgebra(L, Source(f)) * f,
                  h -> Flat(MatricesOfPathAlgebraMatModuleHomomorphism(h)));
  if Length(full) = 0 then fullrank := 0; else fullrank := RankMat(full); fi;
  if Length(through) = 0 then throughrank := 0;
  else throughrank := RankMat(through); fi;
  return [throughrank, fullrank];
end;;
crossPivotData := function(rlist, removed)
  local selected, z, qidx, f, K, indices, newsupport, sourceindices;
  selected := ShallowCopy(projidx);
  for z in rlist do
    if z <> removed then AddSet(selected, findidx(TrD(mods[z]))); fi;
  od;
  qidx := findidx(TrD(mods[removed]));
  f := RightApproximationByAddM(List(selected, z -> mods[z]), mods[qidx]);
  K := Kernel(f);
  indices := [];
  if Dimension(K) > 0 then indices := List(DecomposeModule(K), findidx); fi;
  newsupport := Filtered(Set(indices), z -> not z in selected);
  sourceindices := List(DecomposeModule(Source(f)), findidx);
  return [qidx, f, newsupport, sourceindices];
end;;
auditCross := function(req, tag)
  local rlist, left, right, dleft, dright, common, z,
        commonleft, commonright, ranksLR, ranksRL;
  rlist := req[1]; left := req[2]; right := req[3];
  dleft := crossPivotData(rlist, left);
  dright := crossPivotData(rlist, right);
  if Length(dleft[3]) <> 1 or Length(dright[3]) <> 1 then
    Print("LPCROSS ", tag, " INVALID\n");
    return fail;
  fi;
  common := ShallowCopy(projidx);
  for z in rlist do
    if z <> left and z <> right then AddSet(common, findidx(TrD(mods[z]))); fi;
  od;
  commonleft := ForAll(dleft[4], z -> z in common);
  commonright := ForAll(dright[4], z -> z in common);
  ranksLR := factorRanks(mods[dleft[3][1]], dright[2]);
  ranksRL := factorRanks(mods[dright[3][1]], dleft[2]);
  Print("LPCROSS ", tag,
        " L ", dleft[3][1], " R ", dright[3][1],
        " COMMON ", commonleft, " ", commonright,
        " LR ", ranksLR[1], " ", ranksLR[2],
        " RL ", ranksRL[1], " ", ranksRL[2], "\n");
  return true;
end;;
auditBlock := function(req, tag)
  local rlist, removed, selected, z, qindices, qsum, f, K, dec,
        indices, sourceindices;
  rlist := req[1];
  removed := req[2];
  selected := ShallowCopy(projidx);
  for z in rlist do
    if not z in removed then
      AddSet(selected, findidx(TrD(mods[z])));
    fi;
  od;
  qindices := List(removed, z -> findidx(TrD(mods[z])));
  qsum := DirectSumOfQPAModules(List(qindices, z -> mods[z]));
  f := RightApproximationByAddM(List(selected, z -> mods[z]), qsum);
  if not IsSurjective(f) then
    Print("LPBLOCK ", tag, " NONEPI\n");
    return fail;
  fi;
  K := Kernel(f);
  sourceindices := List(DecomposeModule(Source(f)), findidx);
  indices := [];
  if Dimension(K) > 0 then
    dec := DecomposeModule(K);
    indices := List(dec, findidx);
  fi;
  Print("LPBLOCK ", tag, " Q");
  for z in qindices do Print(" ", z); od;
  Print(" B");
  for z in sourceindices do Print(" ", z); od;
  Print(" K");
  for z in indices do Print(" ", z); od;
  Print("\n");
  return true;
end;;
for z in [1..Length(AUDIT_HERED)] do
  auditHereditary(AUDIT_HERED[z], z);
od;
for z in [1..Length(AUDIT_PIVOT)] do
  auditPivot(AUDIT_PIVOT[z], z);
od;
for z in [1..Length(AUDIT_CROSS)] do
  auditCross(AUDIT_CROSS[z], z);
od;
for z in [1..Length(AUDIT_BLOCK)] do
  auditBlock(AUDIT_BLOCK[z], z);
od;
'''
    return base.replace(marker, "\n" + extra + marker)


def parse_audit(
    output: str,
    hereditary_requests,
    pivot_requests,
    cross_requests,
    block_requests,
):
    hereditary = set()
    hered_records = {}
    pivot_records = {}
    cross_records = {}
    block_records = {}
    for line in output.replace("\\\n", "").splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "LPHERED":
            tag = int(parts[1]) - 1
            mask = make_mask(hereditary_requests[tag])
            ok = bool(int(parts[2]))
            record = {"hereditary": ok}
            if not ok:
                record["failure"] = parts[3]
                if parts[3] == "WITNESS":
                    record["target"] = int(parts[4]) - 1
                    record["kernel_summand"] = int(parts[5]) - 1
            hered_records[mask] = record
            if ok:
                hereditary.add(mask)
        elif parts[0] == "LPPIVOT":
            tag = int(parts[1]) - 1
            if parts[2] == "NONEPI":
                raise AssertionError(("non-epic complementary approximation", tag))
            qpos = parts.index("Q")
            bpos = parts.index("B")
            kpos = parts.index("K")
            pivot_records[tag] = {
                "removed_projective": int(parts[qpos + 1]) - 1,
                "approximation_source_summands": [
                    int(item) - 1 for item in parts[bpos + 1 : kpos]
                ],
                "kernel_summands": [int(item) - 1 for item in parts[kpos + 1 :]],
            }
        elif parts[0] == "LPCROSS":
            tag = int(parts[1]) - 1
            if parts[2] == "INVALID":
                cross_records[tag] = {"valid_kernel_supports": False}
                continue
            common_pos = parts.index("COMMON")
            lr_pos = parts.index("LR")
            rl_pos = parts.index("RL")
            cross_records[tag] = {
                "valid_kernel_supports": True,
                "left_L": int(parts[3]) - 1,
                "right_L": int(parts[5]) - 1,
                "left_approximation_in_common_core": parts[common_pos + 1] == "true",
                "right_approximation_in_common_core": parts[common_pos + 2] == "true",
                "Hom_left_L_through_right_approximation_rank": int(parts[lr_pos + 1]),
                "Hom_left_L_to_right_Q_rank": int(parts[lr_pos + 2]),
                "Hom_right_L_through_left_approximation_rank": int(parts[rl_pos + 1]),
                "Hom_right_L_to_left_Q_rank": int(parts[rl_pos + 2]),
            }
        elif parts[0] == "LPBLOCK":
            tag = int(parts[1]) - 1
            if parts[2] == "NONEPI":
                raise AssertionError(("non-epic complementary block approximation", tag))
            qpos = parts.index("Q")
            bpos = parts.index("B")
            kpos = parts.index("K")
            block_records[tag] = {
                "removed_projectives": [
                    int(item) - 1 for item in parts[qpos + 1 : bpos]
                ],
                "approximation_source_summands": [
                    int(item) - 1 for item in parts[bpos + 1 : kpos]
                ],
                "kernel_summands": [int(item) - 1 for item in parts[kpos + 1 :]],
            }
    if len(hered_records) != len(hereditary_requests):
        raise AssertionError(("heredity parse", len(hered_records), len(hereditary_requests)))
    if len(pivot_records) != len(pivot_requests):
        raise AssertionError(("pivot parse", len(pivot_records), len(pivot_requests)))
    if len(cross_records) != len(cross_requests):
        raise AssertionError(("cross parse", len(cross_records), len(cross_requests)))
    if len(block_records) != len(block_requests):
        raise AssertionError(("block parse", len(block_records), len(block_requests)))
    return hereditary, hered_records, pivot_records, cross_records, block_records


def components(vertices: set[int], outgoing: dict[int, set[int]]):
    neighbors = defaultdict(set)
    for source, targets in outgoing.items():
        for target in targets:
            neighbors[source].add(target)
            neighbors[target].add(source)
    unseen = set(vertices)
    result = []
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        component = {root}
        todo = [root]
        while todo:
            source = todo.pop()
            for target in sorted(neighbors[source] & unseen):
                unseen.remove(target)
                component.add(target)
                todo.append(target)
        result.append(component)
    return result


def boundary_graph_summary(vertices, outgoing, qstates, sstates):
    incoming = defaultdict(set)
    for source, targets in outgoing.items():
        for target in targets:
            incoming[target].add(source)
    comps = components(vertices, outgoing)
    component_of = {
        state: index
        for index, component in enumerate(comps)
        for state in component
    }
    rows = []
    for component in comps:
        sources = sorted(state for state in component if not incoming[state])
        sinks = sorted(state for state in component if not outgoing[state])
        q_here = sorted(component & qstates)
        s_here = sorted(component & sstates)
        rows.append({
            "masks": sorted(component),
            "sources": sources,
            "sinks": sinks,
            "quotient_boundary": q_here,
            "submodule_boundary": s_here,
            "boundary_uso_pattern": (
                (not q_here and not s_here)
                or (
                    len(q_here) == len(s_here) == 1
                    and q_here[0] in sources
                    and s_here[0] in sinks
                )
            ),
            "literal_unique_source_sink": len(sources) == len(sinks) == 1,
        })
    non_s_sinks = sorted(state for state in vertices - sstates if not outgoing[state])
    relevant_non_s_sinks = sorted(
        state
        for state in non_s_sinks
        if rows[component_of[state]]["quotient_boundary"]
        or rows[component_of[state]]["submodule_boundary"]
    )
    return {
        "directed_edges": sum(len(targets) for targets in outgoing.values()),
        "weak_components": len(comps),
        "component_rows": rows,
        "all_components_have_claimed_boundary_pattern": all(
            row["boundary_uso_pattern"] for row in rows
        ),
        "all_components_literal_USO": all(
            row["literal_unique_source_sink"] for row in rows
        ),
        "forward_complete_all_vertices": not non_s_sinks,
        "non_S_sinks": non_s_sinks,
        "forward_complete_boundary_relevant_components": not relevant_non_s_sinks,
        "non_S_sinks_in_boundary_relevant_components": relevant_non_s_sinks,
    }


def has_directed_cycle(vertices, outgoing) -> bool:
    color = {vertex: 0 for vertex in vertices}

    def visit(source):
        color[source] = 1
        for target in outgoing[source]:
            if color[target] == 1:
                return True
            if color[target] == 0 and visit(target):
                return True
        color[source] = 2
        return False

    return any(color[vertex] == 0 and visit(vertex) for vertex in sorted(vertices))


def path_to(source: int, target: int, outgoing, labels):
    parent = {source: None}
    todo = deque([source])
    while todo and target not in parent:
        state = todo.popleft()
        for nxt in sorted(outgoing[state]):
            if nxt not in parent:
                parent[nxt] = state
                todo.append(nxt)
    if target not in parent:
        return None
    pairs = []
    state = target
    while parent[state] is not None:
        pairs.append((parent[state], state))
        state = parent[state]
    pairs.reverse()
    return [
        {
            "from_R": list(bits(left)),
            "to_R": list(bits(right)),
            "labels": [dict(label) for label in sorted(labels[(left, right)], key=str)],
        }
        for left, right in pairs
    ]


def directed_distances(source: int, outgoing) -> dict[int, int]:
    distances = {source: 0}
    todo = deque([source])
    while todo:
        state = todo.popleft()
        for target in sorted(outgoing[state]):
            if target not in distances:
                distances[target] = distances[state] + 1
                todo.append(target)
    return distances


def rank_polynomial(states: set[int]) -> dict[str, int]:
    counts = Counter(state.bit_count() for state in states)
    return {str(rank): count for rank, count in sorted(counts.items())}


def module_rows(parsed: dict):
    return [
        {
            "index": index,
            **parsed["metadata"][index],
            "projective": index in parsed["projectives"],
            "injective": index in parsed["injectives"],
            "tau": parsed["tau"].get(index),
            "tau_minus": parsed["tau_minus"].get(index),
        }
        for index in range(len(parsed["dimensions"]))
    ]


def analyze_case(name: str, config: dict) -> dict:
    status, output = run_gap_program(oracle_program(config), 400)
    if status != "ok":
        raise RuntimeError((name, "oracle", output[-3000:]))
    parsed = parse_oracle(output)
    n = len(parsed["dimensions"])
    quotient_closed, submodule_closed = closure_families(
        n, parsed["dimensions"], parsed["images"]
    )
    inj_mask = make_mask(parsed["injectives"])
    proj_mask = make_mask(parsed["projectives"])
    omega = [vertex for vertex in range(n) if vertex not in parsed["injectives"]]
    hereditary_requests = [
        [omega[pos] for pos in range(len(omega)) if choice >> pos & 1]
        for choice in range(1 << len(omega))
    ]
    pivot_requests = [
        (row, removed)
        for row in hereditary_requests
        for removed in row
    ]
    cross_requests = [
        (row, left, right)
        for row in hereditary_requests
        for left_pos, left in enumerate(row)
        for right in row[left_pos + 1 :]
    ]
    block_requests = []
    if name == "targeted_lollipop":
        block_requests = [
            (row, removed)
            for row in hereditary_requests
            for size in range(2, len(row) + 1)
            for removed in combinations(row, size)
        ]
    status, output = run_gap_program(
        audit_program(
            config,
            hereditary_requests,
            pivot_requests,
            cross_requests,
            block_requests,
        ),
        1800,
    )
    if status != "ok":
        raise RuntimeError((name, "audit", output[-5000:]))
    hereditary, hered_records, pivot_records, cross_records, block_records = parse_audit(
        output,
        hereditary_requests,
        pivot_requests,
        cross_requests,
        block_requests,
    )
    cross_by_key = {
        (make_mask(row), left, right): cross_records[tag]
        for tag, (row, left, right) in enumerate(cross_requests)
    }

    tau = parsed["tau"]
    tau_minus = parsed["tau_minus"]

    def p_boundary(state: int) -> int:
        return proj_mask | make_mask(tau_minus[z] for z in bits(state))

    def q_hull(state: int) -> int:
        return closure_in_family(quotient_closed, inj_mask | state)

    def s_hull(state: int) -> int:
        return closure_in_family(submodule_closed, p_boundary(state))

    qstates = {state for state in hereditary if q_hull(state) == inj_mask | state}
    sstates = {state for state in hereditary if s_hull(state) == p_boundary(state)}

    outgoing = defaultdict(set)
    labels = defaultdict(list)
    plateau_outgoing = defaultdict(set)
    plateau_labels = defaultdict(list)
    candidate_counts = Counter()
    candidate_rows = []
    monotonicity_failures = []
    for tag, (rlist, removed) in enumerate(pivot_requests):
        source = make_mask(rlist)
        if source not in hereditary:
            continue
        record = pivot_records[tag]
        candidate = {
            "source": source,
            "source_R": rlist,
            "removed_Z": removed,
            **record,
        }
        selected = set(parsed["projectives"])
        selected.update(tau_minus[z] for z in rlist if z != removed)
        new_support = sorted(set(record["kernel_summands"]) - selected)
        candidate["new_kernel_support"] = new_support
        if len(new_support) != 1:
            candidate_counts["not_one_new_support"] += 1
            candidate["outcome"] = "not_one_new_support"
            candidate_rows.append(candidate)
            continue
        ell = new_support[0]
        candidate["new_kernel_L"] = ell
        if ell not in tau:
            candidate_counts["new_support_projective"] += 1
            candidate["outcome"] = "new_support_projective"
            candidate_rows.append(candidate)
            continue
        inserted = tau[ell]
        candidate["inserted_tau_L"] = inserted
        if source >> inserted & 1:
            candidate_counts["inserted_already_present"] += 1
            candidate["outcome"] = "inserted_already_present"
            candidate_rows.append(candidate)
            continue
        target = (source & ~(1 << removed)) | (1 << inserted)
        candidate["target"] = target
        candidate_counts["formal_one_object"] += 1
        if target not in hereditary:
            candidate_counts["target_nonhereditary"] += 1
            candidate["outcome"] = "target_nonhereditary"
            candidate["target_heredity_record"] = hered_records[target]
            candidate_rows.append(candidate)
            continue
        candidate_counts["target_hereditary"] += 1
        if not (q_hull(target) >> removed & 1):
            candidate_counts["not_reversible_hull"] += 1
            candidate["outcome"] = "not_hull_admissible"
            candidate_rows.append(candidate)
            continue
        candidate_counts["hull_reversible"] += 1
        f_source, f_target = q_hull(source), q_hull(target)
        s_source, s_target = s_hull(source), s_hull(target)
        monotone = (
            f_source & ~f_target == 0
            and s_target & ~s_source == 0
        )
        if not monotone:
            monotonicity_failures.append({
                "source": source,
                "target": target,
                "removed": removed,
                "kernel_new": ell,
                "inserted": inserted,
            })
            candidate["outcome"] = "hull_monotonicity_failure"
            candidate_rows.append(candidate)
            continue
        if f_source == f_target and s_source == s_target:
            candidate_counts["not_reduced"] += 1
            candidate["outcome"] = "not_reduced"
            candidate_rows.append(candidate)
            plateau_outgoing[source].add(target)
            plateau_labels[(source, target)].append({
                "removed_Z": removed,
                "removed_projective": record["removed_projective"],
                "kernel_summands": record["kernel_summands"],
                "new_kernel_L": ell,
                "inserted_tau_L": inserted,
            })
            continue
        candidate_counts["reduced_edge_labels"] += 1
        candidate["outcome"] = "edge"
        candidate_rows.append(candidate)
        outgoing[source].add(target)
        labels[(source, target)].append({
            "removed_Z": removed,
            "removed_projective": record["removed_projective"],
            "kernel_summands": record["kernel_summands"],
            "new_kernel_L": ell,
            "inserted_tau_L": inserted,
        })

    block_candidate_counts = Counter()
    block_candidate_rows = []
    block_outgoing = defaultdict(set)
    block_labels = defaultdict(list)
    for tag, (rlist, removed_tuple) in enumerate(block_requests):
        source = make_mask(rlist)
        if source not in hereditary:
            continue
        removed = list(removed_tuple)
        removed_mask = make_mask(removed)
        record = block_records[tag]
        candidate = {
            "source": source,
            "source_R": rlist,
            "removed_Zs": removed,
            **record,
        }
        selected = set(parsed["projectives"])
        selected.update(tau_minus[z] for z in rlist if z not in removed_tuple)
        new_support = sorted(set(record["kernel_summands"]) - selected)
        candidate["new_kernel_support"] = new_support
        if len(new_support) != len(removed):
            block_candidate_counts["not_balanced_new_support"] += 1
            candidate["outcome"] = "not_balanced_new_support"
            block_candidate_rows.append(candidate)
            continue
        if any(ell not in tau for ell in new_support):
            block_candidate_counts["new_support_contains_projective"] += 1
            candidate["outcome"] = "new_support_contains_projective"
            block_candidate_rows.append(candidate)
            continue
        inserted = sorted(tau[ell] for ell in new_support)
        candidate["new_kernel_Ls"] = new_support
        candidate["inserted_tau_Ls"] = inserted
        if len(set(inserted)) != len(removed):
            block_candidate_counts["inserted_support_not_balanced"] += 1
            candidate["outcome"] = "inserted_support_not_balanced"
            block_candidate_rows.append(candidate)
            continue
        remaining = source & ~removed_mask
        if any(remaining >> vertex & 1 for vertex in inserted):
            block_candidate_counts["inserted_collides_with_common_wall"] += 1
            candidate["outcome"] = "inserted_collides_with_common_wall"
            block_candidate_rows.append(candidate)
            continue
        target = remaining | make_mask(inserted)
        candidate["target"] = target
        candidate["target_R"] = list(bits(target))
        block_candidate_counts["formal_balanced_block"] += 1
        if target not in hereditary:
            block_candidate_counts["target_nonhereditary"] += 1
            candidate["outcome"] = "target_nonhereditary"
            candidate["target_heredity_record"] = hered_records[target]
            block_candidate_rows.append(candidate)
            continue
        block_candidate_counts["target_hereditary"] += 1
        missing_hull = [
            vertex for vertex in removed if not (q_hull(target) >> vertex & 1)
        ]
        if missing_hull:
            block_candidate_counts["not_block_hull_admissible"] += 1
            candidate["outcome"] = "not_block_hull_admissible"
            candidate["removed_Zs_missing_from_target_quotient_hull"] = missing_hull
            block_candidate_rows.append(candidate)
            continue
        block_candidate_counts["block_hull_admissible"] += 1
        f_source, f_target = q_hull(source), q_hull(target)
        s_source, s_target = s_hull(source), s_hull(target)
        monotone = f_source & ~f_target == 0 and s_target & ~s_source == 0
        if not monotone:
            candidate["outcome"] = "hull_monotonicity_failure"
            block_candidate_rows.append(candidate)
            monotonicity_failures.append({
                "source": source,
                "target": target,
                "removed_block": removed,
                "kernel_new": new_support,
                "inserted": inserted,
            })
            continue
        if f_source == f_target and s_source == s_target:
            block_candidate_counts["not_reduced"] += 1
            candidate["outcome"] = "not_reduced"
            block_candidate_rows.append(candidate)
            continue
        block_candidate_counts["reduced_edge_labels"] += 1
        candidate["outcome"] = "edge"
        block_candidate_rows.append(candidate)
        block_outgoing[source].add(target)
        block_labels[(source, target)].append({
            "removed_Zs": removed,
            "removed_projectives": record["removed_projectives"],
            "kernel_summands": record["kernel_summands"],
            "new_kernel_Ls": new_support,
            "inserted_tau_Ls": inserted,
        })

    incoming = defaultdict(set)
    for source, targets in outgoing.items():
        for target in targets:
            incoming[target].add(source)
    comps = components(hereditary, outgoing)
    component_of = {
        state: index
        for index, component in enumerate(comps)
        for state in component
    }
    component_rows = []
    for component in comps:
        sources = sorted(state for state in component if not incoming[state])
        sinks = sorted(state for state in component if not outgoing[state])
        q_here = sorted(component & qstates)
        s_here = sorted(component & sstates)
        component_rows.append({
            "masks": sorted(component),
            "sources": sources,
            "sinks": sinks,
            "quotient_boundary": q_here,
            "submodule_boundary": s_here,
            "boundary_uso_pattern": (
                (not q_here and not s_here)
                or (
                    len(q_here) == len(s_here) == 1
                    and q_here[0] in sources
                    and s_here[0] in sinks
                )
            ),
            "literal_unique_source_sink": len(sources) == len(sinks) == 1,
        })

    non_s_without_outgoing = sorted(
        state for state in hereditary - sstates if not outgoing[state]
    )
    relevant_non_s_without_outgoing = sorted(
        state
        for state in non_s_without_outgoing
        if (
            component_rows[component_of[state]]["quotient_boundary"]
            or component_rows[component_of[state]]["submodule_boundary"]
        )
    )

    combined_outgoing = defaultdict(set)
    for source, targets in outgoing.items():
        combined_outgoing[source].update(targets)
    for source, targets in block_outgoing.items():
        combined_outgoing[source].update(targets)
    combined_incoming = defaultdict(set)
    for source, targets in combined_outgoing.items():
        for target in targets:
            combined_incoming[target].add(source)
    combined_comps = components(hereditary, combined_outgoing)
    combined_component_of = {
        state: index
        for index, component in enumerate(combined_comps)
        for state in component
    }
    combined_component_rows = []
    for component in combined_comps:
        sources = sorted(state for state in component if not combined_incoming[state])
        sinks = sorted(state for state in component if not combined_outgoing[state])
        q_here = sorted(component & qstates)
        s_here = sorted(component & sstates)
        combined_component_rows.append({
            "masks": sorted(component),
            "sources": sources,
            "sinks": sinks,
            "quotient_boundary": q_here,
            "submodule_boundary": s_here,
            "boundary_uso_pattern": (
                (not q_here and not s_here)
                or (
                    len(q_here) == len(s_here) == 1
                    and q_here[0] in sources
                    and s_here[0] in sinks
                )
            ),
            "literal_unique_source_sink": len(sources) == len(sinks) == 1,
        })
    combined_non_s_sinks = sorted(
        state for state in hereditary - sstates if not combined_outgoing[state]
    )
    combined_relevant_non_s_sinks = sorted(
        state
        for state in combined_non_s_sinks
        if (
            combined_component_rows[combined_component_of[state]]["quotient_boundary"]
            or combined_component_rows[combined_component_of[state]]["submodule_boundary"]
        )
    )

    plateau_augmented_outgoing = defaultdict(set)
    for source, targets in outgoing.items():
        plateau_augmented_outgoing[source].update(targets)
    for source, targets in plateau_outgoing.items():
        plateau_augmented_outgoing[source].update(targets)
    plateau_augmented_summary = boundary_graph_summary(
        hereditary, plateau_augmented_outgoing, qstates, sstates
    )
    block_plateau_augmented_outgoing = defaultdict(set)
    for source, targets in combined_outgoing.items():
        block_plateau_augmented_outgoing[source].update(targets)
    for source, targets in plateau_outgoing.items():
        block_plateau_augmented_outgoing[source].update(targets)
    block_plateau_augmented_summary = boundary_graph_summary(
        hereditary, block_plateau_augmented_outgoing, qstates, sstates
    )

    distance_cache = {
        state: directed_distances(state, outgoing) for state in hereditary
    }
    critical_pairs = []
    nonjoinable_pairs = []
    for source in sorted(hereditary):
        targets = sorted(outgoing[source])
        for left_pos, left in enumerate(targets):
            for right in targets[left_pos + 1 :]:
                pair_diagnostics = []
                for left_label in labels[(source, left)]:
                    for right_label in labels[(source, right)]:
                        removed_pair = sorted([
                            left_label["removed_Z"], right_label["removed_Z"]
                        ])
                        expected = source
                        expected &= ~(1 << left_label["removed_Z"])
                        expected &= ~(1 << right_label["removed_Z"])
                        expected |= 1 << left_label["inserted_tau_L"]
                        expected |= 1 << right_label["inserted_tau_L"]
                        cross = cross_by_key[
                            (source, removed_pair[0], removed_pair[1])
                        ]
                        cross = dict(cross)
                        if cross["valid_kernel_supports"]:
                            cross["left_to_right_factorization_surjective"] = (
                                cross["Hom_left_L_through_right_approximation_rank"]
                                == cross["Hom_left_L_to_right_Q_rank"]
                            )
                            cross["right_to_left_factorization_surjective"] = (
                                cross["Hom_right_L_through_left_approximation_rank"]
                                == cross["Hom_right_L_to_left_Q_rank"]
                            )
                        pair_diagnostics.append({
                            "left_label": left_label,
                            "right_label": right_label,
                            "cross_factorization": cross,
                            "expected_union_target": expected,
                            "expected_union_target_R": list(bits(expected)),
                            "expected_union_rank_balanced": (
                                expected.bit_count() == source.bit_count()
                            ),
                            "expected_union_target_hereditary": expected in hereditary,
                            "expected_union_target_heredity_record": hered_records[expected],
                            "expected_union_block_hull_admissible": all(
                                q_hull(expected) >> removed & 1
                                for removed in removed_pair
                            ),
                            "direct_square": (
                                expected in outgoing[left]
                                and expected in outgoing[right]
                            ),
                            "left_second_edge_labels": labels.get((left, expected), []),
                            "right_second_edge_labels": labels.get((right, expected), []),
                        })
                common = set(distance_cache[left]) & set(distance_cache[right])
                if not common:
                    row = {
                        "source": source,
                        "left": left,
                        "right": right,
                        "left_labels": labels[(source, left)],
                        "right_labels": labels[(source, right)],
                        "pair_diagnostics": pair_diagnostics,
                        "join": None,
                    }
                    critical_pairs.append(row)
                    nonjoinable_pairs.append(row)
                    continue
                join = min(
                    common,
                    key=lambda state: (
                        distance_cache[left][state] + distance_cache[right][state],
                        max(distance_cache[left][state], distance_cache[right][state]),
                        state,
                    ),
                )
                critical_pairs.append({
                    "source": source,
                    "left": left,
                    "right": right,
                    "left_labels": labels[(source, left)],
                    "right_labels": labels[(source, right)],
                    "pair_diagnostics": pair_diagnostics,
                    "join": join,
                    "left_join_path": path_to(left, join, outgoing, labels),
                    "right_join_path": path_to(right, join, outgoing, labels),
                })

    if monotonicity_failures:
        raise AssertionError((name, "hull monotonicity", monotonicity_failures[:3]))
    if not all(not incoming[state] for state in qstates):
        raise AssertionError((name, "quotient boundary has incoming edge"))
    if not all(not outgoing[state] for state in sstates):
        raise AssertionError((name, "submodule boundary has outgoing edge"))
    if not all(not combined_incoming[state] for state in qstates):
        raise AssertionError((name, "quotient boundary has incoming block edge"))
    if not all(not combined_outgoing[state] for state in sstates):
        raise AssertionError((name, "submodule boundary has outgoing block edge"))

    certificates = {}
    if name == "asymmetric_nakayama":
        initial = make_mask([2, 6, 7])
        middle = make_mask([2, 3, 6])
        final = make_mask([2, 3, 7])
        certificates["claimed_path"] = {
            "initial_R": [2, 6, 7],
            "middle_R": [2, 3, 6],
            "final_R": [2, 3, 7],
            "path": path_to(initial, final, outgoing, labels),
            "first_edge_present": middle in outgoing[initial],
            "second_edge_present": final in outgoing[middle],
            "initial_is_Q": initial in qstates,
            "final_is_S": final in sstates,
        }
    elif name == "commutative_diamond":
        source = 1 << 10
        target = 1 << 3
        certificates["claimed_long_pivot"] = {
            "source_R": [10],
            "target_R": [3],
            "edge_present": target in outgoing[source],
            "labels": labels.get((source, target), []),
            "source_is_Q": source in qstates,
            "target_is_S": target in sstates,
            "adjacent_slide_R9_hereditary": (1 << 9) in hereditary,
            "adjacent_slide_R9_failure": hered_records[1 << 9],
        }

    return {
        "case": name,
        "field": "GF(2)",
        "n": n,
        "omega": omega,
        "modules": module_rows(parsed),
        "hereditary_count": len(hereditary),
        "hereditary_masks": sorted(hereditary),
        "hereditary_hull_rows": [
            {
                "state": state,
                "rank": state.bit_count(),
                "quotient_hull": q_hull(state),
                "submodule_hull": s_hull(state),
                "quotient_boundary": state in qstates,
                "submodule_boundary": state in sstates,
            }
            for state in sorted(hereditary)
        ],
        "quotient_boundary_count": len(qstates),
        "submodule_boundary_count": len(sstates),
        "quotient_boundary_profile_by_R_rank": rank_polynomial(qstates),
        "submodule_boundary_profile_by_R_rank": rank_polynomial(sstates),
        "candidate_counts": dict(sorted(candidate_counts.items())),
        "candidate_rows": candidate_rows,
        "directed_edges": sum(len(targets) for targets in outgoing.values()),
        "weak_components": len(comps),
        "boundary_uso_components": sum(row["boundary_uso_pattern"] for row in component_rows),
        "literal_unique_source_sink_components": sum(
            row["literal_unique_source_sink"] for row in component_rows
        ),
        "components_with_neither_boundary": sum(
            not row["quotient_boundary"] and not row["submodule_boundary"]
            for row in component_rows
        ),
        "all_components_have_claimed_boundary_pattern": all(
            row["boundary_uso_pattern"] for row in component_rows
        ),
        "all_components_literal_USO": all(
            row["literal_unique_source_sink"] for row in component_rows
        ),
        "forward_complete_all_vertices": not non_s_without_outgoing,
        "non_S_sinks": non_s_without_outgoing,
        "forward_complete_boundary_relevant_components": not relevant_non_s_without_outgoing,
        "non_S_sinks_in_boundary_relevant_components": relevant_non_s_without_outgoing,
        "critical_pair_count": len(critical_pairs),
        "locally_confluent": not nonjoinable_pairs,
        "nonjoinable_critical_pairs": nonjoinable_pairs,
        "critical_pairs": critical_pairs,
        "component_rows": component_rows,
        "balanced_block_pivot_audit": {
            "enabled": bool(block_requests),
            "all_formal_requests": len(block_requests),
            "hereditary_source_requests": len(block_candidate_rows),
            "candidate_counts": dict(sorted(block_candidate_counts.items())),
            "candidate_rows": block_candidate_rows,
            "new_directed_edge_pairs": sum(
                len(targets - outgoing[source])
                for source, targets in block_outgoing.items()
            ),
            "directed_block_edge_labels": sum(
                len(rows) for rows in block_labels.values()
            ),
            "combined_directed_edges": sum(
                len(targets) for targets in combined_outgoing.values()
            ),
            "combined_weak_components": len(combined_comps),
            "combined_component_rows": combined_component_rows,
            "combined_all_components_have_claimed_boundary_pattern": all(
                row["boundary_uso_pattern"] for row in combined_component_rows
            ),
            "combined_all_components_literal_USO": all(
                row["literal_unique_source_sink"] for row in combined_component_rows
            ),
            "combined_forward_complete_all_vertices": not combined_non_s_sinks,
            "combined_non_S_sinks": combined_non_s_sinks,
            "combined_forward_complete_boundary_relevant_components": (
                not combined_relevant_non_s_sinks
            ),
            "combined_non_S_sinks_in_boundary_relevant_components": (
                combined_relevant_non_s_sinks
            ),
        },
        "hull_plateau_one_object_audit": {
            "enabled": name == "targeted_lollipop",
            "plateau_edge_pairs": sum(
                len(targets) for targets in plateau_outgoing.values()
            ),
            "plateau_edge_labels": sum(
                len(rows) for rows in plateau_labels.values()
            ),
            "plateau_edges": [
                {
                    "source": source,
                    "source_R": list(bits(source)),
                    "target": target,
                    "target_R": list(bits(target)),
                    "labels": rows,
                }
                for (source, target), rows in sorted(plateau_labels.items())
            ],
            "plateau_subgraph_has_directed_cycle": has_directed_cycle(
                hereditary, plateau_outgoing
            ),
            "augmented_one_object_graph": plateau_augmented_summary,
            "augmented_one_object_and_block_graph": block_plateau_augmented_summary,
        },
        "certificates": certificates,
    }


def render(payload: dict) -> str:
    lines = [
        "# Long approximation-pivot audit",
        "",
        f"Date: {payload['date']}",
        "",
        "Command:",
        "",
        "```bash",
        COMMAND,
        "```",
        "",
        "Conventions: finite-dimensional right modules over `GF(2)` in QPA",
        "oracle order. Heredity is tested by all minimal right-approximation",
        "kernels. Corrected reduced one-object long pivots are reconstructed in",
        "all cases; the lollipop additionally receives the exhaustive balanced",
        "block and hull-plateau audits described below.",
        "",
        "| case | hereditary | Q/S boundary | edges | components | boundary-aligned | all-complete | relevant-complete | critical pairs | locally confluent |",
        "|---|---:|---:|---:|---:|---|---|---|---:|---|",
    ]
    for row in payload["cases"]:
        lines.append(
            f"| {row['case']} | {row['hereditary_count']} | "
            f"{row['quotient_boundary_count']} / {row['submodule_boundary_count']} | "
            f"{row['directed_edges']} | {row['weak_components']} | "
            f"{row['all_components_have_claimed_boundary_pattern']} | "
            f"{row['forward_complete_all_vertices']} | "
            f"{row['forward_complete_boundary_relevant_components']} | "
            f"{row['critical_pair_count']} | {row['locally_confluent']} |"
        )
    lines.extend([
        "",
        "`all-complete` asks whether every non-S-boundary hereditary vertex",
        "has an outgoing edge. `relevant-complete` restricts this question to",
        "components containing a Q or S boundary vertex. Local confluence is",
        "tested by directed reachability for every pair of distinct immediate",
        "successors.",
        "",
        "## Certificates",
        "",
        "The Nakayama path and commutative-diamond long pivot are stored with",
        "their exact QPA indices and kernel decompositions in the JSON artifact.",
        "The diamond adjacent state `R={9}` is independently rejected by the",
        "all-object approximation-kernel test.",
        "",
        "## Lollipop correction and bounded repairs",
        "",
    ])
    lollipop = next(row for row in payload["cases"] if row["case"] == "targeted_lollipop")
    block = lollipop["balanced_block_pivot_audit"]
    plateau = lollipop["hull_plateau_one_object_audit"]
    plateau_one = plateau["augmented_one_object_graph"]
    plateau_block = plateau["augmented_one_object_and_block_graph"]
    lines.extend([
        "The lollipop reduced one-object graph has four boundary-misaligned",
        "components: S-only `{49,81}` and `{51,83}`, and Q-only `{97,112}`",
        "and `{99,114}`. Thus literal graph-source/graph-sink uniqueness does",
        "not imply boundary alignment.",
        "",
        f"All `{block['all_formal_requests']}` multi-object block requests were",
        f"tested (`{block['hereditary_source_requests']}` have hereditary sources).",
        f"There are `{block['directed_block_edge_labels']}` legal reduced block",
        f"labels but only `{block['new_directed_edge_pairs']}` new edge pairs;",
        f"the combined reduced graph still has `{block['combined_weak_components']}`",
        "components and remains boundary-misaligned.",
        "",
        f"There are exactly `{plateau['plateau_edge_pairs']}` legal one-object",
        "hull-plateau edges, `97->49` and `99->51`. Their subgraph has directed",
        f"cycles: `{plateau['plateau_subgraph_has_directed_cycle']}`. Adding them",
        f"to the one-object graph leaves `{plateau_one['weak_components']}`",
        "components and restores the claimed boundary pattern:",
        f"`{plateau_one['all_components_have_claimed_boundary_pattern']}`.",
        "Adding the legal reduced block edges as well gives the same conclusion:",
        f"`{plateau_block['all_components_have_claimed_boundary_pattern']}`.",
        "",
        "## Scope",
        "",
        "These are five fixed `GF(2)` controls, not a census and not a",
        "base-change theorem. The balanced-block and hull-plateau enumerations",
        "are exhaustive only for the stated lollipop coordinate model.",
    ])
    return "\n".join(lines) + "\n"


def main() -> None:
    rows = [analyze_case(name, config) for name, config in CASES.items()]
    expected = {
        "asymmetric_nakayama": {
            "hereditary_count": 11,
            "weak_components": 7,
            "quotient_boundary_count": 6,
            "submodule_boundary_count": 6,
            "quotient_boundary_profile_by_R_rank": {"1": 1, "2": 2, "3": 2, "4": 1},
        },
        "commutative_diamond": {
            "hereditary_count": 70,
            "weak_components": 25,
            "quotient_boundary_count": 24,
            "submodule_boundary_count": 24,
            "quotient_boundary_profile_by_R_rank": {
                "1": 1, "2": 3, "3": 5, "4": 6, "5": 5, "6": 3, "7": 1
            },
        },
    }
    for row in rows:
        for key, value in expected.get(row["case"], {}).items():
            if row[key] != value:
                raise AssertionError((row["case"], key, row[key], value))
        if row["quotient_boundary_profile_by_R_rank"] != row["submodule_boundary_profile_by_R_rank"]:
            raise AssertionError((row["case"], "boundary profile mismatch"))
        if (
            row["case"] in expected
            and not row["all_components_have_claimed_boundary_pattern"]
        ):
            raise AssertionError((row["case"], "claimed component pattern"))
    rows_by_name = {row["case"]: row for row in rows}
    nak_cert = rows_by_name["asymmetric_nakayama"]["certificates"]["claimed_path"]
    dia_cert = rows_by_name["commutative_diamond"]["certificates"]["claimed_long_pivot"]
    if not (
        nak_cert["first_edge_present"]
        and nak_cert["second_edge_present"]
        and nak_cert["initial_is_Q"]
        and nak_cert["final_is_S"]
    ):
        raise AssertionError(("Nakayama path", nak_cert))
    if not (
        dia_cert["edge_present"]
        and dia_cert["source_is_Q"]
        and dia_cert["target_is_S"]
        and not dia_cert["adjacent_slide_R9_hereditary"]
    ):
        raise AssertionError(("diamond pivot", dia_cert))
    lollipop = rows_by_name["targeted_lollipop"]
    if not (
        lollipop["hereditary_count"] == 16
        and lollipop["quotient_boundary_count"] == 6
        and lollipop["submodule_boundary_count"] == 6
        and lollipop["directed_edges"] == 8
        and lollipop["weak_components"] == 8
        and not lollipop["all_components_have_claimed_boundary_pattern"]
        and lollipop["all_components_literal_USO"]
    ):
        raise AssertionError(("lollipop one-object correction", lollipop))
    lollipop_block = lollipop["balanced_block_pivot_audit"]
    if not (
        lollipop_block["all_formal_requests"] == 131
        and lollipop_block["hereditary_source_requests"] == 112
        and lollipop_block["directed_block_edge_labels"] == 4
        and lollipop_block["new_directed_edge_pairs"] == 2
        and lollipop_block["combined_weak_components"] == 8
        and not lollipop_block["combined_all_components_have_claimed_boundary_pattern"]
    ):
        raise AssertionError(("lollipop block nonrepair", lollipop_block))
    lollipop_plateau = lollipop["hull_plateau_one_object_audit"]
    if not (
        lollipop_plateau["plateau_edge_pairs"] == 2
        and not lollipop_plateau["plateau_subgraph_has_directed_cycle"]
        and lollipop_plateau["augmented_one_object_graph"][
            "all_components_have_claimed_boundary_pattern"
        ]
        and lollipop_plateau["augmented_one_object_graph"]["weak_components"] == 6
        and lollipop_plateau["augmented_one_object_and_block_graph"][
            "all_components_have_claimed_boundary_pattern"
        ]
    ):
        raise AssertionError(("lollipop plateau repair", lollipop_plateau))

    payload = {
        "name": "long_approximation_pivot_audit",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "scope": (
            "Five fixed GF(2) controls; corrected one-object pivots throughout; "
            "exhaustive balanced-block and hull-plateau audits on the lollipop."
        ),
        "cases": rows,
        "checks": {
            "raw_control_counts_reproduced": True,
            "raw_boundary_profiles_reproduced": True,
            "raw_component_boundary_pattern_reproduced": True,
            "Nakayama_claimed_path_reproduced": True,
            "diamond_long_pivot_reproduced": True,
            "diamond_adjacent_slide_rejected": True,
            "lollipop_one_object_boundary_pattern_refuted": True,
            "lollipop_balanced_blocks_do_not_repair_boundary_pattern": True,
            "lollipop_hull_plateau_edges_repair_boundary_pattern": True,
            "lollipop_hull_plateau_subgraph_acyclic": True,
        },
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUTPUT_MD.write_text(render(payload))
    print(json.dumps({
        row["case"]: {
            "hereditary": row["hereditary_count"],
            "Q/S": [row["quotient_boundary_count"], row["submodule_boundary_count"]],
            "edges": row["directed_edges"],
            "components": row["weak_components"],
            "boundary_pattern": row["all_components_have_claimed_boundary_pattern"],
            "literal_USO": row["all_components_literal_USO"],
        }
        for row in rows
    }, indent=2))


if __name__ == "__main__":
    main()
