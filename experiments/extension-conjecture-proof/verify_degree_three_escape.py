"""Verify an exact characteristic-zero failure of loop => Ext^3.

The algebra has two vertices, loops x,y, bridges a:1->2 and b:2->1,
relations x^2+ab, xa+ay, y^2, ba, and every path of length four.
Products use traversal order and modules are right modules.
"""

import json

import qpa


EDGE_DATA = (
    (1, 1, "x"),
    (1, 2, "a"),
    (2, 1, "b"),
    (2, 2, "y"),
)
EXPECTED_PROFILE = [1, 1, 1, 0, 1, 1, 1, 0, 1]
EXPECTED_GENERATOR_COUNTS = [1, 1, 0, 0, 1, 0, 0, 0, 0]
EXPECTED_MIXED_PROFILES = [
    [
        [1, 0],
        [1, 1],
        [1, 1],
        [0, 1],
        [1, 0],
        [1, 1],
        [1, 1],
        [0, 1],
        [1, 0],
    ],
    [
        [0, 1],
        [1, 1],
        [0, 2],
        [1, 1],
        [0, 2],
        [1, 1],
        [0, 2],
        [1, 1],
        [0, 2],
    ],
]
EXPECTED_DIMENSIONS = [
    [1, 0],
    [3, 2],
    [5, 2],
    [3, 2],
    [1, 0],
    [3, 2],
    [5, 2],
    [3, 2],
    [1, 0],
]


def as_int(value):
    value = value() if callable(value) else value
    return int(str(value))


def dim_vec(module):
    value = module.dimension_vector
    value = value() if callable(value) else value
    return [int(str(entry)) for entry in value]


def paths_of_length(parent, length):
    generators = {name: parent.generator(name) for _, _, name in EDGE_DATA}
    words = [(start, end, generators[name]) for start, end, name in EDGE_DATA]
    for _ in range(1, length):
        next_words = []
        for start, end, element in words:
            for edge_start, edge_end, name in EDGE_DATA:
                if end == edge_start:
                    next_words.append(
                        (start, edge_end, element * generators[name])
                    )
        words = next_words
    return [element for _, _, element in words]


def nth_syzygy(module, degree):
    for _ in range(degree):
        module = module.first_syzygy()
    return module


def ext_group(source, target, degree):
    assert degree >= 1
    return nth_syzygy(source, degree - 1).ext1(target)


def projective_covers(module, length):
    covers = []
    for _ in range(length):
        cover = module.projective_cover()
        covers.append(cover)
        module = cover.kernel_inclusion().source
    return covers


def lift_morphism_through_syzygies(
    morphism, source_covers, target_covers, source_degree, lift_degree
):
    induced = morphism
    for step in range(1, lift_degree + 1):
        upper_cover = source_covers[source_degree + step - 1]
        lower_cover = target_covers[step - 1]
        target = upper_cover.compose(induced)
        lifting = lower_cover.lift_from_projective(target)
        assert lifting is not None
        induced = upper_cover.morphism_on_kernel(
            lower_cover, lifting, induced
        )
        assert induced is not None
    return induced


def mixed_product(simple_one, simple_two, outgoing_degree, return_degree):
    """Compute Ext^r(S1,S2) Ext^s(S2,S1) inside Ext^(r+s)(S1,S1)."""
    outgoing = ext_group(simple_one, simple_two, outgoing_degree)
    returning = ext_group(simple_two, simple_one, return_degree)
    assert outgoing.dimension == 1
    assert returning.dimension == 1

    alpha = outgoing.basis[0]
    beta = returning.basis[0]
    source_covers = projective_covers(
        simple_one, outgoing_degree + return_degree
    )
    target_covers = projective_covers(simple_two, return_degree)
    omega_alpha = lift_morphism_through_syzygies(
        alpha,
        source_covers,
        target_covers,
        outgoing_degree,
        return_degree,
    )
    product = omega_alpha.compose(beta)

    total_degree = outgoing_degree + return_degree
    ext_four_shifted = ext_group(simple_one, simple_one, total_degree)
    coordinates = ext_four_shifted.coefficients(product)
    assert ext_four_shifted.dimension == 1
    assert coordinates is not None
    coordinate_strings = [str(value) for value in coordinates]
    return {
        "outgoing_degree": outgoing_degree,
        "return_degree": return_degree,
        "outgoing_dimension": outgoing.dimension,
        "return_dimension": returning.dimension,
        "ext4_s1_s1_dimension": ext_four_shifted.dimension,
        "yoneda_product_is_zero": bool(product.is_zero),
        "yoneda_product_coordinates_in_ext4_s1_s1": coordinate_strings,
    }


def verify(field, field_name):
    quiver = qpa.Quiver.indexed(2, list(EDGE_DATA))
    parent = qpa.PathAlgebra(field, quiver)
    x = parent.generator("x")
    a = parent.generator("a")
    b = parent.generator("b")
    y = parent.generator("y")
    relations = [x * x + a * b, x * a + a * y, y * y, b * a]
    relations.extend(paths_of_length(parent, 4))
    algebra = parent.quotient(relations)

    simples = algebra.simple_modules()
    simples = simples() if callable(simples) else simples
    simples = list(simples)
    simple = simples[0]
    module = simple
    syzygies = [simple]
    profile = []
    dimensions = []
    mixed_profiles = []
    for source in simples:
        source_rows = []
        source_syzygy = source
        for _ in range(9):
            source_rows.append(dim_vec(source_syzygy.top()))
            source_syzygy = source_syzygy.first_syzygy()
        mixed_profiles.append(source_rows)
    for _ in range(9):
        top = module.top()
        top = top() if callable(top) else top
        profile.append(dim_vec(top)[0])
        dimensions.append(dim_vec(module))
        module = module.first_syzygy()
        syzygies.append(module)

    periodic = syzygies[0].isomorphic_to(syzygies[4])
    periodic = periodic() if callable(periodic) else periodic
    ext_generators = simple.ext_algebra_generators(8)
    generator_counts = ext_generators.generator_counts
    result = {
        "field": field_name,
        "algebra_dimension": as_int(algebra.dimension),
        "self_ext_dimensions_0_to_8": profile,
        "syzygy_dimension_vectors_0_to_8": dimensions,
        "projective_multiplicities_by_source_0_to_8": mixed_profiles,
        "omega4_simple_isomorphic_to_simple": bool(periodic),
        "mixed_return_products": {
            "degree_3_then_1": mixed_product(simples[0], simples[1], 3, 1),
            "degree_1_then_3": mixed_product(simples[0], simples[1], 1, 3),
        },
        "self_ext_algebra_generator_counts_0_to_8": generator_counts,
    }
    assert result["algebra_dimension"] == 12
    assert profile == EXPECTED_PROFILE
    assert ext_generators.dimensions == EXPECTED_PROFILE
    assert generator_counts == EXPECTED_GENERATOR_COUNTS
    assert dimensions == EXPECTED_DIMENSIONS
    assert mixed_profiles == EXPECTED_MIXED_PROFILES
    assert result["mixed_return_products"]["degree_3_then_1"][
        "yoneda_product_is_zero"
    ]
    assert result["mixed_return_products"]["degree_1_then_3"][
        "yoneda_product_is_zero"
    ]
    assert bool(periodic)
    return result


output = {
    "engine": "qpa Python binding backed by qpa-rust",
    "module_side": "right",
    "path_convention": "traversal order",
    "checks": [
        verify(qpa.Field.rational(), "Q"),
        verify(qpa.Field.prime(2), "GF(2)"),
        verify(qpa.Field.prime(5), "GF(5)"),
    ],
}
print(json.dumps(output, indent=2, sort_keys=True))
