#!/usr/bin/env python3
"""P-77: exact syzygy-repeat certificates on P-76 one-sided targets.

P-76 records the unique self-injective-dimension side not already proved
infinite by the Cartan--Euler obstruction.  This verifier rebuilds precisely
the rows whose stored syzygy dimension vectors repeat and tests actual module
isomorphism.  A repeated nonzero syzygy makes that minimal resolution
eventually periodic and therefore proves its projective dimension infinite.
Together with the opposite Cartan certificate, such a row satisfies GSC with
both self-injective dimensions infinite.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import platform
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


P76 = load("p76_stratum", "p76-loewy4-degree-three-stratum.py")

import sys  # noqa: E402

sys.path.insert(0, str(ROOT))
from lib.gorenstein_symmetry_qpa import dual_regular_module  # noqa: E402


FIELD = qpa.Field.prime(2)


def element(generators, labels):
    value = generators[labels[0]]
    for label in labels[1:]:
        value = value * generators[label]
    return value


def rebuild(row):
    vertices, arrows = P76.QUIVERS[row["quiver"]]
    quiver = qpa.Quiver.indexed(vertices, arrows)
    parent = qpa.PathAlgebra(FIELD, quiver)
    generators = {label: parent.generator(label) for _s, _t, label in arrows}
    relations = []
    for degree_key in ("relations_degree_two", "relations_degree_three"):
        for block in row[degree_key]:
            for relation in block["basis"]:
                value = element(generators, relation[0])
                for labels in relation[1:]:
                    value = value + element(generators, labels)
                relations.append(value)
    for _source, _target, labels in P76.STRATUM.paths_of_degree(arrows, 4):
        relations.append(element(generators, labels))
    algebra = parent.quotient(relations)
    assert int(algebra.dimension()) == row["dimension"]
    engine_cartan = [
        [int(value) for value in projective.dimension_vector]
        for projective in algebra.indecomposable_projectives()
    ]
    assert engine_cartan == row["cartan"]
    return algebra


def stored_walk(row):
    key = "right_run" if row["cartan_profile"] == "left-infinite-only" else "left_run"
    return row[key]["syzygy_dimension_vectors"]


def has_duplicate_vector(vectors):
    return len({tuple(vector) for vector in vectors}) != len(vectors)


def repeat_walk(module, steps, dimension_cap):
    current = module
    seen = [current]
    vectors = []
    for step in range(1, steps + 1):
        if current.is_zero or current.is_projective:
            return {"verdict": "terminated", "step": step - 1, "vectors": vectors}
        current = current.first_syzygy()
        vector = [int(value) for value in current.dimension_vector]
        vectors.append(vector)
        if current.is_zero or current.is_projective:
            return {"verdict": "terminated", "step": step, "vectors": vectors}
        if sum(vector) > dimension_cap:
            return {"verdict": "dimension_cap", "step": step, "vectors": vectors}
        for matched, earlier in enumerate(seen):
            if list(map(int, earlier.dimension_vector)) == vector and current.isomorphic_to(earlier):
                return {
                    "verdict": "repeat",
                    "step": step,
                    "matched": matched,
                    "period": step - matched,
                    "vectors": vectors,
                }
        seen.append(current)
    return {"verdict": "budget", "step": steps, "vectors": vectors}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()

    source = json.loads(arguments.input.read_text())
    steps = int(source["scope"]["bound"])
    dimension_cap = int(source["scope"]["dimension_cap"])
    rows = []
    counts = Counter()
    for index, row in enumerate(source["rows"]):
        vectors = stored_walk(row)
        if not has_duplicate_vector(vectors):
            continue
        counts["dimension_vector_repeat_candidates"] += 1
        algebra = rebuild(row)
        open_algebra = (
            algebra.opposite()
            if row["cartan_profile"] == "left-infinite-only"
            else algebra
        )
        result = repeat_walk(dual_regular_module(open_algebra), steps, dimension_cap)
        assert result["vectors"] == vectors[: len(result["vectors"])], (index, result, vectors)
        counts[result["verdict"]] += 1
        rows.append(
            {
                "input_row": index,
                "quiver": row["quiver"],
                "dimension": row["dimension"],
                "cartan_profile": row["cartan_profile"],
                "cartan": row["cartan"],
                "relations_degree_two": row["relations_degree_two"],
                "relations_degree_three": row["relations_degree_three"],
                **result,
            }
        )

    payload = {
        "schema_version": 1,
        "engine": {
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "scope": {
            "field": "GF(2)",
            "source": str(arguments.input),
            "test": "actual QPA module isomorphism at every repeated syzygy dimension vector",
            "steps": steps,
            "dimension_cap": dimension_cap,
        },
        "counts": dict(counts),
        "rows": rows,
    }
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(dict(counts), indent=2))
    print(f"wrote {arguments.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
