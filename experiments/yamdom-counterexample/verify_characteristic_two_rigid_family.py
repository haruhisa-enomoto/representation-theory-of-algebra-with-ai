"""Verify four members of the characteristic-two cyclic-functional family.

The universal argument is separate from these finite computations.
Run from the repository root with uv run python; JSON is written to stdout.
"""

from importlib.metadata import version
import json

import qpa


def build_algebra(a):
    degree = 2 * a + 1
    representatives = ["x" * (2 * a) + "y", "x" * a + "y" + "x" * (a - 1) + "y"]
    if (a // 2) % 2:
        representatives.append("x" * degree)
    support = {w[i:] + w[:i] for w in representatives for i in range(degree)}
    words = {d: sorted({w[:d] for w in support}) for d in range(degree + 1)}
    words[degree + 1] = []
    field = qpa.Field.prime(2)
    vector_algebra = qpa.PathAlgebra(field, qpa.Quiver(["scalar"], []))
    parent = qpa.PathAlgebra(
        field, qpa.Quiver(["v"], [("v", "v", "x"), ("v", "v", "y")])
    )

    def monomial(word):
        value = parent.generator("v")
        for letter in word:
            value *= parent.generator(letter)
        return value

    relations = []
    hilbert = [1]
    for d in range(1, degree + 1):
        matrix = [
            [field.element(int(u + v in support)) for v in words[degree - d]]
            for u in words[d]
        ]
        source = vector_algebra.module_from_integer_matrices([len(words[d])], [])
        target = vector_algebra.module_from_integer_matrices(
            [len(words[degree - d])], []
        )
        inclusion = source.homomorphism_to(target, [matrix]).kernel_inclusion()
        hilbert.append(len(words[d]) - inclusion.source.dimension)
        if not inclusion.source.is_zero:
            for row in inclusion.vertex_matrices[0]:
                relation = parent.zero()
                for coefficient, word in zip(row, words[d]):
                    if not coefficient.is_zero:
                        relation += monomial(word).scale_left(coefficient)
                relations.append(relation)
    for d in range(2, degree + 2):
        previous, current = set(words[d - 1]), set(words[d])
        for prefix in sorted(previous):
            for letter in "xy":
                word = prefix + letter
                if word not in current and word[1:] in previous:
                    relations.append(monomial(word))
    algebra = parent.quotient(relations)
    assert algebra.groebner_basis.is_complete
    assert hilbert == list(range(1, a + 2)) + list(range(a + 1, 0, -1))
    assert int(algebra.dimension()) == (a + 1) * (a + 2)
    return algebra, hilbert


def verify(a):
    algebra, hilbert = build_algebra(a)
    regular = algebra.indecomposable_projectives()[0]
    assert regular.socle().dimension == 1
    assert qpa.QuiverAlgebra.from_quotient_algebra(algebra).is_selfinjective_algebra()
    size = a + 2
    x_matrix = [[0] * size for _ in range(size)]
    y_matrix = [[0] * size for _ in range(size)]
    for i in range(a):
        x_matrix[i][i + 1] = 1
    y_matrix[0][1] = 1
    y_matrix[a][a + 1] = 1
    module = algebra.module_from_integer_matrices(
        [size], [("x", x_matrix), ("y", y_matrix)]
    )
    x, y = algebra.generator("x"), algebra.generator("y")
    f = x.pow_integer(a)
    for j in range(a // 2):
        f += x.pow_integer(2 * j) * y * x.pow_integer(a - 1 - 2 * j)
    generator = regular.minimal_generating_set()[0]
    ideal = regular.subrepresentation([generator.act_by_quotient_element(f)])
    assert ideal.dimension == size
    assert module.is_direct_summand_of(ideal)
    assert module.is_indecomposable and not module.is_projective
    assert len(module.hom_basis_to(module)) == 2
    assert regular.subrepresentation(
        [generator.act_by_quotient_element(x)]
    ).dimension == a * (a + 2)
    assert module.nth_syzygy(4).dimension == size
    assert module.is_direct_summand_of(module.nth_syzygy(4))
    syzygy = module
    profile = []
    for _ in range(8):
        cover = syzygy.projective_cover()
        kernel = cover.kernel()
        profile.append(
            len(kernel.hom_basis_to(module))
            - len(cover.source.hom_basis_to(module))
            + len(syzygy.hom_basis_to(module))
        )
        syzygy = kernel
    assert profile == [0, 0, 2, 2, 0, 0, 2, 2]
    return {
        "a": a,
        "algebra_dimension": int(algebra.dimension()),
        "hilbert_function": hilbert,
        "module_dimension": size,
        "endomorphism_dimension": 2,
        "module_equals_fA_up_to_isomorphism": True,
        "period_divides_four": True,
        "self_ext_degrees_1_through_8": profile,
        "mueller_end_dimension": (a + 2) * (a + 3) + 2,
        "mueller_dominant_dimension": 4,
    }


if __name__ == "__main__":
    records = [verify(a) for a in [2, 4, 6, 8]]
    print(
        json.dumps(
            {
                "schema": "yamagata-characteristic-two-rigid-family-v1",
                "engine": "source-faithful QPA Python binding",
                "engine_version": version("qpa-rust"),
                "field": "GF(2)",
                "module_side": "right",
                "path_products": "traversal order",
                "scope": "Four listed algebras and modules; Ext through degree eight and exact fourth-syzygy isomorphisms. End-algebra dominant dimensions use Mueller's theorem.",
                "verified": True,
                "records": records,
            },
            indent=2,
        )
    )
