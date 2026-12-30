"""Test the first non-minimal faithful coefficient of Conjecture OP.

QPA is the representation-theoretic oracle: it enumerates indecomposables,
marks injectives/projectives, and emits Hom-image rows.  Python computes the
quotient closure of the injective core and its one-point extensions.

For K_Q = ind Fac(injectives), the coefficient immediately above the minimal
faithful term is

    #{x outside K_Q : cl_Q(K_Q union {x}) = K_Q union {x}}.

The script compares this number for A and A^op.  By vector-space duality this
is the quotient/submodule comparison on the same algebra.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from subcat.nonsb_op_test import (
    add_to_packed_basis,
    gap_program,
    iter_bits,
    op_cfg,
    pack_row,
    packed_basis,
)
from subcat.qpa_pipeline_lib import run_gap_program


REPO_ROOT = Path(__file__).resolve().parents[2]


CASES: dict[str, dict] = {
    "A3_zigzag": {
        "vertices": ["1", "2", "3"],
        "arrows": [("a", "1", "2"), ("b", "3", "2")],
        "mono": [],
        "bi": [],
    },
    "D4_hereditary": {
        "vertices": ["0", "1", "2", "3"],
        "arrows": [("a", "0", "1"), ("b", "0", "2"), ("c", "0", "3")],
        "mono": [],
        "bi": [],
    },
    "comm_square": {
        "vertices": ["1", "2", "3", "4"],
        "arrows": [
            ("a", "1", "2"),
            ("b", "1", "3"),
            ("c", "2", "4"),
            ("d", "3", "4"),
        ],
        "mono": [],
        "bi": [(["a", "c"], ["b", "d"])],
    },
    "lollipop_r3": {
        "vertices": ["1", "2"],
        "arrows": [("a", "1", "2"), ("x", "2", "2")],
        "mono": [["a", "x"], ["x", "x", "x"]],
        "bi": [],
    },
    "loop_two_exits": {
        "vertices": ["0", "1", "2"],
        "arrows": [("x", "0", "0"), ("a", "0", "1"), ("b", "0", "2")],
        "mono": [["x", "x"], ["x", "a"], ["x", "b"]],
        "bi": [],
    },
    "star_tail": {
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "0", "2"),
            ("c", "0", "3"),
            ("d", "1", "4"),
        ],
        "mono": [["a", "d"]],
        "bi": [],
    },
    "bowtie": {
        "vertices": ["1", "2", "3"],
        "arrows": [
            ("a1", "1", "3"),
            ("a2", "2", "3"),
            ("a3", "3", "1"),
            ("a4", "3", "2"),
        ],
        "mono": [["a1", "a4"], ["a2", "a3"], ["a3", "a1"], ["a4", "a2"]],
        "bi": [],
    },
    "string_cycle_beta_delta": {
        "vertices": ["1", "2", "3"],
        "arrows": [("alpha", "1", "2"), ("beta", "2", "3"), ("delta", "3", "2")],
        "mono": [["beta", "delta"]],
        "bi": [],
    },
    "Auslander_kx3": {
        "vertices": ["1", "2", "3"],
        "arrows": [
            ("a1", "1", "2"),
            ("b1", "2", "1"),
            ("a2", "2", "3"),
            ("b2", "3", "2"),
        ],
        "mono": [["a1", "b1"]],
        "bi": [(["b1", "a1"], ["a2", "b2"])],
    },
}


def oracle_program(config: dict) -> str:
    program = gap_program(config)
    marker = "\nQUIT;"
    if marker not in program:
        raise ValueError("unexpected nonsb QPA program terminator")
    extra = r'''
injidx := Filtered([1..Length(mods)], i -> IsInjectiveModule(mods[i]));;
projidx := Filtered([1..Length(mods)], i -> IsProjectiveModule(mods[i]));;
Print("INJECTIVES ", JoinStringsWithSeparator(List(injidx, String), " "), "\n");
Print("PROJECTIVES ", JoinStringsWithSeparator(List(projidx, String), " "), "\n");
for i in [1..Length(mods)] do
  Print("MODULEMETA ", i, " ",
    JoinStringsWithSeparator(List(DimensionVector(mods[i]), String), ","), " ",
    JoinStringsWithSeparator(List(DimensionVector(TopOfModule(mods[i])), String), ","), " ",
    JoinStringsWithSeparator(List(DimensionVector(SocleOfModule(mods[i])), String), ","), "\n");
od;
for i in [1..Length(mods)] do
  if not IsInjectiveModule(mods[i]) then
    pred := TrD(mods[i]);
    extdim := Sum(IndecProjectiveModules(A),
      p -> Length(ExtOverAlgebra(pred, p)[2]));
    Print("ARDEFECT ", i, " ", extdim, "\n");
  fi;
od;
for j in [1..Length(mods)] do
  if not IsProjectiveModule(mods[j]) then
    ass := AlmostSplitSequence(mods[j]);
    for pred in DecomposeModule(Range(ass[1])) do
      idx := PositionProperty([1..Length(mods)],
        i -> DimensionVector(mods[i]) = DimensionVector(pred)
          and IsomorphicModules(mods[i], pred));
      Print("ARARROW ", idx, " ", j, "\n");
    od;
  fi;
od;
'''
    return program.replace(marker, "\n" + extra + marker)


def quotient_oracle(config: dict, timeout: int) -> dict:
    status, output = run_gap_program(oracle_program(config), timeout)
    output = output.replace("\\\n", "")
    if "CAPPED" in output:
        raise RuntimeError("QPA indecomposable enumeration reached CAP")
    if "NMOD" not in output or "DIMS" not in output or "INJECTIVES" not in output:
        raise RuntimeError(f"QPA oracle failed ({status}): {output[-500:]}")

    images: dict[tuple[int, int], list[list[int]]] = defaultdict(list)
    dimensions: list[int] = []
    injectives: list[int] = []
    projectives: list[int] = []
    ar_defect_dimensions: dict[int, int] = {}
    module_metadata: dict[int, dict] = {}
    ar_arrows: list[tuple[int, int]] = []
    for line in output.splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "IMG":
            images[(int(parts[1]) - 1, int(parts[2]) - 1)].append(
                [int(value) for value in parts[3:]]
            )
        elif parts[0] == "DIMS":
            dimensions = [int(value) for value in parts[1:]]
        elif parts[0] == "INJECTIVES":
            injectives = [int(value) - 1 for value in parts[1:]]
        elif parts[0] == "PROJECTIVES":
            projectives = [int(value) - 1 for value in parts[1:]]
        elif parts[0] == "ARDEFECT":
            ar_defect_dimensions[int(parts[1]) - 1] = int(parts[2])
        elif parts[0] == "MODULEMETA":
            module_metadata[int(parts[1]) - 1] = {
                "dimension_vector": [int(value) for value in parts[2].split(",")],
                "top_vector": [int(value) for value in parts[3].split(",")],
                "socle_vector": [int(value) for value in parts[4].split(",")],
            }
        elif parts[0] == "ARARROW":
            ar_arrows.append((int(parts[1]) - 1, int(parts[2]) - 1))

    n = len(dimensions)
    image_bases = {
        key: packed_basis([pack_row(row) for row in rows])
        for key, rows in images.items()
    }
    by_source: list[list[tuple[int, list[int]]]] = [[] for _ in range(n)]
    for (source, target), rows in image_bases.items():
        if rows:
            by_source[source].append((target, rows))

    def close(seed: int) -> int:
        closed = seed
        bases: list[list[int]] = [[] for _ in range(n)]

        def add_source(source: int) -> None:
            for target, rows in by_source[source]:
                if len(bases[target]) == dimensions[target]:
                    continue
                for row in rows:
                    add_to_packed_basis(bases[target], row)
                    if len(bases[target]) == dimensions[target]:
                        break

        for source in iter_bits(closed):
            add_source(source)

        changed = True
        while changed:
            changed = False
            for target in range(n):
                bit = 1 << target
                if not closed & bit and len(bases[target]) == dimensions[target]:
                    closed |= bit
                    add_source(target)
                    changed = True
        return closed

    injective_mask = sum(1 << index for index in injectives)
    core = close(injective_mask)
    if close(core) != core:
        raise AssertionError("computed injective core is not quotient-closed")

    relative_closure_sizes: list[int] = []
    singleton_indices: list[int] = []
    cone_boundary_indices: list[int] = []
    relative_points: list[dict] = []
    complement = {index for index in range(n) if not core & (1 << index)}
    complement_out = Counter(source for source, target in ar_arrows if target in complement)
    complement_in = Counter(target for source, target in ar_arrows if source in complement)
    boundary_predecessors: dict[int, set[int]] = defaultdict(set)
    for source, target in ar_arrows:
        if source in complement and target in complement:
            boundary_predecessors[target].add(source)
    singleton_boundary_labels = {
        next(iter(predecessors))
        for predecessors in boundary_predecessors.values()
        if len(predecessors) == 1
    }
    for index in range(n):
        if core & (1 << index):
            continue
        bit = 1 << index
        if close(bit) & ~(core | bit) == 0:
            cone_boundary_indices.append(index + 1)
        relative_closure = close(core | bit) & ~core
        relative_size = relative_closure.bit_count()
        relative_closure_sizes.append(relative_size)
        if relative_size == 1:
            singleton_indices.append(index + 1)
        relative_points.append(
            {
                "index": index + 1,
                **module_metadata.get(index, {}),
                "relative_closure_size": relative_size,
                "relative_closure_indices": [
                    target + 1 for target in iter_bits(relative_closure)
                ],
                "cone_boundary_candidate": index + 1 in cone_boundary_indices,
                "outer_fringe": relative_size == 1,
                "ar_predecessor_ext1_to_regular_dimension": ar_defect_dimensions.get(index),
                "ar_outdegree_to_complement": complement_out[index],
                "ar_indegree_from_complement": complement_in[index],
            }
        )

    return {
        "module_count": n,
        "injective_indices": [index + 1 for index in injectives],
        "projective_indices": [index + 1 for index in projectives],
        "injective_core_size": core.bit_count(),
        "relative_ground_size": n - core.bit_count(),
        "relative_singleton_count": len(singleton_indices),
        "relative_singleton_indices": singleton_indices,
        "cone_boundary_candidate_count": len(cone_boundary_indices),
        "cone_boundary_candidate_indices": cone_boundary_indices,
        "mixed_completion_obstruction_count": (
            len(cone_boundary_indices) - len(singleton_indices)
        ),
        "relative_points": relative_points,
        "outer_equals_ar_sinks_in_complement": all(
            point["outer_fringe"] == (point["ar_outdegree_to_complement"] == 0)
            for point in relative_points
        ),
        "outer_equals_ar_sources_in_complement": all(
            point["outer_fringe"] == (point["ar_indegree_from_complement"] == 0)
            for point in relative_points
        ),
        "singleton_ar_boundary_label_indices": [
            index + 1 for index in sorted(singleton_boundary_labels)
        ],
        "outer_equals_non_singleton_ar_boundary_labels": all(
            point["outer_fringe"]
            == ((point["index"] - 1) not in singleton_boundary_labels)
            for point in relative_points
        ),
        "relative_singleton_closure_histogram": {
            str(size): count for size, count in sorted(Counter(relative_closure_sizes).items())
        },
    }


def run_case(name: str, config: dict, timeout: int) -> dict:
    side_a = quotient_oracle(config, timeout)
    side_op = quotient_oracle(op_cfg(config), timeout)
    return {
        "case": name,
        "config": config,
        "A": side_a,
        "A_op": side_op,
        "module_count_match": side_a["module_count"] == side_op["module_count"],
        "ringel_core_size_match": (
            side_a["injective_core_size"] == side_op["injective_core_size"]
        ),
        "second_faithful_coefficient_match": (
            side_a["relative_singleton_count"] == side_op["relative_singleton_count"]
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", nargs="*", choices=sorted(CASES), default=list(CASES))
    parser.add_argument("--timeout", type=int, default=580)
    parser.add_argument(
        "--out",
        type=Path,
        default=REPO_ROOT / "data" / "faithful_second_coefficient_qpa.json",
    )
    args = parser.parse_args()

    rows = []
    for name in args.cases:
        row = run_case(name, CASES[name], args.timeout)
        rows.append(row)
        print(
            name,
            f"n={row['A']['module_count']}",
            f"cores={row['A']['injective_core_size']}/{row['A_op']['injective_core_size']}",
            "next="
            f"{row['A']['relative_singleton_count']}/{row['A_op']['relative_singleton_count']}",
            f"match={row['second_faithful_coefficient_match']}",
            flush=True,
        )

    payload = {
        "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "backend": "QPA Hom-image oracle with Python trace closure",
        "statement": (
            "The coefficient one rank above the minimal faithful quotient core "
            "agrees for A and A^op."
        ),
        "summary": {
            "cases": len(rows),
            "ringel_core_size_failures": sum(
                not row["ringel_core_size_match"] for row in rows
            ),
            "second_faithful_coefficient_failures": sum(
                not row["second_faithful_coefficient_match"] for row in rows
            ),
        },
        "rows": rows,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"WROTE {args.out}")


if __name__ == "__main__":
    main()
