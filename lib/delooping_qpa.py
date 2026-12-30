"""Finite stable-syzygy approximations, composed entirely from QPA operations."""

import qpa


def stable_syzygy_candidate(module, depth):
    """Return Omega^d Tr Omega^d Tr(module), for positive depth d."""
    if depth < 1:
        raise ValueError("Syzygy depth must be positive")
    return module.transpose().nth_syzygy(depth).transpose().nth_syzygy(depth)


def stable_second_syzygy_candidate(module):
    """Return Omega^2 Tr Omega^2 Tr(module), a universal stable candidate."""
    return stable_syzygy_candidate(module, 2)


def factor_through_inclusion(route, inclusion):
    """Factor a map with image in a specified submodule, using QPA preimages."""
    images = [inclusion.preimage_representative(route.image(b))
              for b in route.source.basis_elements()]
    if any(v is None for v in images):
        raise ValueError("Map does not land in the specified submodule")
    return route.source.homomorphism_from_images(inclusion.source, images)


def map_to_direct_sum(maps):
    """Assemble maps with common source into their target direct sum."""
    if not maps:
        raise ValueError("At least one map is required")
    target = qpa.MatrixModule.direct_sum([f.range for f in maps])
    inclusions = target.direct_sum_inclusions()
    answer = maps[0].compose(inclusions[0])
    for f, inclusion in zip(maps[1:], inclusions[1:]):
        answer = answer + f.compose(inclusion)
    return answer


def projective_preapproximation(module, projectives):
    """A left projective approximation with a flat projective-sum target.

    Treating each indecomposable separately avoids constructing the
    endomorphism algebra of a large redundant approximation target.
    """
    maps = []
    for projective in projectives:
        approximation = module.left_approximation_by_add(projective)
        if approximation.range.is_zero:
            continue
        maps.extend(approximation.compose(projection)
                    for projection in approximation.range.direct_sum_projections())
    if not maps:
        zero = projectives[0].zero_map_to(projectives[0]).image_module()
        return module.zero_map_to(zero)
    return map_to_direct_sum(maps)


def _unit_from_projective_preapproximation(approximation):
    quotient = approximation.cokernel_projection()
    cover = quotient.range.projective_cover()
    lifting = cover.lift_from_projective(quotient)
    if lifting is None:
        raise ValueError("QPA did not construct the projective comparison lift")
    unit = factor_through_inclusion(
        approximation.compose(lifting), cover.kernel_inclusion()
    )
    return unit, quotient.range


def _syzygy_of_map(morphism):
    source_cover = morphism.source.projective_cover()
    target_cover = morphism.range.projective_cover()
    lifting = target_cover.lift_from_projective(source_cover.compose(morphism))
    if lifting is None:
        raise ValueError("QPA did not lift a map between projective covers")
    induced = source_cover.morphism_on_kernel(target_cover, lifting, morphism)
    if induced is None:
        raise ValueError("Projective comparison square did not commute")
    return induced


def _dual_projective_map_by_columns(morphism, algebra, projectives):
    """Dualize a projective matrix using small QPA matrix-constructor calls.

    Column assembly avoids the constructor's large list of full-size zero
    maps. Separating coefficients also avoids QPA's documented nonunit-tip
    limitation. All projective maps and their compositions remain QPA calls.
    """
    def vertices(module):
        if module.is_zero:
            return []
        return [inclusion.source.top().dimension_vector.index(1)+1
                for inclusion in module.direct_sum_inclusions()]

    source_vertices = vertices(morphism.range)
    target_vertices = vertices(morphism.source)
    source = (qpa.MatrixModule.direct_sum([projectives[v-1] for v in source_vertices])
              if source_vertices else algebra.zero_module())
    target = (qpa.MatrixModule.direct_sum([projectives[v-1] for v in target_vertices])
              if target_vertices else algebra.zero_module())
    answer = source.zero_map_to(target)
    if not source_vertices or not target_vertices:
        return answer
    matrix = morphism.projective_matrix()
    transposed = [[entry.opposite() for entry in column] for column in zip(*matrix)]
    if isinstance(algebra, qpa.QuotientAlgebra):
        transposed = [[algebra.element(entry) for entry in row] for row in transposed]
    projections = source.direct_sum_projections()
    inclusions = target.direct_sum_inclusions()
    one = source.field.element(1)
    for column, vertex in enumerate(source_vertices):
        coefficients = []
        for row in transposed:
            for _, coefficient in row[column].external_representation:
                if coefficient not in coefficients:
                    coefficients.append(coefficient)
        for coefficient in coefficients:
            rows, entries = [], []
            for row, values in enumerate(transposed):
                entry = algebra.element_from_external_representation([
                    (path, one) for path, value in values[column].external_representation
                    if value == coefficient
                ])
                if not entry.is_zero:
                    rows.append(row)
                    entries.append([entry])
            part = algebra.homomorphism_of_projectives_from_matrix(
                entries, [vertex], [target_vertices[row] for row in rows]
            ).scale(coefficient)
            components = part.range.direct_sum_projections()
            embedded = part.compose(components[0]).compose(inclusions[rows[0]])
            for index in range(1, len(rows)):
                embedded = embedded + part.compose(components[index]).compose(
                    inclusions[rows[index]]
                )
            embedded = projections[column].range.homomorphism_to(
                target, embedded.vertex_matrices
            )
            answer = answer + projections[column].compose(embedded)
    return answer


def transpose_syzygy_unit(module, depth, projectives, *, progress=None):
    """Construct a stable left syzygy approximation from one transpose resolution.

    The target is Omega^depth Tr Omega^depth Tr(module). A projective
    preapproximation must still be added to capture ordinary projective errors.
    An optional progress callback receives (stage, index, map).
    """
    if depth < 1:
        raise ValueError("Syzygy depth must be positive")
    wrapper = module.right_acting_algebra
    algebra = wrapper.quotient_algebra if wrapper.is_quotient else wrapper.path_algebra
    transpose = module.transpose()
    if transpose.is_zero:
        return module.zero_map_to(algebra.zero_module())
    cover = transpose.projective_cover()
    duals = []
    for _ in range(depth+1):
        inclusion = cover.kernel_inclusion()
        cover = inclusion.source.projective_cover()
        dual = _dual_projective_map_by_columns(
            cover.compose(inclusion), algebra, projectives
        )
        if duals:
            if duals[-1].range.arrow_matrices != dual.source.arrow_matrices:
                raise ValueError("Dual projective bases do not match")
            dual = duals[-1].range.homomorphism_to(dual.range, dual.vertex_matrices)
            if not duals[-1].compose(dual).is_zero:
                raise ValueError("Dual projective differentials do not form a complex")
        duals.append(dual)
        if progress is not None:
            progress("dual", len(duals), dual)
    # The image of the last differential already is a first syzygy of
    # its cokernel. Re-covering that cokernel would discard this presentation
    # and can create a much larger intermediate calculation.
    route = duals[-1].image_projection()
    if progress is not None:
        progress("comparison", 1, route)
    for index, differential in enumerate(reversed(duals[1:-1]), start=2):
        target_cover = route.range.projective_cover()
        lifting = target_cover.lift_from_projective(route)
        if lifting is None:
            raise ValueError("QPA did not construct the transpose comparison lift")
        route = factor_through_inclusion(
            differential.compose(lifting), target_cover.kernel_inclusion()
        )
        if progress is not None:
            progress("comparison", index, route)
    quotient = duals[0].cokernel_projection()
    double_transpose = quotient.range
    images = [route.image(quotient.preimage_representative(basis_element))
              for basis_element in double_transpose.basis_elements()]
    induced = double_transpose.homomorphism_from_images(route.range, images)
    # Tr Tr removes the projective summands. Recover precisely those summands
    # from the top multiplicities, then project onto the double transpose.
    excess = [a-b for a, b in zip(module.top().dimension_vector,
                                 double_transpose.top().dimension_vector)]
    if any(count < 0 for count in excess):
        raise ValueError("Double transpose has incompatible top multiplicities")
    summands = [double_transpose]
    summands.extend(projective for projective, count in zip(projectives, excess)
                    for _ in range(count))
    if len(summands) == 1:
        isomorphism = module.isomorphism_to(double_transpose)
        projection = double_transpose.identity()
    else:
        enlarged = qpa.MatrixModule.direct_sum(summands)
        isomorphism = module.isomorphism_to(enlarged)
        projection = enlarged.direct_sum_projections()[0]
    if isomorphism is None:
        raise ValueError("Could not identify the module with its stabilized double transpose")
    return isomorphism.compose(projection).compose(induced)


def remove_projective_cokernel_summands(morphism, projectives, *, progress=None):
    """Remove split target summands on which a map is zero.

    Only projective summands are sought here. Exact QPA epimorphism tests
    identify them; this routine makes no completeness claim for other
    redundant summands.
    """
    quotient = morphism.cokernel_projection()
    removed = 0
    for projective in projectives:
        # For an indecomposable projective, a nonsurjective map lands in
        # its radical. The surviving maps therefore span precisely the
        # possible top maps onto this projective type.
        maps = [mapping for mapping in quotient.range.hom_basis_to(projective)
                if mapping.is_surjective]
        if not maps:
            continue
        joint = map_to_direct_sum(maps)
        top_projection = joint.range.top_projection()
        top_image = joint.compose(top_projection).image_inclusion()
        retraction = top_image.right_inverse()
        if retraction is None:
            raise ValueError("QPA did not split an inclusion of semisimple modules")
        cover = top_image.source.projective_cover()
        lifting = cover.lift_from_projective(top_projection.compose(retraction))
        if lifting is None:
            raise ValueError("QPA did not lift the projective top projection")
        split_quotient = joint.compose(lifting)
        if not split_quotient.is_surjective:
            raise ValueError("The joint top image did not give a projective quotient")
        retained_cokernel = split_quotient.kernel_inclusion()
        retained_target = quotient.compose(split_quotient).kernel_inclusion()
        morphism = factor_through_inclusion(morphism, retained_target)
        quotient = factor_through_inclusion(
            retained_target.compose(quotient), retained_cokernel
        )
        removed += sum(top_image.source.dimension_vector)
        if progress is not None:
            progress(removed, morphism)
    return morphism


def left_syzygy_approximation(module, depth, projectives, *, construction="iterated"):
    """Construct a left approximation by stable depth-th syzygy summands.

    The unit is built from projective preapproximations and comparison
    lifts. A projective preapproximation is added to capture maps that
    factor through projectives. For torsionless inputs the result is monic.
    """
    if depth < 1:
        raise ValueError("Syzygy depth must be positive")
    first = projective_preapproximation(module, projectives)
    if construction == "transpose":
        unit = transpose_syzygy_unit(module, depth, projectives)
        approximation = map_to_direct_sum([unit, first])
        approximation = remove_projective_cokernel_summands(approximation, projectives)
        return approximation.left_minimal_version()[0]
    if construction != "iterated":
        raise ValueError("Unknown syzygy approximation construction")
    unit, sigma = _unit_from_projective_preapproximation(first)
    for index in range(1, depth):
        next_approximation = projective_preapproximation(sigma, projectives)
        next_unit, sigma = _unit_from_projective_preapproximation(next_approximation)
        for _ in range(index):
            next_unit = _syzygy_of_map(next_unit)
        unit = unit.compose(next_unit)
    approximation = map_to_direct_sum([unit, first])
    approximation = remove_projective_cokernel_summands(approximation, projectives)
    return approximation.left_minimal_version()[0]


def left_second_syzygy_approximation(module, projectives):
    """Construct a left approximation by stable second-syzygy summands."""
    return left_syzygy_approximation(module, 2, projectives)


def check_left_syzygy_factorizations(approximation, depth, projectives):
    """Check the universal factorization property by a second construction.

    The caller separately checks that the target is in Z_depth. Here the
    canonical candidate uses transposes, independently of the projective
    preapproximation construction. Each basis map into that candidate
    or an indecomposable projective must extend across the given monic
    approximation. A split pushout tests each extension exactly.
    """
    if not approximation.is_injective:
        raise ValueError("The finite factorization verifier requires a monomorphism")
    candidate = stable_syzygy_candidate(approximation.source, depth)
    counts = []
    for generator in [candidate, *projectives]:
        basis = approximation.source.hom_basis_to(generator)
        for morphism in basis:
            pushout = approximation.push_out_with(morphism)
            if pushout is None or not pushout[0].is_split_monomorphism:
                raise AssertionError("A basis map does not factor through the approximation")
        counts.append(len(basis))
    return {
        "candidate_dimension_vector": candidate.dimension_vector,
        "hom_basis_counts": counts,
        "all_basis_maps_factor": True,
    }


def check_left_second_syzygy_factorizations(approximation, projectives):
    """Check factorization through a left second-syzygy approximation."""
    return check_left_syzygy_factorizations(approximation, 2, projectives)


def _linear_combination(maps, coefficients):
    answer=maps[0].source.zero_map_to(maps[0].range)
    for mapping,c in zip(maps,coefficients):
        if c!=maps[0].source.field.element(0):
            answer=answer+mapping.scale(c)
    return answer

def remove_cokernel_summands_of_type(f, N):
    """Remove split copies of N disjoint from f; return (retained map, count).

    Require End(N)/rad End(N) = k and a top vertex whose dimension is
    invertible in k. Pair Hom(N,D) with Hom(coker(f),N) using normalized
    trace on that top. Every returned removal is checked by an invertible
    composite and by annihilation of f. No global minimality is claimed.
    """
    top=N.top_projection()
    E=N.endomorphism_algebra()
    if E.dimension-len(E.radical_basis_matrices) != 1:
        raise ValueError("The type must have split local endomorphism algebra")
    field=N.field
    vertex=next((v for v,d in enumerate(top.range.dimension_vector) if d and not field.element(d).is_zero), None)
    if vertex is None:
        raise ValueError("A top vertex must have dimension invertible in the field")
    generators=[top.preimage_representative(b) for b in top.range.basis_elements() if any(not c.is_zero for c in b.external_representation[vertex])]
    d=len(generators)
    quotient=f.cokernel_projection()
    gs=N.hom_basis_to(f.range)
    hs=[quotient.compose(h) for h in quotient.range.hom_basis_to(N)]
    if not gs or not hs:
        return f,0
    top_hs=[h.compose(top).vertex_matrices[vertex] for h in hs]
    k=qpa.PathAlgebra(field,qpa.Quiver(['k'],[])).quotient([])
    left=k.module_from_integer_matrices([len(gs)],[])
    middle=k.module_from_integer_matrices([f.range.dimension_vector[vertex]],[])
    right=k.module_from_integer_matrices([len(hs)],[])
    pairing=left.zero_map_to(right)
    for index,generator in enumerate(generators):
        rows=[g.image(generator).external_representation[vertex] for g in gs]
        cols=[[mat[i][index] for mat in top_hs] for i in range(f.range.dimension_vector[vertex])]
        pairing=pairing+left.homomorphism_to(middle,[rows]).compose(middle.homomorphism_to(right,[cols]))
    pairing=pairing.scale(field.element(1,d))
    projection=pairing.image_projection()
    inclusion=pairing.image_inclusion()
    rank=projection.range.dimension
    if not rank:
        return f,0
    lift=projection.lift_from_projective(projection.range.projective_cover())
    dual=inclusion.dual()
    dual_lift=dual.lift_from_projective(dual.range.projective_cover())
    assert lift is not None and dual_lift is not None
    L=lift.vertex_matrices[0]
    T=dual_lift.dual().vertex_matrices[0]
    new_gs=[_linear_combination(gs,row) for row in L]
    new_hs=[_linear_combination(hs,[row[i] for row in T]) for i in range(rank)]
    copies=qpa.MatrixModule.direct_sum([N]*rank)
    g_matrices=[]
    h_matrices=[]
    for v,dim in enumerate(f.range.dimension_vector):
        if not dim or not copies.dimension_vector[v]:
            g_matrices.append([[field.element(0)]*max(1,dim) for _ in range(max(1,copies.dimension_vector[v]))])
            h_matrices.append([[field.element(0)]*max(1,copies.dimension_vector[v]) for _ in range(max(1,dim))])
            continue
        g_matrices.append([row for g in new_gs for row in g.vertex_matrices[v]])
        h_matrices.append([[c for h in new_hs for c in h.vertex_matrices[v][i]] for i in range(dim)])
    g=copies.homomorphism_to(f.range,g_matrices)
    h=f.range.homomorphism_to(copies,h_matrices)
    assert g.compose(h).is_isomorphism
    assert f.compose(h).is_zero
    retained=h.kernel_inclusion()
    reduced=factor_through_inclusion(f,retained)
    return reduced,rank
