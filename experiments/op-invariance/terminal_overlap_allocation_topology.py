"""Certify fixed-face ownership for overlapping terminal wall packets.

The normalized cubical branch map is defined on an *upper wall face*, not on
every vertex which happens to lie on that face.  This discriminator separates
projective coordinates fixed in the base of an alternating terminal cube from
projective directions which only become fixed on an upper boundary face.

It reads the existing exact terminal, Nakayama, and branching certificates.
No new algebra or positive census is generated.

Run from the repository root with

    uv run python experiments/op-invariance/terminal_overlap_allocation_topology.py
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
TERMINAL_SOURCE = ROOT / "data/op-invariance/terminal_actual_boundary_residue_obstruction.json"
SCC_SOURCE = ROOT / "data/op-invariance/terminal_wall_charge_scc_probe.json"
RELAY_SOURCE = ROOT / "data/op-invariance/terminal_nakayama_boundary_relay.json"
BRANCH_SOURCE = ROOT / "data/op-invariance/terminal_branching_boundary_morse.json"
OUTPUT_JSON = ROOT / "data/op-invariance/terminal_overlap_allocation_topology.json"
OUTPUT_MD = ROOT / "results/op-invariance/terminal_overlap_allocation_topology.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/terminal_overlap_allocation_topology.py"
)
CONTROL_ORDER = ("nak2c3", "lollipop_dual", "loop_two_exits")


def source_hash(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def bits(mask: int, n: int) -> list[int]:
    return [coordinate for coordinate in range(n) if mask >> coordinate & 1]


def clean(counter: Counter) -> Counter:
    return Counter({key: value for key, value in counter.items() if value})


def counter_rows(counter: Counter) -> list[dict]:
    return [
        {"mask": mask, "coefficient": coefficient}
        for mask, coefficient in sorted(counter.items())
        if coefficient
    ]


def maximal_alternating_cells(rows: list[dict], n: int) -> list[dict]:
    """Return maximal Boolean intervals on which the stored sign alternates."""
    coefficients = {
        int(row["packet_mask"]): int(row["signed_charge"]) for row in rows
    }
    full = (1 << n) - 1
    candidates = []
    for base, base_sign in coefficients.items():
        available = full ^ base
        directions = available
        while True:
            subset = directions
            valid = True
            while True:
                expected = base_sign * (-1) ** subset.bit_count()
                if coefficients.get(base | subset) != expected:
                    valid = False
                    break
                if subset == 0:
                    break
                subset = (subset - 1) & directions
            if valid:
                candidates.append((base, base | directions, directions, base_sign))
            if directions == 0:
                break
            directions = (directions - 1) & available

    maximal = []
    for row in candidates:
        base, top, _, _ = row
        contained = any(
            row != other
            and other[0] & base == other[0]
            and top & other[1] == top
            for other in candidates
        )
        if not contained:
            maximal.append(row)
    maximal.sort(key=lambda row: (row[0], row[1], row[2]))
    return [
        {
            "base": base,
            "top": top,
            "directions_mask": directions,
            "directions": bits(directions, n),
            "base_sign": sign,
            "dimension": directions.bit_count(),
        }
        for base, top, directions, sign in maximal
    ]


def maximal_support_cells(masks: set[int], n: int) -> list[dict]:
    """Maximal cubical intervals all of whose vertices lie in ``masks``."""
    full = (1 << n) - 1
    candidates = []
    for base in masks:
        available = full ^ base
        directions = available
        while True:
            subset = directions
            valid = True
            while True:
                if base | subset not in masks:
                    valid = False
                    break
                if subset == 0:
                    break
                subset = (subset - 1) & directions
            if valid:
                candidates.append((base, base | directions, directions))
            if directions == 0:
                break
            directions = (directions - 1) & available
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
    maximal.sort()
    return [
        {
            "base": base,
            "top": top,
            "directions_mask": directions,
            "directions": bits(directions, n),
            "dimension": directions.bit_count(),
        }
        for base, top, directions in maximal
    ]


def cell_faces(base: int, directions: int) -> set[tuple[int, int]]:
    """All cubical faces as (base, direction-mask)."""
    coordinates = bits(directions, directions.bit_length())
    faces: set[tuple[int, int]] = set()

    def visit(index: int, face_base: int, face_directions: int) -> None:
        if index == len(coordinates):
            faces.add((face_base, face_directions))
            return
        coordinate = coordinates[index]
        visit(index + 1, face_base, face_directions | (1 << coordinate))
        visit(index + 1, face_base, face_directions)
        visit(index + 1, face_base | (1 << coordinate), face_directions)

    visit(0, base, 0)
    return faces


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


def cubical_betti(generators: list[tuple[int, int]]) -> dict:
    all_faces: set[tuple[int, int]] = set()
    for base, directions in generators:
        all_faces |= cell_faces(base, directions)
    by_dimension: dict[int, list[tuple[int, int]]] = {}
    for cell in sorted(all_faces):
        by_dimension.setdefault(cell[1].bit_count(), []).append(cell)

    boundary_ranks = {}
    for dimension in range(1, max(by_dimension, default=0) + 1):
        domain = by_dimension.get(dimension, [])
        codomain = by_dimension.get(dimension - 1, [])
        row_of = {cell: index for index, cell in enumerate(codomain)}
        matrix = [[0 for _ in domain] for _ in codomain]
        for column, (base, directions) in enumerate(domain):
            for position, coordinate in enumerate(bits(directions, directions.bit_length())):
                remaining = directions & ~(1 << coordinate)
                sign = (-1) ** position
                matrix[row_of[(base | (1 << coordinate), remaining)]][column] += sign
                matrix[row_of[(base, remaining)]][column] -= sign
        boundary_ranks[dimension] = matrix_rank(matrix)

    c0 = len(by_dimension.get(0, []))
    c1 = len(by_dimension.get(1, []))
    beta0 = c0 - boundary_ranks.get(1, 0)
    beta1 = c1 - boundary_ranks.get(1, 0) - boundary_ranks.get(2, 0)
    return {
        "cell_counts_by_dimension": {
            str(dimension): len(cells)
            for dimension, cells in sorted(by_dimension.items())
        },
        "boundary_ranks": {
            str(dimension): rank for dimension, rank in sorted(boundary_ranks.items())
        },
        "beta_0": beta0,
        "beta_1": beta1,
    }


def map_mask(mask: int, mapping: dict[int, int]) -> int:
    return sum(1 << target for source, target in mapping.items() if mask >> source & 1)


def branches(control: dict) -> dict[int, list[tuple[int, int]]]:
    answer = {}
    for row in control["boundary_defects"]:
        if row["type"] != "projective":
            continue
        projective = int(row["vertex"])
        answer[projective] = [
            (target, -int(coefficient))
            for target, coefficient in enumerate(row["row"])
            if coefficient < 0
        ]
    return answer


def apply_branch(counter: Counter, projective: int, branch_rows: dict) -> Counter:
    answer = Counter()
    for mask, coefficient in counter.items():
        if not (mask >> projective & 1):
            raise AssertionError(("branch domain is not the upper face", projective, mask))
        reduced = mask & ~(1 << projective)
        for target, multiplicity in branch_rows[projective]:
            answer[reduced | (1 << target)] += coefficient * multiplicity
    return clean(answer)


def allocation_rows(raw_mask: int, live: list[int], branch_rows: dict) -> tuple[list[dict], Counter]:
    rows = []
    inclusion_exclusion = Counter()
    for selector in range(1, 1 << len(live)):
        allocated = [live[index] for index in range(len(live)) if selector >> index & 1]
        order_outputs = []
        for order in permutations(allocated):
            current = Counter({raw_mask: 1})
            for projective in order:
                current = apply_branch(current, projective, branch_rows)
            order_outputs.append(
                {"order": list(order), "output": counter_rows(current), "augmentation": sum(current.values())}
            )
        augmentations = {row["augmentation"] for row in order_outputs}
        expected = 1
        for projective in allocated:
            expected *= sum(multiplicity for _, multiplicity in branch_rows[projective])
        assert augmentations == {expected}
        coefficient = (-1) ** (len(allocated) + 1)
        canonical = Counter(
            {row["mask"]: row["coefficient"] for row in order_outputs[0]["output"]}
        )
        for mask, value in canonical.items():
            inclusion_exclusion[mask] += coefficient * value
        rows.append(
            {
                "allocated_projectives": allocated,
                "boolean_inclusion_exclusion_coefficient": coefficient,
                "expected_augmentation_product": expected,
                "orders": order_outputs,
            }
        )
    return rows, clean(inclusion_exclusion)


def normalized_cell_branch(
    base: int,
    directions: int,
    projective: int,
    branch_rows: dict,
) -> dict:
    if directions >> projective & 1 or not (base >> projective & 1):
        raise AssertionError("cell is not contained in the upper projective face")
    reduced = base & ~(1 << projective)
    outputs = Counter()
    summands = []
    for target, multiplicity in branch_rows[projective]:
        degenerate = bool(directions >> target & 1)
        output = None if degenerate else (reduced | (1 << target), directions)
        summands.append(
            {
                "branch_target": target,
                "multiplicity": multiplicity,
                "normalized_degenerate": degenerate,
                "output_base": None if output is None else output[0],
                "output_directions": None if output is None else bits(output[1], output[1].bit_length()),
            }
        )
        if output is not None:
            outputs[output] += multiplicity
    return {
        "summands": summands,
        "nondegenerate_outputs": [
            {
                "base": output_base,
                "directions_mask": output_directions,
                "directions": bits(output_directions, output_directions.bit_length()),
                "coefficient": coefficient,
            }
            for (output_base, output_directions), coefficient in sorted(outputs.items())
        ],
        "nondegenerate_top_cell_coefficient_sum": sum(outputs.values()),
    }


def main() -> None:
    terminal = json.loads(TERMINAL_SOURCE.read_text())
    scc = json.loads(SCC_SOURCE.read_text())
    relay = json.loads(RELAY_SOURCE.read_text())
    branch = json.loads(BRANCH_SOURCE.read_text())

    # Find the first reverse terminal vertex meeting more than one certified
    # Nakayama projective boundary face.
    first_multi = None
    multi_rows = []
    for name in CONTROL_ORDER:
        control = terminal["controls"][name]
        nu = {int(projective): int(image) for projective, image in control["total_tau_diagnostic"]["nu_on_projectives"].items()}
        for mask_text, row in sorted(control["S"]["terms"].items(), key=lambda item: int(item[0])):
            mask = int(mask_text)
            live = [projective for projective, image in sorted(nu.items()) if mask >> image & 1]
            if len(live) < 2:
                continue
            record = {
                "control": name,
                "mask": mask,
                "vertices": bits(mask, int(control["tq"]["n"])),
                "signed_charge": int(row["signed_charge"]),
                "live_projectives": live,
                "live_reverse_wall_coordinates": [nu[projective] for projective in live],
            }
            multi_rows.append(record)
            if first_multi is None:
                first_multi = record
    assert first_multi == multi_rows[0]
    assert first_multi["control"] == "loop_two_exits"
    assert first_multi["mask"] == 927

    loop = terminal["controls"]["loop_two_exits"]
    loop_n = int(loop["tq"]["n"])
    nu = {int(projective): int(image) for projective, image in loop["total_tau_diagnostic"]["nu_on_projectives"].items()}
    total_tau = {int(source): int(target) for source, target in loop["total_tau_diagnostic"]["total_tau"].items()}
    reverse_total_tau = {target: source for source, target in total_tau.items()}
    branch_rows = branches(loop)
    radical_multiplicities = {
        str(projective): sum(multiplicity for _, multiplicity in rows)
        for projective, rows in branch_rows.items()
    }
    assert radical_multiplicities == {"0": 3, "1": 0, "2": 0}

    first_raw = map_mask(first_multi["mask"], reverse_total_tau)
    first_allocations, first_ie = allocation_rows(
        first_raw, first_multi["live_projectives"], branch_rows
    )
    assert {row["expected_augmentation_product"] for row in first_allocations} == {0, 3}
    assert sum(first_ie.values()) == 3

    triple = next(row for row in multi_rows if row["control"] == "loop_two_exits" and len(row["live_projectives"]) == 3)
    triple_raw = map_mask(triple["mask"], reverse_total_tau)
    triple_allocations, triple_ie = allocation_rows(
        triple_raw, triple["live_projectives"], branch_rows
    )
    assert sum(triple_ie.values()) == 3

    loop_cells = maximal_alternating_cells(
        [
            {"packet_mask": int(mask), "signed_charge": int(row["signed_charge"])}
            for mask, row in loop["S"]["terms"].items()
        ],
        loop_n,
    )
    assert loop_cells == [
        {
            "base": 911,
            "top": 1023,
            "directions_mask": (1 << 4) | (1 << 5) | (1 << 6),
            "directions": [4, 5, 6],
            "base_sign": -1,
            "dimension": 3,
        }
    ]
    source_cell = loop_cells[0]
    fixed_owners = [projective for projective, image in sorted(nu.items()) if source_cell["base"] >> image & 1]
    varying_owners = [projective for projective, image in sorted(nu.items()) if source_cell["directions_mask"] >> image & 1]
    assert fixed_owners == [0]
    assert varying_owners == [1, 2]

    mapped_base = map_mask(source_cell["base"], reverse_total_tau)
    mapped_directions = map_mask(source_cell["directions_mask"], reverse_total_tau)
    assert bits(mapped_directions, loop_n) == [1, 2, 10]
    normalized_image = normalized_cell_branch(
        mapped_base,
        mapped_directions,
        0,
        branch_rows,
    )
    assert normalized_image["nondegenerate_outputs"] == [
        {
            "base": 1008,
            "directions_mask": (1 << 1) | (1 << 2) | (1 << 10),
            "directions": [1, 2, 10],
            "coefficient": 1,
        }
    ]

    # Upper-face incidence of the two varying projective coordinates.
    face_rows = []
    ordered_directions = source_cell["directions"]
    for projective in varying_owners:
        wall_coordinate = nu[projective]
        position = ordered_directions.index(wall_coordinate)
        remaining = source_cell["directions_mask"] & ~(1 << wall_coordinate)
        face_rows.append(
            {
                "projective": projective,
                "reverse_wall_coordinate": wall_coordinate,
                "direction_position_zero_based": position,
                "upper_face_incidence_sign": (-1) ** position,
                "upper_face_base": source_cell["base"] | (1 << wall_coordinate),
                "upper_face_directions": bits(remaining, loop_n),
                "branch_augmentation": int(radical_multiplicities[str(projective)]),
            }
        )
    assert [row["upper_face_incidence_sign"] for row in face_rows] == [1, -1]

    codimension_two_orders = [
        {"order": [1, 2], "incidence_sign": 1},
        {"order": [2, 1], "incidence_sign": -1},
    ]
    assert sum(row["incidence_sign"] for row in codimension_two_orders) == 0

    loop_source_topology = cubical_betti(
        [(source_cell["base"], source_cell["directions_mask"])]
    )
    target_cell = normalized_image["nondegenerate_outputs"][0]
    loop_target_topology = cubical_betti(
        [(target_cell["base"], target_cell["directions_mask"])]
    )
    assert (loop_source_topology["beta_0"], loop_source_topology["beta_1"]) == (1, 0)
    assert (loop_target_topology["beta_0"], loop_target_topology["beta_1"]) == (1, 0)
    assert relay["controls"]["loop_two_exits"]["source_residual_masks"] == []
    assert relay["controls"]["loop_two_exits"]["target_residual_masks"] == []

    # Anchor-bearing comparison: after reserving 122/123, the actual lollipop
    # complement is generated by two disjoint squares.
    lollipop_current = branch["controls"]["lollipop_dual"]["anchor_priority_chain_map"]["anchor_priority_full_complement"]["current"]
    lollipop_cells = maximal_support_cells(
        {int(row["mask"]) for row in lollipop_current}, 7
    )
    assert {(cell["base"], tuple(cell["directions"])) for cell in lollipop_cells} == {
        (114, (0, 2)),
        (120, (0, 2)),
    }
    lollipop_topology = cubical_betti(
        [(cell["base"], cell["directions_mask"]) for cell in lollipop_cells]
    )
    assert (lollipop_topology["beta_0"], lollipop_topology["beta_1"]) == (2, 0)
    component_augmentations = []
    for cell in lollipop_cells:
        vertices = {
            cell["base"] | subset
            for subset in range(1 << 7)
            if subset & ~cell["directions_mask"] == 0
        }
        augmentation = sum(
            int(row["coefficient"])
            for row in lollipop_current
            if int(row["mask"]) in vertices
        )
        component_augmentations.append(augmentation)
    assert component_augmentations == [0, 0]

    # Search every exact terminal family already in the terminal-SCC battery
    # for a maximal alternating cell fixed in two projective wall faces.
    screen = {}
    multi_fixed_cells = []
    first_apparent_multi = None
    for name, sides in scc["cases"].items():
        screen[name] = {}
        for side, case in sides.items():
            n = int(case["n"])
            wall = set(map(int, case["projectives"]))
            cells = maximal_alternating_cells(case["terminal_terms"], n)
            fixed_histogram = Counter()
            varying_histogram = Counter()
            enriched = []
            for cell in cells:
                fixed = sorted(projective for projective in wall if cell["base"] >> projective & 1)
                varying = sorted(projective for projective in wall if cell["directions_mask"] >> projective & 1)
                fixed_histogram[len(fixed)] += 1
                varying_histogram[len(varying)] += 1
                if len(fixed) >= 2:
                    record = {"control": name, "side": side, **cell, "fixed_projectives": fixed, "varying_projectives": varying}
                    multi_fixed_cells.append(record)
                    enriched.append(record)
            for row in case["terminal_terms"]:
                live = [projective for projective in wall if int(row["packet_mask"]) >> projective & 1]
                if len(live) >= 2 and first_apparent_multi is None:
                    containing = [
                        cell
                        for cell in cells
                        if cell["base"] & int(row["packet_mask"]) == cell["base"]
                        and int(row["packet_mask"]) & cell["top"] == int(row["packet_mask"])
                    ]
                    first_apparent_multi = {
                        "control": name,
                        "side": side,
                        "mask": int(row["packet_mask"]),
                        "live_projectives": sorted(live),
                        "containing_maximal_cells": containing,
                    }
            screen[name][side] = {
                "terminal_term_count": len(case["terminal_terms"]),
                "maximal_alternating_cell_count": len(cells),
                "fixed_projective_count_histogram": {str(key): value for key, value in sorted(fixed_histogram.items())},
                "varying_projective_count_histogram": {str(key): value for key, value in sorted(varying_histogram.items())},
                "multi_fixed_maximal_cells": enriched,
            }
    assert multi_fixed_cells == []
    assert first_apparent_multi["control"] == "inward_A3"
    assert first_apparent_multi["side"] == "S"
    assert first_apparent_multi["mask"] == 27
    assert any(
        cell["base"] == 19 and cell["directions"] == [3, 5]
        for cell in first_apparent_multi["containing_maximal_cells"]
    )

    date = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "name": "terminal_overlap_allocation_topology",
        "date": date,
        "command": COMMAND,
        "scope": (
            "fixed exact terminal controls already present in the terminal-SCC, "
            "Nakayama-relay, and branching artifacts; no new algebra census"
        ),
        "conventions": {
            "modules": "right modules",
            "terminal_charge": "(-1)^(|C|+s(C))",
            "cubical_cell": "[base;directions], coordinates in base fixed to 1",
            "upper_face_owner": "P owns a whole cell iff its wall coordinate is fixed in the base",
        },
        "source_hashes": {
            str(path.relative_to(ROOT)): source_hash(path)
            for path in (TERMINAL_SOURCE, SCC_SOURCE, RELAY_SOURCE, BRANCH_SOURCE)
        },
        "first_certified_multi_boundary_vertex": first_multi,
        "loop_multi_boundary_vertices": multi_rows,
        "loop_radical_multiplicities": radical_multiplicities,
        "first_vertex_allocation_rows": first_allocations,
        "first_vertex_boolean_inclusion_exclusion_output": counter_rows(first_ie),
        "first_vertex_boolean_inclusion_exclusion_augmentation": sum(first_ie.values()),
        "first_three_face_vertex": triple,
        "three_face_allocation_rows": triple_allocations,
        "three_face_boolean_inclusion_exclusion_output": counter_rows(triple_ie),
        "three_face_boolean_inclusion_exclusion_augmentation": sum(triple_ie.values()),
        "loop_source_cell": {
            **source_cell,
            "fixed_projective_owners": fixed_owners,
            "varying_projective_directions": varying_owners,
            "mapped_base_before_projective_deletion": mapped_base,
            "mapped_directions": bits(mapped_directions, loop_n),
            "vertex_branch_augmentation_for_primary_owner": int(radical_multiplicities["0"]),
            "normalized_cell_branch": normalized_image,
        },
        "loop_upper_face_secondary_owners": face_rows,
        "loop_codimension_two_incidence_orders": codimension_two_orders,
        "anchor_relative_topology": {
            "loop_anchor_masks": [],
            "loop_source_full_cube": loop_source_topology,
            "loop_target_full_cube": loop_target_topology,
            "lollipop_reserved_anchor_masks": [122, 123],
            "lollipop_minimal_complement_generators": lollipop_cells,
            "lollipop_minimal_complement": lollipop_topology,
            "lollipop_component_augmentations": component_augmentations,
        },
        "existing_exact_terminal_cell_screen": screen,
        "first_apparent_multiwall_vertex_in_screen": first_apparent_multi,
        "multi_fixed_maximal_cell_count": len(multi_fixed_cells),
        "status": {
            "loop_vertexwise_owner_choice_changes_augmentation": True,
            "loop_whole_cell_has_unique_fixed_face_owner": True,
            "loop_relative_H0_gate_passes": True,
            "loop_relative_H1_gate_passes": True,
            "lollipop_relative_H0_gate_passes": component_augmentations == [0, 0],
            "lollipop_relative_H1_gate_passes": lollipop_topology["beta_1"] == 0,
            "multi_fixed_maximal_cell_found_in_existing_screen": False,
        },
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# Terminal overlap allocation and anchor topology",
        "",
        f"Date: {date}",
        "",
        f"Command: `{COMMAND}`",
        "",
        "Scope: existing exact terminal controls only; no new algebra census.",
        "",
        "## Fixed-face outcome",
        "",
        "A cubical cell `[S;D]` lies in the upper wall face `P=1` exactly when `P` is fixed in `S`. If `P` is a direction in `D`, only its upper codimension-one face is wall-owned. The two routes to a codimension-two all-upper face carry opposite cubical incidence signs; after branch replacement their equal-augmentation order maps are homotopic by the existing cubical contraction.",
        "",
        "## First certified multi-wall vertex",
        "",
        "The first such vertex in the Nakayama-certified branching controls is loop mask `927`, meeting `nu(P0)=3` and `nu(P1)=4`. Vertexwise owner choices have augmentations `3` and `0`, so they are not homotopic as augmented maps. The full eight-term source current is instead the single cube `[911;4,5,6]`: only `P0` is fixed, while `P1,P2` are directions. Thus its normalized primary owner is unique.",
        "",
        "For `P0`, two radical branches collide with directions and become normalized degeneracies; the third produces exactly `[1008;1,2,10]` with coefficient one. The source and target cubes both have `(beta_0,beta_1)=(1,0)`, and the loop has no reserved anchors.",
        "",
        "## Anchor comparison and next-cell screen",
        "",
        "After reserving lollipop anchors `122/123`, the minimal actual complement is two disjoint filled squares. Its Betti pair is `(2,0)`, and the terminal current has augmentation zero on both components, so both relative `H_0` and `H_1` gates pass.",
        "",
        "Across both shores of all seven exact terminal-SCC controls, no maximal alternating terminal cell is fixed in two projective wall coordinates. Apparent multi-wall vertices already occur in inward `A3` (mask `27`), but it lies in the square `[19;3,5]`, with wall `4` fixed and walls `3,5` varying. Hence the current exact screen contains no genuine multi-fixed cell on which primary owner allocation remains unresolved.",
        "",
        "## Exact limitation",
        "",
        "This proves the normalized-cell ownership and face-incidence rule, and it resolves the apparent loop overlap. It does not prove that every actual terminal current admits such a one-fixed-wall cubulation. A maximal terminal cell with two wall coordinates fixed in its base remains the first genuine allocation test; none occurs in the existing seven-control screen.",
        "",
        "## Source integrity",
        "",
    ]
    lines.extend(
        f"- `{path.relative_to(ROOT)}`: `{source_hash(path)}`"
        for path in (TERMINAL_SOURCE, SCC_SOURCE, RELAY_SOURCE, BRANCH_SOURCE)
    )
    OUTPUT_MD.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
