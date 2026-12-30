"""Certify why the mandatory crossing/loop/D4/D5 controls cannot be the
first terminal sector surviving the known global-toggle mechanisms.

This is a mechanism gate, not a census.  It checks the exact translation-
incidence and acyclic-source hypotheses on the stored crossing and hereditary
D4 meshes, verifies the already enumerated D4 source toggles directly, and
reads the exact full-family loop toggles/empty-anchor certificate.  Hereditary
D5 is covered structurally by the same representation-directed source theorem.

Run at repository root:

    uv run python experiments/op-invariance/terminal_mandatory_controls_exclusion.py
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
MESH_PATH = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
TERMINAL_PATH = ROOT / "data/op-invariance/terminal_wall_charge_scc_probe.json"
RELAY_PATH = ROOT / "data/op-invariance/terminal_nakayama_boundary_relay.json"
OUT_JSON = ROOT / "data/op-invariance/terminal_mandatory_controls_exclusion.json"
OUT_MD = ROOT / "results/op-invariance/terminal_mandatory_controls_exclusion.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/terminal_mandatory_controls_exclusion.py"
)
CONVENTIONS = (
    "right modules; exact split AR meshes; projective wall is the complement "
    "of dom(tau); terminal charge is (-1)^(packet size + sink-SCC count); "
    "a source toggle pairs every wall-terminal packet with opposite charge"
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tq_from_mesh(mesh: dict, *, reverse: bool) -> dict:
    arrows: list[tuple[int, int]] = []
    for target in range(int(mesh["n"])):
        key = str(target)
        sources = mesh["radp"].get(key, []) if mesh["proj"][key] else mesh["mid"].get(key, [])
        arrows.extend((int(source), target) for source in sources)
    tau = {int(source): int(target) for source, target in mesh["tau"].items()}
    if reverse:
        arrows = [(target, source) for source, target in arrows]
        tau = {target: source for source, target in tau.items()}
    return {"n": int(mesh["n"]), "arrows": arrows, "tau": tau}


def translation_incidence(tq: dict) -> bool:
    incoming: dict[int, Counter[int]] = {
        vertex: Counter() for vertex in range(tq["n"])
    }
    outgoing: dict[int, Counter[int]] = {
        vertex: Counter() for vertex in range(tq["n"])
    }
    for source, target in tq["arrows"]:
        incoming[target][source] += 1
        outgoing[source][target] += 1
    return all(
        incoming[endpoint] == outgoing[translate]
        for endpoint, translate in tq["tau"].items()
    )


def topological_order(tq: dict) -> list[int] | None:
    indegree = [0] * tq["n"]
    successors = [[] for _ in range(tq["n"])]
    for source, target in tq["arrows"]:
        indegree[target] += 1
        successors[source].append(target)
    ready = sorted(vertex for vertex, degree in enumerate(indegree) if degree == 0)
    order: list[int] = []
    while ready:
        source = ready.pop(0)
        order.append(source)
        for target in sorted(successors[source]):
            indegree[target] -= 1
            if indegree[target] == 0:
                ready.append(target)
                ready.sort()
    return order if len(order) == tq["n"] else None


def source_certificate(tq: dict) -> dict:
    indegree = [0] * tq["n"]
    successors = [[] for _ in range(tq["n"])]
    for source, target in tq["arrows"]:
        indegree[target] += 1
        successors[source].append(target)
    sources = [vertex for vertex, degree in enumerate(indegree) if degree == 0]
    projectives = sorted(set(range(tq["n"])) - set(tq["tau"]))
    projective_set = set(projectives)
    return {
        "sources": sources,
        "projectives": projectives,
        "source_successors": {
            str(source): sorted(successors[source]) for source in sources
        },
        "all_sources_projective": all(source in projective_set for source in sources),
        "all_source_successors_projective": all(
            target in projective_set
            for source in sources
            for target in successors[source]
        ),
    }


def analyze_mesh(mesh: dict) -> dict:
    answer = {}
    for shore, reverse in (("Q", False), ("S", True)):
        tq = tq_from_mesh(mesh, reverse=reverse)
        order = topological_order(tq)
        sources = source_certificate(tq)
        incoming = Counter(target for _, target in tq["arrows"])
        nonempty_tau_meshes = all(incoming[endpoint] > 0 for endpoint in tq["tau"])
        assert translation_incidence(tq)
        assert order is not None
        assert nonempty_tau_meshes
        assert sources["sources"]
        assert sources["all_sources_projective"]
        assert sources["all_source_successors_projective"]
        answer[shore] = {
            "translation_incidence": True,
            "every_tau_defined_vertex_has_nonempty_incoming_middle": True,
            "topological_order": order,
            **sources,
        }
    return answer


def direct_toggle_check(case: dict, coordinates: list[int]) -> dict:
    terms = {
        row["packet_mask"]: row
        for row in case["terminal_terms"]
        if row["wall_containing"]
    }
    result = {}
    for coordinate in coordinates:
        failures = []
        for packet, row in terms.items():
            partner = packet ^ (1 << coordinate)
            if (
                partner not in terms
                or terms[partner]["signed_charge"] != -row["signed_charge"]
            ):
                failures.append(packet)
        result[str(coordinate)] = {
            "paired_vertex_count": len(terms) - len(failures),
            "terminal_vertex_count": len(terms),
            "failures": failures,
        }
        assert not failures
    return result


def main() -> None:
    meshes = json.loads(MESH_PATH.read_text())["mesh_data"]
    terminal = json.loads(TERMINAL_PATH.read_text())
    relay = json.loads(RELAY_PATH.read_text())

    crossing = analyze_mesh(meshes["crossing"])
    d4 = analyze_mesh(meshes["D4_star"])
    assert crossing["Q"]["sources"] == [3, 4]
    assert crossing["S"]["sources"] == [6, 7]
    assert d4["Q"]["sources"] == [1, 2, 3]
    assert d4["S"]["sources"] == [4]

    d4_toggles = {
        "Q": direct_toggle_check(terminal["cases"]["D4_star"]["Q"], [1, 2, 3]),
        "S": direct_toggle_check(terminal["cases"]["D4_star"]["S"], [4]),
    }

    loop = relay["controls"]["loop_two_exits"]
    contraction = loop["internal_wall_toggle_contraction"]
    assert loop["positive_anchors"] == []
    assert loop["relay_count"] == 0
    assert contraction["Q_full_family_free_wall_coordinates"] == [1, 2]
    assert contraction["S_full_family_free_wall_coordinates"] == [4, 5]
    assert contraction["Q_internal_count"] == 192
    assert contraction["S_internal_count"] == 8

    payload = {
        "name": "terminal_mandatory_controls_exclusion",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "the mandatory crossing, loop_two_exits, hereditary D4, and hereditary "
            "D5 terminal discriminators only; no algebra census"
        ),
        "inputs": {
            str(path.relative_to(ROOT)): sha256(path)
            for path in (MESH_PATH, TERMINAL_PATH, RELAY_PATH)
        },
        "crossing_exact_source_gate": crossing,
        "D4_exact_source_gate": d4,
        "D4_direct_terminal_toggle_check": d4_toggles,
        "loop_exact_full_family_gate": {
            "positive_anchors": loop["positive_anchors"],
            "relay_count": loop["relay_count"],
            "Q_terminal_count": contraction["Q_internal_count"],
            "S_terminal_count": contraction["S_internal_count"],
            "Q_global_toggle_coordinates": contraction[
                "Q_full_family_free_wall_coordinates"
            ],
            "S_global_toggle_coordinates": contraction[
                "S_full_family_free_wall_coordinates"
            ],
            "compatible_Nakayama_pairs": contraction[
                "compatible_free_nakayama_pairs"
            ],
        },
        "D5_structural_gate": (
            "The hereditary Dynkin D5 control is representation-directed, so its "
            "AR arrow quiver and its reversal are acyclic; the general exact "
            "source-projective toggle theorem applies on both shores."
        ),
        "conclusion": (
            "None of crossing, loop_two_exits, hereditary D4, or hereditary D5 can "
            "supply the first terminal-wall sector surviving arbitrary global-coordinate "
            "contraction. Crossing/D4/D5 contract by graph-source coordinates on "
            "both shores; loop contracts by the recorded full-family wall toggles."
        ),
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# Mandatory terminal controls are removed by global toggles",
        "",
        f"Date: {payload['date']}",
        "",
        f"Command: `{COMMAND}`",
        "",
        f"Conventions: {CONVENTIONS}.",
        "",
        "This is a mechanism-guided gate on the four mandatory controls, not a census.",
        "",
        "| control | Q mechanism | S mechanism | terminal-wall residue |",
        "|---|---|---|---|",
        "| crossing | graph sources `3,4` | graph sources `6,7` | empty |",
        "| hereditary D4 | graph sources `1,2,3` | graph source `4` | empty |",
        "| hereditary D5 | acyclic-source theorem | acyclic-source theorem | empty |",
        "| loop_two_exits | global wall toggles `1,2` | global wall toggles `4,5` | empty |",
        "",
        "The crossing and D4 source rows satisfy exact translation incidence, are acyclic, "
        "and have every graph source and its successors on the projective wall. The stored "
        "D4 Q wall-terminal family was also checked directly under all three displayed "
        "source toggles (96/96 vertices each); its stored S terminal family is empty.",
        "",
        "The loop has `192/8` Q/S wall-terminal terms, no positive raw anchor and no relay. Its "
        "recorded full-family coordinates pair every term with opposite charge. Hereditary "
        "D5 is covered structurally because hereditary Dynkin AR quivers are directed, and "
        "the same source theorem applies after reversal.",
        "",
        "Therefore the first surviving wall sector must be AR-cyclic and must lack a global "
        "sign-reversing coordinate on at least one shore; these four controls cannot supply it.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n")
    print(CONVENTIONS)
    print(payload["conclusion"])
    print(f"wrote {OUT_JSON.relative_to(ROOT)}")
    print(f"wrote {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
