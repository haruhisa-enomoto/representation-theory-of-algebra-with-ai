"""Certify the bounded corank-five unit-top copied-current packet.

For hereditary D4 and loop_two_exits, regenerate the exact FAC/SUB Horn
systems, evaluate every five-support, and exhaust pairs (D,E) for which a
full-good support D differs from a rank-four-maximal support E by exactly one
unit top seat.  The recorded AR meshes are used only to decorate the certified
Horn pairs by singleton translate chains and marked hooks.

This is a bounded mechanism certificate, not a proof of corank five.
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
from fractions import Fraction
from itertools import combinations
import json
import os
from pathlib import Path
import resource
from tempfile import TemporaryDirectory

from c5_basis_fiber_obstruction import closed_family, parse_horn
from ladder_deletability_law import build_side, law
from subcat.nonsb_op_test import CASES, profiles


ROOT = Path(__file__).resolve().parents[2]
MESH_SOURCE = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
DATA_OUT = ROOT / "data/op-invariance/c5_unit_top_copied_current_exhaustion.json"
RESULT_OUT = ROOT / "results/op-invariance/c5_unit_top_copied_current_exhaustion.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/c5_unit_top_copied_current_exhaustion.py"
)
CASE_MESH = {
    "D4_hereditary": "D4_star",
    "loop_two_exits": "loop_two_exits",
}
ROLES = {
    "D4_hereditary": {
        "q": 0,
        "d": 8,
        "h": 4,
        "roots": (1, 2, 3),
        "u": (9, 10, 11),
        "c": (5, 6, 7),
    },
    "loop_two_exits": {
        "q": 0,
        "d": 7,
        "h": 6,
        "roots": (1, 2, 6),
        "u": (8, 9, 10),
        "c": (4, 5, 3),
    },
}
WEIGHT = {
    (4, 1): Fraction(1),
    (3, 1): Fraction(1, 2),
    (2, 1): Fraction(1, 6),
    (2, 2): Fraction(-1, 6),
    (1, 2): Fraction(-1, 6),
}
EXPECTED_GLOBAL = {
    "D4_hereditary": {
        "endpoint": {4: Fraction(-3, 2), 5: Fraction(3, 2)},
        "raw": {1: Fraction(10), 2: Fraction(-18), 3: Fraction(6), 4: Fraction(2)},
    },
    "loop_two_exits": {
        "endpoint": {4: Fraction(1, 2), 5: Fraction(-1, 2)},
        "raw": {
            1: Fraction(11, 2),
            2: Fraction(-19, 2),
            3: Fraction(4),
            4: Fraction(0),
        },
    },
}
EXPECTED_PACKET_ENDPOINT = {4: Fraction(1, 2), 5: Fraction(-1, 2)}
EXPECTED_PACKET_RAW = {
    1: Fraction(-1, 2),
    2: Fraction(3, 2),
    3: Fraction(-3, 2),
    4: Fraction(0),
}


def fraction(value: Fraction) -> str:
    return str(value)


def vertices(mask: int, n: int) -> tuple[int, ...]:
    return tuple(vertex for vertex in range(n) if mask >> vertex & 1)


def rank_vector(values: Counter[int], ranks: range = range(1, 6)) -> dict[str, str]:
    return {str(rank): fraction(values[rank]) for rank in ranks}


def nonzero_fraction_dict(values: Counter[int]) -> dict[int, Fraction]:
    return {rank: value for rank, value in values.items() if value}


def support_record(feasible: set[int], support: int) -> dict:
    local = tuple(sorted(base for base in feasible if not base & ~support))
    maximum = 0
    for base in local:
        maximum |= base
    assert maximum in local
    current: dict[int, Fraction] = {}
    for base in local:
        degree = sum(
            1
            for vertex in vertices(support & ~base, support.bit_length())
            if base | (1 << vertex) in feasible
        )
        weight = WEIGHT.get((base.bit_count(), degree), Fraction())
        if weight:
            current[base] = weight
    return {
        "maximum": maximum,
        "current": current,
        "kappa": sum(current.values(), Fraction()),
    }


def side_records(n: int, feasible: set[int]) -> dict[int, dict]:
    return {
        sum(1 << vertex for vertex in support): support_record(
            feasible, sum(1 << vertex for vertex in support)
        )
        for support in combinations(range(n), 5)
    }


def current_rank_vector(current: dict[int, Fraction]) -> Counter[int]:
    answer: Counter[int] = Counter()
    for base, weight in current.items():
        answer[base.bit_count()] += weight
    return answer


def exact_pairs(n: int, records: dict[int, dict]) -> list[dict]:
    answer = []
    for full, full_record in sorted(records.items()):
        if full_record["maximum"] != full:
            continue
        for top in vertices(full, n):
            face = full ^ (1 << top)
            if full_record["current"].get(face) != 1:
                continue
            lower_current = dict(full_record["current"])
            del lower_current[face]
            for replacement in range(n):
                if full >> replacement & 1:
                    continue
                lower = face | (1 << replacement)
                lower_record = records[lower]
                if lower_record["maximum"] != face:
                    continue
                if lower_record["current"] != lower_current:
                    continue
                answer.append({
                    "full": full,
                    "top": top,
                    "face": face,
                    "replacement": replacement,
                    "lower": lower,
                    "full_kappa": full_record["kappa"],
                    "lower_kappa": lower_record["kappa"],
                })
    return answer


def expected_pairs(case: str, side: str) -> set[tuple[int, int, int]]:
    role = ROLES[case]
    expected = set()
    for i in range(3):
        others = tuple(index for index in range(3) if index != i)
        full_vertices = {
            role["q"],
            role["d"],
            role["c"][i],
            role["u"][others[0]],
            role["u"][others[1]],
        }
        full = sum(1 << vertex for vertex in full_vertices)
        if side == "Q":
            top = role["c"][i]
            replacements = (role["c"][others[0]], role["c"][others[1]], role["h"])
        else:
            top = role["q"]
            replacements = (*role["roots"], role["u"][i])
        for replacement in replacements:
            expected.add((full, top, replacement))
    return expected


def singleton_translate_chains(side_data: tuple[dict, dict, dict], deleted: tuple[int, ...], *, marked: bool) -> tuple[tuple[int, int, int], ...]:
    marker, incoming, tau = side_data
    selected = set(deleted)
    answer = []
    for endpoint in deleted:
        translated = tau.get(endpoint)
        if translated not in selected:
            continue
        endpoint_in = set(incoming[endpoint]) & selected
        if len(endpoint_in) != 1:
            continue
        middle = next(iter(endpoint_in))
        if middle == translated:
            continue
        if marked and marker[middle]:
            continue
        if set(incoming[middle]) & selected == {translated}:
            answer.append((translated, middle, endpoint))
    return tuple(sorted(answer))


def pair_payload(pair: dict, n: int, side_data: tuple[dict, dict, dict]) -> dict:
    lower_vertices = vertices(pair["lower"], n)
    return {
        "full_support": list(vertices(pair["full"], n)),
        "top_vertex": pair["top"],
        "rank_four_face": list(vertices(pair["face"], n)),
        "replacement_vertex": pair["replacement"],
        "lower_support": list(lower_vertices),
        "full_kappa": fraction(pair["full_kappa"]),
        "lower_kappa": fraction(pair["lower_kappa"]),
        "singleton_translate_chains": [
            list(hook)
            for hook in singleton_translate_chains(side_data, lower_vertices, marked=False)
        ],
        "marked_hooks": [
            list(hook)
            for hook in singleton_translate_chains(side_data, lower_vertices, marked=True)
        ],
    }


def dump_horn_feasible(case: str) -> tuple[int, dict[str, set[int]], dict[str, int], list[int]]:
    with TemporaryDirectory(prefix=f"c5-unit-top-{case}-") as tmp:
        prefix = Path(tmp) / case
        old_prefix = os.environ.get("OP_PROFILE_DUMP_PREFIX")
        os.environ["OP_PROFILE_DUMP_PREFIX"] = str(prefix)
        try:
            q_profile, s_profile, error = profiles(CASES[case], want_sub=True)
        finally:
            if old_prefix is None:
                os.environ.pop("OP_PROFILE_DUMP_PREFIX", None)
            else:
                os.environ["OP_PROFILE_DUMP_PREFIX"] = old_prefix
        assert error is None, error
        assert q_profile == s_profile

        feasible = {}
        rule_counts = {}
        n = None
        for label, side in (("FAC", "Q"), ("SUB", "S")):
            horn = next(Path(tmp).glob(f"{case}_{label}_n*.horn"))
            side_n, rules, certificate = parse_horn(horn)
            if n is None:
                n = side_n
            assert n == side_n
            full = (1 << n) - 1
            feasible[side] = {full ^ kept for kept in closed_family(n, rules)}
            rule_counts[side] = len(certificate)
    assert n is not None
    return n, feasible, rule_counts, q_profile


def case_analysis(case: str, mesh: dict) -> dict:
    n, feasible, rule_counts, profile = dump_horn_feasible(case)
    assert n == mesh["n"]
    side_mesh = {side: build_side(mesh, side) for side in ("Q", "S")}

    agreement = {}
    for side in ("Q", "S"):
        marker, incoming, tau = side_mesh[side]
        matches = 0
        for deleted in range(1 << n):
            verdict = law(marker, incoming, tau, vertices(deleted, n))
            assert verdict == (deleted in feasible[side])
            matches += 1
        agreement[side] = matches

    records = {side: side_records(n, feasible[side]) for side in ("Q", "S")}
    pairs = {side: exact_pairs(n, records[side]) for side in ("Q", "S")}
    for side, expected_count in (("Q", 9), ("S", 12)):
        actual = {(row["full"], row["top"], row["replacement"]) for row in pairs[side]}
        assert actual == expected_pairs(case, side)
        assert len(actual) == expected_count
        expected_full = Fraction(5, 3) if side == "Q" else Fraction(11, 6)
        expected_lower = Fraction(2, 3) if side == "Q" else Fraction(5, 6)
        assert all(row["full_kappa"] == expected_full for row in pairs[side])
        assert all(row["lower_kappa"] == expected_lower for row in pairs[side])

    pair_rows = {
        side: [pair_payload(pair, n, side_mesh[side]) for pair in pairs[side]]
        for side in ("Q", "S")
    }
    raw_chain_counts = {
        side: sum(len(row["singleton_translate_chains"]) for row in pair_rows[side])
        for side in ("Q", "S")
    }
    marked_hook_counts = {
        side: sum(len(row["marked_hooks"]) for row in pair_rows[side])
        for side in ("Q", "S")
    }
    expected_raw_chains = (
        {"Q": 0, "S": 3}
        if case == "D4_hereditary"
        else {"Q": 2, "S": 6}
    )
    assert raw_chain_counts == expected_raw_chains
    assert marked_hook_counts == {"Q": 0, "S": 3}

    endpoint = {"Q": Counter(), "S": Counter()}
    raw = {"Q": Counter(), "S": Counter()}
    for side in ("Q", "S"):
        for record in records[side].values():
            endpoint[side][record["maximum"].bit_count()] += record["kappa"]
            raw[side].update(current_rank_vector(record["current"]))
    endpoint_delta = Counter({
        rank: endpoint["Q"][rank] - endpoint["S"][rank]
        for rank in range(n + 1)
    })
    raw_delta = Counter({
        rank: raw["Q"][rank] - raw["S"][rank]
        for rank in range(n + 1)
    })
    assert nonzero_fraction_dict(endpoint_delta) == EXPECTED_GLOBAL[case]["endpoint"]
    assert {rank: raw_delta[rank] for rank in range(1, 5)} == EXPECTED_GLOBAL[case]["raw"]
    assert all(raw_delta[rank] == 0 for rank in range(5, n + 1))

    packet_endpoint: Counter[int] = Counter()
    packet_raw: Counter[int] = Counter()
    representative_currents = []
    role = ROLES[case]
    for i in range(3):
        others = tuple(index for index in range(3) if index != i)
        full = sum(
            1 << vertex
            for vertex in (
                role["q"], role["d"], role["c"][i],
                role["u"][others[0]], role["u"][others[1]],
            )
        )
        q_record, s_record = records["Q"][full], records["S"][full]
        full_defect = q_record["kappa"] - s_record["kappa"]
        assert full_defect == Fraction(-1, 6)

        q_lower_pair = next(row for row in pairs["Q"] if row["full"] == full)
        s_lower_pair = next(row for row in pairs["S"] if row["full"] == full)
        q_lower = records["Q"][q_lower_pair["lower"]]
        s_lower = records["S"][s_lower_pair["lower"]]
        lower_defect = q_lower["kappa"] - s_lower["kappa"]
        assert lower_defect == Fraction(-1, 6)
        packet_endpoint[4] -= lower_defect
        packet_endpoint[5] += full_defect

        full_raw = current_rank_vector(q_record["current"])
        full_raw.subtract(current_rank_vector(s_record["current"]))
        lower_raw = current_rank_vector(q_lower["current"])
        lower_raw.subtract(current_rank_vector(s_lower["current"]))
        assert full_raw == lower_raw
        packet_raw.update(full_raw)

        representative_currents.append({
            "arm": i + 1,
            "full_support": list(vertices(full, n)),
            "Q_current": [
                {"base": list(vertices(base, n)), "weight": fraction(weight)}
                for base, weight in sorted(q_record["current"].items())
            ],
            "S_current": [
                {"base": list(vertices(base, n)), "weight": fraction(weight)}
                for base, weight in sorted(s_record["current"].items())
            ],
            "full_defect_Q_minus_S": fraction(full_defect),
            "lower_defect_Q_minus_S": fraction(lower_defect),
        })

    assert {rank: packet_endpoint[rank] for rank in (4, 5)} == EXPECTED_PACKET_ENDPOINT
    assert {rank: packet_raw[rank] for rank in range(1, 5)} == EXPECTED_PACKET_RAW

    return {
        "case": case,
        "mesh_tag": CASE_MESH[case],
        "n": n,
        "profile": profile,
        "horn_rule_counts": rule_counts,
        "horn_mesh_agreement_masks": agreement,
        "pair_counts": {side: len(pairs[side]) for side in ("Q", "S")},
        "singleton_translate_chain_counts": raw_chain_counts,
        "marked_hook_counts": marked_hook_counts,
        "global_endpoint_rank_delta_Q_minus_S": rank_vector(endpoint_delta),
        "global_raw_rank_delta_Q_minus_S": rank_vector(raw_delta),
        "packet_endpoint_transfer_rank_delta_Q_minus_S": rank_vector(packet_endpoint),
        "packet_raw_rank_delta_Q_minus_S": rank_vector(packet_raw),
        "representative_full_currents": representative_currents,
        "pairs": pair_rows,
    }


def render(payload: dict) -> str:
    lines = [
        "# Unit-top copied-current exhaustion at corank five",
        "",
        f"Date: `{payload['date']}`",
        "",
        "Command:",
        "",
        "```text",
        payload["command"],
        "```",
        "",
        "Conventions: right modules over `GF(2)`; FAC uses joint direct-sum "
        "traces and SUB uses joint kernels. Both exact Horn systems are "
        "regenerated for each control. The fixed genuine AR mesh is used only "
        "to decorate Horn-certified pairs, after all deleted masks are checked "
        "for Horn/positive-part-ladder agreement. A marked hook requires its "
        "middle vertex to be nonprojective.",
        "",
        "A unit-top copied-current pair has a full-good five-support `D`, a "
        "rank-four face `G` carrying `+[G]`, and a second five-support "
        "`E=G+x` with maximum `G` and literal current `K(E)=K(D)-[G]`.",
        "",
        "| control | pairs Q/S | singleton translate chains Q/S | marked hooks Q/S | endpoint rank delta | raw rank delta |",
        "|---|---:|---:|---:|---|---|",
    ]
    for row in payload["cases"]:
        lines.append(
            f"| `{row['case']}` | {row['pair_counts']['Q']}/{row['pair_counts']['S']} | "
            f"{row['singleton_translate_chain_counts']['Q']}/{row['singleton_translate_chain_counts']['S']} | "
            f"{row['marked_hook_counts']['Q']}/{row['marked_hook_counts']['S']} | "
            f"`{row['global_endpoint_rank_delta_Q_minus_S']}` | "
            f"`{row['global_raw_rank_delta_Q_minus_S']}` |"
        )
    lines.extend([
        "",
        "In both controls the exhaustive pair list consists of exactly nine Q "
        "pairs and twelve S pairs, all over the same three arm-cofactor full "
        "supports. There are no further pairs satisfying the definition.",
        "",
        "The three-support packet has endpoint transfer",
        "",
        "```text",
        "rank 4: +1/2,   rank 5: -1/2,",
        "```",
        "",
        "and unchanged full/lower raw vector",
        "",
        "```text",
        "rank 1: -1/2, rank 2: +3/2, rank 3: -3/2, rank 4: 0.",
        "```",
        "",
        "This matches the loop endpoint vector as a candidate local transfer, "
        "but the script does not construct a once-only claimant differential.",
        "",
        "## Hook-count correction",
        "",
        "The earlier `2/6` loop count is correct only for raw singleton "
        "translate chains. Its five additional folded chains have projective "
        "middles, so they are not marked hooks. The corrected marked-hook "
        "counts are `Q=0,S=3` in both controls. This correction changes no "
        "Horn family, current, pair count, or rank vector.",
        "",
        "## Reproducibility",
        "",
        f"- Horn/mesh source: `{payload['mesh_source']}`",
        f"- Peak recorded RSS: `{payload['peak_rss_kib']} KiB`",
        "- Scope: every five-support and every candidate replacement in "
        "`D4_hereditary` and `loop_two_exits`; all deleted masks checked "
        "between Horn closure and the positive-part ladder.",
    ])
    return "\n".join(lines) + "\n"


def main() -> None:
    source = json.loads(MESH_SOURCE.read_text(encoding="utf-8"))
    cases = [
        case_analysis(case, source["mesh_data"][mesh_tag])
        for case, mesh_tag in CASE_MESH.items()
    ]
    self_rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    child_rss = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    payload = {
        "name": "c5_unit_top_copied_current_exhaustion",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "conventions": (
            "right modules over GF(2); exact FAC/SUB Horn closure; fixed genuine "
            "AR mesh for singleton-chain and marked-hook decoration; marked "
            "hook middle nonprojective"
        ),
        "mesh_source": str(MESH_SOURCE.relative_to(ROOT)),
        "peak_rss_kib": max(self_rss, child_rss),
        "cases": cases,
        "verdict": (
            "Exactly 9 Q and 12 S unit-top copied-current pairs occur in each "
            "control. The packet rank vectors are certified. The prior folded "
            "loop counts 2/6 describe raw singleton translate chains, while "
            "the corrected marked-hook counts are 0/3."
        ),
    }
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_OUT.write_text(render(payload), encoding="utf-8")
    print("Conventions:", payload["conventions"])
    print("Command:", payload["command"])
    print(json.dumps({
        "cases": {
            row["case"]: {
                "pairs": row["pair_counts"],
                "singleton_translate_chains": row["singleton_translate_chain_counts"],
                "marked_hooks": row["marked_hook_counts"],
                "packet_endpoint": row["packet_endpoint_transfer_rank_delta_Q_minus_S"],
                "packet_raw": row["packet_raw_rank_delta_Q_minus_S"],
            }
            for row in cases
        },
        "peak_rss_kib": payload["peak_rss_kib"],
    }, indent=2))


if __name__ == "__main__":
    main()
