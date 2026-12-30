"""Exact singleton-rejection amplifier controls over GF(2).

The selected bases are radical-square-zero two-step fans

    i -> u_1,...,u_r -> j

with every length-two path zero.  The two ``tail'' cases add u_1 -> t;
this makes the two separated Dynkin components asymmetric while preserving
rad(P_i) ~= I_j/soc(I_j).  The inverse socle insertion identifies the r
paths i -> u_l -> j instead of killing them.  Its common path spans the
socle of a projective-injective module.

For each fixed case QPA supplies one exact indecomposable list.  Quotient
closure uses all Hom-image spans and submodule closure uses joint kernels.
The script checks the admissible pair, the projective-injective insertion,
the one-new-indecomposable count, both OP profiles, and both rooted rejection
recurrences.

Run from the repository root:

    bash tools/uv-run python experiments/op-invariance/rejection_amplifier_probe.py
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))
sys.path.insert(0, str(REPO_ROOT / "experiments" / "faithful-coefficient"))

from subcat.faithful_oracle import oracle_program, parse_oracle
from subcat.qpa_pipeline_lib import run_gap_program
from faithful_orbit_graded_qpa import StratumMachine

OUT_JSON = REPO_ROOT / "data" / "op-invariance" / "rejection_amplifier_probe.json"
OUT_MD = REPO_ROOT / "results" / "op-invariance" / "rejection_amplifier_probe.md"

PAIR_EXTRA = r'''
for p in projidx do
  rp := Source(RadicalOfModuleInclusion(mods[p]));
  for z in injidx do
    ci := CoKernel(SocleOfModuleInclusion(mods[z]));
    admiss := false;
    if Dimension(rp) = Dimension(ci) then
      if Dimension(rp) = 0 then admiss := true;
      else admiss := IsomorphicModules(rp,ci); fi;
    fi;
    if admiss then Print("ADMISS ",p," ",z,"\n"); fi;
    if Dimension(mods[p]) = Dimension(mods[z]) and
       IsomorphicModules(mods[p],mods[z]) then
      Print("PROJINJ ",p," ",z,"\n");
    fi;
  od;
od;
'''


def two_step_fan(r: int, tail: bool) -> dict:
    mids = [f"u{k}" for k in range(1, r + 1)]
    vertices = ["i", *mids, "j"] + (["t"] if tail else [])
    arrows = []
    for k, u in enumerate(mids, 1):
        arrows.extend([(f"a{k}", "i", u), (f"b{k}", u, "j")])
    if tail:
        arrows.append(("c", "u1", "t"))
    mono = [
        [a, b]
        for a, _source, target in arrows
        for b, source, _target in arrows
        if target == source
    ]
    return {"vertices": vertices, "arrows": arrows, "mono": mono, "bi": []}


def inverse_insertion(base: dict, r: int) -> dict:
    distinguished = {("a1", "b1"), *[(f"a{k}", f"b{k}") for k in range(2, r + 1)]}
    mono = [path for path in base["mono"] if tuple(path) not in distinguished]
    bi = [([f"a{k}", f"b{k}"], ["a1", "b1"]) for k in range(2, r + 1)]
    return {**base, "mono": mono, "bi": bi}


CASES = [
    ("one_arm", 1, False, "2A2 + 2A1"),
    ("two_arm", 2, False, "A3 + A3 + 2A1"),
    ("two_arm_asymmetric_tail", 2, True, "A3 + A4 + 3A1"),
    ("three_arm", 3, False, "2D4 + 2A1"),
    ("three_arm_asymmetric_tail", 3, True, "D4 + D5 + 3A1"),
]


def add_poly(left: list[int], right: list[int], shift_right: int = 0) -> list[int]:
    out = [0] * max(len(left), len(right) + shift_right)
    for i, value in enumerate(left):
        out[i] += value
    for i, value in enumerate(right):
        out[i + shift_right] += value
    return out


def profile(masks: list[int], n: int, anchor: int | None = None) -> list[int]:
    counts = Counter(
        mask.bit_count()
        for mask in masks
        if anchor is None or mask & (1 << anchor)
    )
    return [counts.get(rank, 0) for rank in range(n + 1)]


def pair_lines(output: str, label: str) -> set[tuple[int, int]]:
    found = set()
    for line in output.replace("\\\n", "").splitlines():
        parts = line.split()
        if parts and parts[0] == label:
            found.add((int(parts[1]) - 1, int(parts[2]) - 1))
    return found


def run_algebra(config: dict, timeout: int = 900) -> dict:
    program = oracle_program(config).replace("\nQUIT;", "\n" + PAIR_EXTRA + "\nQUIT;")
    status, output = run_gap_program(program, timeout)
    if status != "ok":
        raise RuntimeError(f"QPA failed: {status}: {output[-2000:]}")
    parsed = parse_oracle(output)
    machine = StratumMachine(parsed)
    q_masks = machine.stratum(machine.q_close, 0)
    s_masks = machine.stratum(machine.s_close, 0)
    return {
        "parsed": parsed,
        "q_masks": q_masks,
        "s_masks": s_masks,
        "admissible_pairs": pair_lines(output, "ADMISS"),
        "projective_injective_pairs": pair_lines(output, "PROJINJ"),
    }


def anchored_pair(run: dict, config: dict) -> tuple[int, int]:
    parsed = run["parsed"]
    i_pos = config["vertices"].index("i")
    j_pos = config["vertices"].index("j")
    projective = next(
        p for p in parsed["projectives"]
        if parsed["metadata"][p]["top_vector"][i_pos] == 1
    )
    injective = next(
        z for z in parsed["injectives"]
        if parsed["metadata"][z]["socle_vector"][j_pos] == 1
    )
    return projective, injective


def run_case(name: str, r: int, tail: bool, separated_type: str) -> dict:
    base = two_step_fan(r, tail)
    insertion = inverse_insertion(base, r)
    base_run = run_algebra(base)
    insertion_run = run_algebra(insertion)
    p_base, i_base = anchored_pair(base_run, base)
    x_proj, x_inj = anchored_pair(insertion_run, insertion)

    if (p_base, i_base) not in base_run["admissible_pairs"]:
        raise AssertionError(f"{name}: rad P_i is not I_j/soc I_j")
    if (x_proj, x_inj) not in insertion_run["projective_injective_pairs"]:
        raise AssertionError(f"{name}: inserted projective is not injective")

    n_base = len(base_run["parsed"]["dimensions"])
    n_insert = len(insertion_run["parsed"]["dimensions"])
    if n_insert != n_base + 1:
        raise AssertionError(f"{name}: insertion did not add exactly one indecomposable")

    q_base = profile(base_run["q_masks"], n_base)
    s_base = profile(base_run["s_masks"], n_base)
    phi_q = profile(base_run["q_masks"], n_base, p_base)
    phi_s = profile(base_run["s_masks"], n_base, i_base)
    q_insert = profile(insertion_run["q_masks"], n_insert)
    s_insert = profile(insertion_run["s_masks"], n_insert)
    predicted_q = add_poly(q_base, phi_q, 1)
    predicted_s = add_poly(s_base, phi_s, 1)

    checks = {
        "base_op": q_base == s_base,
        "rooted_compensation": phi_q == phi_s,
        "insertion_op": q_insert == s_insert,
        "q_recurrence": q_insert == predicted_q,
        "s_recurrence": s_insert == predicted_s,
    }
    if not all(checks.values()):
        raise AssertionError(f"{name}: failed checks {checks}")

    return {
        "case": name,
        "r": r,
        "asymmetric_tail": tail,
        "base_config": base,
        "insertion_config": insertion,
        "separated_graph_type": separated_type,
        "base_module_count": n_base,
        "insertion_module_count": n_insert,
        "base_closed_set_count": len(base_run["q_masks"]),
        "insertion_closed_set_count": len(insertion_run["q_masks"]),
        "base_anchor_indices_1_based": [p_base + 1, i_base + 1],
        "insertion_projective_injective_indices_1_based": [x_proj + 1, x_inj + 1],
        "base_profile": q_base,
        "rooted_profile": phi_q,
        "insertion_profile": q_insert,
        "checks": checks,
    }


def render_md(payload: dict) -> str:
    lines = [
        "# Singleton-rejection amplifier probe",
        "",
        f"Date: {payload['created_at']}",
        "",
        "Script: `experiments/op-invariance/rejection_amplifier_probe.py`",
        "",
        "Command: `bash tools/uv-run python experiments/op-invariance/rejection_amplifier_probe.py`",
        "",
        "Conventions: split basic algebras over GF(2), right modules; quotient closure",
        "uses spans of all Hom images from arbitrary direct sums, and submodule closure",
        "uses joint kernels.  Each base is radical-square-zero.  The insertion makes",
        "all paths `a_k b_k` equal; their common value is the singleton socle ideal.",
        "",
        "| case | separated graph of base | ind B -> ind A | #closed B -> A | rooted equality | recurrences | OP(A) |",
        "|---|---|---:|---:|---|---|---|",
    ]
    for row in payload["rows"]:
        checks = row["checks"]
        lines.append(
            f"| {row['case']} | {row['separated_graph_type']} | "
            f"{row['base_module_count']} -> {row['insertion_module_count']} | "
            f"{row['base_closed_set_count']} -> {row['insertion_closed_set_count']} | "
            f"{checks['rooted_compensation']} | "
            f"{checks['q_recurrence'] and checks['s_recurrence']} | "
            f"{checks['insertion_op']} |"
        )
    lines += [
        "",
        "The two tail rows are the asymmetric controls: the marked projective and",
        "injective sit in separated components of different Dynkin types, so their",
        "equality is not induced by an automorphism interchanging those components.",
        "All coefficient arrays are stored in the paired JSON certificate.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    rows = []
    for spec in CASES:
        row = run_case(*spec)
        rows.append(row)
        print(
            f"{row['case']:30s} ind={row['base_module_count']}->{row['insertion_module_count']} "
            f"closed={row['base_closed_set_count']}->{row['insertion_closed_set_count']} "
            "rooted=match recurrences=match OP=match",
            flush=True,
        )
    payload = {
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M JST"),
        "statement": "Exact legal singleton projective-injective insertions over selected radical-square-zero Dynkin bases do not amplify rooted defects.",
        "command": "bash tools/uv-run python experiments/op-invariance/rejection_amplifier_probe.py",
        "conventions": "right modules over GF(2); all-Hom-image Fac closure and joint-kernel Sub closure",
        "rows": rows,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=1) + "\n")
    OUT_MD.write_text(render_md(payload))
    print(f"wrote {OUT_JSON}")
    print(f"wrote {OUT_MD}")


if __name__ == "__main__":
    main()
