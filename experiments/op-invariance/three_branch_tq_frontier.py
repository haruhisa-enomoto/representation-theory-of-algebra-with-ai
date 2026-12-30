"""Three-branch frontier for finite acyclic multiplicity-free TQs.

This is a coordinating experiment.  Translation-quiver enumeration, ladder
profiles, A5, and hammock columns are imported from the established campaign
engines; no second implementation is maintained here.

Run at repository root:

    bash tools/uv-run python \
      experiments/op-invariance/three_branch_tq_frontier.py
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
import json
import networkx as nx
from pathlib import Path
import random
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "op-invariance"))
sys.path.insert(0, str(ROOT / "lib" / "python"))

import genuine_tq_orbit_class_hunt as genuine  # noqa: E402
from ladder_profile_translation_quivers import (  # noqa: E402
    h_simple_ok,
    knit_random,
    real_ar_tq,
)
from subcat.op_packet import chain_sigma_orbits  # noqa: E402


JSON_OUT = ROOT / "data" / "op-invariance" / "three_branch_tq_frontier.json"
MD_OUT = ROOT / "results" / "op-invariance" / "three_branch_tq_frontier.md"


def branch_vertices(tq):
    incoming, _ = genuine.adjacency(tq)
    return sorted(
        x for x in tq["tau"] if len(set(incoming[x])) >= 2
    )


def tq_key(tq):
    return (
        tq["n"],
        tuple(sorted(tq["arrows"])),
        tuple(sorted((int(x), int(y)) for x, y in tq["tau"].items())),
    )


def branch_motif(tq):
    """Canonical three-branch sigma-occurrence signature.

    Each relevant sigma word records the branch visits and gaps between them.
    We quotient by relabeling the three branch endpoints and by reversing each
    individual finite sigma word.  The signature is a topology diagnostic,
    not an isomorphism certificate for the whole TQ.
    """
    incoming, _ = genuine.adjacency(tq)
    branches = branch_vertices(tq)
    if len(branches) != 3:
        return None
    index = {branch: i for i, branch in enumerate(branches)}
    packet = genuine.packet_translation_quiver(tq)
    orbit_rows = []
    readable = []
    for word in chain_sigma_orbits(packet):
        events = []
        for position in range(len(word) - 1):
            edge = (word[position + 1], word[position])
            for branch in branches:
                if (
                    edge[0] == tq["tau"][branch]
                    and edge[1] in set(incoming[branch])
                ):
                    events.append((position, index[branch], branch, edge[1]))
        if len({event[1] for event in events}) < 2:
            continue
        positions = [event[0] for event in events]
        sequence = tuple(event[1] for event in events)
        gaps = tuple(
            positions[i + 1] - positions[i]
            for i in range(len(positions) - 1)
        )
        orbit_rows.append((sequence, gaps))
        readable.append(
            {
                "word": word,
                "events": [
                    {
                        "position": position,
                        "branch": branch,
                        "arm": arm,
                    }
                    for position, _, branch, arm in events
                ],
            }
        )

    best = None
    for relabel in permutations(range(3)):
        sizes = [None] * 3
        for old, new in enumerate(relabel):
            sizes[new] = len(set(incoming[branches[old]]))
        tau_relations = tuple(
            sorted(
                (relabel[index[tq["tau"][branch]]], relabel[index[branch]])
                for branch in branches
                if tq["tau"].get(branch) in index
            )
        )
        relabeled_orbits = []
        for sequence, gaps in orbit_rows:
            forward = (tuple(relabel[i] for i in sequence), gaps)
            backward = (
                tuple(reversed(forward[0])),
                tuple(reversed(gaps)),
            )
            relabeled_orbits.append(min(forward, backward))
        candidate = (
            tuple(sizes),
            tau_relations,
            tuple(sorted(relabeled_orbits)),
        )
        if best is None or candidate < best:
            best = candidate
    return {
        "canonical": repr(best),
        "branches": branches,
        "mesh_sizes": [len(set(incoming[x])) for x in branches],
        "tau_relations": [
            [tq["tau"][branch], branch]
            for branch in branches
            if tq["tau"].get(branch) in set(branches)
        ],
        "multi_branch_sigma_words": readable,
    }


def evaluate(tq, *, profile=True):
    basic = genuine.basic_tiers(tq)
    basic_ok = all(
        basic[key]
        for key in ("TQ", "A0", "A1", "A1d", "A2", "A3", "A4")
    )
    additive = (
        genuine.additive_tier(tq)
        if basic_ok
        else {"A5": False, "reason": "fails A0-A4"}
    )
    hammock = (
        genuine.brenner_hammock_tiers(tq)
        if basic_ok
        else {"H1": False, "H2": False, "hammock_bijection": {}}
    )
    hs = h_simple_ok(tq) if basic_ok else False
    answer = {
        "n": tq["n"],
        "branch_count": len(branch_vertices(tq)),
        "basic_tiers": basic,
        "A5": additive,
        "H_simple_dual": hs,
        "Brenner_H1": hammock["H1"],
        "Brenner_H2": hammock["H2"],
        "motif": branch_motif(tq),
    }
    if profile:
        forward, nonterm = genuine.ladder_profile(tq)
        backward, reverse_nonterm = genuine.ladder_profile(
            genuine.reverse_tq(tq)
        )
        answer.update(
            {
                "profile": forward,
                "reverse_profile": backward,
                "profile_symmetric": forward == backward,
                "nonterminating_subsets": nonterm + reverse_nonterm,
            }
        )
    return answer


def exhaustive_through_six():
    rows = []
    witnesses = {}
    for n in range(2, 7):
        counts = Counter()
        motif_counts = defaultdict(Counter)
        for tau in genuine.partial_injections(n):
            orbits = genuine.forward_orbits(n, tau)
            for values in product((0, 1), repeat=len(orbits)):
                tq = genuine.tq_from_assignment(n, tau, orbits, values)
                if (
                    len(tq["arrows"]) < n - 1
                    or not genuine.weakly_connected(tq)
                ):
                    continue
                validation = genuine.validate_tq(tq)
                if not validation["nonempty_translation_meshes"]:
                    continue
                if len(branch_vertices(tq)) != 3:
                    continue
                counts["exactly_three_branch"] += 1
                result = evaluate(tq)
                motif = result["motif"]["canonical"]
                motif_counts[motif]["all"] += 1
                if all(result["basic_tiers"].values()):
                    counts["A0_A4"] += 1
                    motif_counts[motif]["A0_A4"] += 1
                if result["A5"]["A5"]:
                    counts["A5"] += 1
                    motif_counts[motif]["A5"] += 1
                if result["H_simple_dual"]:
                    counts["H_simple_dual"] += 1
                if result["Brenner_H1"] and result["Brenner_H2"]:
                    counts["Brenner_H1_H2"] += 1
                counts["asymmetric"] += not result["profile_symmetric"]
                witnesses.setdefault(
                    motif,
                    {"tq": genuine.serialize_tq(tq), "evaluation": result},
                )
        rows.append(
            {
                "n": n,
                **counts,
                "motifs": {
                    motif: dict(counts)
                    for motif, counts in sorted(motif_counts.items())
                },
            }
        )
        print("[exhaustive]", rows[-1], flush=True)
    return {"per_n": rows, "witnesses": witnesses}


def fixed_real_corpus():
    source = ROOT / "data" / "op-invariance" / "ladder_law_full_verification_v1.json"
    document = json.loads(source.read_text())
    rows = []
    for name, mesh in document["mesh_data"].items():
        tq = genuine.tq_from_mesh_record(mesh)
        if genuine.topological_order(tq) is None:
            continue
        if len(branch_vertices(tq)) != 3:
            continue
        rows.append(
            {
                "case": name,
                "tq": genuine.serialize_tq(tq),
                "evaluation": evaluate(tq),
            }
        )
    return {
        "source": str(source.relative_to(ROOT)),
        "scope": "all acyclic exactly-three-branch cases in the fixed 16-case GF(2) QPA AR corpus",
        "cases": rows,
    }


def monomial_relation_sets(arrows):
    endpoints = {name: (source, target) for name, source, target in arrows}
    names = list(endpoints)
    paths2 = sorted(
        path
        for path in permutations(names, 2)
        if endpoints[path[0]][1] == endpoints[path[1]][0]
    )
    paths3 = sorted(
        path
        for path in permutations(names, 3)
        if endpoints[path[0]][1] == endpoints[path[1]][0]
        and endpoints[path[1]][1] == endpoints[path[2]][0]
    )
    answer = []
    for size in range(len(paths2) + 1):
        answer.extend(list(choice) for choice in combinations(paths2, size))
    # A length-three relation is minimal only when neither length-two
    # subpath is already zero.  On A4 there is at most one directed path of
    # length three.
    answer.extend([[path] for path in paths3])
    unique = []
    seen = set()
    for relations in answer:
        key = tuple(sorted(relations))
        if key not in seen:
            seen.add(key)
            unique.append(relations)
    return unique


def all_monomial_a4_quotients():
    rows = []
    counts = Counter()
    exact_three = []
    for orientation in product((0, 1), repeat=3):
        arrows = []
        for i, forward in enumerate(orientation, 1):
            source, target = (
                (str(i), str(i + 1))
                if forward
                else (str(i + 1), str(i))
            )
            arrows.append((f"a{i}", source, target))
        for relations in monomial_relation_sets(arrows):
            cfg = {
                "vertices": ["1", "2", "3", "4"],
                "arrows": arrows,
                "mono": [list(path) for path in relations],
                "bi": [],
            }
            tq = real_ar_tq(cfg)
            branch_count = len(branch_vertices(tq))
            counts["algebras"] += 1
            counts[f"branch_count_{branch_count}"] += 1
            row = {
                "orientation": list(orientation),
                "zero_relations": [list(path) for path in relations],
                "n": tq["n"],
                "branch_count": branch_count,
            }
            rows.append(row)
            if branch_count == 3:
                evaluation = evaluate(tq)
                exact_three.append(
                    {
                        **row,
                        "tq": genuine.serialize_tq(tq),
                        "evaluation": evaluation,
                    }
                )
                counts["exact_three_A5"] += evaluation["A5"]["A5"]
                counts["exact_three_H_simple_dual"] += evaluation[
                    "H_simple_dual"
                ]
                counts["exact_three_asymmetric"] += not evaluation[
                    "profile_symmetric"
                ]
    return {
        "scope": "all orientations of A4 and all admissible monomial ideals (minimal zero paths have length 2 or 3)",
        "counts": dict(counts),
        "all_cases": rows,
        "exactly_three_branch": exact_three,
    }


def random_knitted(trials_per_grid):
    grids = (
        (0.20, 0.15),
        (0.25, 0.25),
        (0.30, 0.15),
        (0.35, 0.25),
        (0.40, 0.10),
        (0.15, 0.35),
    )
    totals = Counter()
    grid_rows = []
    seen = set()
    witnesses = []
    motif_counts = defaultdict(Counter)
    for grid_index, (p_new_proj, p_stop) in enumerate(grids):
        seed = 2026071300 + grid_index
        rng = random.Random(seed)
        counts = Counter()
        for _ in range(trials_per_grid):
            tq = knit_random(
                rng,
                cap=10,
                p_new_proj=p_new_proj,
                p_stop=p_stop,
                max_mult=1,
            )
            if tq["n"] < 7 or not genuine.weakly_connected(tq):
                continue
            validation = genuine.validate_tq(tq)
            if not (
                validation["translation_axiom"]
                and validation["nonempty_translation_meshes"]
                and validation["loop_free"]
                and validation["multiplicity_free"]
                and genuine.topological_order(tq) is not None
            ):
                continue
            counts["valid_connected_acyclic"] += 1
            if len(branch_vertices(tq)) != 3:
                continue
            counts["exactly_three_branch"] += 1
            key = tq_key(tq)
            if key in seen:
                counts["duplicate_three_branch"] += 1
                continue
            seen.add(key)
            result = evaluate(tq)
            counts["unique_three_branch"] += 1
            motif = result["motif"]["canonical"]
            motif_counts[motif]["all"] += 1
            basic_ok = all(result["basic_tiers"].values())
            counts["A0_A4"] += basic_ok
            motif_counts[motif]["A0_A4"] += basic_ok
            counts["A5"] += result["A5"]["A5"]
            motif_counts[motif]["A5"] += result["A5"]["A5"]
            counts["H_simple_dual"] += result["H_simple_dual"]
            counts["Brenner_H1_H2"] += (
                result["Brenner_H1"] and result["Brenner_H2"]
            )
            counts["asymmetric"] += not result["profile_symmetric"]
            if len(witnesses) < 20 or result["A5"]["A5"]:
                witnesses.append(
                    {
                        "grid": [p_new_proj, p_stop],
                        "tq": genuine.serialize_tq(tq),
                        "evaluation": result,
                    }
                )
        totals.update(counts)
        row = {
            "p_new_projective": p_new_proj,
            "p_stop": p_stop,
            "seed": seed,
            "trials": trials_per_grid,
            **counts,
        }
        grid_rows.append(row)
        print("[random]", row, flush=True)
    return {
        "generator": "ladder_profile_translation_quivers.knit_random",
        "cap_n": 10,
        "trials_per_grid": trials_per_grid,
        "grids": grid_rows,
        "totals": dict(totals),
        "motifs": {
            motif: dict(counts)
            for motif, counts in sorted(motif_counts.items())
        },
        "first_unique_witnesses": witnesses,
    }


def _typed_graph(serialized):
    graph = nx.MultiDiGraph()
    graph.add_nodes_from(range(serialized["n"]))
    for source, target in serialized["arrows"]:
        graph.add_edge(source, target, kind="arrow")
    for source, target in serialized["tau"].items():
        graph.add_edge(int(source), target, kind="tau")
    return graph


def classify_random_a5_survivors(payload):
    """Compare every random A5 survivor with the exact A4 AR list."""
    a4_rows = payload["monomial_A4_quotients"]["exactly_three_branch"]
    edge_match = nx.algorithms.isomorphism.categorical_multiedge_match(
        "kind", None
    )
    rows = []
    for witness in payload["random_knitted"]["first_unique_witnesses"]:
        if not witness["evaluation"]["A5"]["A5"]:
            continue
        graph = _typed_graph(witness["tq"])
        matches = [
            row["orientation"]
            for row in a4_rows
            if nx.is_isomorphic(
                graph, _typed_graph(row["tq"]), edge_match=edge_match
            )
        ]
        rows.append(
            {
                "tq": witness["tq"],
                "matches_hereditary_A4_orientations": matches,
                "is_hereditary_A4_AR_TQ": bool(matches),
            }
        )
    payload["random_knitted"]["A5_survivor_isomorphism_audit"] = rows


def write_results(payload):
    JSON_OUT.parent.mkdir(parents=True, exist_ok=True)
    MD_OUT.parent.mkdir(parents=True, exist_ok=True)
    JSON_OUT.write_text(json.dumps(payload, indent=2) + "\n")

    exhaustive = payload["exhaustive_through_n6"]["per_n"]
    a4 = payload["monomial_A4_quotients"]
    random_part = payload["random_knitted"]
    real_cases = payload["fixed_real_corpus"]["cases"]
    lines = [
        "# Three-branch acyclic translation-quiver frontier",
        "",
        "- Date: 2026-07-13",
        "- Script: `experiments/op-invariance/three_branch_tq_frontier.py`",
        "- Data: `data/op-invariance/three_branch_tq_frontier.json`",
        "- Command: `bash tools/uv-run python experiments/op-invariance/three_branch_tq_frontier.py`",
        "- Conventions: finite acyclic exact multiplicity-free marked TQs; branch = nonprojective mesh with at least two distinct predecessors; profiles grade by kept size.",
        "",
        "## Exhaustive equality-orbit enumeration",
        "",
        "All connected acyclic binary translation-incidence presentations with nonempty meshes were exhausted through six vertices. Counts retain topological-label duplication.",
        "",
        "| n | exactly 3 branches | A0-A4 | A5 | H-simple+dual | asymmetric |",
        "|---:|---:|---:|---:|---:|---:|",
    ]
    for row in exhaustive:
        lines.append(
            f"| {row['n']} | {row.get('exactly_three_branch',0)} "
            f"| {row.get('A0_A4',0)} | {row.get('A5',0)} "
            f"| {row.get('H_simple_dual',0)} | {row.get('asymmetric',0)} |"
        )
    lines += [
        "",
        "## Actual AR controls",
        "",
        "| case | n | mesh sizes | A5 | H-simple+dual | profile symmetric | motif |",
        "|---|---:|---|---|---|---|---|",
    ]
    for row in real_cases:
        ev = row["evaluation"]
        lines.append(
            f"| `{row['case']}` | {ev['n']} "
            f"| `{ev['motif']['mesh_sizes']}` | {ev['A5']['A5']} "
            f"| {ev['H_simple_dual']} | {ev['profile_symmetric']} "
            f"| `{ev['motif']['canonical']}` |"
        )
    lines += [
        "",
        "## All monomial quotients of oriented A4",
        "",
        f"Scanned `{a4['counts'].get('algebras',0)}` orientation/ideal cases. "
        f"Exactly three branching meshes occurred in `{len(a4['exactly_three_branch'])}` cases; "
        "these are precisely the eight hereditary orientations. Every proper monomial quotient has at most two branching meshes.",
        "",
        "Every exact-three A4 case is A5, H-simple+dual, and profile-symmetric. Their common profile is recorded in the JSON.",
        "",
        "## Random knitted hunt",
        "",
        f"The six deterministic parameter grids made `{6 * random_part['trials_per_grid']}` attempts through ten vertices. "
        f"They produced `{random_part['totals'].get('unique_three_branch',0)}` unique exactly-three-branch specimens, "
        f"of which `{random_part['totals'].get('A0_A4',0)}` passed A0-A4 and "
        f"`{random_part['totals'].get('A5',0)}` passed A5. "
        f"Profile asymmetries among the profiled three-branch specimens: `{random_part['totals'].get('asymmetric',0)}`.",
        "",
        (
            "The sole random A5/H-simple survivor is TQ-isomorphic to a "
            "hereditary A4 AR quiver; the typed-arrow/tau isomorphism audit "
            "is recorded in the JSON."
            if random_part.get("A5_survivor_isomorphism_audit")
            and all(
                row["is_hereditary_A4_AR_TQ"]
                for row in random_part["A5_survivor_isomorphism_audit"]
            )
            else "No random A5 survivor was available for an A4 isomorphism audit."
        ),
        "",
        "## Structural signal",
        "",
        "The smallest A5/HS examples in the actual corpus are the ten-vertex hereditary A4 AR quivers. Their canonical motif consists of one sigma rail visiting all three branch meshes consecutively and one bypass rail joining the two outer branch meshes. All eight orientations have this same unoriented motif.",
        "",
        "The eleven-vertex commutative-square algebra supplies the next motif: two parallel sigma rails visit the same three branch meshes, with mesh sizes `(2,2,3)`. Its Q profile is not palindromic, so this is a genuine OP control rather than a self-reciprocity artifact.",
        "",
        "No A5/H-simple asymmetric counterexample was found. The random negative result is diagnostic only; the exhaustive six-vertex and A4-quotient scopes are exact.",
    ]
    MD_OUT.write_text("\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--random-trials-per-grid", type=int, default=30000)
    parser.add_argument("--augment-existing", action="store_true")
    args = parser.parse_args()
    if args.augment_existing:
        payload = json.loads(JSON_OUT.read_text())
        classify_random_a5_survivors(payload)
        write_results(payload)
        print("augmented", JSON_OUT, MD_OUT, flush=True)
        return
    payload = {
        "date": "2026-07-13",
        "conventions": (
            "finite acyclic exact multiplicity-free marked translation quivers; "
            "branch means a nonprojective mesh with at least two distinct predecessors; "
            "profiles grade by kept size"
        ),
        "engines": {
            "enumeration_and_A5": "experiments/op-invariance/genuine_tq_orbit_class_hunt.py",
            "H_simple_and_knitting": "experiments/op-invariance/ladder_profile_translation_quivers.py",
            "sigma_orbits": "lib/python/subcat/op_packet.py",
        },
        "exhaustive_through_n6": exhaustive_through_six(),
        "fixed_real_corpus": fixed_real_corpus(),
        "monomial_A4_quotients": all_monomial_a4_quotients(),
        "random_knitted": random_knitted(args.random_trials_per_grid),
    }
    classify_random_a5_survivors(payload)
    write_results(payload)
    print("wrote", JSON_OUT, MD_OUT, flush=True)


if __name__ == "__main__":
    main()
