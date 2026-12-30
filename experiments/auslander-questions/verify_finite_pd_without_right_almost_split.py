"""Check the finite parts of the all-field AUS-034 counterexample with QPA.

QPA right modules with row vectors and traversal-order products encode the
proof's left-module arrow representations with composition-order products.
The unbounded obstruction and findim=1 assertion use the separate proof.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path

import qpa


VERTICES = ["0", "1", "2"]
ARROWS = [("0", "1", "d"), ("1", "2", "a"),
          ("1", "2", "b"), ("2", "2", "c")]
CHAIN_LENGTHS = list(range(1, 9))


def hom_basis(source, target):
    return source.hom_basis_to(target) or []


def compute(field, field_name):
    path = qpa.PathAlgebra(field, qpa.Quiver(VERTICES, ARROWS))
    a, c = path.generator("a"), path.generator("c")
    algebra = path.quotient([a * c, c * c])
    assert algebra.dimension() == "11"
    simples = algebra.simple_modules()
    projectives = algebra.indecomposable_projectives()
    target = simples[0]
    assert target.projective_dimension(2) == 1
    assert target.first_syzygy().isomorphic_to(projectives[1])
    assert target.d_tr().isomorphic_to(simples[1])
    assert simples[2].first_syzygy().isomorphic_to(simples[2])

    modules, quotient_maps, rows = [], [], []
    for n in CHAIN_LENGTHS:
        identity = [[int(i == j) for j in range(n)] for i in range(n)]
        jordan = [[int(i == j + 1) for j in range(n)] for i in range(n)]
        module = algebra.module_from_integer_matrices(
            [1, n, n], [("d", [[1] + [0] * (n - 1)]),
                        ("a", identity), ("b", jordan)]
        )
        quotient_basis = hom_basis(module, target)
        assert len(quotient_basis) == 1
        quotient = quotient_basis[0]
        assert quotient.is_surjective and not quotient.is_split_epimorphism
        kernel = quotient.kernel()
        assert kernel.dimension_vector == [0, n, n]
        assert kernel.projective_dimension(2) == 1
        assert module.projective_dimension(2) == 1
        syzygy = module.first_syzygy()
        assert syzygy.is_projective
        assert syzygy.dimension_vector == [0, 0, 2 * n]
        assert len(hom_basis(module, module)) == n
        assert not hom_basis(target, module)
        modules.append(module)
        quotient_maps.append(quotient)
        rows.append({
            "chain_length": n,
            "dimension_vector": [1, n, n],
            "projective_dimension": 1,
            "first_syzygy_dimension_vector": [0, 0, 2 * n],
            "first_syzygy_projective": True,
            "endomorphism_dimension": n,
            "quotient_kernel_dimension_vector": [0, n, n],
            "quotient_kernel_projective_dimension": 1,
            "quotient_to_S0_nonsplit": True,
        })

    factorization = []
    for n, source in zip(CHAIN_LENGTHS, modules):
        row = []
        for m, destination, quotient in zip(CHAIN_LENGTHS, modules, quotient_maps):
            nonzero_composite = any(
                not h.compose(quotient).is_zero for h in hom_basis(source, destination)
            )
            assert nonzero_composite == (n <= m), (field_name, n, m)
            row.append(nonzero_composite)
        factorization.append(row)
    return {
        "field": field_name,
        "algebra_dimension": 11,
        "S0_projective_dimension": 1,
        "tau_S0_dimension_vector": [0, 1, 0],
        "S2_is_its_first_syzygy": True,
        "chain_modules": rows,
        "quotient_factorization_rows_n_columns_m": factorization,
    }


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument("--output", type=Path, default=Path(
        "data/auslander-questions/finite-pd-without-right-almost-split.json"))
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "engine": "Python binding of the source-faithful QPA Rust port",
        "engine_version": version("qpa-rust"),
        "conventions": "Right modules; row vectors; traversal-order path products",
        "presentation": {"vertices": VERTICES, "arrows": [list(a) for a in ARROWS],
                         "zero_paths": [["a", "c"], ["c", "c"]]},
        "chain_lengths": CHAIN_LENGTHS,
        "checks": [compute(qpa.Field.rational(), "Q"),
                   compute(qpa.Field.prime(2), "F_2")],
    }
    if args.verify:
        previous = json.loads(args.verify.read_text())
        for key in ("conventions", "presentation", "chain_lengths", "checks"):
            assert previous[key] == result[key], f"Certificate mismatch: {key}"
        print(f"Verified {args.verify}: n=1,...,8 over Q and F_2")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(f"Wrote {args.output}: n=1,...,8 over Q and F_2")


if __name__ == "__main__":
    main()
