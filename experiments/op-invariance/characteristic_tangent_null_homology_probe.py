"""Test signed null-homology of full-owner tangent leakage on fixed controls.

For each cross-owner pair, the script constructs every full singleton
hammock from the factor mesh Green matrix, takes the negative part of its
ambient mesh defect as the tangent divisor, and tests whether ``T+ - T-``
has augmentation zero on every weak component of the ambient quiver.

Run from the repository root:

    uv run python experiments/op-invariance/characteristic_tangent_null_homology_probe.py
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
OUT_JSON = ROOT / "data/op-invariance/characteristic_tangent_null_homology_probe.json"
OUT_MD = ROOT / "results/op-invariance/characteristic_tangent_null_homology_probe.md"
COMMAND = "uv run python experiments/op-invariance/characteristic_tangent_null_homology_probe.py"
CONTROL_NAMES = (
    "kx4",
    "A3_rad2",
    "kx5",
    "A3_fork",
    "A3_line",
    "nak2c3",
    "lollipop_dual",
    "A4_line",
    "A4_mixed",
)
A4_AGGREGATE_SIGNED_CURRENT = (
    (1, 0, -2),
    (0, 6, -2),
    (8, 9, 2),
    (9, 7, 2),
)


def tq_from_mesh(mesh: dict) -> dict:
    arrows = []
    for target in range(mesh["n"]):
        key = str(target)
        sources = mesh["radp"][key] if mesh["proj"][key] else mesh["mid"][key]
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


def adjacency(tq: dict) -> tuple[list[list[int]], list[list[int]]]:
    incoming = [[] for _ in range(tq["n"])]
    outgoing = [[] for _ in range(tq["n"])]
    for (source, target), multiplicity in Counter(tq["arrows"]).items():
        incoming[target].extend([source] * multiplicity)
        outgoing[source].extend([target] * multiplicity)
    return incoming, outgoing


def exact_translation_incidence(tq: dict) -> bool:
    arrows = Counter(tq["arrows"])
    return all(
        arrows[y, target] == arrows[translated, y]
        for target, translated in tq["tau"].items()
        for y in range(tq["n"])
    )


def weak_components(tq: dict) -> list[list[int]]:
    graph = [set() for _ in range(tq["n"])]
    for source, target in tq["arrows"]:
        graph[source].add(target)
        graph[target].add(source)
    unseen = set(range(tq["n"]))
    answer = []
    while unseen:
        start = min(unseen)
        component = {start}
        stack = [start]
        unseen.remove(start)
        while stack:
            for vertex in graph[stack.pop()]:
                if vertex in unseen:
                    unseen.remove(vertex)
                    component.add(vertex)
                    stack.append(vertex)
        answer.append(sorted(component))
    return answer


def radical_supports(tq: dict, outside: int) -> dict[int, int]:
    vertices = [x for x in range(tq["n"]) if outside >> x & 1]
    if not vertices:
        return {}
    index = {x: i for i, x in enumerate(vertices)}
    vertex_set = set(vertices)
    incoming, _ = adjacency(tq)
    rows = []
    translations = []
    for x in vertices:
        row = Counter(y for y in incoming[x] if y in vertex_set)
        rows.append([(index[y], value) for y, value in row.items()])
        translated = tq["tau"].get(x)
        translations.append(
            index[translated] if translated in vertex_set and row else None
        )

    def theta(vector: list[int]) -> list[int]:
        answer = [0] * len(vertices)
        for i, coefficient in enumerate(vector):
            for j, multiplicity in rows[i]:
                answer[j] += coefficient * multiplicity
        return answer

    def translate(vector: list[int]) -> list[int]:
        answer = [0] * len(vertices)
        for i, coefficient in enumerate(vector):
            if coefficient and translations[i] is not None:
                answer[translations[i]] += coefficient
        return answer

    answer = {}
    for start in vertices:
        older = [0] * len(vertices)
        older[index[start]] = 1
        support = 1 << start
        current = theta(older)
        seen = set()
        while any(current):
            state = (tuple(older), tuple(current))
            if state in seen:
                raise RuntimeError("nonterminating radical ladder")
            seen.add(state)
            for position, coefficient in enumerate(current):
                if coefficient:
                    support |= 1 << vertices[position]
            following = [
                max(0, left - right)
                for left, right in zip(theta(current), translate(older))
            ]
            older, current = current, following
        answer[start] = support
    return answer


def scan_marks_and_witnesses(tq: dict) -> tuple[dict[int, int], dict]:
    n = tq["n"]
    full = (1 << n) - 1
    projective_wall = sum(1 << x for x in range(n) if x not in tq["tau"])
    inverse_tau = {target: source for source, target in tq["tau"].items()}
    marks = {}
    singleton_witnesses = {}
    for packet in range(1 << n):
        outside = full ^ packet
        edges = []
        witnesses = defaultdict(set)
        for witness, support in radical_supports(tq, outside).items():
            if support & projective_wall:
                continue
            edge = 0
            for label in range(n):
                shell = inverse_tau.get(label)
                if packet >> label & 1 and shell is not None and support >> shell & 1:
                    edge |= 1 << label
            edges.append(edge)
            if edge.bit_count() == 1:
                witnesses[edge.bit_length() - 1].add(witness)
        if any(edge == 0 for edge in edges):
            continue
        mandatory = 0
        for edge in edges:
            if edge.bit_count() == 1:
                mandatory |= edge
        if any(not edge & mandatory for edge in edges):
            raise AssertionError(("nonprincipal mandatory hypergraph", packet))
        marks[packet] = mandatory
        singleton_witnesses[packet] = {
            label: set(values) for label, values in witnesses.items()
        }
    return marks, singleton_witnesses


def inverse(matrix: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(matrix)
    augmented = [
        list(row) + [Fraction(i == j) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for column in range(n):
        pivot = next(
            (row for row in range(column, n) if augmented[row][column]), None
        )
        if pivot is None:
            raise ValueError("singular factor mesh matrix")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        value = augmented[column][column]
        augmented[column] = [entry / value for entry in augmented[column]]
        for row in range(n):
            if row == column or not augmented[row][column]:
                continue
            value = augmented[row][column]
            augmented[row] = [
                left - value * right
                for left, right in zip(augmented[row], augmented[column])
            ]
    return [row[n:] for row in augmented]


def phi(
    tq: dict,
    vertices: list[int] | None = None,
    *,
    factor_wall: bool = False,
) -> list[list[Fraction]]:
    vertices = list(range(tq["n"])) if vertices is None else list(vertices)
    index = {vertex: position for position, vertex in enumerate(vertices)}
    incoming, _ = adjacency(tq)
    answer = [
        [Fraction(i == j) for j in range(len(vertices))]
        for i in range(len(vertices))
    ]
    for target in vertices:
        internal = [source for source in incoming[target] if source in index]
        for source in internal:
            answer[index[source]][index[target]] -= 1
        translated = tq["tau"].get(target)
        if translated in index and (internal or not factor_wall):
            answer[index[translated]][index[target]] += 1
    return answer


def matvec(matrix: list[list[Fraction]], vector: list[Fraction]) -> list[Fraction]:
    return [sum(a * b for a, b in zip(row, vector)) for row in matrix]


def full_tangent(tq: dict, packet: int, witness: int) -> dict:
    vertices = [x for x in range(tq["n"]) if not (packet >> x & 1)]
    green = inverse(phi(tq, vertices, factor_wall=True))
    column = vertices.index(witness)
    restricted = [row[column] for row in green]
    hammock = [Fraction(0) for _ in range(tq["n"])]
    for vertex, value in zip(vertices, restricted):
        hammock[vertex] = value
    defect = matvec(phi(tq), hammock)
    tangent = [max(Fraction(0), -value) for value in defect]
    if not all(value >= 0 and value.denominator == 1 for value in hammock):
        raise AssertionError(("nonintegral or negative full hammock", packet, witness))
    return {"hammock": hammock, "defect": defect, "tangent": tangent}


def bits(mask: int, n: int) -> list[int]:
    return [x for x in range(n) if mask >> x & 1]


def vector_sum(vectors: list[list[Fraction]], n: int) -> list[Fraction]:
    return [sum((vector[i] for vector in vectors), Fraction(0)) for i in range(n)]


def reachability(tq: dict) -> list[set[int]]:
    _, outgoing = adjacency(tq)
    answer = []
    for start in range(tq["n"]):
        seen = {start}
        stack = [start]
        while stack:
            for target in outgoing[stack.pop()]:
                if target not in seen:
                    seen.add(target)
                    stack.append(target)
        answer.append(seen)
    return answer


def first_positive_successor_closed_cut(
    tq: dict, boundary: list[Fraction]
) -> dict | None:
    _, outgoing = adjacency(tq)
    full = (1 << tq["n"]) - 1
    candidates = []
    for mask in range(1, full + 1):
        selected = set(bits(mask, tq["n"]))
        if any(
            target not in selected
            for source in selected
            for target in outgoing[source]
        ):
            continue
        value = sum(boundary[vertex] for vertex in selected)
        if value > 0:
            candidates.append((len(selected), sorted(selected), value))
    if not candidates:
        return None
    _, vertices, value = min(candidates)
    return {"vertices": vertices, "boundary_sum": value}


def current_boundary(
    tq: dict, current: tuple[tuple[int, int, int], ...]
) -> list[Fraction]:
    arrows = set(tq["arrows"])
    boundary = [Fraction(0) for _ in range(tq["n"])]
    for source, target, coefficient in current:
        if (source, target) not in arrows:
            raise AssertionError(("current uses a nonarrow", source, target))
        boundary[source] += coefficient
        boundary[target] -= coefficient
    return boundary


def support_matrix(
    tq: dict,
    plus_witnesses: dict[int, set[int]],
    minus_witnesses: dict[int, set[int]],
    left: list[int],
    right: list[int],
) -> list[list[int]]:
    paths = reachability(tq)
    return [
        [
            int(
                e in plus_witnesses.get(d, set())
                or d in minus_witnesses.get(e, set())
                or any(
                    p in paths[m]
                    for m in minus_witnesses.get(e, set())
                    for p in plus_witnesses.get(d, set())
                )
            )
            for e in right
        ]
        for d in left
    ]


def matching_size(matrix: list[list[int]]) -> int:
    if not matrix:
        return 0
    matched = [-1] * len(matrix[0])

    def augment(left: int, seen: set[int]) -> bool:
        for right, allowed in enumerate(matrix[left]):
            if not allowed or right in seen:
                continue
            seen.add(right)
            if matched[right] < 0 or augment(matched[right], seen):
                matched[right] = left
                return True
        return False

    return sum(augment(left, set()) for left in range(len(matrix)))


def clean(value):
    if isinstance(value, Fraction):
        return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {str(key): clean(item) for key, item in value.items()}
    if isinstance(value, list):
        return [clean(item) for item in value]
    return value


def scan_control(name: str, mesh: dict) -> dict:
    tq = tq_from_mesh(mesh)
    reversed_tq = reverse_tq(tq)
    plus, plus_witnesses = scan_marks_and_witnesses(tq)
    minus, minus_witnesses = scan_marks_and_witnesses(reversed_tq)
    components = weak_components(tq)
    tangent_cache = {}

    def tangent(side: str, packet: int, witness: int):
        key = side, packet, witness
        if key not in tangent_cache:
            source = tq if side == "plus" else reversed_tq
            tangent_cache[key] = full_tangent(source, packet, witness)
        return tangent_cache[key]

    pair_count = 0
    null_failures = 0
    first_failure = None
    failure_summaries = []
    for plus_top, plus_mark in plus.items():
        for minus_top, minus_mark in minus.items():
            left_mask = plus_top & ~minus_top
            right_mask = minus_top & ~plus_top
            if left_mask & ~plus_mark or right_mask & ~minus_mark:
                continue
            if not left_mask and not right_mask:
                continue
            pair_count += 1
            left = bits(left_mask, tq["n"])
            right = bits(right_mask, tq["n"])
            plus_records = [
                tangent("plus", plus_top, witness)
                for owner in left
                for witness in plus_witnesses[plus_top].get(owner, set())
            ]
            minus_records = [
                tangent("minus", minus_top, witness)
                for owner in right
                for witness in minus_witnesses[minus_top].get(owner, set())
            ]
            plus_tangent = vector_sum(
                [record["tangent"] for record in plus_records], tq["n"]
            )
            minus_tangent = vector_sum(
                [record["tangent"] for record in minus_records], tq["n"]
            )
            leakage = [
                left_value - right_value
                for left_value, right_value in zip(plus_tangent, minus_tangent)
            ]
            component_augmentations = [
                sum(leakage[vertex] for vertex in component)
                for component in components
            ]
            if any(component_augmentations):
                null_failures += 1
                failure_summaries.append(
                    {
                        "plus_top": bits(plus_top, tq["n"]),
                        "minus_top": bits(minus_top, tq["n"]),
                        "leakage": leakage,
                        "component_augmentations": component_augmentations,
                    }
                )
                if first_failure is None:
                    support = support_matrix(
                        tq,
                        plus_witnesses[plus_top],
                        minus_witnesses[minus_top],
                        left,
                        right,
                    )
                    first_failure = {
                        "plus_top": bits(plus_top, tq["n"]),
                        "minus_top": bits(minus_top, tq["n"]),
                        "base": bits(plus_top & minus_top, tq["n"]),
                        "left_owners": left,
                        "right_owners": right,
                        "plus_singleton_witnesses": {
                            str(owner): sorted(
                                plus_witnesses[plus_top].get(owner, set())
                            )
                            for owner in left
                        },
                        "minus_singleton_witnesses": {
                            str(owner): sorted(
                                minus_witnesses[minus_top].get(owner, set())
                            )
                            for owner in right
                        },
                        "plus_defects": [record["defect"] for record in plus_records],
                        "minus_defects": [record["defect"] for record in minus_records],
                        "plus_tangent": plus_tangent,
                        "minus_tangent": minus_tangent,
                        "leakage": leakage,
                        "components": components,
                        "component_augmentations": component_augmentations,
                        "support_matrix": support,
                        "matching_size": matching_size(support),
                    }
    aggregate_failure_leakage = vector_sum(
        [record["leakage"] for record in failure_summaries], tq["n"]
    )
    return {
        "name": name,
        "n": tq["n"],
        "translation_incidence": exact_translation_incidence(tq),
        "weak_component_count": len(components),
        "cross_pair_count": pair_count,
        "null_homology_failure_count": null_failures,
        "first_failure": first_failure,
        "failure_summaries": failure_summaries,
        "aggregate_failure_leakage": aggregate_failure_leakage,
        "aggregate_failure_component_augmentations": [
            sum(aggregate_failure_leakage[vertex] for vertex in component)
            for component in components
        ],
        "aggregate_positive_successor_closed_cut": (
            first_positive_successor_closed_cut(tq, aggregate_failure_leakage)
            if failure_summaries
            else None
        ),
    }


def render(document: dict) -> str:
    rows = document["controls"]
    a4 = next(row for row in rows if row["name"] == "A4_line")["first_failure"]
    a4_row = next(row for row in rows if row["name"] == "A4_line")
    lines = [
        "# Characteristic tangent null-homology probe",
        "",
        f"Date: `{document['date']}`",
        "",
        f"Command: `{COMMAND}`",
        "",
        "Conventions: complete unweighted singleton hammocks; tangent divisor is",
        "the negative part of each zero-extended factor-Green mesh defect; leakage",
        "is `T+ - T-`. Signed integral edge currents use boundary `out-in`.",
        "",
        "## Fixed-control scan",
        "",
        "| control | n | cross pairs | null-homology failures |",
        "|---|---:|---:|---:|",
    ]
    lines.extend(
        f"| {row['name']} | {row['n']} | {row['cross_pair_count']} | {row['null_homology_failure_count']} |"
        for row in rows
    )
    lines.extend(
        [
            "",
            "The first failure in this ordered stored-control list is equioriented",
            "hereditary A4. Its exact cross pair has",
            "",
            f"- `B={a4['plus_top']}`, `C={a4['minus_top']}`;",
            f"- `D={a4['left_owners']}`, `E={a4['right_owners']}`;",
            f"- plus tangents `{a4['plus_tangent']}`;",
            f"- minus tangents `{a4['minus_tangent']}`;",
            f"- leakage `{a4['leakage']}` and component augmentation `{a4['component_augmentations']}`.",
            "",
            "The ambient quiver is connected, so augmentation one rules out even a",
            "signed integral current with this boundary. The characteristic support",
            f"matrix is `{a4['support_matrix']}` with matching size `{a4['matching_size']}`;",
            "Hall and cross-rank purity still pass.",
            "",
            "The four failing A4 pairs have aggregate leakage",
            f"`{a4_row['aggregate_failure_leakage']}`, whose component augmentation is",
            f"`{a4_row['aggregate_failure_component_augmentations']}`. It is therefore a",
            "signed integral boundary. One explicit signed current, recorded as",
            "`[source, target, coefficient]`, is",
            f"`{document['A4_aggregate_signed_current']}`. Its negative coefficients",
            "are essential: there is no nonnegative directed current, because the",
            "successor-closed cut",
            f"`{a4_row['aggregate_positive_successor_closed_cut']['vertices']}` has positive",
            f"boundary sum `{a4_row['aggregate_positive_successor_closed_cut']['boundary_sum']}`.",
            "",
            "## Checks",
            "",
            f"`{document['checks']}`",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    source = json.loads(INPUT.read_text())
    controls = [
        scan_control(name, source["mesh_data"][name]) for name in CONTROL_NAMES
    ]
    by_name = {row["name"]: row for row in controls}
    a4_tq = tq_from_mesh(source["mesh_data"]["A4_line"])
    a4_signed_boundary = current_boundary(
        a4_tq, A4_AGGREGATE_SIGNED_CURRENT
    )
    expected_pairs = {
        "kx4": 0,
        "A3_rad2": 6,
        "kx5": 0,
        "A3_fork": 22,
        "A3_line": 19,
        "nak2c3": 24,
        "lollipop_dual": 50,
        "A4_line": 472,
        "A4_mixed": 538,
    }
    checks = {
        "all_controls_exact_translation_incidence": all(
            row["translation_incidence"] for row in controls
        ),
        "all_controls_connected": all(
            row["weak_component_count"] == 1 for row in controls
        ),
        "cross_pair_counts_match": all(
            by_name[name]["cross_pair_count"] == count
            for name, count in expected_pairs.items()
        ),
        "all_pre_A4_line_controls_null_homologous": all(
            by_name[name]["null_homology_failure_count"] == 0
            for name in CONTROL_NAMES[:7]
        ),
        "A4_line_has_four_failures": by_name["A4_line"][
            "null_homology_failure_count"
        ] == 4,
        "A4_mixed_has_no_failure": by_name["A4_mixed"][
            "null_homology_failure_count"
        ] == 0,
        "first_A4_line_leakage": by_name["A4_line"]["first_failure"][
            "leakage"
        ] == [0, 0, 0, 0, 0, 0, 1, 0, 1, -1],
        "first_A4_line_augmentation_one": by_name["A4_line"]["first_failure"][
            "component_augmentations"
        ] == [1],
        "first_A4_line_Hall_support_K22": by_name["A4_line"]["first_failure"][
            "support_matrix"
        ] == [[1, 1], [1, 1]]
        and by_name["A4_line"]["first_failure"]["matching_size"] == 2,
        "A4_line_failure_aggregate_is_signed_null_homologous": by_name[
            "A4_line"
        ]["aggregate_failure_component_augmentations"] == [0],
        "A4_line_explicit_signed_current": a4_signed_boundary
        == by_name["A4_line"]["aggregate_failure_leakage"],
        "A4_line_failure_aggregate_fails_nonnegative_cut": by_name["A4_line"][
            "aggregate_positive_successor_closed_cut"
        ] == {"vertices": [4, 5, 6], "boundary_sum": 2},
    }
    if not all(checks.values()):
        raise AssertionError(checks)
    document = {
        "name": "characteristic_tangent_null_homology_probe",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "scope": (
            "Nine existing exact stored controls through the first realizable "
            "null-homology failure; no presentation census."
        ),
        "conventions": (
            "Complete unweighted singleton hammocks; factor Green mesh with the "
            "zero-middle tau wall rule; tangent is the negative ambient defect part; "
            "signed current boundary is out-minus-in."
        ),
        "controls": controls,
        "A4_aggregate_signed_current": [
            list(edge) for edge in A4_AGGREGATE_SIGNED_CURRENT
        ],
        "A4_aggregate_signed_current_boundary": a4_signed_boundary,
        "checks": checks,
    }
    cleaned = clean(document)
    OUT_JSON.write_text(json.dumps(cleaned, indent=2) + "\n")
    OUT_MD.write_text(render(cleaned))
    print(json.dumps(checks, indent=2))


if __name__ == "__main__":
    main()
