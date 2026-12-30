"""Natural right modules over QPA endomorphism algebras, up to Morita equivalence.

QPA uses row matrices. Its endomorphism multiplication is opposite usual
composition, so evaluation defines the natural RIGHT module. All module,
algebra, decomposition, and homological operations below belong to QPA.
"""

import qpa


def natural_endomorphism_blocks(module: qpa.MatrixModule) -> list[qpa.MatrixModule]:
    """Return the natural modules over basic representatives of the End blocks.

Removing repeated summands of a block of ``module`` applies the associated
Morita equivalence to its natural module. Dimensions can change; projective
dimension and self-Ext do not. The zero module gives an empty list.
"""
    if not module.dimension:
        return []
    end = module.endomorphism_algebra()
    answer = []
    for block in end.structure_constants_algebra().blocks():
        unit = block.algebra.find_multiplicative_identity()
        if unit is None:
            raise ValueError("An endomorphism block has no multiplicative identity")
        coefficients = block.lift_coordinates(unit.coordinates)
        projector = module.endomorphism_from_matrix(end.matrix_from_coefficients(coefficients))
        if projector.compose(projector) != projector:
            raise ValueError("The block identity did not induce an idempotent")
        part = projector.image_module().basic_version()
        part_end = part.endomorphism_algebra()
        conversion = part_end.structure_constants_algebra().as_quiver_algebra()
        algebra = conversion.algebra
        n = len(algebra.quiver.vertices)
        matrices = [part_end.matrix_from_coefficients(c) for c in conversion.generator_images]
        natural = qpa.BasedRightAlgebraModule.from_actions(
            algebra, part.dimension, matrices[:n], matrices[n:]
        ).to_path_algebra_matrix_module()
        if natural.dimension != part.dimension:
            raise ValueError("Natural-action conversion changed vector-space dimension")
        answer.append(natural)
    return answer


def self_ext_diagnostic(module: qpa.MatrixModule, bound: int = 2) -> dict:
    """Compute exact self-Ext through ``bound`` and pd if found by that bound.

``pd: None`` means only that projective dimension exceeds the bound; it
does not certify infinite projective dimension.
"""
    if bound < 0:
        raise ValueError("The homological bound must be nonnegative")
    syzygies = [module]
    rows = []
    for degree in range(1, bound + 1):
        current = syzygies[-1]
        cover = current.projective_cover()
        syzygy = cover.kernel()
        counts = [
            len(syzygy.hom_basis_to(module)),
            len(cover.source.hom_basis_to(module)),
            len(current.hom_basis_to(module)),
        ]
        rows.append({"degree": degree, "dimension": counts[0] - counts[1] + counts[2], "hom_counts": counts})
        syzygies.append(syzygy)
    return {
        "pd": next((i for i, syzygy in enumerate(syzygies) if syzygy.is_projective), None),
        "bound": bound,
        "syzygies": [syzygy.dimension_vector for syzygy in syzygies],
        "self_ext": rows,
    }
