"""Integrated computational control for the complete corank-four assembly.

This does not prove any structural lemma.  On the 16 fixed genuine AR meshes,
it independently recomputes every scalar in the final assembly directly from
four-subsets and compares it with the rooted/hook/ordered-channel formulas.
"""
from __future__ import annotations

from itertools import combinations
import json
from pathlib import Path

from subcat.op_packet import (
    TranslationQuiver,
    descent_orbit_matrix,
    e1_terms,
)


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
OUT_JSON = ROOT / "data/op-invariance/corank4_complete_assembly_control.json"
OUT_MD = ROOT / "results/op-invariance/corank4_complete_assembly_control.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/corank4_complete_assembly_control.py"
)


def rooted(tq: TranslationQuiver, deleted) -> bool:
    deleted = set(deleted)
    reached = deleted & tq.projective
    while True:
        more = {
            vertex
            for vertex in deleted - reached
            if tq.incoming[vertex] & reached
        }
        if not more:
            return reached == deleted
        reached |= more


def ladder_good(tq: TranslationQuiver, deleted) -> bool:
    """Exact positive-part factor ladder on one deleted set."""
    deleted = set(deleted)

    def theta(vector):
        answer = {vertex: 0 for vertex in deleted}
        for vertex, coefficient in vector.items():
            if coefficient:
                for predecessor in tq.incoming[vertex] & deleted:
                    answer[predecessor] += coefficient
        return answer

    def translated(vector):
        answer = {vertex: 0 for vertex in deleted}
        for vertex, coefficient in vector.items():
            translated_vertex = tq.tau.get(vertex)
            if (
                coefficient
                and translated_vertex in deleted
                and (tq.incoming[vertex] & deleted)
            ):
                answer[translated_vertex] += coefficient
        return answer

    for start in deleted:
        if start in tq.projective:
            continue
        older = {vertex: int(vertex == start) for vertex in deleted}
        current = theta(older)
        for _ in range(100):
            if any(current[p] for p in deleted & tq.projective):
                break
            if not any(current.values()):
                return False
            theta_current = theta(current)
            translate_older = translated(older)
            older, current = current, {
                vertex: max(
                    0, theta_current[vertex] - translate_older[vertex]
                )
                for vertex in deleted
            }
        else:
            raise AssertionError("nonterminating ladder on a genuine AR mesh")
    return True


def marked_hooks(tq: TranslationQuiver, deleted):
    """Corrected hooks, including the nonprojective-middle condition."""
    deleted = set(deleted)
    hooks = []
    for endpoint in deleted:
        translated = tq.tau.get(endpoint)
        if translated not in deleted:
            continue
        predecessors = tq.incoming[endpoint] & deleted
        if len(predecessors) != 1:
            continue
        middle = next(iter(predecessors))
        if middle in tq.projective or middle == translated:
            continue
        if tq.incoming[middle] & deleted == {translated}:
            hooks.append((translated, middle, endpoint))
    return hooks


def direct_satellite_incidence(tq: TranslationQuiver):
    """Sum the literal fourth-vertex formulas over admissible hooks."""
    total = 0
    wall_hooks = 0
    for endpoint, translated in tq.tau.items():
        for middle in tq.incoming[endpoint]:
            if (
                middle in tq.projective
                or middle == translated
                or endpoint in tq.incoming[middle]
            ):
                continue
            middle_in = tq.incoming[middle]
            endpoint_in = tq.incoming[endpoint]
            if translated in tq.projective:
                wall_hooks += 1
                spectators = tq.projective - (middle_in | endpoint_in)
                fed = (
                    (tq.outgoing[middle] | tq.outgoing[endpoint])
                    - tq.projective
                    - middle_in
                    - endpoint_in
                    - {endpoint}
                )
                total += len(spectators) + len(fed)
            else:
                feeders = (
                    (tq.projective & tq.incoming[translated])
                    - middle_in
                    - endpoint_in
                )
                total += len(feeders)
    return total, wall_hooks


def inspect_side(name: str, side: str, tq: TranslationQuiver):
    rooted_count = killed = hook_incidence = double_sets = good = 0
    maximum_hooks = 0
    for deleted in combinations(range(tq.n), 4):
        is_rooted = rooted(tq, deleted)
        is_good = ladder_good(tq, deleted)
        good += int(is_good)
        if not is_rooted:
            if is_good:
                raise AssertionError((name, side, "good but unrooted", deleted))
            continue

        rooted_count += 1
        hooks = marked_hooks(tq, deleted)
        maximum_hooks = max(maximum_hooks, len(hooks))
        is_killed = not is_good
        killed += int(is_killed)
        hook_incidence += len(hooks)
        double_sets += int(len(hooks) == 2)
        if is_killed != bool(hooks):
            raise AssertionError((name, side, "hook law", deleted, hooks))
        if len(hooks) > 2:
            raise AssertionError((name, side, "too many hooks", deleted, hooks))
        if len(hooks) == 2:
            first, second = hooks
            chained = (
                first[2] == second[1] and first[1] == second[0]
            ) or (
                second[2] == first[1] and second[1] == first[0]
            )
            if not chained:
                raise AssertionError(
                    (name, side, "non-rigid double", deleted, hooks)
                )

    direct_satellites, q0 = direct_satellite_incidence(tq)
    signed_e = sum(term.sign for term in e1_terms(tq))
    descent_matrix, raw_b, ptau = descent_orbit_matrix(tq)
    raw_b_formula = raw_b - sum(descent_matrix.values()) - ptau

    checks = {
        "good_equals_rooted_minus_killed": good == rooted_count - killed,
        "kill_equals_hook_minus_double": killed == hook_incidence - double_sets,
        "hook_equals_direct_satellites": hook_incidence == direct_satellites,
        "hook_equals_q0_plus_e": (
            hook_incidence == len(tq.projective) * q0 + signed_e
        ),
        "double_equals_raw_b_formula": double_sets == raw_b_formula,
    }
    if not all(checks.values()):
        raise AssertionError((name, side, checks))

    return {
        "side": side,
        "rooted": rooted_count,
        "killed": killed,
        "good": good,
        "hook_incidence": hook_incidence,
        "double_sets": double_sets,
        "direct_satellites": direct_satellites,
        "q0": q0,
        "signed_e": signed_e,
        "raw_b": raw_b,
        "descent": sum(descent_matrix.values()),
        "ptau": ptau,
        "raw_b_formula": raw_b_formula,
        "maximum_hooks": maximum_hooks,
        "checks": checks,
    }


def write_summary(payload):
    lines = [
        "# Integrated corank-four assembly control",
        "",
        "- Date: 2026-07-13",
        "- Script: `experiments/op-invariance/corank4_complete_assembly_control.py`",
        "- Data: `data/op-invariance/corank4_complete_assembly_control.json`",
        f"- Command: `{COMMAND}`",
        "- Convention: right modules; valuation-one AR mesh; a four-set is deleted; corrected marked hooks require nonprojective middle; `E=-M2-M3+M5+M6`; S is the reversed mesh.",
        "- Scope: every four-subset, both sides, of all 16 fixed genuine AR meshes in `ladder_law_full_verification_v1.json`.",
        "",
        "For each side the script independently computes rootedness, the positive-part factor ladder, corrected marked hooks, literal satellite choices, signed E1 channels, and the raw B4 descent formula. It asserts casewise:",
        "",
        "```text",
        "good=R-K,       K=W-B,",
        "W=direct satellites=|P|q0+sum E,",
        "B=raw-descent-ptau.",
        "```",
        "",
        "| case | n | R | K | good | W | B | q0 | sum E |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in payload["rows"]:
        common = row["Q"]
        lines.append(
            f"| `{row['name']}` | {row['n']} | {common['rooted']} "
            f"| {common['killed']} | {common['good']} "
            f"| {common['hook_incidence']} | {common['double_sets']} "
            f"| {common['q0']} | {common['signed_e']} |"
        )
    aggregate = payload["aggregate_Q"]
    lines += [
        "",
        "Every Q row equals its S row in all assembly scalars. Aggregate per side:",
        "",
        "```text",
        f"R={aggregate['rooted']}, K={aggregate['killed']}, "
        f"good={aggregate['good']}, W={aggregate['hook_incidence']}, "
        f"B={aggregate['double_sets']}, q0={aggregate['q0']}, "
        f"sum E={aggregate['signed_e']}.",
        "```",
        "",
        "**Verdict:** all integrated identities pass. This is a finite handedness/assembly control, not proof of the structural theorems.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n")


def main():
    document = json.loads(SOURCE.read_text())
    rows = []
    for name, mesh in document["mesh_data"].items():
        original = TranslationQuiver.from_mesh(mesh)
        q_row = inspect_side(name, "Q", original)
        s_row = inspect_side(name, "S", original.dual())
        comparable = [
            "rooted",
            "killed",
            "good",
            "hook_incidence",
            "double_sets",
            "direct_satellites",
            "q0",
            "signed_e",
            "raw_b_formula",
        ]
        if any(q_row[key] != s_row[key] for key in comparable):
            raise AssertionError((name, "Q/S scalar mismatch", q_row, s_row))
        rows.append({"name": name, "n": original.n, "Q": q_row, "S": s_row})

    aggregate_keys = [
        "rooted",
        "killed",
        "good",
        "hook_incidence",
        "double_sets",
        "q0",
        "signed_e",
    ]
    aggregate_q = {
        key: sum(row["Q"][key] for row in rows) for key in aggregate_keys
    }
    aggregate_s = {
        key: sum(row["S"][key] for row in rows) for key in aggregate_keys
    }
    payload = {
        "name": "corank4_complete_assembly_control",
        "date": "2026-07-13",
        "command": COMMAND,
        "conventions": (
            "Right modules; valuation-one AR mesh; deleted four-sets; "
            "corrected marked hook has nonprojective middle; "
            "E=-M2-M3+M5+M6; S is the reversed mesh."
        ),
        "scope": (
            "Every four-subset on both sides of all 16 fixed genuine AR "
            "meshes in ladder_law_full_verification_v1.json."
        ),
        "source": "data/op-invariance/ladder_law_full_verification_v1.json",
        "cases": len(rows),
        "sides": 2 * len(rows),
        "all_checks_pass": True,
        "aggregate_Q": aggregate_q,
        "aggregate_S": aggregate_s,
        "rows": rows,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    write_summary(payload)
    print(json.dumps({
        "cases": payload["cases"],
        "sides": payload["sides"],
        "aggregate_Q": aggregate_q,
        "aggregate_S": aggregate_s,
        "all_checks_pass": True,
        "data": str(OUT_JSON.relative_to(ROOT)),
        "result": str(OUT_MD.relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()
