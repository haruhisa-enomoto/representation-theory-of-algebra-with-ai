"""Verify the integral three-step return for the nineteen-object line connector."""

from pathlib import Path
from importlib.metadata import version
import json
import sys
import qpa

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.four_axis_qpa import four_axis
from lib.four_axis_cubic_qpa import quotient, swap
from lib.four_axis_integral_qpa import (
    generator_models,
    equations,
    realize,
    integral_rank,
    integer_matrix,
    flattened_product,
)

names, specs = generator_models()


def triangle_data():
    """Nineteen models ordered as the original fourteen, U,gU,Kplus,Z,Y."""
    line = quotient([0, 0, 0, None], [])
    old_k = specs[13]
    keep = [0, 1, 2, 3, 4, 5, 7]
    z = (
        [0] * len(keep),
        [
            {
                (r, s): arr[i, j]
                for r, i in enumerate(keep)
                for s, j in enumerate(keep)
                if (i, j) in arr
            }
            for arr in old_k[1]
        ],
    )
    # Take differences with the gA top in the direct sum L,gL,A,gA,U,gU.
    forms = [
        (1, 1, 0, 0),
        (0, 0, 1, 1),
        (1, 0, 0, 0),
        (0, 0, 1, 0),
        (1, 1, 1, 0),
        (1, 0, 1, 1),
    ]
    arrows = [{} for _ in range(4)]
    for r, label in enumerate([0, 1, 2, 4, 5]):
        for axis, arr in enumerate(arrows):
            if forms[label][axis]:
                arr[r, 5 + label] = 1
            if forms[3][axis]:
                arr[r, 8] = -1
    arrows[0][7, 11] = 1
    arrows[2][8, 12] = 1
    labels = names[:14] + ["U", "gU", "Kplus", "Z", "Y"]
    models = specs[:14] + [line, swap(line), ([0] * 13, arrows), z, specs[14]]
    return labels, models


def triangle_line_certificate():
    from sympy import Matrix

    def sparse(row):
        return {j: int(value) for j, value in enumerate(row) if value}

    def rank(rows):
        return integral_rank([sparse(row) for row in rows])

    def kernel_model(module):
        actions = []
        for mat in module.arrow_matrices:
            arr = {}
            for i, row in enumerate(mat):
                for j, value in enumerate(row):
                    assert int(value.denominator) == 1
                    if not value.is_zero:
                        arr[i, j] = int(value.numerator)
            actions.append(arr)
        return [0] * module.dimension, actions

    labels, models = triangle_data()
    algebra = four_axis(qpa.Field.rational())
    mods = [realize(algebra, model) for model in models]
    simple = realize(algebra, ([0], [{}, {}, {}, {}]))
    homs = [[m.hom_basis_to(n) for n in mods] for m in mods]
    top_sizes = []
    signatures = set()
    for i, (degree, arrs) in enumerate(models):
        n = len(degree)
        shapes = [Matrix(n, n, lambda p, q: arr.get((p, q), 0)) for arr in arrs]
        radical_rows = Matrix.vstack(*shapes).tolist()
        top = n - rank(radical_rows)
        assert all(not any(row[:top]) for row in radical_rows)
        top_sizes.append(top)
        signatures.add(
            (
                n,
                top,
                tuple(rank(mat.tolist()) for mat in shapes),
                tuple(rank((mat * mat).tolist()) for mat in shapes),
            )
        )
        for j, target in enumerate(models):
            size, eq = equations(models[i], target)
            assert size - integral_rank(eq) == len(homs[i][j])
        for morphism in homs[i][i]:
            mat = integer_matrix(morphism)
            assert all(
                mat[p][q] == (mat[0][0] if p == q else 0)
                for p in range(top)
                for q in range(top)
            )
    assert len(signatures) == len(mods)
    cartan = [[len(basis) for basis in row] for row in homs]
    assert Matrix(cartan).det(method="domain-ge") == -1
    cover_indices = [
        [("L", 0), ("gL", 0), ("A", 0), ("gA", 0), ("U", 0), ("gU", 0), ("Z", 2)],
        [("T2", 14), ("gB", 11), ("Kplus", 52), ("Y", 32)],
        [
            ("L", 0),
            ("L", 4),
            ("gL", 0),
            ("gL", 4),
            ("A", 0),
            ("A", 4),
            ("gA", 0),
            ("gC", 9),
            ("gC", 10),
            ("U", 0),
            ("U", 4),
            ("gU", 0),
            ("gU", 4),
            ("Z", 14),
        ],
    ]
    raw = [
        [
            [
                [list(sparse(row).items()) for row in integer_matrix(m)[:top]]
                for m in basis
            ]
            for basis in source
        ]
        for top, source in zip(top_sizes, homs)
    ]
    steps = []
    target = simple
    for selection, kernel_size in zip(cover_indices, [20, 11, 35], strict=True):
        target_model = kernel_model(target)
        basis = [m.hom_basis_to(target) for m in mods]
        selected = [(labels.index(name), index) for name, index in selection]
        domain = qpa.MatrixModule.direct_sum([mods[j] for j, _ in selected])
        components = [
            projection.compose(basis[j][k])
            for projection, (j, k) in zip(
                domain.direct_sum_projections(), selected, strict=True
            )
        ]
        mapping = components[0]
        for component in components[1:]:
            mapping = mapping.add(component)
        inclusion = mapping.kernel_inclusion()
        law = integer_matrix(mapping)
        inc = integer_matrix(inclusion)
        assert rank(law) == target.dimension
        assert rank(inc) == inclusion.source.dimension == kernel_size
        assert Matrix(inc) * Matrix(law) == Matrix.zeros(kernel_size, target.dimension)
        offset = 0
        images = [[] for _ in mods]
        for j, _ in selected:
            block = law[offset : offset + mods[j].dimension]
            for i in range(len(mods)):
                images[i].extend(
                    sparse(flattened_product(rows, block)) for rows in raw[i][j]
                )
            offset += mods[j].dimension
        ranks = []
        for i, src in enumerate(models):
            size, eq = equations(src, target_model)
            observed = integral_rank(images[i])
            assert size - integral_rank(eq) == observed == len(basis[i])
            ranks.append(observed)
        steps.append(
            {
                "cover": [name for name, _ in selection],
                "kernel_dimension": kernel_size,
                "postcomposition_ranks": ranks,
            }
        )
        target = inclusion.source
    _, acts = kernel_model(target)
    # Both coordinate maps k <-> ker are module homomorphisms.
    coordinate = 18
    assert all(i != coordinate and j != coordinate for arr in acts for i, j in arr)
    return {
        "sign": -1,
        "names": labels,
        "field_scope": "every field",
        "qpa_rust": version("qpa-rust"),
        "steps": steps,
        "split_coordinate_one_based": coordinate + 1,
    }


if __name__ == "__main__":
    print(json.dumps(triangle_line_certificate()))
