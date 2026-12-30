"""Audit multi-fixed terminal cells for the cyclic Nakayama algebra kC3/J^3.

This fixed mechanism test reconstructs the exact AR mesh with QPA, identifies
the modules by top and length, verifies the uniserial mesh and the genuine
Nakayama permutation, and then recomputes:

* all terminal terms and the terminal-wall restriction on both shores;
* maximal alternating cells and the three genuinely two-fixed cells;
* the correctly handed original-owner branch currents;
* raw total-translation transport, second-step relay anchors, and
  anchor-relative cubical topology.

Run from the repository root with

    uv run python experiments/op-invariance/terminal_multifixed_cyclic_nakayama_c3j3.py
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import subprocess

from subcat.armesh import extract_mesh


ROOT = Path(__file__).resolve().parents[2]
OUTPUT_JSON = (
    ROOT / "data/op-invariance/terminal_multifixed_cyclic_nakayama_c3j3.json"
)
OUTPUT_MD = (
    ROOT / "results/op-invariance/terminal_multifixed_cyclic_nakayama_c3j3.md"
)
COMMAND = (
    "uv run python "
    "experiments/op-invariance/terminal_multifixed_cyclic_nakayama_c3j3.py"
)
CONFIG = {
    "vertices": ["0", "1", "2"],
    "arrows": [
        ["a", "0", "1"],
        ["b", "1", "2"],
        ["c", "2", "0"],
    ],
    "mono": [
        ["a", "b", "c"],
        ["b", "c", "a"],
        ["c", "a", "b"],
    ],
    "bi": [],
}
QPA_SOURCES = [
    ROOT / "lib/python/subcat/armesh.py",
    ROOT / "lib/python/subcat/nonsb_op_test.py",
    ROOT / "lib/python/subcat/qpa_pipeline_lib.py",
]


def gap_qpa_versions() -> dict[str, str]:
    program = (
        'Print("GAP ", GAPInfo.Version, "\\n"); '
        'LoadPackage("qpa"); '
        'p:=PackageInfo("qpa"); '
        'Print("QPA ", p[1].Version, "\\n"); QUIT;'
    )
    run = subprocess.run(
        ["gap", "-q", "-c", program],
        check=True,
        capture_output=True,
        text=True,
    )
    rows = {}
    for line in run.stdout.splitlines():
        if line.startswith("GAP ") or line.startswith("QPA "):
            name, version = line.split(maxsplit=1)
            rows[name] = version
    assert set(rows) == {"GAP", "QPA"}
    return rows


def bits(mask: int, n: int) -> list[int]:
    return [vertex for vertex in range(n) if mask >> vertex & 1]


def submasks(mask: int):
    subset = mask
    while True:
        yield subset
        if subset == 0:
            return
        subset = (subset - 1) & mask


def map_mask(mask: int, mapping: dict[int, int]) -> int:
    return sum(
        1 << mapping[vertex]
        for vertex in mapping
        if mask >> vertex & 1
    )


def counter_rows(counter: Counter) -> list[dict]:
    return [
        {"mask": mask, "coefficient": coefficient}
        for mask, coefficient in sorted(counter.items())
        if coefficient
    ]


def canonical_index(top: int, length: int) -> int:
    """P_a, S_a, M(a,2) have canonical indices a, 3+a, 6+a."""
    if length == 3:
        return top
    if length == 1:
        return 3 + top
    if length == 2:
        return 6 + top
    raise AssertionError((top, length))


def canonical_module_name(index: int) -> str:
    if index < 3:
        return f"P_{index}=M({index},3)"
    if index < 6:
        return f"S_{index - 3}=M({index - 3},1)"
    return f"L_{index - 6}=M({index - 6},2)"


def canonicalize_mesh(mesh: dict) -> tuple[dict, dict[int, int]]:
    mapping = {}
    labels = {}
    for qpa_index in range(int(mesh["n"])):
        top_vector = list(mesh["tops"][qpa_index])
        assert sum(top_vector) == 1
        top = top_vector.index(1)
        length = int(mesh["lens"][qpa_index])
        target = canonical_index(top, length)
        mapping[qpa_index] = target
        labels[target] = {"top": top, "length": length}
    assert set(mapping.values()) == set(range(9))

    canonical = {
        "n": 9,
        "lens": {mapping[x]: int(value) for x, value in mesh["lens"].items()},
        "proj": {mapping[x]: bool(value) for x, value in mesh["proj"].items()},
        "inj": {mapping[x]: bool(value) for x, value in mesh["inj"].items()},
        "tau": {
            mapping[source]: mapping[target]
            for source, target in mesh["tau"].items()
        },
        "mid": {
            mapping[target]: [mapping[source] for source in sources]
            for target, sources in mesh["mid"].items()
        },
        "radp": {
            mapping[target]: [mapping[source] for source in sources]
            for target, sources in mesh["radp"].items()
        },
        "module_labels": {
            str(index): {
                "name": canonical_module_name(index),
                **labels[index],
            }
            for index in range(9)
        },
    }
    return canonical, mapping


def translation_quiver(mesh: dict) -> dict:
    arrows = []
    for target in range(int(mesh["n"])):
        sources = mesh["radp"][target] if mesh["proj"][target] else mesh["mid"][target]
        arrows.extend((int(source), target) for source in sources)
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


def normalized_tq(tq: dict) -> tuple:
    return tuple(sorted(tq["arrows"])), tuple(sorted(tq["tau"].items()))


def relabel_tq(tq: dict, mapping: dict[int, int]) -> dict:
    return {
        "n": tq["n"],
        "arrows": [
            (mapping[source], mapping[target])
            for source, target in tq["arrows"]
        ],
        "tau": {
            mapping[source]: mapping[target]
            for source, target in tq["tau"].items()
        },
    }


def exact_translation_incidence(tq: dict) -> bool:
    multiplicity = Counter(tq["arrows"])
    return all(
        multiplicity[(source, target)]
        == multiplicity[(tq["tau"][target], source)]
        for target in tq["tau"]
        for source in range(tq["n"])
    )


def graph_sources(tq: dict) -> list[int]:
    return sorted(set(range(tq["n"])) - {target for _, target in tq["arrows"]})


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
        tau_rows.append(index[translate] if row and translate in vertex_set else None)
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
        reached = any(previous_one[position] for position in projective_positions)
        seen = set()
        while not reached and any(previous_one):
            state = (tuple(previous_two), tuple(previous_one))
            if state in seen:
                raise RuntimeError(("nonterminating ladder", packet, vertex))
            seen.add(state)
            current = [
                max(0, left - right)
                for left, right in zip(theta(previous_one), translate(previous_two))
            ]
            previous_two, previous_one = previous_one, current
            reached = any(previous_one[position] for position in projective_positions)
        if not reached:
            dead.append(vertex)
    return tuple(dead)


def induced_reachability(tq: dict, packet: int) -> dict[int, set[int]]:
    outgoing: dict[int, list[int]] = defaultdict(list)
    for source, target in tq["arrows"]:
        if packet >> source & 1 and packet >> target & 1:
            outgoing[source].append(target)
    answer = {}
    for start in bits(packet, tq["n"]):
        reached = {start}
        stack = [start]
        while stack:
            for target in outgoing[stack.pop()]:
                if target not in reached:
                    reached.add(target)
                    stack.append(target)
        answer[start] = reached
    return answer


def sink_sccs(tq: dict, packet: int) -> tuple[list[set[int]], list[int]]:
    reachability = induced_reachability(tq, packet)
    unseen = set(reachability)
    components = []
    while unseen:
        start = min(unseen)
        component = {
            vertex
            for vertex in unseen
            if vertex in reachability[start] and start in reachability[vertex]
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


def terminal_terms(tq: dict, *, require_wall: bool) -> dict[int, dict]:
    full = (1 << tq["n"]) - 1
    projective_mask = sum(
        1 << vertex for vertex in set(range(tq["n"])) - set(tq["tau"])
    )
    answer = {}
    for packet in range(1 << tq["n"]):
        if zone(tq, packet) != full:
            continue
        if require_wall and not packet & projective_mask:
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
            "vertices": bits(packet, tq["n"]),
            "dead": sorted(dead),
            "sink_sccs": [
                sorted(components[position]) for position in sink_positions
            ],
            "sink_scc_count": len(sink_positions),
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
                candidates.append((base, base | directions, directions, base_sign))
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
        if not mask >> projective & 1:
            raise AssertionError(("outside upper face", projective, mask))
        reduced = mask & ~(1 << projective)
        for target in branches[projective]:
            answer[reduced | (1 << target)] += coefficient
    return Counter({mask: value for mask, value in answer.items() if value})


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
            (index for index in range(row, len(work)) if work[index][column]),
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
    for dimension in range(1, max(by_dimension, default=0) + 1):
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
                matrix[row_of[(base | (1 << coordinate), remaining)]][column] += sign
                matrix[row_of[(base, remaining)]][column] -= sign
        boundary_ranks[dimension] = matrix_rank(matrix)

    vertices = [base for base, _ in by_dimension.get(0, [])]
    adjacency = {vertex: set() for vertex in vertices}
    for base, directions in by_dimension.get(1, []):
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
            for neighbor in adjacency[stack.pop()]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    component.add(neighbor)
                    stack.append(neighbor)
        components.append(component)

    c0 = len(by_dimension.get(0, []))
    c1 = len(by_dimension.get(1, []))
    return {
        "cell_counts_by_dimension": {
            str(dimension): len(cells)
            for dimension, cells in sorted(by_dimension.items())
        },
        "boundary_ranks": {
            str(dimension): rank
            for dimension, rank in sorted(boundary_ranks.items())
        },
        "beta_0": c0 - boundary_ranks.get(1, 0),
        "beta_1": c1 - boundary_ranks.get(1, 0) - boundary_ranks.get(2, 0),
        "components": [
            {
                "minimum_mask": min(component),
                "vertex_count": len(component),
                "vertices": sorted(component),
                "current_augmentation": sum(
                    coefficients.get(vertex, 0) for vertex in component
                ),
            }
            for component in sorted(components, key=min)
        ],
    }


def one_toggle_edges(terms: dict[int, dict], masks: set[int]) -> list[dict]:
    answer = []
    for lower in sorted(masks):
        for upper in sorted(masks):
            if lower >= upper or (lower ^ upper).bit_count() != 1:
                continue
            if terms[lower]["signed_charge"] != -terms[upper]["signed_charge"]:
                continue
            negative, positive = (
                (lower, upper)
                if terms[lower]["signed_charge"] == -1
                else (upper, lower)
            )
            answer.append(
                {
                    "negative": negative,
                    "positive": positive,
                    "toggle_coordinate": (lower ^ upper).bit_length() - 1,
                }
            )
    return answer


def relay_audit(
    tq: dict,
    total_tau: dict[int, int],
    q_terms: dict[int, dict],
    s_terms: dict[int, dict],
) -> dict:
    positive_anchors = []
    selected = []
    for source_plus, source_row in sorted(q_terms.items()):
        if source_row["signed_charge"] != 1:
            continue
        target_plus = map_mask(source_plus, total_tau)
        assert target_plus in s_terms
        assert s_terms[target_plus]["signed_charge"] == 1
        tests = []
        valid = []
        for source_minus, minus_row in sorted(q_terms.items()):
            difference = source_plus ^ source_minus
            if minus_row["signed_charge"] != -1 or difference.bit_count() != 1:
                continue
            toggle = difference.bit_length() - 1
            raw_coordinate = total_tau[toggle]
            raw_minus = map_mask(source_minus, total_tau)
            row = {
                "source_minus": source_minus,
                "source_toggle_vertex": toggle,
                "raw_image_coordinate": raw_coordinate,
                "raw_target_minus": raw_minus,
                "raw_target_is_negative_terminal": bool(
                    raw_minus in s_terms
                    and s_terms[raw_minus]["signed_charge"] == -1
                ),
            }
            if raw_coordinate not in tq["tau"]:
                row["relay_status"] = "tau_undefined_at_projective_raw_coordinate"
            else:
                relayed_coordinate = tq["tau"][raw_coordinate]
                relayed_target = target_plus ^ (1 << relayed_coordinate)
                row.update(
                    {
                        "relayed_coordinate": relayed_coordinate,
                        "relayed_target_minus": relayed_target,
                        "relay_status": (
                            "valid"
                            if relayed_target in s_terms
                            and s_terms[relayed_target]["signed_charge"] == -1
                            else "not_terminal"
                        ),
                    }
                )
                if row["relay_status"] == "valid":
                    valid.append(row)
            tests.append(row)
        anchor = {
            "source_plus": source_plus,
            "target_plus": target_plus,
            "adjacent_negative_tests": tests,
            "valid_relay_count": len(valid),
        }
        positive_anchors.append(anchor)
        if len(valid) == 1:
            row = valid[0]
            selected.append(
                {
                    "source_plus": source_plus,
                    "source_minus": row["source_minus"],
                    "source_toggle_vertex": row["source_toggle_vertex"],
                    "target_plus": target_plus,
                    "raw_image_coordinate": row["raw_image_coordinate"],
                    "raw_target_minus": row["raw_target_minus"],
                    "relayed_coordinate": row["relayed_coordinate"],
                    "target_minus": row["relayed_target_minus"],
                    "formula": "rho(x)=tau(hat_tau(x))",
                }
            )

    source_reserved = {
        mask
        for row in selected
        for mask in (row["source_minus"], row["source_plus"])
    }
    target_reserved = {
        mask
        for row in selected
        for mask in (row["target_minus"], row["target_plus"])
    }
    assert len(source_reserved) == 2 * len(selected)
    assert len(target_reserved) == 2 * len(selected)
    source_complement = set(q_terms) - source_reserved
    target_complement = set(s_terms) - target_reserved
    return {
        "positive_raw_anchor_count": len(positive_anchors),
        "positive_raw_anchors": positive_anchors,
        "selected_unique_second_step_relay_count": len(selected),
        "selected_unique_second_step_relays": selected,
        "source_reserved_masks": sorted(source_reserved),
        "target_reserved_masks": sorted(target_reserved),
        "source_complement_masks": sorted(source_complement),
        "target_complement_masks": sorted(target_complement),
        "source_complement_edges": one_toggle_edges(q_terms, source_complement),
        "target_complement_edges": one_toggle_edges(s_terms, target_complement),
    }


def terminal_transport(
    terms_q: dict[int, dict],
    terms_s: dict[int, dict],
    total_tau: dict[int, int],
) -> dict:
    rows = []
    for source, source_row in sorted(terms_q.items()):
        target = map_mask(source, total_tau)
        target_row = terms_s.get(target)
        rows.append(
            {
                "source": source,
                "target": target,
                "source_charge": source_row["signed_charge"],
                "target_charge": None if target_row is None else target_row["signed_charge"],
                "charge_preserved": bool(
                    target_row
                    and target_row["signed_charge"] == source_row["signed_charge"]
                ),
            }
        )
    return {
        "rows": rows,
        "bijection": {row["target"] for row in rows} == set(terms_s),
        "all_charges_preserved": all(row["charge_preserved"] for row in rows),
    }


def branch_cell_audit(
    shore: str,
    cells: list[dict],
    projectives: list[int],
    normalization: dict[int, int],
    owner_of_wall: dict[int, int],
    branches: dict[int, list[int]],
) -> list[dict]:
    answer = []
    for cell in cells:
        fixed_walls = [
            wall for wall in projectives if cell["base"] >> wall & 1
        ]
        mapped = {
            "base": map_mask(cell["base"], normalization),
            "directions_mask": map_mask(cell["directions_mask"], normalization),
            "base_sign": cell["base_sign"],
        }
        current = cell_current(mapped)
        owner_rows = []
        for wall in fixed_walls:
            owner = owner_of_wall[wall]
            assert mapped["base"] >> owner & 1
            assert len(branches[owner]) == 1
            target = branches[owner][0]
            assert mapped["base"] >> target & 1
            assert not mapped["directions_mask"] >> target & 1
            image = apply_branch(current, owner, branches)
            assert image
            output_base = mapped["base"] & ~(1 << owner)
            expected = Counter(
                {
                    output_base | subset: mapped["base_sign"]
                    * (-1) ** subset.bit_count()
                    for subset in submasks(mapped["directions_mask"])
                }
            )
            assert image == expected
            owner_rows.append(
                {
                    "fixed_wall_coordinate": wall,
                    "original_owner_projective": owner,
                    "original_owner_radical_branch": target,
                    "branch_is_fixed_in_mapped_base": True,
                    "branch_is_mapped_cell_direction": False,
                    "normalized_top_cell_degenerate": False,
                    "output_base": output_base,
                    "output_directions_mask": mapped["directions_mask"],
                    "output_directions": bits(mapped["directions_mask"], 9),
                    "branch_current": counter_rows(image),
                    "branch_current_augmentation": sum(image.values()),
                }
            )
        assert len(owner_rows) == 2
        assert owner_rows[0]["branch_current"] != owner_rows[1]["branch_current"]
        answer.append(
            {
                "shore": shore,
                **cell,
                "fixed_wall_coordinates": fixed_walls,
                "normalization_to_original_shore": {
                    "mapped_base": mapped["base"],
                    "mapped_directions_mask": mapped["directions_mask"],
                    "mapped_directions": bits(mapped["directions_mask"], 9),
                },
                "owner_images": owner_rows,
                "owner_images_nonzero_and_distinct": True,
            }
        )
    return answer


def add_counters(counters: list[Counter]) -> Counter:
    answer = Counter()
    for counter in counters:
        answer.update(counter)
    return Counter({mask: value for mask, value in answer.items() if value})


def current_from_rows(rows: list[dict]) -> Counter:
    return Counter({int(row["mask"]): int(row["coefficient"]) for row in rows})


def allocation_audit(q_branch_cells: list[dict], total_tau: dict[int, int]) -> dict:
    rows = []
    cell_by_base = {cell["base"]: cell for cell in q_branch_cells}
    ordered_bases = [459, 470, 485]
    for choices in product(*(cell_by_base[base]["fixed_wall_coordinates"] for base in ordered_bases)):
        generators = []
        currents = []
        selection = []
        allocation = dict(zip(ordered_bases, choices))
        for base, owner in allocation.items():
            cell = cell_by_base[base]
            image = next(
                row
                for row in cell["owner_images"]
                if row["original_owner_projective"] == owner
            )
            generators.append((image["output_base"], image["output_directions_mask"]))
            currents.append(current_from_rows(image["branch_current"]))
            selection.append(
                {
                    "source_cell_base": base,
                    "selected_original_owner": owner,
                    "output_base": image["output_base"],
                }
            )
        current = add_counters(currents)
        topology = cubical_topology(generators, current)
        assert topology["beta_1"] == 0
        assert all(row["current_augmentation"] == 0 for row in topology["components"])
        equivariant = all(
            allocation[map_mask(base, total_tau)] == total_tau[owner]
            for base, owner in allocation.items()
        )
        rows.append(
            {
                "selection": selection,
                "C3_equivariant": equivariant,
                "topology": topology,
            }
        )
    histogram = Counter(
        (
            row["topology"]["cell_counts_by_dimension"]["0"],
            row["topology"]["cell_counts_by_dimension"]["1"],
            row["topology"]["beta_0"],
            row["topology"]["beta_1"],
        )
        for row in rows
    )
    return {
        "allocation_count": len(rows),
        "rows": rows,
        "topology_histogram": [
            {
                "C0": int(key[0]),
                "C1": int(key[1]),
                "C2": 3,
                "beta_0": key[2],
                "beta_1": key[3],
                "allocation_count": count,
            }
            for key, count in sorted(histogram.items())
        ],
        "C3_equivariant_allocations": [
            row["selection"] for row in rows if row["C3_equivariant"]
        ],
    }


def boundary_cycles(generators: list[tuple[int, int]]) -> list[list[int]]:
    edge_counts = Counter()
    for base, directions in generators:
        assert directions.bit_count() == 2
        coordinates = bits(directions, 9)
        for coordinate in coordinates:
            other = next(x for x in coordinates if x != coordinate)
            for subset in (0, 1 << other):
                edge = tuple(sorted((base | subset, base | subset | (1 << coordinate))))
                edge_counts[edge] += 1
    boundary = [edge for edge, count in edge_counts.items() if count == 1]
    adjacency: dict[int, list[int]] = defaultdict(list)
    for source, target in boundary:
        adjacency[source].append(target)
        adjacency[target].append(source)
    assert all(len(neighbors) == 2 for neighbors in adjacency.values())
    cycles = []
    unseen = set(adjacency)
    while unseen:
        root = min(unseen)
        cycle = [root]
        previous = None
        current = root
        while True:
            following = next(
                neighbor for neighbor in adjacency[current] if neighbor != previous
            )
            if following == root:
                break
            cycle.append(following)
            previous, current = current, following
        unseen -= set(cycle)
        cycles.append(cycle)
    return sorted(cycles, key=len)


def main() -> None:
    backend_versions = gap_qpa_versions()
    raw_mesh = extract_mesh(CONFIG, timeout=180)
    assert raw_mesh is not None
    assert int(raw_mesh["n"]) == 9
    mesh, qpa_to_canonical = canonicalize_mesh(raw_mesh)
    assert mesh["proj"] == {index: index < 3 for index in range(9)}
    assert mesh["inj"] == {index: index < 3 for index in range(9)}

    expected_tau = {
        **{3 + top: 3 + (top + 1) % 3 for top in range(3)},
        **{6 + top: 6 + (top + 1) % 3 for top in range(3)},
    }
    expected_mid = {
        **{3 + top: [6 + top] for top in range(3)},
        **{
            6 + top: sorted([3 + (top + 1) % 3, top])
            for top in range(3)
        },
    }
    expected_radp = {top: [6 + (top + 1) % 3] for top in range(3)}
    assert mesh["tau"] == expected_tau
    assert {
        target: sorted(sources) for target, sources in mesh["mid"].items()
    } == expected_mid
    assert mesh["radp"] == expected_radp

    tq = translation_quiver(mesh)
    reverse = reverse_tq(tq)
    assert exact_translation_incidence(tq)
    assert exact_translation_incidence(reverse)
    assert graph_sources(tq) == graph_sources(reverse) == []
    projectives = sorted(set(range(9)) - set(tq["tau"]))
    reverse_projectives = sorted(set(range(9)) - set(reverse["tau"]))
    assert projectives == reverse_projectives == [0, 1, 2]
    branches = branch_rows(tq, projectives)
    assert branches == expected_radp

    # P_a=M(a,3) has socle S_(a+2), so I_a=P_(a+1).
    nu = {projective: (projective + 1) % 3 for projective in projectives}
    inverse_nu = {target: source for source, target in nu.items()}
    total_tau = {**tq["tau"], **nu}
    inverse_total_tau = {target: source for source, target in total_tau.items()}
    assert set(total_tau) == set(total_tau.values()) == set(range(9))
    assert all(
        total_tau[canonical_index(top, length)]
        == canonical_index((top + 1) % 3, length)
        for top in range(3)
        for length in (1, 2, 3)
    )
    assert normalized_tq(relabel_tq(tq, total_tau)) == normalized_tq(tq)
    assert normalized_tq(relabel_tq(tq, total_tau)) != normalized_tq(reverse)
    anti_isomorphism_failure_witness = {
        "original_arrow": [7, 0],
        "total_tau_image_arrow": [8, 1],
        "image_is_original_arrow": (8, 1) in set(tq["arrows"]),
        "image_is_reverse_arrow": (8, 1) in set(reverse["arrows"]),
    }
    assert anti_isomorphism_failure_witness == {
        "original_arrow": [7, 0],
        "total_tau_image_arrow": [8, 1],
        "image_is_original_arrow": True,
        "image_is_reverse_arrow": False,
    }

    all_terms = {
        "Q": terminal_terms(tq, require_wall=False),
        "S": terminal_terms(reverse, require_wall=False),
    }
    wall_terms = {
        "Q": terminal_terms(tq, require_wall=True),
        "S": terminal_terms(reverse, require_wall=True),
    }
    assert len(all_terms["Q"]) == len(all_terms["S"]) == 20
    assert len(wall_terms["Q"]) == len(wall_terms["S"]) == 18
    assert set(all_terms["Q"]) == set(all_terms["S"])
    assert set(wall_terms["Q"]) == set(wall_terms["S"])
    assert {
        mask: row["signed_charge"] for mask, row in all_terms["Q"].items()
    } == {
        mask: row["signed_charge"] for mask, row in all_terms["S"].items()
    }
    assert {
        mask: row["signed_charge"] for mask, row in wall_terms["Q"].items()
    } == {
        mask: row["signed_charge"] for mask, row in wall_terms["S"].items()
    }
    interior = sorted(set(all_terms["Q"]) - set(wall_terms["Q"]))
    assert interior == [448, 504]
    assert [all_terms["Q"][mask]["signed_charge"] for mask in interior] == [1, -1]
    assert sum(row["signed_charge"] for row in all_terms["Q"].values()) == 0
    assert sum(row["signed_charge"] for row in wall_terms["Q"].values()) == 0

    transport_all = terminal_transport(all_terms["Q"], all_terms["S"], total_tau)
    transport_wall = terminal_transport(wall_terms["Q"], wall_terms["S"], total_tau)
    assert transport_all["bijection"] and transport_all["all_charges_preserved"]
    assert transport_wall["bijection"] and transport_wall["all_charges_preserved"]

    shore_cells = {
        shore: maximal_alternating_cells(wall_terms[shore], 9)
        for shore in ("Q", "S")
    }
    assert shore_cells["Q"] == shore_cells["S"]
    assert len(shore_cells["Q"]) == 9
    multi_cells = {}
    for shore in ("Q", "S"):
        multi_cells[shore] = [
            cell
            for cell in shore_cells[shore]
            if sum(cell["base"] >> wall & 1 for wall in projectives) >= 2
        ]
        assert [
            (cell["base"], tuple(cell["directions"]))
            for cell in multi_cells[shore]
        ] == [(459, (4, 5)), (470, (3, 5)), (485, (3, 4))]

    identity = {vertex: vertex for vertex in range(9)}
    q_branch_cells = branch_cell_audit(
        "Q", multi_cells["Q"], projectives, identity, identity, branches
    )
    s_branch_cells = branch_cell_audit(
        "S",
        multi_cells["S"],
        reverse_projectives,
        inverse_total_tau,
        inverse_nu,
        branches,
    )
    q_images = {
        (row["output_base"], row["output_directions_mask"])
        for cell in q_branch_cells
        for row in cell["owner_images"]
    }
    s_images = {
        (row["output_base"], row["output_directions_mask"])
        for cell in s_branch_cells
        for row in cell["owner_images"]
    }
    assert q_images == s_images == {
        (458, 48),
        (457, 48),
        (468, 40),
        (466, 40),
        (484, 24),
        (481, 24),
    }

    all_wall_coefficients = {
        mask: int(row["signed_charge"]) for mask, row in wall_terms["Q"].items()
    }
    all_wall_generators = [
        (cell["base"], cell["directions_mask"]) for cell in shore_cells["Q"]
    ]
    full_wall_topology = cubical_topology(all_wall_generators, all_wall_coefficients)
    assert full_wall_topology["cell_counts_by_dimension"] == {
        "0": 18,
        "1": 27,
        "2": 9,
    }
    assert full_wall_topology["boundary_ranks"] == {"1": 17, "2": 9}
    assert (full_wall_topology["beta_0"], full_wall_topology["beta_1"]) == (1, 1)
    boundary = boundary_cycles(all_wall_generators)
    assert [len(cycle) for cycle in boundary] == [6, 12]
    assert set(boundary[0]) == {505, 506, 507, 508, 509, 510}

    multi_generators = [
        (cell["base"], cell["directions_mask"]) for cell in multi_cells["Q"]
    ]
    multi_topology = cubical_topology(multi_generators, all_wall_coefficients)
    assert multi_topology["cell_counts_by_dimension"] == {"0": 12, "1": 12, "2": 3}
    assert multi_topology["boundary_ranks"] == {"1": 9, "2": 3}
    assert (multi_topology["beta_0"], multi_topology["beta_1"]) == (3, 0)
    assert all(row["current_augmentation"] == 0 for row in multi_topology["components"])

    branch_generators = sorted(q_images)
    branch_current = add_counters(
        [
            current_from_rows(owner["branch_current"])
            for cell in q_branch_cells
            for owner in cell["owner_images"]
        ]
    )
    branch_topology = cubical_topology(branch_generators, branch_current)
    assert branch_topology["cell_counts_by_dimension"] == {"0": 18, "1": 21, "2": 6}
    assert branch_topology["boundary_ranks"] == {"1": 15, "2": 6}
    assert (branch_topology["beta_0"], branch_topology["beta_1"]) == (3, 0)
    assert all(row["current_augmentation"] == 0 for row in branch_topology["components"])

    relay = relay_audit(tq, total_tau, wall_terms["Q"], wall_terms["S"])
    assert relay["positive_raw_anchor_count"] == 9
    assert relay["selected_unique_second_step_relay_count"] == 6
    assert relay["source_reserved_masks"] == relay["target_reserved_masks"]
    multi_vertices = {
        base | subset
        for base, directions in multi_generators
        for subset in submasks(directions)
    }
    assert set(relay["source_reserved_masks"]) == multi_vertices
    expected_complement = [474, 489, 500, 505, 506, 508]
    assert relay["source_complement_masks"] == relay["target_complement_masks"] == expected_complement
    expected_edges = [
        {"negative": 474, "positive": 506, "toggle_coordinate": 5},
        {"negative": 489, "positive": 505, "toggle_coordinate": 4},
        {"negative": 500, "positive": 508, "toggle_coordinate": 3},
    ]
    assert relay["source_complement_edges"] == relay["target_complement_edges"] == expected_edges
    complement_generators = [
        (edge["negative"], 1 << edge["toggle_coordinate"])
        for edge in expected_edges
    ]
    complement_topology = cubical_topology(complement_generators, all_wall_coefficients)
    assert complement_topology["cell_counts_by_dimension"] == {"0": 6, "1": 3}
    assert complement_topology["boundary_ranks"] == {"1": 3}
    assert (complement_topology["beta_0"], complement_topology["beta_1"]) == (3, 0)
    assert all(row["current_augmentation"] == 0 for row in complement_topology["components"])

    branch_vertices = {
        base | subset
        for base, directions in branch_generators
        for subset in submasks(directions)
    }
    reserved = set(relay["source_reserved_masks"])
    assert not (branch_vertices & reserved)
    assert sorted(branch_vertices & set(wall_terms["Q"])) == expected_complement
    allocation = allocation_audit(q_branch_cells, total_tau)
    assert allocation["allocation_count"] == 8
    assert allocation["topology_histogram"] == [
        {"C0": 10, "C1": 11, "C2": 3, "beta_0": 2, "beta_1": 0, "allocation_count": 6},
        {"C0": 12, "C1": 12, "C2": 3, "beta_0": 3, "beta_1": 0, "allocation_count": 2},
    ]
    assert len(allocation["C3_equivariant_allocations"]) == 2

    date = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "name": "terminal_multifixed_cyclic_nakayama_c3j3",
        "date": date,
        "command": COMMAND,
        "scope": (
            "the exact split self-injective cyclic Nakayama algebra kC3/J^3; "
            "all 2^9 killed packets, both shores, and the terminal-wall restriction"
        ),
        "conventions": {
            "modules": "right-module AR convention inherited from the terminal campaign; QPA reconstruction canonicalized by module top and length",
            "canonical_indices": "P_a=a, S_a=3+a, L_a=M(a,2)=6+a, subscripts modulo 3",
            "terminal_charge": "(-1)^(|C|+number of sink SCCs)",
            "wall_restriction": "a terminal packet must contain an ambient projective coordinate on that shore",
            "reverse_branch_handedness": "pull a reverse cell back by inverse total translation and use rad_A of the original owner P=nu^-1(wall)",
        },
        "algebra_config": CONFIG,
        "exact_source_provenance": {
            "field": "GF(2)",
            "backend": "GAP/QPA AR knitting via subcat.armesh.extract_mesh",
            "GAP_version": backend_versions["GAP"],
            "QPA_version": backend_versions["QPA"],
            "experiment_script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
            "raw_qpa_mesh": raw_mesh,
            "canonicalization_rule": (
                "identify each QPA module by its unique simple top and total "
                "composition length, then relabel P_a=a, S_a=3+a, L_a=6+a"
            ),
        },
        "source_hashes": {
            str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest()
            for path in QPA_SOURCES
        },
        "exact_AR_reconstruction": {
            "qpa_indec_count": int(raw_mesh["n"]),
            "qpa_to_canonical": {
                str(source): target for source, target in sorted(qpa_to_canonical.items())
            },
            "canonical_modules": mesh["module_labels"],
            "projectives": projectives,
            "injectives": projectives,
            "tau": {str(source): target for source, target in sorted(tq["tau"].items())},
            "middle_terms": {
                str(target): sorted(sources) for target, sources in sorted(mesh["mid"].items())
            },
            "projective_radicals": {
                str(target): sources for target, sources in sorted(branches.items())
            },
            "arrows": [list(edge) for edge in tq["arrows"]],
            "exact_translation_incidence_Q": True,
            "exact_translation_incidence_S": True,
            "graph_sources_Q": [],
            "graph_sources_S": [],
        },
        "genuine_nakayama_handedness": {
            "composition_series": "P_a has factors S_a,S_(a+1),S_(a+2), hence P_a=I_(a+2) and nu(P_a)=I_a=P_(a+1)",
            "nu_on_original_projectives": {
                str(source): target for source, target in sorted(nu.items())
            },
            "inverse_nu_reverse_wall_to_original_owner": {
                str(source): target for source, target in sorted(inverse_nu.items())
            },
            "total_translation": {
                str(source): target for source, target in sorted(total_tau.items())
            },
            "total_translation_is_order_three_TQ_automorphism": True,
            "total_translation_is_not_TQ_anti_isomorphism": True,
            "anti_isomorphism_failure_witness": anti_isomorphism_failure_witness,
        },
        "terminal_families": {
            "all_terminal_count_each_shore": 20,
            "wall_terminal_count_each_shore": 18,
            "interior_nonwall_terms": [
                {"mask": mask, "charge": all_terms["Q"][mask]["signed_charge"]}
                for mask in interior
            ],
            "Q_and_S_all_signed_supports_equal": True,
            "Q_and_S_wall_signed_supports_equal": True,
            "Q_and_S_death_witnesses_need_not_equal": True,
            "wall_terms_Q": {
                str(mask): row for mask, row in sorted(wall_terms["Q"].items())
            },
            "wall_terms_S": {
                str(mask): row for mask, row in sorted(wall_terms["S"].items())
            },
            "maximal_wall_cells": shore_cells["Q"],
            "multi_fixed_cells_each_shore": 3,
        },
        "raw_global_transport": {
            "all_terminal_terms": transport_all,
            "wall_terminal_terms": transport_wall,
            "interpretation": (
                "globally charge-preserving special transport, despite failure "
                "to reverse the translation quiver; independent of branch allocation"
            ),
        },
        "corrected_owner_branch_currents": {
            "Q": q_branch_cells,
            "S": s_branch_cells,
            "normalized_Q_and_S_image_square_sets_equal": True,
            "normalized_image_squares": [
                {"base": base, "directions_mask": directions, "directions": bits(directions, 9)}
                for base, directions in sorted(q_images)
            ],
            "every_owner_image_nonzero_nondegenerate_and_pairwise_distinct_within_its_source_cell": True,
            "no_radical_direction_absorption": True,
        },
        "anchors_and_topology": {
            "relay": relay,
            "full_wall_complex": full_wall_topology,
            "full_wall_boundary_cycles": boundary,
            "inner_H1_cycle_vertices": boundary[0],
            "multi_fixed_source_union": multi_topology,
            "anchor_relative_complement": complement_topology,
            "all_owner_branch_image_union": branch_topology,
            "branch_image_union_disjoint_from_reserved_anchor_masks": True,
            "branch_image_union_terminal_intersection": expected_complement,
            "primary_allocations": allocation,
        },
        "verdict": {
            "actual_cyclic_multi_fixed_sector_survives": True,
            "allocation_maps_strictly_conflict": True,
            "relative_H0_H1_obstruction": False,
            "raw_global_terminal_transport_exists": True,
            "terminal_reversal_counterexample": False,
            "OP_counterexample": False,
        },
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# Cyclic Nakayama C3/J^3 multi-fixed terminal audit",
        "",
        f"Date: {date}",
        "",
        f"Command: `{COMMAND}`",
        "",
        "## Exact scope",
        "",
        "QPA reconstructs the nine indecomposables of `A=kC3/J^3`. Canonical labels are `P_a=M(a,3)`, `S_a=M(a,1)`, and `L_a=M(a,2)`, with subscripts modulo three. The exact mesh has `tau M(a,l)=M(a+1,l)` for `l<3`, `rad P_a=L_(a+1)`, and no graph sources.",
        "",
        "There are 20 terminal terms on each shore, but only 18 meet the projective wall. The two interior terms are `448(+)` and `504(-)`. On the 18-term wall family, both shores have the three genuinely two-fixed squares `[459;4,5]`, `[470;3,5]`, and `[485;3,4]`.",
        "",
        "## Handed branch verdict",
        "",
        "The genuine Nakayama map is `nu(P_a)=P_(a+1)`. Reverse-shore cells are pulled back by inverse total translation before applying the original radical rows. For every fixed owner on all three squares, the unique radical branch is fixed in the mapped base and is not a direction. Consequently every normalized top-cell image and every alternating branch current is nonzero; the two owner images of each source square are distinct. This is the first actual multi-fixed sector not removed by simple owners, radical-direction absorption, or an acyclic graph-source primitive.",
        "",
        "## Separate global transport",
        "",
        "Completed total translation rotates every module top by one. It is an order-three automorphism of the original translation quiver, not an anti-isomorphism, but it nevertheless permutes all 20 terminal terms and all 18 wall terms charge-preservingly. Thus the algebra is globally harmless for terminal reversal for a reason logically separate from resolving the branch-owner conflict.",
        "",
        "## Anchors and topology",
        "",
        "The full 18-term wall complex has `(C0,C1,C2)=(18,27,9)` and `(beta0,beta1)=(1,1)`; the inner hole is the six-cycle on masks `{505,506,507,508,509,510}`. The second-step audit has nine positive raw anchors and six unique relays. Their twelve reserved endpoints are exactly the vertices of the three multi-fixed squares. The complement is the three disjoint signed edges `474->506`, `489->505`, and `500->508`, so its relative topology is `(beta0,beta1)=(3,0)` with zero augmentation on every component.",
        "",
        "The union of all six correctly handed owner-image squares is anchor-disjoint, meets the terminal wall exactly in those six complementary masks, and has `(C0,C1,C2)=(18,21,6)` and `(beta0,beta1)=(3,0)`. Every one of the eight primary allocations also has `beta1=0` and componentwise zero current augmentation. Hence there is a strict allocation conflict but no relative `H0/H1` obstruction on this exact support; this does not by itself select a canonical normalized primary owner.",
        "",
        "This is not an OP, weak-OP, or terminal-reversal counterexample.",
    ]
    OUTPUT_MD.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
