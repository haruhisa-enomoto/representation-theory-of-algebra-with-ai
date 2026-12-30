#!/usr/bin/env python3
"""Test the two meet-lemmas behind partner intersection-closure (Frontier 1).

For a pretorsion theory (T,F) write t = t_T (trace), r_F (reject).  For F_1,
F_2 partners of a common T in L_Q and F_3 := F_1 cap F_2 (again in L_S), the
pair (T, F_3) is pretorsion in every stored census case (ledger row 13).  The
criterion (ledger row 1) for (T, F_3) would follow from:

  L1:  r_{F_3}(X)  =  r_{F_1}(X) + r_{F_2}(X)          (sum inside X)
  L2:  t(X / (r_1+r_2)(X))  =  t(X) / (r_1+r_2)(X)

for every indecomposable X.  (L1 at X and t(X), plus r_i(X) = r_i(t(X)) for
the partners, gives criterion (i); L2 is criterion (ii).)  This script tests
L1 and L2 for every T, every unordered pair of partners of T, and every
indecomposable X, in the selected cases.

Method (QPA over GF(2), conventions as in the thread ledger): dim(r_1+r_2)
is computed as dim r_1 + dim image(r_2 -> X -> X/r_1); the quotient
X/(r_1+r_2) is the cokernel of that composite.  Since r_i(X) <= t(X) for a
pretorsion theory, dim(t(X)/(r_1+r_2)) = dim t(X) - dim(r_1+r_2), and trace
of a quotient always contains the image of the trace, so dimension equality
in L2 is module equality.  Pretorsion detection replicates the dimension
form of the criterion used by pretorsion_residual_qpa.py, and the per-case
pretorsion counts are asserted against the ledger row 9 values.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

from subcat.qpa_pipeline_lib import REPO_ROOT, run_gap_program


@dataclass(frozen=True)
class Case:
    name: str
    vertices: int
    arrows: tuple[tuple[int, int], ...]
    relations: tuple[tuple[int, ...], ...]
    binomial_relations: tuple[
        tuple[tuple[int, ...], tuple[int, ...]], ...
    ] = ()


CASES = {
    case.name: case
    for case in (
        Case("A2_hereditary", 2, ((1, 2),), ()),
        Case("A3_linear_hereditary", 3, ((1, 2), (2, 3)), ()),
        Case("A3_linear_rad2", 3, ((1, 2), (2, 3)), ((1, 2),)),
        Case("A3_fork_hereditary", 3, ((1, 2), (1, 3)), ()),
        Case("lollipop_rad3", 2, ((1, 2), (2, 2)), ((1, 2), (2, 2, 2))),
        Case("A4_linear_hereditary", 4, ((1, 2), (2, 3), (3, 4)), ()),
        Case("A4_alternating_hereditary", 4, ((1, 2), (3, 2), (3, 4)), ()),
        Case("A4_one_flip_hereditary", 4, ((1, 2), (2, 3), (4, 3)), ()),
        Case(
            "commutative_square",
            4,
            ((1, 2), (1, 3), (2, 4), (3, 4)),
            (),
            (((1, 3), (2, 4)),),
        ),
    )
}

DEFAULT_CASES = (
    "A2_hereditary",
    "A3_linear_hereditary",
    "A3_linear_rad2",
    "A3_fork_hereditary",
    "lollipop_rad3",
)

EXPECTED_PT = {
    "A2_hereditary": 17,
    "A3_linear_hereditary": 155,
    "A3_linear_rad2": 91,
    "A3_fork_hereditary": 163,
    "lollipop_rad3": 91,
    "A4_linear_hereditary": 2073,
    "A4_alternating_hereditary": 2441,
    "A4_one_flip_hereditary": 2297,
    "commutative_square": 3325,
}


def gap_program(case: Case) -> str:
    arrows = ",".join(
        f'[{source},{target},"a{index}"]'
        for index, (source, target) in enumerate(case.arrows, start=1)
    )

    def path_code(word: tuple[int, ...]) -> str:
        factors = ",".join(str(case.vertices + index) for index in word)
        return f"Product(g{{[{factors}]}})"

    relation_codes = [path_code(word) for word in case.relations]
    relation_codes.extend(
        f"{path_code(left)}-{path_code(right)}"
        for left, right in case.binomial_relations
    )
    relations = ",".join(relation_codes)
    return f'''
Read("lib/gap/residual_bridge_dynamics.g");
SizeScreen([1000000,1000000]);
F := GF(2);
Q := Quiver({case.vertices}, [{arrows}]);
KQ := PathAlgebra(F,Q);
g := GeneratorsOfAlgebra(KQ);
relations := [{relations}];
if IsEmpty(relations) then
  A := KQ;
else
  gb := GBNPGroebnerBasis(relations,KQ);
  I := Ideal(KQ,gb);
  GroebnerBasis(I,gb);
  A := KQ/I;
fi;

modules := EnumerateIndecsByARBFS(A);
SortModulesCanonical(modules);
qclosed := AllClosedSupportsByExpansion(A,modules,QClosureSupport);
sclosed := AllClosedSupportsByExpansion(A,modules,SClosureSupport);
n := Length(modules);

DecompIndices := function(M)
  local dec, out, i, pos;
  if Dimension(M) = 0 then return []; fi;
  dec := DecomposeModuleWithMultiplicities(M);
  out := [];
  for i in [1..Length(dec[1])] do
    pos := PositionProperty(modules, X -> IsomorphicModules(X, dec[1][i]));
    if pos = fail then Error("summand missing from indecomposable list"); fi;
    Add(out, [pos, dec[2][i]]);
  od;
  return out;
end;

qgens := List(qclosed, C -> SupportSum(A, modules, C));
qtr := []; qtrdec := [];
for c in [1..Length(qclosed)] do
  row := []; rowd := [];
  for i in [1..n] do
    tx := TraceOfModule(qgens[c], modules[i]);
    Add(row, Dimension(Source(tx)));
    Add(rowd, DecompIndices(Source(tx)));
  od;
  Add(qtr, row); Add(qtrdec, rowd);
od;

sgens := List(sclosed, D -> SupportSum(A, modules, D));
srej := []; srejhom := []; squot := [];
for d in [1..Length(sclosed)] do
  row := []; rowh := []; rowq := [];
  for i in [1..n] do
    rj := RejectOfModule(modules[i], sgens[d]);
    Add(row, Dimension(Source(rj)));
    Add(rowh, rj);
    Add(rowq, DecompIndices(Range(CoKernelProjection(rj))));
  od;
  Add(srej, row); Add(srejhom, rowh); Add(squot, rowq);
od;

IsPretorsion := function(c, d)
  local i, rd, rtd, tqd, pr;
  for i in [1..n] do
    rd := srej[d][i];
    rtd := 0;
    for pr in qtrdec[c][i] do rtd := rtd + pr[2]*srej[d][pr[1]]; od;
    if rd <> rtd then return false; fi;
    tqd := 0;
    for pr in squot[d][i] do tqd := tqd + pr[2]*qtr[c][pr[1]]; od;
    if tqd <> qtr[c][i] - rd then return false; fi;
  od;
  return true;
end;

partners := List([1..Length(qclosed)],
  c -> Filtered([1..Length(sclosed)], d -> IsPretorsion(c,d)));
Print("PTCOUNT|case|{case.name}|count|", Sum(partners, Length), "\\n");

viol1 := 0; viol2 := 0; tested := 0;
for c in [1..Length(qclosed)] do
  P := partners[c];
  for a in [1..Length(P)] do
    for b in [a+1..Length(P)] do
      d1 := P[a]; d2 := P[b];
      d3 := Position(sclosed, Intersection(sclosed[d1], sclosed[d2]));
      if d3 = fail then Error("sclosed not intersection-closed"); fi;
      for i in [1..n] do
        tested := tested + 1;
        j1 := srejhom[d1][i]; j2 := srejhom[d2][i];
        p1 := CoKernelProjection(j1);
        comp := j2*p1;
        dimim := srej[d2][i] - Dimension(Source(KernelInclusion(comp)));
        dsum := srej[d1][i] + dimim;
        if srej[d3][i] <> dsum then
          viol1 := viol1 + 1;
          Print("L1FAIL|case|{case.name}|T|",c,"|F1|",d1,"|F2|",d2,
            "|X|",i,"|r3|",srej[d3][i],"|rsum|",dsum,"\\n");
        fi;
        Q3 := Range(CoKernelProjection(comp));
        tq3 := Dimension(Source(TraceOfModule(qgens[c], Q3)));
        if tq3 <> qtr[c][i] - dsum then
          viol2 := viol2 + 1;
          Print("L2FAIL|case|{case.name}|T|",c,"|F1|",d1,"|F2|",d2,
            "|X|",i,"|tQ3|",tq3,"|expect|",qtr[c][i]-dsum,"\\n");
        fi;
      od;
    od;
  od;
od;
Print("MEETLEMMAS|case|{case.name}|tested|",tested,
  "|L1viol|",viol1,"|L2viol|",viol2,"\\n");
QUIT;
'''


def fields(line: str) -> dict[str, str]:
    parts = line.split("|")
    return dict(zip(parts[1::2], parts[2::2]))


def run_case(case: Case, timeout: int) -> dict[str, Any]:
    status, output = run_gap_program(gap_program(case), timeout)
    if status != "ok":
        raise RuntimeError(f"QPA failed for {case.name} ({status}): {output[-2000:]}")
    result: dict[str, Any] = {"case": case.name, "L1_failures": [], "L2_failures": []}
    for line in output.replace("\\\n", "").splitlines():
        if line.startswith("PTCOUNT|"):
            row = fields(line)
            result["pretorsion_count"] = int(row["count"])
        elif line.startswith("MEETLEMMAS|"):
            row = fields(line)
            result["tested_triples"] = int(row["tested"])
            result["L1_violations"] = int(row["L1viol"])
            result["L2_violations"] = int(row["L2viol"])
        elif line.startswith("L1FAIL|"):
            result["L1_failures"].append(fields(line))
        elif line.startswith("L2FAIL|"):
            result["L2_failures"].append(fields(line))
    if "pretorsion_count" not in result or "tested_triples" not in result:
        raise RuntimeError(f"incomplete output for {case.name}: {output[-1000:]}")
    expected = EXPECTED_PT[case.name]
    if result["pretorsion_count"] != expected:
        raise RuntimeError(
            f"REGRESSION: {case.name} pretorsion count "
            f"{result['pretorsion_count']} != expected {expected}"
        )
    result["L1_failures"] = result["L1_failures"][:20]
    result["L2_failures"] = result["L2_failures"][:20]
    return result


def render_markdown(payload: dict[str, Any]) -> str:
    lines = [
        "# Meet-lemmas for partner intersection-closure (QPA)",
        "",
        f"Generated: {payload['generated_at']}",
        "",
        "For every T in L_Q, every unordered pair of pretorsion partners",
        "F_1, F_2 of T, and every indecomposable X, tests",
        "L1: r_{F_1 cap F_2}(X) = r_{F_1}(X) + r_{F_2}(X)  and",
        "L2: t(X/(r_1+r_2)) = t(X)/(r_1+r_2)  (dimension form; see script",
        "docstring for why dimension equality is module equality).",
        "Computations in QPA over GF(2); pretorsion counts asserted against",
        "ledger row 9.",
        "",
        "| case | pretorsion | (T,F1,F2,X) triples | L1 violations | L2 violations |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in payload["cases"]:
        lines.append(
            f"| {row['case']} | {row['pretorsion_count']} | {row['tested_triples']} "
            f"| {row['L1_violations']} | {row['L2_violations']} |"
        )
    lines += ["", "Full data: `data/pretorsion-partner/pretorsion_meet_lemmas_qpa.json`."]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", nargs="+", choices=sorted(CASES), default=list(DEFAULT_CASES))
    parser.add_argument("--timeout", type=int, default=1800)
    parser.add_argument(
        "--output",
        type=Path,
        default=REPO_ROOT / "data" / "pretorsion-partner" / "pretorsion_meet_lemmas_qpa.json",
    )
    parser.add_argument(
        "--markdown",
        type=Path,
        default=REPO_ROOT / "results" / "pretorsion-partner" / "pretorsion_meet_lemmas_qpa.md",
    )
    args = parser.parse_args()

    rows = [run_case(CASES[name], args.timeout) for name in args.cases]
    payload = {
        "schema": "pretorsion_meet_lemmas_qpa_v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "cases": rows,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.write_text(render_markdown(payload), encoding="utf-8")
    print(render_markdown(payload), end="")


if __name__ == "__main__":
    main()
