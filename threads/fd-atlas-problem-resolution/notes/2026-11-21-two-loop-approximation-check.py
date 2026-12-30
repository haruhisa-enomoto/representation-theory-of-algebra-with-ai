"""Exact module and matrix checks for the two-loop Frobenius calculation.

From the repository root, run .venv/bin/python followed by this file's path.
The module examples use the repository QPA Python bindings over the rationals.
"""
import qpa


def exterior_examples():
    field = qpa.Field.rational()
    parent = qpa.PathAlgebra(field, qpa.Quiver(["v"], [("v", "v", a) for a in ("x", "y")]))
    x, y = (parent.generator(a) for a in ("x", "y"))
    algebra = parent.quotient([x*x, y*y, x*y + y*x])
    regular = algebra.indecomposable_projectives()[0]
    simple = algebra.simple_modules()[0]
    first = regular.radical_inclusion().source
    socle_vector = regular.minimal_generating_set()[0].act_by(algebra.generator("x") * algebra.generator("y"))
    socle = regular.subrepresentation_inclusion([socle_vector])
    preprojective = socle.cokernel()

    def pencil(parameter):
        relation = algebra.generator("y") - algebra.generator("x").scale_left(field.element(parameter))
        vector = regular.minimal_generating_set()[0].act_by(relation)
        return regular.subrepresentation_inclusion([vector]).cokernel()

    terms = [regular, simple, pencil(0), pencil(1)]
    presentation = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(terms)
    assert not presentation.relations_may_be_incomplete
    assert presentation.quotient_algebra.global_dimension_bounded(6) == "4"

    def verify_kernel(terms, target, expected):
        generator = qpa.MatrixModule.direct_sum(terms)
        approximation = generator.minimal_right_add_approximation(target)
        assert approximation.is_surjective
        assert approximation.kernel().isomorphic_to(expected)

    verify_kernel(terms, first, simple)
    terms.append(pencil(2))
    verify_kernel(terms, first, preprojective)
    verify_kernel(terms, preprojective, first)
    print("QPA: global dimension 4; kernels I1 -> S and I1 -> P1 -> I1 verified.")


def polynomial_checks():
    import sympy as sp

    z = sp.Symbol("z")
    count = 0
    for polynomial in [z, (z-1)**2, z*(z-1), z**2*(z-1)*(z+2)]:
        p = sp.Poly(polynomial, z)
        length = p.degree()

        def power_vector(i):
            reduced = sp.rem(sp.Poly(z**i, z), p)
            return sp.Matrix([reduced.nth(t) for t in range(length)])

        mult = sp.Matrix.hstack(*(power_vector(i+1) for i in range(length)))
        pairing = sp.Matrix(length, length, lambda i, j: power_vector(i+j)[-1])
        assert pairing.det() != 0
        for j in range(1, length+3):
            top = sp.Matrix.hstack(*(power_vector(i) for i in range(j+1))).T
            soc = top[:-1, :]
            assert soc * mult.T == top[1:, :]
            assert top.rank() == min(length, j+1) and soc.rank() == min(length, j)
            if j < length:
                a = length-j-1
                ker_top, ker_soc = pairing[:, :a], pairing[:, :a+1]
                assert (top*ker_top).is_zero_matrix and (soc*ker_soc).is_zero_matrix
                assert mult.T*ker_top == ker_soc[:, 1:]
            count += 1
    print(f"Exact polynomial restriction and kernel checks: {count}.")


if __name__ == "__main__":
    exterior_examples()
    polynomial_checks()
