"""Check first regular Ext for nine replacements in the tensor seed.

Endomorphisms multiply in row order. Native radical approximations give a
projective presentation of the distinguished right simple without constructing
the endomorphism algebra. The justification is in the accompanying note.
"""

import argparse
from datetime import datetime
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


def map_record(morphism):
    return {
        "source": module_record(morphism.source),
        "range": module_record(morphism.range),
        "vertex_matrices": [
            [[str(c) for c in row] for row in matrix]
            for matrix in morphism.vertex_matrices
        ],
    }


def inputs():
    field = qpa.Field.rational()
    names = ["x", "y", "z", "w"]
    path = qpa.PathAlgebra(
        field, qpa.Quiver(["r"], [("r", "r", name) for name in names])
    )
    x, y, z, w = [path.generator(name) for name in names]
    relations = [a*a for a in [x, y, z, w]]
    relations += [x*y+(y*x).scale_left(field.element(2)),
                  z*w+(w*z).scale_left(field.element(2))]
    relations += [a*b-b*a for a in [x, y] for b in [z, w]]
    algebra = path.quotient(relations)
    assert int(algebra.dimension()) == 16
    projective = algebra.indecomposable_projectives()[0]
    generator = projective.minimal_generating_set()[0]
    x, y, z, w = [algebra.generator(name) for name in names]
    maps = [generator.act_by_quotient_element(a).hom_from_projective()
            for a in [x+y, z+w]]
    direct = qpa.MatrixModule.direct_sum([f.source for f in maps])
    projections = direct.direct_sum_projections()
    combined = projections[0].compose(maps[0])+projections[1].compose(maps[1])
    distinguished = combined.cokernel()
    partials = [f.cokernel() for f in maps]
    quotient_maps = [
        f.morphism_on_cokernel(combined, inclusion, projective.identity())
        for f, inclusion in zip(maps, direct.direct_sum_inclusions(), strict=True)
    ]
    assert all(f is not None and f.is_surjective for f in quotient_maps)
    source = qpa.MatrixModule.direct_sum([f.source for f in quotient_maps])
    projections = source.direct_sum_projections()
    onto = (projections[0].compose(quotient_maps[0])
            + projections[1].compose(quotient_maps[1]))
    ideal_generator = generator.act_by_quotient_element((x+y)*(z+w))
    small_ideal = projective.subrepresentation_inclusion([ideal_generator])
    assert small_ideal.source.dimension == 4
    ideal_generator = small_ideal.preimage_representative(ideal_generator)
    assert ideal_generator is not None
    replacements = {
        "original": projective,
        "fiber": onto.kernel(),
        "syzygy": distinguished.first_syzygy(),
        "cosyzygy": distinguished.injective_envelope().cokernel(),
        "radical_ideal": small_ideal.source.radical_inclusion().compose(small_ideal).cokernel(),
        "socle_ideal": small_ideal.source.socle_inclusion().compose(small_ideal).cokernel(),
    }
    for label, value in [("line_0", y), ("line_1", y+w), ("line_infinity", w)]:
        sub = small_ideal.source.subrepresentation_inclusion([
            ideal_generator.act_by_quotient_element(value)
        ])
        assert sub.source.dimension == 2
        replacements[label] = sub.compose(small_ideal).cokernel()
    assert [m.dimension for m in partials] == [8, 8]
    assert distinguished.dimension == 4
    return algebra, partials, distinguished, replacements


def calculate(label, replacement, partials, distinguished):
    parts = [replacement, *partials, distinguished]
    hom = [[len(m.hom_basis_to(n)) for n in parts] for m in parts]
    # The list approximation avoids forming a large direct-sum endomorphism
    # algebra. Duality turns native right approximations into left ones.
    duals = [parts[i].dual() for i in [1, 2, 0, 3]]
    first = qpa.MatrixModule.radical_right_approximation_by_add(duals, 4).dual()
    assert first.source.isomorphic_to(distinguished)
    assert first.is_injective
    quotient = first.cokernel_projection()
    second = qpa.MatrixModule.right_approximation_by_add_list(duals, quotient.range.dual()).dual()
    identification = quotient.range.isomorphism_to(second.source)
    assert identification is not None
    second = identification.compose(second)
    differential = quotient.compose(second)
    assert first.compose(differential).is_zero
    kernel = differential.kernel_inclusion()
    before = [len(m.hom_basis_to(first.source)) for m in parts]
    cycles = [len(m.hom_basis_to(kernel.source)) for m in parts]
    ext = [a-b for a, b in zip(cycles, before, strict=True)]
    assert all(value >= 0 for value in ext)
    return {
        "case": label,
        "parts": [module_record(m) for m in parts],
        "hom_matrix": hom,
        "endomorphism_dimension": sum(map(sum, hom)),
        "first_approximation": map_record(first),
        "cokernel_projection": map_record(quotient),
        "second_approximation": map_record(second),
        "middle_kernel_inclusion": map_record(kernel),
        "Hom_to_first_source": before,
        "Hom_to_middle_kernel": cycles,
        "regular_ext1": ext,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    algebra, partials, distinguished, replacements = inputs()
    expected = {
        "original": (100, [0, 0, 0, 0]),
        "fiber": (97, [1, 1, 1, 1]),
        "syzygy": (87, [2, 1, 1, 1]),
        "cosyzygy": (87, [5, 5, 5, 5]),
        "radical_ideal": (99, [4, 4, 4, 4]),
        "socle_ideal": (100, [5, 5, 5, 5]),
        "line_0": (99, [2, 2, 2, 2]),
        "line_1": (99, [2, 2, 2, 2]),
        "line_infinity": (99, [2, 2, 2, 2]),
    }
    rows = []
    for label, replacement in replacements.items():
        row = calculate(label, replacement, partials, distinguished)
        assert (row["endomorphism_dimension"], row["regular_ext1"]) == expected[label]
        rows.append(row)
        print(label, "End dimension", row["endomorphism_dimension"],
              "regular Ext1", row["regular_ext1"], flush=True)
    result = {
        "date": datetime.now().astimezone().isoformat(),
        "agent": "/root",
        "engine": "Python QPA (source-faithful Rust port)",
        "qpa_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "field": "Q",
        "conventions": "Right modules; row-order endomorphism multiplication; paths in traversal order.",
        "base_dimension": int(algebra.dimension()),
        "cases": rows,
        "elapsed_seconds": time.monotonic()-start,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print("saved", args.output, "seconds", result["elapsed_seconds"], flush=True)


if __name__ == "__main__":
    main()
