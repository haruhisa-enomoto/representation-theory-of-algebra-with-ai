"""Verify rigid co-point modules over the 16-dimensional quadratic dual of S.

The presentation of S! is from Goetz--Kirkman--Moore--Vashaw,
arXiv:2410.08959v1. All algebra, module, and linear-map calculations use QPA.
"""

from importlib.metadata import version
import json

import qpa


def build(field):
    parent = qpa.PathAlgebra(field, qpa.Quiver(["v"], [("v", "v", c) for c in "abcd"]))
    a, b, c, d = [parent.generator(x) for x in "abcd"]
    algebra = parent.quotient(
        [
            a * a,
            b * b,
            c * d,
            d * c,
            a * c + b * d,
            c * b + d * a,
            c * a + b * c,
            a * d + d * b,
            a * b + c * c,
            b * a + d * d,
        ]
    )
    assert algebra.groebner_basis.is_complete
    assert int(algebra.dimension()) == 16
    assert qpa.QuiverAlgebra.from_quotient_algebra(algebra).is_selfinjective_algebra()
    return algebra


def verify(characteristic, fourth_root):
    field = qpa.Field.prime(characteristic)
    assert fourth_root * fourth_root % characteristic == characteristic - 1
    algebra = build(field)
    vectors = qpa.PathAlgebra(field, qpa.Quiver(["scalar"], []))

    def span_basis(module, candidates):
        candidates = [v for v in candidates if not v.is_zero]
        if not candidates:
            return []
        source = vectors.module_from_integer_matrices([len(candidates)], [])
        target = vectors.module_from_integer_matrices([module.dimension], [])
        inclusion = source.homomorphism_to(
            target, [[v.basis_coefficients for v in candidates]]
        ).image_inclusion()
        return [module.element([row]) for row in inclusion.vertex_matrices[0]]

    basis = algebra.canonical_basis_object()
    basis_elements = algebra.canonical_basis()
    omega = algebra.generator("d").pow_integer(4)
    trace_coordinate, trace_scale = next(
        (i, pow(c.representative, -1, characteristic))
        for i, c in enumerate(basis.coefficients(omega))
        if not c.is_zero
    )

    def trace(value):
        return (
            basis.coefficients(value)[trace_coordinate].representative * trace_scale
        ) % characteristic

    gram = [[trace(u * v) for v in basis_elements] for u in basis_elements]
    assert gram == [list(row) for row in zip(*gram)]
    vector_module = vectors.module_from_integer_matrices([16], [])
    gram_map = vector_module.homomorphism_to(
        vector_module, [[[field.element(c) for c in row] for row in gram]]
    )
    assert gram_map.kernel().is_zero
    hilbert = [
        sum(b.leading_monomial.length == degree for b in basis_elements)
        for degree in range(5)
    ]
    assert hilbert == [1, 4, 6, 4, 1]

    regular = algebra.indecomposable_projectives()[0]
    unit = regular.minimal_generating_set()[0]
    roots = [pow(fourth_root, j, characteristic) for j in range(4)]
    points = [
        (1, b, c, pow(b * c % characteristic, -1, characteristic))
        for b in [fourth_root, -fourth_root % characteristic]
        for c in roots
    ]
    forms = {}
    for point in points:
        f = algebra.zero()
        for coefficient, name in zip(point, "abcd"):
            f += algebra.generator(name).scale_left(field.element(coefficient))
        inclusion = regular.subrepresentation_inclusion(
            [unit.act_by_quotient_element(f)]
        )
        assert inclusion.source.dimension == 8
        projection = inclusion.cokernel_projection()
        module = projection.range
        generator = projection.image(unit)
        grades = {0: [generator]}
        for degree in range(1, 5):
            candidates = [
                v.act_by_quotient_element(algebra.generator(name))
                for v in grades[degree - 1]
                for name in "abcd"
            ]
            grades[degree] = span_basis(module, candidates)
        assert [len(grades[d]) for d in range(5)] == [1, 3, 3, 1, 0]
        forms[point] = {"f": f, "module": module, "grades": grades}

    records = []
    for point, data in forms.items():
        labels = [point]
        for _ in range(4):
            partners = [
                q
                for q, other in forms.items()
                if (forms[labels[-1]]["f"] * other["f"]).is_zero
            ]
            assert len(partners) == 1
            labels.append(partners[0])
        assert labels[-1] == point and len(set(labels[:-1])) == 4
        # Every label has an eight-dimensional image; zero compositions
        # therefore certify this entire rank-one periodic resolution.
        module = data["module"]
        assert module.is_indecomposable and not module.is_projective
        assert len(module.hom_basis_to(module)) == 5
        fourth = module.nth_syzygy(4)
        assert fourth.dimension == 8 and module.is_direct_summand_of(fourth)
        profile = []
        syzygy = module
        for _ in range(8):
            cover = syzygy.projective_cover()
            kernel = cover.kernel()
            profile.append(
                len(kernel.hom_basis_to(module))
                - len(cover.source.hom_basis_to(module))
                + len(syzygy.hom_basis_to(module))
            )
            syzygy = kernel
        assert profile == [0, 0, 2, 2] * 2

        def rank_action(degree, label):
            if degree < 0 or degree > 3:
                return 0
            return len(
                span_basis(
                    module,
                    [
                        v.act_by_quotient_element(forms[label]["f"])
                        for v in data["grades"][degree]
                    ],
                )
            )

        graded_profile = []
        for n in range(1, 5):
            dimensions = {}
            for d in range(4):
                dimension = (
                    len(data["grades"][d])
                    - rank_action(d, labels[n % 4])
                    - rank_action(d - 1, labels[n - 1])
                )
                assert dimension >= 0
                if dimension:
                    dimensions[d - n] = dimension
            graded_profile.append(dimensions)
        assert graded_profile == [{}, {}, {-2: 1, 0: 1}, {-4: 1, -2: 1}]
        records.append(
            {
                "linear_form_coefficients": point,
                "annihilator_cycle": labels,
                "module_dimension": 8,
                "module_endomorphism_dimension": 5,
                "fourth_syzygy_isomorphic": True,
                "self_ext_degrees_1_through_8": profile,
                "graded_self_ext_degrees_1_through_4": graded_profile,
            }
        )
    return {
        "field": f"GF({characteristic})",
        "fourth_root": fourth_root,
        "algebra_dimension": 16,
        "hilbert_function": hilbert,
        "symmetric_nondegenerate_trace_verified": True,
        "records": records,
    }


if __name__ == "__main__":
    records = [verify(5, 2), verify(17, 4)]
    print(
        json.dumps(
            {
                "schema": "yamagata-quadratic-copoint-rigidity-v1",
                "engine": "source-faithful QPA Python binding",
                "engine_version": version("qpa-rust"),
                "module_side": "right",
                "path_products": "traversal order",
                "grading": "all four loops have degree one; modules generated in degree zero",
                "scope": "Eight listed modules over each of GF(5) and GF(17), including complete four-periodic resolutions and graded self-Ext in degrees one through four.",
                "verified": True,
                "records": records,
            },
            indent=2,
        )
    )
