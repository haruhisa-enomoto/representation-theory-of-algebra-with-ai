"""Audit the AR-middle sufficient condition for equal-hull relays.

This is a targeted post-ledger discriminator, not a census.  It reads the
certified hereditary masks for the existing long-pivot and loop-two-exits
controls, recomputes the relevant full hulls, and asks QPA only for the
relative approximations occurring in nontrivial two-state hull fibers.
"""
from __future__ import annotations

from collections import defaultdict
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
OUTPUT_JSON = ROOT / "data/op-invariance/ar_middle_hull_relay_audit.json"
OUTPUT_MD = ROOT / "results/op-invariance/ar_middle_hull_relay_audit.md"
COMMAND = "uv run python experiments/op-invariance/ar_middle_hull_relay_audit.py"
CONVENTIONS = (
    "A is a basic finite-dimensional representation-finite k-algebra and all "
    "modules are right modules; n=|ind A|. A subset C is quotient-closed when "
    "ind Fac(add C)=C, using quotients of direct sums, not merely of individual "
    "members; submodule closure is dual. R_Q(A;q)=sum_(C in L_Q)q^|C| and "
    "R_S(A)=R_Q(A^op). In this certificate k=GF(2), module indices and masks "
    "are zero-based, Omega=ind B-Inj B, and P_R=add(Proj B union tau^-R)."
)
LOLLIPOP = {
    "vertices": ["0", "1"],
    "arrows": [("a", "0", "1"), ("x", "1", "1")],
    "mono": [["a", "x"], ["x", "x", "x"]],
    "bi": [],
}


def bits(mask: int):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def make_mask(vertices) -> int:
    return sum(1 << vertex for vertex in vertices)


def closure_in_family(family: set[frozenset[int]], seed_mask: int) -> int:
    seed = frozenset(bits(seed_mask))
    candidates = [closed for closed in family if seed <= closed]
    if not candidates:
        raise AssertionError("full module set must be closed")
    return make_mask(frozenset.intersection(*candidates))


def source_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_oracle(name: str, config: dict) -> dict:
    status, output = run_gap_program(oracle_program(config), 400)
    if status != "ok":
        raise RuntimeError((name, output[-4000:]))
    return parse_oracle(output)


def grouped_rows(rows: list[dict]) -> dict[tuple[int, int, int], list[int]]:
    groups = defaultdict(list)
    for row in rows:
        groups[(row["rank"], row["quotient_hull"], row["submodule_hull"])].append(
            row["state"]
        )
    return dict(groups)


def control_summary(case: dict) -> dict:
    groups = grouped_rows(case["hereditary_hull_rows"])
    nontrivial = [states for states in groups.values() if len(states) > 1]
    return {
        "case": case["case"],
        "hereditary_states": case["hereditary_count"],
        "full_hull_classes": len(groups),
        "nontrivial_full_hull_classes": len(nontrivial),
        "maximum_fiber_size": max(map(len, groups.values())),
    }


def loop_hulls(case: dict, parsed: dict) -> tuple[list[dict], dict]:
    n = len(parsed["dimensions"])
    quotient_closed, submodule_closed = closure_families(
        n, parsed["dimensions"], parsed["images"]
    )
    inj_mask = make_mask(parsed["injectives"])
    proj_mask = make_mask(parsed["projectives"])
    tau_minus = parsed["tau_minus"]
    rows = []
    for state in case["hereditary_masks"]:
        projective_wall = proj_mask | make_mask(tau_minus[z] for z in bits(state))
        rows.append(
            {
                "state": state,
                "rank": state.bit_count(),
                "quotient_hull": closure_in_family(
                    quotient_closed, inj_mask | state
                ),
                "submodule_hull": closure_in_family(
                    submodule_closed, projective_wall
                ),
            }
        )
    groups = grouped_rows(rows)
    summary = {
        "case": "loop_two_exits",
        "hereditary_states": len(rows),
        "full_hull_classes": len(groups),
        "nontrivial_full_hull_classes": sum(
            len(states) > 1 for states in groups.values()
        ),
        "maximum_fiber_size": max(map(len, groups.values())),
    }
    return rows, summary


def orient_tau_swap(states: list[int], parsed: dict) -> dict:
    if len(states) != 2 or (states[0] ^ states[1]).bit_count() != 2:
        raise AssertionError(("not an adjacent two-state fiber", states))
    tau = parsed["tau"]
    tau_minus = parsed["tau_minus"]
    projectives = set(parsed["projectives"])
    candidates = []
    for source, target in (states, states[::-1]):
        removed = next(bits(source & ~target))
        inserted = next(bits(target & ~source))
        q_vertex = tau_minus[removed]
        l_vertex = tau_minus[inserted]
        if tau.get(q_vertex) == l_vertex:
            common_state = source & target
            common_wall = sorted(
                projectives | {tau_minus[z] for z in bits(common_state)}
            )
            ar_middle = sorted(
                left for left, right in parsed["ar_arrows"] if right == q_vertex
            )
            candidates.append(
                {
                    "source_state": source,
                    "target_state": target,
                    "common_coordinate_state": common_state,
                    "removed_Z": removed,
                    "inserted_Y": inserted,
                    "Q=tau^-Z": q_vertex,
                    "L=tau^-Y": l_vertex,
                    "tau_Q": tau[q_vertex],
                    "common_projective_wall": common_wall,
                    "AR_middle_summands": ar_middle,
                    "AR_middle_in_common_wall": all(
                        vertex in common_wall for vertex in ar_middle
                    ),
                }
            )
    if len(candidates) != 1:
        raise AssertionError(("tau orientation not unique", states, candidates))
    return candidates[0]


def approximation_program(config: dict, requests: list[dict]) -> str:
    encoded = ",".join(
        "[%d,[%s],%d]"
        % (
            tag + 1,
            ",".join(str(vertex + 1) for vertex in request["common_projective_wall"]),
            request["Q=tau^-Z"] + 1,
        )
        for tag, request in enumerate(requests)
    )
    extra = rf'''
HRA_REQ := [{encoded}];;
for req in HRA_REQ do
  tag := req[1];; selected := req[2];; qidx := req[3];;
  f := RightApproximationByAddM(List(selected, z -> mods[z]), mods[qidx]);;
  K := Kernel(f);;
  sourceindices := List(DecomposeModule(Source(f)), findidx);;
  kernelindices := [];;
  if Dimension(K) > 0 then
    kernelindices := List(DecomposeModule(K), findidx);;
  fi;
  Print("HRAPP ", tag, " EPI ", IsSurjective(f), " B");
  for z in sourceindices do Print(" ", z); od;
  Print(" K");
  for z in kernelindices do Print(" ", z); od;
  Print("\n");
od;
'''
    base = oracle_program(config)
    marker = "\nQUIT;"
    return base.replace(marker, "\n" + extra + marker)


def run_approximations(name: str, config: dict, requests: list[dict]) -> None:
    status, output = run_gap_program(approximation_program(config, requests), 500)
    if status != "ok":
        raise RuntimeError((name, output[-5000:]))
    records = {}
    for line in output.replace("\\\n", "").splitlines():
        parts = line.split()
        if not parts or parts[0] != "HRAPP":
            continue
        tag = int(parts[1]) - 1
        bpos = parts.index("B")
        kpos = parts.index("K")
        records[tag] = {
            "approximation_epic": parts[3] == "true",
            "approximation_source_summands": [
                int(item) - 1 for item in parts[bpos + 1 : kpos]
            ],
            "approximation_kernel_summands": [
                int(item) - 1 for item in parts[kpos + 1 :]
            ],
        }
    if len(records) != len(requests):
        raise AssertionError((name, "approximation parse", len(records), len(requests)))
    for tag, request in enumerate(requests):
        request.update(records[tag])
        common = set(request["common_projective_wall"])
        request["new_kernel_support"] = sorted(
            set(request["approximation_kernel_summands"]) - common
        )
        request["unique_new_support_is_L"] = (
            request["new_kernel_support"] == [request["L=tau^-Y"]]
        )


def main() -> None:
    long_payload = json.loads(SOURCE_LONG.read_text())
    active_payload = json.loads(SOURCE_ACTIVE.read_text())
    long_cases = {case["case"]: case for case in long_payload["cases"]}
    active_cases = {case["case"]: case for case in active_payload["cases"]}

    required_long = {
        "asymmetric_nakayama",
        "commutative_diamond",
        "targeted_a3_line",
        "targeted_a3_fork",
        "targeted_lollipop",
    }
    if not required_long <= set(long_cases):
        raise AssertionError("missing long-pivot control")
    if "loop_two_exits" not in active_cases:
        raise AssertionError("missing loop-two-exits source control")

    lollipop_parsed = run_oracle("targeted_lollipop", LOLLIPOP)
    loop_parsed = run_oracle("loop_two_exits", FL1_CASES["loop_two_exits"])
    loop_rows, loop_summary = loop_hulls(
        active_cases["loop_two_exits"], loop_parsed
    )

    control_rows = [
        control_summary(long_cases[name])
        for name in (
            "asymmetric_nakayama",
            "commutative_diamond",
            "targeted_a3_line",
            "targeted_a3_fork",
            "targeted_lollipop",
        )
    ]
    control_rows.append(loop_summary)

    lollipop_groups = grouped_rows(long_cases["targeted_lollipop"]["hereditary_hull_rows"])
    loop_groups = grouped_rows(loop_rows)
    lollipop_requests = [
        orient_tau_swap(sorted(states), lollipop_parsed)
        for states in lollipop_groups.values()
        if len(states) > 1
    ]
    loop_requests = [
        orient_tau_swap(sorted(states), loop_parsed)
        for states in loop_groups.values()
        if len(states) > 1
    ]
    run_approximations("targeted_lollipop", LOLLIPOP, lollipop_requests)
    run_approximations(
        "loop_two_exits", FL1_CASES["loop_two_exits"], loop_requests
    )

    if [row["nontrivial_full_hull_classes"] for row in control_rows[:4]] != [0, 0, 0, 0]:
        raise AssertionError("Nakayama/diamond/A3 control acquired a nontrivial fiber")
    if len(lollipop_requests) != 2 or len(loop_requests) != 13:
        raise AssertionError((len(lollipop_requests), len(loop_requests)))
    relay_rows = lollipop_requests + loop_requests
    if not all(row["AR_middle_in_common_wall"] for row in relay_rows):
        raise AssertionError("AR middle escapes a common wall")
    if not all(row["unique_new_support_is_L"] for row in relay_rows):
        raise AssertionError("relative-syzygy relay failed")
    if not all(row["approximation_epic"] for row in relay_rows):
        raise AssertionError("relative approximation was not epic")

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "name": "AR-middle equal-hull relay audit",
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "The asymmetric Nakayama, commutative diamond, A3 line/fork, "
            "lollipop, and loop-with-two-exits GF(2) controls. Heredity masks "
            "are read from the two cited certified source artifacts; hulls are "
            "recomputed for loop-two-exits; QPA approximation kernels are "
            "recomputed only on the 15 nontrivial two-state fibers."
        ),
        "source_artifacts": {
            str(SOURCE_LONG.relative_to(ROOT)): source_hash(SOURCE_LONG),
            str(SOURCE_ACTIVE.relative_to(ROOT)): source_hash(SOURCE_ACTIVE),
        },
        "control_hull_summary": control_rows,
        "relay_summary": {
            "lollipop_nontrivial_fibers": len(lollipop_requests),
            "loop_two_exits_nontrivial_fibers": len(loop_requests),
            "all_two_state_and_Johnson_adjacent": True,
            "all_tau_successor_oriented": True,
            "all_AR_middles_in_common_wall": True,
            "all_unique_new_kernel_supports_equal_L": True,
        },
        "lollipop_relay_rows": lollipop_requests,
        "loop_two_exits_relay_rows": loop_requests,
        "checks": {
            "mandatory_singleton_controls_reproduced": True,
            "lollipop_two_relays_reproduced": True,
            "loop_thirteen_relays_certified": True,
            "theorem_hypotheses_hold_on_all_nontrivial_fibers": True,
        },
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")

    table = "\n".join(
        "| {case} | {hereditary_states} | {full_hull_classes} | "
        "{nontrivial_full_hull_classes} | {maximum_fiber_size} |".format(**row)
        for row in control_rows
    )
    detail = "\n".join(
        f"| {row['source_state']} | {row['target_state']} | "
        f"{row['removed_Z']}->{row['inserted_Y']} | "
        f"{row['Q=tau^-Z']}->{row['L=tau^-Y']} | "
        f"{row['AR_middle_summands']} | {row['new_kernel_support']} |"
        for row in loop_requests
    )
    markdown = f"""# AR-middle equal-hull relay audit

Date: {now}

Command: `{COMMAND}`

Conventions: {CONVENTIONS}

Scope: targeted use of the two cited certified source artifacts, followed by
fresh hull and approximation calculations only on the named controls. This is
not a census, an arbitrary-field transport, or an OP/weak-OP proof.

## Hull fibers

| control | hereditary states | full hull classes | nontrivial classes | max fiber |
|---|---:|---:|---:|---:|
{table}

The first four controls have singleton hereditary hull fibers. The lollipop
has its two known fibers. The loop-with-two-exits control has exactly thirteen
nontrivial fibers; every one has two adjacent Johnson vertices.

## Relative-syzygy certificate

On all fifteen nontrivial fibers there is a unique orientation
`R=T union {{Z}} -> R'=T union {{Y}}` with
`L=tau^-Y=tau(tau^-Z)`. The AR middle for `Q=tau^-Z` lies in the common wall
`add(Proj B union tau^-T)`. Fresh QPA approximations give unique new basic
kernel support `{{L}}` in every row. Thus the AR-middle theorem applies to all
of these actual fibers.

The two lollipop rows are the known `97->49` and `99->51` relays. The loop
rows are:

| source | target | coordinate swap | Q->L | AR middle | new kernel support |
|---:|---:|---|---|---|---|
{detail}

The loop rows all use the same mesh `0 -> 10` with kernel `6`, while spectator
coordinates vary. Their thirteen-fiber uniformity is a consequence of the
common projective middle, not a claim that every Johnson adjacency is legal.

## Source integrity

- `{SOURCE_LONG.relative_to(ROOT)}`: `{payload['source_artifacts'][str(SOURCE_LONG.relative_to(ROOT))]}`
- `{SOURCE_ACTIVE.relative_to(ROOT)}`: `{payload['source_artifacts'][str(SOURCE_ACTIVE.relative_to(ROOT))]}`
"""
    OUTPUT_MD.write_text(markdown)
    print(CONVENTIONS)
    print(
        "AR-middle relay audit: ",
        len(lollipop_requests),
        "lollipop +",
        len(loop_requests),
        "loop fibers; all checks passed",
    )


if __name__ == "__main__":
    main()
