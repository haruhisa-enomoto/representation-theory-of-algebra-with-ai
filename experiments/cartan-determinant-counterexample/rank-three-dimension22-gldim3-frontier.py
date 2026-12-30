#!/usr/bin/env python3
"""Close the rank-three dimension-22 global-dimension-three frontier."""

from __future__ import annotations

import argparse
import collections
import gc
import json
import platform
import resource
import sys
import time
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    gldim_three_terminal_relay_side_screen,
    gldim_three_terminal_tail_profile_screen,
)
from lib.cartan_search.rank_three_frontier import (  # noqa: E402
    rank_three_gldim_three_pair_frontier,
    rank_three_gldim_three_profile_frontier,
)


EXPECTED_PAIR_CENSUS = {
    "dimension": 22,
    "cartan_compositions": 2_220_075,
    "det_minus_one_labeled_cartans": 16_146,
    "strongly_connected_labeled_pairs": 3_664_848,
    "nonnegative_syzygy_labeled_pairs": 1_097_046,
    "j3_capacity_labeled_pairs": 943_206,
    "pair_frontier_cartan_orbits": 743,
    "pair_orbits": 78_782,
    "pair_orbit_size_distribution": {"6": 363, "12": 78_419},
}
EXPECTED_PROFILE_CENSUS = {
    "pair_representatives": 78_782,
    "fixed_pair_profile_occurrences": 651_537,
    "fixed_pair_status_counts": {
        "left_betti_capacity": 640_556,
        "left_maximal_loewy": 8_795,
        "not_excluded": 1_505,
        "right_maximal_loewy": 681,
    },
    "labeled_profile_checksum": 7_782_798,
    "profile_orbits": 650_120,
    "profile_orbit_size_distribution": {6: 3_107, 12: 647_013},
    "survivor_profile_orbits": 1_498,
    "survivor_pair_orbits": 506,
}
EXPECTED_DEPTH_ONE_STATUSES = {
    "left_terminal_tail": 1_223,
    "not_excluded": 151,
    "right_terminal_tail": 124,
}
EXPECTED_RELAY_PROFILE_STATUSES = {
    "q2_peirce_injection": 201,
    "terminal_all_depth": 1_297,
}
EXPECTED_RELAY_SIMPLE_OCCURRENCES = {
    "q2_peirce_injection": 2_360,
    "terminal_all_depth": 1_605,
}
EXPECTED_RELAY_ROUTE_SETS = {
    "q2_peirce_injection": 85,
    "q2_peirce_injection:q2_peirce_injection": 116,
    "q2_peirce_injection:q2_peirce_injection:terminal_all_depth": 753,
    "q2_peirce_injection:terminal_all_depth": 236,
    "q2_peirce_injection:terminal_all_depth:terminal_all_depth": 301,
    "terminal_all_depth:terminal_all_depth": 7,
}


def matrix_rows(matrix):
    return [list(row) for row in matrix]


def profile_row(profile):
    cartan, arrows, layers = profile
    return {
        "cartan": matrix_rows(cartan),
        "arrows": matrix_rows(arrows),
        "layers": [matrix_rows(layer) for layer in layers],
        "arrow_count": sum(value for row in arrows for value in row),
    }


def frontier_summary(profiles):
    pairs = {(cartan, arrows) for cartan, arrows, _layers in profiles}
    cartans = {cartan for cartan, _arrows in pairs}
    return {
        "profiles": len(profiles),
        "pairs": len(pairs),
        "cartans": len(cartans),
        "arrow_count_distribution": dict(
            sorted(
                collections.Counter(
                    sum(value for row in arrows for value in row)
                    for _cartan, arrows, _layers in profiles
                ).items()
            )
        ),
    }


def compact_relay_failure(screen):
    return {
        "simple_index": screen.simple_index,
        "status": screen.status,
        "lower_betti_two": list(screen.lower_betti_two),
        "lower_betti_three": list(screen.lower_betti_three),
        "tested_unit_vertices": list(screen.tested_unit_vertices),
        "witness": (
            None if screen.witness is None else screen.witness.to_dict()
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--strata", type=int, default=8)
    args = parser.parse_args()
    if args.strata <= 0:
        raise ValueError("--strata must be positive")

    started_at = datetime.now().astimezone().isoformat(timespec="seconds")
    total_started = time.perf_counter()

    pair_started = time.perf_counter()
    pair_frontier = rank_three_gldim_three_pair_frontier(22)
    pair_seconds = time.perf_counter() - pair_started
    pair_census = pair_frontier.census_dict()
    if pair_census != EXPECTED_PAIR_CENSUS:
        raise RuntimeError("the exact dimension-22 pair census changed")
    pair_representatives = pair_frontier.representatives
    del pair_frontier
    gc.collect()
    print(
        json.dumps(
            {
                "stage": "pair_frontier",
                "pair_orbits": len(pair_representatives),
                "runtime_seconds": pair_seconds,
            }
        ),
        flush=True,
    )

    fixed_statuses = collections.Counter()
    orbit_sizes = collections.Counter()
    old_survivors = set()
    stratum_rows = []
    profile_started = time.perf_counter()
    for residue in range(args.strata):
        stratum_started = time.perf_counter()
        pairs = pair_representatives[residue :: args.strata]
        frontier = rank_three_gldim_three_profile_frontier(pairs)
        census = frontier.census_dict()
        fixed_statuses.update(dict(frontier.fixed_pair_status_counts))
        orbit_sizes.update(dict(frontier.profile_orbit_size_distribution))
        previous = len(old_survivors)
        old_survivors.update(frontier.surviving_profiles)
        if len(old_survivors) - previous != len(frontier.surviving_profiles):
            raise RuntimeError("a profile orbit appeared in two pair strata")
        row = {
            "residue": residue,
            "modulus": args.strata,
            **census,
            "runtime_seconds": time.perf_counter() - stratum_started,
        }
        stratum_rows.append(row)
        print(
            json.dumps(
                {
                    "stage": "profile_stratum",
                    "residue": residue,
                    "profile_orbits": census["profile_orbits"],
                    "old_survivors": census["survivor_profile_orbits"],
                    "runtime_seconds": row["runtime_seconds"],
                }
            ),
            flush=True,
        )
        del frontier
        del pairs
        gc.collect()
    profile_seconds = time.perf_counter() - profile_started

    profile_census = {
        "pair_representatives": sum(
            row["pair_representatives"] for row in stratum_rows
        ),
        "fixed_pair_profile_occurrences": sum(
            row["fixed_pair_profile_occurrences"] for row in stratum_rows
        ),
        "fixed_pair_status_counts": dict(sorted(fixed_statuses.items())),
        "labeled_profile_checksum": sum(
            row["labeled_profile_checksum"] for row in stratum_rows
        ),
        "profile_orbits": sum(
            row["profile_orbits"] for row in stratum_rows
        ),
        "profile_orbit_size_distribution": dict(sorted(orbit_sizes.items())),
        "survivor_profile_orbits": len(old_survivors),
        "survivor_pair_orbits": len(
            {
                (cartan, arrows)
                for cartan, arrows, _layers in old_survivors
            }
        ),
    }
    if profile_census != EXPECTED_PROFILE_CENSUS:
        raise RuntimeError("the exact dimension-22 profile census changed")

    depth_one_started = time.perf_counter()
    depth_one_statuses = collections.Counter()
    depth_one_survivors = set()
    relay_profile_statuses = collections.Counter()
    relay_simple_occurrences = collections.Counter()
    relay_route_sets = collections.Counter()
    relay_survivors = []
    survivor_rows = []
    for profile in sorted(old_survivors):
        depth_one = gldim_three_terminal_tail_profile_screen(*profile)
        depth_one_statuses[depth_one.status] += 1
        if depth_one.not_excluded:
            depth_one_survivors.add(profile)

        relay = gldim_three_terminal_relay_side_screen(*profile)
        relay_profile_statuses[relay.status] += 1
        failures = tuple(
            screen
            for screen in relay.simple_screens
            if not screen.not_excluded
        )
        routes = tuple(sorted(screen.status for screen in failures))
        relay_route_sets[":".join(routes)] += 1
        relay_simple_occurrences.update(screen.status for screen in failures)
        if relay.not_excluded:
            relay_survivors.append(profile)
        survivor_rows.append(
            {
                **profile_row(profile),
                "depth_one_status": depth_one.status,
                "left_relay_status": relay.status,
                "left_relay_failures": [
                    compact_relay_failure(screen) for screen in failures
                ],
            }
        )
    relay_seconds = time.perf_counter() - depth_one_started

    if dict(sorted(depth_one_statuses.items())) != EXPECTED_DEPTH_ONE_STATUSES:
        raise RuntimeError("the dimension-22 depth-one partition changed")
    if (
        dict(sorted(relay_profile_statuses.items()))
        != EXPECTED_RELAY_PROFILE_STATUSES
    ):
        raise RuntimeError("the dimension-22 relay profile partition changed")
    if (
        dict(sorted(relay_simple_occurrences.items()))
        != EXPECTED_RELAY_SIMPLE_OCCURRENCES
    ):
        raise RuntimeError("the dimension-22 relay occurrence counts changed")
    if (
        dict(sorted(relay_route_sets.items()))
        != EXPECTED_RELAY_ROUTE_SETS
    ):
        raise RuntimeError("the dimension-22 relay route partition changed")
    if relay_survivors:
        raise RuntimeError("a dimension-22 relay survivor appeared")

    output = {
        "schema": "rank-three-dimension22-gldim3-frontier-v1",
        "hypotheses": {
            "dimension": 22,
            "cartan_determinant": -1,
            "exactly_three_simples": True,
            "split_basic": True,
            "field": "arbitrary",
            "global_dimension_box": "gldim <= 3",
            "pair_scope": "loopless strongly connected Cartan/arrow pairs",
            "symmetry": "six vertex permutations times opposition",
        },
        "conventions": {
            "cartan": "target-simple rows by projective-source columns",
            "arrows": "source rows by target columns",
            "layers": "target rows by projective-source columns",
            "module_side": "left; opposition used only by the old screen",
        },
        "theory": {
            "tail_matrix": "T_p(t,v)=[J^p P_v:S_t], with T_0=C",
            "terminal_injection": (
                "sum_v b3(v)T_p(t,v) <= "
                "sum_v b2(v)T_(p+1)(t,v) for every p,t"
            ),
            "zero_q3_relay": (
                "when b3=0, sum_v b2(v)T_p(t,v) <= "
                "sum_v R(s,v)T_(p+1)(t,v) for every p,t"
            ),
            "exact_feasibility": (
                "coordinatewise monotonicity reduces the Betti box to its "
                "lower vector and, only when b3=0, allowed unit increments"
            ),
        },
        "run": {
            "timestamp_started": started_at,
            "timestamp_finished": datetime.now()
            .astimezone()
            .isoformat(timespec="seconds"),
            "python": platform.python_version(),
            "strata": args.strata,
            "pair_runtime_seconds": pair_seconds,
            "profile_runtime_seconds": profile_seconds,
            "terminal_relay_runtime_seconds": relay_seconds,
            "total_runtime_seconds": time.perf_counter() - total_started,
            "max_rss_kib": resource.getrusage(
                resource.RUSAGE_SELF
            ).ru_maxrss,
            "program": str(Path(__file__).relative_to(ROOT)),
        },
        "pair_census": pair_census,
        "profile_strata": stratum_rows,
        "profile_census": profile_census,
        "depth_one_census": {
            "status_counts": dict(sorted(depth_one_statuses.items())),
            "survivor_frontier": frontier_summary(depth_one_survivors),
        },
        "all_depth_relay_census": {
            "left_profile_status_counts": dict(
                sorted(relay_profile_statuses.items())
            ),
            "left_failed_simple_occurrences": dict(
                sorted(relay_simple_occurrences.items())
            ),
            "left_route_set_counts": dict(sorted(relay_route_sets.items())),
            "survivors": 0,
        },
        "old_screen_survivor_profiles": survivor_rows,
        "conclusion": (
            "every split-basic exactly-three-simple determinant-minus-one "
            "algebra of dimension 22 over any field has global dimension "
            "greater than three"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "stage": "complete",
                "pair_census": pair_census,
                "profile_census": profile_census,
                "depth_one_census": output["depth_one_census"],
                "all_depth_relay_census": output[
                    "all_depth_relay_census"
                ],
                "run": output["run"],
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
