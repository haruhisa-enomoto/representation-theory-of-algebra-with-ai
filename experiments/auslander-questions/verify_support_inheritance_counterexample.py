"""Check the Kronecker witness to composition-factor inheritance.

Global absence of cycles and uniqueness assertions are proved in the note.
QPA checks the displayed modules over Q and F_2, and irreducible maps over
F_2, the coefficient scope supported by that QPA operation.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path

import qpa


PRESENTATION = {
    "vertices": ["1", "2"],
    "arrows": [["1", "2", "a"], ["1", "2", "b"]],
    "relations": [],
    "truncation_length": 2,
    "truncation_is_vacuous": True,
}
MODULES = {
    "M": {"dimensions": [2, 3],
          "a": [[1, 0, 0], [0, 1, 0]], "b": [[0, 1, 0], [0, 0, 1]]},
    "N": {"dimensions": [2, 2], "a": [[1, 0], [0, 1]],
          "b": [[0, 1], [0, 0]]},
    "N_prime": {"dimensions": [2, 2], "a": [[1, 0], [0, 1]],
                "b": [[1, 1], [0, 1]]},
    "L": {"dimensions": [1, 1], "a": [[1]], "b": [[0]]},
}
QUOTIENT_MAP = [[[1, 0], [0, 1]], [[1, 0], [0, 1], [0, 0]]]
NILPOTENT_MAP = [[[0, 1], [0, 0]], [[0, 1], [0, 0]]]


def hom_dimension(source, target):
    return len(source.hom_basis_to(target) or [])


def scalar_matrices(field, matrices):
    return [[[field.element(x) for x in row] for row in matrix]
            for matrix in matrices]


def compute(field, name):
    algebra = qpa.QuotientAlgebra.truncated(
        field, qpa.Quiver(PRESENTATION["vertices"],
                          [tuple(a) for a in PRESENTATION["arrows"]]), 2)
    assert int(algebra.dimension()) == 4
    modules = {key: algebra.module_from_integer_matrices(
        spec["dimensions"], [(a, spec[a]) for a in ("a", "b")])
        for key, spec in MODULES.items()}
    m, n, other, l = [modules[key] for key in ("M", "N", "N_prime", "L")]
    p1, p2 = algebra.indecomposable_projectives()
    assert p2.is_simple
    assert m.d_tr().isomorphic_to(p2)
    assert n.d_tr().isomorphic_to(n)
    assert other.d_tr().isomorphic_to(other)
    assert not n.isomorphic_to(other)
    assert hom_dimension(m, m) == 1
    assert hom_dimension(n, n) == hom_dimension(other, other) == 2
    assert hom_dimension(n, other) == 0
    assert hom_dimension(m, p2) == 0
    assert len(n.hom_factoring_through_projectives_to(n)) == 0
    nilpotent = n.homomorphism_to(n, scalar_matrices(field, NILPOTENT_MAP))
    assert not nilpotent.is_zero and nilpotent.compose(nilpotent).is_zero
    quotient = m.homomorphism_to(n, scalar_matrices(field, QUOTIENT_MAP))
    assert quotient.cokernel().is_zero and quotient.kernel().isomorphic_to(p2)
    for key in ("M", "N", "N_prime"):
        module = modules[key]
        assert not module.is_projective and not module.is_injective
        resolution = module.projective_resolution()
        assert resolution.object(0).isomorphic_to(qpa.MatrixModule.direct_sum([p1, p1]))
        first = p2 if key == "M" else qpa.MatrixModule.direct_sum([p2, p2])
        assert resolution.object(1).isomorphic_to(first)
        assert resolution.object(2).is_zero
    cycle = None
    if field.is_finite:
        incoming = l.irreducible_morphisms_ending_in()
        outgoing = l.irreducible_morphisms_starting_in()
        assert any(f.source.isomorphic_to(n) for f in incoming)
        assert any(f.range.isomorphic_to(n) for f in outgoing)
        cycle = {"N_to_L_irreducible_exists": True,
                 "L_to_N_irreducible_exists": True}
    return {
        "field": name,
        "all_three_witnesses_nonprojective_noninjective": True,
        "tau_M_is_simple_projective": True,
        "tau_N_is_N": True,
        "M_to_N_kernel_is_simple_projective": True,
        "endomorphism_dimensions": {"M": 1, "N": 2, "N_prime": 2},
        "N_has_nonzero_square_zero_endomorphism": True,
        "hom_N_N_prime": 0,
        "hom_M_tau_M": 0,
        "hom_N_N_through_projectives": 0,
        "projective_resolution_dimensions": {
            key: [modules[key].projective_resolution().object(i).dimension_vector
                  for i in range(3)] for key in ("M", "N", "N_prime")},
        "irreducible_cycle": cycle,
    }


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument("--output", type=Path, default=Path(
        "data/auslander-questions/support-inheritance-counterexample.json"))
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "/root",
        "engine": "Python binding of the source-faithful QPA Rust port",
        "engine_version": version("qpa-rust"),
        "conventions": "Right modules; row vectors; traversal-order path products",
        "presentation": PRESENTATION,
        "modules": MODULES,
        "quotient_map": QUOTIENT_MAP,
        "nilpotent_map": NILPOTENT_MAP,
        "checks": [compute(field, name) for field, name in
                   [(qpa.Field.rational(), "Q"), (qpa.Field.prime(2), "F_2")]],
    }
    if args.verify:
        previous = json.loads(args.verify.read_text())
        for key in ("conventions", "presentation", "modules", "quotient_map",
                    "nilpotent_map", "checks"):
            assert result[key] == previous[key], f"Certificate mismatch: {key}"
        print(f"Verified {args.verify}")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
