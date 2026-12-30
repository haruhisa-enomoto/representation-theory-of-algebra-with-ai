"""Refute pure translation-quiver q5 self-exit balance.

The six-vertex witness is an unvalued finite translation quiver with a
length-five chain sigma-orbit O.  Its parity rails are disjoint, but a
foreign arrow removes the natural Q-side diagonal q5 exit while the dual
exit survives.  Thus M5_Q(O,O)=0 and M5_S(O,O)=1.

The script also checks the proposed rail formula on all length-at-least-five
chain orbits in the 16 fixed AR meshes and in the genuine packet
counterexample mesh.
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
import json
from pathlib import Path

from subcat.op_packet import (
    TranslationQuiver,
    chain_sigma_orbits,
    e1_terms,
    sigma_arrow_orbits,
)


ROOT = Path(__file__).resolve().parents[2]
FIXED_SOURCE = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
PACKET_SOURCE = ROOT / "data/op-invariance/corank4_packet_parity_counterexample.json"
GENUINE_TQ_SOURCE = ROOT / "data/op-invariance/genuine_tq_orbit_class_hunt.json"
DATA_OUT = ROOT / "data/op-invariance/q5_self_exit_tq_counterexample.json"
RESULT_OUT = ROOT / "results/op-invariance/q5_self_exit_tq_counterexample.md"


NAMES = tuple(f"y{i}" for i in range(6))
TAU = {0: 2, 1: 3, 2: 4, 3: 5}
CHAIN_ARROWS = ((1, 0), (2, 1), (3, 2), (4, 3), (5, 4))
FOREIGN_ARROWS = ((1, 3), (5, 1), (3, 5))
ARROWS = CHAIN_ARROWS + FOREIGN_ARROWS


def make_tq(n: int, tau: dict[int, int], arrows) -> TranslationQuiver:
    incoming = {vertex: set() for vertex in range(n)}
    for source, target in arrows:
        incoming[target].add(source)
    return TranslationQuiver(
        n=n,
        incoming=incoming,
        projective=set(range(n)) - set(tau),
        injective=set(range(n)) - set(tau.values()),
        tau=dict(tau),
    )


def translation_axiom_mismatches(tq: TranslationQuiver) -> list[dict]:
    mismatches = []
    for target, translated in tq.tau.items():
        for middle in range(tq.n):
            left = int(middle in tq.incoming[target])
            right = int(middle in tq.outgoing[translated])
            if left != right:
                mismatches.append({
                    "target": target,
                    "middle": middle,
                    "incoming": left,
                    "rotated_outgoing": right,
                })
    return mismatches


def rail_prediction(word: list[int]) -> dict:
    """Evaluate the proposed parity-rail formula from the bare word."""
    length = len(word) - 1
    if length < 5:
        raise ValueError("q5 theorem only concerns L>=5")
    even = word[0::2]
    odd = word[1::2]
    if length % 2 == 0:
        m = length // 2
        if set(even) & set(odd):
            return {
                "classification": "even_length_rails_merge",
                "prediction": None,
                "raw_candidates": None,
                "m": m,
                "even_rail": even,
                "odd_rail": odd,
            }
        if len(set(even)) == len(even):
            return {
                "classification": "even_length_even_rail_path",
                "prediction": 1,
                "raw_candidates": 1,
                "m": m,
                "even_rail": even,
                "odd_rail": odd,
            }
        periods = [
            period
            for period in range(1, len(even))
            if all(even[index] == even[index % period]
                   for index in range(len(even)))
        ]
        if not periods:
            raise AssertionError(("repeated even rail is not periodic", word))
        period = min(periods)
        prediction = 0 if period == 1 else 1 + (m - 2) // period
        return {
            "classification": "even_length_even_rail_cycle",
            "prediction": prediction,
            "raw_candidates": prediction,
            "m": m,
            "period": period,
            "even_rail": even,
            "odd_rail": odd,
        }

    m = (length - 1) // 2
    overlaps = {
        odd_index - even_index
        for even_index, even_vertex in enumerate(even)
        for odd_index, odd_vertex in enumerate(odd)
        if even_vertex == odd_vertex
    }
    if not overlaps:
        return {
            "classification": "odd_length_disjoint_rails",
            "prediction": 1,
            "raw_candidates": 1,
            "m": m,
            "even_rail": even,
            "odd_rail": odd,
        }
    if len(overlaps) != 1:
        raise AssertionError(("inconsistent merged-rail offsets", word, overlaps))
    c = next(iter(overlaps))
    if c < 1:
        raise AssertionError(("nonpositive merged-rail offset", word, c))
    if c == 1:
        prediction = int(m >= 3)
    elif 2 <= c <= m - 2:
        prediction = 2
    else:
        prediction = 1
    return {
        "classification": "odd_length_merged_rails",
        "prediction": prediction,
        "raw_candidates": 1 + int(c <= m - 2),
        "m": m,
        "offset": c,
        "even_rail": even,
        "odd_rail": odd,
    }


def q5_counts(tq: TranslationQuiver, word: list[int]) -> tuple[int, int, int]:
    orbit_ids, _ = sigma_arrow_orbits(tq)
    orbit = orbit_ids[word[1], word[0]]
    q_terms = e1_terms(tq)
    s_terms = e1_terms(tq.dual(), original=tq, side="S")
    q_count = sum(
        term.kind == "q5"
        and term.hook_orbit == orbit
        and term.satellite_orbit == orbit
        for term in q_terms
    )
    s_count = sum(
        term.kind == "q5"
        and term.hook_orbit == orbit
        and term.satellite_orbit == orbit
        for term in s_terms
    )
    return orbit, q_count, s_count


def feed_analysis(tq: TranslationQuiver, word: list[int], side: str) -> dict:
    """List every diagonal candidate and every exact fed-set exclusion."""
    side_tq = tq if side == "Q" else tq.dual()
    side_word = word if side == "Q" else list(reversed(word))
    length = len(side_word) - 1
    orbit_ids, _ = sigma_arrow_orbits(side_tq)
    orbit = orbit_ids[side_word[1], side_word[0]]
    translated = side_word[length - 1]
    middle = side_word[length - 2]
    endpoint = side_word[length - 3]
    wall_reasons = []
    if middle in side_tq.projective:
        wall_reasons.append("middle_projective")
    if middle == translated:
        wall_reasons.append("middle_equals_translated")
    if endpoint in side_tq.incoming[middle]:
        wall_reasons.append("wall_backarrow_endpoint_to_middle")

    candidates = []
    possible_targets = side_tq.outgoing[middle] | side_tq.outgoing[endpoint]
    for satellite in sorted(possible_targets):
        outgoing_edges = [
            (source, satellite)
            for source in (middle, endpoint)
            if satellite in side_tq.outgoing[source]
        ]
        diagonal_edges = [edge for edge in outgoing_edges if orbit_ids[edge] == orbit]
        if not diagonal_edges:
            continue
        reasons = []
        if satellite in side_tq.projective:
            reasons.append("satellite_projective")
        if satellite in side_tq.incoming[middle]:
            reasons.append("satellite_incoming_to_middle")
        if satellite in side_tq.incoming[endpoint]:
            reasons.append("satellite_incoming_to_endpoint")
        if satellite == endpoint:
            reasons.append("satellite_is_endpoint")
        if len(outgoing_edges) != 1:
            reasons.append("nonunique_satellite_edge")
        survives = not wall_reasons and not reasons
        converted = (
            [list(edge) for edge in diagonal_edges]
            if side == "Q"
            else [[target, source] for source, target in diagonal_edges]
        )
        candidates.append({
            "satellite": satellite,
            "diagonal_edges_in_original_orientation": converted,
            "exclusion_reasons": reasons,
            "survives": survives,
        })
    return {
        "side": side,
        "side_word": side_word,
        "wall": {
            "translated": translated,
            "middle": middle,
            "endpoint": endpoint,
            "wall_exclusion_reasons": wall_reasons,
        },
        "candidates": candidates,
        "surviving_count": sum(row["survives"] for row in candidates),
    }


def control_rows(meshes: dict, source_label: str) -> list[dict]:
    rows = []
    for name, mesh in sorted(meshes.items()):
        tq = TranslationQuiver.from_mesh(mesh)
        for word in chain_sigma_orbits(tq):
            if len(word) - 1 < 5:
                continue
            prediction = rail_prediction(word)
            orbit, q_count, s_count = q5_counts(tq, word)
            if prediction["prediction"] is None:
                raise AssertionError(("even rails merged in control", name, word))
            if not q_count == s_count == prediction["prediction"]:
                raise AssertionError((name, word, prediction, q_count, s_count))
            length = len(word) - 1
            q_base_suppressed = word[length - 4] in tq.incoming[word[length - 2]]
            s_base_suppressed = word[2] in tq.incoming[word[4]]
            raw = prediction["raw_candidates"]
            if q_count != raw - q_base_suppressed:
                raise AssertionError((name, "Q activity decomposition", word))
            if s_count != raw - s_base_suppressed:
                raise AssertionError((name, "S activity decomposition", word))
            rows.append({
                "source": source_label,
                "case": name,
                "orbit": orbit,
                "length": len(word) - 1,
                "word": word,
                "classification": prediction["classification"],
                "period": prediction.get("period"),
                "offset": prediction.get("offset"),
                "predicted": prediction["prediction"],
                "raw_candidates": raw,
                "Q_base_suppressed_by_ascent": q_base_suppressed,
                "S_base_suppressed_by_ascent": s_base_suppressed,
                "M5_Q": q_count,
                "M5_S": s_count,
            })
    return rows


def mesh_matrix(tq: TranslationQuiver) -> tuple[list[int], list[list[int]]]:
    order = sorted(tq.tau)
    rows = []
    for target in order:
        row = [0] * tq.n
        row[target] += 1
        row[tq.tau[target]] += 1
        for middle in tq.incoming[target]:
            row[middle] -= 1
        rows.append(row)
    return order, rows


def main() -> None:
    tq = make_tq(len(NAMES), TAU, ARROWS)
    assert not translation_axiom_mismatches(tq)
    assert len(set(ARROWS)) == len(ARROWS)
    assert all(source != target for source, target in ARROWS)
    words = sorted(chain_sigma_orbits(tq), key=lambda word: (len(word), word))
    target_word = list(range(6))
    assert target_word in words
    prediction = rail_prediction(target_word)
    assert prediction["classification"] == "odd_length_disjoint_rails"
    assert prediction["prediction"] == 1
    assert prediction["raw_candidates"] == 1
    orbit, q_count, s_count = q5_counts(tq, target_word)
    assert (q_count, s_count) == (0, 1)
    q_feed = feed_analysis(tq, target_word, "Q")
    s_feed = feed_analysis(tq, target_word, "S")
    assert q_feed["surviving_count"] == q_count
    assert s_feed["surviving_count"] == s_count
    assert q_feed["candidates"] == [
        {
            "satellite": 1,
            "diagonal_edges_in_original_orientation": [[2, 1]],
            "exclusion_reasons": ["satellite_incoming_to_middle"],
            "survives": False,
        },
        {
            "satellite": 2,
            "diagonal_edges_in_original_orientation": [[3, 2]],
            "exclusion_reasons": ["satellite_is_endpoint"],
            "survives": False,
        },
    ]

    order, matrix = mesh_matrix(tq)
    coefficients = [0, 1, 1, 1]
    functional = [
        sum(coefficients[row] * matrix[row][column] for row in range(len(order)))
        for column in range(tq.n)
    ]
    assert functional == [0, 0, 0, 1, 0, 0]

    fixed_document = json.loads(FIXED_SOURCE.read_text())
    fixed_rows = control_rows(fixed_document["mesh_data"], "fixed_AR_battery")
    packet_document = json.loads(PACKET_SOURCE.read_text())
    packet_rows = control_rows(
        {packet_document["source_case"]: packet_document["mesh_zero_based"]},
        "packet_counterexample_AR_mesh",
    )
    assert len(fixed_rows) == 23
    assert len(packet_rows) == 2

    genuine_search = json.loads(GENUINE_TQ_SOURCE.read_text())
    payload = {
        "name": "q5_self_exit_tq_counterexample",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/q5_self_exit_tq_counterexample.py"
        ),
        "scope": (
            "finite unvalued translation quivers; tau is an injective partial "
            "map; no loops or multiple arrows; M5 is exactly lib/python/subcat/op_packet.py"
        ),
        "theorem_under_test": (
            "For every L>=5 chain sigma-orbit, parity rails determine a common "
            "diagonal q5 count M5_Q(O,O)=M5_S(O,O) by the stated path/cycle/merge formulas."
        ),
        "verdict": "REFUTED in pure finite translation-quiver scope",
        "counterexample": {
            "vertices": [{"id": i, "name": name} for i, name in enumerate(NAMES)],
            "tau": {str(source): target for source, target in TAU.items()},
            "projective": sorted(tq.projective),
            "injective": sorted(tq.injective),
            "chain_arrows": [list(edge) for edge in CHAIN_ARROWS],
            "foreign_arrows": [list(edge) for edge in FOREIGN_ARROWS],
            "all_arrows": [list(edge) for edge in ARROWS],
            "translation_axiom_mismatches": translation_axiom_mismatches(tq),
            "sigma_chain_words": words,
            "target_orbit": orbit,
            "target_word": target_word,
            "rail_prediction": prediction,
            "Q_base_suppressed_by_ascent": True,
            "S_base_suppressed_by_ascent": False,
            "M5_Q": q_count,
            "M5_S": s_count,
            "Q_feed_analysis": q_feed,
            "S_feed_analysis": s_feed,
            "oriented_triangle_causing_exclusion": [[3, 2], [2, 1], [1, 3]],
            "mesh_matrix_vertex_order": list(NAMES),
            "mesh_matrix_row_targets": order,
            "mesh_matrix": matrix,
            "positive_length_obstruction": {
                "row_combination": coefficients,
                "resulting_functional": functional,
                "consequence": "Every mesh-additive vector has length(y3)=0.",
            },
        },
        "controls": {
            "fixed_AR_rows": fixed_rows,
            "packet_counterexample_rows": packet_rows,
            "total_chain_orbits_checked": len(fixed_rows) + len(packet_rows),
            "all_match_rail_formula": True,
        },
        "corrected_genuine_TQ_search_boundary": {
            "source": str(GENUINE_TQ_SOURCE.relative_to(ROOT)),
            "recorded_verdict": genuine_search["verdict"],
            "why_it_does_not_cover_the_witness": (
                "That equality-orbit search deliberately retains only forward "
                "orbits in a topological ordering, hence only acyclic TQs. The "
                "new witness contains the oriented triangle y3->y2->y1->y3."
            ),
        },
        "status_beyond_refutation": (
            "The witness has a one-line positive-length obstruction, so it is "
            "not an AR-quiver counterexample. The 25 genuine AR controls pass, "
            "but they do not prove AR-scope self-exit balance."
        ),
    }
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n")

    RESULT_OUT.write_text(f"""# q5 self-exit balance fails for finite translation quivers

Date: {payload['date']}

Command:

```bash
{payload['command']}
```

The six-vertex quiver has

```text
tau(y0)=y2, tau(y1)=y3, tau(y2)=y4, tau(y3)=y5,
O: y1->y0, y2->y1, y3->y2, y4->y3, y5->y4,
foreign orbit: y1->y3, y5->y1, y3->y5.
```

It has no loops or multiple arrows and satisfies
`mult(z->x)=mult(tau(x)->z)` at every nonprojective `x`.
The chain `O` has word `[y0,y1,y2,y3,y4,y5]`, so `L=5` and its
parity rails are disjoint.  The proposed rail formula predicts one exit.

At the Q wall `(y4,y3,y2)`, the natural diagonal satellite edge is
`y2->y1`, but the foreign arrow `y1->y3` places `y1` in the excluded
incoming set of the middle vertex.  Thus `M5_Q(O,O)=0`.  At the reversed
wall the natural edge survives, so `M5_S(O,O)=1`.

The three mesh rows at targets `y1,y2,y3` sum to the coordinate functional
`ell(y3)`.  Hence every mesh-additive vector has `ell(y3)=0`; this valid
translation quiver is not AR-realizable with positive composition lengths.

The same verifier checks all {len(fixed_rows)} eligible chain orbits in the
16 fixed AR meshes and both eligible orbits in the packet-counterexample AR
mesh.  All {len(fixed_rows) + len(packet_rows)} match the proposed rail
formula.  This is a control, not a proof in AR scope.

The corrected genuine-TQ orbit-class hunt is acyclic by construction, while
this witness uses the oriented triangle `y3->y2->y1->y3`; its existing
aggregate data therefore do not test this obstruction.

**Verdict:** the parity-rail theorem is refuted in the stated pure finite
translation-quiver scope.  AR-scope self-exit equality remains open.
""")

    print("translation axiom: PASS")
    print("rail prediction:", prediction["prediction"])
    print("M5_Q, M5_S:", q_count, s_count)
    print("positive-length obstruction: ell(y3)=0")
    print("fixed/packet AR controls:", len(fixed_rows), "+", len(packet_rows), "PASS")
    print("wrote", DATA_OUT.relative_to(ROOT))
    print("wrote", RESULT_OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
