"""Certify the maximal-core obstruction to functorial interval transport.

For a common coordinate core K, the rank-forgetting package identifies two
truncated image-closed predecessor intervals.  An equivalence which transports
whole additive subcategories in both directions would induce an isomorphism
of these intervals as inclusion posets, hence preserve their Hasse-cover
counts.

At the maximal core Omega the relative exact structure is split and the
one-tilting module is the regular module, so its HRS/Morita bridge is already
the identity bridge.  This script extracts the exact crossing and
loop-with-two-exits predecessor intervals and computes their Hasse diagrams.
The loop maximal intervals have equal cardinality and rank profile but
different cover counts, giving a fixed categorical obstruction to any such
functorial interval bijection.

Run from the repository root with

    uv run python experiments/op-invariance/common_core_tilting_interval_obstruction.py
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/op-invariance/full_hull_rank_forgetting_divergence.json"
SOURCE_ACTIVE = ROOT / "data/op-invariance/active_defect_corner_exchange_probe.json"
OUT_JSON = ROOT / "data/op-invariance/common_core_tilting_interval_obstruction.json"
OUT_MD = ROOT / "results/op-invariance/common_core_tilting_interval_obstruction.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/common_core_tilting_interval_obstruction.py"
)
CONTROL_ORDER = ("crossing", "loop_two_exits")
CONVENTIONS = (
    "right B-modules; zero-based module masks; interval order is inclusion of "
    "full additive matrix-image-closed subcategories; coordinate rank omits "
    "the fixed injective/projective wall"
)


def subset(left: int, right: int) -> bool:
    return left & ~right == 0


def hasse_covers(states: list[int]) -> list[list[int]]:
    state_set = set(states)
    covers = []
    for lower in states:
        for upper in states:
            if lower == upper or not subset(lower, upper):
                continue
            if any(
                middle not in (lower, upper)
                and subset(lower, middle)
                and subset(middle, upper)
                for middle in state_set
            ):
                continue
            covers.append([lower, upper])
    return sorted(covers)


def rank_profile(states: list[int]) -> dict[str, int]:
    return {
        str(rank): count
        for rank, count in sorted(Counter(state.bit_count() for state in states).items())
    }


def degree_profile(states: list[int], covers: list[list[int]]) -> dict[str, dict[str, int]]:
    incoming = Counter(upper for _, upper in covers)
    outgoing = Counter(lower for lower, _ in covers)
    by_rank: dict[str, Counter[tuple[int, int]]] = {}
    for state in states:
        rank = str(state.bit_count())
        by_rank.setdefault(rank, Counter())[(incoming[state], outgoing[state])] += 1
    return {
        rank: {
            f"{indegree},{outdegree}": count
            for (indegree, outdegree), count in sorted(profile.items())
        }
        for rank, profile in sorted(by_rank.items(), key=lambda item: int(item[0]))
    }


def maximal_common_core(rows: list[dict]) -> int:
    maxima = [
        row["common_core"]
        for row in rows
        if not any(
            row["common_core"] != other["common_core"]
            and subset(row["common_core"], other["common_core"])
            for other in rows
        )
    ]
    if len(maxima) != 1:
        raise AssertionError(("nonunique maximal common core", maxima))
    return maxima[0]


def analyze_control(analysis: dict) -> dict:
    rows = analysis["common_core_rows"]
    q_fixed = sorted({state for row in rows for state in row["Q_states"]})
    s_fixed = sorted({state for row in rows for state in row["S_states"]})
    maximal = maximal_common_core(rows)
    core_rows = []
    for source_row in rows:
        core = source_row["common_core"]
        q_states = sorted(state for state in q_fixed if subset(state, core))
        s_states = sorted(state for state in s_fixed if subset(state, core))
        q_covers = hasse_covers(q_states)
        s_covers = hasse_covers(s_states)
        if len(q_states) != source_row["cumulative_Q_below_core"]:
            raise AssertionError((analysis["case"], core, "Q cumulative count"))
        if len(s_states) != source_row["cumulative_S_below_core"]:
            raise AssertionError((analysis["case"], core, "S cumulative count"))
        core_rows.append(
            {
                "common_core": core,
                "core_rank": core.bit_count(),
                "is_maximal_core": core == maximal,
                "Q_states": q_states,
                "S_states": s_states,
                "Q_count": len(q_states),
                "S_count": len(s_states),
                "Q_rank_profile": rank_profile(q_states),
                "S_rank_profile": rank_profile(s_states),
                "Q_hasse_covers": q_covers,
                "S_hasse_covers": s_covers,
                "Q_hasse_cover_count": len(q_covers),
                "S_hasse_cover_count": len(s_covers),
                "Q_degree_profile_by_rank": degree_profile(q_states, q_covers),
                "S_degree_profile_by_rank": degree_profile(s_states, s_covers),
                "cover_count_equal": len(q_covers) == len(s_covers),
                "inclusion_poset_isomorphism_obstructed_by_cover_count": (
                    len(q_covers) != len(s_covers)
                ),
            }
        )
    return {
        "case": analysis["case"],
        "maximal_common_core": maximal,
        "Q_fixed_count": len(q_fixed),
        "S_fixed_count": len(s_fixed),
        "core_rows": core_rows,
    }


def markdown(payload: dict) -> str:
    controls = {row["case"]: row for row in payload["controls"]}
    crossing = controls["crossing"]
    loop = controls["loop_two_exits"]
    crossing_max = next(row for row in crossing["core_rows"] if row["is_maximal_core"])
    loop_max = next(row for row in loop["core_rows"] if row["is_maximal_core"])
    table_rows = []
    for name in CONTROL_ORDER:
        control = controls[name]
        for row in control["core_rows"]:
            table_rows.append(
                f"| `{name}` | {row['common_core']} | "
                f"{'yes' if row['is_maximal_core'] else 'no'} | "
                f"{row['Q_count']}/{row['S_count']} | "
                f"{row['Q_hasse_cover_count']}/{row['S_hasse_cover_count']} | "
                f"{'yes' if row['cover_count_equal'] else '**no**'} |"
            )
    return "\n".join(
        [
            "# Common-core tilting interval obstruction",
            "",
            f"Date: {payload['date']}",
            f"Command: `{payload['command']}`",
            f"Conventions: {payload['conventions']}.",
            "Scope: exact GF(2) `crossing` and `loop_two_exits` controls read from "
            "the cited rank-forgetting certificate; this is not a census.",
            "",
            "## Categorical obstruction",
            "",
            "At the maximal core `K=Omega`, both relative walls are the whole "
            "additive module category:",
            "",
            "```text",
            "I_Omega=P_Omega=add(ind B).",
            "```",
            "",
            "Hence the relative exact structure is split and "
            "`T_Omega=Hom_B(G,G)` is the regular module for the Auslander "
            "endomorphism algebra, up to the fixed left/right convention. "
            "The associated one-tilting/HRS equivalence is therefore a "
            "Morita identity; it supplies no exchange of the two different "
            "lower image-closed filters.",
            "",
            "More generally, if an additive equivalence and its quasi-inverse "
            "transport every object-generated subcategory in the two "
            "truncated intervals, then the induced assignments preserve and "
            "reflect inclusion. They give an isomorphism of the two interval "
            "posets, which must preserve Hasse-cover counts.",
            "",
            "The maximal loop intervals refute this possibility. They each "
            f"have `{loop_max['Q_count']}` elements with the same rank profile "
            f"`{loop_max['Q_rank_profile']}`, but their Hasse diagrams have "
            f"`{loop_max['Q_hasse_cover_count']}` and "
            f"`{loop_max['S_hasse_cover_count']}` covers. At coordinate rank "
            "three the degree profiles already differ:",
            "",
            "```text",
            f"Q: {loop_max['Q_degree_profile_by_rank']['3']}",
            f"S: {loop_max['S_degree_profile_by_rank']['3']}",
            "```",
            "",
            "Thus no equivalence-induced, inclusion-preserving bijection can "
            "identify the whole maximal predecessor intervals on this actual "
            "module category. A successful common-core proof must compare "
            "cardinalities or rank enumerators by a non-pointwise mechanism "
            "such as incidence/Mobius data; it cannot be the literal "
            "restriction of the one-tilting equivalence to interval objects.",
            "",
            "This does not refute use of nonmaximal tilting bridges, a signed "
            "transform between incidence modules, or a nonmonotone "
            "cardinality proof. It refutes only the requested direct "
            "two-sided functorial transport of whole predecessor intervals.",
            "",
            "## Exact interval diagnostics",
            "",
            "| control | core | maximal | Q/S elements | Q/S covers | covers equal |",
            "|---|---:|---|---:|---:|---|",
            *table_rows,
            "",
            "Crossing does not exhibit this obstruction: its maximal "
            f"intervals have `{crossing_max['Q_count']}` elements and "
            f"`{crossing_max['Q_hasse_cover_count']}` covers on both sides. "
            "The loop maximal core is the first discriminator in the "
            "requested pair.",
            "",
            "## Source integrity",
            "",
            *[
                f"- `{path}`: `{digest}`"
                for path, digest in payload["source_artifacts"].items()
            ],
            "",
        ]
    )


def main() -> None:
    source_bytes = SOURCE.read_bytes()
    source = json.loads(source_bytes)
    active_bytes = SOURCE_ACTIVE.read_bytes()
    active = json.loads(active_bytes)
    analyses = {row["case"]: row for row in source["case_analyses"]}
    controls = [analyze_control(analyses[name]) for name in CONTROL_ORDER]
    by_name = {row["case"]: row for row in controls}
    active_cases = {row["case"]: row for row in active["cases"]}

    for name in CONTROL_ORDER:
        case = active_cases[name]
        injective_mask = sum(1 << vertex for vertex in case["injectives"])
        omega_mask = ((1 << int(case["n"])) - 1) & ~injective_mask
        assert by_name[name]["maximal_common_core"] == omega_mask

    crossing_max = next(
        row for row in by_name["crossing"]["core_rows"] if row["is_maximal_core"]
    )
    loop_rows = by_name["loop_two_exits"]["core_rows"]
    loop_max = next(row for row in loop_rows if row["is_maximal_core"])

    assert crossing_max["common_core"] == 7961
    assert (crossing_max["Q_count"], crossing_max["S_count"]) == (24, 24)
    assert (
        crossing_max["Q_hasse_cover_count"],
        crossing_max["S_hasse_cover_count"],
    ) == (48, 48)
    assert loop_max["common_core"] == 1991
    assert (loop_max["Q_count"], loop_max["S_count"]) == (52, 52)
    assert loop_max["Q_rank_profile"] == loop_max["S_rank_profile"]
    assert (
        loop_max["Q_hasse_cover_count"],
        loop_max["S_hasse_cover_count"],
    ) == (132, 127)
    assert loop_max["Q_degree_profile_by_rank"]["3"] == {
        "2,2": 6,
        "2,4": 6,
    }
    assert loop_max["S_degree_profile_by_rank"]["3"] == {
        "2,2": 3,
        "2,3": 6,
        "2,4": 3,
    }
    assert all(row["cover_count_equal"] for row in loop_rows if not row["is_maximal_core"])

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "name": "common-core tilting interval obstruction",
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "exact GF(2) crossing and loop_two_exits common cores from the fixed "
            "rank-forgetting certificate; no census or universal count claim"
        ),
        "source_artifacts": {
            str(SOURCE.relative_to(ROOT)): sha256(source_bytes).hexdigest(),
            str(SOURCE_ACTIVE.relative_to(ROOT)): sha256(active_bytes).hexdigest(),
        },
        "categorical_lemma": (
            "A two-sided equivalence-induced transport of object-generated "
            "subcategories is an inclusion-poset isomorphism and preserves "
            "Hasse covers. At K=Omega the relative exact structure is split "
            "and its one-tilting bridge is the regular-module Morita identity."
        ),
        "controls": controls,
        "checks": {
            "crossing_maximal_cover_counts_equal": True,
            "loop_proper_core_cover_counts_equal": True,
            "loop_maximal_counts_and_rank_profiles_equal": True,
            "loop_maximal_interval_posets_not_isomorphic_by_cover_count": True,
            "direct_functorial_interval_transport_refuted_on_loop_maximal_core": True,
        },
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    OUT_MD.write_text(markdown(payload).rstrip() + "\n")
    print(
        json.dumps(
            {
                "date": now,
                "crossing_maximal_covers": [
                    crossing_max["Q_hasse_cover_count"],
                    crossing_max["S_hasse_cover_count"],
                ],
                "loop_maximal_covers": [
                    loop_max["Q_hasse_cover_count"],
                    loop_max["S_hasse_cover_count"],
                ],
                "loop_maximal_interval_size": loop_max["Q_count"],
                "output_json": str(OUT_JSON.relative_to(ROOT)),
                "output_markdown": str(OUT_MD.relative_to(ROOT)),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
