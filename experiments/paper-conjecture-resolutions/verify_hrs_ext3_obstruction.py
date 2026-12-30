"""Verify the four-vertex CHZ obstruction certificate through QPA."""

from __future__ import annotations

import argparse
from importlib.metadata import version
import json
from pathlib import Path

import qpa


def hom_dim(source, target):
    return len(source.hom_basis_to(target) or [])


def trace(source, target):
    maps = source.hom_basis_to(target) or []
    if not maps:
        return None
    return qpa.ModuleHomomorphism.sum_list([f.image_inclusion() for f in maps])


def is_listed(module, candidates):
    return module.is_zero or any(module.isomorphic_to(x) for x in candidates)


def verify(certificate, prime):
    algebra = qpa.QuotientAlgebra.truncated(
        qpa.Field.prime(prime),
        qpa.Quiver(certificate["vertices"], [tuple(a) for a in certificate["arrows"]]),
        certificate["radical_power"],
    )
    assert int(algebra.dimension()) == certificate["algebra_dimension"]
    simples = algebra.simple_modules()
    projectives = algebra.indecomposable_projectives()
    modules = {f"S{i + 1}": x for i, x in enumerate(simples)}
    modules.update({f"P{i + 1}": x for i, x in enumerate(projectives)})
    torsion_list = [modules[x] for x in certificate["torsion_indecomposables"]]
    free_list = [modules[x] for x in certificate["free_indecomposables"]]
    torsion = qpa.MatrixModule.direct_sum(torsion_list)
    free = qpa.MatrixModule.direct_sum(free_list)
    assert hom_dim(torsion, free) == 0
    assert [x.projective_dimension(4) for x in simples] == [3, 2, 1, 0]

    # The proof supplies the complete indecomposable list for this Nakayama
    # algebra. Check the torsion sequence for each of its seven members.
    for label in certificate["all_indecomposables"]:
        module = modules[label]
        inclusion = trace(torsion, module)
        if inclusion is None:
            assert is_listed(module, free_list)
        else:
            assert is_listed(inclusion.source, torsion_list)
            assert is_listed(inclusion.cokernel(), free_list)

    traces, quotients = [], []
    for projective in projectives:
        inclusion = trace(free, projective)
        assert inclusion is not None
        quotient = inclusion.cokernel()
        assert quotient.reject_of(torsion).source.is_zero
        traces.append(list(inclusion.source.dimension_vector))
        quotients.append(list(quotient.dimension_vector))
    assert traces == certificate["projective_trace_dimensions"]
    assert quotients == certificate["projective_trace_quotient_dimensions"]

    sequence = [modules[x] for x in certificate["obstruction_sequence"]]
    maps = []
    for source, target in zip(sequence, sequence[1:]):
        basis = source.hom_basis_to(target) or []
        assert len(basis) == 1
        maps.append(basis[0])
    assert maps[0].kernel().is_zero
    assert maps[-1].cokernel().is_zero
    for left, right in zip(maps, maps[1:]):
        assert left.compose(right).image_module().is_zero
        assert left.image_module().dimension_vector == right.kernel().dimension_vector

    resolution = simples[0].projective_resolution()
    dimensions = [list(resolution.object(i).dimension_vector) for i in range(5)]
    assert dimensions == certificate["S1_projective_resolution_dimensions"]
    # The displayed three-extension is the minimal resolution. Applying
    # Hom(-, S4) gives 0 -> k -> 0 in degrees 2, 3, 4, so its class is nonzero.
    ext_complex_dimensions = [hom_dim(resolution.object(i), simples[3]) for i in (2, 3, 4)]
    assert ext_complex_dimensions == [0, 1, 0]
    assert projectives[1].projective_dimension(1) == 0
    assert [hom_dim(x, projectives[1]) for x in free_list] == [0, 0, 1]
    assert [hom_dim(projectives[1], x) for x in torsion_list] == [0, 0, 1]

    return {"field": f"GF({prime})", "simple_projective_dimensions": [3, 2, 1, 0],
            "trace_test_passes": True, "Ext3_S1_S4_dimension": 1,
            "middle_module_projective_dimension": 0,
            "sequence_exact": True, "torsion_pair_checked_on_indecomposables": 7}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--certificate", required=True, type=Path)
    args = parser.parse_args()
    certificate = json.loads(args.certificate.read_text())
    assert certificate["vertices"] == ["1", "2", "3", "4"]
    assert certificate["arrows"] == [["1", "2", "a"], ["2", "3", "b"], ["3", "4", "c"]]
    assert certificate["radical_power"] == 2
    cases = [verify(certificate, prime) for prime in certificate["primes"]]
    print(json.dumps({"engine": "QPA Rust Python binding", "version": version("qpa-rust"),
                      "cases": cases}, indent=2))


if __name__ == "__main__":
    main()
