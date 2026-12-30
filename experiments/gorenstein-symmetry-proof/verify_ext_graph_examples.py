"""Verify two fixed Ext graphs, finite preenvelopes and ordered filtrations.

All algebra, module, Hom, Ext, pushout and pullback operations use QPA.
This is a fixed example verification, not a search for GSC counterexamples.
"""

from __future__ import annotations

import argparse
import json
import platform
from collections import deque
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


def reachable_order(matrix: list[list[int]], initial: list[int]):
    # An entry Ext^1(C_i,C_j) gives a dependency edge j -> i.
    size = len(matrix)
    reached = {i for i, value in enumerate(initial) if value}
    queue = deque(sorted(reached))
    while queue:
        source = queue.popleft()
        for target in range(size):
            if matrix[target][source] and target not in reached:
                reached.add(target)
                queue.append(target)
    indegree = {
        i: sum(bool(matrix[i][j]) for j in reached) for i in reached
    }
    queue = deque(sorted(i for i in reached if indegree[i] == 0))
    order = []
    while queue:
        source = queue.popleft()
        order.append(source)
        for target in sorted(reached):
            if matrix[target][source]:
                indegree[target] -= 1
                if indegree[target] == 0:
                    queue.append(target)
    return sorted(reached), order if len(order) == len(reached) else None


def graph_data(bricks, regular, labels):
    matrix = [[left.ext1(right).dimension for right in bricks] for left in bricks]
    initial = [brick.ext1(regular).dimension for brick in bricks]
    reached, order = reachable_order(matrix, initial)
    return {
        "labels": labels,
        "dimension_vectors": [brick.dimension_vector for brick in bricks],
        "ext1_matrix_row_source_column_target": matrix,
        "initial_ext1_to_regular": initial,
        "reachable_indices": reached,
        "dependency_topological_order": order,
    }


def construct_preenvelope(bricks, regular, graph):
    order = graph["dependency_topological_order"]
    assert order is not None
    matrix = graph["ext1_matrix_row_source_column_target"]
    bounds = graph["initial_ext1_to_regular"].copy()
    for source in order:
        for target in order:
            bounds[target] += matrix[target][source] * bounds[source]
    dimension_bound = regular.dimension + sum(
        bounds[i] * bricks[i].dimension for i in order
    )
    current = regular
    inclusion = regular.identity()
    stages = []
    processed = []
    for index in order:
        brick = bricks[index]
        assert brick.ext1(brick).dimension == 0
        ext = brick.ext1(current)
        rank = ext.dimension
        stage_inclusion = current.identity()
        for representative in ext.basis:
            pushed = ext.syzygy_inclusion.push_out_with(
                representative.compose(stage_inclusion)
            )
            assert pushed is not None
            step = pushed[0]
            assert step.is_injective
            stage_inclusion = stage_inclusion.compose(step)
        inclusion = inclusion.compose(stage_inclusion)
        current = stage_inclusion.range
        processed.append(index)
        assert all(bricks[i].ext1(current).dimension == 0 for i in processed)
        if rank:
            quotient = qpa.MatrixModule.direct_sum([brick] * rank)
            assert quotient is not None
            assert stage_inclusion.cokernel().isomorphic_to(quotient)
        assert rank <= bounds[index]
        stages.append({"brick": graph["labels"][index], "multiplicity": rank,
                       "middle_dimension": current.dimension})
    final_ext = [brick.ext1(current).dimension for brick in bricks]
    assert final_ext == [0] * len(bricks)
    assert inclusion.is_injective
    assert current.dimension <= dimension_bound
    return {
        "stages": stages,
        "multiplicity_upper_bounds": bounds,
        "dimension_upper_bound": dimension_bound,
        "middle_dimension_vector": current.dimension_vector,
        "cokernel_dimension_vector": inclusion.cokernel().dimension_vector,
        "final_ext1_from_bricks": final_ext,
        "regular_inclusion_is_monomorphism": True,
    }, current


def verify_stabilized_certificate(regular, projectives, injectives, simples, *, loop):
    """Pull back the last map in the length-two injective coresolution."""
    z1 = regular.injective_envelope().cokernel()
    envelope = z1.injective_envelope()
    onto_z2 = envelope.cokernel_projection()
    z2 = onto_z2.range
    assert z2.injective_envelope().is_isomorphism
    cover = z2.projective_cover()
    pulled = cover.pull_back_with(onto_z2)
    assert pulled is not None
    onto_injective, onto_projective = pulled
    middle = onto_injective.source
    stabilized = qpa.MatrixModule.direct_sum([z1, cover.source])
    assert stabilized is not None and middle.isomorphic_to(stabilized)
    assert onto_injective.is_surjective
    assert onto_injective.kernel().isomorphic_to(cover.kernel())
    assert onto_projective.is_surjective
    assert onto_projective.kernel().isomorphic_to(z1)
    assert onto_projective.is_split_epimorphism
    count = 3 if loop else 2
    expected_projective = qpa.MatrixModule.direct_sum([projectives[0]] * count)
    assert expected_projective is not None and cover.source.isomorphic_to(expected_projective)
    expected_z1 = qpa.MatrixModule.direct_sum(
        [injectives[1]] * 3 + [simples[1]] * 3 if loop
        else [simples[0]] * 3 + [simples[1]] * 2
    )
    assert expected_z1 is not None and z1.isomorphic_to(expected_z1)
    result = {
        "z1_dimension_vector": z1.dimension_vector,
        "injective_quotient_dimension_vector": envelope.range.dimension_vector,
        "z2_dimension_vector": z2.dimension_vector,
        "projective_complement_multiplicities": [count, 0, 0],
        "kernel_dimension_vector": cover.kernel().dimension_vector,
        "stabilized_middle_dimension_vector": middle.dimension_vector,
        "exact_and_projectively_split": True,
        "z1_decomposition": "I2^3 + S2^3" if loop else "S1^3 + S2^2",
    }
    if loop:
        result["ordered_complements"] = verify_ordered_complements(
            z1, onto_injective, projectives, injectives, simples
        )
    return result


def verify_ordered_complements(z1, base_projection, projectives, injectives, simples):
    """Check the Hom/Ext obstruction and generators of ordered certificates."""
    module = injectives[0].first_syzygy()
    covers = [injective.projective_cover() for injective in injectives]
    cover_multiplicities = [[1, 0, 0], [1, 0, 0], [1, 1, 0]]
    for cover, multiplicities in zip(covers, cover_multiplicities):
        expected = qpa.MatrixModule.direct_sum([
            projective
            for projective, count in zip(projectives, multiplicities)
            for _ in range(count)
        ])
        assert expected is not None and cover.source.isomorphic_to(expected)
    expected_kernels = [module, simples[2], qpa.MatrixModule.direct_sum([simples[2]] * 2)]
    assert all(expected is not None and cover.kernel().isomorphic_to(expected)
               for cover, expected in zip(covers, expected_kernels))

    targets = [z1, *projectives, *injectives, module, simples[2]]
    labels = ["Z1", "P1", "P2", "P3", "I1", "I2", "I3", "M", "S3"]
    hom = [[len(simple.hom_basis_to(target)) for target in targets]
           for simple in simples[:2]]
    ext = [[simple.ext1(target).dimension for target in targets]
           for simple in simples[:2]]
    assert hom[0] == [0, 0, 0, 0, 1, 0, 0, 0, 0]
    assert ext[0] == [3, 0, 0, 0, 0, 0, 0, 1, 0]
    assert hom[1] == [6, 0, 0, 0, 0, 1, 0, 0, 0]

    def sum_maps(maps):
        source = qpa.MatrixModule.direct_sum([arrow.source for arrow in maps])
        target = qpa.MatrixModule.direct_sum([arrow.range for arrow in maps])
        assert source is not None and target is not None
        terms = [projection.compose(arrow).compose(inclusion)
                 for projection, arrow, inclusion in zip(
                     source.direct_sum_projections(), maps, target.direct_sum_inclusions()
                 )]
        total = terms[0]
        for term in terms[1:]:
            total = total + term
        return total

    # Each row specifies (u,v,w,x), including both quotient choices for P1.
    samples = [(3, 0, 0, 0), (4, 0, 0, 0), (4, 0, 0, 1), (4, 1, 1, 0)]
    certificates = []
    zero = projectives[2].identity().kernel()
    for u, v, w, x in samples:
        extra_p1 = u - v - 3
        assert 0 <= x <= extra_p1
        arrows = ([base_projection] + [covers[2]] * v + [covers[0]] * x
                  + [covers[1]] * (extra_p1 - x)
                  + [projectives[2].zero_map_to(zero)] * w)
        onto_injective = sum_maps(arrows)
        assert onto_injective.is_surjective
        expected_middle = qpa.MatrixModule.direct_sum(
            [z1] + [projectives[0]] * u + [projectives[1]] * v + [projectives[2]] * w
        )
        expected_kernel = qpa.MatrixModule.direct_sum(
            [module] * (x + 3) + [simples[2]] * (u + v + w - x - 3)
        )
        expected_quotient = qpa.MatrixModule.direct_sum(
            [injectives[0]] * x + [injectives[1]] * (3 + u - v - x)
            + [injectives[2]] * v
        )
        assert expected_middle is not None and onto_injective.source.isomorphic_to(expected_middle)
        assert expected_kernel is not None and onto_injective.kernel().isomorphic_to(expected_kernel)
        assert expected_quotient is not None and onto_injective.range.isomorphic_to(expected_quotient)
        certificates.append({
            "projective_multiplicities": [u, v, w],
            "kernel_multiplicities_M_S3": [x + 3, u + v + w - x - 3],
            "injective_multiplicities": [x, 3 + u - v - x, v],
            "middle_dimension_vector": onto_injective.source.dimension_vector,
            "exact": True,
        })
    return {
        "projective_cover_multiplicities": cover_multiplicities,
        "test_modules": ["S1", "S2"], "target_labels": labels,
        "hom_dimensions": hom, "ext1_dimensions": ext,
        "constructed_certificates": certificates,
    }


def verify_example(field, field_name: str, *, loop: bool):
    arrows = [(1, 2, "a"), (2, 3, "b"), (2 if loop else 1, 3, "c")]
    quiver = qpa.Quiver.indexed(3, arrows)
    path_algebra = qpa.PathAlgebra(field, quiver)
    relation = ["a", "c" if loop else "b"]
    algebra = path_algebra.quotient([
        path_algebra.generator(relation[0]) * path_algebra.generator(relation[1])
    ])
    simples = algebra.simple_modules()
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    syzygies = [module.first_syzygy() for module in injectives]
    regular = qpa.MatrixModule.direct_sum(projectives)
    assert regular is not None
    simple_pd = [module.projective_dimension(3) for module in simples]
    injective_pd = [module.projective_dimension(3) for module in injectives]
    assert simple_pd == [2, 1, 0]
    assert injective_pd == ([2, 1, 1] if loop else [2, 1, 2])

    saturation = None
    if loop:
        module = syzygies[0]
        assert module.dimension_vector == [0, 1, 1]
        assert module.is_indecomposable and module.ext1(module).dimension == 1
        assert module.projective_dimension(2) == 1
        endomorphisms = module.hom_basis_to(module)
        assert endomorphisms is not None and len(endomorphisms) == 1
        assert [module.ext1(p).dimension for p in projectives] == [1, 1, 1]
        assert syzygies[1].isomorphic_to(simples[2])
        double_s3 = qpa.MatrixModule.direct_sum([simples[2], simples[2]])
        assert double_s3 is not None and syzygies[2].isomorphic_to(double_s3)
        original_bricks = injectives + [module, simples[2]]
        original = graph_data(original_bricks, regular, ["I1", "I2", "I3", "M", "S3"])
        assert original["dependency_topological_order"] is None
        # The unique nonzero class gives 0 -> M -> P1 + S2 -> I2 -> 0.
        ext = injectives[1].ext1(module)
        assert ext.dimension == 1
        pushed = ext.syzygy_inclusion.push_out_with(ext.basis[0])
        assert pushed is not None
        embedding = pushed[0]
        wanted = qpa.MatrixModule.direct_sum([projectives[0], simples[1]])
        assert wanted is not None and embedding.range.isomorphic_to(wanted)
        assert embedding.is_injective
        assert embedding.cokernel().isomorphic_to(injectives[1])
        saturation = {"extension": "0 -> M -> P1 direct-sum S2 -> I2 -> 0",
                      "verified": True, "new_summand": "S2"}
        bricks = simples
        graph = graph_data(bricks, regular, ["S1", "S2", "S3"])
    else:
        s2_s3 = qpa.MatrixModule.direct_sum([simples[1], simples[2]])
        assert s2_s3 is not None
        assert all(syzygies[i].isomorphic_to(s2_s3) for i in [0, 2])
        assert syzygies[1].isomorphic_to(simples[2])
        assert syzygies[2].ext1(syzygies[2]).dimension == 1
        bricks = injectives + [simples[1], simples[2]]
        graph = graph_data(bricks, regular, ["I1", "I2", "I3", "S2", "S3"])
        original = graph
        assert graph["ext1_matrix_row_source_column_target"][3][4] == 1

    assert graph["dependency_topological_order"] is not None
    constructed, middle = construct_preenvelope(bricks, regular, graph)
    injective_multiplicities = [0, 0, 4] if loop else [0, 3, 3]
    expected_middle = qpa.MatrixModule.direct_sum([
        injective for injective, multiplicity in zip(injectives, injective_multiplicities)
        for _ in range(multiplicity)
    ])
    assert expected_middle is not None and middle.isomorphic_to(expected_middle)
    constructed["injective_multiplicities"] = injective_multiplicities
    stabilized = verify_stabilized_certificate(
        regular, projectives, injectives, simples, loop=loop
    )
    return {
        "name": "regular_loop" if loop else "split_syzygy",
        "field": field_name,
        "vertices": [1, 2, 3], "arrows": arrows, "zero_relation": relation,
        "algebra_dimension": int(algebra.dimension()),
        "simple_projective_dimensions": simple_pd,
        "injective_projective_dimensions": injective_pd,
        "syzygy_dimension_vectors": [module.dimension_vector for module in syzygies],
        "original_graph": original, "saturation": saturation,
        "construction_graph": graph, "preenvelope": constructed,
        "stabilized_filtration_certificate": stabilized,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    cases = [verify_example(field, name, loop=loop)
             for name, field in [("GF(2)", qpa.Field.prime(2)), ("Q", qpa.Field.rational())]
             for loop in [False, True]]
    result = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex", "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"), "python_version": platform.python_version(),
        "conventions": "finite-dimensional right modules; paths in travel order",
        "scope": "two fixed algebras, each over GF(2) and Q", "cases": cases,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(args.output), "verified_cases": len(cases),
                      "middle_dimensions": [sum(case["preenvelope"]["middle_dimension_vector"])
                                            for case in cases]}))


if __name__ == "__main__":
    main()
