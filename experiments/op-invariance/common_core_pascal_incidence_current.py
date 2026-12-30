"""Certify the common-core Pascal split current and its killer controls.

For commuting convex closure operators c,d and j=cd=dc, the raw fiber
j^{-1}(K) has two canonical partitions into closure-generator Boolean cells:

    [ex_c(A), A]  for c(A)=A and d(A)=K,
    [ex_d(B), B]  for d(B)=B and c(B)=K.

After forgetting labels, a cell with top rank r and extreme rank e contributes
q^e(1+q)^(r-e).  The kernel of this contribution map has the unique Pascal
basis

    rho_(r,e) = [r,e] - [r-1,e] - [r,e+1].

This script computes the resulting exact-core split currents, checks their
rank charges, and tests the crossing/loop Möbius and cell-overlap candidates.
It consumes fixed exact certificates; it is a mechanism audit, not a census.

Run from the repository root with

    uv run python experiments/op-invariance/common_core_pascal_incidence_current.py
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys
import time


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.faithful_closure import TraceRejectClosureMachine  # noqa: E402
from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle  # noqa: E402
from subcat.nonsb_op_test import iter_bits  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


SOURCE_EXACT = ROOT / "data/op-invariance/full_hull_rank_forgetting_divergence.json"
SOURCE_INTERVAL = ROOT / "data/op-invariance/common_core_tilting_interval_obstruction.json"
OUT_JSON = ROOT / "data/op-invariance/common_core_pascal_incidence_current.json"
OUT_MD = ROOT / "results/op-invariance/common_core_pascal_incidence_current.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/common_core_pascal_incidence_current.py"
)
CONVENTIONS = (
    "right B-modules; zero-based coordinate masks; Omega=ind B-Inj B; "
    "c(R)=Fac(Inj B union R) intersect Omega; "
    "d(R)=tau(Sub(Proj B union tau^-R)-Proj B); cell rank r is coordinate "
    "top rank and extreme rank e is the number of one-element deletions "
    "which remain fixed for the relevant closure"
)
REVERSED_LOLLIPOP = {
    "vertices": ["1", "2"],
    "arrows": [("a", "2", "1"), ("x", "2", "2")],
    "mono": [["x", "a"], ["x", "x", "x"]],
    "bi": [],
}
QPA_CASES = dict(FL1_CASES)
QPA_CASES["lollipop_r3_op"] = REVERSED_LOLLIPOP
LIBRARY_SOURCES = (
    ROOT / "lib/python/subcat/faithful_closure.py",
    ROOT / "lib/python/subcat/faithful_oracle.py",
    ROOT / "lib/python/subcat/qpa_pipeline_lib.py",
)


def subset(left: int, right: int) -> bool:
    return left & ~right == 0


def make_mask(vertices) -> int:
    return sum(1 << vertex for vertex in vertices)


def translate(value: int, mapping: dict[int, int]) -> int:
    source = list(iter_bits(value))
    missing = [vertex for vertex in source if vertex not in mapping]
    if missing:
        raise AssertionError(("translation undefined", missing))
    return make_mask(mapping[vertex] for vertex in source)


def mask_bits(mask: int) -> list[int]:
    return [index for index in range(mask.bit_length()) if mask & (1 << index)]


def submasks(mask: int):
    current = mask
    while True:
        yield current
        if current == 0:
            return
        current = (current - 1) & mask


def extreme_mask(state: int, fixed: set[int]) -> int:
    """Extreme basis of a closed state, using convex-geometry accessibility."""

    result = 0
    remaining = state
    while remaining:
        bit = remaining & -remaining
        if state ^ bit in fixed:
            result |= bit
        remaining ^= bit
    return result


def cell_interval(state: int, fixed: set[int]) -> tuple[int, int]:
    return extreme_mask(state, fixed), state


def cell_union(
    states: list[int], fixed: set[int]
) -> tuple[Counter[int], Counter[tuple[int, int]]]:
    raw: Counter[int] = Counter()
    types: Counter[tuple[int, int]] = Counter()
    for state in states:
        lower, upper = cell_interval(state, fixed)
        types[(upper.bit_count(), lower.bit_count())] += 1
        optional = upper & ~lower
        for choice in submasks(optional):
            raw[lower | choice] += 1
    return raw, types


def encode_types(types: Counter[tuple[int, int]]) -> dict[str, int]:
    return {
        f"{rank},{extreme}": count
        for (rank, extreme), count in sorted(types.items())
        if count
    }


def encode_current(current: dict[tuple[int, int], int]) -> dict[str, int]:
    return {
        f"{rank},{extreme}": value
        for (rank, extreme), value in sorted(current.items())
        if value
    }


def pascal_split_current(
    q_types: Counter[tuple[int, int]],
    s_types: Counter[tuple[int, int]],
    maximum_rank: int,
) -> tuple[dict[tuple[int, int], int], dict[tuple[int, int], int]]:
    """Invert the triangular Pascal boundary on a type-vector difference."""

    residual = Counter(q_types)
    residual.subtract(s_types)
    current: dict[tuple[int, int], int] = {}
    for nullity in range(maximum_rank, 0, -1):
        for extreme in range(maximum_rank - nullity + 1):
            rank = extreme + nullity
            value = residual[rank, extreme]
            if not value:
                continue
            current[rank, extreme] = value
            # Subtract value * ([r,e]-[r-1,e]-[r,e+1]).
            residual[rank, extreme] -= value
            residual[rank - 1, extreme] += value
            residual[rank, extreme + 1] += value
    return current, {key: value for key, value in residual.items() if value}


def reconstruct_current(
    current: dict[tuple[int, int], int]
) -> Counter[tuple[int, int]]:
    result: Counter[tuple[int, int]] = Counter()
    for (rank, extreme), value in current.items():
        result[rank, extreme] += value
        result[rank - 1, extreme] -= value
        result[rank, extreme + 1] -= value
    return Counter({key: value for key, value in result.items() if value})


def split_diagnostics(current: dict[tuple[int, int], int]) -> dict:
    row_sums: Counter[int] = Counter()
    row_prefixes: dict[str, int] = {}
    for (rank, _), value in current.items():
        row_sums[rank] += value
    for rank in sorted({rank for rank, _ in current}):
        prefix = 0
        for extreme in range(rank):
            prefix += current.get((rank, extreme), 0)
            if prefix:
                row_prefixes[f"{rank},{extreme}"] = prefix
    return {
        "row_sums": {
            str(rank): value for rank, value in sorted(row_sums.items()) if value
        },
        "total_charge": sum(current.values()),
        "horizontal_strip_potential": row_prefixes,
        "minimum_horizontal_potential": min(row_prefixes.values(), default=0),
        "maximum_horizontal_potential": max(row_prefixes.values(), default=0),
        "horizontal_potential_sign": (
            "mixed"
            if min(row_prefixes.values(), default=0) < 0
            and max(row_prefixes.values(), default=0) > 0
            else "nonpositive"
            if max(row_prefixes.values(), default=0) < 0
            else "nonnegative"
            if min(row_prefixes.values(), default=0) > 0
            else "zero"
        ),
    }


def raw_hash(raw: Counter[int]) -> str:
    encoded = ",".join(f"{mask}:{raw[mask]}" for mask in sorted(raw)).encode()
    return sha256(encoded).hexdigest()


def lower_boolean_mobius(raw: Counter[int], ground: int) -> dict[int, int]:
    """Lower Boolean Mobius transform of the raw-fiber indicator."""

    result: dict[int, int] = {}
    for state in submasks(ground):
        value = sum(
            (-1 if (state ^ source).bit_count() % 2 else 1)
            for source in submasks(state)
            if raw.get(source, 0)
        )
        if value:
            result[state] = value
    return result


def encode_mask_values(values: dict[int, int]) -> dict[str, int]:
    return {str(mask): values[mask] for mask in sorted(values)}


def transport_mask(mask: int, coordinate_map: dict[int, int]) -> int:
    result = 0
    for source, target in coordinate_map.items():
        if mask & (1 << source):
            result |= 1 << target
    return result


def maximal_core(rows: list[dict]) -> int:
    maximal = [
        row["common_core"]
        for row in rows
        if not any(
            row["common_core"] != other["common_core"]
            and subset(row["common_core"], other["common_core"])
            for other in rows
        )
    ]
    if len(maximal) != 1:
        raise AssertionError(("nonunique maximal common core", maximal))
    return maximal[0]


def maximum_matching(adjacency: list[list[int]], right_size: int) -> int:
    right_match = [-1] * right_size

    def augment(left: int, seen: set[int]) -> bool:
        for right in adjacency[left]:
            if right in seen:
                continue
            seen.add(right)
            if right_match[right] == -1 or augment(right_match[right], seen):
                right_match[right] = left
                return True
        return False

    return sum(augment(left, set()) for left in range(len(adjacency)))


def first_hall_witness(
    adjacency: list[list[int]], q_states: list[int], s_states: list[int]
) -> dict | None:
    if len(q_states) > 14:
        return None
    for cardinality in range(1, len(q_states) + 1):
        for chosen in range(1, 1 << len(q_states)):
            if chosen.bit_count() != cardinality:
                continue
            left = [index for index in range(len(q_states)) if chosen & (1 << index)]
            neighbors = sorted({right for index in left for right in adjacency[index]})
            if len(neighbors) < len(left):
                return {
                    "Q_indices": left,
                    "Q_states": [q_states[index] for index in left],
                    "S_neighbor_indices": neighbors,
                    "S_neighbor_states": [s_states[index] for index in neighbors],
                    "defect": len(left) - len(neighbors),
                }
    return None


def overlap_data(
    q_states: list[int],
    s_states: list[int],
    q_fixed: set[int],
    s_fixed: set[int],
    rank_preserving: bool = False,
) -> tuple[list[list[int]], list[list[int]], list[list[int]]]:
    adjacency: list[list[int]] = []
    counts: list[list[int]] = []
    signed_singletons: list[list[int]] = []
    for q_state in q_states:
        q_lower, q_upper = cell_interval(q_state, q_fixed)
        adjacent = []
        count_row = []
        signed_row = []
        for index, s_state in enumerate(s_states):
            s_lower, s_upper = cell_interval(s_state, s_fixed)
            lower = q_lower | s_lower
            upper = q_upper & s_upper
            admissible = subset(lower, upper)
            if rank_preserving and q_state.bit_count() != s_state.bit_count():
                admissible = False
            if admissible:
                adjacent.append(index)
                dimension = (upper & ~lower).bit_count()
                count_row.append(1 << dimension)
                signed_row.append(
                    (-1 if lower.bit_count() % 2 else 1) if dimension == 0 else 0
                )
            else:
                count_row.append(0)
                signed_row.append(0)
        adjacency.append(adjacent)
        counts.append(count_row)
        signed_singletons.append(signed_row)
    return adjacency, counts, signed_singletons


def rational_rank(matrix: list[list[int]]) -> int:
    if not matrix or not matrix[0]:
        return 0
    work = [[Fraction(value) for value in row] for row in matrix]
    row_count = len(work)
    column_count = len(work[0])
    pivot_row = 0
    for column in range(column_count):
        pivot = next(
            (row for row in range(pivot_row, row_count) if work[row][column]),
            None,
        )
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        pivot_value = work[pivot_row][column]
        work[pivot_row] = [value / pivot_value for value in work[pivot_row]]
        for row in range(row_count):
            if row == pivot_row or not work[row][column]:
                continue
            multiple = work[row][column]
            work[row] = [
                value - multiple * pivot_entry
                for value, pivot_entry in zip(work[row], work[pivot_row])
            ]
        pivot_row += 1
        if pivot_row == row_count:
            break
    return pivot_row


def matching_diagnostics(
    q_states: list[int],
    s_states: list[int],
    q_fixed: set[int],
    s_fixed: set[int],
) -> dict:
    adjacency, counts, signed = overlap_data(q_states, s_states, q_fixed, s_fixed)
    ranked_adjacency, _, _ = overlap_data(
        q_states, s_states, q_fixed, s_fixed, rank_preserving=True
    )
    matching = maximum_matching(adjacency, len(s_states))
    ranked_matching = maximum_matching(ranked_adjacency, len(s_states))
    return {
        "Q_count": len(q_states),
        "S_count": len(s_states),
        "overlap_edge_count": sum(map(len, adjacency)),
        "maximum_overlap_matching": matching,
        "overlap_perfect": matching == len(q_states) == len(s_states),
        "first_Hall_deficient_Q_set": first_hall_witness(
            adjacency, q_states, s_states
        ),
        "rank_preserving_edge_count": sum(map(len, ranked_adjacency)),
        "maximum_rank_preserving_matching": ranked_matching,
        "rank_preserving_perfect": (
            ranked_matching == len(q_states) == len(s_states)
        ),
        "overlap_count_matrix_rank": rational_rank(counts),
        "signed_singleton_contact_count": sum(
            int(value != 0) for row in signed for value in row
        ),
        "signed_singleton_contact_matrix_rank": rational_rank(signed),
    }


def mobius_table(states: list[int]) -> dict[tuple[int, int], int]:
    ordered = sorted(states, key=lambda state: (state.bit_count(), state))
    mobius: dict[tuple[int, int], int] = {}
    for upper in ordered:
        below = [state for state in ordered if subset(state, upper)]
        for lower in reversed(below):
            if lower == upper:
                mobius[lower, upper] = 1
            else:
                mobius[lower, upper] = -sum(
                    mobius[middle, upper]
                    for middle in below
                    if middle != lower and subset(lower, middle)
                )
    return mobius


def mobius_rank_pairs(states: list[int]) -> dict[tuple[int, int], int]:
    result: Counter[tuple[int, int]] = Counter()
    for (lower, upper), value in mobius_table(states).items():
        result[lower.bit_count(), upper.bit_count()] += value
    return dict(result)


def analyze_exact_case(case: dict) -> dict:
    rows = case["common_core_rows"]
    q_fixed = {state for row in rows for state in row["Q_states"]}
    s_fixed = {state for row in rows for state in row["S_states"]}
    top = maximal_core(rows)
    q_ground, _ = cell_union(sorted(q_fixed), q_fixed)
    s_ground, _ = cell_union(sorted(s_fixed), s_fixed)
    expected = set(submasks(top))
    if set(q_ground) != expected or any(value != 1 for value in q_ground.values()):
        raise AssertionError((case["case"], "Q cells do not partition Boolean ground"))
    if set(s_ground) != expected or any(value != 1 for value in s_ground.values()):
        raise AssertionError((case["case"], "S cells do not partition Boolean ground"))

    core_rows = []
    for row in rows:
        q_raw, q_types = cell_union(row["Q_states"], q_fixed)
        s_raw, s_types = cell_union(row["S_states"], s_fixed)
        if q_raw != s_raw or any(value != 1 for value in q_raw.values()):
            raise AssertionError((case["case"], row["common_core"], "raw j-fiber"))
        raw_mobius = lower_boolean_mobius(q_raw, row["common_core"])
        current, diagonal_residual = pascal_split_current(
            q_types, s_types, row["common_core"].bit_count()
        )
        if diagonal_residual:
            raise AssertionError((case["case"], row["common_core"], diagonal_residual))
        type_difference = Counter(q_types)
        type_difference.subtract(s_types)
        type_difference = Counter(
            {key: value for key, value in type_difference.items() if value}
        )
        if reconstruct_current(current) != type_difference:
            raise AssertionError((case["case"], row["common_core"], "reconstruction"))
        split = split_diagnostics(current)
        matching = matching_diagnostics(
            row["Q_states"], row["S_states"], q_fixed, s_fixed
        )
        core_rows.append(
            {
                "common_core": row["common_core"],
                "core_rank": row["common_core"].bit_count(),
                "Q_exact_count": len(row["Q_states"]),
                "S_exact_count": len(row["S_states"]),
                "Q_rank_extreme_distribution": encode_types(q_types),
                "S_rank_extreme_distribution": encode_types(s_types),
                "raw_common_fiber_size": len(q_raw),
                "raw_common_fiber_hash": raw_hash(q_raw),
                "raw_common_fiber_is_partitioned_with_multiplicity_one": True,
                "raw_common_fiber_lower_Boolean_Mobius": encode_mask_values(
                    raw_mobius
                ),
                "raw_common_fiber_lower_Boolean_Mobius_support_size": len(
                    raw_mobius
                ),
                "pascal_split_current": encode_current(current),
                "pascal_diagonal_residual": {},
                **split,
                **matching,
            }
        )
    return {
        "case": case["case"],
        "maximal_common_core": top,
        "coordinate_ground_rank": top.bit_count(),
        "Q_fixed_count": len(q_fixed),
        "S_fixed_count": len(s_fixed),
        "Q_generator_cells_partition_Boolean_ground": True,
        "S_generator_cells_partition_Boolean_ground": True,
        "common_core_rows": core_rows,
    }


def recompute_expanded_case(name: str, config: dict) -> dict:
    """Recompute exact-core currents directly from the shared QPA oracle."""

    started = time.perf_counter()
    status, output = run_gap_program(oracle_program(config), 700)
    if status != "ok":
        raise RuntimeError((name, status, output[-5000:]))
    parsed = parse_oracle(output)
    machine = TraceRejectClosureMachine(parsed)
    inj = make_mask(parsed["injectives"])
    proj = make_mask(parsed["projectives"])
    tau = parsed["tau"]
    tau_minus = parsed["tau_minus"]

    q_bottom = machine.quotient_close(inj)
    s_bottom = machine.submodule_close(proj)
    q_walls = machine.closed_stratum(machine.quotient_close, q_bottom)
    s_walls = machine.closed_stratum(machine.submodule_close, s_bottom)

    q_fixed: set[int] = set()
    q_by_core: dict[int, list[int]] = defaultdict(list)
    for wall in q_walls:
        coordinate = wall & ~inj
        q_fixed.add(coordinate)
        p_wall = machine.submodule_close(proj | translate(coordinate, tau_minus))
        core = translate(p_wall & ~proj, tau)
        if machine.quotient_close(inj | core) != inj | core:
            raise AssertionError((name, "cross absorption Q-to-S", coordinate, core))
        q_by_core[core].append(coordinate)

    s_fixed: set[int] = set()
    s_by_core: dict[int, list[int]] = defaultdict(list)
    for wall in s_walls:
        coordinate = translate(wall & ~proj, tau)
        s_fixed.add(coordinate)
        i_wall = machine.quotient_close(inj | coordinate)
        core = i_wall & ~inj
        p_wall = machine.submodule_close(proj | translate(core, tau_minus))
        if translate(p_wall & ~proj, tau) != core:
            raise AssertionError((name, "cross absorption S-to-Q", coordinate, core))
        s_by_core[core].append(coordinate)

    if set(q_by_core) != set(s_by_core):
        raise AssertionError((name, "common-core support", set(q_by_core) ^ set(s_by_core)))

    rows = []
    raw_fiber_sizes: list[int] = []
    for core in sorted(q_by_core):
        q_states = sorted(q_by_core[core])
        s_states = sorted(s_by_core[core])
        q_raw, q_types = cell_union(q_states, q_fixed)
        s_raw, s_types = cell_union(s_states, s_fixed)
        if q_raw != s_raw or any(value != 1 for value in q_raw.values()):
            raise AssertionError((name, core, "common raw fiber partition"))
        current, residual = pascal_split_current(
            q_types, s_types, core.bit_count()
        )
        if residual:
            raise AssertionError((name, core, "Pascal residual", residual))
        difference = Counter(q_types)
        difference.subtract(s_types)
        difference = Counter({key: value for key, value in difference.items() if value})
        if reconstruct_current(current) != difference:
            raise AssertionError((name, core, "Pascal reconstruction"))
        split = split_diagnostics(current)

        rank_defects = {
            rank: sum(
                count for (top_rank, _), count in difference.items()
                if top_rank == rank
            )
            for rank in range(core.bit_count() + 1)
        }
        predicted_defects = {
            rank: -sum(
                current.get((rank + 1, extreme), 0)
                for extreme in range(rank + 1)
            )
            for rank in range(core.bit_count() + 1)
        }
        if rank_defects != predicted_defects:
            raise AssertionError(
                (name, core, "row-charge defect formula", rank_defects, predicted_defects)
            )
        raw_fiber_sizes.append(len(q_raw))
        if current:
            rows.append(
                {
                    "common_core": core,
                    "core_rank": core.bit_count(),
                    "Q_exact_count": len(q_states),
                    "S_exact_count": len(s_states),
                    "Q_rank_extreme_distribution": encode_types(q_types),
                    "S_rank_extreme_distribution": encode_types(s_types),
                    "raw_common_fiber_size": len(q_raw),
                    "pascal_split_current": encode_current(current),
                    **split,
                }
            )

    return {
        "case": name,
        "indecomposable_count": machine.n,
        "Q_fixed_count": len(q_fixed),
        "S_fixed_count": len(s_fixed),
        "common_core_count": len(q_by_core),
        "nonzero_current_core_count": len(rows),
        "nonzero_current_rows": rows,
        "maximum_raw_common_fiber_size": max(raw_fiber_sizes, default=0),
        "elapsed_seconds": round(time.perf_counter() - started, 3),
    }


def interval_control_diagnostics(interval_source: dict, case: str) -> dict:
    control = next(row for row in interval_source["controls"] if row["case"] == case)
    maximal = next(row for row in control["core_rows"] if row["is_maximal_core"])
    q_pairs = mobius_rank_pairs(maximal["Q_states"])
    s_pairs = mobius_rank_pairs(maximal["S_states"])
    differences = [
        {
            "lower_rank": ranks[0],
            "upper_rank": ranks[1],
            "Q_sum_mu": q_pairs.get(ranks, 0),
            "S_sum_mu": s_pairs.get(ranks, 0),
        }
        for ranks in sorted(set(q_pairs) | set(s_pairs))
        if q_pairs.get(ranks, 0) != s_pairs.get(ranks, 0)
    ]
    return {
        "maximal_common_core": maximal["common_core"],
        "Q_count": maximal["Q_count"],
        "S_count": maximal["S_count"],
        "Q_hasse_cover_count": maximal["Q_hasse_cover_count"],
        "S_hasse_cover_count": maximal["S_hasse_cover_count"],
        "rank_bigraded_internal_Mobius_equal": not differences,
        "first_rank_bigraded_Mobius_difference": differences[0] if differences else None,
        "all_rank_bigraded_Mobius_differences": differences,
    }


def markdown(payload: dict) -> str:
    cases = {row["case"]: row for row in payload["case_analyses"]}
    crossing = cases["crossing"]
    loop = cases["loop_two_exits"]
    crossing_top = next(
        row
        for row in crossing["common_core_rows"]
        if row["common_core"] == crossing["maximal_common_core"]
    )
    loop_top = next(
        row
        for row in loop["common_core_rows"]
        if row["common_core"] == loop["maximal_common_core"]
    )
    nonzero_rows = [
        (case["case"], row)
        for case in payload["case_analyses"]
        for row in case["common_core_rows"]
        if row["pascal_split_current"]
    ]
    nonzero_table = [
        f"| `{case}` | {row['common_core']} | "
        f"{row['Q_exact_count']}/{row['S_exact_count']} | "
        f"`{row['pascal_split_current']}` | "
        f"`{row['row_sums']}` |"
        for case, row in nonzero_rows
    ]
    loop_mobius = payload["interval_controls"]["loop_two_exits"]
    raw_no_go = payload["common_raw_transform_no_go"]
    witness = loop_top["first_Hall_deficient_Q_set"]
    return "\n".join(
        [
            "# Common-core Pascal incidence current",
            "",
            f"Date: {payload['date']}",
            f"Command: `{payload['command']}`",
            f"Conventions: {payload['conventions']}.",
            "Scope: a detailed fixed 12-record/181-core mechanism battery and "
            "an independent QPA recomputation on 24 algebras/684 exact cores, "
            "with `crossing` and `loop_two_exits` as primary controls; this is "
            "not a census or universal OP verification.",
            "",
            "## Exact identity",
            "",
            "For each common core `K`, the two closure-generator partitions of "
            "the same raw fiber `j^-1(K)` give",
            "",
            "```text",
            "sum_A z^ex_c(A) product_(x in A-ex_c(A))(1+z_x)",
            "  = sum_(R: jR=K) z^R",
            "  = sum_B z^ex_d(B) product_(x in B-ex_d(B))(1+z_x).",
            "```",
            "",
            "After recording only `(r,e)=(top rank, extreme rank)`, the kernel "
            "of `[r,e] -> q^e(1+q)^(r-e)` has the unique Pascal basis",
            "",
            "```text",
            "rho_(r,e)=[r,e]-[r-1,e]-[r,e+1].",
            "```",
            "",
            "Write the Q-minus-S type difference as `partial x_K`.  Its exact "
            "rank-`s` closed-cell defect is",
            "",
            "```text",
            "delta_s(K) = -sum_(e=0)^s x_K(s+1,e).",
            "```",
            "",
            "Thus ranked exact-core balance is equivalent to zero charge on "
            "every horizontal row of `x_K`; weak balance is equivalent to zero "
            "total charge.  Mobius inversion over common cores transports this "
            "equivalently to the cumulative interval counts `N_Q(K),N_S(K)`.",
            "The current itself is obtained by the triangular recurrence",
            "",
            "```text",
            "x(r,e)=Delta(r,e)+x(r+1,e)+x(r,e-1),",
            "```",
            "",
            "with zero outside the Pascal triangle.  This is a genuine "
            "computable recurrence.  Its row-neutrality is not proved "
            "universally: that condition is exactly the ranked common-core "
            "target, and total neutrality is exactly its weak form.",
            "Already on `X={0,1}`, take `c=id` and let `d` impose the "
            "anti-exchange implication `0=>1`.  These are commuting convex "
            "closures, but at `K=X` their type difference is",
            "",
            "```text",
            "[1,1]+[2,2]-[2,1] = -rho_(2,1),",
            "```",
            "",
            "so the current has row charge `-1` and the exact-cell counts are "
            "`2/1`.  Consequently commutation, convexity, and the conserved "
            "raw-fiber polynomial do not themselves prove Boundary OP.",
            "",
            "## Fixed-battery result",
            "",
            f"All `{payload['summary']['common_core_count']}` exact cores have "
            "identical raw-fiber polynomials, zero diagonal residual, and "
            "row-neutral Pascal current in the fixed source scope. Exactly "
            f"`{payload['summary']['nonzero_current_core_count']}` cores have a "
            "nonzero current:",
            "",
            "| case | core | Q/S exact cells | Pascal current | row charge |",
            "|---|---:|---:|---|---|",
            *nonzero_table,
            "",
            "The same construction was then recomputed directly from the QPA "
            "oracle on the shared 23-algebra GF(2) battery plus the reversed "
            "lollipop. Across all "
            f"`{payload['expanded_QPA_summary']['common_core_count']}` exact "
            "cores, every Boolean-cell partition identity and Pascal defect "
            "formula checked; "
            f"`{payload['expanded_QPA_summary']['nonzero_current_core_count']}` "
            "currents were nonzero, with zero row-charge and total-charge "
            "failures. This expanded scope is computational evidence only; "
            "it does not promote row-neutrality to a theorem.",
            "",
            "Row-neutrality makes each current a horizontal difference of "
            "adjacent Pascal-strip potentials, which is the extra local "
            "structure exposed by this OP-equivalent formulation. It is not "
            "generally a positive transport: "
            f"`{payload['expanded_QPA_summary']['mixed_sign_horizontal_potential_count']}` "
            "of the nonzero exact-core currents have both positive and "
            "negative strip coefficients (already hereditary D5 at core "
            "`519186`). Thus even after reversing shore orientation, a "
            "universal monotone adjacent-strip matching is unavailable; a "
            "proof must explain signed local cancellation.",
            "",
            "For the required controls, crossing has zero current at both "
            "cores.  The loop maximal exact fiber has the nontrivial identity",
            "",
            "```text",
            f"x = {loop_top['pascal_split_current']}",
            "```",
            "",
            "whose rank-six and rank-seven row sums both vanish. Equivalently, "
            "it is a sum of adjacent paired Pascal splits; this directly "
            "certifies the loop exact-fiber rank profile `1,3,3,1` on both "
            "shores without identifying their interval posets.  The nonzero "
            "horizontal prefix potential is recorded in the JSON certificate.",
            "",
            "## Natural signed-incidence candidates that fail",
            "",
            "The loop maximal cumulative intervals do not have the same "
            "rank-bigraded internal Mobius transform.  The first discrepancy is",
            "",
            "```text",
            f"{loop_mobius['first_rank_bigraded_Mobius_difference']}",
            "```",
            "",
            f"and their Hasse counts remain `{loop_mobius['Q_hasse_cover_count']}` "
            f"versus `{loop_mobius['S_hasse_cover_count']}`.  Hence the Pascal "
            "current cannot be replaced by equality of the two ordinary "
            "incidence algebras.",
            "",
            "Nor can cells be paired through a common raw generator.  On the "
            f"loop maximal exact fiber the overlap graph has matching size "
            f"`{loop_top['maximum_overlap_matching']}` for `8/8` cells.  Its "
            "first Hall-deficient set is",
            "",
            "```text",
            f"Q cells {witness['Q_states']} have only S neighbor "
            f"{witness['S_neighbor_states']} (defect {witness['defect']}).",
            "```",
            "",
            "The alternating singleton-contact matrix is even identically "
            f"zero (rank `{loop_top['signed_singleton_contact_matrix_rank']}`): "
            "all loop top-cell intersections have positive Boolean dimension. "
            "Thus a surviving signed proof must move whole cubical split "
            "relations, not match closed cells, raw representatives, or "
            "ordinary Mobius intervals pointwise.",
            "",
            "There is also a sharp limit to the genuinely conserved common "
            "raw-fiber transform.  After the explicit coordinate relabeling "
            f"`{raw_no_go['loop_to_D4_coordinate_map']}`, the loop and "
            "hereditary-D4 maximal raw fibers have the identical lower Boolean "
            "Mobius transform",
            "",
            "```text",
            f"loop: {raw_no_go['loop_transform']}",
            f"D4:   {raw_no_go['D4_transform']}",
            "```",
            "",
            "namely the inclusion-exclusion formula `1[0 in R] + "
            "1[T subset R] - 1[{0} union T subset R]`.  Nevertheless their "
            f"exact Q/S cell counts are `{raw_no_go['loop_exact_counts']}` and "
            f"`{raw_no_go['D4_exact_counts']}`.  Hence even the full labeled "
            "common-closure fiber (and its invertible Boolean Mobius transform) "
            "does not determine interval counts; one must retain the handed "
            "Q/S cell partitions, precisely the information carried by the "
            "Pascal current.",
            "",
            "Ringel's torsionless duality does not remove this gap.  It pairs "
            "the stable nonprojective torsionless/co-torsionless sectors and "
            "separately counts projectives, but explicitly does not combine "
            "those bijections categorically.  Under relative Yoneda the upper "
            "wall consists of projectives and is killed in Ringel's stable "
            "quotient; no cited theorem preserves the finite image-closed "
            "support sector.  Thus it motivates interpreting Pascal splits as "
            "projective-boundary bookkeeping, but supplies no proof that their "
            "row charge vanishes.",
            "",
            "Crossing is the neutral control: its maximal exact current is "
            f"`{crossing_top['pascal_split_current']}` and its internal "
            "rank-bigraded Mobius profile agrees.  Its rank-preserving raw-cell "
            "overlap matching nevertheless fails, so even this neutral case "
            "does not justify a representative pairing.",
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
    exact_bytes = SOURCE_EXACT.read_bytes()
    interval_bytes = SOURCE_INTERVAL.read_bytes()
    exact_source = json.loads(exact_bytes)
    interval_source = json.loads(interval_bytes)
    analyses = [analyze_exact_case(case) for case in exact_source["case_analyses"]]

    core_rows = [row for case in analyses for row in case["common_core_rows"]]
    nonzero = [row for row in core_rows if row["pascal_split_current"]]
    row_charge_failures = [row for row in core_rows if row["row_sums"]]
    total_charge_failures = [row for row in core_rows if row["total_charge"]]
    overlap_failures = [row for row in core_rows if not row["overlap_perfect"]]
    ranked_overlap_failures = [
        row for row in core_rows if not row["rank_preserving_perfect"]
    ]

    assert len(analyses) == 12
    assert len(core_rows) == 181
    assert len(nonzero) == 3
    assert not row_charge_failures
    assert not total_charge_failures
    assert len(overlap_failures) == 3
    assert len(ranked_overlap_failures) == 10

    expanded_analyses = []
    print("case common_cores nonzero_pascal_currents", flush=True)
    for name, config in QPA_CASES.items():
        expanded = recompute_expanded_case(name, config)
        expanded_analyses.append(expanded)
        print(
            name,
            expanded["common_core_count"],
            expanded["nonzero_current_core_count"],
            flush=True,
        )
    expanded_core_count = sum(
        case["common_core_count"] for case in expanded_analyses
    )
    expanded_nonzero_rows = [
        row
        for case in expanded_analyses
        for row in case["nonzero_current_rows"]
    ]
    expanded_row_charge_failures = [
        row for row in expanded_nonzero_rows if row["row_sums"]
    ]
    expanded_total_charge_failures = [
        row for row in expanded_nonzero_rows if row["total_charge"]
    ]
    expanded_mixed_horizontal_potentials = [
        row
        for row in expanded_nonzero_rows
        if row["horizontal_potential_sign"] == "mixed"
    ]
    assert len(expanded_analyses) == 24
    assert expanded_core_count == 684
    assert not expanded_row_charge_failures
    assert not expanded_total_charge_failures
    assert len(expanded_mixed_horizontal_potentials) == 10

    cases = {row["case"]: row for row in analyses}
    crossing_top = next(
        row
        for row in cases["crossing"]["common_core_rows"]
        if row["common_core"] == cases["crossing"]["maximal_common_core"]
    )
    loop_top = next(
        row
        for row in cases["loop_two_exits"]["common_core_rows"]
        if row["common_core"] == cases["loop_two_exits"]["maximal_common_core"]
    )
    assert not crossing_top["pascal_split_current"]
    assert loop_top["pascal_split_current"] == {
        "6,1": 1,
        "6,3": -1,
        "7,2": 2,
        "7,3": -1,
        "7,4": -1,
    }
    assert loop_top["maximum_overlap_matching"] == 5
    assert loop_top["maximum_rank_preserving_matching"] == 4
    assert loop_top["signed_singleton_contact_matrix_rank"] == 0
    assert loop_top["first_Hall_deficient_Q_set"] == {
        "Q_indices": [0, 2],
        "Q_states": [1984, 1986],
        "S_neighbor_indices": [7],
        "S_neighbor_states": [1991],
        "defect": 1,
    }

    d4_top = next(
        row
        for row in cases["D4_hereditary"]["common_core_rows"]
        if row["common_core"] == cases["D4_hereditary"]["maximal_common_core"]
    )
    loop_to_d4 = {
        0: 0,
        1: 1,
        2: 2,
        6: 3,
        7: 8,
        8: 9,
        9: 10,
        10: 11,
    }
    loop_transform = {
        int(mask): value
        for mask, value in loop_top[
            "raw_common_fiber_lower_Boolean_Mobius"
        ].items()
    }
    d4_transform = {
        int(mask): value
        for mask, value in d4_top[
            "raw_common_fiber_lower_Boolean_Mobius"
        ].items()
    }
    transported_loop_transform = {
        transport_mask(mask, loop_to_d4): value
        for mask, value in loop_transform.items()
    }
    assert transported_loop_transform == d4_transform
    assert (loop_top["Q_exact_count"], loop_top["S_exact_count"]) == (8, 8)
    assert (d4_top["Q_exact_count"], d4_top["S_exact_count"]) == (16, 16)

    interval_controls = {
        case: interval_control_diagnostics(interval_source, case)
        for case in ("crossing", "loop_two_exits")
    }
    assert interval_controls["crossing"]["rank_bigraded_internal_Mobius_equal"]
    assert not interval_controls["loop_two_exits"][
        "rank_bigraded_internal_Mobius_equal"
    ]
    assert interval_controls["loop_two_exits"][
        "first_rank_bigraded_Mobius_difference"
    ] == {
        "lower_rank": 2,
        "upper_rank": 5,
        "Q_sum_mu": -19,
        "S_sum_mu": -18,
    }

    abstract_q_types = Counter({(1, 1): 1, (2, 2): 1})
    abstract_s_types = Counter({(2, 1): 1})
    abstract_current, abstract_residual = pascal_split_current(
        abstract_q_types, abstract_s_types, 2
    )
    assert not abstract_residual
    assert abstract_current == {(2, 1): -1}
    abstract_split = split_diagnostics(abstract_current)
    assert abstract_split["row_sums"] == {"2": -1}
    assert abstract_split["total_charge"] == -1

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "name": "common-core Pascal incidence current",
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "fixed 12-record/181-common-core detailed mechanism battery plus "
            "an independent QPA recomputation on 24 algebras and 684 exact "
            "common cores; crossing and loop_two_exits are the primary "
            "controls; no census or universal OP claim"
        ),
        "source_artifacts": {
            str(SOURCE_EXACT.relative_to(ROOT)): sha256(exact_bytes).hexdigest(),
            str(SOURCE_INTERVAL.relative_to(ROOT)): sha256(interval_bytes).hexdigest(),
            **{
                str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest()
                for path in LIBRARY_SOURCES
            },
        },
        "theorem_checked": (
            "For commuting convex closures, each exact common-core raw fiber "
            "has two closure-generator Boolean-cell partitions. The unique "
            "Pascal current x with Delta=partial x has rank-s defect equal to "
            "minus the row-(s+1) charge; weak defect is minus total charge."
        ),
        "summary": {
            "case_count": len(analyses),
            "common_core_count": len(core_rows),
            "nonzero_current_core_count": len(nonzero),
            "row_charge_failure_count": len(row_charge_failures),
            "total_charge_failure_count": len(total_charge_failures),
            "overlap_perfect_matching_failure_count": len(overlap_failures),
            "rank_preserving_overlap_matching_failure_count": len(
                ranked_overlap_failures
            ),
            "nonzero_current_cases": [
                case["case"]
                for case in analyses
                if any(row["pascal_split_current"] for row in case["common_core_rows"])
            ],
        },
        "expanded_QPA_summary": {
            "case_count": len(expanded_analyses),
            "common_core_count": expanded_core_count,
            "nonzero_current_core_count": len(expanded_nonzero_rows),
            "row_charge_failure_count": len(expanded_row_charge_failures),
            "total_charge_failure_count": len(expanded_total_charge_failures),
            "mixed_sign_horizontal_potential_count": len(
                expanded_mixed_horizontal_potentials
            ),
            "scope": (
                "shared 23-algebra GF(2) mechanism battery plus reversed "
                "lollipop; independently recomputed from the QPA oracle, "
                "not a census or universal proof"
            ),
        },
        "expanded_QPA_cases": expanded_analyses,
        "case_analyses": analyses,
        "interval_controls": interval_controls,
        "common_raw_transform_no_go": {
            "loop_to_D4_coordinate_map": {
                str(source): target for source, target in loop_to_d4.items()
            },
            "loop_transform": encode_mask_values(loop_transform),
            "D4_transform": encode_mask_values(d4_transform),
            "transported_transforms_equal": True,
            "loop_exact_counts": [
                loop_top["Q_exact_count"],
                loop_top["S_exact_count"],
            ],
            "D4_exact_counts": [
                d4_top["Q_exact_count"],
                d4_top["S_exact_count"],
            ],
            "conclusion": (
                "The full common raw j-fiber and its invertible Boolean Mobius "
                "transform do not determine the number of Q/S closure cells."
            ),
        },
        "abstract_commuting_convex_counterexample": {
            "ground": [0, 1],
            "c": "identity closure",
            "d_closed_sets": [0, 2, 3],
            "d_rule": "coordinate 0 forces coordinate 1",
            "common_core": 3,
            "Q_exact_type_distribution": encode_types(abstract_q_types),
            "S_exact_type_distribution": encode_types(abstract_s_types),
            "pascal_split_current": encode_current(abstract_current),
            **abstract_split,
            "Q_exact_count": 2,
            "S_exact_count": 1,
            "conclusion": (
                "Commutation plus convexity and the common raw-fiber identity "
                "do not force Pascal row-charge conservation."
            ),
        },
        "literature_scope_check": {
            "source": (
                "C. M. Ringel, The torsionless modules of an artin algebra, "
                "references/items/papers/ringel-torsionless-modules/source/"
                "torsionless.txt lines 14-31 and 238-258"
            ),
            "applicable_statement": (
                "Stable duality L(Lambda)/P -> K(Lambda)/Q, D eta = Sigma tau, "
                "and equality of indecomposable torsionless/co-torsionless "
                "counts when finite."
            ),
            "non_applicability": (
                "Relative Yoneda sends the upper common-core wall to "
                "projectives, which vanish in the stable quotient; Ringel's "
                "theorem does not preserve the finite image-closed support "
                "sector or prove Pascal row-charge conservation."
            ),
        },
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUT_MD.write_text(markdown(payload))
    print(json.dumps(payload["summary"], indent=2))


if __name__ == "__main__":
    main()
