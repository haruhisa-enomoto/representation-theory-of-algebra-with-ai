"""Certify a genuine AR-quiver counterexample to candidate Lemma X'''.

The algebra is the representation-finite gentle case formerly tagged
``general_m4_00197``.  The script independently rebuilds its indecomposables
and AR meshes in QPA, checks representation-finiteness with the shared
no-band string certificate, verifies the OP profile, and computes the
corank-four rooted/kill/double-hook statistics on both sides.
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime
from itertools import combinations, permutations
from pathlib import Path

from subcat.nonsb_op_test import gap_program, op_cfg, profiles
from subcat.qpa_pipeline_lib import (
    REPO_ROOT,
    monomial_string_certificate,
    run_gap_program,
)


CONFIG = {
    "vertices": ["1", "2", "3", "4"],
    "arrows": [
        ("a1", "2", "4"),
        ("a2", "3", "2"),
        ("a3", "3", "3"),
        ("a4", "4", "1"),
        ("a5", "4", "4"),
    ],
    "mono": [
        ["a1", "a4"],
        ["a2", "a1"],
        ["a3", "a3"],
        ["a5", "a5"],
    ],
    "bi": [],
}


def string_config(config: dict) -> dict:
    return {
        "vertices": len(config["vertices"]),
        "arrows": [
            {"name": name, "source": int(source), "target": int(target)}
            for name, source, target in config["arrows"]
        ],
        "relations": [{"path": word} for word in config["mono"]],
    }


def mesh_program(config: dict, field_size: int) -> str:
    base = gap_program(config).replace(
        "PathAlgebra(GF(2), Q)", f"PathAlgebra(GF({field_size}), Q)"
    )
    extra = "\n".join(
        [
            "for m in [1..n] do",
            '  Print("PROJ ", m, " ", IsProjectiveModule(mods[m]), "\\n");',
            '  Print("INJ ", m, " ", IsInjectiveModule(mods[m]), "\\n");',
            "  if not IsProjectiveModule(mods[m]) then",
            "    ass := AlmostSplitSequence(mods[m]);",
            "    src := Source(ass[1]);",
            "    for t in [1..n] do",
            "      if DimensionVector(mods[t]) = DimensionVector(src)",
            "         and IsomorphicModules(mods[t], src) then",
            '        Print("TAU ", m, " ", t, "\\n"); break;',
            "      fi;",
            "    od;",
            '    Print("MID ", m);',
            "    for N in DecomposeModule(Range(ass[1])) do",
            "      for t in [1..n] do",
            "        if DimensionVector(mods[t]) = DimensionVector(N)",
            "           and IsomorphicModules(mods[t], N) then",
            '          Print(" ", t); break;',
            "        fi;",
            "      od;",
            "    od;",
            '    Print("\\n");',
            "  else",
            "    rr := RadicalOfModule(mods[m]);",
            '    Print("RADP ", m);',
            "    if Dimension(rr) > 0 then",
            "      for N in DecomposeModule(rr) do",
            "        for t in [1..n] do",
            "          if DimensionVector(mods[t]) = DimensionVector(N)",
            "             and IsomorphicModules(mods[t], N) then",
            '            Print(" ", t); break;',
            "          fi;",
            "        od;",
            "      od;",
            "    fi;",
            '    Print("\\n");',
            "  fi;",
            "od;",
        ]
    )
    return base.replace("\nQUIT;", "\n" + extra + "\nQUIT;")


def extract_mesh(config: dict, timeout: int, field_size: int = 2) -> dict:
    status, output = run_gap_program(mesh_program(config, field_size), timeout)
    output = output.replace("\\\n", "")
    if status != "ok" or "NMOD" not in output or "CAPPED" in output:
        raise RuntimeError(f"mesh extraction failed ({status}): {output[-1000:]}")
    mesh = {
        "n": None,
        "dimensions": [],
        "projective": {},
        "injective": {},
        "tau": {},
        "middle": {},
        "radical_projective": {},
    }
    for line in output.splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "NMOD":
            mesh["n"] = int(parts[1])
        elif parts[0] == "DIMS":
            mesh["dimensions"] = [int(value) for value in parts[1:]]
        elif parts[0] == "PROJ":
            mesh["projective"][int(parts[1]) - 1] = parts[2] == "true"
        elif parts[0] == "INJ":
            mesh["injective"][int(parts[1]) - 1] = parts[2] == "true"
        elif parts[0] == "TAU":
            mesh["tau"][int(parts[1]) - 1] = int(parts[2]) - 1
        elif parts[0] == "MID":
            mesh["middle"][int(parts[1]) - 1] = [
                int(value) - 1 for value in parts[2:]
            ]
        elif parts[0] == "RADP":
            mesh["radical_projective"][int(parts[1]) - 1] = [
                int(value) - 1 for value in parts[2:]
            ]
    if mesh["n"] is None or len(mesh["dimensions"]) != mesh["n"]:
        raise RuntimeError("incomplete mesh parse")
    return mesh


def side_data(mesh: dict, side: str) -> dict:
    n = mesh["n"]
    original_in = {vertex: set() for vertex in range(n)}
    for vertex in range(n):
        sources = (
            mesh["radical_projective"].get(vertex, [])
            if mesh["projective"][vertex]
            else mesh["middle"].get(vertex, [])
        )
        original_in[vertex].update(sources)
    original_out = {vertex: set() for vertex in range(n)}
    for target, sources in original_in.items():
        for source in sources:
            original_out[source].add(target)
    tau = dict(mesh["tau"])
    tau_inverse = {image: source for source, image in tau.items()}
    if side == "Q":
        incoming = original_in
        translation = tau
        marker = dict(mesh["projective"])
        opposite_marker = dict(mesh["injective"])
    elif side == "S":
        incoming = original_out
        translation = tau_inverse
        marker = dict(mesh["injective"])
        opposite_marker = dict(mesh["projective"])
    else:
        raise ValueError(side)
    outgoing = {vertex: set() for vertex in range(n)}
    for target, sources in incoming.items():
        for source in sources:
            outgoing[source].add(target)
    return {
        "n": n,
        "incoming": incoming,
        "outgoing": outgoing,
        "tau": translation,
        "tau_inverse": {image: source for source, image in translation.items()},
        "marker": marker,
        "opposite_marker": opposite_marker,
    }


def rooted(deleted: tuple[int, ...], side: dict) -> bool:
    deleted_set = set(deleted)
    reached = {vertex for vertex in deleted if side["marker"][vertex]}
    changed = True
    while changed:
        changed = False
        for vertex in deleted:
            if vertex in reached:
                continue
            if side["incoming"][vertex] & reached & deleted_set:
                reached.add(vertex)
                changed = True
    return len(reached) == len(deleted)


def killed(deleted: tuple[int, ...], side: dict) -> bool:
    deleted_set = set(deleted)
    local_in = {
        vertex: sorted(side["incoming"][vertex] & deleted_set)
        for vertex in deleted
    }
    for start in deleted:
        previous = None
        current = {vertex: int(vertex == start) for vertex in deleted}
        covered = side["marker"][start]
        steps = 0
        while any(current.values()) and not covered:
            if steps > 200:
                raise RuntimeError("factor ladder did not terminate")
            following = {vertex: 0 for vertex in deleted}
            for vertex, coefficient in current.items():
                for predecessor in local_in[vertex]:
                    following[predecessor] += coefficient
            if previous is not None:
                for vertex, coefficient in previous.items():
                    translated = side["tau"].get(vertex)
                    if translated in deleted_set and local_in[vertex]:
                        following[translated] -= coefficient
                following = {
                    vertex: max(coefficient, 0)
                    for vertex, coefficient in following.items()
                }
            previous, current = current, following
            covered = any(
                side["marker"][vertex] and coefficient > 0
                for vertex, coefficient in current.items()
            )
            steps += 1
        if not covered:
            return True
    return False


def hook_count(deleted: tuple[int, ...], side: dict) -> int:
    deleted_set = set(deleted)
    count = 0
    for endpoint in deleted:
        translated = side["tau"].get(endpoint)
        if translated not in deleted_set:
            continue
        endpoint_in = side["incoming"][endpoint] & deleted_set
        if len(endpoint_in) != 1:
            continue
        middle = next(iter(endpoint_in))
        if middle == translated or side["marker"][middle]:
            continue
        if side["incoming"][middle] & deleted_set == {translated}:
            count += 1
    return count


def both_return_chain(deleted: tuple[int, ...], side: dict) -> bool:
    markers = [vertex for vertex in deleted if side["marker"][vertex]]
    nonmarkers = [vertex for vertex in deleted if not side["marker"][vertex]]
    if len(markers) != 1 or len(nonmarkers) != 3:
        return False
    projective = markers[0]
    deleted_set = set(deleted)
    internal_in = {
        vertex: side["incoming"][vertex] & deleted_set for vertex in deleted
    }
    for first, second, third in permutations(nonmarkers):
        if (
            internal_in[first] == {projective}
            and internal_in[second] == {first}
            and internal_in[third] == {second}
            and side["tau"].get(second) == projective
            and side["tau"].get(third) == first
        ):
            return True
    return False


def x3_and_b4(side: dict) -> dict:
    raw = []
    descent = []
    ptau = []
    x3_violations = []
    for wall in range(side["n"]):
        if not side["marker"][wall] or side["opposite_marker"][wall]:
            continue
        for position in sorted(side["outgoing"][wall]):
            if side["marker"][position] or side["opposite_marker"][position]:
                continue
            raw.append((wall, position))
            predecessor = side["tau_inverse"].get(position)
            tau_once = side["tau"].get(position)
            tau_twice = side["tau"].get(tau_once) if tau_once is not None else None
            if predecessor is not None and predecessor in side["incoming"][position]:
                event = (wall, position, predecessor, tau_twice)
                descent.append(event)
                if tau_twice != wall:
                    x3_violations.append(event)
            if tau_once is not None and tau_once in side["outgoing"][wall]:
                ptau.append((wall, position, tau_once))

    rooted_count = 0
    killed_count = 0
    marked_hook_incidence = 0
    double_hook_count = 0
    both_return_count = 0
    for deleted in combinations(range(side["n"]), 4):
        if not rooted(deleted, side):
            continue
        rooted_count += 1
        number_hooks = hook_count(deleted, side)
        marked_hook_incidence += number_hooks
        double_hook_count += max(number_hooks - 1, 0)
        if both_return_chain(deleted, side):
            both_return_count += 1
        if killed(deleted, side):
            killed_count += 1
    assert double_hook_count == both_return_count
    assert both_return_count == len(raw) - len(descent) - len(ptau)
    return {
        "raw_events": [list(event) for event in raw],
        "descent_events": [list(event) for event in descent],
        "ptau_events": [list(event) for event in ptau],
        "x3_violations": [list(event) for event in x3_violations],
        "raw_count": len(raw),
        "descent_count": len(descent),
        "ptau_count": len(ptau),
        "b4_formula": len(raw) - len(descent) - len(ptau),
        "b4_both_return_count": both_return_count,
        "double_hook_count": double_hook_count,
        "rooted_four_sets": rooted_count,
        "killed_rooted_four_sets": killed_count,
        "covered_four_sets": rooted_count - killed_count,
        "marked_hook_incidence": marked_hook_incidence,
    }


def tau_cycles(translation: dict[int, int]) -> list[list[int]]:
    cycles = []
    seen = set()
    for start in translation:
        if start in seen:
            continue
        path = []
        positions = {}
        vertex = start
        while vertex in translation and vertex not in positions and vertex not in seen:
            positions[vertex] = len(path)
            path.append(vertex)
            vertex = translation[vertex]
        seen.update(path)
        if vertex in positions:
            cycles.append(path[positions[vertex] :])
    return cycles


def one_based(value):
    if value is None:
        return None
    if isinstance(value, list):
        return [one_based(item) for item in value]
    if isinstance(value, dict):
        return {str(int(key) + 1): one_based(item) for key, item in value.items()}
    return int(value) + 1


def markdown(payload: dict) -> str:
    q = payload["corank4"]["Q"]
    s = payload["corank4"]["S"]
    witness = payload["witness_one_based"]
    profile = payload["profiles"]["Q_A"]
    return "\n".join(
        [
            "# Counterexample to candidate Lemma X'''",
            "",
            f"Date: `{payload['date']}`",
            "",
            f"Command: `{payload['command']}`",
            "",
            "The algebra is representation-finite by the no-band string certificate "
            f"({payload['string_certificate']['string_module_count']} indecomposables).",
            "",
            "The complete QPA mesh record is identical over `GF(2)` and `GF(3)`; "
            "the no-band string description is field-independent.",
            "",
            "With QPA's one-based module indices, module "
            f"`P={witness[0]}` is strict projective and feeds `w={witness[1]}`. "
            f"The descent predecessor is `tau^-1(w)={witness[2]}`, while "
            f"`tau^2(w)={witness[3]} != P`. Thus the asserted spiral-feeding "
            "exclusion is false on a genuine finite-type AR quiver.",
            "",
            f"The periodic tau-cycle containing `w` is `{payload['witness_tau_cycle_one_based']}`.",
            "",
            "This does not refute corank four or OP in this algebra:",
            "",
            f"- `B4_Q = B4_S = {q['b4_both_return_count']}`;",
            f"- `K4_Q = K4_S = {q['killed_rooted_four_sets']}`;",
            f"- the common corank-four coefficient is `{q['covered_four_sets']}`;",
            f"- `R_Q(A)=R_S(A)=R_Q(A^op)` with profile `{profile}`.",
            "",
            "The failed proof step was the attempted exclusion of an external strict-wall "
            "feeder into a periodic descent spiral. Here the descent correction occurs once "
            "on each side, so aggregate balance survives even though the claimed local "
            "classification does not.",
            "",
        ]
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--out-json",
        default="data/op-invariance/x3_spiral_feeder_counterexample.json",
    )
    parser.add_argument(
        "--out-md",
        default="results/op-invariance/x3_spiral_feeder_counterexample.md",
    )
    parser.add_argument("--timeout", type=int, default=300)
    args = parser.parse_args()

    certificate = monomial_string_certificate(string_config(CONFIG))
    if not certificate["representation_finite_by_string_no_band"]:
        raise AssertionError(certificate)
    mesh = extract_mesh(CONFIG, args.timeout, field_size=2)
    mesh_gf3 = extract_mesh(CONFIG, args.timeout, field_size=3)
    if mesh_gf3 != mesh:
        raise AssertionError("GF(2) and GF(3) AR mesh records differ")
    if mesh["n"] != certificate["string_module_count"]:
        raise AssertionError((mesh["n"], certificate))

    q_side = side_data(mesh, "Q")
    s_side = side_data(mesh, "S")
    q_stats = x3_and_b4(q_side)
    s_stats = x3_and_b4(s_side)
    if len(q_stats["x3_violations"]) != 1 or len(s_stats["x3_violations"]) != 1:
        raise AssertionError((q_stats, s_stats))
    if q_stats["b4_both_return_count"] != s_stats["b4_both_return_count"]:
        raise AssertionError((q_stats, s_stats))
    if q_stats["killed_rooted_four_sets"] != s_stats["killed_rooted_four_sets"]:
        raise AssertionError((q_stats, s_stats))

    quotient, submodule, error = profiles(CONFIG, want_sub=True, timeout=args.timeout)
    opposite_quotient, _, opposite_error = profiles(
        op_cfg(CONFIG), want_sub=False, timeout=args.timeout
    )
    if error or opposite_error or quotient is None or submodule is None or opposite_quotient is None:
        raise RuntimeError(error or opposite_error)
    if not (quotient == submodule == opposite_quotient):
        raise AssertionError((quotient, submodule, opposite_quotient))
    if quotient[len(quotient) - 1 - 4] != q_stats["covered_four_sets"]:
        raise AssertionError((quotient, q_stats))

    witness = q_stats["x3_violations"][0]
    cycles = tau_cycles(mesh["tau"])
    witness_cycle = next(cycle for cycle in cycles if witness[1] in cycle)
    ar_arrows = sorted(
        [source, target]
        for target, sources in q_side["incoming"].items()
        for source in sources
    )
    command = (
        "bash tools/uv-run python "
        "experiments/op-invariance/x3_spiral_feeder_counterexample.py"
    )
    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": command,
        "field": "GF(2) profiles; identical complete AR mesh over GF(2) and GF(3)",
        "module_convention": "right modules; paths left-to-right",
        "statement_refuted": (
            "If a strict projective P feeds a descent-carrying position w, "
            "then P=tau^2(w) and w=tau^-2(P)."
        ),
        "config": CONFIG,
        "string_certificate": certificate,
        "mesh_zero_based": mesh,
        "mesh_gf3_identical": mesh_gf3 == mesh,
        "ar_arrows_zero_based": ar_arrows,
        "tau_cycles_zero_based": cycles,
        "witness_zero_based": witness,
        "witness_one_based": one_based(witness),
        "witness_tau_cycle_zero_based": witness_cycle,
        "witness_tau_cycle_one_based": one_based(witness_cycle),
        "corank4": {"Q": q_stats, "S": s_stats},
        "profiles": {
            "Q_A": quotient,
            "S_A": submodule,
            "Q_Aop": opposite_quotient,
            "op_ok": quotient == opposite_quotient,
            "dual_ok": submodule == opposite_quotient,
        },
    }
    out_json = REPO_ROOT / args.out_json
    out_md = REPO_ROOT / args.out_md
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    out_md.write_text(markdown(payload), encoding="utf-8")
    print(
        "CERTIFIED",
        "n=" + str(mesh["n"]),
        "X3_Q=" + str(q_stats["x3_violations"]),
        "X3_S=" + str(s_stats["x3_violations"]),
        "B4=" + str(q_stats["b4_both_return_count"]),
        "K4=" + str(q_stats["killed_rooted_four_sets"]),
        "corank4=" + str(q_stats["covered_four_sets"]),
        flush=True,
    )
    print("WROTE", out_json)
    print("WROTE", out_md)


if __name__ == "__main__":
    main()
