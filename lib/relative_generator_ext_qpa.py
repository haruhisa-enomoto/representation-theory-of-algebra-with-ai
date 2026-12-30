"""Ext into an endomorphism algebra using QPA approximations over its root.

For a finite-dimensional right R-generator M and A=End_R(M) with ordinary
composition, this computes Ext_A^i(Hom_R(M,X), A). The caller supplies the
summands of M. Algebra/module operations, including the final linear-map
cokernel, are delegated to QPA.
"""

from __future__ import annotations

from dataclasses import dataclass
from collections.abc import Sequence

import qpa


@dataclass(frozen=True)
class RelativeExtStep:
    approximation: qpa.ModuleHomomorphism
    kernel_inclusion: qpa.ModuleHomomorphism
    ext1_by_summand: tuple[int, ...]

    @property
    def dimension(self) -> int:
        return sum(self.ext1_by_summand)


class RelativeGeneratorExt:
    """Relative resolution calculator; the supplied sum must be a generator.

    Surjectivity is checked at every approximation. The generator hypothesis
    itself is the caller's mathematical responsibility. For the dual of
    Hom_R(M,X), use the generator D M over Rop and the module D X; this
    requires M to be a cogenerator as well.
    """

    def __init__(self, summands: Sequence[qpa.MatrixModule]):
        self.summands = tuple(summands)
        if not self.summands or any(x.is_zero for x in self.summands):
            raise ValueError("Supply nonzero summands of a generator")
        # Acting-algebra compatibility is checked by the QPA operations;
        # their Python algebra wrappers do not implement structural equality.
        self._vectors = qpa.PathAlgebra(
            self.summands[0].field, qpa.Quiver(["v"], [])
        )

    def _restriction_cokernel(
        self, inclusion: qpa.ModuleHomomorphism, target: qpa.MatrixModule
    ) -> int:
        source_hom = inclusion.range.hom_basis_with_coefficients_to(target)
        target_hom = inclusion.source.hom_basis_with_coefficients_to(target)
        if target_hom.dimension == 0:
            return 0
        if source_hom.dimension == 0:
            return target_hom.dimension
        rows = [
            target_hom.coefficients(inclusion.compose(g))
            for g in source_hom.basis
        ]
        source = self._vectors.module_from_integer_matrices(
            [source_hom.dimension], []
        )
        dest = self._vectors.module_from_integer_matrices(
            [target_hom.dimension], []
        )
        return source.homomorphism_to(dest, [rows]).cokernel().dimension

    def step(self, module: qpa.MatrixModule) -> RelativeExtStep:
        approximation = qpa.MatrixModule.right_approximation_by_add_list(
            list(self.summands), module
        ).right_minimal_version()[0]
        if not approximation.is_surjective:
            raise ValueError("The add M-approximation is not surjective")
        inclusion = approximation.kernel_inclusion()
        dimensions = tuple(
            self._restriction_cokernel(inclusion, target)
            for target in self.summands
        )
        return RelativeExtStep(approximation, inclusion, dimensions)

    def dimensions(self, module: qpa.MatrixModule, degree: int) -> tuple[int, ...]:
        """Return dimensions in positive degrees 1,...,degree."""
        if degree < 0:
            raise ValueError("The requested degree must be nonnegative")
        dimensions = []
        for _ in range(degree):
            if module.is_zero:
                dimensions.extend([0] * (degree - len(dimensions)))
                break
            step = self.step(module)
            dimensions.append(step.dimension)
            module = step.kernel_inclusion.source
        return tuple(dimensions)
