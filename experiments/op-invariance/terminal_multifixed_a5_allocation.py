"""Certify and resolve the first actual multi-fixed terminal cell.

The witness is the reverse shore of the split hereditary algebra

    k(1 -> 2 <- 3 -> 4 <- 5).

The script reads the existing exact QPA AR-mesh certificate, recomputes all
terminal terms from the factor ladder and sink-SCC formula, extracts maximal
alternating Boolean cells, and checks the fixed-owner branch maps and the
anchor-relative topology.

Run from the repository root with

    uv run python experiments/op-invariance/terminal_multifixed_a5_allocation.py
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
OUTPUT_JSON = ROOT / "data/op-invariance/terminal_multifixed_a5_allocation.json"
OUTPUT_MD = ROOT / "results/op-invariance/terminal_multifixed_a5_allocation.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/terminal_multifixed_a5_allocation.py"
)
CASE = "A5_zigzag"
EXPECTED_CONFIG = {
    "vertices": ["1", "2", "3", "4", "5"],
    "arrows": [
        ["a", "1", "2"],
        ["b", "3", "2"],
        ["c", "3", "4"],
        ["d", "5", "4"],
    ],
    "mono": [],
    "bi": [],
}


def bits(mask: int, n: int) -> list[int]:
    return [vertex for vertex in range(n) if mask >> vertex & 1]


def submasks(mask: int):
    subset = mask
    while True:
        yield subset
        if subset == 0:
            return
        subset = (subset - 1) & mask


def tq_from_mesh(mesh: dict) -> dict:
    arrows: list[tuple[int, int]] = []
    for target, middle in mesh["mid"].items():
        arrows.extend((int(source), int(target)) for source in middle)
    for target, radical in mesh["radp"].items():
        arrows.extend((int(source), int(target)) for source in radical)
    return {
        "n": int(mesh["n"]),
        "arrows": arrows,
        "tau": {int(source): int(target) for source, target in mesh["tau"].items()},
    }


def reverse_tq(tq: dict) -> dict:
    return {
        "n": tq["n"],
        "arrows": [(target, source) for source, target in tq["arrows"]],
        "tau": {target: source for source, target in tq["tau"].items()},
    }


def nakayama_map(tq: dict) -> dict[int, int]:
    """Complete each finite tau string from its projective to its injective."""
    inverse_tau = {target: source for source, target in tq["tau"].items()}
    if len(inverse_tau) != len(tq["tau"]):
        raise AssertionError("tau is not injective")
    projectives = sorted(set(range(tq["n"])) - set(tq["tau"]))
    answer = {}
    for projective in projectives:
        vertex = projective
        seen = set()
        while vertex in inverse_tau:
            if vertex in seen:
                raise AssertionError(("periodic boundary orbit", projective))
            seen.add(vertex)
            vertex = inverse_tau[vertex]
        answer[projective] = vertex
    return answer


def map_mask(mask: int, mapping: dict[int, int]) -> int:
    return sum(
        1 << mapping[vertex]
        for vertex in range(mask.bit_length())
        if mask >> vertex & 1
    )


def exact_translation_incidence(tq: dict) -> bool:
    multiplicity = Counter(tq["arrows"])
    return all(
        multiplicity[(source, target)]
        == multiplicity[(tq["tau"][target], source)]
        for target in tq["tau"]
        for source in range(tq["n"])
    )


def dead_vertices(tq: dict, packet: int) -> tuple[int, ...]:
    """Positive-part factor-ladder deaths inside one killed packet."""
    vertices = bits(packet, tq["n"])
    if not vertices:
        return ()
    index = {vertex: position for position, vertex in enumerate(vertices)}
    vertex_set = set(vertices)
    incoming: dict[int, list[int]] = defaultdict(list)
    for source, target in tq["arrows"]:
        incoming[target].append(source)

    theta_rows = []
    tau_rows = []
    for vertex in vertices:
        row = Counter(
            index[source] for source in incoming[vertex] if source in vertex_set
        )
        theta_rows.append(tuple(row.items()))
        translate = tq["tau"].get(vertex)
        tau_rows.append(
            index[translate] if row and translate in vertex_set else None
        )
    projective_positions = {
        index[vertex] for vertex in vertices if vertex not in tq["tau"]
    }

    def theta(vector: list[int]) -> list[int]:
        answer = [0] * len(vertices)
        for target, coefficient in enumerate(vector):
            for source, multiplicity in theta_rows[target]:
                answer[source] += coefficient * multiplicity
        return answer

    def translate(vector: list[int]) -> list[int]:
        answer = [0] * len(vertices)
        for source, coefficient in enumerate(vector):
            target = tau_rows[source]
            if coefficient and target is not None:
                answer[target] += coefficient
        return answer

    dead = []
    for start, vertex in enumerate(vertices):
        if start in projective_positions:
            continue
        previous_two = [0] * len(vertices)
        previous_two[start] = 1
        previous_one = theta(previous_two)
        reached = any(
            previous_one[position] for position in projective_positions
        )
        seen = set()
        while not reached and any(previous_one):
            state = (tuple(previous_two), tuple(previous_one))
            if state in seen:
                raise RuntimeError(("nonterminating ladder", packet, vertex))
            seen.add(state)
            current = [
                max(0, left - right)
                for left, right in zip(
                    theta(previous_one), translate(previous_two)
                )
            ]
            previous_two, previous_one = previous_one, current
            reached = any(
                previous_one[position] for position in projective_positions
            )
        if not reached:
            dead.append(vertex)
    return tuple(dead)


def induced_reachability(tq: dict, packet: int) -> dict[int, set[int]]:
    vertices = bits(packet, tq["n"])
    outgoing: dict[int, list[int]] = defaultdict(list)
    for source, target in tq["arrows"]:
        if packet >> source & 1 and packet >> target & 1:
            outgoing[source].append(target)
    reachability = {}
    for vertex in vertices:
        reached = {vertex}
        stack = [vertex]
        while stack:
            source = stack.pop()
            for target in outgoing[source]:
                if target not in reached:
                    reached.add(target)
                    stack.append(target)
        reachability[vertex] = reached
    return reachability


def sink_sccs(tq: dict, packet: int) -> tuple[list[set[int]], list[int]]:
    reachability = induced_reachability(tq, packet)
    unseen = set(reachability)
    components = []
    while unseen:
        vertex = min(unseen)
        component = {
            other
            for other in unseen
            if other in reachability[vertex] and vertex in reachability[other]
        }
        components.append(component)
        unseen -= component
    component_of = {
        vertex: position
        for position, component in enumerate(components)
        for vertex in component
    }
    sinks = []
    for position, component in enumerate(components):
        if not any(
            component_of[target] != position
            for source, target in tq["arrows"]
            if source in component and packet >> target & 1
        ):
            sinks.append(position)
    return components, sinks


def zone(tq: dict, packet: int) -> int:
    answer = packet
    for source, target in tq["arrows"]:
        if packet >> target & 1:
            answer |= 1 << source
    return answer


def terminal_terms(tq: dict) -> dict[int, dict]:
    full = (1 << tq["n"]) - 1
    answer = {}
    for packet in range(1 << tq["n"]):
        if zone(tq, packet) != full:
            continue
        dead = set(dead_vertices(tq, packet))
        if not dead:
            continue
        components, sink_positions = sink_sccs(tq, packet)
        component_of = {
            vertex: position
            for position, component in enumerate(components)
            for vertex in component
        }
        if any(not (dead & components[position]) for position in sink_positions):
            continue
        if any(component_of[vertex] not in sink_positions for vertex in dead):
            continue
        mu = (-1) ** len(sink_positions)
        answer[packet] = {
            "packet_mask": packet,
            "dead": sorted(dead),
            "sink_sccs": [
                sorted(components[position]) for position in sink_positions
            ],
            "sink_scc_count": len(sink_positions),
            "mu": mu,
            "signed_charge": mu * (-1) ** packet.bit_count(),
        }
    return answer


def maximal_alternating_cells(terms: dict[int, dict], n: int) -> list[dict]:
    coefficients = {
        packet: int(row["signed_charge"]) for packet, row in terms.items()
    }
    full = (1 << n) - 1
    candidates = []
    for base, base_sign in coefficients.items():
        available = full ^ base
        for directions in submasks(available):
            if all(
                coefficients.get(base | subset)
                == base_sign * (-1) ** subset.bit_count()
                for subset in submasks(directions)
            ):
                candidates.append(
                    (base, base | directions, directions, base_sign)
                )
    maximal = [
        row
        for row in candidates
        if not any(
            row != other
            and other[0] & row[0] == other[0]
            and row[1] & other[1] == row[1]
            for other in candidates
        )
    ]
    return [
        {
            "base": base,
            "top": top,
            "directions_mask": directions,
            "directions": bits(directions, n),
            "dimension": directions.bit_count(),
            "base_sign": sign,
        }
        for base, top, directions, sign in sorted(maximal)
    ]


def cell_current(cell: dict) -> Counter:
    return Counter(
        {
            cell["base"] | subset: cell["base_sign"]
            * (-1) ** subset.bit_count()
            for subset in submasks(cell["directions_mask"])
        }
    )


def branch_rows(tq: dict, projectives: list[int]) -> dict[int, list[int]]:
    incoming: dict[int, list[int]] = defaultdict(list)
    for source, target in tq["arrows"]:
        incoming[target].append(source)
    return {projective: sorted(incoming[projective]) for projective in projectives}


def apply_branch(
    current: Counter, projective: int, branches: dict[int, list[int]]
) -> Counter:
    answer = Counter()
    for mask, coefficient in current.items():
        if not (mask >> projective & 1):
            raise AssertionError(("outside upper face", projective, mask))
        reduced = mask & ~(1 << projective)
        for target in branches[projective]:
            answer[reduced | (1 << target)] += coefficient
    return Counter({mask: value for mask, value in answer.items() if value})


def private_zone(tq: dict, packet: int, projective: int) -> list[int]:
    without = packet & ~(1 << projective)
    lost = ((1 << tq["n"]) - 1) & ~zone(tq, without)
    return bits(lost, tq["n"])


def cell_faces(base: int, directions: int) -> set[tuple[int, int]]:
    coordinates = bits(directions, directions.bit_length())
    answer: set[tuple[int, int]] = set()

    def visit(index: int, face_base: int, face_directions: int) -> None:
        if index == len(coordinates):
            answer.add((face_base, face_directions))
            return
        coordinate = coordinates[index]
        visit(index + 1, face_base, face_directions | (1 << coordinate))
        visit(index + 1, face_base, face_directions)
        visit(index + 1, face_base | (1 << coordinate), face_directions)

    visit(0, base, 0)
    return answer


def matrix_rank(matrix: list[list[int]]) -> int:
    if not matrix:
        return 0
    work = [[Fraction(value) for value in row] for row in matrix]
    row = 0
    for column in range(len(work[0])):
        pivot = next(
            (
                index
                for index in range(row, len(work))
                if work[index][column]
            ),
            None,
        )
        if pivot is None:
            continue
        work[row], work[pivot] = work[pivot], work[row]
        divisor = work[row][column]
        work[row] = [value / divisor for value in work[row]]
        for index in range(len(work)):
            if index == row or not work[index][column]:
                continue
            factor = work[index][column]
            work[index] = [
                left - factor * right
                for left, right in zip(work[index], work[row])
            ]
        row += 1
        if row == len(work):
            break
    return row


def cubical_topology(
    generators: list[tuple[int, int]], coefficients: dict[int, int]
) -> dict:
    all_faces: set[tuple[int, int]] = set()
    for base, directions in generators:
        all_faces |= cell_faces(base, directions)
    by_dimension: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for cell in sorted(all_faces):
        by_dimension[cell[1].bit_count()].append(cell)

    boundary_ranks = {}
    for dimension in range(1, max(by_dimension) + 1):
        domain = by_dimension[dimension]
        codomain = by_dimension[dimension - 1]
        row_of = {cell: index for index, cell in enumerate(codomain)}
        matrix = [[0 for _ in domain] for _ in codomain]
        for column, (base, directions) in enumerate(domain):
            for position, coordinate in enumerate(
                bits(directions, directions.bit_length())
            ):
                remaining = directions & ~(1 << coordinate)
                sign = (-1) ** position
                matrix[
                    row_of[(base | (1 << coordinate), remaining)]
                ][column] += sign
                matrix[row_of[(base, remaining)]][column] -= sign
        boundary_ranks[dimension] = matrix_rank(matrix)

    vertices = [base for base, directions in by_dimension[0]]
    adjacency = {vertex: set() for vertex in vertices}
    for base, directions in by_dimension[1]:
        coordinate = bits(directions, directions.bit_length())[0]
        top = base | (1 << coordinate)
        adjacency[base].add(top)
        adjacency[top].add(base)
    components = []
    unseen = set(vertices)
    while unseen:
        root = min(unseen)
        component = {root}
        stack = [root]
        unseen.remove(root)
        while stack:
            vertex = stack.pop()
            for neighbor in adjacency[vertex]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    component.add(neighbor)
                    stack.append(neighbor)
        components.append(component)

    return {
        "cell_counts_by_dimension": {
            str(dimension): len(cells)
            for dimension, cells in sorted(by_dimension.items())
        },
        "boundary_ranks": {
            str(dimension): rank
            for dimension, rank in sorted(boundary_ranks.items())
        },
        "beta_0": len(vertices) - boundary_ranks.get(1, 0),
        "beta_1": len(by_dimension[1])
        - boundary_ranks.get(1, 0)
        - boundary_ranks.get(2, 0),
        "components": [
            {
                "minimum_mask": min(component),
                "vertex_count": len(component),
                "current_augmentation": sum(
                    coefficients[vertex] for vertex in component
                ),
            }
            for component in sorted(components, key=min)
        ],
    }


def main() -> None:
    source = json.loads(SOURCE.read_text())
    assert source["algebra_configs"][CASE] == EXPECTED_CONFIG
    original = tq_from_mesh(source["mesh_data"][CASE])
    tq = reverse_tq(original)
    assert tq["n"] == 15
    assert exact_translation_incidence(original)
    assert exact_translation_incidence(tq)

    projectives = sorted(set(range(tq["n"])) - set(tq["tau"]))
    original_projectives = sorted(
        set(range(original["n"])) - set(original["tau"])
    )
    graph_sources = sorted(
        set(range(tq["n"])) - {target for _, target in tq["arrows"]}
    )
    reverse_boundary_rows = branch_rows(tq, projectives)
    original_branches = branch_rows(original, original_projectives)
    nu = nakayama_map(original)
    inverse_nu = {injective: projective for projective, injective in nu.items()}
    total_tau = dict(original["tau"])
    total_tau.update(nu)
    assert set(total_tau) == set(range(original["n"]))
    assert set(total_tau.values()) == set(range(original["n"]))
    inverse_total_tau = {target: source for source, target in total_tau.items()}
    assert projectives == [5, 6, 7, 8, 9]
    assert original_projectives == [0, 1, 2, 3, 4]
    assert graph_sources == [5, 7, 9]
    assert reverse_boundary_rows == {
        5: [],
        6: [5, 7],
        7: [],
        8: [7, 9],
        9: [],
    }
    assert nu == {0: 9, 1: 8, 2: 7, 3: 6, 4: 5}
    assert original_branches == {
        0: [1],
        1: [],
        2: [1, 3],
        3: [],
        4: [3],
    }

    terms = terminal_terms(tq)
    cells = maximal_alternating_cells(terms, tq["n"])
    assert len(terms) == 80
    assert len(cells) == 6
    expected_cells = [
        (14683, 32763, 18080, -1),
        (15694, 16367, 673, -1),
        (15694, 32750, 17056, -1),
        (27978, 28650, 672, 1),
        (31054, 31742, 688, -1),
        (31054, 32750, 1696, -1),
    ]
    assert [
        (
            cell["base"],
            cell["top"],
            cell["directions_mask"],
            cell["base_sign"],
        )
        for cell in cells
    ] == expected_cells

    enriched_cells = []
    for cell in cells:
        fixed = [
            projective
            for projective in projectives
            if cell["base"] >> projective & 1
        ]
        varying = [
            projective
            for projective in projectives
            if cell["directions_mask"] >> projective & 1
        ]
        assert fixed == [6, 8]
        assert varying == [5, 7, 9]
        assert private_zone(tq, cell["base"], 6) == [5]
        assert private_zone(tq, cell["base"], 8) == [9]

        owner_map = {str(wall): inverse_nu[wall] for wall in fixed}
        assert owner_map == {"6": 3, "8": 1}
        mapped_cell = {
            "base": map_mask(cell["base"], inverse_total_tau),
            "directions_mask": map_mask(
                cell["directions_mask"], inverse_total_tau
            ),
            "base_sign": cell["base_sign"],
        }
        current = cell_current(mapped_cell)
        branch_images = {
            str(wall): [
                {"mask": mask, "coefficient": coefficient}
                for mask, coefficient in sorted(
                    apply_branch(
                        current, inverse_nu[wall], original_branches
                    ).items()
                )
            ]
            for wall in fixed
        }
        assert branch_images == {"6": [], "8": []}

        base_term = terms[cell["base"]]
        enriched_cells.append(
            {
                **cell,
                "base_vertices": bits(cell["base"], tq["n"]),
                "top_vertices": bits(cell["top"], tq["n"]),
                "fixed_projectives": fixed,
                "varying_projectives": varying,
                "base_dead": base_term["dead"],
                "base_sink_sccs": base_term["sink_sccs"],
                "private_zone_after_fixed_projective_deletion": {
                    "6": [5],
                    "8": [9],
                },
                "inverse_total_translation": {
                    "mapped_base": mapped_cell["base"],
                    "mapped_directions_mask": mapped_cell[
                        "directions_mask"
                    ],
                    "mapped_directions": bits(
                        mapped_cell["directions_mask"], tq["n"]
                    ),
                    "fixed_wall_to_owner_projective": owner_map,
                },
                "fixed_owner_branch_images_of_alternating_current": branch_images,
                "fixed_owner_radical_branches": {
                    str(wall): original_branches[inverse_nu[wall]]
                    for wall in fixed
                },
            }
        )

    coefficients = {
        packet: int(row["signed_charge"]) for packet, row in terms.items()
    }
    topology = cubical_topology(
        [
            (cell["base"], cell["directions_mask"])
            for cell in enriched_cells
        ],
        coefficients,
    )
    assert topology["cell_counts_by_dimension"] == {
        "0": 80,
        "1": 184,
        "2": 164,
        "3": 70,
        "4": 14,
        "5": 1,
    }
    assert topology["boundary_ranks"] == {
        "1": 77,
        "2": 107,
        "3": 57,
        "4": 13,
        "5": 1,
    }
    assert (topology["beta_0"], topology["beta_1"]) == (3, 0)
    assert all(
        row["current_augmentation"] == 0 for row in topology["components"]
    )
    cell_vertices = {
        cell_base | subset
        for cell_base, directions in [
            (cell["base"], cell["directions_mask"])
            for cell in enriched_cells
        ]
        for subset in submasks(directions)
    }
    assert set(coefficients) == cell_vertices, (
        sorted(set(coefficients) - cell_vertices),
        sorted(cell_vertices - set(coefficients)),
    )
    assert all(
        coefficients[packet ^ (1 << 5)] == -coefficient
        for packet, coefficient in coefficients.items()
    )

    date = datetime.now().astimezone().isoformat(timespec="seconds")
    source_hash = sha256(SOURCE.read_bytes()).hexdigest()
    payload = {
        "name": "terminal_multifixed_a5_allocation",
        "date": date,
        "command": COMMAND,
        "scope": (
            "the reverse shore of the split hereditary Dynkin A5 algebra "
            "1->2<-3->4<-5; all 2^15 killed packets checked"
        ),
        "conventions": {
            "modules": "right modules",
            "terminal_charge": "(-1)^(|C|+number of sink SCCs)",
            "cell": "[base;directions], with the stored sign alternating on every direction",
            "shore": "S, computed as the reversed exact translation quiver",
        },
        "source_artifact": {
            "path": str(SOURCE.relative_to(ROOT)),
            "sha256": source_hash,
            "case": CASE,
            "algebra_config": EXPECTED_CONFIG,
        },
        "actual_AR_checks": {
            "indecomposable_count": tq["n"],
            "exact_translation_incidence_original": True,
            "exact_translation_incidence_reverse": True,
            "projective_wall": projectives,
            "graph_sources": graph_sources,
            "projective_boundary_arrows": [
                [5, 6],
                [7, 6],
                [7, 8],
                [9, 8],
            ],
            "reverse_boundary_predecessors": {
                str(projective): rows
                for projective, rows in reverse_boundary_rows.items()
            },
            "nakayama_on_original_projectives": {
                str(projective): injective
                for projective, injective in nu.items()
            },
            "fixed_reverse_wall_to_original_owner": {"6": 3, "8": 1},
            "original_owner_radical_branches": {"3": [], "1": []},
        },
        "terminal_family": {
            "term_count": len(terms),
            "total_charge": sum(coefficients.values()),
            "maximal_alternating_cell_count": len(cells),
            "cells": enriched_cells,
        },
        "allocation_resolution": {
            "fixed_projectives_in_every_cell": [6, 8],
            "free_source_directions_in_every_cell": [5, 7, 9],
            "private_zone_locks": {"6": [5], "8": [9]},
            "owner_zero_branch_rows": {"6->3": [], "8->1": []},
            "general_radical_direction_absorption_not_used_for_witness": True,
            "both_fixed_owner_branch_images_are_zero": True,
            "global_source_coordinate_contraction": 5,
            "reserved_anchor_masks": [],
        },
        "anchor_relative_topology": topology,
        "status": {
            "actual_multi_fixed_maximal_cell_exists": True,
            "universal_no_multi_fixed_cell_exclusion_refuted": True,
            "primary_owner_ambiguity_changes_branch_image": False,
            "relative_H0_gate_passes": True,
            "relative_H1_gate_passes": True,
            "OP_counterexample": False,
        },
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# Multi-fixed terminal cells in hereditary alternating A5",
        "",
        f"Date: {date}",
        "",
        f"Command: `{COMMAND}`",
        "",
        "Scope: reverse shore of the split hereditary algebra `k(1->2<-3->4<-5)`; all `2^15` killed packets in its exact AR mesh.",
        "",
        "## Existence",
        "",
        "There are 80 terminal terms and six maximal alternating cells. Every cell fixes both projective wall coordinates `6,8` and varies the three graph-source projectives `5,7,9`. Thus an actual representation-finite module category does have genuinely multi-fixed maximal terminal cells.",
        "",
        "The projective boundary is `5->6<-7->8<-9`. Removing fixed projective `6` from a cell base loses vertex `5` from the full zone; removing `8` loses `9`. The fixed coordinates are therefore genuine private-zone locks, not visible varying faces.",
        "",
        "## Allocation and relative topology",
        "",
        "The fixed reverse-wall coordinates are `6=nu(P3)` and `8=nu(P1)`. After inverse total translation their actual owner projectives are `P3,P1`, and both are simple: `rad(P3)=rad(P1)=0`. Hence both branch maps are identically zero. Either primary allocation gives the same result, without a Cech correction.",
        "",
        "Coordinate `5` is a global source-toggle direction and contracts the entire terminal current before branching. There are no reserved anchors. The union of the six maximal cubes has `(beta_0,beta_1)=(3,0)`, and every connected component has current augmentation zero. Hence both relative `H_0` and `H_1` gates pass.",
        "",
        "This refutes a universal exclusion of multi-fixed terminal cells, but it is not an OP or weak-OP counterexample: the witness is absorbed by source-coordinate cancellation.",
        "",
        "## Source integrity",
        "",
        f"- `{SOURCE.relative_to(ROOT)}`: `{source_hash}`",
    ]
    OUTPUT_MD.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
