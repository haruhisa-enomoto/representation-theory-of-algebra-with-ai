"""Check the hereditary A4 example in arXiv:2611.14057v1 over Q.

Run from the repository root with uv run python. Algebra and module
operations are delegated to QPA; no bounded failure is called infinity.
"""

import argparse
import json
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


def check():
    field = qpa.Field.rational()
    labels = ["S1", "U", "V", "W", "S3", "Z"]
    quiver = qpa.Quiver(labels, [
        ("S1", "U", "a"), ("U", "W", "e"), ("U", "V", "d"),
        ("S3", "U", "b"), ("S3", "Z", "g"), ("Z", "V", "z"),
    ])
    path = qpa.PathAlgebra(field, quiver)
    a, e, d, b, g, z = [path.generator(x) for x in ["a", "e", "d", "b", "g", "z"]]
    algebra = path.quotient([a * e, b * d - g * z])
    ids = [p.injective_dimension(4) for p in algebra.indecomposable_projectives()]
    pds = [s.projective_dimension(4) for s in algebra.simple_modules()]
    assert ids == [1, 1, 2, 2, 1, 1], ids
    assert pds == [2, 1, 0, 0, 2, 1], pds
    assert algebra.dimension() == "15"

    # Construct the actual endomorphism algebra, independently of the
    # paper's displayed bound-quiver presentation. This is a second
    # construction using the same QPA engine, not an independent engine.
    arrows = [(1, 2, "a"), (3, 2, "b"), (3, 4, "c")]
    source = qpa.PathAlgebra(field, qpa.Quiver(
        [str(i) for i in range(1, 5)],
        [(str(s), str(t), name) for s, t, name in arrows],
    ))
    intervals = [(1, 1), (1, 3), (1, 4), (2, 3), (3, 3), (3, 4)]
    modules = [source.module_from_matrices(
        [int(i <= v <= j) for v in range(1, 5)],
        [(name, [[1]]) for s, t, name in arrows if i <= s <= j and i <= t <= j],
    ) for i, j in intervals]
    hom_dimensions = [[m.hom_dimension_to(n) for n in modules] for m in modules]
    assert sum(map(sum, hom_dimensions)) == 15
    end = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(modules)
    assert not end.relations_may_be_incomplete
    end_ids = [p.injective_dimension(4) for p in end.algebra.indecomposable_projectives()]
    end_pds = [s.projective_dimension(4) for s in end.algebra.simple_modules()]
    assert sorted(end_ids) == sorted(ids), end_ids
    assert sorted(end_pds) == sorted(pds), end_pds
    return {
        "date": datetime.now().astimezone().isoformat(),
        "agent": "Codex /root", "source": "arXiv:2611.14057v1",
        "source_label": "not.at.simples", "engine": "qpa-rust",
        "engine_version": version("qpa-rust"), "field": "Q",
        "conventions": "right modules; paths multiply in traversal order",
        "resolution_bound": 4, "vertices": labels,
        "presentation_dimension": 15, "projective_injective_dimensions": ids,
        "simple_projective_dimensions": pds,
        "intervals_in_label_order": intervals, "hom_dimensions": hom_dimensions,
        "endomorphism_relations_complete": True,
        "endomorphism_projective_ids_in_engine_order": end_ids,
        "endomorphism_simple_pds_in_engine_order": end_pds,
        "scope": "one hereditary A4 example over Q; every returned dimension is finite",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    result = check()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
