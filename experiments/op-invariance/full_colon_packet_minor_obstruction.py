"""Certify the packet-minor boundary of full-colon common-core recursion.

For a common coordinate core K, the cumulative Q/S predecessor intervals are
the c-fixed and d-fixed coordinate states below K.  Full colons give an exact
marked packet-minor recursion: conditioning on the intersection with a packet
P and then quotienting by the selected coordinate ideal produces the
corresponding minor.

This verifier asks whether the Q/S packet-minor branches can be matched before
using the whole ground.  It uses a deliberately permissive test: packet labels
and pattern labels may be forgotten, the two packets may have different
sizes, and branches may be paired by any equality of their rank polynomials
(or merely their cardinalities in the weak test).

Run from the repository root:

    uv run python experiments/op-invariance/full_colon_packet_minor_obstruction.py
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/op-invariance/full_hull_rank_forgetting_divergence.json"
OUT_JSON = ROOT / "data/op-invariance/full_colon_packet_minor_obstruction.json"
OUT_MD = ROOT / "results/op-invariance/full_colon_packet_minor_obstruction.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/full_colon_packet_minor_obstruction.py"
)
CONTROL_ORDER = ("A3_zigzag", "lollipop_r3", "crossing", "loop_two_exits")
CONVENTIONS = (
    "right modules over GF(2); zero-based module masks; Omega=ind B-Inj B; "
    "c(R)=Fac(Inj B union R) intersect Omega; "
    "d(R)=tau(Sub(Proj B union tau^-R)-Proj B); interval rank is coordinate "
    "rank after contracting the mandatory lower wall"
)


def bits(mask: int) -> list[int]:
    return [index for index in range(mask.bit_length()) if mask & (1 << index)]


def subset(left: int, right: int) -> bool:
    return left & ~right == 0


def mask_intersection(states: list[int]) -> int:
    if not states:
        return 0
    answer = states[0]
    for state in states[1:]:
        answer &= state
    return answer


def rank_profile_tuple(states: list[int] | tuple[int, ...]) -> tuple[tuple[int, int], ...]:
    return tuple(sorted(Counter(state.bit_count() for state in states).items()))


def rank_profile_json(states: list[int] | tuple[int, ...]) -> dict[str, int]:
    return {str(rank): count for rank, count in rank_profile_tuple(states)}


def maximal_core(rows: list[dict]) -> int:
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


def fixed_family(rows: list[dict], shore: str, core: int) -> list[int]:
    key = f"{shore}_states"
    all_fixed = {state for row in rows for state in row[key]}
    return sorted(state for state in all_fixed if subset(state, core))


def normalize_lower_wall(states: list[int]) -> tuple[int, list[int]]:
    mandatory = mask_intersection(states)
    return mandatory, sorted(state ^ mandatory for state in states)


def branch(states: tuple[int, ...], coordinate: int, present: bool) -> tuple[int, ...]:
    bit = 1 << coordinate
    selected = [state for state in states if bool(state & bit) == present]
    if present:
        selected = [state ^ bit for state in selected]
    return tuple(sorted(selected))


def singleton_pivots(
    q_states: tuple[int, ...],
    s_states: tuple[int, ...],
    q_ground: int,
    s_ground: int,
    graded: bool,
) -> list[dict]:
    answers = []
    for q_coordinate in bits(q_ground):
        q_absent = branch(q_states, q_coordinate, False)
        q_present = branch(q_states, q_coordinate, True)
        for s_coordinate in bits(s_ground):
            s_absent = branch(s_states, s_coordinate, False)
            s_present = branch(s_states, s_coordinate, True)
            if graded:
                matched = (
                    rank_profile_tuple(q_absent) == rank_profile_tuple(s_absent)
                    and rank_profile_tuple(q_present) == rank_profile_tuple(s_present)
                )
            else:
                matched = (len(q_absent), len(q_present)) == (
                    len(s_absent),
                    len(s_present),
                )
            if matched:
                answers.append(
                    {
                        "Q_coordinate": q_coordinate,
                        "S_coordinate": s_coordinate,
                        "absent_count": len(q_absent),
                        "present_count": len(q_present),
                    }
                )
    return answers


def adaptive_singleton_tree_exists(
    q_states: tuple[int, ...],
    s_states: tuple[int, ...],
    q_ground: int,
    s_ground: int,
    graded: bool,
) -> bool:
    @lru_cache(maxsize=None)
    def solve(
        q_node: tuple[int, ...],
        s_node: tuple[int, ...],
        q_available: int,
        s_available: int,
    ) -> bool:
        if graded:
            if rank_profile_tuple(q_node) != rank_profile_tuple(s_node):
                return False
        elif len(q_node) != len(s_node):
            return False
        if len(q_node) <= 1:
            return True
        for q_coordinate in bits(q_available):
            q_absent = branch(q_node, q_coordinate, False)
            q_present = branch(q_node, q_coordinate, True)
            if not q_absent or not q_present:
                continue
            for s_coordinate in bits(s_available):
                s_absent = branch(s_node, s_coordinate, False)
                s_present = branch(s_node, s_coordinate, True)
                if graded:
                    locally_matched = (
                        rank_profile_tuple(q_absent) == rank_profile_tuple(s_absent)
                        and rank_profile_tuple(q_present)
                        == rank_profile_tuple(s_present)
                    )
                else:
                    locally_matched = (len(q_absent), len(q_present)) == (
                        len(s_absent),
                        len(s_present),
                    )
                if not locally_matched:
                    continue
                next_q = q_available ^ (1 << q_coordinate)
                next_s = s_available ^ (1 << s_coordinate)
                if solve(q_absent, s_absent, next_q, next_s) and solve(
                    q_present, s_present, next_q, next_s
                ):
                    return True
        return False

    return solve(q_states, s_states, q_ground, s_ground)


def packet_groups(states: list[int], packet: int) -> dict[int, list[int]]:
    groups: dict[int, list[int]] = {}
    for state in states:
        groups.setdefault(state & packet, []).append(state)
    return groups


def packet_signature(states: list[int], packet: int, graded: bool) -> Counter:
    groups = packet_groups(states, packet)
    if graded:
        # Include the external q^{|pattern|} shift: these are rank profiles in
        # the original normalized interval.  Pattern labels are deliberately
        # forgotten, making this a necessary test for any termwise transport.
        return Counter(rank_profile_tuple(group) for group in groups.values())
    return Counter(len(group) for group in groups.values())


def packet_candidates(ground: int, size: int):
    for selected in combinations(bits(ground), size):
        yield sum(1 << coordinate for coordinate in selected)


def minimal_packet_match(
    q_states: list[int],
    s_states: list[int],
    q_ground: int,
    s_ground: int,
    graded: bool,
) -> dict:
    q_rank = q_ground.bit_count()
    s_rank = s_ground.bit_count()
    for maximum_size in range(1, max(q_rank, s_rank) + 1):
        matches = []
        for q_size in range(1, min(maximum_size, q_rank) + 1):
            for s_size in range(1, min(maximum_size, s_rank) + 1):
                if max(q_size, s_size) != maximum_size:
                    continue
                q_signatures = [
                    (packet, packet_signature(q_states, packet, graded))
                    for packet in packet_candidates(q_ground, q_size)
                ]
                s_signatures = [
                    (packet, packet_signature(s_states, packet, graded))
                    for packet in packet_candidates(s_ground, s_size)
                ]
                for q_packet, q_signature in q_signatures:
                    for s_packet, s_signature in s_signatures:
                        if q_signature == s_signature:
                            matches.append(
                                {
                                    "Q_packet": q_packet,
                                    "Q_packet_members": bits(q_packet),
                                    "S_packet": s_packet,
                                    "S_packet_members": bits(s_packet),
                                    "Q_packet_size": q_size,
                                    "S_packet_size": s_size,
                                    "branch_size_multiset": sorted(
                                        len(group)
                                        for group in packet_groups(
                                            q_states, q_packet
                                        ).values()
                                    ),
                                }
                            )
        if matches:
            return {
                "minimum_maximum_packet_size": maximum_size,
                "match_count_at_minimum": len(matches),
                "first_matches": matches[:20],
            }
    raise AssertionError("the full grounds must match when the rank profiles match")


def membership_counts(states: list[int], ground: int) -> dict[str, int]:
    return {
        str(coordinate): sum(bool(state & (1 << coordinate)) for state in states)
        for coordinate in bits(ground)
    }


def toggle_edge_counts(states: list[int], ground: int) -> dict[str, int]:
    state_set = set(states)
    return {
        str(coordinate): sum(
            1
            for state in states
            if not state & (1 << coordinate)
            and (state | (1 << coordinate)) in state_set
        )
        for coordinate in bits(ground)
    }


def analyze_case(analysis: dict) -> dict:
    rows = analysis["common_core_rows"]
    core = maximal_core(rows)
    q_raw = fixed_family(rows, "Q", core)
    s_raw = fixed_family(rows, "S", core)
    q_mandatory, q_states = normalize_lower_wall(q_raw)
    s_mandatory, s_states = normalize_lower_wall(s_raw)
    q_ground = core & ~q_mandatory
    s_ground = core & ~s_mandatory
    if q_mandatory.bit_count() != s_mandatory.bit_count():
        raise AssertionError((analysis["case"], "unequal mandatory offsets"))
    if rank_profile_tuple(q_states) != rank_profile_tuple(s_states):
        raise AssertionError((analysis["case"], "unbalanced source profile"))

    q_tuple = tuple(q_states)
    s_tuple = tuple(s_states)
    return {
        "case": analysis["case"],
        "maximal_common_core": core,
        "maximal_common_core_members": bits(core),
        "Q_mandatory_lower_wall": q_mandatory,
        "Q_mandatory_members": bits(q_mandatory),
        "S_mandatory_lower_wall": s_mandatory,
        "S_mandatory_members": bits(s_mandatory),
        "residual_Q_ground": q_ground,
        "residual_Q_ground_members": bits(q_ground),
        "residual_S_ground": s_ground,
        "residual_S_ground_members": bits(s_ground),
        "residual_count": len(q_states),
        "residual_rank_profile": rank_profile_json(q_states),
        "weak_singleton_pivots": singleton_pivots(
            q_tuple, s_tuple, q_ground, s_ground, False
        ),
        "graded_singleton_pivots": singleton_pivots(
            q_tuple, s_tuple, q_ground, s_ground, True
        ),
        "weak_adaptive_singleton_tree_exists": adaptive_singleton_tree_exists(
            q_tuple, s_tuple, q_ground, s_ground, False
        ),
        "graded_adaptive_singleton_tree_exists": adaptive_singleton_tree_exists(
            q_tuple, s_tuple, q_ground, s_ground, True
        ),
        "weak_packet_match": minimal_packet_match(
            q_states, s_states, q_ground, s_ground, False
        ),
        "graded_packet_match": minimal_packet_match(
            q_states, s_states, q_ground, s_ground, True
        ),
        "Q_membership_counts": membership_counts(q_states, q_ground),
        "S_membership_counts": membership_counts(s_states, s_ground),
        "Q_toggle_edge_counts": toggle_edge_counts(q_states, q_ground),
        "S_toggle_edge_counts": toggle_edge_counts(s_states, s_ground),
    }


def markdown(payload: dict) -> str:
    table = []
    for row in payload["controls"]:
        table.append(
            f"| `{row['case']}` | {row['residual_count']} | "
            f"{len(row['weak_singleton_pivots'])}/"
            f"{len(row['graded_singleton_pivots'])} | "
            f"{'yes' if row['weak_adaptive_singleton_tree_exists'] else '**no**'}/"
            f"{'yes' if row['graded_adaptive_singleton_tree_exists'] else '**no**'} | "
            f"{row['weak_packet_match']['minimum_maximum_packet_size']}/"
            f"{row['graded_packet_match']['minimum_maximum_packet_size']} |"
        )
    loop = next(row for row in payload["controls"] if row["case"] == "loop_two_exits")
    weak_first = loop["weak_packet_match"]["first_matches"][0]
    return "\n".join(
        [
            "# Full-colon packet-minor recursion obstruction",
            "",
            f"Date: {payload['date']}",
            f"Command: `{payload['command']}`",
            f"Conventions: {payload['conventions']}.",
            "Scope: exact maximal common-core intervals for inward hereditary "
            "`A3`, `lollipop_r3`, `crossing`, and `loop_two_exits`, read from "
            "the fixed GF(2) rank-forgetting certificate. This is a mechanism "
            "test, not a census or an OP counterexample.",
            "",
            "## Packet-minor law being tested",
            "",
            "For `J_R=H e_R H`, a boundary ideal `U`, an eligible coordinate "
            "ground `Y`, and a packet `P subset Y`, conditioning on "
            "`R intersect P=T` descends the left full-colon test exactly to "
            "`H/J_T`; the right-colon statement is dual. Consequently the "
            "marked polynomial is the sum of its `2^|P|` quotient-minor "
            "branches, weighted by `q^|T|`.",
            "",
            "The verifier gives this route every combinatorial advantage: "
            "Q and S packets may differ in size, pattern labels may be "
            "forgotten, and branches may be paired arbitrarily whenever their "
            "rank polynomials agree. The weak test remembers only branch "
            "cardinality.",
            "",
            "| control | residual states | weak/graded singleton pivots | "
            "weak/graded adaptive singleton tree | minimum weak/graded packet size |",
            "|---|---:|---:|---:|---:|",
            *table,
            "",
            "## Exact loop obstruction",
            "",
            "The maximal loop interval has mandatory Q/S anchors `6/7`. "
            "After their exact contraction, both shores have 52 states on "
            "seven residual coordinates with rank profile",
            "",
            "```text",
            str(loop["residual_rank_profile"]),
            "```",
            "",
            "There is no weak singleton pivot, hence no graded singleton "
            "pivot and no adaptive singleton deletion-contraction tree. The "
            "coordinate occurrence counts are already disjoint:",
            "",
            "```text",
            f"Q: {loop['Q_membership_counts']}",
            f"S: {loop['S_membership_counts']}",
            "```",
            "",
            "The first graded packet-minor match has maximum packet size "
            "seven and is uniquely the pair of full residual grounds. Thus "
            "every proper packet (even with arbitrary pattern relabelling and "
            "unequal packet sizes) fails branch-polynomial balance. The "
            "whole-ground match merely restates the already-known total rank "
            "profile and is target-strength, not a recursion.",
            "",
            "Weak cardinality matching first appears at maximum packet size "
            f"six; a first packet pair is Q `{weak_first['Q_packet_members']}` "
            f"and S `{weak_first['S_packet_members']}`. This is not a signed "
            "inclusion-exclusion circuit. Equal-size size-six matches simply "
            "partition along one omitted coordinate with 20 toggle edges and "
            "12 singleton fibers on each shore:",
            "",
            "```text",
            f"Q toggle edges: {loop['Q_toggle_edge_counts']}",
            f"S toggle edges: {loop['S_toggle_edge_counts']}",
            "```",
            "",
            "It supplies no categorical branch map and has no graded lift. "
            "A surviving common-core recursion must therefore use a signed or "
            "linear coupling across packet branches, rather than pair the "
            "minors term by term.",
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
    by_case = {row["case"]: row for row in source["case_analyses"]}
    controls = [analyze_case(by_case[name]) for name in CONTROL_ORDER]
    by_name = {row["case"]: row for row in controls}

    for name in ("A3_zigzag", "lollipop_r3", "crossing"):
        row = by_name[name]
        assert row["weak_singleton_pivots"]
        assert row["graded_singleton_pivots"]
        assert row["weak_adaptive_singleton_tree_exists"]
        assert row["graded_adaptive_singleton_tree_exists"]
        assert row["weak_packet_match"]["minimum_maximum_packet_size"] == 1
        assert row["graded_packet_match"]["minimum_maximum_packet_size"] == 1

    loop = by_name["loop_two_exits"]
    assert loop["maximal_common_core"] == 1991
    assert loop["Q_mandatory_members"] == [6]
    assert loop["S_mandatory_members"] == [7]
    assert loop["residual_Q_ground_members"] == [0, 1, 2, 7, 8, 9, 10]
    assert loop["residual_S_ground_members"] == [0, 1, 2, 6, 8, 9, 10]
    assert loop["residual_count"] == 52
    assert loop["residual_rank_profile"] == {
        "0": 1,
        "1": 6,
        "2": 12,
        "3": 13,
        "4": 10,
        "5": 6,
        "6": 3,
        "7": 1,
    }
    assert not loop["weak_singleton_pivots"]
    assert not loop["graded_singleton_pivots"]
    assert not loop["weak_adaptive_singleton_tree_exists"]
    assert not loop["graded_adaptive_singleton_tree_exists"]
    assert loop["Q_membership_counts"] == {
        "0": 4,
        "1": 26,
        "2": 26,
        "7": 36,
        "8": 24,
        "9": 24,
        "10": 24,
    }
    assert loop["S_membership_counts"] == {
        "0": 8,
        "1": 32,
        "2": 32,
        "6": 32,
        "8": 20,
        "9": 20,
        "10": 20,
    }
    assert loop["weak_packet_match"]["minimum_maximum_packet_size"] == 6
    assert loop["graded_packet_match"]["minimum_maximum_packet_size"] == 7
    assert loop["graded_packet_match"]["match_count_at_minimum"] == 1
    graded_match = loop["graded_packet_match"]["first_matches"][0]
    assert graded_match["Q_packet"] == loop["residual_Q_ground"]
    assert graded_match["S_packet"] == loop["residual_S_ground"]
    assert loop["Q_toggle_edge_counts"] == {
        "0": 4,
        "1": 26,
        "2": 26,
        "7": 16,
        "8": 20,
        "9": 20,
        "10": 20,
    }
    assert loop["S_toggle_edge_counts"] == {
        "0": 7,
        "1": 20,
        "2": 20,
        "6": 20,
        "8": 20,
        "9": 20,
        "10": 20,
    }

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "name": "full-colon packet-minor recursion obstruction",
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "four exact GF(2) maximal common-core controls from the fixed "
            "rank-forgetting certificate; no census or OP counterexample claim"
        ),
        "source_artifacts": {
            str(SOURCE.relative_to(ROOT)): sha256(source_bytes).hexdigest()
        },
        "packet_test": (
            "arbitrary pairing of nonempty packet-intersection branches by "
            "cardinality (weak) or full rank polynomial (graded), allowing "
            "different packet sizes and forgetting all pattern labels"
        ),
        "controls": controls,
        "checks": {
            "first_three_have_recursive_singleton_splits": True,
            "loop_has_no_weak_or_graded_singleton_pivot": True,
            "loop_has_no_adaptive_singleton_tree": True,
            "loop_first_weak_packet_match_has_maximum_size_six": True,
            "loop_first_graded_packet_match_is_the_full_ground": True,
        },
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUT_MD.write_text(markdown(payload))
    print(
        "full-colon packet minors: A3/lollipop/crossing recurse; "
        "loop singleton none, weak packet 6, graded packet 7",
        flush=True,
    )


if __name__ == "__main__":
    main()
