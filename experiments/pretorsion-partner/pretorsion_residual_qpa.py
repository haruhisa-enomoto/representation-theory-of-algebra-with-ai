#!/usr/bin/env python3
"""Enumerate pretorsion theories and compare them with residual pairs.

QPA computes the indecomposables, closure systems, traces, rejects, and
residual supports.  Python only parses the resulting finite relation and
summarizes it.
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
        Case(
            "A3_fork_hereditary",
            3,
            ((1, 2), (1, 3)),
            (),
        ),
        Case(
            "lollipop_rad3",
            2,
            ((1, 2), (2, 2)),
            ((1, 2), (2, 2, 2)),
        ),
        Case(
            "A4_linear_hereditary",
            4,
            ((1, 2), (2, 3), (3, 4)),
            (),
        ),
        Case(
            "A4_alternating_hereditary",
            4,
            ((1, 2), (3, 2), (3, 4)),
            (),
        ),
        Case(
            "A4_one_flip_hereditary",
            4,
            ((1, 2), (2, 3), (4, 3)),
            (),
        ),
        Case(
            "commutative_square",
            4,
            ((1, 2), (1, 3), (2, 4), (3, 4)),
            (),
            (((1, 3), (2, 4)),),
        ),
        Case(
            "A5_linear_hereditary",
            5,
            ((1, 2), (2, 3), (3, 4), (4, 5)),
            (),
        ),
    )
}

DEFAULT_CASES = tuple(name for name in CASES if name != "A5_linear_hereditary")


def support_mask(support: list[int]) -> int:
    return sum(1 << (index - 1) for index in support)


def is_radical_square_zero(case: Case) -> bool:
    killed_pairs = {word for word in case.relations if len(word) == 2}
    composable_pairs = {
        (first + 1, second + 1)
        for first, (_source, middle) in enumerate(case.arrows)
        for second, (next_source, _target) in enumerate(case.arrows)
        if middle == next_source
    }
    return composable_pairs <= killed_pairs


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

ModuleDecompositionString := function(modules, M)
  local decomposition, summands, multiplicities, parts, i, position;
  if Dimension(M) = 0 then
    return "-";
  fi;
  decomposition := DecomposeModuleWithMultiplicities(M);
  summands := decomposition[1];
  multiplicities := decomposition[2];
  parts := [];
  for i in [1..Length(summands)] do
    position := PositionProperty(modules,
      X -> IsomorphicModules(X,summands[i]));
    if position = fail then
      Error("decomposition summand missing from indecomposable list");
    fi;
    Add(parts,Concatenation(String(position),":",String(multiplicities[i])));
  od;
  return JoinStringsWithSeparator(parts,",");
end;

modules := EnumerateIndecsByARBFS(A);
SortModulesCanonical(modules);
qclosed := AllClosedSupportsByExpansion(A,modules,QClosureSupport);
sclosed := AllClosedSupportsByExpansion(A,modules,SClosureSupport);

Print("ORACLE_SUMMARY|case|{case.name}|modules|",Length(modules),
  "|qclosed|",Length(qclosed),"|sclosed|",Length(sclosed),"\\n");
for i in [1..Length(modules)] do
  Print("MODULE_META|index|",i,
    "|dim|",VectorString(DimensionVector(modules[i])),
    "|top|",VectorString(DimensionVector(TopOfModule(modules[i]))),
    "|soc|",VectorString(DimensionVector(SocleOfModule(modules[i]))),"\\n");
od;

for C in qclosed do
  t_generator := SupportSum(A,modules,C);
  CP := PartialSupport(A,modules,C);
  C_mask := Sum(C,i -> 2^(i-1));
  Print("QCLASS|mask|",C_mask,
    "|partial|",Sum(CP,i -> 2^(i-1)),"\\n");
  for i in [1..Length(modules)] do
    trace_x := TraceOfModule(t_generator,modules[i]);
    TX := Source(trace_x);
    Print("TRACE|class|",C_mask,"|X|",i,
      "|dim|",Dimension(TX),
      "|decomp|",ModuleDecompositionString(modules,TX),"\\n");
  od;
od;

for D in sclosed do
  f_cogenerator := SupportSum(A,modules,D);
  DN := NablaSupport(A,modules,D);
  D_mask := Sum(D,i -> 2^(i-1));
  Print("SCLASS|mask|",D_mask,
    "|nabla|",Sum(DN,i -> 2^(i-1)),"\\n");
  for i in [1..Length(modules)] do
    reject_x := RejectOfModule(modules[i],f_cogenerator);
    RX := Source(reject_x);
    FX := Range(CoKernelProjection(reject_x));
    Print("REJECT|class|",D_mask,"|X|",i,
      "|dim|",Dimension(RX),
      "|quotient_decomp|",ModuleDecompositionString(modules,FX),"\\n");
  od;
od;
QUIT;
'''


def parse_vector(value: str) -> list[int]:
    if value in {"", "-"}:
        return []
    return [int(item) for item in value.split(",")]


def fields(line: str) -> dict[str, str]:
    parts = line.split("|")
    return dict(zip(parts[1::2], parts[2::2]))


def parse_decomposition(value: str) -> list[tuple[int, int]]:
    if value in {"", "-"}:
        return []
    return [
        (int(index) - 1, int(multiplicity))
        for item in value.split(",")
        for index, multiplicity in [item.split(":")]
    ]


def parse_output(case: Case, output: str) -> dict[str, Any]:
    summary: dict[str, Any] | None = None
    modules: list[dict[str, Any]] = []
    qclasses: dict[int, dict[str, Any]] = {}
    sclasses: dict[int, dict[str, Any]] = {}
    for line in output.replace("\\\n", "").splitlines():
        if line.startswith("ORACLE_SUMMARY|"):
            row = fields(line)
            summary = {
                "case": row["case"],
                "module_count": int(row["modules"]),
                "qclosed_count": int(row["qclosed"]),
                "sclosed_count": int(row["sclosed"]),
            }
        elif line.startswith("MODULE_META|"):
            row = fields(line)
            modules.append(
                {
                    "index": int(row["index"]),
                    "dimension_vector": parse_vector(row["dim"]),
                    "top_vector": parse_vector(row["top"]),
                    "socle_vector": parse_vector(row["soc"]),
                }
            )
        elif line.startswith("QCLASS|"):
            row = fields(line)
            qclasses[int(row["mask"])] = {
                "partial_mask": int(row["partial"]),
                "trace_dim": {},
                "trace_decomp": {},
            }
        elif line.startswith("TRACE|"):
            row = fields(line)
            data = qclasses[int(row["class"])]
            index = int(row["X"]) - 1
            data["trace_dim"][index] = int(row["dim"])
            data["trace_decomp"][index] = parse_decomposition(row["decomp"])
        elif line.startswith("SCLASS|"):
            row = fields(line)
            sclasses[int(row["mask"])] = {
                "nabla_mask": int(row["nabla"]),
                "reject_dim": {},
                "quotient_decomp": {},
            }
        elif line.startswith("REJECT|"):
            row = fields(line)
            data = sclasses[int(row["class"])]
            index = int(row["X"]) - 1
            data["reject_dim"][index] = int(row["dim"])
            data["quotient_decomp"][index] = parse_decomposition(
                row["quotient_decomp"]
            )
    if summary is None:
        raise RuntimeError(f"missing summary for {case.name}: {output[-1000:]}")
    if len(modules) != summary["module_count"]:
        raise RuntimeError(f"incomplete module list for {case.name}")
    if len(qclasses) != summary["qclosed_count"]:
        raise RuntimeError(f"incomplete quotient-class list for {case.name}")
    if len(sclasses) != summary["sclosed_count"]:
        raise RuntimeError(f"incomplete submodule-class list for {case.name}")
    indices = set(range(summary["module_count"]))
    if any(set(data["trace_dim"]) != indices for data in qclasses.values()):
        raise RuntimeError(f"incomplete trace oracle for {case.name}")
    if any(set(data["reject_dim"]) != indices for data in sclasses.values()):
        raise RuntimeError(f"incomplete reject oracle for {case.name}")

    def is_pretorsion(T_data: dict[str, Any], F_data: dict[str, Any]) -> bool:
        for index in indices:
            reject_dim = F_data["reject_dim"][index]
            reject_of_trace_dim = sum(
                multiplicity * F_data["reject_dim"][summand]
                for summand, multiplicity in T_data["trace_decomp"][index]
            )
            if reject_dim != reject_of_trace_dim:
                return False
            trace_of_quotient_dim = sum(
                multiplicity * T_data["trace_dim"][summand]
                for summand, multiplicity in F_data["quotient_decomp"][index]
            )
            if trace_of_quotient_dim != T_data["trace_dim"][index] - reject_dim:
                return False
        return True

    pairs: list[dict[str, Any]] = []
    for T_mask, T_data in sorted(qclasses.items()):
        for F_mask, F_data in sorted(sclasses.items()):
            if not is_pretorsion(T_data, F_data):
                continue
            pairs.append(
                {
                    "T_mask": T_mask,
                    "F_mask": F_mask,
                    "partial_T_mask": T_data["partial_mask"],
                    "nabla_F_mask": F_data["nabla_mask"],
                    "overlap_mask": T_mask & F_mask,
                    "T_classical": T_mask & T_data["partial_mask"] == 0,
                    "F_classical": F_mask & F_data["nabla_mask"] == 0,
                }
            )

    pair_keys = {(row["T_mask"], row["F_mask"]) for row in pairs}
    stable = [
        {
            "T_mask": T_mask,
            "F_mask": T_data["partial_mask"],
            "pretorsion": (T_mask, T_data["partial_mask"]) in pair_keys,
            "overlap_mask": T_mask & T_data["partial_mask"],
        }
        for T_mask, T_data in sorted(qclasses.items())
        if sclasses[T_data["partial_mask"]]["nabla_mask"] == T_mask
    ]
    summary["pretorsion_count"] = len(pairs)
    summary["stable_count"] = len(stable)

    stable_pretorsion = [row for row in stable if row["pretorsion"]]
    classical_pretorsion = [
        row for row in pairs if row["T_classical"] and row["F_classical"]
    ]
    nonclassical = [
        row for row in pairs if not (row["T_classical"] and row["F_classical"])
    ]

    partners_by_T: dict[int, set[int]] = {}
    partners_by_F: dict[int, set[int]] = {}
    partial_by_T: dict[int, int] = {}
    classical_T: dict[int, bool] = {}
    for row in pairs:
        partners_by_T.setdefault(row["T_mask"], set()).add(row["F_mask"])
        partners_by_F.setdefault(row["F_mask"], set()).add(row["T_mask"])
        partial_by_T[row["T_mask"]] = row["partial_T_mask"]
        classical_T[row["T_mask"]] = row["T_classical"]

    T_intersection_failures = [
        {
            "T_mask": T_mask,
            "left_F_mask": left,
            "right_F_mask": right,
            "intersection_mask": left & right,
        }
        for T_mask, F_masks in partners_by_T.items()
        for left in F_masks
        for right in F_masks
        if (left & right) not in F_masks
    ]
    F_intersection_failures = [
        {
            "F_mask": F_mask,
            "left_T_mask": left,
            "right_T_mask": right,
            "intersection_mask": left & right,
        }
        for F_mask, T_masks in partners_by_F.items()
        for left in T_masks
        for right in T_masks
        if (left & right) not in T_masks
    ]
    def bit_intersection(masks: set[int]) -> int:
        iterator = iter(masks)
        result = next(iterator)
        for mask in iterator:
            result &= mask
        return result

    phi = {
        T_mask: bit_intersection(F_masks)
        for T_mask, F_masks in partners_by_T.items()
    }
    psi = {
        F_mask: bit_intersection(T_masks)
        for F_mask, T_masks in partners_by_F.items()
    }
    phi_is_partner = all(phi_mask in partners_by_T[T_mask] for T_mask, phi_mask in phi.items())
    psi_is_partner = all(psi_mask in partners_by_F[F_mask] for F_mask, psi_mask in psi.items())
    phi_equals_partial_exactly_classical = all(
        (phi[T_mask] == partial_by_T[T_mask]) == classical_T[T_mask]
        for T_mask in partners_by_T
    )
    core_below_input = phi_is_partner and psi_is_partner and all(
        psi[phi_mask] & ~T_mask == 0 for T_mask, phi_mask in phi.items()
    )
    triple_identity = phi_is_partner and psi_is_partner and all(
        phi[psi[phi_mask]] == phi_mask for phi_mask in phi.values()
    )
    all_F_masks = set(partners_by_F)
    upset_failures = [
        {"T_mask": T_mask, "phi_mask": phi_mask, "F_mask": F_mask}
        for T_mask, phi_mask in phi.items()
        for F_mask in all_F_masks
        if phi_mask & ~F_mask == 0 and F_mask not in partners_by_T[T_mask]
    ]

    simple_by_vertex = {
        module["dimension_vector"].index(1) + 1: module["index"]
        for module in modules
        if sum(module["dimension_vector"]) == 1
    }
    heads = {target for _source, target in case.arrows}
    tails = {source for source, _target in case.arrows}
    incident = heads | tails
    heads |= set(range(1, case.vertices + 1)) - incident
    head_mask = support_mask([simple_by_vertex[v] for v in sorted(heads)])
    tail_mask = support_mask([simple_by_vertex[v] for v in sorted(tails)])
    head_tail = {
        "applicable": is_radical_square_zero(case),
        "T_mask": head_mask,
        "F_mask": tail_mask,
        "stable": (head_mask, tail_mask)
        in {(row["T_mask"], row["F_mask"]) for row in stable},
        "pretorsion": (head_mask, tail_mask) in pair_keys,
    }

    return {
        **summary,
        "field": "GF(2)",
        "backend": "QPA trace/reject oracle",
        "modules": modules,
        "pretorsion_pairs": pairs,
        "stable_pairs": stable,
        "partner_relation": {
            "fixed_T_intersection_closed": not T_intersection_failures,
            "fixed_F_intersection_closed": not F_intersection_failures,
            "fixed_T_failure_witnesses": T_intersection_failures[:10],
            "fixed_F_failure_witnesses": F_intersection_failures[:10],
            "phi_masks": {str(mask): value for mask, value in phi.items()},
            "psi_masks": {str(mask): value for mask, value in psi.items()},
            "phi_is_partner": phi_is_partner,
            "psi_is_partner": psi_is_partner,
            "phi_equals_partial_exactly_classical": phi_equals_partial_exactly_classical,
            "psi_phi_below_input": core_below_input,
            "phi_psi_phi_identity": triple_identity,
            "partner_sets_are_principal_upsets": not upset_failures,
            "upset_failure_witnesses": upset_failures[:10],
        },
        "statistics": {
            "classical_halves_pretorsion_count": len(classical_pretorsion),
            "nonclassical_pretorsion_count": len(nonclassical),
            "stable_and_pretorsion_count": len(stable_pretorsion),
            "stable_and_pretorsion_nonzero_overlap_count": sum(
                row["overlap_mask"] != 0 for row in stable_pretorsion
            ),
            "phi_image_count": len(set(phi.values())),
        },
        "canonical_head_tail_pair": head_tail,
    }


def render_markdown(payload: dict[str, Any]) -> str:
    lines = [
        "# Pretorsion theories versus residual pairs (QPA audit)",
        "",
        f"Generated: {payload['generated_at']}",
        "",
        "The algebraic and module-theoretic data are computed by QPA over GF(2).",
        "Python only parses masks and forms the aggregate counts below.",
        "",
        "| case | indecs | Q classes | S classes | pretorsion | nonclassical | stable | stable + pretorsion | stable + pretorsion with overlap | partner meets T/F | image phi | principal partner sets? | rad2 head-tail PT? |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|---|",
    ]
    for case in payload["cases"]:
        stats = case["statistics"]
        lines.append(
            "| {case} | {modules} | {qclosed} | {sclosed} | {pt} | {nonclassical} | "
            "{stable} | {both} | {overlap} | {partner_meets} | {phi_image} | "
            "{principal} | {head_tail} |".format(
                case=case["case"],
                modules=case["module_count"],
                qclosed=case["qclosed_count"],
                sclosed=case["sclosed_count"],
                pt=case["pretorsion_count"],
                nonclassical=stats["nonclassical_pretorsion_count"],
                stable=case["stable_count"],
                both=stats["stable_and_pretorsion_count"],
                overlap=stats["stable_and_pretorsion_nonzero_overlap_count"],
                partner_meets=(
                    ("yes" if case["partner_relation"]["fixed_T_intersection_closed"] else "no")
                    + "/"
                    + ("yes" if case["partner_relation"]["fixed_F_intersection_closed"] else "no")
                ),
                phi_image=stats["phi_image_count"],
                principal=(
                    "yes"
                    if case["partner_relation"]["partner_sets_are_principal_upsets"]
                    else "no"
                ),
                head_tail=(
                    "yes" if case["canonical_head_tail_pair"]["pretorsion"] else "no"
                )
                if case["canonical_head_tail_pair"]["applicable"]
                else "n/a",
            )
        )
    lines.extend(
        [
            "",
            "The full pair masks and canonical module ordering are in",
            "`data/pretorsion_residual_qpa.json`.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--cases",
        nargs="+",
        choices=sorted(CASES),
        default=list(DEFAULT_CASES),
    )
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument(
        "--output",
        type=Path,
        default=REPO_ROOT / "data" / "pretorsion_residual_qpa.json",
    )
    parser.add_argument(
        "--markdown",
        type=Path,
        default=REPO_ROOT / "results" / "pretorsion_residual_qpa.md",
    )
    args = parser.parse_args()

    rows: list[dict[str, Any]] = []
    for name in args.cases:
        case = CASES[name]
        status, output = run_gap_program(gap_program(case), args.timeout)
        if status != "ok":
            raise RuntimeError(f"QPA failed for {name} ({status}): {output[-2000:]}")
        rows.append(parse_output(case, output))

    payload = {
        "schema": "pretorsion_residual_qpa_v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "criterion": {
            "reject_condition": "r_F(X) = r_F(t_T(X))",
            "trace_condition": "t_T(X/r_F(X)) = t_T(X)/r_F(X)",
        },
        "cases": rows,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.write_text(render_markdown(payload), encoding="utf-8")
    print(render_markdown(payload), end="")


if __name__ == "__main__":
    main()
