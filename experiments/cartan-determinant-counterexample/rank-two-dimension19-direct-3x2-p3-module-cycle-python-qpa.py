#!/usr/bin/env python3
"""Bounded small-module recurrence probe for the five live P3 classes."""

from __future__ import annotations

import argparse
import json
import platform
import time
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SOURCE = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension19-direct-3x2-p3-six-qpa-depth4-gf2.json"
)
ARROWS = (3, 2)
FORWARD_NAMES = ("a", "b", "c")
BACKWARD_NAMES = ("x", "y")


def bipartite_words(
    start: int, degree: int
) -> tuple[tuple[int, ...], ...]:
    words: list[tuple[int, ...]] = [()]
    vertex = start
    for _ in range(degree):
        width = ARROWS[vertex]
        words = [(*word, arrow) for word in words for arrow in range(width)]
        vertex = 1 - vertex
    return tuple(words)


def word_names(start: int, word: tuple[int, ...]) -> tuple[str, ...]:
    names = []
    vertex = start
    for arrow_index in word:
        names.append(
            FORWARD_NAMES[arrow_index]
            if vertex == 0
            else BACKWARD_NAMES[arrow_index]
        )
        vertex = 1 - vertex
    return tuple(names)


def path_element(generators: dict, names: tuple[str, ...]):
    answer = generators[names[0]]
    for name in names[1:]:
        answer = answer * generators[name]
    return answer


def vector_element(
    generators: dict,
    start: int,
    degree: int,
    bits: int,
):
    terms = [
        path_element(generators, word_names(start, word))
        for word_index, word in enumerate(bipartite_words(start, degree))
        if bits >> word_index & 1
    ]
    if not terms:
        raise ValueError("zero relation")
    answer = terms[0]
    for term in terms[1:]:
        answer = answer + term
    return answer


def build_quotient(case: dict):
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(
            ["v0", "v1"],
            [
                ("v0", "v1", "a"),
                ("v0", "v1", "b"),
                ("v0", "v1", "c"),
                ("v1", "v0", "x"),
                ("v1", "v0", "y"),
            ],
        ),
    )
    generators = {
        name: parent.generator(name)
        for name in (*FORWARD_NAMES, *BACKWARD_NAMES)
    }
    relations = []
    for record in case["supplied_relations"]:
        relation = vector_element(
            generators,
            int(record["start"]),
            int(record["leading_degree"]),
            int(record["leading_bits"]),
        )
        for tail in record["tails"]:
            relation = relation + vector_element(
                generators,
                int(record["start"]),
                int(tail["degree"]),
                int(tail["bits"]),
            )
        relations.append(relation)
    quotient = parent.quotient(relations)
    if int(quotient.dimension()) != 19:
        raise RuntimeError("presentation does not have dimension 19")
    if not quotient.is_admissible:
        raise RuntimeError("presentation is not admissible")
    if int(quotient.loewy_length) != 5:
        raise RuntimeError("presentation does not have Loewy length 5")
    qpa_cartan = qpa.QuiverAlgebra.from_quotient_algebra(
        quotient
    ).cartan_matrix()
    repository_cartan = [list(row) for row in zip(*qpa_cartan, strict=True)]
    if repository_cartan != [[4, 3], [7, 5]]:
        raise RuntimeError("presentation has the wrong Cartan matrix")
    return quotient


def scalar_text(value) -> str:
    return str(value)


def module_record(module) -> dict:
    return {
        "dimension_vector": [int(value) for value in module.dimension_vector],
        "arrow_matrices": [
            [[scalar_text(entry) for entry in row] for row in matrix]
            for matrix in module.arrow_matrices
        ],
        "is_projective": bool(module.is_projective),
        "is_indecomposable": module.is_indecomposable is True,
        "is_simple": bool(module.is_simple),
    }


def build_backward_line_module(quotient, *, x: int, y: int):
    return quotient.module_from_integer_matrices(
        [1, 1],
        [
            ("a", [[0]]),
            ("b", [[0]]),
            ("c", [[0]]),
            ("x", [[x]]),
            ("y", [[y]]),
        ],
    )


def two_module_cycle(case: dict) -> dict:
    started = time.monotonic()
    quotient = build_quotient(case)
    module_y = build_backward_line_module(quotient, x=0, y=1)
    module_xy = build_backward_line_module(quotient, x=1, y=1)
    omega_y = module_y.first_syzygy()
    omega2_y = omega_y.first_syzygy()
    omega_xy = module_xy.first_syzygy()
    omega2_xy = omega_xy.first_syzygy()
    if not module_y.is_indecomposable or not module_xy.is_indecomposable:
        raise RuntimeError("the two cycle modules must be indecomposable")
    if module_y.is_projective or module_xy.is_projective:
        raise RuntimeError("the two cycle modules must be nonprojective")
    xy_in_omega2_y = bool(module_xy.is_direct_summand_of(omega2_y))
    y_in_omega2_xy = bool(module_y.is_direct_summand_of(omega2_xy))
    return {
        "class_index": int(case["filtered_isomorphism_class_index"]),
        "canonical_tail_bits": int(case["canonical_tail_bits"]),
        "module_y": module_record(module_y),
        "module_x_plus_y": module_record(module_xy),
        "omega_dimensions": {
            "module_y": [
                [int(value) for value in omega_y.dimension_vector],
                [int(value) for value in omega2_y.dimension_vector],
            ],
            "module_x_plus_y": [
                [int(value) for value in omega_xy.dimension_vector],
                [int(value) for value in omega2_xy.dimension_vector],
            ],
        },
        "direct_summand_cycle": {
            "M_x_plus_y_in_Omega2_M_y": xy_in_omega2_y,
            "M_y_in_Omega2_M_x_plus_y": y_in_omega2_xy,
            "certified": xy_in_omega2_y and y_in_omega2_xy,
        },
        "elapsed_seconds": time.monotonic() - started,
    }


def probe_module(module, *, omega_depth: int) -> dict:
    started = time.monotonic()
    record = module_record(module)
    chain = [module]
    syzygies = []
    recurrences = []
    for depth in range(1, omega_depth + 1):
        step_started = time.monotonic()
        current = chain[-1].first_syzygy()
        step_seconds = time.monotonic() - step_started
        row = {
            "depth": depth,
            "dimension_vector": [
                int(value) for value in current.dimension_vector
            ],
            "first_syzygy_seconds": step_seconds,
            "is_zero": bool(current.is_zero),
            "is_projective": bool(current.is_projective),
            "direct_summand_tests": [],
        }
        syzygies.append(row)
        if current.is_zero or current.is_projective:
            chain.append(current)
            break
        for source_depth, source in enumerate(chain):
            test_started = time.monotonic()
            is_summand = bool(source.is_direct_summand_of(current))
            test_seconds = time.monotonic() - test_started
            test = {
                "source_depth": source_depth,
                "is_direct_summand": is_summand,
                "seconds": test_seconds,
            }
            row["direct_summand_tests"].append(test)
            if is_summand:
                recurrences.append(
                    {
                        "source_depth": source_depth,
                        "target_depth": depth,
                        "source_dimension_vector": [
                            int(value) for value in source.dimension_vector
                        ],
                        "target_dimension_vector": row["dimension_vector"],
                    }
                )
        chain.append(current)
        if recurrences:
            break
    record["syzygies"] = syzygies
    record["recurrences"] = recurrences
    record["elapsed_seconds"] = time.monotonic() - started
    return record


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--class-index", type=int, default=1)
    parser.add_argument("--module-bound", type=int, default=2)
    parser.add_argument("--omega-depth", type=int, default=2)
    parser.add_argument("--max-modules", type=int)
    parser.add_argument("--cross-small", action="store_true")
    parser.add_argument("--summary-only", action="store_true")
    parser.add_argument("--all-five-cycle", action="store_true")
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not args.all_five_cycle and args.class_index not in range(1, 6):
        parser.error("class index must be in 1,...,5")
    if min(args.module_bound, args.omega_depth) < 1:
        parser.error("positive bounds required")

    source = json.loads(args.source.read_text(encoding="utf-8"))
    if args.all_five_cycle:
        started = time.monotonic()
        cases = [two_module_cycle(case) for case in source["cases"][:5]]
        result = {
            "run": {
                "date": datetime.now().astimezone().isoformat(),
                "python": platform.python_version(),
                "qpa_package": f"qpa-rust {version('qpa-rust')}",
                "engine": "qpa Python binding to the source-faithful Rust port",
            },
            "scope": {
                "field": "GF(2)",
                "filtered_class_indices": [1, 2, 3, 4, 5],
                "canonical_tail_bits": [43, 47, 119, 123, 127],
                "module_side": "right modules",
                "path_product": "left-to-right traversal",
            },
            "certificate": {
                "modules": (
                    "M_y has y=1 and all other arrows zero; "
                    "M_x_plus_y has x=y=1 and forward arrows zero"
                ),
                "cycle": (
                    "M_x_plus_y | Omega^2(M_y) and "
                    "M_y | Omega^2(M_x_plus_y)"
                ),
            },
            "all_five_certified": all(
                case["direct_summand_cycle"]["certified"] for case in cases
            ),
            "cases": cases,
            "elapsed_seconds": time.monotonic() - started,
        }
        if not result["all_five_certified"]:
            raise RuntimeError("the five-class module cycle is incomplete")
        text = json.dumps(result, indent=2, sort_keys=True)
        if args.output:
            args.output.write_text(text + "\n", encoding="utf-8")
        print(text)
        return

    case = source["cases"][args.class_index - 1]
    started = time.monotonic()
    quotient = build_quotient(case)
    quiver_algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    enumeration_started = time.monotonic()
    modules = quiver_algebra.all_indec_modules_of_length_at_most(
        args.module_bound
    )
    enumeration_seconds = time.monotonic() - enumeration_started
    if args.max_modules is not None:
        modules = modules[: args.max_modules]

    records = []
    for index, module in enumerate(modules, start=1):
        print(
            f"module {index}/{len(modules)} dv={module.dimension_vector}",
            flush=True,
        )
        record = probe_module(module, omega_depth=args.omega_depth)
        record["module_index"] = index
        records.append(record)
        if record["recurrences"]:
            print(
                f"RECURRENCE module={index} {record['recurrences']}",
                flush=True,
            )

    cross_edges = []
    cycles = []
    if args.cross_small:
        targets = []
        for target_index, target in enumerate(modules, start=1):
            current = target
            for depth in range(1, args.omega_depth + 1):
                current = current.first_syzygy()
                if current.is_zero or current.is_projective:
                    break
                targets.append((target_index, depth, current))
        for target_index, depth, target in targets:
            target_dimensions = [
                int(value) for value in target.dimension_vector
            ]
            for source_index, source in enumerate(modules, start=1):
                if source.is_projective:
                    continue
                source_dimensions = [
                    int(value) for value in source.dimension_vector
                ]
                if any(
                    left > right
                    for left, right in zip(
                        source_dimensions, target_dimensions, strict=True
                    )
                ):
                    continue
                test_started = time.monotonic()
                is_summand = bool(source.is_direct_summand_of(target))
                test_seconds = time.monotonic() - test_started
                if is_summand:
                    edge = {
                        "target_module_index": target_index,
                        "source_module_index": source_index,
                        "syzygy_depth": depth,
                        "target_syzygy_dimension_vector": target_dimensions,
                        "seconds": test_seconds,
                    }
                    cross_edges.append(edge)
                    print(f"CROSS EDGE {edge}", flush=True)

        adjacency: dict[int, set[int]] = {
            index: set() for index in range(1, len(modules) + 1)
        }
        for edge in cross_edges:
            adjacency[int(edge["target_module_index"])].add(
                int(edge["source_module_index"])
            )

        def find_cycle(start: int) -> list[int] | None:
            stack: list[tuple[int, list[int]]] = [(start, [start])]
            while stack:
                vertex, path = stack.pop()
                for following in adjacency[vertex]:
                    if following == start:
                        return [*path, start]
                    if following not in path:
                        stack.append((following, [*path, following]))
            return None

        seen_cycles = set()
        for start in adjacency:
            cycle = find_cycle(start)
            if cycle is None:
                continue
            normalized = tuple(sorted(set(cycle[:-1])))
            if normalized not in seen_cycles:
                seen_cycles.add(normalized)
                cycles.append(cycle)

    result = {
        "scope": {
            "field": "GF(2)",
            "class_index": args.class_index,
            "canonical_tail_bits": int(case["canonical_tail_bits"]),
            "module_length_bound": args.module_bound,
            "omega_depth": args.omega_depth,
            "enumerated_indec_module_count": len(modules),
        },
        "timings_seconds": {
            "enumeration": enumeration_seconds,
            "total": time.monotonic() - started,
        },
        "cross_small_edges": cross_edges,
        "cross_small_cycles": cycles,
        "modules": records,
    }
    text = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.write_text(text + "\n", encoding="utf-8")
    if args.summary_only:
        print(
            json.dumps(
                {
                    "scope": result["scope"],
                    "timings_seconds": result["timings_seconds"],
                    "cross_small_edges": cross_edges,
                    "cross_small_cycles": cycles,
                },
                indent=2,
                sort_keys=True,
            )
        )
    else:
        print(text)


if __name__ == "__main__":
    main()
