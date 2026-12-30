"""Control the raw-minus-descent formula for the corank-four B4 count.

The mathematical proof is recorded separately.  This verifier checks the
literal both-return definition, the sigma-chain wall parametrization, both
endpoint descent indicators, and the strict-wall ``ptau`` obstruction on the
fixed AR corpus plus the two hostile folded/periodic AR certificates.
"""
from __future__ import annotations

from datetime import datetime
from itertools import combinations, permutations
import json
from pathlib import Path

from subcat.op_packet import (
    TranslationQuiver,
    chain_sigma_orbits,
    descent_orbit_matrix,
)


ROOT = Path(__file__).resolve().parents[2]
FIXED_SOURCE = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
PACKET_SOURCE = ROOT / "data/op-invariance/corank4_packet_parity_counterexample.json"
PERIODIC_SOURCE = ROOT / "data/op-invariance/x3_spiral_feeder_counterexample.json"
DATA_OUT = ROOT / "data/op-invariance/b4_raw_reassembly_control.json"
RESULT_OUT = ROOT / "results/op-invariance/b4_raw_reassembly_control.md"


def both_return_chain(deleted: tuple[int, ...], tq: TranslationQuiver) -> bool:
    """Literal rigid both-returns pattern (B), without using the formula."""
    walls = [vertex for vertex in deleted if vertex in tq.projective]
    interior = [vertex for vertex in deleted if vertex not in tq.projective]
    if len(walls) != 1 or len(interior) != 3:
        return False
    wall = walls[0]
    deleted_set = set(deleted)
    internal_in = {
        vertex: tq.incoming[vertex] & deleted_set for vertex in deleted
    }
    return any(
        internal_in[first] == {wall}
        and internal_in[second] == {first}
        and internal_in[third] == {second}
        and tq.tau.get(second) == wall
        and tq.tau.get(third) == first
        for first, second, third in permutations(interior)
    )


def direct_b4(tq: TranslationQuiver) -> int:
    return sum(
        both_return_chain(deleted, tq)
        for deleted in combinations(range(tq.n), 4)
    )


def side_summary(tq: TranslationQuiver) -> dict:
    descent_matrix, raw, ptau = descent_orbit_matrix(tq)
    words = [word for word in chain_sigma_orbits(tq) if len(word) - 1 >= 4]
    word_rows = []
    for word in words:
        length = len(word) - 1
        q_descent = word[length - 4] in tq.incoming[word[length - 2]]
        # This is the dual wall's descent arrow after transposing it back
        # into the original quiver.
        s_descent = word[2] in tq.incoming[word[4]]
        assert q_descent == s_descent
        word_rows.append({
            "length": length,
            "word": word,
            "folded_word": len(set(word)) < len(word),
            "Q_descent_arrow": [word[length - 4], word[length - 2]],
            "S_descent_arrow": [word[2], word[4]],
            "descent_present": q_descent,
        })

    direct = direct_b4(tq)
    desc = sum(descent_matrix.values())
    assert raw == len(words)
    assert ptau == 0
    assert desc == sum(row["descent_present"] for row in word_rows)
    assert direct == raw - desc - ptau
    return {
        "n": tq.n,
        "eligible_chain_wall_positions": raw,
        "chain_words": word_rows,
        "descent_events": desc,
        "ptau_events": ptau,
        "formula_B4": raw - desc - ptau,
        "direct_B4": direct,
    }


def load_meshes() -> dict[str, dict]:
    fixed = json.loads(FIXED_SOURCE.read_text())["mesh_data"]
    packet = json.loads(PACKET_SOURCE.read_text())
    periodic = json.loads(PERIODIC_SOURCE.read_text())
    meshes = {f"fixed::{name}": mesh for name, mesh in fixed.items()}
    meshes[f"folded::{packet['source_case']}"] = packet["mesh_zero_based"]
    periodic_mesh = periodic["mesh_zero_based"]
    meshes["periodic::general_m4_00197"] = {
        "n": periodic_mesh["n"],
        "proj": periodic_mesh["projective"],
        "inj": periodic_mesh["injective"],
        "tau": periodic_mesh["tau"],
        "mid": periodic_mesh["middle"],
        "radp": periodic_mesh["radical_projective"],
    }
    return meshes


def render(payload: dict) -> str:
    lines = [
        "# B4 raw reassembly control",
        "",
        f"Date: `{payload['date']}`",
        "",
        "Command:",
        "",
        "```text",
        payload["command"],
        "```",
        "",
        "Conventions: basic representation-finite algebra over an algebraically "
        "closed field; right modules; loop-free, multiplicity-free AR quiver; "
        "`tau` is defined on nonprojectives.  `B4` is the literal both-returns "
        "four-set count.",
        "",
        "Every tested side satisfies",
        "",
        "```text",
        "B4 = eligible chain wall positions - raw tau-marked descent events",
        "ptau = 0, and Q/S descent indicators agree chain-orbit by chain-orbit.",
        "```",
        "",
        "| case | n | raw Q/S | descent Q/S | ptau Q/S | B4 Q/S | folds |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in payload["cases"]:
        q = row["Q"]
        s = row["S"]
        folds = sum(word["folded_word"] for word in q["chain_words"])
        lines.append(
            f"| `{row['case']}` | {q['n']} | "
            f"{q['eligible_chain_wall_positions']}/{s['eligible_chain_wall_positions']} | "
            f"{q['descent_events']}/{s['descent_events']} | "
            f"{q['ptau_events']}/{s['ptau_events']} | "
            f"{q['direct_B4']}/{s['direct_B4']} | {folds} |"
        )
    lines.extend([
        "",
        f"Total sides checked: **{payload['totals']['sides']}**; "
        f"eligible wall positions: **{payload['totals']['raw']}**; "
        f"descent events: **{payload['totals']['descent']}**; "
        f"ptau events: **{payload['totals']['ptau']}**; "
        f"folded eligible words: **{payload['totals']['folded_words']}**.",
        "",
        "The computation is a handedness/fold/endpoint control, not an input to "
        "the proof.",
    ])
    return "\n".join(lines) + "\n"


def main() -> None:
    cases = []
    totals = {"sides": 0, "raw": 0, "descent": 0, "ptau": 0, "folded_words": 0}
    for name, mesh in sorted(load_meshes().items()):
        tq = TranslationQuiver.from_mesh(mesh)
        q = side_summary(tq)
        s = side_summary(tq.dual())
        assert q["eligible_chain_wall_positions"] == s["eligible_chain_wall_positions"]
        assert q["descent_events"] == s["descent_events"]
        assert q["direct_B4"] == s["direct_B4"]
        cases.append({"case": name, "Q": q, "S": s})
        for side in (q, s):
            totals["sides"] += 1
            totals["raw"] += side["eligible_chain_wall_positions"]
            totals["descent"] += side["descent_events"]
            totals["ptau"] += side["ptau_events"]
            totals["folded_words"] += sum(
                word["folded_word"] for word in side["chain_words"]
            )

    payload = {
        "name": "b4_raw_reassembly_control",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/b4_raw_reassembly_control.py"
        ),
        "scope": (
            "16 fixed genuine AR meshes plus general_m4_00018 and "
            "general_m4_00197, on Q and reversed/S sides"
        ),
        "conventions": (
            "right modules; algebraically closed-field unvalued AR quivers; "
            "literal both-return four-sets; sigma occurrence words"
        ),
        "cases": cases,
        "totals": totals,
    }
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n")
    RESULT_OUT.write_text(render(payload))
    print(json.dumps({
        "cases": len(cases),
        "totals": totals,
        "data": str(DATA_OUT.relative_to(ROOT)),
        "result": str(RESULT_OUT.relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()
