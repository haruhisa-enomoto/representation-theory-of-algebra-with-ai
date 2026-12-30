"""Four exact GF(2) tests of the canonical top over its endomorphism ring.

Algebra/module operations use QPA. This is a diagnostic, not a GSC test
on an exhaustive class. The output records the inputs and all Hom counts.
"""

import json
import platform
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


def algebra(case, field):
    if case == "gentle":
        arrows = [(1, 1, "x"), (1, 2, "a"), (2, 3, "b")]
        p = qpa.PathAlgebra(field, qpa.Quiver.indexed(3, arrows))
        g = p.generator
        return p.quotient([g("x") * g("x"), g("a") * g("b")]), {
            "arrows": arrows, "relations": ["xx", "ab"]
        }
    matrices = {
        "nilpotent": [[[0, 0], [1, 0]]],
        "small": [[[1, 0], [0, 0]], [[0, 1], [0, 0]]],
        "wild": [
            [[1, 0, 0], [0, 1, 0], [0, 0, 0]],
            [[0, 0, 1], [0, 0, 0], [0, 1, 0]],
        ],
    }[case]
    m = len(matrices[0])
    arrows = [(1, 2, f"a{i}") for i in range(m)] + [
        (2, 3, f"b{j}") for j in range(len(matrices) + 1)
    ]
    p = qpa.PathAlgebra(field, qpa.Quiver.indexed(3, arrows))
    g = p.generator
    relations = []
    for j, matrix in enumerate(matrices, 1):
        for i, row in enumerate(matrix):
            relation = g(f"a{i}") * g(f"b{j}")
            for ell, coefficient in enumerate(row):
                if coefficient:
                    relation -= g(f"a{ell}") * g("b0")
            relations.append(relation)
    return p.quotient(relations), {
        "arrows": arrows,
        "matrices": matrices,
        "relation_rule": "a_i b_j = sum_l X_j[i,l] a_l b_0; j starts at 1",
    }


def inspect(case):
    a, presentation = algebra(case, qpa.Field.prime(2))
    t = qpa.MatrixModule.direct_sum(a.indecomposable_injectives())
    assert t.projective_dimension(2) == 2
    v = t.first_syzygy().transpose().basic_version()
    end = v.endomorphism_algebra()
    conversion = end.structure_constants_algebra().as_quiver_algebra()
    e = conversion.algebra
    n = len(e.quiver.vertices)
    images = [end.matrix_from_coefficients(c) for c in conversion.generator_images]
    natural = qpa.BasedRightAlgebraModule.from_actions(
        e, v.dimension, images[:n], images[n:]
    ).to_path_algebra_matrix_module()
    assert natural.dimension == v.dimension
    syzygies = [natural]
    for _ in range(2):
        syzygies.append(syzygies[-1].first_syzygy())
    projectivity = [x.is_projective for x in syzygies]
    assert projectivity[2]
    ext_rows = []
    for degree in (1, 2):
        obj = syzygies[degree - 1]
        cover = obj.projective_cover()
        counts = [
            len(cover.kernel().hom_basis_to(natural)),
            len(cover.source.hom_basis_to(natural)),
            len(obj.hom_basis_to(natural)),
        ]
        dimension = counts[0] - counts[1] + counts[2]
        assert dimension == 0
        ext_rows.append({"degree": degree, "dimension": dimension, "hom_counts": counts})
    return {
        "case": case, "presentation": presentation,
        "A_dimension": int(a.dimension()), "pd_DA": 2,
        "basic_V_dimension_vector": v.dimension_vector,
        "endomorphism_dimension": end.dimension,
        "endomorphism_radical_dimension": len(end.radical_basis_matrices),
        "endomorphism_quiver_adjacency": e.quiver.adjacency_matrix,
        "natural_syzygy_dimension_vectors": [x.dimension_vector for x in syzygies],
        "natural_pd": projectivity.index(True), "self_ext": ext_rows,
    }


if __name__ == "__main__":
    rows = []
    for name in ("nilpotent", "small", "wild", "gentle"):
        rows.append(inspect(name))
        print(json.dumps(rows[-1]), flush=True)
    output = Path("data/gorenstein-symmetry-proof/canonical-natural-endomorphism-modules.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({
        "date": datetime.now().astimezone().isoformat(), "agent": "/root",
        "engine": "QPA Rust Python bindings", "version": version("qpa-rust"),
        "python": platform.python_version(), "field": "GF(2)",
        "conventions": "Right QPA modules; traversal-order paths. V is left A; natural V is right End_left_A(V)^op. V is replaced by its basic version.",
        "scope": "Exactly the four displayed presentations", "rows": rows,
    }, indent=2) + "\n")
