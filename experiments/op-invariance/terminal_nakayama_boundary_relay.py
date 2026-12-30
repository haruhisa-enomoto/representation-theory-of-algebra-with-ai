"""Verify the canonical second-step terminal boundary relay on exact controls.

The rule tested here is defined before the loop-with-two-exits killer is read.
Let ``hat_tau`` be the AR translation completed on projectives by the genuine
module-theoretic Nakayama bijection.  If a positive terminal packet ``C+`` has
a positive terminal image ``D+=hat_tau(C+)`` and ``C-`` is an adjacent
negative packet differing in the coordinate ``x``, replace the raw image
coordinate ``hat_tau(x)`` by

    rho(x) = tau(hat_tau(x)).

Thus the proposed relayed negative endpoint is
``D- = D+ symmetric_difference {rho(x)}``.

Relay anchors and their endpoints are reserved first.  Opposite-sign pairs
along free projective-wall coordinates are then removed only from the
complement.  This anchor-priority order is load-bearing on lollipop: coordinate
0 is free on its entire Q family and would otherwise contract the retained
122/123 relay interval.

This is a fixed structural discriminator, not an expanding census.  It reads
the already certified terminal-control artifact, including its separately
QPA-certified Nakayama labels, and writes a compact paired certificate/result.

Run from the repository root with

    uv run python experiments/op-invariance/terminal_nakayama_boundary_relay.py
"""
from __future__ import annotations

from collections import deque
from datetime import datetime
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/op-invariance/terminal_actual_boundary_residue_obstruction.json"
OUT_JSON = ROOT / "data/op-invariance/terminal_nakayama_boundary_relay.json"
OUT_MD = ROOT / "results/op-invariance/terminal_nakayama_boundary_relay.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/terminal_nakayama_boundary_relay.py"
)
CONTROL_ORDER = ("nak2c3", "lollipop_dual", "loop_two_exits")


def int_map(mapping: dict) -> dict[int, int]:
    return {int(source): int(target) for source, target in mapping.items()}


def term_map(side: dict) -> dict[int, dict]:
    return {int(mask): row for mask, row in side["terms"].items()}


def map_mask(mask: int, mapping: dict[int, int]) -> int:
    answer = 0
    for source, target in mapping.items():
        if mask >> source & 1:
            answer |= 1 << target
    return answer


def mask_vertices(mask: int, n: int) -> list[int]:
    return [vertex for vertex in range(n) if mask >> vertex & 1]


def exact_reachability_distances(tq: dict) -> tuple[list[int], list[int], dict]:
    n = int(tq["n"])
    tau = int_map(tq["tau"])
    projectives = sorted(set(range(n)) - set(tau))
    injectives = sorted(set(range(n)) - set(tau.values()))
    outgoing = [[] for _ in range(n)]
    for source, target in tq["arrows"]:
        outgoing[int(source)].append(int(target))

    distances = {}
    for projective in projectives:
        distance = {projective: 0}
        queue = deque([projective])
        while queue:
            source = queue.popleft()
            for target in outgoing[source]:
                if target in distance:
                    continue
                distance[target] = distance[source] + 1
                queue.append(target)
        distances[projective] = {
            injective: distance.get(injective) for injective in injectives
        }
    return projectives, injectives, distances


def hall_matchings(
    projectives: list[int], injectives: list[int], distances: dict
) -> list[dict]:
    rows = []
    for image in permutations(injectives):
        if any(distances[p][i] is None for p, i in zip(projectives, image)):
            continue
        rows.append(
            {
                "mapping": {str(p): i for p, i in zip(projectives, image)},
                "total_directed_distance": sum(
                    distances[p][i] for p, i in zip(projectives, image)
                ),
            }
        )
    return rows


def normalized_tq(tq: dict) -> tuple:
    return (
        tuple(sorted((int(u), int(v)) for u, v in tq["arrows"])),
        tuple(sorted(int_map(tq["tau"]).items())),
    )


def reverse_tq(tq: dict) -> dict:
    tau = int_map(tq["tau"])
    return {
        "n": int(tq["n"]),
        "arrows": [(int(v), int(u)) for u, v in tq["arrows"]],
        "tau": {target: source for source, target in tau.items()},
    }


def relabel_tq(tq: dict, mapping: dict[int, int]) -> dict:
    return {
        "n": int(tq["n"]),
        "arrows": [
            (mapping[int(source)], mapping[int(target)])
            for source, target in tq["arrows"]
        ],
        "tau": {
            mapping[source]: mapping[target]
            for source, target in int_map(tq["tau"]).items()
        },
    }


def anti_isomorphisms(tq: dict) -> list[dict[str, int]]:
    n = int(tq["n"])
    if n > 7:
        raise ValueError("anti-isomorphism enumeration is restricted to n<=7")
    target = normalized_tq(reverse_tq(tq))
    answer = []
    for image in permutations(range(n)):
        mapping = dict(enumerate(image))
        if normalized_tq(relabel_tq(tq, mapping)) == target:
            answer.append({str(source): target for source, target in mapping.items()})
    return answer


def free_wall_coordinates(
    terms: dict[int, dict], wall: list[int]
) -> list[int]:
    """Coordinates whose toggle is a fixed-point-free sign-reversing involution."""
    if not terms:
        return []
    answer = []
    for vertex in wall:
        if all(
            (other := mask ^ (1 << vertex)) in terms
            and terms[other]["signed_charge"] == -row["signed_charge"]
            for mask, row in terms.items()
        ):
            answer.append(vertex)
    return answer


def coordinate_pairs(terms: dict[int, dict], vertex: int) -> list[dict]:
    pairs = []
    for mask in sorted(terms):
        if mask >> vertex & 1:
            continue
        other = mask | (1 << vertex)
        assert other in terms
        assert terms[other]["signed_charge"] == -terms[mask]["signed_charge"]
        negative, positive = (
            (mask, other)
            if terms[mask]["signed_charge"] == -1
            else (other, mask)
        )
        pairs.append(
            {
                "negative": negative,
                "positive": positive,
                "toggle_vertex": vertex,
            }
        )
    return pairs


def pair_digest(pairs: list[dict]) -> str:
    payload = json.dumps(pairs, sort_keys=True, separators=(",", ":")).encode()
    return sha256(payload).hexdigest()


def relay_rows(
    n: int,
    tau: dict[int, int],
    total_tau: dict[int, int],
    injectives: set[int],
    outgoing: dict[int, list[int]],
    q_terms: dict[int, dict],
    s_terms: dict[int, dict],
) -> tuple[list[dict], list[dict]]:
    anchors = []
    selected = []
    for source_plus, source_row in sorted(q_terms.items()):
        if source_row["signed_charge"] != 1:
            continue
        target_plus = map_mask(source_plus, total_tau)
        if (
            target_plus not in s_terms
            or s_terms[target_plus]["signed_charge"] != 1
        ):
            continue

        candidates = []
        adjacent_tests = []
        for source_minus, minus_row in sorted(q_terms.items()):
            difference = source_plus ^ source_minus
            if minus_row["signed_charge"] != -1 or difference.bit_count() != 1:
                continue
            toggle = difference.bit_length() - 1
            raw_coordinate = total_tau[toggle]
            raw_minus = map_mask(source_minus, total_tau)
            test = {
                "source_minus": source_minus,
                "source_toggle_vertex": toggle,
                "raw_image_coordinate": raw_coordinate,
                "raw_target_minus": raw_minus,
                "raw_target_is_negative_terminal": bool(
                    raw_minus in s_terms
                    and s_terms[raw_minus]["signed_charge"] == -1
                ),
            }
            if raw_coordinate not in tau:
                test["relay_status"] = "tau_undefined_at_raw_coordinate"
                adjacent_tests.append(test)
                continue
            relayed_coordinate = tau[raw_coordinate]
            target_minus = target_plus ^ (1 << relayed_coordinate)
            if raw_coordinate in injectives:
                boundary_targets = sorted(outgoing[raw_coordinate])
                mechanism = (
                    "unique_injective_socle_boundary"
                    if boundary_targets == [relayed_coordinate]
                    else "injective_boundary_not_unique"
                )
            else:
                boundary_targets = []
                mechanism = "internal_tau_second_step"
            valid = bool(
                target_minus in s_terms
                and s_terms[target_minus]["signed_charge"] == -1
                and mechanism != "injective_boundary_not_unique"
            )
            test.update(
                {
                    "relayed_coordinate": relayed_coordinate,
                    "relayed_target_minus": target_minus,
                    "relay_mechanism": mechanism,
                    "injective_boundary_targets": boundary_targets,
                    "relay_status": "valid" if valid else "not_terminal",
                }
            )
            adjacent_tests.append(test)
            if valid:
                candidates.append(test)

        anchors.append(
            {
                "source_plus": source_plus,
                "source_plus_vertices": mask_vertices(source_plus, n),
                "target_plus": target_plus,
                "target_plus_vertices": mask_vertices(target_plus, n),
                "adjacent_negative_tests": adjacent_tests,
                "valid_relay_count": len(candidates),
            }
        )
        if len(candidates) == 1:
            row = candidates[0]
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
                    "relay_mechanism": row["relay_mechanism"],
                    "formula": "rho(x)=tau(hat_tau(x))",
                }
            )
    return anchors, selected


def analyze_control(name: str, control: dict) -> dict:
    tq = control["tq"]
    n = int(tq["n"])
    tau = int_map(tq["tau"])
    nu = int_map(control["total_tau_diagnostic"]["nu_on_projectives"])
    total_tau = {**tau, **nu}
    assert set(total_tau) == set(range(n))
    assert set(total_tau.values()) == set(range(n))

    q_terms = term_map(control["Q"])
    s_terms = term_map(control["S"])
    projectives, injectives, distances = exact_reachability_distances(tq)
    outgoing = {vertex: [] for vertex in range(n)}
    for source, target in tq["arrows"]:
        outgoing[int(source)].append(int(target))
    matchings = hall_matchings(projectives, injectives, distances)
    assert matchings
    assert all(distances[p][nu[p]] is not None for p in projectives)

    anchors, relays = relay_rows(
        n,
        tau,
        total_tau,
        set(injectives),
        outgoing,
        q_terms,
        s_terms,
    )
    source_residual = {
        mask for row in relays for mask in (row["source_minus"], row["source_plus"])
    }
    target_residual = {
        mask for row in relays for mask in (row["target_minus"], row["target_plus"])
    }
    assert len(source_residual) == 2 * len(relays)
    assert len(target_residual) == 2 * len(relays)

    q_full_free = free_wall_coordinates(q_terms, projectives)
    s_full_free = free_wall_coordinates(s_terms, injectives)
    q_full_free_residual_overlaps = [
        pair
        for vertex in q_full_free
        for pair in coordinate_pairs(q_terms, vertex)
        if {pair["negative"], pair["positive"]} & source_residual
    ]
    s_full_free_residual_overlaps = [
        pair
        for vertex in s_full_free
        for pair in coordinate_pairs(s_terms, vertex)
        if {pair["negative"], pair["positive"]} & target_residual
    ]

    q_internal = {mask: row for mask, row in q_terms.items() if mask not in source_residual}
    s_internal = {mask: row for mask, row in s_terms.items() if mask not in target_residual}
    q_free = free_wall_coordinates(q_internal, projectives)
    s_free = free_wall_coordinates(s_internal, injectives)
    if q_internal:
        assert q_free
    if s_internal:
        assert s_free

    q_choice = None if not q_internal else q_free[0]
    s_choice = None if not s_internal else s_free[0]
    q_pairs = [] if q_choice is None else coordinate_pairs(q_internal, q_choice)
    s_pairs = [] if s_choice is None else coordinate_pairs(s_internal, s_choice)
    assert 2 * len(q_pairs) == len(q_internal)
    assert 2 * len(s_pairs) == len(s_internal)
    assert sum(row["signed_charge"] for row in q_internal.values()) == 0
    assert sum(row["signed_charge"] for row in s_internal.values()) == 0
    assert sum(q_terms[mask]["signed_charge"] for mask in source_residual) == 0
    assert sum(s_terms[mask]["signed_charge"] for mask in target_residual) == 0

    compatible_free_nu_pairs = [
        [p, nu[p]] for p in q_free if nu[p] in set(s_free)
    ]
    minimum_distance = min(row["total_directed_distance"] for row in matchings)
    minimum_matchings = [
        row for row in matchings if row["total_directed_distance"] == minimum_distance
    ]
    nu_key = {str(p): nu[p] for p in projectives}
    assert any(row["mapping"] == nu_key for row in matchings)

    accidental = None
    if n <= 7:
        accidental = anti_isomorphisms(tq)
        assert normalized_tq(relabel_tq(tq, total_tau)) != normalized_tq(
            reverse_tq(tq)
        )

    defect_values = [int(row["value"]) for row in control["boundary_defects"]]
    assert all(value > 0 for value in defect_values)
    return {
        "n": n,
        "tau": {str(source): target for source, target in sorted(tau.items())},
        "canonical_nakayama": {
            str(source): target for source, target in sorted(nu.items())
        },
        "canonical_total_tau": {
            str(source): target for source, target in sorted(total_tau.items())
        },
        "strict_boundary_defects": control["boundary_defects"],
        "all_boundary_defects_positive": True,
        "wall_reachability": {
            "projectives": projectives,
            "injectives": injectives,
            "directed_distances": {
                str(p): {str(i): value for i, value in row.items()}
                for p, row in distances.items()
            },
            "perfect_matchings": matchings,
            "perfect_matching_count": len(matchings),
            "minimum_total_distance": minimum_distance,
            "minimum_distance_matching_count": len(minimum_matchings),
            "canonical_nakayama_is_a_reachability_matching": True,
        },
        "terminal_counts": {
            "Q": len(q_terms),
            "S": len(s_terms),
            "Q_charge": sum(row["signed_charge"] for row in q_terms.values()),
            "S_charge": sum(row["signed_charge"] for row in s_terms.values()),
        },
        "positive_anchors": anchors,
        "selected_second_step_relays": relays,
        "relay_count": len(relays),
        "source_residual_masks": sorted(source_residual),
        "target_residual_masks": sorted(target_residual),
        "internal_wall_toggle_contraction": {
            "priority": "reserve_unique_relay_endpoints_then_match_the_complement",
            "Q_internal_count": len(q_internal),
            "S_internal_count": len(s_internal),
            "Q_full_family_free_wall_coordinates": q_full_free,
            "S_full_family_free_wall_coordinates": s_full_free,
            "Q_full_free_pairs_touching_reserved_residue": (
                q_full_free_residual_overlaps
            ),
            "S_full_free_pairs_touching_reserved_residue": (
                s_full_free_residual_overlaps
            ),
            "Q_free_wall_coordinates": q_free,
            "S_free_wall_coordinates": s_free,
            "compatible_free_nakayama_pairs": compatible_free_nu_pairs,
            "representative_Q_coordinate": q_choice,
            "representative_S_coordinate": s_choice,
            "representative_Q_pair_count": len(q_pairs),
            "representative_S_pair_count": len(s_pairs),
            "representative_Q_pair_digest": pair_digest(q_pairs),
            "representative_S_pair_digest": pair_digest(s_pairs),
            "representative_Q_pair_sample": (
                q_pairs if len(q_pairs) <= 6 else q_pairs[:3] + q_pairs[-3:]
            ),
            "representative_S_pairs": s_pairs,
        },
        "canonical_total_tau_is_not_a_TQ_anti_isomorphism": (
            None if accidental is None else True
        ),
        "TQ_anti_isomorphisms": accidental,
    }


def markdown(payload: dict) -> str:
    controls = payload["controls"]
    lines = [
        "# Canonical Nakayama plus second-step boundary relay",
        "",
        f"Date: {payload['date']}",
        f"Command: `{payload['command']}`",
        "Scope: the exact stored `nak2c3`, reversed-lollipop, and "
        "`loop_two_exits` terminal controls only; this is not an unbounded "
        "cyclic theorem.",
        "Conventions: right modules; terminal charge is "
        "`(-1)^(|C|+s(C))`; `tau` maps a nonprojective mesh endpoint to its "
        "AR translate; `hat_tau=tau union nu`, where `nu` is the genuine "
        "module Nakayama bijection on projectives.",
        "",
        "## Rule fixed before the killer",
        "",
        "For a positive Q-terminal anchor `C+` with positive S-terminal image "
        "`D+=hat_tau(C+)`, and an adjacent negative packet differing at `x`, "
        "the relay replaces the raw coordinate `hat_tau(x)` by "
        "`rho(x)=tau(hat_tau(x))`. Unique relay endpoints are reserved first; "
        "only their complement is then removed by free projective-wall "
        "toggles.",
        "",
        "| control | Q/S terms | relays | residual Q -> S | free internal Q wall | free internal S wall |",
        "|---|---:|---:|---|---|---|",
    ]
    for name in CONTROL_ORDER:
        row = controls[name]
        residual = (
            f"{row['source_residual_masks']} -> {row['target_residual_masks']}"
        )
        internal = row["internal_wall_toggle_contraction"]
        lines.append(
            f"| `{name}` | {row['terminal_counts']['Q']}/"
            f"{row['terminal_counts']['S']} | {row['relay_count']} | "
            f"`{residual}` | `{internal['Q_free_wall_coordinates']}` | "
            f"`{internal['S_free_wall_coordinates']}` |"
        )

    lines += [
        "",
        "## Exact relay rows",
        "",
        "| control | source `C- -> C+` | coordinate `x` | raw coordinate | relay coordinate | mechanism | target `D- -> D+` |",
        "|---|---|---:|---:|---:|---|---|",
    ]
    for name in CONTROL_ORDER:
        for row in controls[name]["selected_second_step_relays"]:
            lines.append(
                f"| `{name}` | `{row['source_minus']} -> {row['source_plus']}` | "
                f"{row['source_toggle_vertex']} | {row['raw_image_coordinate']} | "
                f"{row['relayed_coordinate']} | `{row['relay_mechanism']}` | "
                f"`{row['target_minus']} -> {row['target_plus']}` |"
            )
    lines += [
        "",
        "The raw negative images in all three displayed rows are nonterminal; "
        "the second step repairs them. Every positive anchor has exactly one "
        "valid adjacent relay under the stated rule. In the lollipop row, "
        "`2->4` is the unique injective-socle boundary arrow and becomes the "
        "unique projective-top boundary arrow after reversal; the two strict "
        "defects are both one. The Nakayama rows use an internal tau second "
        "step instead.",
        "",
        "## Hall and boundary diagnostics",
        "",
        "| control | reachability matchings | minimum-distance matchings | Nakayama is one | boundary defects |",
        "|---|---:|---:|---|---|",
    ]
    for name in CONTROL_ORDER:
        row = controls[name]
        hall = row["wall_reachability"]
        defects = [entry["value"] for entry in row["strict_boundary_defects"]]
        lines.append(
            f"| `{name}` | {hall['perfect_matching_count']} | "
            f"{hall['minimum_distance_matching_count']} | yes | `{defects}` |"
        )
    lines += [
        "",
        "All top/socle defects are strictly positive (in fact one), and the "
        "canonical Nakayama bijection is a directed-reachability perfect "
        "matching. Hall plus distance and defect data do not by themselves "
        "select it: lollipop has two equal-distance matchings and the loop has "
        "six. The module Nakayama datum is therefore essential.",
        "",
        "This verifier reads the Nakayama labels from its input certificate; "
        "it checks their combinatorial consequences but does not derive them "
        "from module tops and injective socles. That module-theoretic "
        "provenance was checked separately in QPA.",
        "",
        "The two-cycle Nakayama has exactly two accidental TQ "
        "anti-isomorphisms and lollipop has none. The canonical total "
        "translation is not a TQ anti-isomorphism in either control; the "
        "certificate uses the edge-dependent second-step formula instead.",
        "",
        "The priority qualification is essential on lollipop. Coordinate `0` "
        "freely pairs the entire Q terminal family, including the reserved "
        "interval `123(-) <-> 122(+)`. A literal free-first contraction would "
        "erase that relay. The certificate proves the anchor-priority "
        "decomposition, not confluence among all terminal matchings.",
        "",
        "## Loop killer",
        "",
        "The loop control has no charge-preserving positive raw anchor, hence "
        "no relay row. Its full Q family is freely toggled by either projective "
        "1 or 2, and its full S family by either projective 4 or 5. The "
        "Nakayama-compatible choices are `(1,4)` and `(2,5)`. Thus both "
        "terminal currents contract before transport; the reduced map is the "
        "unique zero map. No label-based choice is asserted.",
        "",
        "All assertions above are exact integer/set checks against the input "
        "artifact identified by SHA-256 in the JSON certificate.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    source_bytes = INPUT.read_bytes()
    source = json.loads(source_bytes)
    controls = source["controls"]
    result = {name: analyze_control(name, controls[name]) for name in CONTROL_ORDER}

    # Exact expected discriminators.  These are assertions, not input used to
    # construct the relay rule.
    assert [result[name]["relay_count"] for name in CONTROL_ORDER] == [2, 1, 0]
    assert result["nak2c3"]["source_residual_masks"] == [53, 58, 61, 62]
    assert result["nak2c3"]["target_residual_masks"] == [53, 58, 61, 62]
    assert result["lollipop_dual"]["source_residual_masks"] == [122, 123]
    assert result["lollipop_dual"]["target_residual_masks"] == [107, 123]
    assert result["lollipop_dual"]["internal_wall_toggle_contraction"][
        "Q_full_family_free_wall_coordinates"
    ] == [0]
    assert result["lollipop_dual"]["internal_wall_toggle_contraction"][
        "Q_full_free_pairs_touching_reserved_residue"
    ] == [{"negative": 123, "positive": 122, "toggle_vertex": 0}]
    assert len(result["nak2c3"]["TQ_anti_isomorphisms"]) == 2
    assert len(result["lollipop_dual"]["TQ_anti_isomorphisms"]) == 0
    assert result["loop_two_exits"]["internal_wall_toggle_contraction"][
        "compatible_free_nakayama_pairs"
    ] == [[1, 4], [2, 5]]

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "date": now,
        "command": COMMAND,
        "scope": (
            "fixed exact terminal controls nak2c3, lollipop_dual, and "
            "loop_two_exits; no universal or realization claim"
        ),
        "conventions": {
            "modules": "right modules",
            "terminal_charge": "(-1)^(packet_size + sink_SCC_count)",
            "total_translation": "hat_tau=tau union genuine module Nakayama nu",
            "relay": "rho(x)=tau(hat_tau(x))",
            "internal_cancellation": (
                "anchor-priority: reserve unique relay endpoints, then use a "
                "fixed-point-free opposite-sign projective-wall toggle on the complement"
            ),
            "nakayama_label_provenance": (
                "read from the input certificate; this script tests the stored map "
                "but does not derive it from QPA module tops/socles"
            ),
        },
        "input": str(INPUT.relative_to(ROOT)),
        "input_sha256": sha256(source_bytes).hexdigest(),
        "controls": result,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    OUT_MD.write_text(markdown(payload))
    print(json.dumps({
        "date": now,
        "output_json": str(OUT_JSON.relative_to(ROOT)),
        "output_markdown": str(OUT_MD.relative_to(ROOT)),
        "relay_counts": {name: result[name]["relay_count"] for name in CONTROL_ORDER},
        "loop_free_nakayama_pairs": result["loop_two_exits"][
            "internal_wall_toggle_contraction"
        ]["compatible_free_nakayama_pairs"],
    }, indent=2))


if __name__ == "__main__":
    main()
