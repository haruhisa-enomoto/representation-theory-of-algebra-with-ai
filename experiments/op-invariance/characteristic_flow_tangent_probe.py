"""Fixed exact witnesses for singleton-hammock tangent leakage.

The mesh matrix convention is ``Phi = I - Theta + Tau``, with columns
indexed by mesh endpoints.  On a factor vertex set U, the translation term
at x is retained only when the internal middle ending at x is nonzero.  A
full contravariant singleton hammock is the corresponding column of
``Phi_U^{-1}``, extended by zero to the ambient mesh.  Its ambient mesh defect
is ``Phi h``.  The minus shore is computed by reversing arrows and tau.

Run from the repository root:

    uv run python experiments/op-invariance/characteristic_flow_tangent_probe.py
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
from fractions import Fraction
from itertools import permutations
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "data/op-invariance/characteristic_flow_tangent_probe.json"
OUT_MD = ROOT / "results/op-invariance/characteristic_flow_tangent_probe.md"
COMMAND = "uv run python experiments/op-invariance/characteristic_flow_tangent_probe.py"


CASES = {
    "inward_A3": {
        "tq": {
            "n": 6,
            "tau": {3: 2, 4: 1, 5: 0},
            "arrows": [(4, 3), (2, 4), (0, 4), (4, 5), (1, 0), (1, 2)],
        },
        "plus_top": [0, 1],
        "minus_top": [0, 3],
        "plus_witnesses": {1: [3]},
        "minus_witnesses": {3: [1]},
        "rerouting_path": None,
        "status": "realized hereditary control",
    },
    "equioriented_A3": {
        "tq": {
            "n": 6,
            "tau": {3: 5, 4: 1, 5: 2},
            "arrows": [(4, 3), (5, 4), (0, 4), (1, 5), (1, 0), (2, 1)],
        },
        "plus_top": [0, 1, 2],
        "minus_top": [0, 3, 4],
        "plus_witnesses": {1: [3], 2: [5]},
        "minus_witnesses": {3: [5], 4: [2]},
        "rerouting_path": [1, 0, 4],
        "alternative_path": [1, 5, 4],
        "status": "realized hereditary obstruction and repaired path current",
    },
}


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


def incoming(tq: dict) -> list[list[int]]:
    answer = [[] for _ in range(tq["n"])]
    for source, target in tq["arrows"]:
        answer[target].append(source)
    return answer


def phi(
    tq: dict,
    vertices: list[int] | None = None,
    *,
    factor_wall: bool = False,
) -> list[list[Fraction]]:
    vertices = list(range(tq["n"])) if vertices is None else list(vertices)
    index = {vertex: position for position, vertex in enumerate(vertices)}
    predecessors = incoming(tq)
    answer = [
        [Fraction(i == j) for j in range(len(vertices))]
        for i in range(len(vertices))
    ]
    for target in vertices:
        internal = [source for source in predecessors[target] if source in index]
        for source in internal:
            answer[index[source]][index[target]] -= 1
        translated = tq["tau"].get(target)
        if translated in index and (internal or not factor_wall):
            answer[index[translated]][index[target]] += 1
    return answer


def reverse_tq(tq: dict) -> dict:
    return {
        "n": tq["n"],
        "tau": {target: source for source, target in tq["tau"].items()},
        "arrows": [(target, source) for source, target in tq["arrows"]],
    }


def matvec(matrix: list[list[Fraction]], vector: list[Fraction]) -> list[Fraction]:
    return [sum(a * b for a, b in zip(row, vector)) for row in matrix]


def vector_sum(vectors: list[list[Fraction]], n: int) -> list[Fraction]:
    return [sum((vector[i] for vector in vectors), Fraction(0)) for i in range(n)]


def full_hammock(tq: dict, top: list[int], witness: int) -> dict:
    outside = [vertex for vertex in range(tq["n"]) if vertex not in top]
    green = inverse(phi(tq, outside, factor_wall=True))
    column = outside.index(witness)
    restricted = [row[column] for row in green]
    hammock = [Fraction(0) for _ in range(tq["n"])]
    for vertex, value in zip(outside, restricted):
        hammock[vertex] = value
    defect = matvec(phi(tq), hammock)
    tangent = [max(Fraction(0), -value) for value in defect]
    return {"hammock": hammock, "defect": defect, "tangent": tangent}


def owner_edge(tq: dict, top: list[int], hammock: list[Fraction]) -> list[int]:
    support = {vertex for vertex, value in enumerate(hammock) if value}
    projectives = {vertex for vertex in range(tq["n"]) if vertex not in tq["tau"]}
    if support & projectives:
        raise AssertionError(("singleton hammock reaches old wall", support & projectives))
    inverse_tau = {target: source for source, target in tq["tau"].items()}
    return sorted(
        label
        for label in top
        if inverse_tau.get(label) in support
    )


def exact_translation_incidence(tq: dict) -> bool:
    arrows = Counter(tq["arrows"])
    return all(
        arrows[y, target] == arrows[translated, y]
        for target, translated in tq["tau"].items()
        for y in range(tq["n"])
    )


def reachability(tq: dict) -> list[set[int]]:
    outgoing = [set() for _ in range(tq["n"])]
    for source, target in tq["arrows"]:
        outgoing[source].add(target)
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


def support_matrix(case: dict) -> list[list[int]]:
    tq = case["tq"]
    paths = reachability(tq)
    left = sorted(case["plus_witnesses"])
    right = sorted(case["minus_witnesses"])
    answer = []
    for d in left:
        row = []
        plus = case["plus_witnesses"][d]
        for e in right:
            minus = case["minus_witnesses"][e]
            adjacent = (
                e in plus
                or d in minus
                or any(p in paths[m] for m in minus for p in plus)
            )
            row.append(int(adjacent))
        answer.append(row)
    return answer


def matching_size(matrix: list[list[int]]) -> int:
    if not matrix:
        return 0
    for size in range(min(len(matrix), len(matrix[0])), -1, -1):
        for left in permutations(range(len(matrix)), size):
            if tuple(sorted(left)) != left:
                continue
            for right in permutations(range(len(matrix[0])), size):
                if all(matrix[i][j] for i, j in zip(left, right)):
                    return size
    return 0


def path_boundary(tq: dict, path: list[int] | None) -> list[Fraction] | None:
    if path is None:
        return None
    arrows = set(tq["arrows"])
    if any(edge not in arrows for edge in zip(path, path[1:])):
        raise AssertionError(("not a directed path", path))
    answer = [Fraction(0) for _ in range(tq["n"])]
    answer[path[0]] += 1
    answer[path[-1]] -= 1
    return answer


def analyze_case(name: str, case: dict) -> dict:
    tq = case["tq"]
    reversed_tq = reverse_tq(tq)
    plus = {}
    for owner, witnesses in case["plus_witnesses"].items():
        plus[str(owner)] = {}
        for witness in witnesses:
            record = full_hammock(tq, case["plus_top"], witness)
            if owner_edge(tq, case["plus_top"], record["hammock"]) != [owner]:
                raise AssertionError((name, "plus owner edge", owner, witness))
            plus[str(owner)][str(witness)] = record
    minus = {}
    for owner, witnesses in case["minus_witnesses"].items():
        minus[str(owner)] = {}
        for witness in witnesses:
            record = full_hammock(reversed_tq, case["minus_top"], witness)
            if owner_edge(reversed_tq, case["minus_top"], record["hammock"]) != [owner]:
                raise AssertionError((name, "minus owner edge", owner, witness))
            minus[str(owner)][str(witness)] = record
    plus_records = [record for rows in plus.values() for record in rows.values()]
    minus_records = [record for rows in minus.values() for record in rows.values()]
    plus_tangent = vector_sum([record["tangent"] for record in plus_records], tq["n"])
    minus_tangent = vector_sum([record["tangent"] for record in minus_records], tq["n"])
    leakage = [left - right for left, right in zip(plus_tangent, minus_tangent)]
    support = support_matrix(case)
    rerouting = path_boundary(tq, case.get("rerouting_path"))
    alternative = path_boundary(tq, case.get("alternative_path"))
    return {
        "name": name,
        "status": case["status"],
        "tq": tq,
        "plus_top": case["plus_top"],
        "minus_top": case["minus_top"],
        "left_owners": sorted(case["plus_witnesses"]),
        "right_owners": sorted(case["minus_witnesses"]),
        "plus": plus,
        "minus": minus,
        "plus_tangent": plus_tangent,
        "minus_tangent": minus_tangent,
        "tangent_leakage_plus_minus": leakage,
        "leakage_augmentation": sum(leakage),
        "rerouting_path": case.get("rerouting_path"),
        "rerouting_boundary": rerouting,
        "alternative_path": case.get("alternative_path"),
        "alternative_boundary": alternative,
        "support_matrix": support,
        "matching_size": matching_size(support),
        "translation_incidence": exact_translation_incidence(tq),
        "checks": {
            "hammocks_nonnegative_integral": all(
                value >= 0 and value.denominator == 1
                for record in plus_records + minus_records
                for value in record["hammock"]
            ),
            "every_owner_has_unique_witness": all(
                len(witnesses) == 1
                for witnesses in list(case["plus_witnesses"].values())
                + list(case["minus_witnesses"].values())
            ),
            "hall_support_perfect": matching_size(support)
            == len(case["plus_witnesses"])
            == len(case["minus_witnesses"]),
            "rerouting_repairs_leakage": rerouting is None or rerouting == leakage,
            "alternative_repairs_leakage": alternative is None or alternative == leakage,
        },
    }


def clean(value):
    if isinstance(value, Fraction):
        return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {str(key): clean(item) for key, item in value.items()}
    if isinstance(value, list):
        return [clean(item) for item in value]
    return value


def render(document: dict) -> str:
    cases = {case["name"]: case for case in document["cases"]}
    inward = cases["inward_A3"]
    line = cases["equioriented_A3"]
    return "\n".join(
        [
            "# Characteristic-flow tangent probe",
            "",
            f"Date: `{document['date']}`",
            "",
            f"Command: `{COMMAND}`",
            "",
            "Conventions: unvalued exact translation incidence; right-module mesh matrix",
            "`Phi=I-Theta+Tau`, columns indexed by mesh endpoints; factor tau is",
            "retained only with a nonzero internal middle; minus data are computed on",
            "the reversed mesh. Tangent multiplicity is the negative part of the exact",
            "ambient mesh-defect vector of each full singleton hammock.",
            "",
            "## Exact results",
            "",
            "| case | plus tangents | minus tangents | leakage `T+ - T-` | Hall |",
            "|---|---|---|---|---:|",
            f"| inward A3 | `{inward['plus_tangent']}` | `{inward['minus_tangent']}` | `{inward['tangent_leakage_plus_minus']}` | `{inward['matching_size']}` |",
            f"| equioriented A3 | `{line['plus_tangent']}` | `{line['minus_tangent']}` | `{line['tangent_leakage_plus_minus']}` | `{line['matching_size']}` |",
            "",
            "The inward A3 tangents cancel. In equioriented hereditary A3 the four",
            "unique singleton hammocks have defect vectors",
            "",
            f"- plus: `{[record['defect'] for rows in line['plus'].values() for record in rows.values()]}`;",
            f"- minus: `{[record['defect'] for rows in line['minus'].values() for record in rows.values()]}`.",
            "",
            "Thus `T+=[0,1]` and `T-=[0,4]`: unit-per-owner tangent cancellation",
            "fails by `e_1-e_4`. The characteristic support is still `K_(2,2)` and",
            "has a perfect matching, so this is not a Hall or rank-purity failure.",
            "",
            "The A3 leakage is repaired by the base-supported directed path",
            f"`{line['rerouting_path']}`, whose out-minus-in boundary is exactly",
            f"`{line['rerouting_boundary']}`. The other mesh branch",
            f"`{line['alternative_path']}` has the same boundary. This is the minimal",
            "chain-homotopy replacement for literal tangent cancellation.",
            "",
            "No universal path-current repair is claimed; this fixed probe only isolates",
            "the exact A3 chain-homotopy target.",
            "",
            "## Checks",
            "",
            f"All exact assertions passed: `{document['checks']}`.",
            "",
        ]
    )


def main() -> None:
    cases = [analyze_case(name, case) for name, case in CASES.items()]
    by_name = {case["name"]: case for case in cases}
    checks = {
        "all_translation_incidence": all(case["translation_incidence"] for case in cases),
        "all_hammocks_nonnegative_integral": all(
            case["checks"]["hammocks_nonnegative_integral"] for case in cases
        ),
        "all_owner_witnesses_unique": all(
            case["checks"]["every_owner_has_unique_witness"] for case in cases
        ),
        "all_characteristic_supports_perfect": all(
            case["checks"]["hall_support_perfect"] for case in cases
        ),
        "inward_A3_tangents_cancel": by_name["inward_A3"]["leakage_augmentation"] == 0
        and not any(by_name["inward_A3"]["tangent_leakage_plus_minus"]),
        "equioriented_A3_tangents_do_not_cancel": by_name["equioriented_A3"][
            "tangent_leakage_plus_minus"
        ] == [0, 1, 0, 0, -1, 0],
        "equioriented_A3_leakage_is_path_boundary": by_name["equioriented_A3"][
            "checks"
        ]["rerouting_repairs_leakage"]
        and by_name["equioriented_A3"]["checks"]["alternative_repairs_leakage"],
    }
    if not all(checks.values()):
        raise AssertionError(checks)
    document = {
        "name": "characteristic_flow_tangent_probe",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "scope": (
            "Two fixed exact hereditary A3 cross-owner witnesses: inward and "
            "equioriented."
        ),
        "conventions": (
            "Phi=I-Theta+Tau with mesh-endpoint columns; full factor singleton "
            "hammocks are zero-extended factor Green columns; tangent vectors are "
            "negative ambient mesh-defect parts; minus uses the reversed mesh."
        ),
        "cases": cases,
        "checks": checks,
    }
    cleaned = clean(document)
    OUT_JSON.write_text(json.dumps(cleaned, indent=2) + "\n")
    OUT_MD.write_text(render(cleaned))
    print(json.dumps(checks, indent=2))


if __name__ == "__main__":
    main()
