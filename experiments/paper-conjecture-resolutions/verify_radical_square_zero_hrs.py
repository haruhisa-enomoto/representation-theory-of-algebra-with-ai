"""Check HRS interval tests for 1 --r arrows--> 2 --> 3 with all length-two paths zero."""

from __future__ import annotations

import argparse
from importlib.metadata import version
from itertools import product
import json
from pathlib import Path

import qpa


def hom_dimension(source, target):
    return len(source.hom_basis_to(target) or [])


def trace_inclusion(source, target):
    maps = source.hom_basis_to(target) or []
    if not maps:
        return None
    return qpa.ModuleHomomorphism.sum_list([f.image_inclusion() for f in maps])


def admissibility(generator, torsion, free):
    trace = trace_inclusion(free, generator)
    quotient = generator if trace is None else trace.cokernel()
    reject = quotient.reject_of(torsion)
    return reject.source.is_zero, quotient, reject.source


def verify(multiplicity, prime):
    arrows = [("1", "2", f"a{i}") for i in range(multiplicity)]
    arrows.append(("2", "3", "b"))
    algebra = qpa.QuotientAlgebra.truncated(
        qpa.Field.prime(prime), qpa.Quiver(["1", "2", "3"], arrows), 2
    )
    assert algebra.dimension() == str(multiplicity + 4)
    simples = algebra.simple_modules()
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    assert [s.projective_dimension(3) for s in simples] == [2, 1, 0]
    # Include every simple as a summand so its torsion status is read directly.
    summands = []
    for module in [*projectives, *injectives, *simples]:
        if not any(module.isomorphic_to(other) for other in summands):
            summands.append(module)
    assert len(summands) == 6
    generator = qpa.MatrixModule.direct_sum(summands)
    all_submodule_counts = []
    cuts = []
    for module in summands:
        submodules = module.all_submodules().flattened
        all_submodule_counts.append(len(submodules))
        current = []
        for inclusion in submodules:
            quotient = inclusion.cokernel()
            if hom_dimension(inclusion.source, quotient) == 0:
                current.append((inclusion.source, quotient))
        cuts.append(current)
    assert sorted(map(len, cuts)) == [2, 2, 2, 3, 3, 3]

    # Every torsion part splits over this fixed direct-sum decomposition.
    # Checking all cross-Hom spaces is precisely solidity of the sum.
    orthogonal = {
        (i, x, j, y): hom_dimension(cuts[i][x][0], cuts[j][y][1]) == 0
        for i in range(len(cuts)) for x in range(len(cuts[i]))
        for j in range(len(cuts)) for y in range(len(cuts[j]))
    }
    records = []
    for choice in product(*(range(len(c)) for c in cuts)):
        if not all(orthogonal[i, choice[i], j, choice[j]]
                   for i in range(len(cuts)) for j in range(len(cuts))):
            continue
        torsion = qpa.MatrixModule.direct_sum([cuts[i][x][0] for i, x in enumerate(choice)])
        free = qpa.MatrixModule.direct_sum([cuts[i][x][1] for i, x in enumerate(choice)])
        assert hom_dimension(torsion, free) == 0
        torsion_simples = [
            i + 1 for i, simple in enumerate(simples)
            if hom_dimension(torsion, simple) != 0
        ]
        # A simple quotient of a torsion module is torsion. Conversely each
        # torsion simple occurs as a direct summand of this torsion part.
        good, quotient, reject = admissibility(generator, torsion, free)
        predicted = torsion_simples == list(range(1, len(torsion_simples) + 1))
        assert good == predicted, (multiplicity, prime, choice, torsion_simples, good)
        records.append({
            "summand_cut_indices": list(choice),
            "torsion_dimension_vector": list(torsion.dimension_vector),
            "free_dimension_vector": list(free.dimension_vector),
            "torsion_simples": torsion_simples,
            "trace_quotient_dimension_vector": list(quotient.dimension_vector),
            "reject_dimension_vector": list(reject.dimension_vector),
            "induces_derived_equivalence": good,
        })
    patterns = {}
    for record in records:
        key = ",".join(map(str, record["torsion_simples"])) or "empty"
        if key not in patterns:
            patterns[key] = {"solid_cut_count": 0, "good": record["induces_derived_equivalence"]}
        assert patterns[key]["good"] == record["induces_derived_equivalence"]
        patterns[key]["solid_cut_count"] += 1
    assert len(patterns) == 8
    assert sum(pattern["good"] for pattern in patterns.values()) == 4
    return {
        "arrow_multiplicity": multiplicity, "field": f"GF({prime})",
        "algebra_dimension": multiplicity + 4,
        "simple_projective_dimensions": [2, 1, 0],
        "generator_summands": [list(m.dimension_vector) for m in summands],
        "summand_submodule_counts": all_submodule_counts,
        "summand_solid_cut_counts": list(map(len, cuts)),
        "solid_cut_count": len(records), "simple_patterns": patterns,
        "records": records,
    }


def verify_relation_boundary(prime):
    arrows = [("1", "2", "a"), ("2", "3", "b")]
    algebra = qpa.PathAlgebra(qpa.Field.prime(prime), qpa.Quiver(["1", "2", "3"], arrows))
    simples = algebra.simple_modules()
    projectives = algebra.indecomposable_projectives()
    assert [s.projective_dimension(2) for s in simples] == [1, 1, 0]
    summands = []
    for module in [*projectives, *algebra.indecomposable_injectives(), *simples]:
        if not any(module.isomorphic_to(other) for other in summands):
            summands.append(module)
    generator = qpa.MatrixModule.direct_sum(summands)
    records = []
    for name, torsion_generator, expected in (
        ("add(S2)", simples[1], True),
        ("add(S2,P2)", projectives[1], False),
    ):
        # Both indicated categories are Gen of the displayed generator.
        inclusion = trace_inclusion(torsion_generator, generator)
        assert inclusion is not None
        torsion, free = inclusion.source, inclusion.cokernel()
        assert hom_dimension(torsion, free) == 0
        pattern = [i + 1 for i, s in enumerate(simples) if hom_dimension(torsion, s)]
        assert pattern == [2]
        good, quotient, reject = admissibility(generator, torsion, free)
        assert good == expected
        records.append({
            "torsion_class": name, "torsion_simples": pattern,
            "torsion_generator_dimension_vector": list(torsion_generator.dimension_vector),
            "trace_quotient_dimension_vector": list(quotient.dimension_vector),
            "reject_dimension_vector": list(reject.dimension_vector),
            "induces_derived_equivalence": good,
        })
    assert hom_dimension(projectives[1], projectives[1]) == 1
    return {"field": f"GF({prime})", "arrows": arrows, "zero_paths": [],
            "algebra_dimension": 6, "cover_label": "P2", "cases": records}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    cases = []
    for multiplicity, prime in product((2, 3), (2, 3)):
        case = verify(multiplicity, prime)
        cases.append(case)
        print(json.dumps({key: case[key] for key in (
            "arrow_multiplicity", "field", "solid_cut_count", "simple_patterns"
        )}), flush=True)
    payload = {
        "engine": "QPA Rust Python binding", "version": version("qpa-rust"),
        "conventions": "right modules; row matrices; traversal-order paths; J^2=0",
        "scope": "all solid cuts of the sum of projectives, injectives, and simples, without repeated summands, for r=2,3 over GF(2),GF(3)",
        "cases": cases,
        "relation_boundary": [verify_relation_boundary(prime) for prime in (2, 3)],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n")


if __name__ == "__main__":
    main()
