"""Exact boundary-fiber probe for one-dimensional minimal socle ideals.

For each targeted representation-finite algebra, this script computes the
complete Fac/Sub Horn systems, identifies the indecomposables on which each
displayed minimal ideal acts nontrivially, and compares the corresponding
boundary profiles.  It also tests two deliberately stronger refinements:
the exact selected set of bridge-active indecomposables and their number.

This is a fixed killer battery, not a census.
"""
from __future__ import annotations

import argparse
import json
import os
import tempfile
from collections import defaultdict, deque
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

import sympy as sp

from subcat.nonsb_op_test import gap_program, profiles
from subcat.qpa_pipeline_lib import run_gap_program


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_JSON = ROOT / "data/op-invariance/bridge_boundary_fiber_probe.json"
DEFAULT_MD = ROOT / "results/op-invariance/bridge_boundary_fiber_probe.md"


CASES = {
    "A2": {
        "config": {
            "vertices": ["0", "1"],
            "arrows": [("a", "0", "1")],
            "mono": [],
            "bi": [],
        },
        "ideals": {"a": ["a"]},
    },
    "A3_out": {
        "config": {
            "vertices": ["0", "1", "2"],
            "arrows": [("a", "0", "1"), ("b", "0", "2")],
            "mono": [],
            "bi": [],
        },
        "ideals": {"a": ["a"], "b": ["b"]},
    },
    "D4_out": {
        "config": {
            "vertices": ["0", "1", "2", "3"],
            "arrows": [
                ("a", "0", "1"),
                ("b", "0", "2"),
                ("c", "0", "3"),
            ],
            "mono": [],
            "bi": [],
        },
        "ideals": {"a": ["a"], "b": ["b"], "c": ["c"]},
    },
    "lollipop": {
        "config": {
            "vertices": ["1", "2"],
            "arrows": [("a", "1", "2"), ("x", "2", "2")],
            "mono": [["a", "x"], ["x", "x", "x"]],
            "bi": [],
        },
        "ideals": {"x2": ["x", "x"], "a": ["a"]},
    },
    "crossing": {
        "config": {
            "vertices": ["0", "1", "2", "3", "4"],
            "arrows": [
                ("a", "1", "0"),
                ("b", "2", "0"),
                ("c", "0", "3"),
                ("d", "0", "4"),
            ],
            "mono": [["a", "d"], ["b", "c"]],
            "bi": [],
        },
        "ideals": {"ac": ["a", "c"], "bd": ["b", "d"]},
    },
    "bowtie": {
        "config": {
            "vertices": ["1", "2", "3"],
            "arrows": [
                ("a1", "1", "3"),
                ("a2", "2", "3"),
                ("a3", "3", "1"),
                ("a4", "3", "2"),
            ],
            "mono": [
                ["a1", "a4"],
                ["a2", "a3"],
                ["a3", "a1"],
                ["a4", "a2"],
            ],
            "bi": [],
        },
        "ideals": {"a1a3": ["a1", "a3"], "a2a4": ["a2", "a4"]},
    },
}


# These are independently known profiles of A/I.  The probe checks that the
# closed sets on which I acts by zero reproduce them exactly on both sides.
EXPECTED_ANNIHILATOR_PROFILES = {
    ("A2", "a"): [1, 2, 1],
    ("A3_out", "a"): [1, 3, 4, 3, 1],
    ("A3_out", "b"): [1, 3, 4, 3, 1],
    ("D4_out", "a"): [1, 4, 8, 11, 11, 8, 4, 1],
    ("D4_out", "b"): [1, 4, 8, 11, 11, 8, 4, 1],
    ("D4_out", "c"): [1, 4, 8, 11, 11, 8, 4, 1],
    ("lollipop", "x2"): [1, 2, 3, 3, 2, 1],
    ("lollipop", "a"): [1, 2, 2, 2, 1],
    ("crossing", "ac"): [1, 5, 14, 29, 47, 62, 68, 62, 47, 29, 14, 5, 1],
    ("crossing", "bd"): [1, 5, 14, 29, 47, 62, 68, 62, 47, 29, 14, 5, 1],
    ("bowtie", "a1a3"): [1, 3, 7, 12, 16, 18, 16, 12, 7, 3, 1],
    ("bowtie", "a2a4"): [1, 3, 7, 12, 16, 18, 16, 12, 7, 3, 1],
}


@contextmanager
def environment(**updates: str | None):
    old = {key: os.environ.get(key) for key in updates}
    try:
        for key, value in updates.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value
        yield
    finally:
        for key, value in old.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


def hit_program(config: dict, ideals: dict[str, list[str]]) -> str:
    program = gap_program(config)
    marker = "for m in [1..n] do for z in [1..n] do"
    program = program[: program.index(marker)]
    labels = [label for label, _source, _target in config["arrows"]]
    path_specs = []
    for name, word in ideals.items():
        factors = [f"mats[{labels.index(label) + 1}]" for label in word]
        path_specs.append((name, "*".join(factors)))
    tail = [
        "for m in [1..n] do",
        "  mats := MatricesOfPathAlgebraModule(mods[m]);;",
        '  Print("META ",m," DV ",JoinStringsWithSeparator(List(DimensionVector(mods[m]),String),","),',
        '    " TOP ",JoinStringsWithSeparator(List(DimensionVector(TopOfModule(mods[m])),String),","),',
        '    " SOC ",JoinStringsWithSeparator(List(DimensionVector(SocleOfModule(mods[m])),String),","),"\\n");',
    ]
    for name, expression in path_specs:
        tail += [
            f"  pm := {expression};;",
            f'  Print("HIT {name} ",m," ",RankMat(pm),"\\n");',
        ]
    tail += ["od;", "QUIT;"]
    return program + "\n" + "\n".join(tail)


def parse_meta(
    output: str, ideal_names: list[str]
) -> tuple[list[dict], dict[str, int], dict[str, dict[int, int]]]:
    modules: dict[int, dict] = {}
    hits = {name: 0 for name in ideal_names}
    hit_ranks: dict[str, dict[int, int]] = {name: {} for name in ideal_names}
    for line in output.replace("\\\n", "").splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "META":
            idx = int(parts[1]) - 1
            modules[idx] = {
                "index": idx,
                "dimension_vector": [int(x) for x in parts[3].split(",")],
                "top_vector": [int(x) for x in parts[5].split(",")],
                "socle_vector": [int(x) for x in parts[7].split(",")],
            }
        elif parts[0] == "HIT":
            name = parts[1]
            index = int(parts[2]) - 1
            rank = int(parts[3])
            if rank > 0:
                hits[name] |= 1 << index
                hit_ranks[name][index] = rank
    return [modules[i] for i in range(len(modules))], hits, hit_ranks


def parse_horn(path: Path) -> tuple[int, list[tuple[int, int]]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    header = lines[0].split()
    assert header[0] == "OP_PROFILE_V1", header
    n = int(header[1])
    rules = []
    for line in lines[1:]:
        target, premise = map(int, line.split())
        rules.append((premise, target))
    return n, rules


def closed_family(n: int, rules: list[tuple[int, int]]) -> set[int]:
    def close(seed: int) -> int:
        state = seed
        changed = True
        while changed:
            changed = False
            for premise, target in rules:
                bit = 1 << target
                if not (state & bit) and premise & ~state == 0:
                    state |= bit
                    changed = True
        return state

    bottom = close(0)
    family = {bottom}
    queue = deque([bottom])
    while queue:
        state = queue.popleft()
        for index in range(n):
            bit = 1 << index
            if state & bit:
                continue
            nxt = close(state | bit)
            if nxt not in family:
                family.add(nxt)
                queue.append(nxt)
    return family


def polynomial(states) -> list[int]:
    states = list(states)
    degree = max((state.bit_count() for state in states), default=0)
    result = [0] * (degree + 1)
    for state in states:
        result[state.bit_count()] += 1
    return result


def subtract(left: list[int], right: list[int]) -> list[int]:
    n = max(len(left), len(right))
    return [
        (left[i] if i < len(left) else 0) - (right[i] if i < len(right) else 0)
        for i in range(n)
    ]


def trim(poly: list[int]) -> list[int]:
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def fiber_profile(family: set[int], hit_mask: int) -> dict[int, list[int]]:
    grouped: dict[int, list[int]] = defaultdict(list)
    for state in family:
        selected = state & hit_mask
        if selected:
            grouped[selected].append(state)
    return {selected: polynomial(states) for selected, states in grouped.items()}


def by_hit_count(family: set[int], hit_mask: int) -> dict[int, list[int]]:
    grouped: dict[int, list[int]] = defaultdict(list)
    for state in family:
        count = (state & hit_mask).bit_count()
        if count:
            grouped[count].append(state)
    return {count: polynomial(states) for count, states in grouped.items()}


def by_active_rank(
    family: set[int], hit_ranks: dict[int, int]
) -> dict[int, list[int]]:
    grouped: dict[int, list[int]] = defaultdict(list)
    for state in family:
        weight = sum(rank for index, rank in hit_ranks.items() if state & (1 << index))
        if weight:
            grouped[weight].append(state)
    return {weight: polynomial(states) for weight, states in grouped.items()}


Q, Z = sp.symbols("q z")


def sympy_polynomial(coefficients: list[int]):
    return sum(coefficient * Q**degree for degree, coefficient in enumerate(coefficients))


def sympy_bivariate(by_weight: dict[int, list[int]]):
    return sum(
        coefficient * Q**degree * Z**weight
        for weight, coefficients in by_weight.items()
        for degree, coefficient in enumerate(coefficients)
    )


def factor_string(expression) -> str:
    return str(sp.factor(expression)).replace("**", "^").replace("*", " ")


def module_label(index: int, modules: list[dict]) -> str:
    module = modules[index]
    dv = ",".join(map(str, module["dimension_vector"]))
    top = ",".join(map(str, module["top_vector"]))
    soc = ",".join(map(str, module["socle_vector"]))
    return f"M{index}[dv={dv};top={top};soc={soc}]"


def serialize_fibers(fibers: dict[int, list[int]], modules: list[dict]) -> dict[str, list[int]]:
    out = {}
    for mask, poly in sorted(fibers.items()):
        labels = [module_label(i, modules) for i in range(len(modules)) if mask & (1 << i)]
        out[" + ".join(labels)] = poly
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    parser.add_argument("--timeout", type=int, default=300)
    args = parser.parse_args()

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    command = (
        "bash tools/uv-run python "
        "experiments/op-invariance/bridge_boundary_fiber_probe.py"
    )
    case_records = {}
    table_rows = []
    bivariate_differences = {}

    with tempfile.TemporaryDirectory(prefix="bridge-boundary-") as temporary:
        temporary_path = Path(temporary)
        for case_name, specification in CASES.items():
            config = specification["config"]
            prefix = temporary_path / case_name
            with environment(
                OP_PROFILE_DUMP_PREFIX=str(prefix),
                NONS_B_OP_HORN_WORKERS="1",
            ):
                q_profile, s_profile, error = profiles(
                    config, want_sub=True, timeout=args.timeout
                )
            if error is not None or q_profile is None or s_profile is None:
                raise RuntimeError(f"{case_name}: {error}")

            status, output = run_gap_program(
                hit_program(config, specification["ideals"]), args.timeout
            )
            if status != "ok":
                raise RuntimeError(f"{case_name}: hit GAP failed: {output[-1000:]}")
            modules, hit_masks, hit_ranks = parse_meta(
                output, list(specification["ideals"])
            )
            n = len(modules)
            nq, q_rules = parse_horn(Path(f"{prefix}_FAC_n{n}.horn"))
            ns, s_rules = parse_horn(Path(f"{prefix}_SUB_n{n}.horn"))
            if nq != n or ns != n:
                raise AssertionError(f"{case_name}: inconsistent Horn sizes")
            q_family = closed_family(n, q_rules)
            s_family = closed_family(n, s_rules)
            if polynomial(q_family) != q_profile or polynomial(s_family) != s_profile:
                raise AssertionError(f"{case_name}: Horn-family regression")

            ideal_records = {}
            for ideal_name, hit_mask in hit_masks.items():
                q_boundary = {state for state in q_family if state & hit_mask}
                s_boundary = {state for state in s_family if state & hit_mask}
                h_q = polynomial(q_boundary)
                h_s = polynomial(s_boundary)
                if h_q != h_s:
                    raise AssertionError(
                        f"{case_name}/{ideal_name}: boundary mismatch Q={h_q}, S={h_s}"
                    )

                annihilator_q = polynomial(
                    state for state in q_family if not state & hit_mask
                )
                annihilator_s = polynomial(
                    state for state in s_family if not state & hit_mask
                )
                expected = EXPECTED_ANNIHILATOR_PROFILES[(case_name, ideal_name)]
                if annihilator_q != expected or annihilator_s != expected:
                    raise AssertionError(
                        f"{case_name}/{ideal_name}: A/I regression "
                        f"Q={annihilator_q}, S={annihilator_s}, expected={expected}"
                    )

                q_fibers = fiber_profile(q_family, hit_mask)
                s_fibers = fiber_profile(s_family, hit_mask)
                keys = set(q_fibers) | set(s_fibers)
                defects = {
                    mask: trim(
                        subtract(q_fibers.get(mask, []), s_fibers.get(mask, []))
                    )
                    for mask in keys
                }
                defects = {mask: poly for mask, poly in defects.items() if poly}

                q_count = by_hit_count(q_family, hit_mask)
                s_count = by_hit_count(s_family, hit_mask)
                q_active = by_active_rank(q_family, hit_ranks[ideal_name])
                s_active = by_active_rank(s_family, hit_ranks[ideal_name])
                bivariate_difference = sp.factor(
                    sympy_bivariate(q_active) - sympy_bivariate(s_active)
                )
                bivariate_differences[(case_name, ideal_name)] = bivariate_difference
                active_ranks = {
                    str(index): rank
                    for index, rank in sorted(hit_ranks[ideal_name].items())
                }
                ideal_record = {
                    "ideal_path": specification["ideals"][ideal_name],
                    "hit_module_indices": [
                        i for i in range(n) if hit_mask & (1 << i)
                    ],
                    "hit_module_action_ranks": active_ranks,
                    "hit_modules": [
                        module_label(i, modules)
                        for i in range(n)
                        if hit_mask & (1 << i)
                    ],
                    "H_Q": h_q,
                    "H_S": h_s,
                    "H_factorization": factor_string(sympy_polynomial(h_q)),
                    "H_equal": True,
                    "fiber_Q_by_exact_selected_hit_set": serialize_fibers(
                        q_fibers, modules
                    ),
                    "fiber_S_by_exact_selected_hit_set": serialize_fibers(
                        s_fibers, modules
                    ),
                    "fiber_defects_Q_minus_S": serialize_fibers(defects, modules),
                    "exact_selected_hit_set_refinement_equal": not defects,
                    "by_number_selected_hit_modules_Q": q_count,
                    "by_number_selected_hit_modules_S": s_count,
                    "selected_hit_count_refinement_equal": q_count == s_count,
                    "by_total_bridge_action_rank_Q": q_active,
                    "by_total_bridge_action_rank_S": s_active,
                    "bridge_action_rank_refinement_equal": q_active == s_active,
                    "bridge_action_rank_bivariate_defect_Q_minus_S": factor_string(
                        bivariate_difference
                    ),
                    "closed_sets_annihilating_I_Q": annihilator_q,
                    "closed_sets_annihilating_I_S": annihilator_s,
                }
                ideal_records[ideal_name] = ideal_record
                table_rows.append(
                    "| "
                    f"`{case_name}` | `{ideal_name}` | {len(hit_ranks[ideal_name])} | "
                    f"{sum(h_q)} | "
                    f"{'yes' if not defects else '**no**'} | "
                    f"{'yes' if q_active == s_active else '**no**'} | "
                    f"`{factor_string(bivariate_difference)}` |"
                )

            # Collective nonzero-action patterns are precisely the annihilator
            # refinement for the displayed family of minimal ideals.
            pattern_q: dict[int, list[int]] = defaultdict(list)
            pattern_s: dict[int, list[int]] = defaultdict(list)
            names = list(hit_masks)
            for family, grouped in ((q_family, pattern_q), (s_family, pattern_s)):
                for state in family:
                    pattern = sum(
                        (1 << i)
                        for i, name in enumerate(names)
                        if state & hit_masks[name]
                    )
                    grouped[pattern].append(state)
            pattern_q_poly = {
                pattern: polynomial(states) for pattern, states in pattern_q.items()
            }
            pattern_s_poly = {
                pattern: polynomial(states) for pattern, states in pattern_s.items()
            }
            if pattern_q_poly != pattern_s_poly:
                raise AssertionError(f"{case_name}: annihilator-pattern regression")

            case_records[case_name] = {
                "presentation": config,
                "n_indec": n,
                "profile_Q": q_profile,
                "profile_S": s_profile,
                "horn_rule_counts": {"Q": len(q_rules), "S": len(s_rules)},
                "modules": modules,
                "ideals": ideal_records,
                "collective_hit_pattern_names": names,
                "collective_hit_pattern_Q": pattern_q_poly,
                "collective_hit_pattern_S": pattern_s_poly,
                "collective_hit_pattern_equal": True,
            }
            print(
                case_name,
                {
                    name: {
                        "hit": record["hit_module_indices"],
                        "exact_fibers": record[
                            "exact_selected_hit_set_refinement_equal"
                        ],
                        "active_rank": record["bridge_action_rank_refinement_equal"],
                    }
                    for name, record in ideal_records.items()
                },
                flush=True,
            )

    a3_defects = list(
        case_records["A3_out"]["ideals"]["a"][
            "fiber_defects_Q_minus_S"
        ].values()
    )
    expected_a3_defects = {
        tuple([0, 0, 0, 1, 2, 1]),
        tuple([0, 0, 0, -1, -2, -1]),
    }
    if {tuple(poly) for poly in a3_defects} != expected_a3_defects:
        raise AssertionError(f"A3 exact-fiber defect regression: {a3_defects}")
    if bivariate_differences[("lollipop", "x2")] != Q**5 * Z * (Z - 1):
        raise AssertionError("lollipop active-rank defect regression")
    expected_d4 = -Q**6 * Z * (Q + 1) * (Z - 1) * (
        Q**3 * Z**2 + Q**2 * Z**2 - Q**2 * Z + Q * Z + Z + 1
    )
    for ideal_name in ("a", "b", "c"):
        if sp.expand(bivariate_differences[("D4_out", ideal_name)] - expected_d4) != 0:
            raise AssertionError(f"D4/{ideal_name} active-rank defect regression")

    payload = {
        "date": now,
        "command": command,
        "field": "GF(2)",
        "module_convention": "right modules",
        "path_convention": "relation and ideal words are left-to-right",
        "closure_conventions": {
            "Fac": "all Hom-image spans (quotients of finite direct sums)",
            "Sub": "independent joint-kernel criterion",
        },
        "scope": (
            "A2, outward A3, outward D4, lollipop, crossing, and bowtie; "
            "the displayed one-dimensional square-zero minimal ideals only"
        ),
        "cases": case_records,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    markdown = f"""# Rank-one socle-bridge boundary probe

Date: `{now}`

Command: `{command}`

Conventions: right modules over `GF(2)`; path words are written left-to-right.
Fac uses all Hom-image spans, including generation by direct sums.  Sub uses
the independent joint-kernel criterion.  This is a fixed killer battery, not
a census.

For `I=k omega`, a module is bridge-active when multiplication by `omega` is
nonzero.  Every unrefined boundary polynomial

`H_Q^I(A;q) = sum_{{C in L_Q(A), CI != 0}} q^|C|`

agrees with its Sub analogue in this battery, and the zero-action closed sets
reproduce the independently known profile of `A/I`.  The stronger fiber
statistics do not survive.

| algebra | ideal | active indecs | boundary sets | exact active-set fibers | total action-rank refinement | bivariate defect `Q-S` |
|---|---|---:|---:|---|---|---|
{chr(10).join(table_rows)}

The first exact-set failure is the outward `A3` control.  For the ideal `a`,
the bridge-active modules are the projective of dimension vector `(1,1,1)`
and the arm module `(1,1,0)`.  Their exact selected-set fiber defects are
`-q^3(1+q)^2` and `+q^3(1+q)^2`; the common two-module fiber is unchanged.
Thus the aggregate equality moves one whole block between two bridge labels.

The first failure after forgetting labels and retaining only total bridge
action rank occurs for the seven-indecomposable lollipop and `I=k*x^2`:

`H_Q(q,z)-H_S(q,z) = q^5 z(z-1)`.

Both active modules have action rank one.  Exactly one `q^5` block moves from
the one-active-module layer on the Sub side to the two-active-module layer on
the Fac side.  Setting `z=1` is the entire cancellation.  Outward `D4` gives
the larger symmetric defect

`-q^6 z(q+1)(z-1)(q^3 z^2+q^2 z^2-q^2 z+q z+z+1)`

for each arm ideal.  Hence Nakayama duality's pointwise preservation of bridge
rank cannot lift to a boundary-class bijection preserving the selected active
rank.

Crossing and bowtie have one active indecomposable for each displayed ideal,
so their exact fibers agree; they are controls, not evidence for a general
fiber theorem.  For every algebra in the battery, the collective pattern of
which displayed minimal ideals are hit agrees Q/S.  This is exactly the
annihilator-cell refinement: when all quotient profiles are already known to
match, its equality follows by Boolean inclusion-exclusion and is not an
inductive proof of the remaining all-hit faithful cell.
"""
    args.out_md.write_text(markdown, encoding="utf-8")


if __name__ == "__main__":
    main()
