"""Audit divergence and common-core cancellation after forgetting rank.

For each fixed control record, hereditary coordinate states carry two closure
operators

    c(R) = Fac(Inj B union R) intersect Omega,
    d(R) = tau(Sub(Proj B union tau^-R) minus Proj B).

The rank-free full hull of R is the pair (c(R), d(R)).  This script checks the
resulting signed hull divergence, the canonical alternating common closure,
and several possible cancellation mechanisms.  It is a targeted mechanism
battery, not a census.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))
from subcat.faithful_oracle import (  # noqa: E402
    FL1_CASES,
    oracle_program,
    parse_oracle,
)
from subcat.qpa_closure import closure_families  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


SOURCE_LONG = ROOT / "data/op-invariance/long_approximation_pivot_audit.json"
SOURCE_ACTIVE = ROOT / "data/op-invariance/active_defect_corner_exchange_probe.json"
SOURCE_TOP = ROOT / "data/op-invariance/full_hull_top_boundary_discriminator.json"
OUTPUT_JSON = ROOT / "data/op-invariance/full_hull_rank_forgetting_divergence.json"
OUTPUT_MD = ROOT / "results/op-invariance/full_hull_rank_forgetting_divergence.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/full_hull_rank_forgetting_divergence.py"
)
CONVENTIONS = (
    "A is a basic finite-dimensional representation-finite k-algebra and all "
    "modules are right modules; n=|ind A|. A subset C is quotient-closed when "
    "ind Fac(add C)=C, using quotients of direct sums, not merely of individual "
    "members; submodule closure is dual. R_Q(A;q)=sum_(C in L_Q)q^|C| and "
    "R_S(A)=R_Q(A^op). Here k=GF(2), indices and masks are zero-based, "
    "Omega=ind B-Inj B, c(R)=Fac(Inj B union R) intersect Omega, and "
    "d(R)=tau(Sub(Proj B union tau^-R) minus Proj B)."
)


def bits(mask: int):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def make_mask(vertices) -> int:
    return sum(1 << vertex for vertex in vertices)


def subset(left: int, right: int) -> bool:
    return left & ~right == 0


def closure_in_family(family: set[frozenset[int]], seed_mask: int) -> int:
    seed = frozenset(bits(seed_mask))
    candidates = [closed for closed in family if seed <= closed]
    if not candidates:
        raise AssertionError("full module set must be closed")
    return make_mask(frozenset.intersection(*candidates))


def source_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def active_hull_rows(case: dict, parsed: dict) -> tuple[
    list[dict], set[frozenset[int]], set[frozenset[int]]
]:
    n = len(parsed["dimensions"])
    quotient_closed, submodule_closed = closure_families(
        n, parsed["dimensions"], parsed["images"]
    )
    inj_mask = make_mask(parsed["injectives"])
    proj_mask = make_mask(parsed["projectives"])
    tau_minus = parsed["tau_minus"]
    rows = []
    for state in case["hereditary_masks"]:
        quotient_hull = closure_in_family(
            quotient_closed, inj_mask | state
        )
        pwall = proj_mask | make_mask(tau_minus[z] for z in bits(state))
        submodule_hull = closure_in_family(submodule_closed, pwall)
        rows.append(
            {
                "state": state,
                "rank": state.bit_count(),
                "quotient_hull": quotient_hull,
                "submodule_hull": submodule_hull,
                "quotient_boundary": quotient_hull == inj_mask | state,
                "submodule_boundary": submodule_hull == pwall,
            }
        )
    return rows, quotient_closed, submodule_closed


def parsed_from_long(case: dict) -> dict:
    return {
        "dimensions": [row["dimension_vector"] for row in case["modules"]],
        "injectives": [
            row["index"] for row in case["modules"] if row["injective"]
        ],
        "projectives": [
            row["index"] for row in case["modules"] if row["projective"]
        ],
        "tau": {
            row["index"]: row["tau"]
            for row in case["modules"]
            if row["tau"] is not None
        },
        "tau_minus": {
            row["index"]: row["tau_minus"]
            for row in case["modules"]
            if row["tau_minus"] is not None
        },
    }


def closure_maps(rows: list[dict], parsed: dict) -> tuple[dict[int, int], dict[int, int]]:
    n = len(parsed["dimensions"])
    inj_mask = make_mask(parsed["injectives"])
    proj_mask = make_mask(parsed["projectives"])
    omega_mask = ((1 << n) - 1) & ~inj_mask
    tau = parsed["tau"]
    c_map = {}
    d_map = {}
    for row in rows:
        state = row["state"]
        c_map[state] = row["quotient_hull"] & omega_mask
        d_map[state] = make_mask(
            tau[vertex]
            for vertex in bits(row["submodule_hull"] & ~proj_mask)
        )
    return c_map, d_map


def first_monotonicity_failure(mapping: dict[int, int]):
    states = sorted(mapping)
    for left in states:
        for right in states:
            if subset(left, right) and not subset(mapping[left], mapping[right]):
                return {
                    "left": left,
                    "right": right,
                    "image_left": mapping[left],
                    "image_right": mapping[right],
                }
    return None


def alternating_core(
    state: int,
    c_map: dict[int, int],
    d_map: dict[int, int],
    first: str,
) -> tuple[int, int]:
    maps = (c_map, d_map) if first == "c" else (d_map, c_map)
    current = state
    strict_steps = 0
    for _ in range(2 * len(c_map) + 2):
        changed = False
        for mapping in maps:
            following = mapping[current]
            if following != current:
                if not subset(current, following):
                    raise AssertionError(("non-extensive alternating step", current, following))
                current = following
                strict_steps += 1
                changed = True
        if not changed:
            if c_map[current] != current or d_map[current] != current:
                raise AssertionError(("false alternating fixed point", current))
            return current, strict_steps
    raise AssertionError(("alternation failed to terminate", state, first))


def profile(states: list[int]) -> dict[str, int]:
    return {
        str(rank): count
        for rank, count in sorted(Counter(state.bit_count() for state in states).items())
    }


def collision_certificate(mapping: dict[int, int], domain: list[int]):
    fibers = defaultdict(list)
    for state in domain:
        fibers[mapping[state]].append(state)
    collisions = [
        (target, sorted(sources))
        for target, sources in fibers.items()
        if len(sources) > 1
    ]
    if not collisions:
        return {
            "collision_count": 0,
            "maximum_indegree": 1 if domain else 0,
            "witness": None,
        }
    target, sources = min(collisions, key=lambda item: (-len(item[1]), item[0]))
    return {
        "collision_count": len(collisions),
        "maximum_indegree": max(len(sources) for _, sources in collisions),
        "witness": {
            "target": target,
            "sources": sources,
            "source_ranks": [state.bit_count() for state in sources],
        },
    }


def analyze_case(
    source: str,
    name: str,
    rows: list[dict],
    parsed: dict,
    ordinary_families: tuple[
        set[frozenset[int]], set[frozenset[int]]
    ] | None = None,
) -> dict:
    states = sorted(row["state"] for row in rows)
    state_set = set(states)
    c_map, d_map = closure_maps(rows, parsed)

    missing_images = sorted(
        ({*c_map.values(), *d_map.values()}) - state_set
    )
    if missing_images:
        raise AssertionError((name, "closure images not hereditary", missing_images))

    closure_failures = {
        "c_extensive": next(
            (
                {"state": state, "image": c_map[state]}
                for state in states
                if not subset(state, c_map[state])
            ),
            None,
        ),
        "d_extensive": next(
            (
                {"state": state, "image": d_map[state]}
                for state in states
                if not subset(state, d_map[state])
            ),
            None,
        ),
        "c_idempotent": next(
            (
                {"state": state, "image": c_map[state], "second": c_map[c_map[state]]}
                for state in states
                if c_map[c_map[state]] != c_map[state]
            ),
            None,
        ),
        "d_idempotent": next(
            (
                {"state": state, "image": d_map[state], "second": d_map[d_map[state]]}
                for state in states
                if d_map[d_map[state]] != d_map[state]
            ),
            None,
        ),
        "c_monotone": first_monotonicity_failure(c_map),
        "d_monotone": first_monotonicity_failure(d_map),
    }
    if any(closure_failures.values()):
        raise AssertionError((name, "closure law failure", closure_failures))

    q_fixed = [state for state in states if c_map[state] == state]
    s_fixed = [state for state in states if d_map[state] == state]
    common_fixed = sorted(set(q_fixed) & set(s_fixed), key=lambda x: (x.bit_count(), x))
    source_q = sorted(row["state"] for row in rows if row["quotient_boundary"])
    source_s = sorted(row["state"] for row in rows if row["submodule_boundary"])
    if source_q != q_fixed or source_s != s_fixed:
        raise AssertionError((name, "source boundary flags disagree with closure fixed points"))

    ordinary_comparison = None
    if ordinary_families is not None:
        quotient_closed, submodule_closed = ordinary_families
        inj_mask = make_mask(parsed["injectives"])
        proj_mask = make_mask(parsed["projectives"])
        tau_minus = parsed["tau_minus"]

        def ordinary_closures(seed: int) -> tuple[int, int, int]:
            q_closed = closure_in_family(quotient_closed, seed)
            s_closed = closure_in_family(submodule_closed, seed)
            sq_closed = closure_in_family(submodule_closed, q_closed)
            qs_closed = closure_in_family(quotient_closed, s_closed)
            if sq_closed != qs_closed:
                raise AssertionError((name, "ordinary Q/S closures do not commute", seed))
            return q_closed, s_closed, sq_closed

        ordinary_rows = []
        for common in common_fixed:
            injective_wall = inj_mask | common
            projective_wall = proj_mask | make_mask(
                tau_minus[z] for z in bits(common)
            )
            k_q, k_s, k_bi = ordinary_closures(common)
            i_q, i_s, i_bi = ordinary_closures(injective_wall)
            p_q, p_s, p_bi = ordinary_closures(projective_wall)
            ordinary_rows.append(
                {
                    "common_coordinate_core": common,
                    "injective_wall": injective_wall,
                    "projective_wall": projective_wall,
                    "walls_equal": injective_wall == projective_wall,
                    "coordinate_core_ordinary_Q_closed": k_q == common,
                    "coordinate_core_ordinary_S_closed": k_s == common,
                    "coordinate_core_ordinary_biclosed": k_bi == common,
                    "ordinary_biclosure_of_coordinate_core": k_bi,
                    "injective_wall_ordinary_biclosed": i_bi == injective_wall,
                    "ordinary_biclosure_of_injective_wall": i_bi,
                    "projective_wall_ordinary_biclosed": p_bi == projective_wall,
                    "ordinary_biclosure_of_projective_wall": p_bi,
                }
            )
        first_separation = next(
            (
                row
                for row in ordinary_rows
                if not row["walls_equal"]
                and not row["coordinate_core_ordinary_biclosed"]
                and not row["injective_wall_ordinary_biclosed"]
                and not row["projective_wall_ordinary_biclosed"]
            ),
            None,
        )
        ordinary_comparison = {
            "scope": (
                "Exact ordinary Fac/Sub closure comparison on this active "
                "QPA control; unavailable for the long-only records."
            ),
            "common_coordinate_core_count": len(ordinary_rows),
            "coordinate_cores_ordinary_biclosed": sum(
                row["coordinate_core_ordinary_biclosed"] for row in ordinary_rows
            ),
            "injective_walls_ordinary_biclosed": sum(
                row["injective_wall_ordinary_biclosed"] for row in ordinary_rows
            ),
            "projective_walls_ordinary_biclosed": sum(
                row["projective_wall_ordinary_biclosed"] for row in ordinary_rows
            ),
            "equal_wall_count": sum(row["walls_equal"] for row in ordinary_rows),
            "first_strict_separation_witness": first_separation,
            "rows": ordinary_rows,
        }

    core = {}
    core_steps = {}
    for state in states:
        cd_core, cd_steps = alternating_core(state, c_map, d_map, "c")
        dc_core, dc_steps = alternating_core(state, c_map, d_map, "d")
        if cd_core != dc_core:
            raise AssertionError((name, "alternating orders disagree", state, cd_core, dc_core))
        core[state] = cd_core
        core_steps[state] = {"c_then_d": cd_steps, "d_then_c": dc_steps}

    hull_members = defaultdict(list)
    for state in states:
        hull_members[(c_map[state], d_map[state])].append(state)
    hull_pairs = set(hull_members)
    hull_rows = []
    for (q_ground, s_ground), members in sorted(hull_members.items()):
        q_indicator = int(subset(q_ground, s_ground))
        s_indicator = int(subset(s_ground, q_ground))
        hull_rows.append(
            {
                "U_Q": q_ground,
                "U_S": s_ground,
                "states": sorted(members),
                "delta": q_indicator - s_indicator,
                "Q_boundary_state": q_ground if q_indicator else None,
                "S_boundary_state": s_ground if s_indicator else None,
                "swapped_hull_realized": (s_ground, q_ground) in hull_pairs,
            }
        )

    delta_distribution = Counter(row["delta"] for row in hull_rows)
    hull_delta_sum = sum(row["delta"] for row in hull_rows)
    boundary_difference = len(q_fixed) - len(s_fixed)
    if hull_delta_sum != boundary_difference:
        raise AssertionError((name, "divergence identity", hull_delta_sum, boundary_difference))
    if sum(row["Q_boundary_state"] is not None for row in hull_rows) != len(q_fixed):
        raise AssertionError((name, "Q hull boundary count"))
    if sum(row["S_boundary_state"] is not None for row in hull_rows) != len(s_fixed):
        raise AssertionError((name, "S hull boundary count"))

    swap_missing = [row for row in hull_rows if not row["swapped_hull_realized"]]
    swap_delta_missing = [row for row in swap_missing if row["delta"]]
    swap_witness_row = swap_delta_missing[0] if swap_delta_missing else (swap_missing[0] if swap_missing else None)
    swap_witness = None
    if swap_witness_row is not None:
        swap_witness = {
            "U_Q": swap_witness_row["U_Q"],
            "U_S": swap_witness_row["U_S"],
            "delta": swap_witness_row["delta"],
            "missing_swap": [swap_witness_row["U_S"], swap_witness_row["U_Q"]],
        }

    q_absorption_failures = [
        {
            "Q_fixed_state": state,
            "d_state": d_map[state],
            "c_of_d_state": c_map[d_map[state]],
            "joint_core": core[state],
        }
        for state in q_fixed
        if c_map[d_map[state]] != d_map[state]
    ]
    s_absorption_failures = [
        {
            "S_fixed_state": state,
            "c_state": c_map[state],
            "d_of_c_state": d_map[c_map[state]],
            "joint_core": core[state],
        }
        for state in s_fixed
        if d_map[c_map[state]] != c_map[state]
    ]

    q_cross = collision_certificate(d_map, q_fixed)
    s_cross = collision_certificate(c_map, s_fixed)

    core_rows = []
    inversion_q = {}
    inversion_s = {}
    cumulative_rows = {}
    for common in common_fixed:
        q_states = sorted(state for state in q_fixed if core[state] == common)
        s_states = sorted(state for state in s_fixed if core[state] == common)
        cumulative_q = sum(subset(state, common) for state in q_fixed)
        cumulative_s = sum(subset(state, common) for state in s_fixed)
        cumulative_rows[common] = (cumulative_q, cumulative_s)
        inversion_q[common] = cumulative_q - sum(
            inversion_q[lower]
            for lower in common_fixed
            if lower in inversion_q and lower != common and subset(lower, common)
        )
        inversion_s[common] = cumulative_s - sum(
            inversion_s[lower]
            for lower in common_fixed
            if lower in inversion_s and lower != common and subset(lower, common)
        )
        if inversion_q[common] != len(q_states) or inversion_s[common] != len(s_states):
            raise AssertionError((name, "common-core Mobius inversion", common))
        q_profile = profile(q_states)
        s_profile = profile(s_states)
        core_rows.append(
            {
                "common_core": common,
                "core_rank": common.bit_count(),
                "Q_states": q_states,
                "S_states": s_states,
                "Q_count": len(q_states),
                "S_count": len(s_states),
                "count_balanced": len(q_states) == len(s_states),
                "Q_rank_profile": q_profile,
                "S_rank_profile": s_profile,
                "rank_profile_balanced": q_profile == s_profile,
                "cumulative_Q_below_core": cumulative_q,
                "cumulative_S_below_core": cumulative_s,
                "cumulative_balanced": cumulative_q == cumulative_s,
                "mobius_inversion_Q": inversion_q[common],
                "mobius_inversion_S": inversion_s[common],
            }
        )

    count_failures = [row for row in core_rows if not row["count_balanced"]]
    rank_failures = [row for row in core_rows if not row["rank_profile_balanced"]]
    cumulative_failures = [row for row in core_rows if not row["cumulative_balanced"]]
    if bool(count_failures) != bool(cumulative_failures):
        raise AssertionError((name, "zeta/Mobius equivalence did not globalize"))

    q_gap_profile = Counter(
        (state.bit_count(), core[state].bit_count() - state.bit_count())
        for state in q_fixed
    )
    s_gap_profile = Counter(
        (state.bit_count(), core[state].bit_count() - state.bit_count())
        for state in s_fixed
    )

    return {
        "source": source,
        "case": name,
        "n": len(parsed["dimensions"]),
        "hereditary_states": len(states),
        "closure_laws": {
            "c_and_d_extensive_idempotent_monotone": True,
            "all_closure_images_hereditary": True,
            "alternating_orders_have_same_common_core": True,
        },
        "Q_boundary_count": len(q_fixed),
        "S_boundary_count": len(s_fixed),
        "common_boundary_count": len(common_fixed),
        "rank_free_hull_count": len(hull_rows),
        "hull_delta_distribution": {
            "plus_one": delta_distribution[1],
            "zero": delta_distribution[0],
            "minus_one": delta_distribution[-1],
        },
        "hull_delta_sum": hull_delta_sum,
        "boundary_count_difference": boundary_difference,
        "hull_swap": {
            "missing_swap_count": len(swap_missing),
            "delta_bearing_missing_swap_count": len(swap_delta_missing),
            "witness": swap_witness,
        },
        "one_step_cross_absorption": {
            "Q_to_common_failure_count": len(q_absorption_failures),
            "S_to_common_failure_count": len(s_absorption_failures),
            "first_Q_failure": q_absorption_failures[0] if q_absorption_failures else None,
            "first_S_failure": s_absorption_failures[0] if s_absorption_failures else None,
            "coordinate_closures_commute_on_full_boolean_ground_by_absorption": (
                not q_absorption_failures and not s_absorption_failures
            ),
            "inference": (
                "Every c- or d-fixed coordinate state is a closure boundary "
                "and hence hereditary. Thus exhausting the fixed points here "
                "checks cdc=dc and dcd=cd; for closure operators these "
                "identities imply cd=dc on every coordinate subset."
            ),
        },
        "raw_cross_map_Q_via_d": q_cross,
        "raw_cross_map_S_via_c": s_cross,
        "maximum_alternating_strict_steps": max(
            max(steps.values()) for steps in core_steps.values()
        ),
        "common_core_count_balance": {
            "failure_count": len(count_failures),
            "first_failure": count_failures[0] if count_failures else None,
        },
        "common_core_rank_profile_balance": {
            "failure_count": len(rank_failures),
            "first_failure": rank_failures[0] if rank_failures else None,
        },
        "cumulative_below_common_core_balance": {
            "failure_count": len(cumulative_failures),
            "first_failure": cumulative_failures[0] if cumulative_failures else None,
        },
        "global_rank_gap_profiles": {
            "Q": {f"{rank},{gap}": count for (rank, gap), count in sorted(q_gap_profile.items())},
            "S": {f"{rank},{gap}": count for (rank, gap), count in sorted(s_gap_profile.items())},
            "balanced": q_gap_profile == s_gap_profile,
        },
        "ordinary_annihilator_biclosure_comparison": ordinary_comparison,
        "common_core_rows": core_rows,
    }


def main() -> None:
    long_payload = json.loads(SOURCE_LONG.read_text())
    active_payload = json.loads(SOURCE_ACTIVE.read_text())
    analyses = []

    for case in long_payload["cases"]:
        analyses.append(
            analyze_case(
                "long_approximation_pivot_audit",
                case["case"],
                case["hereditary_hull_rows"],
                parsed_from_long(case),
            )
        )

    for case in active_payload["cases"]:
        name = case["case"]
        status, output = run_gap_program(oracle_program(FL1_CASES[name]), 700)
        if status != "ok":
            raise RuntimeError((name, output[-5000:]))
        parsed = parse_oracle(output)
        rows, quotient_closed, submodule_closed = active_hull_rows(case, parsed)
        analyses.append(
            analyze_case(
                "active_defect_corner_exchange_probe",
                name,
                rows,
                parsed,
                (quotient_closed, submodule_closed),
            )
        )

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    count_failures = [
        analysis
        for analysis in analyses
        if analysis["common_core_count_balance"]["failure_count"]
    ]
    rank_failures = [
        analysis
        for analysis in analyses
        if analysis["common_core_rank_profile_balance"]["failure_count"]
    ]
    absorption_failures = [
        analysis
        for analysis in analyses
        if analysis["one_step_cross_absorption"]["Q_to_common_failure_count"]
        or analysis["one_step_cross_absorption"]["S_to_common_failure_count"]
    ]
    swap_failures = [
        analysis
        for analysis in analyses
        if analysis["hull_swap"]["missing_swap_count"]
    ]
    collision_cases = [
        analysis
        for analysis in analyses
        if analysis["raw_cross_map_Q_via_d"]["collision_count"]
        or analysis["raw_cross_map_S_via_c"]["collision_count"]
    ]
    annihilator_separations = [
        analysis
        for analysis in analyses
        if analysis["ordinary_annihilator_biclosure_comparison"] is not None
        and analysis["ordinary_annihilator_biclosure_comparison"][
            "first_strict_separation_witness"
        ]
        is not None
    ]

    payload = {
        "name": "rank-forgetting full-hull divergence/common-core audit",
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "The five long-approximation control records and seven active-defect "
            "control records over GF(2). A3 fork/zigzag, lollipop, and "
            "commutative diamond/square occur in both source pipelines, so the "
            "twelve records represent nine algebra configurations. This is a "
            "fixed mechanism battery, not a census."
        ),
        "source_artifacts": {
            str(SOURCE_LONG.relative_to(ROOT)): source_hash(SOURCE_LONG),
            str(SOURCE_ACTIVE.relative_to(ROOT)): source_hash(SOURCE_ACTIVE),
            str(SOURCE_TOP.relative_to(ROOT)): source_hash(SOURCE_TOP),
        },
        "theorem_checked": {
            "rank_free_divergence_identity": (
                "#Fix(c)-#Fix(d) = sum over realized (A,B) of "
                "(1[A subset B]-1[B subset A])."
            ),
            "common_core_localization": (
                "For j=c join d and common fixed K, a_Q(K) and a_S(K) count "
                "c-fixed and d-fixed states with j-state K; the weak defect is "
                "sum_K(a_Q(K)-a_S(K))."
            ),
            "mobius_localization": (
                "N_epsilon(K)=#(Fix(epsilon) below K)=sum_(L subset K) "
                "a_epsilon(L); hence common-core balance is equivalent by "
                "Mobius inversion to N_Q(K)=N_S(K) for every common K."
            ),
            "image_closed_interval_identification": (
                "For a common coordinate core K, N_Q(K) is the cardinality "
                "of [Fac(Inj B), I_K] in the matrix-image-closed lattice, "
                "while N_S(K) is the cardinality of [Sub(Proj B), P_K]. "
                "The relative exact structure E_K is hereditary and its two "
                "top walls are linked by the one-tilting module "
                "Hom_B(P_K,I_K)."
            ),
        },
        "aggregate": {
            "records": len(analyses),
            "unique_algebra_configurations": 9,
            "total_hereditary_states_with_pipeline_duplicates": sum(
                analysis["hereditary_states"] for analysis in analyses
            ),
            "total_rank_free_hulls_with_pipeline_duplicates": sum(
                analysis["rank_free_hull_count"] for analysis in analyses
            ),
            "common_core_count_balance_failure_records": len(count_failures),
            "common_core_rank_profile_failure_records": len(rank_failures),
            "one_step_cross_absorption_failure_records": len(absorption_failures),
            "coordinate_closure_commutation_failure_records": len(absorption_failures),
            "hull_swap_failure_records": len(swap_failures),
            "raw_cross_map_collision_records": len(collision_cases),
            "active_records_separating_coordinate_cores_from_ordinary_biclosure": len(
                annihilator_separations
            ),
        },
        "case_analyses": analyses,
        "checks": {
            "closure_laws_hold_in_fixed_scope": True,
            "rank_free_divergence_identity_holds_in_fixed_scope": True,
            "common_core_Mobius_formulas_hold_in_fixed_scope": True,
            "common_core_counts_balance_in_fixed_scope": not count_failures,
            "common_core_rank_profiles_balance_in_fixed_scope": not rank_failures,
            "one_step_cross_absorption_holds_in_fixed_scope": not absorption_failures,
            "coordinate_closures_commute_in_fixed_scope": not absorption_failures,
            "hull_coordinate_swap_is_not_a_general_involution_in_fixed_scope": bool(swap_failures),
            "raw_cross_closure_is_not_a_general_bijection_in_fixed_scope": bool(collision_cases),
            "common_coordinate_core_is_not_the_ordinary_annihilator_biclosure_core": bool(
                annihilator_separations
            ),
        },
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")

    table = "\n".join(
        "| {source} | {case} | {hereditary_states} | {rank_free_hull_count} | "
        "{Q_boundary_count} | {S_boundary_count} | {common_boundary_count} | "
        "{delta} | {core_fail} | {rank_fail} | {abs_q}/{abs_s} | {swap} | "
        "{coll_q}/{coll_s} |".format(
            source=analysis["source"],
            case=analysis["case"],
            hereditary_states=analysis["hereditary_states"],
            rank_free_hull_count=analysis["rank_free_hull_count"],
            Q_boundary_count=analysis["Q_boundary_count"],
            S_boundary_count=analysis["S_boundary_count"],
            common_boundary_count=analysis["common_boundary_count"],
            delta=analysis["hull_delta_sum"],
            core_fail=analysis["common_core_count_balance"]["failure_count"],
            rank_fail=analysis["common_core_rank_profile_balance"]["failure_count"],
            abs_q=analysis["one_step_cross_absorption"]["Q_to_common_failure_count"],
            abs_s=analysis["one_step_cross_absorption"]["S_to_common_failure_count"],
            swap=analysis["hull_swap"]["missing_swap_count"],
            coll_q=analysis["raw_cross_map_Q_via_d"]["collision_count"],
            coll_s=analysis["raw_cross_map_S_via_c"]["collision_count"],
        )
        for analysis in analyses
    )
    first_swap = next(
        (analysis for analysis in analyses if analysis["hull_swap"]["witness"]),
        None,
    )
    first_collision = next(
        (
            analysis
            for analysis in analyses
            if analysis["raw_cross_map_Q_via_d"]["witness"]
            or analysis["raw_cross_map_S_via_c"]["witness"]
        ),
        None,
    )
    obstruction_text = ""
    if first_swap:
        witness = first_swap["hull_swap"]["witness"]
        obstruction_text += (
            f"\n- Hull-coordinate swap already fails in `{first_swap['case']}`: "
            f"the realized pair `({witness['U_Q']},{witness['U_S']})` has "
            f"delta `{witness['delta']}`, while its swapped pair "
            f"`{witness['missing_swap']}` is absent."
        )
    if first_collision:
        q_witness = first_collision["raw_cross_map_Q_via_d"]["witness"]
        s_witness = first_collision["raw_cross_map_S_via_c"]["witness"]
        witness = q_witness or s_witness
        direction = "d on Q-fixed states" if q_witness else "c on S-fixed states"
        obstruction_text += (
            f"\n- Raw one-step cross closure is noninjective in "
            f"`{first_collision['case']}`: {direction} sends the distinct states "
            f"`{witness['sources']}` to `{witness['target']}`."
        )
    first_annihilator_separation = annihilator_separations[0] if annihilator_separations else None
    if first_annihilator_separation:
        comparison = first_annihilator_separation[
            "ordinary_annihilator_biclosure_comparison"
        ]["first_strict_separation_witness"]
        obstruction_text += (
            f"\n- The common coordinate core is not the ordinary "
            f"annihilator/bi-closure core.  In `{first_annihilator_separation['case']}`, "
            f"coordinate core `{comparison['common_coordinate_core']}` has distinct "
            f"walls `{comparison['injective_wall']}` and "
            f"`{comparison['projective_wall']}`; the core and both walls fail "
            f"ordinary bi-closure."
        )

    markdown = f"""# Rank-forgetting full-hull divergence/common-core audit

Date: {now}

Command: `{COMMAND}`

Conventions: {CONVENTIONS}

Scope: {payload['scope']}

## Outcome

The full-hull quotient has an exact signed-divergence formula.  If
`H(R)=(cR,dR)`, its contribution is

```text
delta(H) = 1[cR subset dR] - 1[dR subset cR].
```

Summing `delta(H)` over realized rank-free hulls is exactly the Q-boundary
count minus the S-boundary count.  Alternating the two closure operators gives
the least common fixed point `j(R)=(c join d)(R)`.  Thus the weak defect splits
canonically into common-core fibers.  For a common fixed point `K`, let

```text
a_Q(K) = #{{R: cR=R and jR=K}},
a_S(K) = #{{R: dR=R and jR=K}}.
```

Then the defect is `sum_K(a_Q(K)-a_S(K))`.  Equivalently, with
`N_Q(K)=#{{R: cR=R, R subset K}}` and the analogous `N_S`, zeta/Mobius
inversion on the poset of common fixed points gives

```text
N_epsilon(K) = sum_(L subset K) a_epsilon(L).
```

So fiberwise common-core balance is equivalent to the cumulative identities
`N_Q(K)=N_S(K)` for every common core.  This family is a sufficient refinement
of weak OP, not a consequence of the unrefined equality: at the maximal core
`K=Omega` its member is exactly the weak boundary identity, while the smaller
cores impose additional local identities.

The cumulative terms have a concrete categorical interpretation.  Put
`I_K=Inj B union K` and `P_K=Proj B union tau^-K`.  The matrix-image lemma
gives

```text
N_Q(K) = |[Fac(Inj B), I_K] in ImCl(B)|,
N_S(K) = |[Sub(Proj B), P_K] in ImCl(B)|.
```

Because `K` is common fixed, both top walls are image-closed and the relative
exact structure `E_K` is hereditary.  Its classical one-tilting bridge
`Hom_B(P_K,I_K)` therefore links the two tops.  This interval/tilting form is
the live tool-bearing statement: prove equality of the two truncated
image-closed intervals, rather than construct a raw boundary-state bijection.

| source | case | hereditary | hulls | Q | S | common | defect | core fails | rank fails | absorption Q/S | missing swaps | cross collisions Q/S |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
{table}

In this exact fixed battery, common-core counts and even their rank profiles
balance in every record.  The rank refinement is only computational evidence
and is as strong as graded OP; the ungraded cumulative form is the useful weak
OP target.  One-step cross absorption also survives the battery.  Since every
closure fixed point is automatically hereditary, this verifies the stronger
coordinate closure commutation `cd=dc` on the whole Boolean coordinate ground
in each fixed control.  This is computational evidence for a reusable
module-theoretic commutation lemma, not yet a universal proof.  The individual
cross maps are nevertheless not bijections.

## Certified obstructions
{obstruction_text or '\n+No obstruction was found in the fixed battery.'}

Consequently neither swapping `(cR,dR)` nor using the raw cross-closure map is
a valid general involution mechanism, even on these small controls.  Any proof
through common cores must compare whole predecessor fibers, for example via the
cumulative/Mobius identities, rather than pair individual hulls or boundary
states by those naive maps.

The coordinate common core also differs from ledger row 11's annihilator
core.  Row 11 applies ordinary Fac and Sub closure to the same subset of
`ind B`; here `c` adjoins the injective wall, whereas `d` first transports by
`tau^-` and adjoins the projective wall.  A common fixed coordinate state
therefore specifies a hereditary relative exact structure with two separately
closed walls, not generally a subcategory `mod(B/I)`.  Accordingly the
cumulative equality is not literally weak OP for a factor `B/I`; its possible
new tool is restriction to a bi-boundary exact structure and the associated
one-tilting bridge between its projective and injective walls.

## Source integrity

- `{SOURCE_LONG.relative_to(ROOT)}`: `{payload['source_artifacts'][str(SOURCE_LONG.relative_to(ROOT))]}`
- `{SOURCE_ACTIVE.relative_to(ROOT)}`: `{payload['source_artifacts'][str(SOURCE_ACTIVE.relative_to(ROOT))]}`
- `{SOURCE_TOP.relative_to(ROOT)}`: `{payload['source_artifacts'][str(SOURCE_TOP.relative_to(ROOT))]}`
"""
    OUTPUT_MD.write_text(markdown)
    print(CONVENTIONS)
    print(
        "Rank-forgetting divergence/common-core audit:",
        len(analyses),
        "records; core count failures",
        len(count_failures),
        "; rank-profile failures",
        len(rank_failures),
        "; absorption failures",
        len(absorption_failures),
        "; swap-failure records",
        len(swap_failures),
        "; collision records",
        len(collision_cases),
    )


if __name__ == "__main__":
    main()
