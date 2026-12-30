"""Complete OP check for classical tilted algebras of one D4 orientation.

Over GF(2), enumerate every basic classical tilting module for the hereditary
source-star D4 algebra, construct its opposite endomorphism algebra, enumerate
all indecomposables by QPA, and compare exact direct-sum Fac and joint-kernel
Sub profiles.  This is a complete fixed D4 tilting class, not a general tilted-
Dynkin theorem or an open-ended census.
"""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

import subcat.nonsb_op_test as oracle
from subcat.qpa_pipeline_lib import run_gap_program


ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "data/op-invariance/tilted_d4_complete_op_probe.json"
OUT_MD = ROOT / "results/op-invariance/tilted_d4_complete_op_probe.md"

D4 = {
    "vertices": ["0", "1", "2", "3"],
    "arrows": [("a", "0", "1"), ("b", "0", "2"), ("c", "0", "3")],
    "mono": [],
    "bi": [],
}

MARKER = "mods := ShallowCopy(IndecProjectiveModules(A));;"
ORIGINAL_GAP_PROGRAM = oracle.gap_program

EXPECTED_TILTS = [
    [1, 2, 3, 4], [1, 2, 3, 12], [1, 2, 4, 11], [1, 2, 11, 12],
    [1, 3, 4, 10], [1, 3, 10, 12], [1, 4, 10, 11], [1, 10, 11, 12],
    [2, 6, 11, 12], [3, 7, 10, 12], [4, 8, 10, 11], [5, 6, 7, 8],
    [6, 7, 8, 9], [6, 7, 9, 12], [6, 8, 9, 11], [6, 9, 11, 12],
    [7, 8, 9, 10], [7, 9, 10, 12], [8, 9, 10, 11], [9, 10, 11, 12],
]

PROFILE_12 = [1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]
PROFILE_11 = [1, 4, 10, 18, 25, 29, 28, 23, 16, 9, 4, 1]
PROFILE_11_TILTS = {(2, 6, 11, 12), (3, 7, 10, 12), (4, 8, 10, 11)}


def base_prefix() -> str:
    program = ORIGINAL_GAP_PROGRAM(D4)
    return program[: program.index(MARKER)]


def enumerate_base_modules() -> str:
    return r'''
oldmods := ShallowCopy(IndecProjectiveModules(A));;
oldaddnew := function(U)
  if Dimension(U) = 0 then return false; fi;
  if ForAny(oldmods, V -> DimensionVector(V) = DimensionVector(U)
        and IsomorphicModules(V, U)) then return false; fi;
  Add(oldmods, U); return true;
end;;
for oldN in IndecInjectiveModules(A) do oldaddnew(oldN); od;
for oldN in SimpleModules(A) do oldaddnew(oldN); od;
oldchanged := true;;
while oldchanged and Length(oldmods) < 60 do
  oldchanged := false;;
  oldk := 1;;
  while oldk <= Length(oldmods) and Length(oldmods) < 60 do
    oldM := oldmods[oldk];;
    if not IsProjectiveModule(oldM) then
      oldass := AlmostSplitSequence(oldM);;
      if oldaddnew(Source(oldass[1])) then oldchanged := true; fi;
      for oldN in DecomposeModule(Range(oldass[1])) do
        if oldaddnew(oldN) then oldchanged := true; fi;
      od;
    fi;
    if not IsInjectiveModule(oldM) then
      if oldaddnew(TrD(oldM)) then oldchanged := true; fi;
    fi;
    oldk := oldk + 1;;
  od;
od;;
'''


def enumerate_tilting_indices() -> list[list[int]]:
    program = base_prefix() + enumerate_base_modules() + r'''
Print("OLD_N ", Length(oldmods), "\n");
for ids in Combinations([1..Length(oldmods)], 4) do
  Tmods := oldmods{ids};;
  Tsum := DirectSumOfQPAModules(Tmods);;
  if TiltingModule(Tsum, 1) <> false then
    Print("TILT ", JoinStringsWithSeparator(List(ids, String), ","), "\n");
  fi;
od;
'''
    status, output = run_gap_program(program, 600)
    if status != "ok":
        raise RuntimeError(output[-2000:])
    old_n_lines = [line for line in output.splitlines() if line.startswith("OLD_N ")]
    if old_n_lines != ["OLD_N 12"]:
        raise AssertionError(old_n_lines)
    tilts = [
        [int(value) for value in line.split()[1].split(",")]
        for line in output.splitlines()
        if line.startswith("TILT ")
    ]
    if tilts != EXPECTED_TILTS:
        raise AssertionError((tilts, EXPECTED_TILTS))
    return tilts


def tilted_gap_program(indices: list[int]) -> str:
    base = ORIGINAL_GAP_PROGRAM(D4)
    tail = base[base.index(MARKER) :]
    selected = ",".join(map(str, indices))
    return base_prefix() + enumerate_base_modules() + f'''
Tmods := oldmods{{[{selected}]}};;
Tsum := DirectSumOfQPAModules(Tmods);;
if TiltingModule(Tsum, 1) = false then Error("selected module is not tilting"); fi;;
B0 := EndOfBasicModuleAsQuiverAlgebra(Tmods);;
A := OppositeAlgebra(B0);;
''' + tail


def expected_profile(indices: list[int]) -> list[int]:
    return PROFILE_11 if tuple(indices) in PROFILE_11_TILTS else PROFILE_12


def render(payload: dict) -> str:
    lines = [
        "# Complete classical tilted-D4 OP probe",
        "",
        f"Date: `{payload['date']}`",
        "",
        f"Command: `{payload['command']}`",
        "",
        "Conventions: right modules over `GF(2)`; every target is the opposite",
        "endomorphism algebra of a basic classical tilting module for hereditary",
        "`D4` with source-star orientation. Fac uses all direct-sum Hom images and",
        "Sub uses the independent joint-kernel test.",
        "",
        f"- Classical tilting modules: `{payload['tilting_module_count']}` (complete).",
        f"- OP matches: `{payload['op_match_count']}/{payload['tilting_module_count']}`.",
        "- Targets with 12 indecomposables: `17`; common profile",
        f"  `{PROFILE_12}`.",
        "- Targets with 11 indecomposables: `3`; common non-palindromic profile",
        f"  `{PROFILE_11}`.",
        "",
        "The source list is exhaustive among four-summand basic modules: QPA",
        "tests every 4-subset of the 12 hereditary D4 indecomposables with",
        "`TiltingModule(-,1)`. This is a complete fixed D4 result, not a theorem",
        "for all tilted Dynkin algebras.",
        "",
        "| tilt indices | target indecs | closed sets | OP |",
        "|---|---:|---:|---|",
    ]
    for row in payload["rows"]:
        lines.append(
            f"| `{row['tilting_indices']}` | {row['target_indec_count']} | "
            f"{row['closed_set_total']} | {'MATCH' if row['op_ok'] else 'FAIL'} |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    tilts = enumerate_tilting_indices()
    original_builder = oracle.gap_program
    rows = []
    try:
        for indices in tilts:
            oracle.gap_program = (
                lambda _cfg, indices=indices: tilted_gap_program(indices)
            )
            quotient, submodule, error = oracle.profiles(
                {"vertices": ["dummy"]}, want_sub=True, timeout=600
            )
            if error is not None or quotient is None or submodule is None:
                raise RuntimeError((indices, error))
            expected = expected_profile(indices)
            if quotient != expected or submodule != expected:
                raise AssertionError((indices, quotient, submodule, expected))
            rows.append(
                {
                    "tilting_indices": indices,
                    "target_indec_count": len(quotient) - 1,
                    "profile_Q": quotient,
                    "profile_S": submodule,
                    "closed_set_total": sum(quotient),
                    "palindromic": quotient == list(reversed(quotient)),
                    "op_ok": True,
                }
            )
    finally:
        oracle.gap_program = original_builder

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    command = (
        "bash tools/uv-run python "
        "experiments/op-invariance/tilted_d4_complete_op_probe.py"
    )
    payload = {
        "date": now,
        "command": command,
        "field": "GF(2)",
        "module_convention": "right modules",
        "scope": (
            "all 20 classical tilting modules for hereditary source-star D4; "
            "their opposite endomorphism algebras"
        ),
        "representation_finite_reason": (
            "each target is a tilted algebra of Dynkin type D4; QPA also "
            "enumerates the complete finite indecomposable list used below"
        ),
        "base_indec_count": 12,
        "tilting_module_count": len(tilts),
        "op_match_count": sum(row["op_ok"] for row in rows),
        "profile_class_counts": {"12_indec": 17, "11_indec": 3},
        "rows": rows,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    OUT_MD.write_text(render(payload), encoding="utf-8")
    print(
        json.dumps(
            {
                "tilting_module_count": len(tilts),
                "op_match_count": payload["op_match_count"],
                "profile_class_counts": payload["profile_class_counts"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
