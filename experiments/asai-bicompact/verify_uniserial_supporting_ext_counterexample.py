"""Verify the fixed uniserial Ext-test counterexample with exact QPA operations.

Run from the repository root with uv run. No search or numerical LP is used.
The accompanying proof classifies all quotients and supporting-stable modules
over arbitrary fields; these computations check Q, F_2 and F_3 only.
"""

import json
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


WORD = (0, 1, 0, 2, 0, 1, 0, 2, 0, 2)
ARROWS = ((0, 1, "a"), (1, 0, "b"), (0, 2, "c"), (2, 0, "d"))
NAMES = "abcdabcdc"
OUTPUT = Path("data/asai-bicompact/uniserial-supporting-ext-counterexample.json")


def check(field, label):
    quiver = qpa.Quiver(
        ["0", "1", "2"], [(str(i), str(j), name) for i, j, name in ARROWS]
    )
    paths = qpa.PathAlgebra(field, quiver)
    a, b, c, d = [paths.generator(name) for name in "abcd"]
    algebra = paths.quotient([b * a, d * c * d, d * a * b * c * d * a])

    def prefix(length):
        dims = [WORD[:length].count(i) for i in range(3)]
        matrices = {
            name: [[0] * dims[j] for _ in range(dims[i])]
            for i, j, name in ARROWS
            if dims[i] and dims[j]
        }
        for pos, name in enumerate(NAMES[: length - 1]):
            i, j = WORD[pos : pos + 2]
            matrices[name][WORD[:pos].count(i)][WORD[: pos + 1].count(j)] = 1
        return algebra.module_from_integer_matrices(dims, list(matrices.items()))

    quotients = [prefix(length) for length in range(1, 11)]
    module = quotients[-1]
    # E has the ten u-basis vectors followed, vertexwise, by the four v-vectors.
    mdims, qdims = module.dimension_vector, quotients[3].dimension_vector
    edims = [x + y for x, y in zip(mdims, qdims)]
    matrices = {
        name: [[0] * edims[j] for _ in range(edims[i])]
        for i, j, name in ARROWS
    }
    for length, offset in ((10, (0, 0, 0)), (4, mdims)):
        for pos, name in enumerate(NAMES[: length - 1]):
            i, j = WORD[pos : pos + 2]
            row = offset[i] + WORD[:pos].count(i)
            col = offset[j] + WORD[: pos + 1].count(j)
            matrices[name][row][col] = 1
    matrices["c"][2][mdims[2]] = 1  # u_4 c = v_3
    extension = algebra.module_from_integer_matrices(edims, list(matrices.items()))

    projectives = algebra.indecomposable_projectives()
    simples = algebra.simple_modules()
    p2 = projectives[2]
    expected_syzygy_m = qpa.MatrixModule.direct_sum([p2, simples[2]])
    expected_syzygy_e = qpa.MatrixModule.direct_sum([p2, p2, p2])
    assert expected_syzygy_m is not None and expected_syzygy_e is not None
    assert module.first_syzygy().isomorphic_to(expected_syzygy_m)
    assert extension.first_syzygy().isomorphic_to(expected_syzygy_e)
    assert len(module.annihilator()) == 0, "M must be faithful"

    # Verify 0 -> Q_4 -> E -> M -> 0 with the displayed coordinate maps.
    inclusion = quotients[3].homomorphism_to(
        extension,
        [[[int(col == mdims[i] + row) for col in range(edims[i])]
          for row in range(qdims[i])] for i in range(3)],
    )
    projection = extension.homomorphism_to(
        module,
        [[[int(row == col) for col in range(mdims[i])]
          for row in range(edims[i])] for i in range(3)],
    )
    assert inclusion.is_injective and projection.is_surjective
    assert inclusion.cokernel().isomorphic_to(module)
    assert projection.kernel().isomorphic_to(quotients[3])

    g_m = [x - y for x, y in zip(
        module.top().dimension_vector, module.first_syzygy().top().dimension_vector
    )]
    g_e = [x - y for x, y in zip(
        extension.top().dimension_vector, extension.first_syzygy().top().dimension_vector
    )]
    ext_m = module.ext1_dimensions(quotients)
    ext_e = extension.ext1_dimensions(quotients)
    assert g_m == [1, 0, -2] and g_e == [2, 0, -3]
    assert module.hom_dimension_to(module) == 1
    assert extension.hom_dimension_to(extension) == 2
    assert ext_m == [0, 0, 0, 1, 0, 0, 0, 1, 0, 0]
    assert ext_e == [0] * 10
    assert module.ext1_dimension(module) == 0
    assert extension.ext1_dimension(extension) == 0
    assert sum(x * y for x, y in zip(g_m, mdims)) == -1
    # Exact exposing weights; completeness of the list is proved symbolically.
    for index, theta in ((0, (0, 0, 0)), (1, (1, -1, 0)), (9, (3, 0, -5))):
        values = [sum(x * y for x, y in zip(theta, q.dimension_vector))
                  for q in quotients]
        assert min(values) >= 0 and values[index] == 0
        assert all(value > 0 for value in values[:index])
        assert ext_m[index] == 0
    result = {
        "field": label, "algebra_dimension": int(algebra.dimension()),
        "projective_dimensions": [p.dimension for p in projectives],
        "M_dimension_vector": mdims, "E_dimension_vector": edims,
        "g_M": g_m, "g_E": g_e, "Ext1_M_prefixes": ext_m,
        "Ext1_E_prefixes": ext_e, "supporting_stable_prefix_lengths": [1, 2, 10],
        "End_M": 1, "End_E": 2, "M_faithful": True, "g_M_M": -1,
    }
    assert result["algebra_dimension"] == 37
    assert result["projective_dimensions"] == [19, 10, 8]
    return result


def main():
    results = [check(field, label) for field, label in (
        (qpa.Field.rational(), "Q"), (qpa.Field.prime(2), "F_2"),
        (qpa.Field.prime(3), "F_3"),
    )]
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "qpa-rust", "version": version("qpa-rust"),
        "conventions": "right modules; traversal-order paths; row-action matrices",
        "results": results,
    }, indent=2) + "\n")
    print(f"Verified fixed modules over Q, F_2, F_3; certificate: {OUTPUT}")


if __name__ == "__main__":
    main()
