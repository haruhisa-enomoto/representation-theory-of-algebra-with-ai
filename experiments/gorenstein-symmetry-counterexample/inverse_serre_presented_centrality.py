"""Exact directed-enveloping-module test of the inverse-Serre central arrow.

Standalone A25 input. All quotient, module, map, cokernel and Hom operations
are source-faithful QPA calls. The earlier cyclic-quotient probe is not used.
"""
import argparse
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import resource
import time

import qpa

RELATIONS = [
    [(-1, 1, 1), (2, 1, 2), (1, 2, 1), (-2, 2, 2), (2, 3, 3), (2, 4, 3)],
    [(2, 1, 2), (1, 2, 1), (-3, 2, 2), (-2, 3, 3)],
    [(-1, 1, 3), (2, 2, 3)],
    [(-2, 1, 4), (-2, 3, 1), (1, 3, 2), (1, 4, 2), (-2, 5, 3)],
    [(1, 1, 4), (-1, 2, 4), (-2, 3, 1), (1, 3, 2), (-2, 5, 3)],
    [(1, 1, 4), (-2, 3, 1), (-2, 4, 1), (1, 4, 2)],
    [(2, 3, 4), (-1, 4, 4), (1, 5, 1), (1, 5, 2)],
]


def build_a():
    field = qpa.Field.rational()
    quiver = qpa.Quiver(["1", "2", "3"],
        [("1", "2", f"a{i}") for i in range(1, 5)] +
        [("2", "3", f"b{j}") for j in range(1, 6)])
    path = qpa.PathAlgebra(field, quiver)
    relations = []
    for terms in RELATIONS:
        rel = path.zero()
        for c, j, i in terms:
            rel = rel + (path.generator(f"a{i}") * path.generator(f"b{j}")).scale_left(field.element(c))
        relations.append(rel)
    return path.quotient(relations)


def scalar_string(x):
    n, d = str(x.numerator), str(x.denominator)
    return n if d == "1" else n + "/" + d


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--cpu-seconds", type=int, default=180)
    parser.add_argument("--memory-gib", type=int, default=2)
    args = parser.parse_args()
    limit = args.memory_gib * 1024**3
    resource.setrlimit(resource.RLIMIT_AS, (limit, limit))
    resource.setrlimit(resource.RLIMIT_CPU, (args.cpu_seconds, args.cpu_seconds))
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    started = time.monotonic()
    record = {
        "status": "running", "field": "Q", "engine": "qpa-rust",
        "version": version("qpa-rust"),
        "convention": "QPA traversal paths; right modules over Aop tensor A act by left and right multiplication",
        "relations": RELATIONS,
        "relation_sha256": hashlib.sha256(json.dumps(RELATIONS, separators=(",", ":")).encode()).hexdigest(),
        "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "resource_guard": {"cpu_seconds": args.cpu_seconds, "address_space_bytes": limit},
        "stages": [],
    }
    def stage(name, **values):
        record.update(values)
        item = {"name": name, "elapsed_seconds": time.monotonic() - started}
        record["stages"].append(item)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, indent=2) + "\n")
        print(json.dumps({**item, **{k: v for k, v in values.items() if k not in ("central_basis_cover_diagonal", "central_basis_quotient_diagonal")}}), flush=True)

    stage("starting directed A25 construction")
    aq = build_a()
    assert aq.dimension() == "25"
    a = qpa.QuiverAlgebra.from_quotient_algebra(aq)
    env = a.enveloping_algebra()
    ae = env.quotient
    assert ae.dimension() == "625"
    op = env.factor(1).quotient_algebra
    orig = env.factor(2).quotient_algebra
    assert orig.is_identical(aq)
    stage("directed enveloping algebra built", algebra_dimension=25,
          enveloping_dimension=625,
          enveloping_vertex_names=[ae.quiver.vertex_at(i).name for i in range(1, 10)])

    def tensor(left_name, right_name):
        left = op.generator(aq.quiver.opposite_name(left_name))
        right = orig.generator(right_name)
        return env.simple_tensor(qpa.QuiverAlgebraElement.from_quotient_element(left),
                                 qpa.QuiverAlgebraElement.from_quotient_element(right)).quotient_element
    def vertex(i, j):
        element = tensor(str(i), str(j))
        support = ae.left_support_of_quiver_algebra_element(element)
        assert len(support) == 1
        return support[0]

    generator_vertex = vertex(3, 1)
    source_vertices = [vertex(2, 1)] * 4 + [vertex(3, 2)] * 5
    target_vertices = [generator_vertex] * 7
    matrix = [[ae.zero() for _ in range(9)] for _ in range(7)]
    for h, terms in enumerate(RELATIONS):
        for coefficient, j, i in terms:
            scalar = aq.field.element(coefficient)
            matrix[h][i - 1] = matrix[h][i - 1] + tensor(f"b{j}", "1").scale_left(scalar)
            matrix[h][4 + j - 1] = matrix[h][4 + j - 1] + tensor("3", f"a{i}").scale_left(scalar)
    stage("nine derivative columns assembled", source_vertices=source_vertices,
          target_vertices=target_vertices)
    # Avoid the documented upstream-QPA coefficient-bearing-tip failure of
    # FromMatrixToHomomorphismOfProjectives. All operations below are QPA.
    indecomposable = ae.indecomposable_projectives()[generator_vertex - 1]
    cover = qpa.MatrixModule.direct_sum([indecomposable] * 7)
    assert cover is not None and cover.dimension == 2394
    unit = env.algebra.element_as_indec_projective(
        qpa.QuiverAlgebraElement.from_quotient_element(tensor("3", "1")))
    generators = [inclusion.image(unit) for inclusion in cover.direct_sum_inclusions()]
    derivative_vectors = []
    for column in range(9):
        vector = cover.zero_element()
        for row in range(7):
            if not matrix[row][column].is_zero:
                vector = vector + generators[row].act_by_quotient_element(matrix[row][column])
        assert vector.support_vertices == [source_vertices[column]]
        derivative_vectors.append(vector)
    stage("actual derivative vectors built", cover_dimension=cover.dimension,
          constructor="QPA projective generators, right actions, HomFromProjective and sums")
    maps = []
    for index, vector in enumerate(derivative_vectors):
        hom = vector.hom_from_projective()
        assert hom is not None
        maps.append(hom)
        stage("one derivative generator map built", generator_index=index)
    source = qpa.MatrixModule.direct_sum([hom.source for hom in maps])
    assert source is not None and source.dimension == 930
    projections = source.direct_sum_projections()
    differential = None
    for index, (projection, hom) in enumerate(zip(projections, maps)):
        term = projection.compose(hom)
        differential = term if differential is None else differential.add(term)
        stage("one derivative map accumulated", generator_index=index)
    assert differential is not None and differential.range.dimension == 2394
    stage("actual presentation map built", source_dimension=source.dimension)
    # We now compute the presented map space, not the bimodule cokernel.
    # All cokernels, maps, kernels and preimages remain QPA operations.
    field = aq.field
    zero, one = field.element(0), field.element(1)
    scalar_algebra = qpa.PathAlgebra(field, qpa.Quiver(["k"], []))
    def vector_space(n):
        return scalar_algebra.module_from_integer_matrices([n], [])
    dmat = differential.vertex_matrices
    corner_data = {}
    for i, j in [(1,1),(2,2),(3,3),(1,2),(2,3)]:
        at = vertex(i,j)-1
        vs, vt = vector_space(source.dimension_vector[at]), vector_space(cover.dimension_vector[at])
        dm = vs.homomorphism_to(vt, [dmat[at]])
        quotient = dm.cokernel_projection()
        corner_data[i,j] = (vs,vt,dm,quotient)
        stage("QPA corner quotient built", corner=[i,j],
              corner_relation_dimension=vs.dimension,
              corner_cover_dimension=vt.dimension,
              corner_quotient_dimension=quotient.range.dimension)
    diagonal_blocks = []
    d_source_size = d_target_size = 0
    for i in [1,2,3]:
        vs,vt,dm,quotient = corner_data[i,i]
        diagonal_blocks.append({"vertex":i,"ae_vertex":vertex(i,i),
            "relation_offset":d_source_size,"cover_offset":d_target_size,
            "relation_dimension":vs.dimension,"cover_dimension":vt.dimension,
            "quotient_dimension":quotient.range.dimension})
        d_source_size += vs.dimension
        d_target_size += vt.dimension
    diag_rows = [[zero]*d_target_size for _ in range(d_source_size)]
    for block in diagonal_blocks:
        mat = corner_data[block["vertex"],block["vertex"]][2].vertex_matrices[0]
        for row_index,row in enumerate(mat):
            diag_rows[block["relation_offset"]+row_index][block["cover_offset"]:block["cover_offset"]+block["cover_dimension"]] = row
    relation_diagonal, cover_diagonal = vector_space(d_source_size),vector_space(d_target_size)
    diag_map=relation_diagonal.homomorphism_to(cover_diagonal,[diag_rows])
    diag_quotient=diag_map.cokernel_projection()
    assert diag_quotient.range.dimension==243
    stage("QPA diagonal relation quotient built", diagonal_relation_dimension=d_source_size,
          diagonal_cover_dimension=d_target_size, diagonal_quotient_dimension=243,
          diagonal_blocks=diagonal_blocks)
    arrow_data=[]
    target_size=0
    for arrow in aq.quiver.arrow_objects:
        i,j=int(arrow.source.name),int(arrow.target.name)
        quotient=corner_data[i,j][3]
        arrow_data.append((arrow.name,i,j,quotient,
                           tensor(str(i),arrow.name),tensor(arrow.name,str(j))))
        target_size += quotient.range.dimension
    rows=[]
    for block in diagonal_blocks:
        i=block["vertex"]
        at=block["ae_vertex"]-1
        for position in range(block["cover_dimension"]):
            coordinates=[[zero]*n for n in cover.dimension_vector]
            coordinates[at][position]=one
            x=cover.element(coordinates)
            row=[]
            for name,left,right,quotient,right_action,left_action in arrow_data:
                if i not in [left,right]:
                    row += [zero]*quotient.range.dimension
                    continue
                y=cover.zero_element()
                if i==left:y=y+x.act_by_quotient_element(right_action)
                if i==right:y=y-x.act_by_quotient_element(left_action)
                ycoords=y.external_representation[vertex(left,right)-1]
                yvector=quotient.source.element([ycoords])
                row += quotient.image(yvector).external_representation[0]
            assert len(row)==target_size
            rows.append(row)
        stage("presented centrality source block assembled", vertex=i,
              rows=len(rows), target_dimension=target_size)
    delta=cover_diagonal.homomorphism_to(vector_space(target_size),[rows])
    assert diag_map.compose(delta).is_zero
    stage("QPA presented centrality map built", centrality_cover_source_dimension=d_target_size,
          centrality_target_dimension=target_size)
    cycles=delta.kernel_inclusion()
    image=cycles.compose(diag_quotient).image_inclusion()
    central_dimension=image.source.dimension
    assert central_dimension == cycles.source.dimension - (d_target_size-243)
    quotient_basis=image.vertex_matrices[0] if central_dimension else []
    cover_basis=[]
    for row in quotient_basis:
        x=diag_quotient.range.element([row])
        y=diag_quotient.preimage_representative(x)
        assert y is not None and delta.image(y).is_zero
        cover_basis.append(y.external_representation[0])
    stage("centrality space computed", status="complete",
          cycle_dimension=cycles.source.dimension,
          diagonal_relation_rank=d_target_size-243,
          central_dimension=central_dimension,
          central_basis_cover_diagonal=[[scalar_string(x) for x in row] for row in cover_basis],
          central_basis_quotient_diagonal=[[scalar_string(x) for x in row] for row in quotient_basis])


if __name__ == "__main__":
    main()
