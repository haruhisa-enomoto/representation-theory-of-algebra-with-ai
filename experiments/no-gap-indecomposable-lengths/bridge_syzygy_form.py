"""Generate or verify the effective syzygy form of A(4,4,2) over F_5.

Use the fifteen canonical modules of the auxiliary top-to-socle bridge
algebra classified in the accompanying note. All module operations use qpa;
SymPy only handles the resulting integer quadratic form.
"""

from __future__ import annotations

import argparse
from importlib.metadata import version
import json
from pathlib import Path

import qpa
import sympy


DEFAULT_CERTIFICATE = Path("data/no-gap-indecomposable-lengths/bridge-syzygy-form-f5.json")


def calculate() -> dict:
    field = qpa.Field.prime(5)
    quiver = qpa.Quiver(
        ["x", "y"], [("x", "x", "a"), ("y", "y", "c"), ("x", "y", "b")]
    )
    path = qpa.PathAlgebra(field, quiver)
    a, c, b = [path.generator(name) for name in ["a", "c", "b"]]
    algebra = path.quotient([a**4, c**4, a*b-b*c, a*a*b])
    assert algebra.dimension() == "10"
    types = [(1, 0), (0, 1), (0, 3), (2, 0), (3, 2), (0, 2), (3, 1), (3, 0)]
    types += [(r, s) for r in range(1, 4) for s in range(1, 4)
              if (r, s) not in types]
    assert len(types) == 15
    records, modules = [], []
    for r, s in types:
        dims = [r, s]
        aa = [[int(j == i+1) for j in range(r)] for i in range(r)]
        cc = [[int(j == i+1) for j in range(s)] for i in range(s)]
        bb = [[int(i == 0 and j == s-1) for j in range(s)] for i in range(r)]
        matrices = [aa, cc, bb]
        actions = [
            (name, matrix)
            for name, matrix, (source, target) in zip(
                ["a", "c", "b"], matrices, [(0, 0), (1, 1), (0, 1)],
                strict=True,
            )
            if dims[source] and dims[target]
        ]
        modules.append(algebra.module_from_integer_matrices(dims, actions))
        records.append({"dimension": dims, "matrices": matrices})

    projectives = algebra.indecomposable_projectives()
    radicals = [p.radical() for p in projectives]
    tops = [p.top() for p in projectives]
    radical_sum = qpa.MatrixModule.direct_sum(radicals)
    assert radical_sum is not None
    rejects = [m.reject_of(radical_sum).source.dimension_vector for m in modules]
    source_ids = [i for i, dims in enumerate(rejects) if sum(dims) == 0]
    assert source_ids == list(range(7))
    sources = [modules[i] for i in source_ids]

    def hom(source, target):
        value = source.hom_dimension_to(target)
        assert value is not None
        return value

    dl = [[hom(m, n) for n in sources] for m in sources]
    dp = [[hom(p, pp)-hom(t, pp) for pp in projectives]
          for p, t in zip(projectives, tops, strict=True)]
    hh = [[hom(m, r) for r in radicals] for m in sources]
    kk = [[hom(p, m)-hom(t, m) for p, t in zip(projectives, tops, strict=True)]
          for m in sources]
    dlm, dpm, hhm, kkm = map(sympy.Matrix, [dl, dp, hh, kk])
    cross = -hhm-kkm
    gram = (dlm+dlm.T).row_join(cross).col_join(cross.T.row_join(dpm+dpm.T))
    lower, diagonal = gram.LDLdecomposition(hermitian=False)
    assert lower * diagonal * lower.T == gram
    assert all(value > 0 for value in diagonal.diagonal())

    return {
        "field": "GF(5)",
        "engine": "qpa-rust",
        "engine_version": version("qpa-rust"),
        "sympy_version": sympy.__version__,
        "source_ids": source_ids,
        "auxiliary_module_records": records,
        "source_records": [records[i] for i in source_ids],
        "reject_dimensions_all_15": rejects,
        "projective_dimensions": [p.dimension_vector for p in projectives],
        "radical_dimensions": [r.dimension_vector for r in radicals],
        "DL": dl, "DP": dp, "H": hh, "K": kk,
        "gram": [[int(v) for v in row] for row in gram.tolist()],
        "ldl_lower": [[str(v) for v in row] for row in lower.tolist()],
        "ldl_diagonal": [str(v) for v in diagonal.diagonal()],
        "positive_definite": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["generate", "verify"])
    parser.add_argument("--certificate", type=Path, default=DEFAULT_CERTIFICATE)
    args = parser.parse_args()
    actual = calculate()
    if args.mode == "generate":
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(actual, indent=2)+"\n")
    else:
        recorded = json.loads(args.certificate.read_text())
        for key, value in actual.items():
            if key not in {"engine_version", "sympy_version"}:
                assert recorded[key] == value, f"Certificate mismatch: {key}"
        print("Verified supplied certificate with current source-faithful engine.")
    print(json.dumps({key: actual[key] for key in
                      ["source_ids", "ldl_diagonal", "positive_definite", "engine_version"]}))


if __name__ == "__main__":
    main()
