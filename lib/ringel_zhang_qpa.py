"""Reusable QPA model of the Ringel--Zhang semi-Gorenstein example.

Ringel and Zhang use finitely generated left modules over ``Lambda(q)``.
QPA's matrix-module API uses right modules, so this module encodes their left
modules as right modules over ``Lambda(q)^op``.  The reversal of every
quadratic relation is therefore deliberate and mathematically load-bearing.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

import qpa


RationalInput = int | Fraction


def _fraction(value: RationalInput) -> Fraction:
    return value if isinstance(value, Fraction) else Fraction(value)


def _scalar(field: qpa.Field, value: Fraction) -> qpa.Scalar:
    return field.element(value.numerator, value.denominator)


@dataclass(frozen=True)
class RingelZhangTemplate:
    """The rational ``Lambda(q)^op`` presentation and its standard modules."""

    q: Fraction
    algebra: qpa.QuotientAlgebra
    qpa_algebra: qpa.QuiverAlgebra

    def module(self, alpha: RationalInput) -> qpa.MatrixModule:
        """Return the paper's left ``M(alpha)`` as a right ``Lambda(q)^op`` module."""

        alpha_value = _fraction(alpha)
        field = self.algebra.field
        zero = field.element(0)
        one = field.element(1)
        alpha_scalar = _scalar(field, alpha_value)
        module = self.qpa_algebra.right_module_over_path_algebra_with_dimensions(
            [3],
            [
                (
                    "x",
                    [
                        [zero, alpha_scalar, zero],
                        [zero, zero, zero],
                        [zero, zero, zero],
                    ],
                ),
                (
                    "y",
                    [
                        [zero, one, zero],
                        [zero, zero, zero],
                        [zero, zero, zero],
                    ],
                ),
                (
                    "z",
                    [
                        [zero, zero, one],
                        [zero, zero, zero],
                        [zero, zero, zero],
                    ],
                ),
            ],
        )
        if module is None:
            raise RuntimeError(
                f"QPA rejected the checked M(alpha) matrices for alpha={alpha_value}"
            )
        return module

    def regular_module(self) -> qpa.MatrixModule:
        """Return the right regular module over the encoded local algebra."""

        projectives = self.algebra.indecomposable_projectives()
        if len(projectives) != 1:
            raise RuntimeError(
                f"expected one indecomposable projective, found {len(projectives)}"
            )
        return projectives[0]


def build_ringel_zhang_template(q: RationalInput) -> RingelZhangTemplate:
    """Construct ``Lambda(q)^op`` over the rationals through QPA.

    The paper presents

    ``Lambda(q)=k<x,y,z>/(x^2,y^2,z^2,yz,xy+q*yx,zx-xz,zy-xz)``.

    QPA multiplies paths in traversal order and represents right modules by
    row action.  Reversing each relation gives the right-module presentation
    of ``Lambda(q)^op`` used here.
    """

    q_value = _fraction(q)
    if q_value == 0:
        raise ValueError("the Ringel--Zhang parameter q must be nonzero")

    field = qpa.Field.rational()
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(["v"], [("v", "v", name) for name in ("x", "y", "z")]),
    )
    x = parent.generator("x")
    y = parent.generator("y")
    z = parent.generator("z")
    q_scalar = _scalar(field, q_value)

    opposite = parent.quotient(
        [
            x * x,
            y * y,
            z * z,
            z * y,
            y * x + (x * y).scale_left(q_scalar),
            x * z - z * x,
            y * z - z * x,
        ]
    )
    return RingelZhangTemplate(
        q=q_value,
        algebra=opposite,
        qpa_algebra=qpa.QuiverAlgebra.from_quotient_algebra(opposite),
    )


def common_kernel_dimension_to_regular(
    module: qpa.MatrixModule, regular: qpa.MatrixModule
) -> tuple[int, int]:
    """Return ``(dim Hom(module,regular), dim intersection of all kernels)``."""

    hom_basis = module.hom_basis_to(regular)
    if hom_basis is None:
        raise RuntimeError("QPA did not return a Hom basis")
    if not hom_basis:
        return 0, module.dimension
    common_kernel = qpa.ModuleHomomorphism.intersection_list(
        [homomorphism.kernel_inclusion() for homomorphism in hom_basis]
    )
    return len(hom_basis), common_kernel.source.dimension


def fraction_text(value: Fraction) -> str:
    """Use a stable JSON-friendly representation for an exact rational."""

    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"
