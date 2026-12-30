"""Test canonical full-defect and additive-dimension corrections on A3/A4.

The input defects are the exact fixed certificates from the preceding
singleton-hammock probes.  This script derives the ordinary K_0 dimension
vectors from the stored hereditary line meshes, rather than fitting weights,
and tests the resulting signed and nonnegative current conditions.

Run from the repository root:

    uv run python experiments/op-invariance/characteristic_full_defect_correction_probe.py
"""
from __future__ import annotations

from collections import Counter, deque
from datetime import datetime
from fractions import Fraction
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
FLOW_INPUT = ROOT / "data/op-invariance/characteristic_flow_tangent_probe.json"
NULL_INPUT = (
    ROOT / "data/op-invariance/characteristic_tangent_null_homology_probe.json"
)
MESH_INPUT = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
OUT_JSON = ROOT / "data/op-invariance/characteristic_full_defect_correction_probe.json"
OUT_MD = ROOT / "results/op-invariance/characteristic_full_defect_correction_probe.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/characteristic_full_defect_correction_probe.py"
)


def add(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    return [x + y for x, y in zip(left, right)]


def subtract(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    return [x - y for x, y in zip(left, right)]


def sum_vectors(vectors: list[list[Fraction]], n: int) -> list[Fraction]:
    answer = [Fraction(0) for _ in range(n)]
    for vector in vectors:
        answer = add(answer, vector)
    return answer


def scale(coefficient: Fraction, vector: list[Fraction]) -> list[Fraction]:
    return [coefficient * value for value in vector]


def matvec_sum(
    coefficients: list[Fraction], vectors: list[list[Fraction]], rank: int
) -> list[Fraction]:
    return sum_vectors(
        [scale(coefficient, vector) for coefficient, vector in zip(coefficients, vectors)],
        rank,
    )


def solve_square(matrix: list[list[Fraction]], rhs: list[Fraction]) -> list[Fraction]:
    n = len(matrix)
    augmented = [row[:] + [value] for row, value in zip(matrix, rhs)]
    for column in range(n):
        pivot = next(
            (row for row in range(column, n) if augmented[row][column]), None
        )
        if pivot is None:
            raise AssertionError("singular mesh dimension system")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        pivot_value = augmented[column][column]
        augmented[column] = [value / pivot_value for value in augmented[column]]
        for row in range(n):
            if row == column or not augmented[row][column]:
                continue
            factor = augmented[row][column]
            augmented[row] = [
                value - factor * pivot_entry
                for value, pivot_entry in zip(augmented[row], augmented[column])
            ]
    return [augmented[row][-1] for row in range(n)]


def hereditary_line_dimension_vectors(mesh: dict, rank: int) -> list[list[Fraction]]:
    """Derive [M] in K_0 from projective tops and AR mesh additivity."""

    n = int(mesh["n"])
    projectives = [vertex for vertex in range(n) if mesh["proj"][str(vertex)]]
    if projectives != list(range(rank)):
        raise AssertionError(("unexpected projective labels", projectives, rank))

    known: dict[int, list[Fraction]] = {}
    visiting: set[int] = set()

    def projective_class(vertex: int) -> list[Fraction]:
        if vertex in known:
            return known[vertex]
        if vertex in visiting:
            raise AssertionError("cyclic projective radical data")
        visiting.add(vertex)
        answer = [Fraction(int(position == vertex)) for position in range(rank)]
        for radical_summand in mesh["radp"][str(vertex)]:
            if radical_summand not in projectives:
                raise AssertionError("nonprojective radical summand in line control")
            answer = add(answer, projective_class(radical_summand))
        visiting.remove(vertex)
        known[vertex] = answer
        return answer

    for vertex in projectives:
        projective_class(vertex)

    unknown = [vertex for vertex in range(n) if vertex not in known]
    position = {vertex: index for index, vertex in enumerate(unknown)}
    equations: list[list[Fraction]] = []
    known_parts: list[list[Fraction]] = []
    for endpoint in unknown:
        coefficients = Counter({endpoint: 1, int(mesh["tau"][str(endpoint)]): 1})
        coefficients.subtract(int(middle) for middle in mesh["mid"][str(endpoint)])
        row = [Fraction(0) for _ in unknown]
        known_part = [Fraction(0) for _ in range(rank)]
        for vertex, coefficient in coefficients.items():
            if vertex in position:
                row[position[vertex]] += coefficient
            else:
                known_part = add(known_part, scale(Fraction(coefficient), known[vertex]))
        equations.append(row)
        known_parts.append(known_part)

    solutions_by_coordinate = []
    for coordinate in range(rank):
        rhs = [-known_part[coordinate] for known_part in known_parts]
        solutions_by_coordinate.append(solve_square(equations, rhs))
    for vertex in unknown:
        known[vertex] = [
            solutions_by_coordinate[coordinate][position[vertex]]
            for coordinate in range(rank)
        ]

    answer = [known[vertex] for vertex in range(n)]
    if not all(
        value.denominator == 1 and value >= 0
        for vector in answer
        for value in vector
    ):
        raise AssertionError(("bad dimension vector", answer))
    for endpoint in unknown:
        left = add(answer[endpoint], answer[int(mesh["tau"][str(endpoint)])])
        right = sum_vectors(
            [answer[int(middle)] for middle in mesh["mid"][str(endpoint)]], rank
        )
        if left != right:
            raise AssertionError(("nonadditive mesh dimension", endpoint, left, right))
    return answer


def arrows_from_mesh(mesh: dict) -> list[tuple[int, int]]:
    arrows = []
    for target in range(int(mesh["n"])):
        predecessors = (
            mesh["radp"][str(target)]
            if mesh["proj"][str(target)]
            else mesh["mid"][str(target)]
        )
        arrows.extend((int(source), target) for source in predecessors)
    return arrows


def first_positive_successor_closed_cut(
    n: int, arrows: list[tuple[int, int]], boundary: list[Fraction]
) -> dict | None:
    candidates = []
    for mask in range(1, 1 << n):
        if any(
            mask >> source & 1 and not (mask >> target & 1)
            for source, target in arrows
        ):
            continue
        vertices = [vertex for vertex in range(n) if mask >> vertex & 1]
        value = sum((boundary[vertex] for vertex in vertices), Fraction(0))
        if value > 0:
            candidates.append((len(vertices), vertices, value))
    if not candidates:
        return None
    _, vertices, value = min(candidates)
    return {"vertices": vertices, "boundary_sum": value}


def current_boundary(
    n: int, current: list[tuple[int, int, Fraction]]
) -> list[Fraction]:
    answer = [Fraction(0) for _ in range(n)]
    for source, target, coefficient in current:
        answer[source] += coefficient
        answer[target] -= coefficient
    return answer


def signed_forest_current(
    n: int, arrows: list[tuple[int, int]], boundary: list[Fraction]
) -> list[tuple[int, int, Fraction]]:
    """Choose one deterministic, noncanonical signed forest solution."""

    undirected = [set() for _ in range(n)]
    directed = set(arrows)
    for source, target in arrows:
        undirected[source].add(target)
        undirected[target].add(source)
    parent: dict[int, int | None] = {}
    order = []
    for root in range(n):
        if root in parent:
            continue
        parent[root] = None
        queue = deque([root])
        component = []
        while queue:
            vertex = queue.popleft()
            order.append(vertex)
            component.append(vertex)
            for neighbor in sorted(undirected[vertex]):
                if neighbor not in parent:
                    parent[neighbor] = vertex
                    queue.append(neighbor)
        if sum((boundary[vertex] for vertex in component), Fraction(0)):
            raise AssertionError("nonzero component augmentation")

    subtree_sum = boundary[:]
    answer = []
    for vertex in reversed(order):
        older = parent[vertex]
        if older is None:
            if subtree_sum[vertex]:
                raise AssertionError("forest root residue")
            continue
        if (vertex, older) in directed:
            edge = (vertex, older)
            coefficient = subtree_sum[vertex]
        elif (older, vertex) in directed:
            edge = (older, vertex)
            coefficient = -subtree_sum[vertex]
        else:
            raise AssertionError("missing oriented tree edge")
        if coefficient:
            answer.append((*edge, coefficient))
        subtree_sum[older] += subtree_sum[vertex]
    if current_boundary(n, answer) != boundary:
        raise AssertionError("bad forest current")
    return sorted(answer)


def flatten_a3_defects(side: dict) -> list[list[Fraction]]:
    return [
        [Fraction(value) for value in record["defect"]]
        for owner_records in side.values()
        for witness_records in owner_records.values()
        for record in [witness_records]
    ]


def analyze_case(
    name: str,
    mesh: dict,
    rank: int,
    plus_defects: list[list[Fraction]],
    minus_defects: list[list[Fraction]],
    tangent_difference: list[Fraction],
) -> dict:
    n = int(mesh["n"])
    dimensions = hereditary_line_dimension_vectors(mesh, rank)
    lengths = [sum(vector, Fraction(0)) for vector in dimensions]
    arrows = arrows_from_mesh(mesh)
    plus_full = sum_vectors(plus_defects, n)
    minus_full = sum_vectors(minus_defects, n)
    full_difference = subtract(plus_full, minus_full)
    plus_k0 = matvec_sum(plus_full, dimensions, rank)
    minus_k0 = matvec_sum(minus_full, dimensions, rank)
    difference_k0 = matvec_sum(full_difference, dimensions, rank)
    length_weighted_full = [
        length * coefficient
        for length, coefficient in zip(lengths, full_difference)
    ]
    coordinate_weighted_full = [
        [dimensions[vertex][coordinate] * full_difference[vertex] for vertex in range(n)]
        for coordinate in range(rank)
    ]
    length_weighted_tangent = [
        length * coefficient
        for length, coefficient in zip(lengths, tangent_difference)
    ]
    length_cut = first_positive_successor_closed_cut(
        n, arrows, length_weighted_full
    )
    signed_current = (
        signed_forest_current(n, arrows, length_weighted_full)
        if not sum(length_weighted_full, Fraction(0))
        else []
    )
    return {
        "name": name,
        "rank": rank,
        "n": n,
        "division_weights_d_C": [1] * n,
        "dimension_vectors": dimensions,
        "total_dimensions": lengths,
        "plus_defects": plus_defects,
        "minus_defects": minus_defects,
        "plus_full_defect": plus_full,
        "minus_full_defect": minus_full,
        "plus_full_defect_augmentation": sum(plus_full, Fraction(0)),
        "minus_full_defect_augmentation": sum(minus_full, Fraction(0)),
        "full_defect_difference": full_difference,
        "full_defect_difference_augmentation": sum(full_difference, Fraction(0)),
        "plus_K0_charge": plus_k0,
        "minus_K0_charge": minus_k0,
        "difference_K0_charge": difference_k0,
        "tangent_difference": tangent_difference,
        "total_dimension_weighted_tangent": length_weighted_tangent,
        "total_dimension_weighted_tangent_augmentation": sum(
            length_weighted_tangent, Fraction(0)
        ),
        "total_dimension_weighted_full_difference": length_weighted_full,
        "total_dimension_weighted_full_augmentation": sum(
            length_weighted_full, Fraction(0)
        ),
        "total_dimension_weighted_full_signed_forest_current": signed_current,
        "total_dimension_weighted_full_signed_forest_boundary": current_boundary(
            n, signed_current
        ),
        "total_dimension_weighted_full_positive_successor_cut": length_cut,
        "K0_coordinate_weighted_full_differences": coordinate_weighted_full,
        "K0_coordinate_augmentations": [
            sum(vector, Fraction(0)) for vector in coordinate_weighted_full
        ],
        "K0_coordinate_positive_successor_cuts": [
            first_positive_successor_closed_cut(n, arrows, vector)
            for vector in coordinate_weighted_full
        ],
    }


def clean(value):
    if isinstance(value, Fraction):
        return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {str(key): clean(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean(item) for item in value]
    return value


def render(document: dict) -> str:
    a3, a4 = document["cases"]
    return "\n".join(
        [
            "# Full signed-defect and intrinsic-weight correction probe",
            "",
            f"Date: `{document['date']}`",
            "",
            f"Command: `{COMMAND}`",
            "",
            "The dimension vectors are derived from projective-top equations and",
            "Auslander--Reiten mesh additivity; no fitted weights are used.  Since",
            "the controls are over an algebraically closed field, every `d_C=1`.",
            "",
            "## Equioriented hereditary A3",
            "",
            f"- Full plus defect: `{a3['plus_full_defect']}`.",
            f"- Full minus defect: `{a3['minus_full_defect']}`.",
            f"- Full difference: `{a3['full_defect_difference']}`.",
            f"- Plus/minus K0 charges: `{a3['plus_K0_charge']}` / `{a3['minus_K0_charge']}`.",
            f"- Tangent leakage: `{a3['tangent_difference']}`; total-dimension weighting gives `{a3['total_dimension_weighted_tangent']}`.",
            "",
            "Thus full source-middle-sink defects cancel exactly on A3.  Weighting",
            "only the tangent leakage doubles its unit path boundary rather than",
            "canonically preserving unit normalization.",
            "",
            "## Equioriented hereditary A4 obstruction",
            "",
            f"- Full plus defect: `{a4['plus_full_defect']}`.",
            f"- Full minus defect: `{a4['minus_full_defect']}`.",
            f"- Full difference: `{a4['full_defect_difference']}` with augmentation `{a4['full_defect_difference_augmentation']}`.",
            f"- Plus/minus K0 charges: `{a4['plus_K0_charge']}` / `{a4['minus_K0_charge']}`.",
            f"- Total-dimension-weighted full difference: `{a4['total_dimension_weighted_full_difference']}` with augmentation `{a4['total_dimension_weighted_full_augmentation']}`.",
            f"- One signed forest current is `{a4['total_dimension_weighted_full_signed_forest_current']}`.",
            f"- Its first positive successor-closed cut is `{a4['total_dimension_weighted_full_positive_successor_cut']}`.",
            f"- Total-dimension-weighted tangent leakage still has augmentation `{a4['total_dimension_weighted_tangent_augmentation']}`.",
            "",
            "The K0/additive-dimension pushforward is conserved, but the unweighted",
            "full defect is not even a signed ambient boundary.  Total-dimension",
            "weighting restores signed augmentation and hence admits the recorded",
            "signed forest current, but the positive closed cut rules out every",
            "nonnegative directed current.",
            "",
            "## Checks",
            "",
            f"`{document['checks']}`",
            "",
        ]
    )


def main() -> None:
    flow = json.loads(FLOW_INPUT.read_text())
    null = json.loads(NULL_INPUT.read_text())
    mesh_source = json.loads(MESH_INPUT.read_text())
    a3_source = next(case for case in flow["cases"] if case["name"] == "equioriented_A3")
    a4_source = next(
        case for case in null["controls"] if case["name"] == "A4_line"
    )["first_failure"]
    a3 = analyze_case(
        "equioriented_A3",
        mesh_source["mesh_data"]["A3_line"],
        3,
        flatten_a3_defects(a3_source["plus"]),
        flatten_a3_defects(a3_source["minus"]),
        [Fraction(value) for value in a3_source["tangent_leakage_plus_minus"]],
    )
    a4 = analyze_case(
        "equioriented_A4_first_failure",
        mesh_source["mesh_data"]["A4_line"],
        4,
        [[Fraction(value) for value in vector] for vector in a4_source["plus_defects"]],
        [[Fraction(value) for value in vector] for vector in a4_source["minus_defects"]],
        [Fraction(value) for value in a4_source["leakage"]],
    )
    checks = {
        "A3_intrinsic_dimension_vectors": a3["dimension_vectors"]
        == [
            [1, 1, 1],
            [0, 1, 1],
            [0, 0, 1],
            [1, 0, 0],
            [1, 1, 0],
            [0, 1, 0],
        ],
        "A4_intrinsic_dimension_vectors": a4["dimension_vectors"]
        == [
            [1, 1, 1, 1],
            [0, 1, 1, 1],
            [0, 0, 1, 1],
            [0, 0, 0, 1],
            [1, 0, 0, 0],
            [1, 1, 0, 0],
            [1, 1, 1, 0],
            [0, 1, 0, 0],
            [0, 0, 1, 0],
            [0, 1, 1, 0],
        ],
        "algebraically_closed_d_C_normalization_is_trivial": a3[
            "division_weights_d_C"
        ]
        == [1] * 6
        and a4["division_weights_d_C"] == [1] * 10,
        "A3_full_defects_cancel": a3["full_defect_difference"] == [0] * 6,
        "A3_shore_K0_charges_vanish": a3["plus_K0_charge"] == [0] * 3
        and a3["minus_K0_charge"] == [0] * 3,
        "A3_total_dimension_tangent_doubles_unit_boundary": a3[
            "total_dimension_weighted_tangent"
        ]
        == [0, 2, 0, 0, -2, 0],
        "A4_full_difference_exact": a4["full_defect_difference"]
        == [0, 0, 1, -1, 0, 1, -1, -1, -1, 1],
        "A4_full_difference_not_signed_null": a4[
            "full_defect_difference_augmentation"
        ]
        == -1,
        "A4_shore_split_augmentations_differ": a4[
            "plus_full_defect_augmentation"
        ]
        == 1
        and a4["minus_full_defect_augmentation"] == 2,
        "A4_shore_K0_charges_vanish": a4["plus_K0_charge"] == [0] * 4
        and a4["minus_K0_charge"] == [0] * 4,
        "A4_total_dimension_restores_signed_augmentation": a4[
            "total_dimension_weighted_full_augmentation"
        ]
        == 0
        and a4["total_dimension_weighted_full_signed_forest_boundary"]
        == a4["total_dimension_weighted_full_difference"],
        "A4_total_dimension_fails_nonnegative_cut": a4[
            "total_dimension_weighted_full_positive_successor_cut"
        ]
        == {"vertices": [4, 5], "boundary_sum": 2},
        "A4_K0_vector_weighting_fails_nonnegative_coordinate": a4[
            "K0_coordinate_positive_successor_cuts"
        ][0]
        == {"vertices": [4, 5], "boundary_sum": 1},
        "A4_total_dimension_weighted_tangent_still_not_signed_null": a4[
            "total_dimension_weighted_tangent_augmentation"
        ]
        == 2,
    }
    if not all(checks.values()):
        raise AssertionError(checks)
    document = {
        "name": "characteristic_full_defect_correction_probe",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "scope": (
            "Mandatory equioriented hereditary A3 and the first exact hereditary "
            "A4 tangent-null-homology failure only; no census and no fitted weights."
        ),
        "conventions": (
            "Full signed defects use source-minus-middle-plus-sink mesh signs; "
            "d_C-normalization recovers multiplicity coefficients; ordinary K0 "
            "dimension vectors are derived from projective tops and AR meshes; "
            "current boundary is out-minus-in."
        ),
        "cases": [a3, a4],
        "checks": checks,
    }
    cleaned = clean(document)
    OUT_JSON.write_text(json.dumps(cleaned, indent=2) + "\n")
    OUT_MD.write_text(render(cleaned))
    print(json.dumps(cleaned["checks"], indent=2))


if __name__ == "__main__":
    main()
