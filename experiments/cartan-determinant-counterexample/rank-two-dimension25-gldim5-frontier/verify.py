#!/usr/bin/env python3
"""Verify the complete numerical D25 gldim<=5 frontier."""

from __future__ import annotations

import argparse
import itertools
import json
import platform
import shlex
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    all_relation_overlap_product_capacity_terms,
    bipartite_window_overlap_violations,
    canonical_rank_two_profile,
    necessary_bipartite_layer_profiles,
    odd_relation_overlap_product_capacity_terms,
    opposite_bipartite_layers,
)
from lib.cartan_search import (  # noqa: E402
    BettiUpperBound,
    FinitePdFiltrationSystem,
    build_finite_pd_filtration_system,
    couple_ext_transpose_filtration_systems,
    matrix_transpose,
    solve_filtration_system_cbc,
    solve_filtration_system_glpk,
    with_betti_upper_bounds,
)


CENSUS = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension25-gldim4-terminal-tail.json"
)
SYSTEM_KEYS = tuple(
    (side, simple)
    for side in ("left", "right")
    for simple in range(2)
)
TERMINAL_DEGREES = tuple(range(1, 6))

Pair = tuple[int, int]
Matrix = tuple[tuple[int, int], tuple[int, int]]
Layers = tuple[Pair, ...]
Profile = tuple[Matrix, Pair, Layers]
EXPECTED_SURVIVORS = {
    "D25-S12-(2,2)-P2": {
        "cartan": ((5, 4), (9, 7)),
        "arrow_pair": (2, 2),
        "source_layers": (
            (2, 2),
            (2, 2),
            (3, 1),
            (2, 2),
            (4, 1),
            (0, 2),
        ),
        "terminal_degrees": (5, 4, 5, 4),
    },
    "D25-S14-(3,1)-P5": {
        "cartan": ((5, 4), (9, 7)),
        "arrow_pair": (3, 1),
        "source_layers": (
            (3, 1),
            (1, 2),
            (2, 1),
            (1, 2),
            (2, 1),
            (1, 2),
            (2, 1),
            (1, 0),
        ),
        "terminal_degrees": (4, 5, 4, 5),
    },
    "D25-S14-(3,1)-P18": {
        "cartan": ((5, 4), (9, 7)),
        "arrow_pair": (3, 1),
        "source_layers": (
            (3, 1),
            (1, 3),
            (3, 1),
            (1, 2),
            (2, 1),
            (1, 1),
            (1, 1),
            (1, 0),
        ),
        "terminal_degrees": (4, 5, 4, 5),
    },
    "D25-S15-(3,2)-P79": {
        "cartan": ((5, 4), (9, 7)),
        "arrow_pair": (3, 2),
        "source_layers": (
            (3, 2),
            (2, 4),
            (4, 1),
            (1, 2),
            (2, 1),
            (1, 0),
        ),
        "terminal_degrees": (4, 5, 4, 5),
    },
    "D25-S15-(3,2)-P96": {
        "cartan": ((5, 4), (9, 7)),
        "arrow_pair": (3, 2),
        "source_layers": (
            (3, 2),
            (2, 5),
            (5, 1),
            (1, 1),
            (1, 1),
            (1, 0),
        ),
        "terminal_degrees": (4, 5, 4, 5),
    },
    "D25-S20-(5,1)-P67": {
        "cartan": ((5, 4), (9, 7)),
        "arrow_pair": (5, 1),
        "source_layers": (
            (5, 1),
            (3, 3),
            (3, 2),
            (1, 2),
            (1, 1),
            (0, 1),
        ),
        "terminal_degrees": (5, 4, 5, 4),
    },
}


def trim_zero_tail(layers: Layers) -> Layers:
    answer = list(layers)
    while answer and answer[-1] == (0, 0):
        answer.pop()
    if not answer:
        raise AssertionError("profile lost its arrow layer")
    return tuple(answer)


def pair_layers_to_matrices(source_layers: Layers):
    matrices = []
    for degree, pair in enumerate(source_layers, start=1):
        matrix = [[0, 0], [0, 0]]
        for source, dimension in enumerate(pair):
            target = (source + degree) % 2
            matrix[target][source] = dimension
        matrices.append(tuple(tuple(row) for row in matrix))
    return tuple(matrices)


def decoded_pair(values) -> Pair:
    return tuple(values)  # type: ignore[return-value]


def decoded_matrix(values) -> Matrix:
    return tuple(tuple(row) for row in values)  # type: ignore[return-value]


def load_frontier():
    source = json.loads(CENSUS.read_text())
    if source["schema"] != "rank-two-dimension25-gldim4-terminal-tail-v1":
        raise AssertionError("unexpected canonical D25 census schema")
    if source["profile_census"]["profiles_over_normalized_states"] != 1_345:
        raise AssertionError("canonical normalized-state count changed")
    if source["profile_census"]["full_profile_orbits"] != 1_299:
        raise AssertionError("canonical profile-orbit count changed")

    state_index = {}
    state_keys = []
    raw_by_state: dict[int, list[Profile]] = {}
    representatives: set[Profile] = set()
    for index, state in enumerate(source["states"], start=1):
        cartan = decoded_matrix(state["cartan"])
        arrows = decoded_pair(state["arrow_pair"])
        state_keys.append((cartan, arrows))
        state_index[cartan, arrows] = index
        raw_rows = []
        for row in state["profiles"]:
            layers = trim_zero_tail(
                tuple(decoded_pair(layer) for layer in row["layers"])
            )
            raw = (cartan, arrows, layers)
            raw_rows.append(raw)
            representatives.add(
                canonical_rank_two_profile(cartan, arrows, layers)
            )
        if len(raw_rows) != state["profile_count"]:
            raise AssertionError("canonical state profile count changed")
        raw_by_state[index] = raw_rows
    if state_keys != sorted(state_keys) or len(set(state_keys)) != len(
        state_keys
    ):
        raise AssertionError("canonical state order is unstable")

    if len(representatives) != 1_299:
        raise AssertionError(
            f"deduplication produced {len(representatives)} profile orbits"
        )
    grouped: dict[int, list[Profile]] = {
        index: [] for index in range(1, len(source["states"]) + 1)
    }
    for representative in sorted(representatives):
        key = representative[:2]
        if key not in state_index:
            raise AssertionError("canonical profile escaped canonical state set")
        grouped[state_index[key]].append(representative)

    rows = []
    for index in sorted(grouped):
        for profile_index, profile in enumerate(grouped[index], start=1):
            cartan, arrows, layers = profile
            rows.append(
                {
                    "label": (
                        f"D25-S{index:02d}-({arrows[0]},{arrows[1]})"
                        f"-P{profile_index}"
                    ),
                    "state_index": index,
                    "profile_index": profile_index,
                    "cartan": cartan,
                    "arrow_pair": arrows,
                    "source_layers": layers,
                }
            )
    if len(rows) != 1_299:
        raise AssertionError("profile row count changed")
    return source, raw_by_state, rows


def generation_check(source, raw_by_state, state_index: int):
    state = source["states"][state_index - 1]
    cartan = decoded_matrix(state["cartan"])
    arrows = decoded_pair(state["arrow_pair"])
    started = time.monotonic()
    generated = necessary_bipartite_layer_profiles(
        diagonal_radical_dimensions=(
            cartan[0][0] - 1,
            cartan[1][1] - 1,
        ),
        off_diagonal_dimensions=(cartan[1][0], cartan[0][1]),
        arrow_counts=arrows,
        radical_cap=state["radical_cap"],
        required_nonzero_degrees=(4,),
    )
    seconds = time.monotonic() - started
    generated_layers = {profile.layers for profile in generated}
    recorded_layers = {
        tuple(decoded_pair(layer) for layer in row["layers"])
        for row in state["profiles"]
    }
    if generated_layers != recorded_layers:
        raise AssertionError("representative regeneration disagrees with census")
    if len(raw_by_state[state_index]) != len(generated):
        raise AssertionError("trimmed and padded state counts disagree")
    return {
        "state_index": state_index,
        "cartan": [list(row) for row in cartan],
        "arrow_pair": list(arrows),
        "radical_cap": state["radical_cap"],
        "profiles": len(generated),
        "seconds": seconds,
        "canonical_recorded_seconds": state["wall_seconds"],
    }


def relation_capacity(source_layers: Layers):
    capacity = [[0, 0], [0, 0]]
    terms = all_relation_overlap_product_capacity_terms(source_layers)
    for term in terms:
        for source in range(2):
            target = (source + term.relation_degree) % 2
            value = term.upper_bounds[source]
            if value >= 0:
                capacity[source][target] += value
    return (
        tuple(tuple(row) for row in capacity),
        all(term.profile_feasible for term in terms),
    )


def odd_relation_capacity(source_layers: Layers):
    try:
        terms = odd_relation_overlap_product_capacity_terms(source_layers)
    except ValueError:
        return (0, 0), False
    return (
        tuple(
            sum(term.upper_bounds[source] for term in terms)
            for source in range(2)
        ),
        all(term.profile_feasible for term in terms),
    )


def with_overlap_capacities(
    system: FinitePdFiltrationSystem,
    *,
    simple: int,
    all_degree_capacity: Matrix,
    odd_capacity: Pair,
) -> FinitePdFiltrationSystem:
    other = 1 - simple
    bounds = [
        BettiUpperBound(
            name=f"b2_{other}_odd_overlap_capacity",
            degree=2,
            vertex=other,
            upper=odd_capacity[simple],
        )
    ]
    for target in range(2):
        bounds.append(
            BettiUpperBound(
                name=f"b2_{target}_all_degree_overlap_capacity",
                degree=2,
                vertex=target,
                upper=all_degree_capacity[simple][target],
            )
        )
    return with_betti_upper_bounds(system, bounds)


def side_data(profile, side: str):
    cartan = profile["cartan"]
    arrows_pair = profile["arrow_pair"]
    arrows: Matrix = ((0, arrows_pair[0]), (arrows_pair[1], 0))
    layers = pair_layers_to_matrices(profile["source_layers"])
    if side == "left":
        return cartan, arrows, layers
    if side == "right":
        return (
            matrix_transpose(cartan),
            matrix_transpose(arrows),
            tuple(matrix_transpose(layer) for layer in layers),
        )
    raise ValueError(side)


class SolverAudit:
    def __init__(self, cbc_checks: int):
        self.cbc_budget = cbc_checks
        self.calls = 0
        self.glpk_seconds = 0.0
        self.cbc_checks = 0
        self.cbc_seconds = 0.0
        self.statuses: Counter[str] = Counter()

    def solve(self, system, *, force_cbc: bool = False):
        result = solve_filtration_system_glpk(system)
        self.calls += 1
        self.glpk_seconds += result.seconds
        self.statuses[result.status] += 1
        if force_cbc or self.cbc_checks < self.cbc_budget:
            cbc = solve_filtration_system_cbc(system)
            self.cbc_checks += 1
            self.cbc_seconds += cbc.seconds
            if cbc.status != result.status:
                raise AssertionError("GLPK/CBC status mismatch")
        return result

    def to_dict(self):
        return {
            "glpk_calls": self.calls,
            "glpk_statuses": dict(sorted(self.statuses.items())),
            "glpk_seconds": self.glpk_seconds,
            "cbc_spot_checks": self.cbc_checks,
            "cbc_seconds": self.cbc_seconds,
        }


def candidate_terminal_combinations(choices):
    combinations = []
    for degrees in itertools.product(*(choices[key] for key in SYSTEM_KEYS)):
        degree_map = dict(zip(SYSTEM_KEYS, degrees, strict=True))
        # Claim 102 already closes D25 at gldim <= 4.  A candidate in this
        # box must therefore have global dimension exactly five on both sides.
        if max(degree_map["left", simple] for simple in range(2)) != 5:
            continue
        if max(degree_map["right", simple] for simple in range(2)) != 5:
            continue
        combinations.append(degrees)
    return combinations


def run_state_sample(
    profiles,
    *,
    state_index: int | None,
    labels: set[str] | None,
    profile_limit: int | None,
    coupling_budget: int,
    cbc_checks: int,
    exhaust_coupling: bool,
    audit_all_coupled: bool,
):
    selected = (
        list(profiles)
        if state_index is None
        else [
            profile
            for profile in profiles
            if profile["state_index"] == state_index
        ]
    )
    if labels is not None:
        selected = [
            profile for profile in selected if profile["label"] in labels
        ]
        found = {profile["label"] for profile in selected}
        if found != labels:
            raise ValueError(f"unknown --label values: {sorted(labels - found)}")
    if profile_limit is not None:
        selected = selected[:profile_limit]
    audit = SolverAudit(cbc_checks)
    started = time.monotonic()
    structural_counts: Counter[str] = Counter()
    individual_counts: Counter[str] = Counter()
    prepared = []
    total_individual_systems = 0

    for row_index, profile in enumerate(selected, start=1):
        if row_index % 50 == 0:
            print(
                f"[individual {row_index}/{len(selected)}] "
                f"solver calls={audit.calls}, coupling profiles={len(prepared)}",
                flush=True,
            )
        source_layers = {
            "left": profile["source_layers"],
            "right": opposite_bipartite_layers(profile["source_layers"]),
        }
        capacities = {}
        odd_capacities = {}
        structural = True
        odd_structural = True
        window_clear = True
        for side, layers in source_layers.items():
            capacity, side_structural = relation_capacity(layers)
            capacities[side] = capacity
            structural &= side_structural
            odd_capacity, side_odd_structural = odd_relation_capacity(layers)
            odd_capacities[side] = odd_capacity
            odd_structural &= side_odd_structural
            window_clear &= not bipartite_window_overlap_violations(layers)
        if not structural:
            structural_counts["all_degree_capacity_impossible"] += 1
            continue
        if not odd_structural:
            structural_counts["odd_capacity_impossible"] += 1
            continue
        if not window_clear:
            structural_counts["window_overlap_impossible"] += 1
            continue
        structural_counts["entered_filtration"] += 1

        choices = {}
        systems = {}
        profile_preinfeasible = 0
        for side, simple in SYSTEM_KEYS:
            degrees = []
            for terminal_degree in TERMINAL_DEGREES:
                cartan, arrows, layers = side_data(profile, side)
                system = build_finite_pd_filtration_system(
                    cartan=cartan,
                    arrows=arrows,
                    layers=layers,
                    simple=simple,
                    terminal_degree=terminal_degree,
                )
                if system is None:
                    profile_preinfeasible += 1
                    continue
                enriched = with_overlap_capacities(
                    system,
                    simple=simple,
                    all_degree_capacity=capacities[side],
                    odd_capacity=odd_capacities[side],
                )
                total_individual_systems += 1
                result = audit.solve(enriched)
                if result.status == "feasible":
                    degrees.append(terminal_degree)
                    systems[side, simple, terminal_degree] = enriched
            choices[side, simple] = tuple(degrees)

        if profile_preinfeasible:
            individual_counts["preinfeasible_systems"] += profile_preinfeasible
        if any(not choices[key] for key in SYSTEM_KEYS):
            individual_counts["profile_excluded"] += 1
            continue
        combinations = candidate_terminal_combinations(choices)
        if not combinations:
            individual_counts["profile_excluded_by_exactly_five"] += 1
            continue
        individual_counts["profile_entered_coupling"] += 1
        individual_counts["candidate_combinations"] += len(combinations)
        prepared.append(
            {
                "profile": profile,
                "choices": choices,
                "systems": systems,
                "combinations": combinations,
            }
        )
        if row_index % 10 == 0 or row_index == len(selected):
            print(
                f"[individual {row_index}/{len(selected)}] "
                f"solver calls={audit.calls}, coupling profiles={len(prepared)}",
                flush=True,
            )

    individual_seconds = time.monotonic() - started

    coupling_started = time.monotonic()
    coupled_calls = 0
    coupled_statuses: Counter[str] = Counter()
    coupled_profile_statuses: Counter[str] = Counter()
    coupled_rows = []
    for entry in prepared:
        profile = entry["profile"]
        tested = 0
        feasible_degrees = []
        for degrees in entry["combinations"]:
            if coupled_calls >= coupling_budget:
                break
            parts = {
                key: entry["systems"][key[0], key[1], degree]
                for key, degree in zip(SYSTEM_KEYS, degrees, strict=True)
            }
            coupled = couple_ext_transpose_filtration_systems(parts)
            result = audit.solve(coupled, force_cbc=audit_all_coupled)
            coupled_calls += 1
            tested += 1
            coupled_statuses[result.status] += 1
            if result.status == "feasible":
                feasible_degrees.append(degrees)
                if not exhaust_coupling:
                    break
        complete = (
            tested == len(entry["combinations"])
            or bool(feasible_degrees) and not exhaust_coupling
        )
        if feasible_degrees:
            status = "numerical_survivor"
        elif complete:
            status = "excluded_by_ext_transpose"
        else:
            status = "coupling_budget_exhausted"
        coupled_profile_statuses[status] += 1
        coupled_rows.append(
            {
                "label": profile["label"],
                "profile": {
                    "state_index": profile["state_index"],
                    "profile_index": profile["profile_index"],
                    "cartan": profile["cartan"],
                    "arrow_pair": profile["arrow_pair"],
                    "source_layers": profile["source_layers"],
                },
                "candidate_combinations": len(entry["combinations"]),
                "tested_combinations": tested,
                "status": status,
                "feasible_terminal_degrees": (
                    None
                    if not feasible_degrees
                    else {
                        f"{side}_S{simple}": degree
                        for (side, simple), degree in zip(
                            SYSTEM_KEYS,
                            feasible_degrees[0],
                            strict=True,
                        )
                    }
                ),
                "feasible_terminal_degree_combinations": [
                    {
                        f"{side}_S{simple}": degree
                        for (side, simple), degree in zip(
                            SYSTEM_KEYS,
                            degrees,
                            strict=True,
                        )
                    }
                    for degrees in feasible_degrees
                ],
            }
        )
        if coupled_calls >= coupling_budget:
            break

    coupling_seconds = time.monotonic() - coupling_started
    unresolved_prepared = len(prepared) - len(coupled_rows)
    if unresolved_prepared:
        coupled_profile_statuses["not_reached_by_coupling_budget"] += (
            unresolved_prepared
        )
    elapsed = time.monotonic() - started
    return {
        "state_index": state_index,
        "selected_profiles": len(selected),
        "structural_profile_counts": dict(sorted(structural_counts.items())),
        "individual_counts": dict(sorted(individual_counts.items())),
        "individual_nonpreinfeasible_systems": total_individual_systems,
        "individual_seconds": individual_seconds,
        "coupling_budget": coupling_budget,
        "coupled_calls": coupled_calls,
        "coupled_statuses": dict(sorted(coupled_statuses.items())),
        "coupled_profile_statuses": dict(
            sorted(coupled_profile_statuses.items())
        ),
        "coupling_seconds": coupling_seconds,
        "elapsed_seconds": elapsed,
        "solver_audit": audit.to_dict(),
        "coupled_rows": coupled_rows,
    }


def assert_canonical_output(output) -> None:
    sample = output["sample"]
    assert sample["selected_profiles"] == 1_299
    assert sample["structural_profile_counts"] == {
        "all_degree_capacity_impossible": 455,
        "entered_filtration": 745,
        "window_overlap_impossible": 99,
    }
    assert sample["individual_counts"] == {
        "candidate_combinations": 120,
        "preinfeasible_systems": 2_980,
        "profile_entered_coupling": 50,
        "profile_excluded": 695,
    }
    assert sample["individual_nonpreinfeasible_systems"] == 11_920
    assert sample["coupled_calls"] == 120
    assert sample["coupled_statuses"] == {
        "feasible": 6,
        "infeasible": 114,
    }
    assert sample["coupled_profile_statuses"] == {
        "excluded_by_ext_transpose": 44,
        "numerical_survivor": 6,
    }
    assert sample["solver_audit"]["glpk_calls"] == 12_040
    assert sample["solver_audit"]["cbc_spot_checks"] == 140
    rows = {
        row["label"]: row
        for row in sample["coupled_rows"]
        if row["status"] == "numerical_survivor"
    }
    assert set(rows) == set(EXPECTED_SURVIVORS)
    for label, expected in EXPECTED_SURVIVORS.items():
        row = rows[label]
        profile = row["profile"]
        assert decoded_matrix(profile["cartan"]) == expected["cartan"]
        assert tuple(profile["arrow_pair"]) == expected["arrow_pair"]
        assert tuple(map(tuple, profile["source_layers"])) == expected[
            "source_layers"
        ]
        feasible = row["feasible_terminal_degree_combinations"]
        assert len(feasible) == 1
        assert tuple(
            feasible[0][f"{side}_S{simple}"]
            for side, simple in SYSTEM_KEYS
        ) == expected["terminal_degrees"]
        assert row["tested_combinations"] == row["candidate_combinations"]
    assert all(
        row["tested_combinations"] == row["candidate_combinations"]
        for row in sample["coupled_rows"]
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-index", type=int, default=15)
    parser.add_argument("--all-states", action="store_true")
    parser.add_argument("--label", action="append")
    parser.add_argument("--profile-limit", type=int)
    parser.add_argument("--coupling-budget", type=int, default=1_000)
    parser.add_argument("--cbc-checks", type=int, default=12)
    parser.add_argument("--exhaust-coupling", action="store_true")
    parser.add_argument("--audit-all-coupled", action="store_true")
    parser.add_argument("--skip-generation-check", action="store_true")
    parser.add_argument("--generation-only", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not args.all_states and args.state_index not in range(1, 32):
        raise ValueError("--state-index must lie in 1..31")
    if args.profile_limit is not None and args.profile_limit <= 0:
        raise ValueError("--profile-limit must be positive")
    if args.coupling_budget < 0 or args.cbc_checks < 0:
        raise ValueError("budgets must be nonnegative")

    source, raw_by_state, profiles = load_frontier()
    generation = None
    if not args.skip_generation_check and not args.all_states:
        generation = generation_check(source, raw_by_state, args.state_index)
        print(json.dumps({"generation_check": generation}, indent=2), flush=True)
    elif not args.skip_generation_check:
        raise ValueError("--all-states requires --skip-generation-check")

    sample = None
    if not args.generation_only:
        sample = run_state_sample(
            profiles,
            state_index=None if args.all_states else args.state_index,
            labels=None if args.label is None else set(args.label),
            profile_limit=args.profile_limit,
            coupling_budget=args.coupling_budget,
            cbc_checks=args.cbc_checks,
            exhaust_coupling=args.exhaust_coupling,
            audit_all_coupled=args.audit_all_coupled,
        )
    canonical = (
        args.all_states
        and args.label is None
        and args.profile_limit is None
        and args.exhaust_coupling
        and args.audit_all_coupled
        and args.skip_generation_check
        and not args.generation_only
        and args.coupling_budget >= 120
    )
    output = {
        "schema": "rank-two-dimension25-gldim5-frontier-v1",
        "status": (
            "verified-computationally" if canonical else "exploratory"
        ),
        "run_date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": "uv run python " + shlex.join(sys.argv),
        "scope": {
            "field": "arbitrary-field numerical necessity",
            "dimension": 25,
            "determinant": -1,
            "global_dimension_bound": 5,
            "profile_source": str(CENSUS.relative_to(ROOT)),
            "canonical_profile_orbits": len(profiles),
            "sample_state": "all" if args.all_states else args.state_index,
            "profile_limit": args.profile_limit,
            "labels": args.label,
        },
        "software": {
            "python": platform.python_version(),
            "glpk": "5.0",
            "cbc": "2.10.7",
        },
        "generation_check": generation,
        "sample": sample,
    }
    if canonical:
        assert_canonical_output(output)
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "scope": output["scope"],
                "generation_check": generation,
                "sample_summary": (
                    None
                    if sample is None
                    else {
                        key: value
                        for key, value in sample.items()
                        if key != "coupled_rows"
                    }
                ),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
