"""Audit the faithful six-outsider FL1 gate and its finite obstruction.

This experiment does not run QPA again.  It reads the existing exact
trace/joint-kernel certificates, reconstructs the relative closure systems
from their minimal covering implications, and performs two fixed checks:

1. compare the Q/S implication hypergraphs on every certified case having
   exactly six faithful outsiders;
2. verify a pair of six-point height-two poset geometries whose rank profiles
   agree in relative ranks 2,...,6 (and in the elementary edge/victim
   marginals) but whose singleton coefficients differ.

Conventions: right modules over GF(2) in the imported certificates; a minimal
implication C -> y means that adjoining all sources in C to the faithful core
forces y.  Quotient closure uses traces of direct sums, never single-module
quotient tests.

Run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/faithful_six_outsider_gate.py
"""
from __future__ import annotations

from itertools import permutations
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INPUTS = [
    ROOT / "data/faithful-coefficient/faithful_defect_hypergraph.json",
    ROOT / "data/faithful-coefficient/faithful_defect_hypergraph_extended.json",
]
ORBIT_INPUT = ROOT / "data/faithful-coefficient/faithful_orbit_graded.json"
OUT_JSON = ROOT / "data/op-invariance/faithful_six_outsider_gate.json"
OUT_MD = ROOT / "results/op-invariance/faithful_six_outsider_gate.md"


def implications(side: dict) -> tuple[int, tuple[tuple[tuple[int, ...], int], ...]]:
    outsiders = side["outsider_indices"]
    position = {vertex: index for index, vertex in enumerate(outsiders)}
    rows = []
    for target_text, detail in side["outsider_detail"].items():
        target = position[int(target_text)]
        for cover in detail["min_covers"]:
            rows.append((tuple(sorted(position[source] for source in cover)), target))
    return len(outsiders), tuple(sorted(rows))


def close(mask: int, rows: tuple[tuple[tuple[int, ...], int], ...]) -> int:
    changed = True
    while changed:
        changed = False
        for sources, target in rows:
            if mask >> target & 1:
                continue
            if all(mask >> source & 1 for source in sources):
                mask |= 1 << target
                changed = True
    return mask


def closed_profile(n: int, rows: tuple[tuple[tuple[int, ...], int], ...]) -> list[int]:
    profile = [0] * (n + 1)
    for mask in range(1 << n):
        if close(mask, rows) == mask:
            profile[mask.bit_count()] += 1
    return profile


def canonical(rows: tuple[tuple[tuple[int, ...], int], ...], n: int) -> tuple:
    best = None
    for permutation in permutations(range(n)):
        relabelled = tuple(
            sorted(
                (tuple(sorted(permutation[source] for source in sources)), permutation[target])
                for sources, target in rows
            )
        )
        if best is None or relabelled < best:
            best = relabelled
    return best


def unary_bounded_components(
    n: int, rows: tuple[tuple[tuple[int, ...], int], ...]
) -> dict:
    """Test the componentwise-bounded unary class used in the note.

    An implication x -> y is regarded as an arrow in the singleton dependency
    DAG.  Transitive edges are harmless.  A weak component is bounded when it
    has exactly one zero-indegree and one zero-outdegree vertex.
    """
    if any(len(sources) != 1 for sources, _ in rows):
        return {"unary": False, "acyclic": None, "bounded_components": None}
    edges = {(sources[0], target) for sources, target in rows}
    reach = [0] * n
    for source, target in edges:
        reach[source] |= 1 << target
    for middle in range(n):
        for source in range(n):
            if reach[source] >> middle & 1:
                reach[source] |= reach[middle]
    acyclic = all(not (reach[vertex] >> vertex & 1) for vertex in range(n))
    if not acyclic:
        return {"unary": True, "acyclic": False, "bounded_components": False}

    adjacency = [set() for _ in range(n)]
    for source, target in edges:
        adjacency[source].add(target)
        adjacency[target].add(source)
    components = []
    unseen = set(range(n))
    while unseen:
        seed = min(unseen)
        stack = [seed]
        component = set()
        while stack:
            vertex = stack.pop()
            if vertex in component:
                continue
            component.add(vertex)
            unseen.discard(vertex)
            stack.extend(adjacency[vertex] - component)
        components.append(sorted(component))

    component_rows = []
    bounded = True
    for component in components:
        vertices = set(component)
        indegree = {vertex: 0 for vertex in component}
        outdegree = {vertex: 0 for vertex in component}
        for source in component:
            for target in component:
                if reach[source] >> target & 1:
                    outdegree[source] += 1
                    indegree[target] += 1
        maxima = sorted(vertex for vertex in component if outdegree[vertex] == 0)
        minima = sorted(vertex for vertex in component if indegree[vertex] == 0)
        ok = len(minima) == len(maxima) == 1
        bounded &= ok
        component_rows.append(
            {"vertices": component, "sources": minima, "sinks": maxima, "bounded": ok}
        )
    return {
        "unary": True,
        "acyclic": True,
        "bounded_components": bounded,
        "components": component_rows,
    }


def elementary_marginals(n: int, rows: tuple[tuple[tuple[int, ...], int], ...]) -> dict:
    unary_edges = [(sources[0], target) for sources, target in rows if len(sources) == 1]
    killers = {source for source, _ in unary_edges}
    victims = {target for _, target in unary_edges}
    all_coverable = {
        target
        for sources, target in rows
        if target not in sources
    }
    return {
        "minimal_implication_count": len(rows),
        "unary_edge_count": len(unary_edges),
        "killer_count": len(killers),
        "victim_count": len(victims),
        "coverable_count": len(all_coverable),
        "addable_count": n - len(killers),
    }


def six_point_obstruction() -> dict:
    # A: one source kills both victims, two sources kill one each, and one
    # isolated point.  B: four sources split into two disjoint pairs.  Both
    # are height-two poset closures with four unary edges and two victims.
    overlap = tuple(sorted([
        ((2,), 0), ((2,), 1), ((3,), 1), ((4,), 0),
    ]))
    disjoint = tuple(sorted([
        ((2,), 0), ((3,), 0), ((4,), 1), ((5,), 1),
    ]))
    rows = {}
    for name, relation in (("overlap_plus_isolate", overlap), ("disjoint_pairs", disjoint)):
        profile = closed_profile(6, relation)
        rows[name] = {
            "implications": [
                {"sources": list(sources), "target": target}
                for sources, target in relation
            ],
            "profile": profile,
            "tail_profile_ranks_2_to_6": profile[2:],
            "marginals": elementary_marginals(6, relation),
            "unary_class": unary_bounded_components(6, relation),
        }
    assert rows["overlap_plus_isolate"]["profile"] == [1, 3, 5, 6, 6, 4, 1]
    assert rows["disjoint_pairs"]["profile"] == [1, 2, 5, 6, 6, 4, 1]
    assert (
        rows["overlap_plus_isolate"]["tail_profile_ranks_2_to_6"]
        == rows["disjoint_pairs"]["tail_profile_ranks_2_to_6"]
    )
    for key in ("unary_edge_count", "victim_count", "coverable_count"):
        assert (
            rows["overlap_plus_isolate"]["marginals"][key]
            == rows["disjoint_pairs"]["marginals"][key]
        )
    return rows


def main() -> None:
    certified_rows = []
    seen = set()
    mandatory = {}
    for path in INPUTS:
        payload = json.loads(path.read_text())
        for row in payload["rows"]:
            case = row["case"]
            qn, qrows = implications(row["Q_side"])
            sn, srows = implications(row["S_side"])
            if case in {"A3_zigzag", "D4_hereditary", "lollipop_r3", "crossing"}:
                mandatory[case] = {
                    "outsiders": qn,
                    "hypergraph_isomorphic": qn == sn and canonical(qrows, qn) == canonical(srows, sn),
                    "Q_f1": row["Q_side"]["f1"],
                    "S_f1": row["S_side"]["f1"],
                    "Q_kill_edges": row["Q_side"]["kill_edge_count"],
                    "S_kill_edges": row["S_side"]["kill_edge_count"],
                }
            if qn != 6 or case in seen:
                continue
            seen.add(case)
            assert sn == 6
            qprofile = closed_profile(6, qrows)
            sprofile = closed_profile(6, srows)
            assert qprofile == sprofile
            assert qprofile[1] == row["Q_side"]["f1"]
            certified_rows.append(
                {
                    "case": case,
                    "profile_relative": qprofile,
                    "f1_Q_S": [row["Q_side"]["f1"], row["S_side"]["f1"]],
                    "minimal_implications_Q_S": [len(qrows), len(srows)],
                    "hypergraph_isomorphic": canonical(qrows, 6) == canonical(srows, 6),
                    "Q_unary_class": unary_bounded_components(6, qrows),
                    "S_unary_class": unary_bounded_components(6, srows),
                }
            )

    # Cross-check the reconstructed absolute profiles against the independent
    # full faithful-stratum certificate.
    orbit_rows = {
        row["case"]: row for row in json.loads(ORBIT_INPUT.read_text())["rows"]
    }
    for row in certified_rows:
        source = orbit_rows[row["case"]]
        core = source["core_size"]
        reconstructed = [0] * core + row["profile_relative"]
        assert reconstructed == source["profile_q"] == source["profile_s"]

    obstruction = six_point_obstruction()
    assert all(row["hypergraph_isomorphic"] for row in certified_rows)

    output = {
        "date": "2026-07-13",
        "field_and_conventions": (
            "Imported module certificates use right modules over GF(2), full trace "
            "and joint-kernel closure; the abstract obstruction is field-free order theory."
        ),
        "inputs": [str(path.relative_to(ROOT)) for path in INPUTS] + [str(ORBIT_INPUT.relative_to(ROOT))],
        "six_outsider_certified_cases": certified_rows,
        "mandatory_controls": mandatory,
        "abstract_six_point_obstruction": obstruction,
        "all_certified_six_outsider_hypergraphs_isomorphic": all(
            row["hypergraph_isomorphic"] for row in certified_rows
        ),
    }
    OUT_JSON.write_text(json.dumps(output, indent=2) + "\n")

    lines = [
        "# Faithful six-outsider gate",
        "",
        "- Date: 2026-07-13",
        "- Script: `experiments/op-invariance/faithful_six_outsider_gate.py`",
        "- Data: `data/op-invariance/faithful_six_outsider_gate.json`",
        "- Inputs: the existing exact faithful trace/joint-kernel certificates over `GF(2)`",
        "- Command: `bash tools/uv-run python experiments/op-invariance/faithful_six_outsider_gate.py`",
        "",
        "The script reconstructs each faithful relative closure system from all minimal direct-sum covering implications.  This is not a single-module quotient test.",
        "",
        "| six-outsider case | relative profile | f1 Q/S | implications Q/S | Q/S hypergraphs | unary bounded-component class |",
        "|---|---|---:|---:|---|---|",
    ]
    for row in certified_rows:
        in_class = (
            row["Q_unary_class"].get("bounded_components")
            and row["S_unary_class"].get("bounded_components")
        )
        lines.append(
            f"| {row['case']} | `{row['profile_relative']}` | "
            f"{row['f1_Q_S'][0]}/{row['f1_Q_S'][1]} | "
            f"{row['minimal_implications_Q_S'][0]}/{row['minimal_implications_Q_S'][1]} | "
            f"{'isomorphic' if row['hypergraph_isomorphic'] else 'different'} | "
            f"{'yes' if in_class else 'no'} |"
        )
    lines += [
        "",
        "All four currently certified six-outsider cases have isomorphic Q/S minimal-cover hypergraphs after an unlabelled permutation.  This is a diagnostic, not a theorem or a proposed pointwise transport.",
        "",
        "## Exact finite obstruction",
        "",
        "Two height-two poset closure systems on six points have profiles",
        "",
        "```text",
        "overlap plus isolate: [1,3,5,6,6,4,1]",
        "disjoint pairs:       [1,2,5,6,6,4,1]",
        "```",
        "",
        "so every coefficient in relative ranks 2 through 6 agrees while FL1 differs.  Both have four unary kill edges, two victims, and two coverable targets.  Thus corank-four tail data, coatom/coverability balance, acyclicity, height two, and even the elementary edge/victim marginals do not determine the six-outsider singleton count.  The missing datum is the overlap pattern: in the first system one killer covers both victims and an isolated point compensates; in the second the four kills have distinct sources.",
        "",
        "The mandatory controls also confirm that unlabelled hypergraph isomorphism is not a general mechanism: hereditary D4 already has nonisomorphic Q/S hypergraphs despite FL1.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n")
    print(json.dumps({
        "six_outsider_cases": [row["case"] for row in certified_rows],
        "all_hypergraphs_isomorphic": output["all_certified_six_outsider_hypergraphs_isomorphic"],
        "obstruction_profiles": {
            key: value["profile"] for key, value in obstruction.items()
        },
        "mandatory_controls": mandatory,
    }, indent=2))


if __name__ == "__main__":
    main()
