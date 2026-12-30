"""Endomorphisms and shifted Hom for two-term complexes, using QPA.

The differential U -> V is encoded as a right module over A tensor k(0 -> 1).
QPA computes its chain endomorphism ring. The null-homotopic maps are the
pairs (d h, h d), for h: V -> U, and QPA forms their ideal quotient.

Multiplication retains QPA's row-action convention: apply the left map
first. Take the opposite when using the usual composition convention.
No assertion that the input complex is tilting is made by this module.
"""

from __future__ import annotations

from dataclasses import dataclass

import qpa

from lib.module_linear_algebra_qpa import module_span_basis, module_span_rank


@dataclass(frozen=True)
class ShiftedHomPresentation:
    """A cokernel presentation: boundary rows in the indicated Hom basis.

    The rows span the null homotopies in Hom(C^-1,D^0). No integral
    lattice or base-change assertion is implicit in this field computation.
    """

    basis: list[qpa.ModuleHomomorphism]
    boundary_rows: list[list[qpa.Scalar]]


def two_term_shifted_hom_presentation(
    source_differential: qpa.ModuleHomomorphism,
    target_differential: qpa.ModuleHomomorphism,
    *,
    hom_basis: list[qpa.ModuleHomomorphism] | None = None,
    lower_basis: list[qpa.ModuleHomomorphism] | None = None,
    upper_basis: list[qpa.ModuleHomomorphism] | None = None,
) -> ShiftedHomPresentation:
    """Compute the null-homotopy matrix through QPA, optionally in chosen bases.

    The optional parameter bases must be genuine bases of
    Hom(C^-1,D^-1) and Hom(C^0,D^0); their completeness is the caller's
    responsibility. The target Hom basis is checked. Integral applications
    must separately establish that all three bases are universal Z-bases.
    """
    source, target = source_differential, target_differential
    hom = source.source.hom_basis_with_coefficients_to(target.range)
    if hom is None:
        raise ValueError("The differentials have incompatible acting algebras")
    chosen = hom.basis if hom_basis is None else list(hom_basis)
    if len(chosen) != hom.dimension:
        raise ValueError("The target Hom basis has the wrong size")
    if not hom.dimension:
        return ShiftedHomPresentation([], [])
    change_basis = None
    space = None
    if hom_basis is not None:
        scalar_algebra = qpa.PathAlgebra(source.source.field, qpa.Quiver(["scalar"], []))
        space = scalar_algebra.module_from_integer_matrices([hom.dimension], [])
        vectors = []
        for h in chosen:
            coordinates = hom.coefficients(h)
            if coordinates is None:
                raise ValueError("A target Hom basis map has the wrong source or range")
            vectors.append(space.element([coordinates]))
        if module_span_rank(space, vectors) != hom.dimension:
            raise ValueError("The target Hom basis is linearly dependent")
        change_basis = space.element_space(vectors).basis_from_vectors(vectors)
        if change_basis is None:
            raise ValueError("QPA did not construct the target Hom coordinate basis")
    lower = source.source.hom_basis_to(target.source) if lower_basis is None else lower_basis
    upper = source.range.hom_basis_to(target.range) if upper_basis is None else upper_basis
    if lower is None or upper is None:
        raise ValueError("QPA did not return the homotopy parameter spaces")
    compositions = [u.compose(target) for u in lower]
    compositions.extend(source.compose(v) for v in upper)
    rows = []
    for composition in compositions:
        coordinates = hom.coefficients(composition)
        if coordinates is None:
            raise ValueError("A null homotopy is missing from the Hom space")
        if change_basis is not None:
            coordinates = change_basis.coefficients(space.element([coordinates]))
            if coordinates is None:
                raise ValueError("A null homotopy has no coordinates in the chosen basis")
        rows.append(coordinates)
    return ShiftedHomPresentation(chosen, rows)


def two_term_shifted_hom_dimension(
    source_differential: qpa.ModuleHomomorphism,
    target_differential: qpa.ModuleHomomorphism,
) -> int:
    """Return dim Hom_K(C,D[1]) in degrees -1,0, using QPA linear spans.

    Terms need not be projective. For projective terms this is the
    two-term presilting obstruction.
    """
    result = two_term_shifted_hom_presentation(source_differential, target_differential)
    if not result.basis:
        return 0
    scalar_algebra = qpa.PathAlgebra(source_differential.source.field, qpa.Quiver(["scalar"], []))
    space = scalar_algebra.module_from_integer_matrices([len(result.basis)], [])
    vectors = [space.element([row]) for row in result.boundary_rows]
    return len(result.basis) - module_span_rank(space, vectors)


def two_term_shifted_hom_representatives(
    source_differential: qpa.ModuleHomomorphism,
    target_differential: qpa.ModuleHomomorphism,
    *,
    hom_basis: list[qpa.ModuleHomomorphism] | None = None,
) -> list[qpa.ModuleHomomorphism]:
    """Choose representatives of a shifted Hom basis by QPA span membership.

    When a target Hom basis is supplied, representatives are selected from
    it in order. The result is a basis over the current coefficient field,
    not a certificate of integral primitivity.
    """
    result = two_term_shifted_hom_presentation(
        source_differential, target_differential, hom_basis=hom_basis
    )
    if not result.basis:
        return []
    scalar_algebra = qpa.PathAlgebra(source_differential.source.field, qpa.Quiver(["scalar"], []))
    space = scalar_algebra.module_from_integer_matrices([len(result.basis)], [])
    span_basis = module_span_basis(space, [space.element([row]) for row in result.boundary_rows])
    span = space.element_space(span_basis)
    representatives = []
    for h, vector in zip(result.basis, space.basis_elements()):
        if not span.contains(vector):
            representatives.append(h)
            span_basis.append(vector)
            span = space.element_space(span_basis)
    return representatives


def two_term_extension_differential(
    source_differential: qpa.ModuleHomomorphism,
    target_differential: qpa.ModuleHomomorphism,
    representative: qpa.ModuleHomomorphism,
) -> qpa.ModuleHomomorphism:
    """Form 0 -> D -> E -> C -> 0 from f:C^-1 -> D^0.

    E has differential [[d_C,0],[f,d_D]] with range rows and source
    columns. No presilting property of E is asserted by this constructor.
    """
    source, target = source_differential, target_differential
    hom = source.source.hom_basis_with_coefficients_to(target.range)
    if hom is None or hom.coefficients(representative) is None:
        raise ValueError("The extension representative has incompatible source or range")
    minus = qpa.MatrixModule.direct_sum([source.source, target.source])
    plus = qpa.MatrixModule.direct_sum([source.range, target.range])
    projections = minus.direct_sum_projections()
    inclusions = plus.direct_sum_inclusions()
    return (projections[0].compose(source).compose(inclusions[0])
            + projections[1].compose(target).compose(inclusions[1])
            + projections[0].compose(representative).compose(inclusions[1]))


@dataclass(frozen=True)
class HomotopyEndomorphisms:
    chain_module: qpa.MatrixModule
    chain_endomorphisms: qpa.ModuleEndomorphismAlgebra
    quotient: qpa.StructureConstantsQuotient

    @property
    def algebra(self) -> qpa.StructureConstantsAlgebra:
        """The endomorphism ring modulo homotopy, with row-order multiplication."""
        return self.quotient.algebra


def two_term_homotopy_endomorphisms(
    differential: qpa.ModuleHomomorphism,
) -> HomotopyEndomorphisms:
    """Compute End_K([U -> V]) through QPA's module and ideal operations.

    U and V need not be projective. For complexes of projectives this is
    also the derived-category endomorphism ring. The returned quotient map
    retains the chain-endomorphism basis and the null-homotopy ideal.
    """
    lower, upper = differential.source, differential.range
    host = lower.right_acting_algebra
    vertices = host.quiver.vertices
    line = qpa.PathAlgebra(
        lower.field,
        qpa.Quiver(["lo", "hi"], [("lo", "hi", "diff")]),
    )
    tensor = host.tensor_product(qpa.QuiverAlgebra.from_path_algebra(line))
    expected_vertices = [v + "_" + degree for v in vertices for degree in ("lo", "hi")]
    if tensor.algebra.quiver.vertices != expected_vertices:
        raise ValueError(
            "QPA's product-quiver vertex order does not match the assembly"
        )
    dimensions = [
        d for pair in zip(lower.dimension_vector, upper.dimension_vector) for d in pair
    ]
    dimension_at = dict(zip(expected_vertices, dimensions))
    actions = {}
    for j, (_, _, name) in enumerate(host.quiver.arrows):
        actions[name + "_lo"] = lower.arrow_matrices[j]
        actions[name + "_hi"] = upper.arrow_matrices[j]
    for j, vertex in enumerate(vertices):
        actions[vertex + "_diff"] = differential.vertex_matrices[j]
    named_actions = [
        (name, actions[name])
        for source, target, name in tensor.algebra.quiver.arrows
        if dimension_at[source] and dimension_at[target]
    ]
    module = tensor.algebra.right_module_over_path_algebra_with_dimensions(
        dimensions, named_actions
    )
    if module is None:
        raise ValueError("QPA rejected the two-term complex as a tensor-algebra module")
    endomorphisms = module.endomorphism_algebra()
    homotopies = upper.hom_basis_to(lower)
    if homotopies is None:
        raise ValueError("QPA did not return the homotopy parameter space")
    ideal = []
    for homotopy in homotopies:
        low_maps = differential.compose(homotopy).vertex_matrices
        high_maps = homotopy.compose(differential).vertex_matrices
        matrices = [matrix for pair in zip(low_maps, high_maps) for matrix in pair]
        chain_map = module.homomorphism_to(module, matrices)
        coordinates = endomorphisms.coefficients(chain_map.endomorphism_matrix())
        if coordinates is None:
            raise ValueError(
                "A null homotopy is missing from the chain endomorphism ring"
            )
        ideal.append(coordinates)
    # The null-homotopy parameterization can have a kernel. Reduce its
    # image with QPA's exact span membership tests before taking a quotient.
    if ideal:
        scalar_algebra = qpa.PathAlgebra(lower.field, qpa.Quiver(["scalar"], []))
        vector_space = scalar_algebra.module_from_integer_matrices(
            [endomorphisms.dimension], []
        )
        generators = [vector_space.element([row]) for row in ideal]
        basis = module_span_basis(vector_space, generators)
        ideal = [element.external_representation[0] for element in basis]
    quotient = endomorphisms.structure_constants_algebra().quotient_by_ideal_basis(
        ideal
    )
    return HomotopyEndomorphisms(module, endomorphisms, quotient)


def projective_left_mutation_map(
    algebra: qpa.QuotientAlgebra | qpa.PathAlgebra, vertex_index: int
) -> qpa.ModuleHomomorphism:
    """Minimal left add(other projectives)-approximation at a loop-free vertex.

    ``vertex_index`` is a zero-based position in the quiver's vertex order.
    Each incoming arrow j -> i represents a map P_i -> P_j. QPA's
    projective-map matrix has one row per range summand and one column per
    source summand. This is the standard arrow approximation from Ladkani,
    arXiv:1001.4765v1, lines 294--309; no generic minimalization is needed.
    """
    vertices = algebra.quiver.vertices
    if not 0 <= vertex_index < len(vertices):
        raise IndexError("The projective vertex index is outside the quiver")
    vertex = vertices[vertex_index]
    incoming = [
        (source, name)
        for source, target, name in algebra.quiver.arrows
        if target == vertex
    ]
    if any(source == vertex for source, _ in incoming):
        raise ValueError("The vertex mutation criterion requires a loop-free vertex")
    if not incoming:
        projective = algebra.indecomposable_projectives()[vertex_index]
        return projective.zero_map_to(algebra.zero_module())
    return algebra.homomorphism_of_projectives_from_matrix(
        [[algebra.generator(name)] for _, name in incoming],
        [vertex_index + 1],
        [vertices.index(source) + 1 for source, _ in incoming],
    )
