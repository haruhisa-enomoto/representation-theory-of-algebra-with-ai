"""Verify the first semisimple two-shell interaction and its cocycle law.

The marked AR data are the exact QPA controls already stored in
``ladder_law_full_verification_v1.json``.  This script independently reruns
the FAC Horn closures for the six controls, identifies their simple modules
from projective Hom rows, and enumerates the four wall-visibility families

    F0, F1, F2, F12.

It then checks the common-final-factor cocycle

    (F1-F0) + (F12-F1) = (F2-F0) + (F12-F2)

and compares the resulting certificate with the committed JSON.

Run from the repository root:

    uv run python experiments/op-invariance/two_simple_shell_interaction.py
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat import hornlat  # noqa: E402


SOURCE = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
A2_SOURCE = ROOT / "data/op-invariance/one_simple_factor_separation_a2.json"
DATA = ROOT / "data/op-invariance/two_simple_shell_interaction.json"
CASES = (
    "A3_line",
    "A3_fork",
    "A3_rad2",
    "A4_line",
    "A4_mixed",
    "D4_star",
)


def bits(mask: int) -> list[int]:
    return [vertex for vertex in range(mask.bit_length()) if mask >> vertex & 1]


def tq_from_mesh(mesh: dict) -> dict:
    arrows = []
    for target, middle in mesh["mid"].items():
        arrows.extend((int(source), int(target)) for source in middle)
    for target, radical in mesh["radp"].items():
        arrows.extend((int(source), int(target)) for source in radical)
    return {
        "n": mesh["n"],
        "arrows": arrows,
        "tau": {int(source): int(target) for source, target in mesh["tau"].items()},
    }


def factor_ladder_data(tq: dict, outside: int):
    vertices = bits(outside)
    index = {vertex: pos for pos, vertex in enumerate(vertices)}
    vertex_set = set(vertices)
    incoming = defaultdict(list)
    for source, target in tq["arrows"]:
        incoming[target].append(source)
    theta_rows = []
    tau_rows = []
    for vertex in vertices:
        row = defaultdict(int)
        for source in incoming[vertex]:
            if source in vertex_set:
                row[index[source]] += 1
        theta_rows.append(tuple(sorted(row.items())))
        translate = tq["tau"].get(vertex)
        tau_rows.append(index[translate] if translate in vertex_set and row else None)

    def theta(vector):
        result = [0] * len(vertices)
        for target, coefficient in enumerate(vector):
            for source, multiplicity in theta_rows[target]:
                result[source] += coefficient * multiplicity
        return result

    def tau(vector):
        result = [0] * len(vertices)
        for source, coefficient in enumerate(vector):
            translate = tau_rows[source]
            if coefficient and translate is not None:
                result[translate] += coefficient
        return result

    return vertices, index, theta, tau


def radical_layers(tq: dict, outside: int, start_vertex: int) -> list[list[int]]:
    vertices, index, theta, tau = factor_ladder_data(tq, outside)
    previous_two = [0] * len(vertices)
    previous_two[index[start_vertex]] = 1
    layers = [[start_vertex]]
    previous_one = theta(previous_two)
    steps = 0
    while any(previous_one):
        layers.append(
            [vertices[pos] for pos, coefficient in enumerate(previous_one) if coefficient]
        )
        steps += 1
        if steps > 100:
            raise RuntimeError("factor ladder did not terminate")
        current = [
            max(0, left - right)
            for left, right in zip(theta(previous_one), tau(previous_two))
        ]
        previous_two, previous_one = previous_one, current
    return layers


def reaches_wall(tq: dict, outside: int, start_vertex: int, wall: int) -> bool:
    return any(
        wall >> vertex & 1
        for layer in radical_layers(tq, outside, start_vertex)
        for vertex in layer
    )


def visible_family(tq: dict, killed_packet: int, wall: int) -> set[int]:
    """Subcategories of the packet factor accepted by a marked wall.

    A state is a subcategory on the original ground, disjoint from the
    killed packet.  Quotienting by the packet and the state leaves ``outside``;
    every outside vertex must reach an outside wall vertex.
    """
    full = (1 << tq["n"]) - 1
    factor_ground = full ^ killed_packet
    family = set()
    state = factor_ground
    while True:
        outside = full ^ (killed_packet | state)
        if all(reaches_wall(tq, outside, vertex, wall & outside) for vertex in bits(outside)):
            family.add(state)
        if state == 0:
            break
        state = (state - 1) & factor_ground
    return family


def mesh_hom_dimensions(tq: dict) -> list[list[int]]:
    full = (1 << tq["n"]) - 1
    hom = [[0] * tq["n"] for _ in range(tq["n"])]
    for target in range(tq["n"]):
        for layer in radical_layers(tq, full, target):
            for source in layer:
                hom[source][target] += 1
    return hom


def simple_data(tq: dict) -> tuple[list[int], dict[int, int]]:
    hom = mesh_hom_dimensions(tq)
    projectives = [vertex for vertex in range(tq["n"]) if vertex not in tq["tau"]]
    simple_for_projective = {}
    for projective in projectives:
        candidates = [
            target
            for target in range(tq["n"])
            if all(
                hom[other][target] == int(other == projective)
                for other in projectives
            )
        ]
        if len(candidates) != 1:
            raise AssertionError((projective, candidates))
        simple_for_projective[projective] = candidates[0]
    return projectives, simple_for_projective


def profile(family: set[int], factor_ground: int) -> tuple[int, ...]:
    answer = [0] * (factor_ground.bit_count() + 1)
    for state in family:
        answer[(state & factor_ground).bit_count()] += 1
    return tuple(answer)


def vector_subtract(left, right):
    return tuple(a - b for a, b in zip(left, right))


def vector_add(left, right):
    return tuple(a + b for a, b in zip(left, right))


def interaction_vector(full, first, second, old):
    return tuple(a - b - c + d for a, b, c, d in zip(full, first, second, old))


def state_counts(states: set[int]) -> dict[str, int]:
    count = defaultdict(int)
    for state in states:
        count[str(state.bit_count())] += 1
    return dict(sorted(count.items(), key=lambda item: int(item[0])))


def scan_pair(tq: dict, projectives: list[int], first: int, second: int) -> dict:
    full_ground = (1 << tq["n"]) - 1
    packet = (1 << first) | (1 << second)
    factor_ground = full_ground ^ packet
    old_wall = sum(1 << vertex for vertex in projectives)
    inverse_tau = {target: source for source, target in tq["tau"].items()}
    shell_first = inverse_tau.get(first)
    shell_second = inverse_tau.get(second)
    first_wall = old_wall | (0 if shell_first is None else 1 << shell_first)
    second_wall = old_wall | (0 if shell_second is None else 1 << shell_second)
    families = {
        "old": visible_family(tq, packet, old_wall),
        "first": visible_family(tq, packet, first_wall),
        "second": visible_family(tq, packet, second_wall),
        "full": visible_family(tq, packet, first_wall | second_wall),
    }
    profiles = {key: profile(value, factor_ground) for key, value in families.items()}
    increments = {
        "first_given_old": vector_subtract(profiles["first"], profiles["old"]),
        "second_given_first": vector_subtract(profiles["full"], profiles["first"]),
        "second_given_old": vector_subtract(profiles["second"], profiles["old"]),
        "first_given_second": vector_subtract(profiles["full"], profiles["second"]),
    }
    interaction = interaction_vector(
        profiles["full"], profiles["first"], profiles["second"], profiles["old"]
    )
    assert vector_add(
        increments["first_given_old"], increments["second_given_first"]
    ) == vector_add(
        increments["second_given_old"], increments["first_given_second"]
    )
    assert vector_subtract(
        increments["second_given_first"], increments["second_given_old"]
    ) == interaction
    assert vector_subtract(
        increments["first_given_second"], increments["first_given_old"]
    ) == interaction
    cooperative = families["full"] - (families["first"] | families["second"])
    redundant = (families["first"] & families["second"]) - families["old"]
    surviving_shells = [
        shell
        for shell in (shell_first, shell_second)
        if shell is not None and not (packet >> shell & 1)
    ]
    return {
        "pair": [first, second],
        "shells": [shell_first, shell_second],
        "surviving_shells": surviving_shells,
        "families": families,
        "profiles": profiles,
        "increments": increments,
        "interaction": interaction,
        "cooperative": cooperative,
        "redundant": redundant,
        "statewise_context_independent": (
            families["first"] - families["old"]
            == families["full"] - families["second"]
            and families["second"] - families["old"]
            == families["full"] - families["first"]
        ),
    }


def witness_record(tq: dict, row: dict, state: int, projectives: list[int]) -> dict:
    packet = sum(1 << vertex for vertex in row["pair"])
    outside = ((1 << tq["n"]) - 1) ^ (packet | state)
    old_wall = sum(1 << vertex for vertex in projectives) & outside
    shell_wall = sum(1 << vertex for vertex in row["surviving_shells"]) & outside
    root_universe = old_wall | shell_wall
    reach = {}
    shell_support_hypergraph = {}
    for vertex in bits(outside):
        layers = radical_layers(tq, outside, vertex)
        support = {entry for layer in layers for entry in layer}
        old_hits = sorted(support & set(bits(old_wall)))
        shell_hits = sorted(support & set(bits(shell_wall)))
        reach[str(vertex)] = {
            "layers": layers,
            "marked_roots_reached": sorted(support & set(bits(root_universe))),
        }
        if not old_hits:
            shell_support_hypergraph[str(vertex)] = shell_hits
    return {
        "kept_factor_subcategory": bits(state),
        "outside_quotient_vertices": bits(outside),
        "old_wall_outside": bits(old_wall),
        "new_shell_wall_outside": bits(shell_wall),
        "old_undetected_shell_support_hypergraph": shell_support_hypergraph,
        "radical_layers_and_root_hits": reach,
    }


def serializable_pair(row: dict) -> dict:
    return {
        "pair": row["pair"],
        "shells": row["shells"],
        "surviving_shells": row["surviving_shells"],
        "profiles": {key: list(value) for key, value in row["profiles"].items()},
        "increments": {key: list(value) for key, value in row["increments"].items()},
        "interaction": list(row["interaction"]),
        "cooperative_state_counts": state_counts(row["cooperative"]),
        "cooperative_state_masks": sorted(row["cooperative"]),
        "redundant_state_counts": state_counts(row["redundant"]),
        "redundant_state_masks": sorted(row["redundant"]),
        "statewise_context_independent": row["statewise_context_independent"],
    }


def a2_record() -> dict:
    one_simple = json.loads(A2_SOURCE.read_text(encoding="utf-8"))
    assert one_simple["profiles"]["shell_correction"] == [0, 1, 0]
    # Vertices S,P,T = 0,1,2 with tau(T)=S.  Killing both simples leaves P;
    # tau^-S=T is already zero in the common final factor.
    tq = {"n": 3, "arrows": [(0, 1), (1, 2)], "tau": {2: 0}}
    packet = (1 << 0) | (1 << 2)
    old = visible_family(tq, packet, (1 << 0) | (1 << 1))
    full = visible_family(tq, packet, (1 << 0) | (1 << 1) | (1 << 2))
    assert old == full == {0, 1 << 1}
    return {
        "ar_sequence": "0 -> S -> P -> T -> 0",
        "one_simple_plus_corrections": {"kill_S": [0, 1, 0], "kill_T": [0, 0, 0]},
        "naive_unrestricted_order_totals": {
            "S_then_T": [0, 1, 0],
            "T_then_S": [0, 0, 0],
        },
        "kill_both_final_factor_profiles": {
            "ambient_old_wall": list(profile(old, 1 << 1)),
            "relative_full_wall": list(profile(full, 1 << 1)),
            "correction": [0, 0],
        },
        "reason": "the shell tau^-S=T is killed by the final packet, so its first-stage correction must be retracted rather than added",
    }


def certificate() -> dict:
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    controls = {}
    selected = {}
    with tempfile.TemporaryDirectory(prefix="two-simple-shell-") as temporary:
        for name in CASES:
            tq = tq_from_mesh(source["mesh_data"][name])
            projectives, simple_for_projective = simple_data(tq)
            simples = sorted(simple_for_projective.values())
            n_horn, q_family, _ = hornlat.horn_closed_family(
                source["algebra_configs"][name], name, temporary, timeout=580
            )
            assert n_horn == tq["n"]
            rows = []
            horn_matches = True
            for first, second in combinations(simples, 2):
                row = scan_pair(tq, projectives, first, second)
                packet = (1 << first) | (1 << second)
                horn_fiber = {state & ~packet for state in q_family if state & packet == packet}
                horn_matches &= horn_fiber == row["families"]["old"]
                rows.append(row)
            assert horn_matches
            interacting = [row for row in rows if any(row["interaction"])]
            # Pair interactions cannot alter the coatom coefficient.
            assert all(row["interaction"][-2] == 0 for row in rows)
            controls[name] = {
                "indecomposable_count": tq["n"],
                "projectives": projectives,
                "simple_for_projective": {
                    str(key): value for key, value in simple_for_projective.items()
                },
                "two_simple_pairs": len(rows),
                "pairs_with_two_surviving_shells": sum(
                    len(row["surviving_shells"]) == 2 for row in rows
                ),
                "interacting_pairs": [row["pair"] for row in interacting],
                "all_old_wall_fibers_match_exact_FAC_Horn": horn_matches,
            }
            if name == "A4_line":
                row = next(row for row in rows if row["pair"] == [3, 7])
                selected[name] = serializable_pair(row)
            elif name == "A4_mixed":
                row = next(row for row in rows if row["pair"] == [1, 3])
                selected[name] = serializable_pair(row)
                selected[name]["minimal_cooperative_witness"] = witness_record(
                    tq, row, 1 << 2, projectives
                )
            elif name == "D4_star":
                row = next(row for row in rows if row["pair"] == [1, 2])
                selected[name] = serializable_pair(row)
                selected[name]["minimal_cooperative_witness"] = witness_record(
                    tq, row, 1 << 11, projectives
                )

    assert all(not controls[name]["interacting_pairs"] for name in CASES[:3])
    assert all(
        controls[name]["pairs_with_two_surviving_shells"] == 0 for name in CASES[:3]
    )
    assert selected["A4_mixed"]["interaction"] == [0, 1, 4, 4, 4, 2, 1, 0, 0]
    assert selected["A4_mixed"]["redundant_state_masks"] == []
    assert selected["D4_star"]["interaction"] == [0, 1, 3, 6, 7, 6, 4, 2, 1, 0, 0]
    return {
        "name": "two_simple_shell_interaction",
        "date": "2026-07-14",
        "conventions": {
            "modules": "finite-dimensional right modules over GF(2) for the exact Horn controls",
            "factor_state": "a kept subcategory D on ind A minus the killed simple packet R",
            "old_family": "visibility in (mod A)/[R union D] from surviving images of projectives of A",
            "full_family": "visibility from old projectives plus surviving images of tau^-R",
            "grading": "number of factor indecomposables kept in D",
        },
        "sequential_state": (
            "Fix the final packet R and final factor E_R.  At a prefix R_i, lift D "
            "to E_(R_i) by adjoining the not-yet-killed simples R minus R_i; test that "
            "lift against the prefix full projective wall.  Equivalently, push every "
            "prefix wall into the common quotient (mod A)/[R union D]."
        ),
        "cocycle_law": (
            "delta_1|0 + delta_2|1 = delta_2|0 + delta_1|2 = F12-F0; "
            "I12=F12-F1-F2+F0, so delta_2|1=delta_2|0+I12 and "
            "delta_1|2=delta_1|0+I12"
        ),
        "interaction_meaning": (
            "pointwise I12 is +1 on cooperative states needing both shells, -1 on "
            "redundant states accepted by either shell separately but not by the old wall"
        ),
        "support_hypergraph_law": (
            "For fixed D and every outsider X not detected by the old wall, put "
            "H_X(D)={new shell Q | Hom in (mod A)/[R union D] from Q to X is nonzero}. "
            "A shell subset T accepts D exactly when T intersects every H_X(D)."
        ),
        "a2_naive_order_failure": a2_record(),
        "controls": controls,
        "selected_interactions": selected,
        "scope": (
            "all two-simple packets in A3 line, A3 fork, radical-square-zero A3, "
            "the equioriented and mixed hereditary A4 controls, and outward hereditary D4"
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dump", action="store_true")
    args = parser.parse_args()
    actual = certificate()
    if args.dump:
        print(json.dumps(actual, indent=2, sort_keys=True))
        return
    expected = json.loads(DATA.read_text(encoding="utf-8"))
    if actual != expected:
        raise AssertionError("stored two-simple shell certificate does not match")
    print("two_simple_shell_interaction: PASS")
    print("A2: naive unrestricted stage sum is order-dependent; final-factor correction is zero")
    print("A3 line/fork/rad2: no pair interaction and no pair of surviving shells")
    print("A4 mixed: first cooperative interaction q+4q^2+4q^3+4q^4+2q^5+q^6")
    print("D4: symmetric cooperative interaction q+3q^2+6q^3+7q^4+6q^5+4q^6+2q^7+q^8")


if __name__ == "__main__":
    main()
