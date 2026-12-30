"""Certify the A3 factor obstruction to an S+/S- Nakayama bijection.

Start with the hereditary inward A3 AR mesh in the repository labelling

    tau(3)=2, tau(4)=1, tau(5)=0,

and kill the three projectives B={0,1,2}.  The additive factor has the path
category

    4 -> 3,  4 -> 5.

The script computes categorical boundary epicity/monicity, minimal weak
generation/cogeneration, the Iyama eta characteristic, and the old/shell
marks.  It writes the paired certificate and human-readable result.

Run from the repository root:

    uv run python experiments/op-invariance/nakayama_boundary_bijection_a3_obstruction.py
"""

from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "data/op-invariance/nakayama_boundary_bijection_a3_obstruction.json"
OUT_MD = ROOT / "results/op-invariance/nakayama_boundary_bijection_a3_obstruction.md"

VERTICES = (3, 4, 5)
ARROWS = ((4, 3), (4, 5))
KILLED = (0, 1, 2)
AMBIENT_TAU = {3: 2, 4: 1, 5: 0}
AMBIENT_PROJECTIVES = {0, 1, 2}
AMBIENT_INJECTIVES = {3, 4, 5}


def rank_gf2(columns: list[list[int]]) -> int:
    """Column rank over GF(2)."""
    if not columns:
        return 0
    rows = len(columns[0])
    matrix = [[columns[column][row] & 1 for column in range(len(columns))]
              for row in range(rows)]
    rank = 0
    for column in range(len(columns)):
        pivot = next((row for row in range(rank, rows)
                      if matrix[row][column]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        for row in range(rows):
            if row != rank and matrix[row][column]:
                matrix[row] = [left ^ right for left, right
                               in zip(matrix[row], matrix[rank])]
        rank += 1
    return rank


def paths(source: int, target: int) -> list[tuple[int, ...]]:
    answer = [(source,)] if source == target else []
    if (source, target) in ARROWS:
        answer.append((source, target))
    return answer


def compose(first: tuple[int, ...], second: tuple[int, ...]) -> tuple[int, ...] | None:
    """Compose source--middle ``first`` with middle--target ``second``."""
    if first[-1] != second[0]:
        return None
    result = first + second[1:]
    # There are no nonzero length-two paths in this fork.
    if len(result) > 2:
        return None
    return result


def incoming(vertex: int) -> list[int]:
    return [source for source, target in ARROWS if target == vertex]


def outgoing(vertex: int) -> list[int]:
    return [target for source, target in ARROWS if source == vertex]


def positive_boundary_epic(vertex: int) -> bool:
    """Test theta+(X)->X by injectivity of precomposition on every target."""
    sources = incoming(vertex)
    for target in VERTICES:
        domain = paths(vertex, target)
        codomain = [(source, path) for source in sources
                    for path in paths(source, target)]
        columns = []
        for right_path in domain:
            column = [0] * len(codomain)
            for source in sources:
                composite = compose((source, vertex), right_path)
                if composite is not None:
                    column[codomain.index((source, composite))] ^= 1
            columns.append(column)
        if rank_gf2(columns) != len(domain):
            return False
    return True


def negative_boundary_monic(vertex: int) -> bool:
    """Test X->theta-(X) by injectivity of postcomposition on every source."""
    targets = outgoing(vertex)
    for source in VERTICES:
        domain = paths(source, vertex)
        codomain = [(target, path) for target in targets
                    for path in paths(source, target)]
        columns = []
        for left_path in domain:
            column = [0] * len(codomain)
            for target in targets:
                composite = compose(left_path, (vertex, target))
                if composite is not None:
                    column[codomain.index((target, composite))] ^= 1
            columns.append(column)
        if rank_gf2(columns) != len(domain):
            return False
    return True


def subsets(items: tuple[int, ...]):
    for size in range(len(items) + 1):
        for subset in combinations(items, size):
            yield set(subset)


def weakly_generates(subset: set[int]) -> bool:
    return all(any(paths(root, target) for root in subset) for target in VERTICES)


def weakly_cogenerates(subset: set[int]) -> bool:
    return all(any(paths(source, root) for root in subset) for source in VERTICES)


def minimal_subsets(predicate) -> list[list[int]]:
    accepted = [subset for subset in subsets(VERTICES) if predicate(subset)]
    minimal = [subset for subset in accepted
               if not any(other < subset for other in accepted)]
    return [sorted(subset) for subset in minimal]


def add(left: dict[int, int], right: dict[int, int], scale: int = 1) -> dict[int, int]:
    result = {vertex: left.get(vertex, 0) + scale * right.get(vertex, 0)
              for vertex in VERTICES}
    return {vertex: value for vertex, value in result.items() if value}


def theta_plus(vector: dict[int, int]) -> dict[int, int]:
    result: dict[int, int] = {}
    for target, coefficient in vector.items():
        for source in incoming(target):
            result[source] = result.get(source, 0) + coefficient
    return result


def theta_minus(vector: dict[int, int]) -> dict[int, int]:
    result: dict[int, int] = {}
    for source, coefficient in vector.items():
        for target in outgoing(source):
            result[target] = result.get(target, 0) + coefficient
    return result


def eta_ladder(start: int) -> list[dict[int, int]]:
    unit = {start: 1}
    values = [theta_minus(unit)]
    values.append(add(theta_plus(values[0]), unit, -1))
    # Factor translation is zero at every vertex.
    while values[-1] and len(values) <= 10:
        values.append(theta_plus(values[-1]))
    return values


def main() -> None:
    plus_epic = {vertex: positive_boundary_epic(vertex) for vertex in VERTICES}
    minus_monic = {vertex: negative_boundary_monic(vertex) for vertex in VERTICES}
    s_plus = sorted(vertex for vertex in VERTICES if not plus_epic[vertex])
    s_minus = sorted(vertex for vertex in VERTICES if not minus_monic[vertex])
    minimal_generators = minimal_subsets(weakly_generates)
    minimal_cogenerators = minimal_subsets(weakly_cogenerates)

    eta = {start: eta_ladder(start) for start in VERTICES}
    # Iyama II, 8.1 has a condition beyond positivity and termination: for a
    # distance-n pair, Y_0,...,Y_{n-1} must avoid ind_1^+.  Every vertex of
    # this factor lies in ind_1^+, so the apparently positive ladder from 4
    # is only a numerical terminal ladder, not a Nakayama pair.
    numerical_terminal_ladders = []
    genuine_pairs = []
    for start, values in eta.items():
        zero_index = next((index for index, value in enumerate(values) if not value), None)
        if zero_index is None or zero_index == 0:
            continue
        if any(coefficient < 0 for value in values[:zero_index]
               for coefficient in value.values()):
            continue
        endpoint = values[zero_index - 1]
        if sum(endpoint.values()) == 1:
            distance = zero_index - 1
            intermediate_projective_support = sorted({
                vertex
                for value in values[:distance]
                for vertex, coefficient in value.items()
                if coefficient > 0
            })
            candidate = {
                "start": start,
                "end": next(iter(endpoint)),
                "distance": distance,
                "intermediate_projective_support": intermediate_projective_support,
                "passes_Iyama_8_1_wall_avoidance": not intermediate_projective_support,
            }
            numerical_terminal_ladders.append(candidate)
            if not intermediate_projective_support:
                genuine_pairs.append({
                    "start": candidate["start"],
                    "end": candidate["end"],
                    "distance": candidate["distance"],
                })

    inverse_tau = {target: source for source, target in AMBIENT_TAU.items()}
    old_plus = sorted(set(VERTICES) & AMBIENT_PROJECTIVES)
    old_minus = sorted(set(VERTICES) & AMBIENT_INJECTIVES)
    plus_shell_by_label = {
        label: inverse_tau[label]
        for label in KILLED
        if label in inverse_tau and inverse_tau[label] in VERTICES
    }
    minus_shell_by_label: dict[int, int] = {}
    sigma_plus = sorted(label for label, shell in plus_shell_by_label.items()
                        if shell in s_plus and shell not in old_plus)
    sigma_minus = sorted(label for label, shell in minus_shell_by_label.items()
                         if shell in s_minus and shell not in old_minus)

    assert plus_epic == {3: True, 4: False, 5: True}
    assert minus_monic == {3: False, 4: True, 5: False}
    assert s_plus == [4] and s_minus == [3, 5]
    assert minimal_generators == [[4]]
    assert minimal_cogenerators == [[3, 5]]
    assert numerical_terminal_ladders == [{
        "start": 4,
        "end": 4,
        "distance": 1,
        "intermediate_projective_support": [3, 5],
        "passes_Iyama_8_1_wall_avoidance": False,
    }]
    assert genuine_pairs == []
    assert old_plus == [] and old_minus == [3, 4, 5]
    assert plus_shell_by_label == {0: 5, 1: 4, 2: 3}
    assert sigma_plus == [1] and sigma_minus == []

    payload = {
        "name": "nakayama_boundary_bijection_a3_obstruction",
        "date": "2026-07-15",
        "command": (
            "uv run python experiments/op-invariance/"
            "nakayama_boundary_bijection_a3_obstruction.py"
        ),
        "conventions": (
            "right modules; ambient hereditary inward A3 mesh labels as in "
            "ladder_law_full_verification_v1.json; B is the killed packet"
        ),
        "ambient": {
            "killed_packet": list(KILLED),
            "tau": AMBIENT_TAU,
            "projectives": sorted(AMBIENT_PROJECTIVES),
            "injectives": sorted(AMBIENT_INJECTIVES),
        },
        "factor": {
            "vertices": list(VERTICES),
            "arrows": [list(arrow) for arrow in ARROWS],
            "tau": {},
            "tau_projectives": list(VERTICES),
            "tau_injectives": list(VERTICES),
            "positive_boundary_epic": plus_epic,
            "negative_boundary_monic": minus_monic,
            "S_plus": s_plus,
            "S_minus": s_minus,
            "minimal_weak_generators": minimal_generators,
            "minimal_weak_cogenerators": minimal_cogenerators,
            "eta_ladders": {
                str(start): [{str(vertex): coefficient for vertex, coefficient in value.items()}
                             for value in values]
                for start, values in eta.items()
            },
            "numerical_terminal_ladders": numerical_terminal_ladders,
            "genuine_nakayama_pairs": genuine_pairs,
        },
        "marks": {
            "old_plus": old_plus,
            "old_minus": old_minus,
            "plus_shell_by_label": plus_shell_by_label,
            "minus_shell_by_label": minus_shell_by_label,
            "sigma_plus": sigma_plus,
            "sigma_minus": sigma_minus,
            "plus_admissible": set(s_plus) <= set(old_plus) | set(plus_shell_by_label.values()),
            "minus_admissible": set(s_minus) <= set(old_minus) | set(minus_shell_by_label.values()),
        },
        "checks": {
            "strict_by_projective_visibility": weakly_generates(set(s_plus)),
            "dual_strict_by_injective_covisibility": weakly_cogenerates(set(s_minus)),
            "S_boundary_cardinalities_differ": len(s_plus) != len(s_minus),
            "single_plus_mark_but_no_minus_mark": len(sigma_plus) == 1 and not sigma_minus,
            "no_genuine_nakayama_pairs": not genuine_pairs,
            "nakayama_pairs_do_not_biject_S_boundaries": not genuine_pairs,
        },
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# A3 obstruction to Nakayama pairing of mandatory boundaries",
        "",
        "Date: `2026-07-15`",
        "",
        f"Command: `{payload['command']}`",
        "",
        "Kill the three projectives `{0,1,2}` in the hereditary inward-A3 mesh.",
        "The strict factor is the path category `4 -> 3, 4 -> 5`, with every",
        "vertex both tau-projective and tau-injective.",
        "",
        "- `S+={4}` is the unique minimal weak generator.",
        "- `S-={3,5}` is the unique minimal weak cogenerator.",
        "- The numerical recurrence from `4` is `3+5 -> 4 -> 0`, but it is",
        "  not a Nakayama pair: Iyama II, 8.1 requires the intermediate",
        "  `Y_0=3+5` to avoid the tau-projective wall, whereas every factor",
        "  vertex is tau-projective.",
        "- Thus the factor has no genuine Nakayama pairs at all.",
        "- The `S-` vertices `3,5` have zero negative middle and no Nakayama pair.",
        "- Relative to the ambient marks, `old+` is empty and `old-={3,4,5}`.",
        "  Thus `sigma+={1}` (the shell `tau^-1=4`) while `sigma-` is empty.",
        "",
        "Hence strictness does not make the Nakayama-pair relation a bijection",
        "between `S+` and `S-`, even on a plus-admissible and minus-admissible",
        "packet with exactly one mandatory plus mark.",
        "",
    ]
    OUT_MD.write_text("\n".join(lines))
    print(json.dumps(payload["checks"], indent=2))


if __name__ == "__main__":
    main()
