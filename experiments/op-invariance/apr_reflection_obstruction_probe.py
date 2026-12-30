"""Targeted APR-reflection obstruction battery for Conjecture OP.

For a simple projective at the selected sink, construct the classical APR
tilting module

    T = (sum of the other indecomposable projectives) + TrD(S)

and the right-module target algebra End_A(T)^op.  We compute exact Fac/Sub
Horn profiles of A and of the APR target over GF(2).  For the radical-square-
zero A3 and crossing controls we also transport every residual quotient-closed
state through the dimension-vector identification supplied by Hom_A(T,-),
force the new APR simple, take ambient Fac closure in the target, and record
the state-dependent rank defect.

This is a fixed obstruction probe, not a census.
"""
from __future__ import annotations

import argparse
import ast
import json
import os
import tempfile
from collections import Counter, deque
from datetime import datetime
from pathlib import Path

from subcat import nonsb_op_test as nt


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_JSON = REPO_ROOT / "data/op-invariance/apr_reflection_obstruction_probe.json"
DEFAULT_MD = REPO_ROOT / "results/op-invariance/apr_reflection_obstruction_probe.md"


CASES = {
    "A2_hereditary": {
        "cfg": {
            "vertices": ["1", "2"],
            "arrows": [("a", "1", "2")],
            "mono": [],
            "bi": [],
        },
        "sink": 2,
        "expected_A": [1, 2, 2, 1],
        "expected_B": [1, 2, 2, 1],
    },
    "A3_hereditary": {
        "cfg": {
            "vertices": ["1", "2", "3"],
            "arrows": [("a", "1", "2"), ("b", "2", "3")],
            "mono": [],
            "bi": [],
        },
        "sink": 3,
        "expected_A": [1, 3, 5, 6, 5, 3, 1],
        "expected_B": [1, 3, 5, 6, 5, 3, 1],
    },
    "A3_radical_square_zero": {
        "cfg": {
            "vertices": ["1", "2", "3"],
            "arrows": [("a", "1", "2"), ("b", "2", "3")],
            "mono": [["a", "b"]],
            "bi": [],
        },
        "sink": 3,
        "expected_A": [1, 3, 5, 5, 3, 1],
        "expected_B": [1, 3, 5, 6, 5, 3, 1],
    },
    "D4_hereditary": {
        "cfg": {
            "vertices": ["0", "1", "2", "3"],
            "arrows": [
                ("a", "0", "1"),
                ("b", "0", "2"),
                ("c", "0", "3"),
            ],
            "mono": [],
            "bi": [],
        },
        "sink": 2,
        "expected_A": [1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1],
        "expected_B": [1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1],
    },
    # This is the opposite of 1-a->2, x:2->2, ax=0, x^3=0.  APR at
    # its sink is the dual/source reflection of the original lollipop.
    "lollipop_source_dual": {
        "cfg": {
            "vertices": ["1", "2"],
            "arrows": [("x", "2", "2"), ("a", "2", "1")],
            "mono": [["x", "a"], ["x", "x", "x"]],
            "bi": [],
        },
        "sink": 1,
        "expected_A": [1, 2, 3, 4, 4, 3, 2, 1],
        "expected_B": [1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 2, 1],
    },
    "crossing": {
        "cfg": {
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
        "sink": 4,
        "expected_A": [1, 5, 14, 30, 51, 71, 83, 82, 69, 49, 29, 14, 5, 1],
        "expected_B": [1, 5, 14, 29, 49, 70, 86, 92, 86, 70, 49, 29, 14, 5, 1],
    },
}


# QPA's deterministic knitting order starts with the indecomposable
# projectives.  The maps below identify the non-exceptional A modules with
# their Hom_A(T,-) images in the APR target.  In both cases every listed
# dimension vector is unique, so this identification is unambiguous.
DEFECT_SPECS = {
    "A3_radical_square_zero": {
        "deleted_A_index": 2,
        "A_to_B": {0: 0, 1: 1, 3: 3, 4: 2},
        "new_simple_B_index": 5,
        "mixed_B_index": 4,
        "expected_defect_histogram": {0: 6, 1: 3},
        "expected_saturated_profile": [0, 1, 2, 2, 2, 1, 1],
    },
    "crossing": {
        "deleted_A_index": 3,
        "A_to_B": {
            0: 0,
            1: 1,
            2: 2,
            4: 3,
            5: 5,
            6: 6,
            7: 7,
            8: 11,
            9: 4,
            10: 9,
            11: 13,
            12: 12,
        },
        "new_simple_B_index": 10,
        "mixed_B_index": 8,
        "expected_defect_histogram": {0: 96, 1: 156},
        "expected_saturated_profile": [
            0, 1, 4, 9, 16, 24, 31, 36, 37, 34, 27, 18, 10, 4, 1
        ],
    },
}


ORIGINAL_GAP_PROGRAM = nt.gap_program


def apr_gap_program(cfg: dict) -> str:
    """Insert the APR tilt between construction and module knitting."""
    program = ORIGINAL_GAP_PROGRAM(cfg)
    marker = "mods := ShallowCopy(IndecProjectiveModules(A));;"
    sink = int(cfg["_apr_sink"])
    insertion = f"""
Pold := IndecProjectiveModules(A);;
Sold := Pold[{sink}];;
Nold := TrD(Sold);;
Tmods := Concatenation(
  Pold{{Filtered([1..Length(Pold)], i -> i <> {sink})}}, [Nold]);;
Tsum := DirectSumOfQPAModules(Tmods);;
if TiltingModule(Tsum, 1) = false then
  Error("selected APR module is not a tilting module of projective dimension at most one");
fi;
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
  oldchanged := false;
  oldk := 1;
  while oldk <= Length(oldmods) and Length(oldmods) < 60 do
    oldM := oldmods[oldk];
    if not IsProjectiveModule(oldM) then
      oldass := AlmostSplitSequence(oldM);
      if oldaddnew(Source(oldass[1])) then oldchanged := true; fi;
      for oldN in DecomposeModule(Range(oldass[1])) do
        if oldaddnew(oldN) then oldchanged := true; fi;
      od;
    fi;
    if not IsInjectiveModule(oldM) then
      if oldaddnew(TrD(oldM)) then oldchanged := true; fi;
    fi;
    oldk := oldk + 1;
  od;
od;
Print("APR_A_DVECS ", List(oldmods, DimensionVector), "\\n");
Print("APR_F_DVECS ", List(oldmods,
  oldM -> List(Tmods, oldN -> Length(HomOverAlgebra(oldN, oldM)))), "\\n");
B0 := EndOfBasicModuleAsQuiverAlgebra(Tmods);;
A := OppositeAlgebra(B0);;
"""
    if marker not in program:
        raise RuntimeError("nonsb_op_test GAP marker changed")
    program = program.replace(marker, insertion + "\n" + marker, 1)
    dims_marker = 'Print("DIMS ", JoinStringsWithSeparator'
    if dims_marker not in program:
        raise RuntimeError("nonsb_op_test dimension marker changed")
    return program.replace(
        dims_marker,
        'Print("APR_B_DVECS ", List(mods, DimensionVector), "\\n");\n'
        + dims_marker,
        1,
    )


def profile_with_horn_dump(
    cfg: dict,
    *,
    gap_builder,
    dump_prefix: Path,
    timeout: int,
) -> tuple[list[int], list[int], Path, str]:
    old_builder = nt.gap_program
    old_runner = nt.run_gap_program
    old_prefix = os.environ.get("OP_PROFILE_DUMP_PREFIX")
    captured: list[str] = []

    def capturing_runner(program: str, timeout_value: int | None):
        result = old_runner(program, timeout_value)
        captured.append(result[1])
        return result

    nt.gap_program = gap_builder
    nt.run_gap_program = capturing_runner
    os.environ["OP_PROFILE_DUMP_PREFIX"] = str(dump_prefix)
    try:
        quotient, submodule, error = nt.profiles(cfg, want_sub=True, timeout=timeout)
    finally:
        nt.gap_program = old_builder
        nt.run_gap_program = old_runner
        if old_prefix is None:
            os.environ.pop("OP_PROFILE_DUMP_PREFIX", None)
        else:
            os.environ["OP_PROFILE_DUMP_PREFIX"] = old_prefix
    if error is not None or quotient is None or submodule is None:
        raise RuntimeError(f"profile computation failed: {error}")
    horn_path = Path(f"{dump_prefix}_FAC_n{len(quotient) - 1}.horn")
    if not horn_path.exists():
        raise RuntimeError(f"missing Horn dump {horn_path}")
    if len(captured) != 1:
        raise RuntimeError(f"expected one GAP run, got {len(captured)}")
    return quotient, submodule, horn_path, captured[0]


def parse_apr_metadata(output: str) -> dict[str, list[list[int]]]:
    joined = output.replace("\\\n", "")
    result: dict[str, list[list[int]]] = {}
    for key in ("APR_A_DVECS", "APR_F_DVECS", "APR_B_DVECS"):
        marker = key + " "
        if joined.count(marker) != 1:
            raise RuntimeError(
                f"expected one {key} marker, got {joined.count(marker)}"
            )
        start = joined.index(marker) + len(marker)
        while start < len(joined) and joined[start].isspace():
            start += 1
        if joined[start] != "[":
            raise RuntimeError(f"{key} marker is not followed by a GAP list")
        depth = 0
        stop = None
        for index in range(start, len(joined)):
            if joined[index] == "[":
                depth += 1
            elif joined[index] == "]":
                depth -= 1
                if depth == 0:
                    stop = index + 1
                    break
        if stop is None:
            raise RuntimeError(f"unterminated list after {key}")
        result[key] = ast.literal_eval(joined[start:stop])
    return result


def parse_horn(path: Path) -> tuple[int, list[tuple[int, int]]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    header = lines[0].split()
    if header[0] not in {"OP_PROFILE_V1", "OP_PROFILE_V2"}:
        raise RuntimeError(f"unexpected Horn header in {path}")
    if header[0] != "OP_PROFILE_V1":
        raise RuntimeError("fixed reflection battery is expected to have at most 64 modules")
    n = int(header[1])
    rules: list[tuple[int, int]] = []
    for line in lines[1:]:
        target_text, premise_text = line.split()
        rules.append((int(premise_text), int(target_text)))
    return n, rules


def horn_closure(seed: int, rules: list[tuple[int, int]]) -> int:
    current = seed
    while True:
        previous = current
        for premise, target in rules:
            if premise & ~current == 0:
                current |= 1 << target
        if current == previous:
            return current


def closed_family(n: int, rules: list[tuple[int, int]]) -> set[int]:
    bottom = horn_closure(0, rules)
    family = {bottom}
    queue = deque([bottom])
    while queue:
        state = queue.popleft()
        for index in range(n):
            closed = horn_closure(state | (1 << index), rules)
            if closed not in family:
                family.add(closed)
                queue.append(closed)
    return family


def reflection_defect_record(
    spec: dict,
    A_horn: Path,
    B_horn: Path,
    metadata: dict[str, list[list[int]]],
) -> dict:
    n_A, A_rules = parse_horn(A_horn)
    n_B, B_rules = parse_horn(B_horn)
    deleted = int(spec["deleted_A_index"])
    A_dvecs = metadata["APR_A_DVECS"]
    F_dvecs = metadata["APR_F_DVECS"]
    B_dvecs = metadata["APR_B_DVECS"]
    if len(A_dvecs) != n_A or len(F_dvecs) != n_A or len(B_dvecs) != n_B:
        raise AssertionError("APR metadata and Horn sizes disagree")
    if any(F_dvecs[deleted]):
        raise AssertionError("the deleted simple should be killed by Hom_A(T,-)")
    for source, target in spec["A_to_B"].items():
        if F_dvecs[int(source)] != B_dvecs[int(target)]:
            raise AssertionError(
                f"Hom dimension-vector map failed at A{source}->B{target}"
            )
    mapped_B = {int(target) for target in spec["A_to_B"].values()}
    outside_B = set(range(n_B)) - mapped_B
    expected_outside = {
        int(spec["new_simple_B_index"]),
        int(spec["mixed_B_index"]),
    }
    if outside_B != expected_outside:
        raise AssertionError((outside_B, expected_outside))
    if B_dvecs[int(spec["new_simple_B_index"])] in [
        F_dvecs[index] for index in range(n_A) if index != deleted
    ]:
        raise AssertionError("new APR simple dimension vector is not exceptional")
    if B_dvecs[int(spec["mixed_B_index"])] in [
        F_dvecs[index] for index in range(n_A) if index != deleted
    ]:
        raise AssertionError("mixed module dimension vector is not exceptional")
    residual = sorted(
        state
        for state in closed_family(n_A, A_rules)
        if not state & (1 << deleted)
    )

    transported: list[int] = []
    defects: Counter[int] = Counter()
    mixed_forced = 0
    for state in residual:
        image = 1 << int(spec["new_simple_B_index"])
        for source, target in spec["A_to_B"].items():
            if state & (1 << int(source)):
                image |= 1 << int(target)
        closed = horn_closure(image, B_rules)
        defects[closed.bit_count() - image.bit_count()] += 1
        mixed_bit = 1 << int(spec["mixed_B_index"])
        if not image & mixed_bit and closed & mixed_bit:
            mixed_forced += 1
        transported.append(closed)

    expected_shift_profile = [0] * (n_B + 1)
    for state in residual:
        expected_shift_profile[state.bit_count() + 1] += 1
    saturated_profile = [0] * (n_B + 1)
    for state in transported:
        saturated_profile[state.bit_count()] += 1

    expected_histogram = {
        int(key): int(value)
        for key, value in spec["expected_defect_histogram"].items()
    }
    if dict(defects) != expected_histogram:
        raise AssertionError((dict(defects), expected_histogram))
    if saturated_profile != spec["expected_saturated_profile"]:
        raise AssertionError((saturated_profile, spec["expected_saturated_profile"]))
    if len(set(transported)) != len(transported):
        raise AssertionError("reflected saturation unexpectedly identified two states")

    return {
        "residual_state_count": len(residual),
        "rank_defect_histogram": {str(k): v for k, v in sorted(defects.items())},
        "mixed_module_forced_count": mixed_forced,
        "transport_is_injective_after_saturation": True,
        "A_dimension_vectors": A_dvecs,
        "Hom_T_dimension_vectors": F_dvecs,
        "APR_dimension_vectors": B_dvecs,
        "new_simple_dimension_vector": B_dvecs[int(spec["new_simple_B_index"])],
        "mixed_dimension_vector": B_dvecs[int(spec["mixed_B_index"])],
        "rank_preserving_expected_profile": expected_shift_profile,
        "ambient_Fac_saturated_profile": saturated_profile,
    }


def write_markdown(payload: dict, path: Path) -> None:
    rows = []
    for name, record in payload["cases"].items():
        rows.append(
            f"| {name} | {record['n_indec_A']} | {record['n_indec_APR']} | "
            f"{record['outside_reflected_torsion_free_sector']} | "
            f"{record['mixed_indec_count']} | {record['number_closed_A']} | "
            f"{record['number_closed_APR']} |"
        )
    defect_lines = []
    for name, record in payload["reflection_rank_defects"].items():
        defect_lines.append(
            f"- `{name}`: {record['residual_state_count']} residual states; "
            f"defects `{record['rank_defect_histogram']}`; the mixed module is "
            f"forced in {record['mixed_module_forced_count']} states.  The expected "
            f"rank-shift profile is `{record['rank_preserving_expected_profile']}`, "
            f"whereas ambient Fac saturation gives "
            f"`{record['ambient_Fac_saturated_profile']}`."
        )
    text = f"""# APR reflection obstruction probe

Date: {payload['date']}

Command: `{payload['command']}`

Field and conventions: `GF(2)`, right modules, relations written
left-to-right.  Fac uses all Hom-image spans (quotients of finite direct
sums); Sub uses the independent joint-kernel criterion.  Every selected
`TrD` replacement is checked by QPA to be a tilting module of projective
dimension at most one.

| case | #ind A | #ind APR(A) | outside Hom(T,-) sector | mixed indecs | #closed A | #closed APR(A) |
|---|---:|---:|---:|---:|---:|---:|
{chr(10).join(rows)}

Here “outside Hom(T,-) sector” is `#ind APR(A) - (#ind A - 1)`.  The APR
torsion class coming from the deleted simple contributes one new simple, so
the remaining number is the mixed-indecomposable count.  It is zero in the
hereditary controls, one for radical-square-zero A3 and crossing, and four for
the dual lollipop reflection.

## State-dependent saturation defects

{chr(10).join(defect_lines)}

The radical-square-zero A3 source and its APR target already lie inside the
representation-directed triangular finite-type class.  Thus the changed
number of indecomposables and the nonconstant saturation defect are an exact
obstruction to a rank-preserving full-module APR correspondence beyond the
hereditary/free-sink setting.  The crossing calculation shows the same defect
on a non-palindromic mandatory control, rather than only on a tiny chain.
"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    parser.add_argument("--timeout", type=int, default=300)
    args = parser.parse_args()

    case_records: dict[str, dict] = {}
    defect_records: dict[str, dict] = {}
    with tempfile.TemporaryDirectory(prefix="apr-reflection-") as temporary:
        temp = Path(temporary)
        horn_paths: dict[str, tuple[Path, Path]] = {}
        apr_metadata: dict[str, dict[str, list[list[int]]]] = {}
        for name, case in CASES.items():
            cfg = dict(case["cfg"])
            q_A, s_A, A_horn, _A_output = profile_with_horn_dump(
                cfg,
                gap_builder=ORIGINAL_GAP_PROGRAM,
                dump_prefix=temp / f"{name}_A",
                timeout=args.timeout,
            )
            apr_cfg = dict(cfg)
            apr_cfg["_apr_sink"] = int(case["sink"])
            q_B, s_B, B_horn, B_output = profile_with_horn_dump(
                apr_cfg,
                gap_builder=apr_gap_program,
                dump_prefix=temp / f"{name}_APR",
                timeout=args.timeout,
            )
            if q_A != case["expected_A"] or s_A != q_A:
                raise AssertionError(f"{name}: A profile regression")
            if q_B != case["expected_B"] or s_B != q_B:
                raise AssertionError(f"{name}: APR profile regression")

            n_A = len(q_A) - 1
            n_B = len(q_B) - 1
            outside = n_B - (n_A - 1)
            mixed = outside - 1
            if mixed < 0:
                raise AssertionError(f"{name}: impossible APR sector count")
            case_records[name] = {
                "selected_sink_projective_number": int(case["sink"]),
                "n_indec_A": n_A,
                "n_indec_APR": n_B,
                "outside_reflected_torsion_free_sector": outside,
                "mixed_indec_count": mixed,
                "profile_Q_A_equals_S_A": q_A,
                "profile_Q_APR_equals_S_APR": q_B,
                "number_closed_A": sum(q_A),
                "number_closed_APR": sum(q_B),
            }
            horn_paths[name] = (A_horn, B_horn)
            apr_metadata[name] = parse_apr_metadata(B_output)

        for name, spec in DEFECT_SPECS.items():
            defect_records[name] = reflection_defect_record(
                spec, *horn_paths[name], apr_metadata[name]
            )

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    command = (
        "bash tools/uv-run python "
        "experiments/op-invariance/apr_reflection_obstruction_probe.py"
    )
    payload = {
        "date": now,
        "command": command,
        "field": "GF(2)",
        "module_convention": "right modules",
        "path_convention": "relation words are listed left-to-right",
        "closure_conventions": {
            "Fac": "all Hom-image spans (quotients of finite direct sums)",
            "Sub": "independent joint-kernel criterion",
        },
        "scope": (
            "six fixed APR controls: hereditary A2/A3/D4, radical-square-zero "
            "A3, the source-dual lollipop, and crossing"
        ),
        "cases": case_records,
        "reflection_rank_defects": defect_records,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    write_markdown(payload, args.out_md)
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
