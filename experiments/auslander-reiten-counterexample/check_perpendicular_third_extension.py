"""Construct the third-extension cone of J and check its first self-Ext."""

import argparse
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
import time

import qpa


def module_record(module):
    return {
        "dimension_vector": module.dimension_vector,
        "arrow_actions": [
            [[i, j, str(c)] for i, row in enumerate(matrix)
             for j, c in enumerate(row) if not c.is_zero]
            for matrix in module.arrow_matrices
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    source_path = Path("data/auslander-reiten-counterexample/factor-swap-core-corner.json")
    source_bytes = source_path.read_bytes()
    record = json.loads(source_bytes)
    field = qpa.Field.rational()

    def scalar(value):
        value = Fraction(value)
        return field.element(value.numerator, value.denominator)

    path = qpa.PathAlgebra(field, qpa.Quiver(record["vertices"], [tuple(a) for a in record["arrows"]]))
    relations = []
    for terms in record["relations"]:
        relation = path.zero()
        for names, coefficient in terms:
            value = path.generator(names[0])
            for name in names[1:]:
                value *= path.generator(name)
            relation += value.scale_left(scalar(coefficient))
        relations.append(relation)
    algebra = path.quotient(relations)
    assert int(algebra.dimension()) == 190
    qa = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
    j = qa.right_module_over_path_algebra_with_dimensions(
        record["j_dimension_vector"],
        [(name, [[scalar(c) for c in row] for row in matrix])
         for name, matrix in record["j_arrow_matrices"]],
    )
    syzygy = j.first_syzygy().first_syzygy()
    extension = syzygy.ext1(j)
    assert extension.dimension == 1
    pushout = extension.syzygy_inclusion.push_out_with(extension.basis[0])
    assert pushout is not None
    middle = pushout[0].range
    assert middle == pushout[1].range
    inclusion = next(f for f in pushout if f.source.dimension_vector == j.dimension_vector)
    assert inclusion.source.dimension_vector == j.dimension_vector
    assert inclusion.is_injective
    assert inclusion.cokernel().isomorphic_to(syzygy)
    assert middle.dimension_vector == [24, 24, 32, 10]
    result = {
        "date": datetime.now().astimezone().isoformat(),
        "agent": "/root",
        "engine": "Python QPA (source-faithful Rust port)",
        "qpa_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "field": "Q",
        "conventions": "Right modules; paths in traversal order.",
        "input_path": str(source_path),
        "input_sha256": sha256(source_bytes).hexdigest(),
        "J": module_record(j),
        "Omega2_J": module_record(syzygy),
        "Ext3_J_J_dimension": extension.dimension,
        "middle": module_record(middle),
        "middle_socle": middle.socle().dimension_vector,
        "J_inclusion": [[[str(c) for c in row] for row in matrix]
                        for matrix in inclusion.vertex_matrices],
        "Ext1_middle_middle_dimension": middle.ext1(middle).dimension,
        "elapsed_seconds": time.monotonic()-start,
    }
    assert result["Ext1_middle_middle_dimension"] == 1
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print("middle", middle.dimension_vector, "self Ext1", 1,
          "seconds", result["elapsed_seconds"], "saved", args.output, flush=True)


if __name__ == "__main__":
    main()
