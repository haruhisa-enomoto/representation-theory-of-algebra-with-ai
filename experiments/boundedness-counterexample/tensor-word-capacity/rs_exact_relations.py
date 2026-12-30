"""Build exact positive/strong relations in one amalgamated RS module pool."""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
PROGRAM = (
    ROOT
    / "experiments/boundedness-counterexample/tensor-amplification"
    / "rickard_schofield.py"
)
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import orthogonal_using_closure  # noqa: E402


def load():
    specification = importlib.util.spec_from_file_location("rs_exact_source", PROGRAM)
    if specification is None or specification.loader is None:
        raise RuntimeError(PROGRAM)
    module = importlib.util.module_from_spec(specification)
    sys.modules["rs_exact_source"] = module
    specification.loader.exec_module(module)
    return module


source = load()


def residue_degree(module: qpa.MatrixModule) -> int:
    endomorphisms = module.endomorphism_algebra()
    return endomorphisms.dimension - len(endomorphisms.radical_basis_matrices)


def analyze(arms: int, parameters, bound: int):
    started = time.monotonic()
    quotient, algebra = source.parameters_probe.build(arms, parameters)
    raw_modules = algebra.all_indec_modules_of_length_at_most(bound)
    candidates = []

    def append(label, module):
        if any(
            source.parameters_probe.amalgam.isomorphic(module, old)
            for _, old in candidates
        ):
            return
        candidates.append((label, module))

    for family, modules in (
        ("P", quotient.indecomposable_projectives()),
        ("I", quotient.indecomposable_injectives()),
    ):
        for index, module in enumerate(modules):
            append(f"{family}{index + 1}", module)
    for index, module in enumerate(raw_modules):
        append(f"M{index}", module)

    certified = []
    closures = {}
    residues = {}
    unresolved = 0
    for index, (_, module) in enumerate(candidates):
        closure = source.parameters_probe.self_orthogonal_closure(module, 256, 1024)
        if closure.status == "certified":
            certified.append(index)
            closures[index] = closure
            residues[index] = residue_degree(module)
        elif closure.status == "unresolved":
            unresolved += 1

    positive = set()
    strong = set()
    for source_position, source_index in enumerate(certified):
        for target_position, target_index in enumerate(certified):
            source_module = candidates[source_index][1]
            target_module = candidates[target_index][1]
            if orthogonal_using_closure(
                source_module, closures[source_index], target_module
            ):
                positive.add((source_position, target_position))
                if not source_module.hom_basis_to(target_module):
                    strong.add((source_position, target_position))

    rank = arms + 2
    result = {
        "field": "GF(2)",
        "arms": arms,
        "parameters": list(parameters),
        "module_dimension_bound": bound,
        "algebra_dimension": int(quotient.dimension()),
        "target_rank": rank,
        "threshold": rank**2 + 1,
        "raw_indec": len(raw_modules),
        "candidate_types": len(candidates),
        "certified_elementary_types": len(certified),
        "unresolved": unresolved,
        "positive_edges_including_diagonal": len(positive),
        "strong_edges": len(strong),
        "modules": [
            {
                "position": position,
                "type_index": index,
                "label": candidates[index][0],
                "dimension_vector": list(candidates[index][1].dimension_vector),
                "residue_degree": residues[index],
            }
            for position, index in enumerate(certified)
        ],
        "positive_edges": [list(edge) for edge in sorted(positive)],
        "strong_edges_list": [list(edge) for edge in sorted(strong)],
        "seconds": round(time.monotonic() - started, 6),
    }
    if any(module["residue_degree"] != 1 for module in result["modules"]):
        raise RuntimeError("non-elementary certified type")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arms", type=int, choices=(2, 3, 4), required=True)
    parser.add_argument("--parameters", type=int, nargs="+", required=True)
    parser.add_argument("--bound", type=int)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if len(args.parameters) != 2 * args.arms:
        parser.error("--parameters needs two codes per arm")
    if any(parameter not in range(3) for parameter in args.parameters):
        parser.error("parameter codes must be 0, 1, or 2")
    bound = args.bound if args.bound is not None else (4 if args.arms == 4 else 5)
    result = analyze(args.arms, tuple(args.parameters), bound)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps({
        key: result[key]
        for key in (
            "field",
            "arms",
            "parameters",
            "module_dimension_bound",
            "algebra_dimension",
            "target_rank",
            "threshold",
            "raw_indec",
            "candidate_types",
            "certified_elementary_types",
            "unresolved",
            "positive_edges_including_diagonal",
            "strong_edges",
            "seconds",
        )
    }, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
