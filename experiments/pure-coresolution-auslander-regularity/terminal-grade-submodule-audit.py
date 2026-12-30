#!/usr/bin/env python3
"""Test the terminal-grade-submodule mechanism on the exact n<=4 census.

For every indecomposable injective I in the recorded all-relations census,
test whether I contains a nonzero submodule whose grade equals pd(I).  The
campaign hypothesis already forces every simple module to be perfect, so the
load-bearing output is whether a failure occurs among simple-perfect algebras.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
from collections import Counter
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
EXPERIMENTS = ROOT / "experiments" / "pure-coresolution-auslander-regularity"
DEFAULT_INPUT = (
    ROOT
    / "data"
    / "pure-coresolution-auslander-regularity"
    / "all-relations-n4-gf2.json"
)


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load("all_relations_n4", EXPERIMENTS / "all-relations-n4-sweep.py")
gate = load("acyclic_survivor_purity", EXPERIMENTS / "acyclic-survivor-purity.py")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    payload = json.loads(args.input.read_text(encoding="utf-8"))
    counts: Counter[tuple[bool, bool]] = Counter()
    simple_perfect_failures: list[dict[str, object]] = []

    for record, row in enumerate(payload["records"]):
        algebra = base.build(
            4,
            tuple(tuple(arrow) for arrow in row["arrows"]),
            [tuple(word) for word in row["path_words"]],
            tuple(row["relation_rref_bitrows"]),
        )
        simples = algebra.simple_modules()
        simple_pds = gate.simple_projective_dimensions(algebra, 3)
        global_dimension = max(simple_pds)
        regular = qpa.MatrixModule.direct_sum(algebra.indecomposable_projectives())
        assert regular is not None
        simple_perfect = (
            [gate.grade(simple, regular, global_dimension) for simple in simples]
            == simple_pds
        )

        for host_vertex, host in enumerate(algebra.indecomposable_injectives()):
            projective_dimension = host.projective_dimension(global_dimension)
            assert projective_dimension is not None
            has_witness = any(
                not inclusion.source.is_zero
                and gate.grade(inclusion.source, regular, global_dimension)
                == projective_dimension
                for inclusion in host.all_submodules().flattened
            )
            counts[(simple_perfect, has_witness)] += 1
            if simple_perfect and not has_witness:
                simple_perfect_failures.append(
                    {
                        "record": record,
                        "arrows": row["arrows"],
                        "relations": row["relation_rref_bitrows"],
                        "host_vertex": host_vertex,
                        "host_dimension_vector": list(host.dimension_vector),
                        "host_projective_dimension": projective_dimension,
                        "simple_projective_dimensions": simple_pds,
                    }
                )

    result = {
        "schema_version": 1,
        "field": "GF(2)",
        "module_side": "right",
        "input": str(args.input),
        "presentation_count": len(payload["records"]),
        "injective_occurrence_counts": {
            f"simple_perfect={simple_perfect},has_witness={has_witness}": count
            for (simple_perfect, has_witness), count in sorted(counts.items())
        },
        "simple_perfect_failures": simple_perfect_failures,
    }
    rendered = json.dumps(result, indent=2, sort_keys=True)
    print(rendered)
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    return 1 if simple_perfect_failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
