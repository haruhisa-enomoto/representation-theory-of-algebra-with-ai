"""Test literal coordinate transport on exact common-core fibers.

For the commuting coordinate closures

    c(R) = Fac(Inj B union R) intersect Omega,
    d(R) = tau(Sub(Proj B union tau^- R) minus Proj B),

the exact Q-fiber over a common core K consists of the c-fixed R with d(R)=K,
and the exact S-fiber consists of the d-fixed R with c(R)=K.  The established
common-core identities predict equal cardinalities (and, experimentally, equal
rank profiles).  A much stronger pointwise route would identify the two fibers
by a permutation of the ground coordinates in K.

This script tests that route on the shared 23-algebra GF(2) battery and the
reversed lollipop control.  It encodes a fiber as a colored incidence graph
between coordinates and states, so colored graph isomorphism is exactly
isomorphism by a ground-coordinate permutation.  It also records elementary
invariants and Hasse-cover counts for every failed fiber.

Run from the repository root with

    uv run python experiments/op-invariance/common_core_exact_fiber_transport_obstruction.py
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import sys
import time

import networkx as nx


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.faithful_closure import TraceRejectClosureMachine  # noqa: E402
from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle  # noqa: E402
from subcat.nonsb_op_test import iter_bits  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


OUT_JSON = (
    ROOT / "data/op-invariance/common_core_exact_fiber_transport_obstruction.json"
)
OUT_MD = (
    ROOT / "results/op-invariance/common_core_exact_fiber_transport_obstruction.md"
)
COMMAND = (
    "uv run python "
    "experiments/op-invariance/common_core_exact_fiber_transport_obstruction.py"
)
CONVENTIONS = (
    "right modules over GF(2); zero-based module masks; quotient closure uses "
    "traces from direct sums and submodule closure uses joint-kernel rejects; "
    "Omega=ind B-Inj B; c(R)=Fac(Inj B union R) intersect Omega; "
    "d(R)=tau(Sub(Proj B union tau^-R) minus Proj B); exact fibers are grouped "
    "by the common core d(R) on Fix(c) and c(R) on Fix(d)"
)
REVERSED_LOLLIPOP = {
    "vertices": ["1", "2"],
    "arrows": [("a", "2", "1"), ("x", "2", "2")],
    "mono": [["x", "a"], ["x", "x", "x"]],
    "bi": [],
}
CASES = dict(FL1_CASES)
CASES["lollipop_r3_op"] = REVERSED_LOLLIPOP
SOURCE_PATHS = (
    ROOT / "lib/python/subcat/faithful_closure.py",
    ROOT / "lib/python/subcat/faithful_oracle.py",
    ROOT / "lib/python/subcat/qpa_pipeline_lib.py",
)


def mask(vertices) -> int:
    return sum(1 << vertex for vertex in vertices)


def members(value: int) -> list[int]:
    return list(iter_bits(value))


def translate(value: int, mapping: dict[int, int]) -> int:
    source = members(value)
    missing = [vertex for vertex in source if vertex not in mapping]
    if missing:
        raise AssertionError(("translation undefined", missing))
    return mask(mapping[vertex] for vertex in source)


def subset(left: int, right: int) -> bool:
    return left & ~right == 0


def rank_profile(states: list[int]) -> dict[str, int]:
    return {
        str(rank): count
        for rank, count in sorted(Counter(state.bit_count() for state in states).items())
    }


def coordinate_occurrence_degrees(core: int, states: list[int]) -> list[int]:
    return sorted(
        sum(bool(state & (1 << vertex)) for state in states)
        for vertex in members(core)
    )


def coordinate_pair_degrees(core: int, states: list[int]) -> list[int]:
    coordinates = members(core)
    return sorted(
        sum(
            bool(state & (1 << left)) and bool(state & (1 << right))
            for state in states
        )
        for index, left in enumerate(coordinates)
        for right in coordinates[index + 1 :]
    )


def hasse_cover_count(states: list[int]) -> int:
    """Count inclusion covers, retaining only minimal supersets of each state."""

    ordered = sorted(states, key=lambda state: (state.bit_count(), state))
    total = 0
    for lower in ordered:
        minimal_supersets: list[int] = []
        for upper in ordered:
            if lower == upper or not subset(lower, upper):
                continue
            if any(subset(middle, upper) for middle in minimal_supersets):
                continue
            minimal_supersets.append(upper)
            total += 1
    return total


def fiber_graph(core: int, states: list[int]) -> nx.Graph:
    graph = nx.Graph()
    for vertex in members(core):
        graph.add_node(("coordinate", vertex), kind="coordinate")
    for index, state in enumerate(states):
        # Rank is redundant under coordinate incidence, but makes the color
        # class explicit and accelerates rejection by the matcher.
        graph.add_node(("state", index), kind=f"state:{state.bit_count()}")
        for vertex in members(state):
            graph.add_edge(("coordinate", vertex), ("state", index))
    return graph


def coordinate_isomorphic(core: int, left: list[int], right: list[int]) -> bool:
    node_match = nx.algorithms.isomorphism.categorical_node_match("kind", None)
    matcher = nx.algorithms.isomorphism.GraphMatcher(
        fiber_graph(core, left), fiber_graph(core, right), node_match=node_match
    )
    return matcher.is_isomorphic()


def maximal_core(cores: list[int]) -> int:
    maxima = [
        core
        for core in cores
        if not any(core != other and subset(core, other) for other in cores)
    ]
    if len(maxima) != 1:
        raise AssertionError(("nonunique maximal common core", maxima))
    return maxima[0]


def failed_fiber_row(
    case: str,
    core: int,
    is_maximal: bool,
    q_states: list[int],
    s_states: list[int],
) -> dict:
    q_occurrence = coordinate_occurrence_degrees(core, q_states)
    s_occurrence = coordinate_occurrence_degrees(core, s_states)
    q_pairs = coordinate_pair_degrees(core, q_states)
    s_pairs = coordinate_pair_degrees(core, s_states)
    q_covers = hasse_cover_count(q_states)
    s_covers = hasse_cover_count(s_states)
    if q_occurrence != s_occurrence:
        first_obstruction = "coordinate_occurrence_degree_profile"
    elif q_pairs != s_pairs:
        first_obstruction = "coordinate_pair_degree_profile"
    elif q_covers != s_covers:
        first_obstruction = "inclusion_hasse_cover_count"
    else:
        first_obstruction = "colored_incidence_graph_nonisomorphism"
    return {
        "case": case,
        "common_core": core,
        "common_core_members": members(core),
        "common_core_rank": core.bit_count(),
        "is_maximal_core": is_maximal,
        "Q_count": len(q_states),
        "S_count": len(s_states),
        "Q_rank_profile": rank_profile(q_states),
        "S_rank_profile": rank_profile(s_states),
        "Q_coordinate_occurrence_degrees": q_occurrence,
        "S_coordinate_occurrence_degrees": s_occurrence,
        "Q_coordinate_pair_degrees": q_pairs,
        "S_coordinate_pair_degrees": s_pairs,
        "Q_hasse_cover_count": q_covers,
        "S_hasse_cover_count": s_covers,
        "coordinate_permutation_isomorphic": False,
        "first_recorded_obstruction": first_obstruction,
    }


def analyze_case(name: str, config: dict) -> dict:
    started = time.perf_counter()
    status, output = run_gap_program(oracle_program(config), 700)
    if status != "ok":
        raise RuntimeError((name, status, output[-5000:]))
    parsed = parse_oracle(output)
    machine = TraceRejectClosureMachine(parsed)
    inj = mask(parsed["injectives"])
    proj = mask(parsed["projectives"])
    tau = parsed["tau"]
    tau_minus = parsed["tau_minus"]

    q_bottom = machine.quotient_close(inj)
    s_bottom = machine.submodule_close(proj)
    q_walls = machine.closed_stratum(machine.quotient_close, q_bottom)
    s_walls = machine.closed_stratum(machine.submodule_close, s_bottom)

    q_by_core: dict[int, list[int]] = defaultdict(list)
    for wall in q_walls:
        coordinate = wall & ~inj
        p_wall = machine.submodule_close(proj | translate(coordinate, tau_minus))
        core = translate(p_wall & ~proj, tau)
        if machine.quotient_close(inj | core) != inj | core:
            raise AssertionError((name, "cross absorption Q-to-S", coordinate, core))
        q_by_core[core].append(coordinate)

    s_by_core: dict[int, list[int]] = defaultdict(list)
    for wall in s_walls:
        coordinate = translate(wall & ~proj, tau)
        i_wall = machine.quotient_close(inj | coordinate)
        core = i_wall & ~inj
        p_wall = machine.submodule_close(proj | translate(core, tau_minus))
        if translate(p_wall & ~proj, tau) != core:
            raise AssertionError((name, "cross absorption S-to-Q", coordinate, core))
        s_by_core[core].append(coordinate)

    if set(q_by_core) != set(s_by_core):
        raise AssertionError((name, "common-core support", set(q_by_core) ^ set(s_by_core)))

    maximum = maximal_core(sorted(q_by_core))
    failures = []
    for core in sorted(q_by_core):
        q_states = sorted(q_by_core[core])
        s_states = sorted(s_by_core[core])
        if len(q_states) != len(s_states):
            raise AssertionError((name, core, "exact-fiber cardinality", q_states, s_states))
        if rank_profile(q_states) != rank_profile(s_states):
            raise AssertionError((name, core, "exact-fiber rank profile"))

        q_occurrence = coordinate_occurrence_degrees(core, q_states)
        s_occurrence = coordinate_occurrence_degrees(core, s_states)
        q_pairs = coordinate_pair_degrees(core, q_states)
        s_pairs = coordinate_pair_degrees(core, s_states)
        invariant_failure = q_occurrence != s_occurrence or q_pairs != s_pairs
        isomorphic = False if invariant_failure else coordinate_isomorphic(
            core, q_states, s_states
        )
        if not isomorphic:
            failures.append(
                failed_fiber_row(
                    name, core, core == maximum, q_states, s_states
                )
            )

    return {
        "case": name,
        "indecomposable_count": machine.n,
        "Q_fixed_count": len(q_walls),
        "S_fixed_count": len(s_walls),
        "common_core_count": len(q_by_core),
        "maximal_common_core": maximum,
        "coordinate_permutation_failure_count": len(failures),
        "failed_fibers": failures,
        "elapsed_seconds": round(time.perf_counter() - started, 3),
    }


def source_hash(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def markdown(payload: dict) -> str:
    failures_by_case = [
        row for row in payload["cases"] if row["coordinate_permutation_failure_count"]
    ]
    d5 = next(row for row in payload["cases"] if row["case"] == "D5_hereditary")
    d5_small = next(row for row in d5["failed_fibers"] if row["common_core"] == 519186)
    d5_max = next(row for row in d5["failed_fibers"] if row["is_maximal_core"])
    table = [
        f"| `{row['case']}` | {row['common_core_count']} | "
        f"{row['coordinate_permutation_failure_count']} |"
        for row in failures_by_case
    ]
    return "\n".join(
        [
            "# Exact common-core fiber transport obstruction",
            "",
            f"Date: {payload['date']}",
            f"Command: `{payload['command']}`",
            f"Conventions: {payload['conventions']}.",
            "Scope: the shared 23-algebra GF(2) mechanism battery plus the "
            "reversed lollipop control. This is not a census and does not "
            "establish the universal common-core identity.",
            "",
            "## Outcome",
            "",
            f"All `{payload['aggregate']['common_cores']}` common cores have "
            "equal Q/S exact-fiber cardinalities and equal coordinate-rank "
            "profiles. Nevertheless, "
            f"`{payload['aggregate']['coordinate_permutation_failures']}` exact "
            "fibers fail to be isomorphic under any permutation of their "
            "ground coordinates.",
            "",
            "The test is exact: a fiber is represented by its colored "
            "coordinate/state incidence graph. A color-preserving graph "
            "isomorphism is precisely a ground-coordinate permutation carrying "
            "one set system to the other. Coordinate occurrence degrees and "
            "pair-occurrence degrees are fast necessary invariants; remaining "
            "cases are decided by exact colored graph isomorphism.",
            "",
            "| case | common cores | failed coordinate transports |",
            "|---|---:|---:|",
            *table,
            "",
            "## Hereditary D5 certificates",
            "",
            f"At exact core `{d5_small['common_core']}`, both fibers contain "
            f"`{d5_small['Q_count']}` states and have rank profile "
            f"`{d5_small['Q_rank_profile']}`. Their coordinate occurrence-degree "
            "multisets are already different:",
            "",
            "```text",
            f"Q: {d5_small['Q_coordinate_occurrence_degrees']}",
            f"S: {d5_small['S_coordinate_occurrence_degrees']}",
            "```",
            "",
            "Every ground-coordinate permutation preserves that multiset, so "
            "this is a short certificate against literal coordinate transport.",
            "",
            f"At the maximal core `{d5_max['common_core']}`, both fibers contain "
            f"`{d5_max['Q_count']}` states with rank profile "
            f"`{d5_max['Q_rank_profile']}`, but their inclusion posets have "
            f"`{d5_max['Q_hasse_cover_count']}` and "
            f"`{d5_max['S_hasse_cover_count']}` Hasse covers. Thus these exact "
            "fibers are not even isomorphic as inclusion posets.",
            "",
            "The obstruction does not refute a signed incidence transform, a "
            "nonmonotone cardinality argument, or another tool-bearing "
            "OP-equivalent reformulation. It rules out only the tempting "
            "pointwise coordinate-permutation and exact-fiber poset-transport "
            "shortcuts.",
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
    started = time.perf_counter()
    analyses = []
    print(f"Conventions: {CONVENTIONS}", flush=True)
    print("case common_cores coordinate_permutation_failures", flush=True)
    for name, config in CASES.items():
        row = analyze_case(name, config)
        analyses.append(row)
        print(
            name,
            row["common_core_count"],
            row["coordinate_permutation_failure_count"],
            flush=True,
        )

    total_cores = sum(row["common_core_count"] for row in analyses)
    failure_rows = [failure for row in analyses for failure in row["failed_fibers"]]
    if total_cores != 684 or len(failure_rows) != 31:
        raise AssertionError(("fixed battery aggregate changed", total_cores, len(failure_rows)))

    d5 = next(row for row in analyses if row["case"] == "D5_hereditary")
    d5_small = next(row for row in d5["failed_fibers"] if row["common_core"] == 519186)
    d5_max = next(row for row in d5["failed_fibers"] if row["is_maximal_core"])
    if d5_small["Q_coordinate_occurrence_degrees"] != [
        14,
        18,
        18,
        21,
        24,
        28,
        42,
        42,
        42,
        42,
    ] or d5_small["S_coordinate_occurrence_degrees"] != [
        16,
        18,
        18,
        20,
        21,
        30,
        42,
        42,
        42,
        42,
    ]:
        raise AssertionError("D5 occurrence-degree certificate changed")
    if (
        d5_max["common_core"] != 1047583
        or d5_max["Q_hasse_cover_count"] != 1156
        or d5_max["S_hasse_cover_count"] != 1126
    ):
        raise AssertionError("D5 maximal-core cover certificate changed")

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "name": "exact common-core fiber coordinate-transport obstruction",
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "Shared 23-algebra GF(2) mechanism battery plus reversed lollipop; "
            "fixed finite scope, not a census."
        ),
        "theorem_checked": {
            "exact_Q_fiber": "{R in Fix(c): d(R)=K}",
            "exact_S_fiber": "{R in Fix(d): c(R)=K}",
            "coordinate_transport_test": (
                "Colored incidence-graph isomorphism, equivalent to a ground-"
                "coordinate permutation carrying one exact fiber to the other."
            ),
        },
        "aggregate": {
            "algebras": len(analyses),
            "common_cores": total_cores,
            "cardinality_balance_failures": 0,
            "rank_profile_balance_failures": 0,
            "coordinate_permutation_failures": len(failure_rows),
            "failure_cases": sum(
                bool(row["coordinate_permutation_failure_count"])
                for row in analyses
            ),
            "elapsed_seconds": round(time.perf_counter() - started, 3),
        },
        "source_artifacts": {
            str(path.relative_to(ROOT)): source_hash(path) for path in SOURCE_PATHS
        },
        "cases": analyses,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUT_MD.write_text(markdown(payload))
    print(
        "TOTAL",
        len(analyses),
        total_cores,
        len(failure_rows),
        f"{payload['aggregate']['elapsed_seconds']:.3f}s",
    )


if __name__ == "__main__":
    main()
