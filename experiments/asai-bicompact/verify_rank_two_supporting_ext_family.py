"""Check r=1,...,5 of the rank-two Ext-test family over Q, F_2 and F_3.

Exact QPA operations only; the all-field, all-r statement has a separate proof.
Run from the repository root with uv run. This is a fixed-input verifier.
"""

import json
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


OUTPUT = Path("data/asai-bicompact/rank-two-supporting-ext-family.json")


def check(field, label, r):
    quiver = qpa.Quiver(
        ["1", "2"], [("1", "2", "a"), ("1", "2", "b"), ("2", "2", "y")]
    )
    paths = qpa.PathAlgebra(field, quiver)
    a, b, y = [paths.generator(name) for name in ("a", "b", "y")]
    algebra = paths.quotient([y * y, b * y])

    def matrices(extend):
        p, q = (2 * r - 1, 4 * r - 1) if extend else (r, 2 * r + 1)
        am = [[0] * q for _ in range(p)]
        bm = [[0] * q for _ in range(p)]
        ym = [[0] * q for _ in range(q)]
        for i in range(r):
            am[i][2 * i] = 1
            ym[2 * i][2 * i + 1] = 1
            bm[i][2 * r if i == 0 else 2 * i - 1] = 1
        if extend:
            for j in range(r - 1):
                am[r + j][2 * r + 1 + 2 * j] = 1
                bm[r + j][2 * r + 2 + 2 * j] = 1
                bm[j + 1][2 * r + 1 + 2 * j] = 1
        return algebra.module_from_integer_matrices(
            [p, q], [("a", am), ("b", bm), ("y", ym)]
        )

    module, extension = matrices(False), matrices(True)
    quotient = algebra.module_from_integer_matrices(
        [1, 2], [("a", [[1, 0]]), ("b", [[0, 1]]), ("y", [[0, 0], [0, 0]])]
    )
    simples = algebra.simple_modules()
    projectives = algebra.indecomposable_projectives()
    assert int(algebra.dimension()) == 6
    assert module.dimension_vector == [r, 2 * r + 1]
    assert extension.dimension_vector == [2 * r - 1, 4 * r - 1]
    assert not module.annihilator()
    assert module.hom_dimension_to(module) == 1
    assert module.ext1_dimension(module) == module.ext1_dimension(simples[0]) == 0
    assert extension.hom_dimension_to(extension) == r
    assert extension.ext1_dimension(extension) == 0
    assert extension.projective_dimension(2) == (0 if r == 1 else 1)
    assert module.ext1_dimension(quotient) == r - 1
    assert module.hom_dimension_to(quotient) == 1
    assert quotient.hom_dimension_to(module) == 0
    assert quotient.hom_dimension_to(quotient) == 1

    mdims, edims = module.dimension_vector, extension.dimension_vector
    projection = extension.homomorphism_to(
        module,
        [[[int(row == col) for col in range(mdims[i])]
          for row in range(edims[i])] for i in range(2)],
    )
    assert projection.is_surjective
    if r > 1:
        kernel = qpa.MatrixModule.direct_sum([quotient] * (r - 1))
        omega_m = qpa.MatrixModule.direct_sum([simples[1]] * (r - 1))
        omega_e = qpa.MatrixModule.direct_sum([projectives[1]] * (r - 1))
        assert kernel is not None and omega_m is not None and omega_e is not None
        assert projection.kernel().isomorphic_to(kernel)
        assert module.first_syzygy().isomorphic_to(omega_m)
        assert extension.first_syzygy().isomorphic_to(omega_e)
    else:
        assert projection.kernel().dimension == 0
        assert module.isomorphic_to(projectives[0])

    def presentation_weight(obj):
        return [x - y for x, y in zip(
            obj.top().dimension_vector, obj.first_syzygy().top().dimension_vector
        )]

    g_m, g_e = presentation_weight(module), presentation_weight(extension)
    assert g_m == [r, 1 - r]
    assert g_e == [2 * r - 1, 1 - r]
    assert sum(x * y for x, y in zip(g_m, mdims)) == 1 + r - r * r
    assert sum(x * y for x, y in zip(g_e, edims)) == r
    return {
        "field": label, "r": r, "algebra_dimension": 6,
        "M_dimension_vector": mdims, "E_dimension_vector": edims,
        "g_M": g_m, "g_E": g_e, "g_M_M": 1 + r - r * r,
        "End_M": 1, "End_E": r, "Ext1_M_M": 0, "Ext1_M_S1": 0,
        "Ext1_E_E": 0, "Ext1_M_C": r - 1, "M_faithful": True,
        "pd_E": 0 if r == 1 else 1,
        "syzygy_M": f"S2^{r - 1}", "syzygy_E": f"P2^{r - 1}",
        "extension_kernel": f"C^{r - 1}",
    }


def main():
    rows = [check(field, label, r) for label, field in (
        ("Q", qpa.Field.rational()), ("F_2", qpa.Field.prime(2)),
        ("F_3", qpa.Field.prime(3)),
    ) for r in range(1, 6)]
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "qpa-rust", "version": version("qpa-rust"),
        "conventions": "right modules; traversal-order paths; row-action matrices",
        "results": rows,
    }, indent=2) + "\n")
    print(f"Verified 15 cases (r=1,...,5 over Q,F_2,F_3); certificate: {OUTPUT}")


if __name__ == "__main__":
    main()
