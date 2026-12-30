"""Verify the two rational 962-dimensional generator endomorphism algebras."""

import argparse
import json
from pathlib import Path

import qpa
from sympy import Matrix


SOURCE = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")


def terminal_data():
    data = json.loads(SOURCE.read_text())
    quiver = qpa.Quiver(
        [str(i) for i in data["vertices"]], list(map(tuple, data["arrows"]))
    )
    paths = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = []
    for terms in data["relations"]:
        relation = paths.zero()
        for coefficient, word in terms:
            relation += paths.element(quiver.path(word)).scale_left(
                paths.field.element(coefficient)
            )
        relations.append(relation)
    algebra = paths.quotient(relations)
    projectives = algebra.indecomposable_projectives()
    v = projectives[4].minimal_generating_set()[0]
    generator = v.act_by(algebra.path(quiver.path(["s3"]))).add(
        v.act_by(algebra.path(quiver.path(["t3"]))).scale_left(
            algebra.field.element(-2)
        )
    )
    terminal = projectives[4].subrepresentation_inclusion([generator]).cokernel()
    simple = algebra.simple_modules()[2]
    radical = simple.projective_cover().kernel_inclusion().source
    assert radical.dimension_vector == [30, 35, 12, 2, 0]
    extensions = radical.ext1(terminal)
    assert extensions.dimension == 2
    xi = extensions.basis[0]
    inclusion, _ = extensions.syzygy_inclusion.push_out_with(xi)
    target = inclusion.range
    assert target.dimension_vector == [33, 47, 30, 14, 3]
    return algebra, projectives, terminal, simple, radical, extensions, xi, target


def example(edge, inputs):
    algebra, projectives, terminal, simple, radical, extensions, xi, target = inputs
    interval = algebra.module_from_matrices(
        [int(i in (edge - 1, edge)) for i in range(5)], [(f"s{edge - 1}", [[1]])]
    )
    interval_extensions = radical.ext1(interval)
    assert interval_extensions.dimension == {1: 10, 3: 6}[edge]
    zeta = interval_extensions.basis[0]
    joint = qpa.MatrixModule.direct_sum([terminal, interval])
    into_terminal, into_interval = joint.direct_sum_inclusions()
    joint_class = xi.compose(into_terminal).add(zeta.compose(into_interval))
    source = extensions.syzygy_inclusion.push_out_with(joint_class)[0].range

    # The pushout has a canonical quotient onto target, with kernel interval.
    # Recover a representative directly from the module Hom basis as a check.
    quotient = next(
        f
        for f in source.hom_basis_to(target)
        if f.is_surjective and f.kernel().isomorphic_to(interval)
    )
    trace = terminal.hom_basis_to(source)
    assert len(trace) == 1 and trace[0].is_injective
    assert trace[0].compose(quotient).is_injective
    bridge = next(
        f
        for f in target.hom_basis_to(projectives[2])
        if f.cokernel().dimension_vector == simple.dimension_vector
    )
    assert bridge.kernel().isomorphic_to(terminal)
    assert bridge.image_module().isomorphic_to(radical)
    assert trace[0].compose(quotient).compose(bridge).is_zero

    modules = [*projectives, terminal, source, target]
    hom = [[x.hom_dimension_to(y) for y in modules] for x in modules]
    a = Matrix(hom)
    assert int(a.det()) == 1 and sum(map(sum, hom)) == 962
    assert hom[-3:] == [
        [0, 0, 0, 0, 0, 1, 1, 1],
        [0, 2, 13, 35, 30, 18, 31, 31],
        [0, 2, 13, 35, 30, 18, 30, 31],
    ]
    assert source.dimension_vector == [
        x + y for x, y in zip(target.dimension_vector, interval.dimension_vector)
    ]
    # With the proved monomorphism/surjection and these dimension equalities,
    # composition with quotient and bridge gives the desired radical images.
    from_simple = [simple.hom_dimension_to(x) for x in modules]
    assert from_simple == [0, 0, 0, 0, 0, 0, int(edge == 3), 0]
    assert [h - t for h, t in zip(hom[-2], hom[-1])] == [0, 0, 0, 0, 0, 0, 1, 0]
    assert [h - k - t for h, k, t in zip(hom[2], from_simple, hom[-1])] == [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        -1,
    ]
    # The filtered-endomorphism proof in the note uses only these small Hom
    # dimensions. It avoids constructing the radical of a 962-dimensional ring.
    assert target.hom_dimension_to(source) < target.hom_dimension_to(target)
    assert interval.hom_dimension_to(target) == 0
    assert terminal.hom_dimension_to(radical) == 0
    assert simple.hom_dimension_to(projectives[2]) == 0
    assert radical.hom_dimension_to(projectives[2]) == projectives[2].hom_dimension_to(
        projectives[2]
    )
    return {
        "edge": edge,
        "interval_extension_dimension": interval_extensions.dimension,
        "source_dimensions": list(source.dimension_vector),
        "target_dimensions": list(target.dimension_vector),
        "simple_Hom": from_simple,
        "Hom_source_by_row": hom,
        "Cartan_determinant": int(a.det()),
        "dimension": sum(map(sum, hom)),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--output", type=Path)
    group.add_argument("--verify", type=Path)
    args = parser.parse_args()
    inputs = terminal_data()
    result = {
        "field": "Q",
        "basis_class_indices": [0, 0],
        "examples": [example(i, inputs) for i in (1, 3)],
    }
    if args.verify:
        assert json.loads(args.verify.read_text()) == result
        print("Verified both rational examples of dimension 962.")
    elif args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
