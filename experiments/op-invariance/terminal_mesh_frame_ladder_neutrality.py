"""Audit the mandatory-frame/ladder-neutral terminal-toggle criterion.

This is a targeted audit of the two synchronized cyclic Nakayama controls.
It does not enumerate new algebras.  It independently recomputes factor-ladder
death on the frozen exact translation quivers and checks:

* the Kupisch (2,3,4,3) Q/S bypass frames on every full-zone wall base;
* the terminal subfamilies and their sign-reversing coordinate toggles; and
* the sharp kC3/J3 bare-mesh obstruction at mask 459.

Run from the repository root:

    uv run python experiments/op-invariance/terminal_mesh_frame_ladder_neutrality.py
"""

from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INPUT_KUPISCH = ROOT / "data/op-invariance/terminal_nakayama_kupisch_2343.json"
INPUT_C3J3 = ROOT / "data/op-invariance/terminal_multifixed_cyclic_nakayama_c3j3.json"
OUTPUT_JSON = ROOT / "data/op-invariance/terminal_mesh_frame_ladder_neutrality.json"
OUTPUT_MD = ROOT / "results/op-invariance/terminal_mesh_frame_ladder_neutrality.md"
COMMAND = "uv run python experiments/op-invariance/terminal_mesh_frame_ladder_neutrality.py"


def file_hash(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def bits(mask: int, n: int) -> list[int]:
    return [vertex for vertex in range(n) if mask >> vertex & 1]


def normalize_ar(data: dict, shore: str) -> dict:
    ar = data["exact_AR_reconstruction"]
    n = len(ar["canonical_modules"])
    arrows = [tuple(edge) for edge in ar["arrows"]]
    tau = {int(source): int(target) for source, target in ar["tau"].items()}
    if shore == "S":
        arrows = [(target, source) for source, target in arrows]
        tau = {target: source for source, target in tau.items()}
    return {"n": n, "arrows": arrows, "tau": tau}


def projectives(tq: dict) -> set[int]:
    return set(range(tq["n"])) - set(tq["tau"])


def exact_translation_incidence(tq: dict) -> bool:
    multiplicity = Counter(tq["arrows"])
    return all(
        multiplicity[(source, target)]
        == multiplicity[(tq["tau"][target], source)]
        for target in tq["tau"]
        for source in range(tq["n"])
    )


def incidence(tq: dict) -> tuple[dict[int, list[int]], dict[int, list[int]]]:
    incoming: dict[int, list[int]] = defaultdict(list)
    outgoing: dict[int, list[int]] = defaultdict(list)
    for source, target in tq["arrows"]:
        incoming[target].append(source)
        outgoing[source].append(target)
    return incoming, outgoing


def zone(tq: dict, packet: int) -> int:
    answer = packet
    for source, target in tq["arrows"]:
        if packet >> target & 1:
            answer |= 1 << source
    return answer


def factor_ladders(tq: dict, packet: int) -> dict[int, dict]:
    """Return exact positive-part ladders and old-wall hit status."""
    vertices = bits(packet, tq["n"])
    position = {vertex: index for index, vertex in enumerate(vertices)}
    vertex_set = set(vertices)
    incoming, _ = incidence(tq)

    theta_rows = []
    translate_rows = []
    for vertex in vertices:
        row = Counter(
            position[source]
            for source in incoming[vertex]
            if source in vertex_set
        )
        theta_rows.append(tuple(row.items()))
        translate_rows.append(
            position[tq["tau"][vertex]]
            if row and vertex in tq["tau"] and tq["tau"][vertex] in vertex_set
            else None
        )
    wall_positions = {
        position[vertex] for vertex in vertex_set & projectives(tq)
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
            target = translate_rows[source]
            if coefficient and target is not None:
                answer[target] += coefficient
        return answer

    result = {}
    for start, vertex in enumerate(vertices):
        if start in wall_positions:
            continue
        previous_two = [0] * len(vertices)
        previous_two[start] = 1
        previous_one = theta(previous_two)
        sequence = [previous_two, previous_one]
        reached = any(previous_one[index] for index in wall_positions)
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
            sequence.append(previous_one)
            reached = any(previous_one[index] for index in wall_positions)
        result[vertex] = {
            "reaches_old_wall": reached,
            "sequence": [
                {
                    str(vertices[index]): coefficient
                    for index, coefficient in enumerate(vector)
                    if coefficient
                }
                for vector in sequence
            ],
        }
    return result


def dead_vertices(tq: dict, packet: int) -> set[int]:
    return {
        vertex
        for vertex, row in factor_ladders(tq, packet).items()
        if not row["reaches_old_wall"]
    }


def sink_sccs(tq: dict, packet: int) -> list[set[int]]:
    vertices = bits(packet, tq["n"])
    outgoing: dict[int, list[int]] = defaultdict(list)
    for source, target in tq["arrows"]:
        if packet >> source & 1 and packet >> target & 1:
            outgoing[source].append(target)

    reachability = {}
    for start in vertices:
        reached = {start}
        stack = [start]
        while stack:
            for target in outgoing[stack.pop()]:
                if target not in reached:
                    reached.add(target)
                    stack.append(target)
        reachability[start] = reached

    unseen = set(vertices)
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
        vertex: index
        for index, component in enumerate(components)
        for vertex in component
    }
    return [
        component
        for index, component in enumerate(components)
        if not any(
            component_of[target] != index
            for source, target in tq["arrows"]
            if source in component and packet >> target & 1
        )
    ]


def terminal_row(tq: dict, packet: int) -> dict:
    dead = dead_vertices(tq, packet)
    sinks = sink_sccs(tq, packet)
    full_zone = zone(tq, packet) == (1 << tq["n"]) - 1
    wall_contact = bool(set(bits(packet, tq["n"])) & projectives(tq))
    supported = all(dead & component for component in sinks) and all(
        any(vertex in component for component in sinks) for vertex in dead
    )
    terminal = full_zone and wall_contact and bool(dead) and supported
    return {
        "terminal": terminal,
        "full_zone": full_zone,
        "wall_contact": wall_contact,
        "dead": sorted(dead),
        "sink_sccs": [sorted(component) for component in sinks],
        "signed_charge": (
            (-1) ** (packet.bit_count() + len(sinks)) if terminal else 0
        ),
    }


def frame_conditions(tq: dict, *, x: int, a: int, z: int, b: int) -> dict:
    incoming, outgoing = incidence(tq)
    return {
        "x_is_nonprojective": x not in projectives(tq),
        "tau_b_is_a": tq["tau"].get(b) == a,
        "incoming_b_is_x_plus_z": sorted(incoming[b]) == sorted([x, z]),
        "outgoing_a_is_x_plus_z": sorted(outgoing[a]) == sorted([x, z]),
        "x_has_unique_predecessor_a": incoming[x] == [a],
        "x_has_unique_successor_b": outgoing[x] == [b],
        "bypass_a_z_b": z in outgoing[a] and b in outgoing[z],
    }


def audit_frame_slice(
    tq: dict, terminal_terms: dict, *, x: int, a: int, z: int, b: int
) -> dict:
    assert exact_translation_incidence(tq)
    conditions = frame_conditions(tq, x=x, a=a, z=z, b=b)
    assert all(conditions.values())
    frame_mask = (1 << a) | (1 << z) | (1 << b)
    full = (1 << tq["n"]) - 1
    wall = projectives(tq)
    slice_rows = []
    for base in range(1 << tq["n"]):
        if base >> x & 1 or base & frame_mask != frame_mask:
            continue
        if zone(tq, base) != full or not (set(bits(base, tq["n"])) & wall):
            continue
        old_dead = dead_vertices(tq, base)
        new_dead = dead_vertices(tq, base | (1 << x))
        slice_rows.append(
            {
                "base": base,
                "old_death_invariance": new_dead - {x} == old_dead,
                "frame_shadowing": x not in new_dead or a in old_dead,
                "x_is_dead_after_toggle": x in new_dead,
            }
        )
    assert slice_rows
    assert all(
        row["old_death_invariance"] and row["frame_shadowing"]
        for row in slice_rows
    )

    terms = {int(mask): row for mask, row in terminal_terms.items()}
    assert all(mask & frame_mask == frame_mask for mask in terms)
    bases = sorted(mask for mask in terms if not (mask >> x & 1))
    for base in bases:
        top = base | (1 << x)
        assert top in terms
        assert int(terms[top]["signed_charge"]) == -int(
            terms[base]["signed_charge"]
        )
        assert terminal_row(tq, base)["dead"] == terms[base]["dead"]
        assert terminal_row(tq, top)["dead"] == terms[top]["dead"]
    assert len(terms) == 2 * len(bases)

    return {
        "frame": {"x": x, "a": a, "z": z, "b": b},
        "frame_conditions": conditions,
        "full_zone_wall_frame_base_count": len(slice_rows),
        "old_death_invariance_count": sum(
            row["old_death_invariance"] for row in slice_rows
        ),
        "frame_shadowing_count": sum(row["frame_shadowing"] for row in slice_rows),
        "x_dead_base_count": sum(row["x_is_dead_after_toggle"] for row in slice_rows),
        "terminal_base_count": len(bases),
        "terminal_term_count": len(terms),
        "terminal_toggle_pairs": [
            [base, base | (1 << x)] for base in bases
        ],
    }


def c3j3_bare_mesh_obstruction(data: dict) -> dict:
    tq = normalize_ar(data, "Q")
    assert exact_translation_incidence(tq)
    base = 459
    x, a, z, b = 2, 6, 3, 8
    top = base | (1 << x)
    incoming, outgoing = incidence(tq)
    assert tq["tau"][b] == a
    assert sorted(incoming[b]) == [x, z]
    assert sorted(outgoing[a]) == [x, z]
    frame_mask = (1 << a) | (1 << z) | (1 << b)
    assert base & frame_mask == frame_mask
    base_row = terminal_row(tq, base)
    top_row = terminal_row(tq, top)
    assert base_row["terminal"] and base_row["dead"] == [8]
    assert not top_row["terminal"] and top_row["dead"] == []
    terminal_masks = {
        int(mask) for mask in data["terminal_families"]["wall_terms_Q"]
    }
    assert base in terminal_masks
    assert top not in terminal_masks
    mandatory_intersection = set(range(tq["n"]))
    for mask in terminal_masks:
        mandatory_intersection &= set(bits(mask, tq["n"]))
    assert mandatory_intersection == {6, 7, 8}
    ladders_base = factor_ladders(tq, base)
    ladders_top = factor_ladders(tq, top)
    assert ladders_base[8]["sequence"] == [
        {"8": 1},
        {"3": 1},
        {},
    ]
    assert ladders_top[8]["sequence"][0:2] == [
        {"8": 1},
        {"2": 1, "3": 1},
    ]
    return {
        "algebra": "kC3/J^3",
        "base": base,
        "top_after_toggling_x": top,
        "frame": {"x": x, "a": a, "z": z, "b": b},
        "x_is_projective": x in projectives(tq),
        "base_vertices": bits(base, tq["n"]),
        "base_terminal_row": base_row,
        "top_terminal_row": top_row,
        "base_ladder_at_b": ladders_base[8]["sequence"],
        "top_ladder_at_b_until_wall": ladders_top[8]["sequence"],
        "global_terminal_mandatory_intersection": sorted(mandatory_intersection),
        "mechanism": (
            "the new projective middle summand x=2 is reached in the first "
            "ladder layer and revives b=8"
        ),
    }


def main() -> None:
    kupisch = json.loads(INPUT_KUPISCH.read_text())
    c3j3 = json.loads(INPUT_C3J3.read_text())
    q = audit_frame_slice(
        normalize_ar(kupisch, "Q"),
        kupisch["terminal_families"]["Q_terms"],
        x=7,
        a=11,
        z=10,
        b=9,
    )
    s = audit_frame_slice(
        normalize_ar(kupisch, "S"),
        kupisch["terminal_families"]["S_terms"],
        x=4,
        a=11,
        z=3,
        b=0,
    )
    obstruction = c3j3_bare_mesh_obstruction(c3j3)

    date = datetime.now().astimezone().isoformat(timespec="seconds")
    output = {
        "name": "terminal_mesh_frame_ladder_neutrality",
        "date": date,
        "command": COMMAND,
        "scope": (
            "targeted exact audit of the frozen Kupisch (2,3,4,3) Q/S "
            "frames and one kC3/J3 bare-mesh obstruction; not an algebra census"
        ),
        "conventions": {
            "modules": "right modules",
            "projective_wall": "V-domain(tau)",
            "factor_ladder": "positive-part Iyama recurrence on the packet",
            "old_death_invariance": "Dead(C+x) intersect C = Dead(C)",
            "frame_shadowing": "x in Dead(C+x) implies a in Dead(C)",
        },
        "sources": {
            str(INPUT_KUPISCH.relative_to(ROOT)): file_hash(INPUT_KUPISCH),
            str(INPUT_C3J3.relative_to(ROOT)): file_hash(INPUT_C3J3),
        },
        "kupisch_2343": {"Q": q, "S": s},
        "bare_mesh_obstruction": obstruction,
        "verdict": {
            "kupisch_named_certificate_scope_passes_ladder_neutrality": True,
            "bare_two_summand_mesh_forces_ladder_neutrality": False,
            "universal_terminal_toggle_theorem_claimed": False,
        },
    }
    OUTPUT_JSON.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")

    lines = [
        "# Mandatory mesh-frame ladder-neutrality audit",
        "",
        f"Date: {date}",
        "",
        f"Command: `{COMMAND}`",
        "",
        "This is a targeted audit of two frozen exact cyclic Nakayama controls, not a new algebra census.",
        "",
        "| shore | frame `(a -> (x+z) -> b)` | full-zone wall bases | old-death invariant | frame-shadowed | terminal toggle pairs |",
        "|---|---|---:|---:|---:|---:|",
        f"| Kupisch Q | `11 -> (7+10) -> 9` | {q['full_zone_wall_frame_base_count']} | {q['old_death_invariance_count']} | {q['frame_shadowing_count']} | {q['terminal_base_count']} |",
        f"| Kupisch S | `11 -> (4+3) -> 0` | {s['full_zone_wall_frame_base_count']} | {s['old_death_invariance_count']} | {s['frame_shadowing_count']} | {s['terminal_base_count']} |",
        "",
        "Every terminal packet contains its displayed frame. The optional coordinate is nonprojective, has exactly the displayed predecessor and successor, and its toggle reverses terminal charge. The stronger full-zone wall slice checks `100/100` Q and `104/104` S bases for both factor-ladder conditions.",
        "",
        "The bare mesh implication is false already for `kC3/J^3`. Packet `459={0,1,3,6,7,8}` is terminal with `Dead={8}` and contains the fixed frame `6 -> (2+3) -> 8` except for optional leg `2`. Toggling projective `2` gives packet `463` and `Dead=empty`: the first ladder layer at `8` now contains projective `2`. Moreover the intersection of all terminal packets is only `{6,7,8}`, so no complementary middle leg is globally mandatory. Thus exact translation incidence and Nakayama seriality do not by themselves force either ladder-neutrality or a global mandatory bypass.",
        "",
        "The general sufficient criterion is proved in the accompanying note; the Kupisch application remains a named finite-certificate statement, not a universal Nakayama theorem.",
    ]
    OUTPUT_MD.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUTPUT_JSON.relative_to(ROOT)}")
    print(f"wrote {OUTPUT_MD.relative_to(ROOT)}")
    print("Kupisch Q full-zone wall frame bases:", q["full_zone_wall_frame_base_count"])
    print("Kupisch S full-zone wall frame bases:", s["full_zone_wall_frame_base_count"])
    print("kC3/J3 obstruction: 459 terminal, 463 nonterminal")


if __name__ == "__main__":
    main()
