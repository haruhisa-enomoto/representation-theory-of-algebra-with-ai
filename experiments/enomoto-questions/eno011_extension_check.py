"""Check mesh certificates against QPA extensions over four finite fields.

The input graphs are the preserved ENO-018 QPA catalogs. Every accepted
support gets an exact rational weight certificate. Every rejected support
must have an actual QPA extension with both endpoints in the support and a
middle summand outside. Thus no sufficiency assumption about testing only
indecomposable endpoints is used.
"""

import argparse
import importlib.metadata
import json
import sys
from datetime import datetime
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import qpa

from lib.ar_knitting_qpa import isomorphism_class_index, knit_indecomposables
from lib.finite_ar_reconstruction import FiniteARGraph


def check(algebra, prime, record):
    catalog = knit_indecomposables(algebra, expected_count=record["indecomposables"])
    assert catalog.complete
    modules = list(catalog.modules)
    assert [m.dimension_vector for m in modules] == record["dimension_vectors"]
    n = len(modules)
    graph = FiniteARGraph(*(tuple(tuple(row) for row in record[key])
                           for key in ("theta_right", "theta_left", "tau_right", "tau_left")))

    def vector(module):
        result = [0] * n
        if module.is_zero:
            return result
        for summand in module.decompose():
            index = isomorphism_class_index(modules, summand)
            assert index is not None
            result[index] += 1
        return result

    # Also match the actual AR middles and translation, so ordering and graph
    # provenance do not depend just on potentially repeated dimension vectors.
    for j, module in enumerate(modules):
        if module.is_projective:
            middle, translate = vector(module.radical()), [0] * n
        else:
            first, second = module.almost_split_sequence()
            middle, translate = vector(second.source), vector(first.source)
        assert middle == [row[j] for row in graph.theta_right]
        assert translate == [row[j] for row in graph.tau_right]

    extensions = []
    ext_classes = 0
    for quotient, submodule in product(range(n), repeat=2):
        ext = modules[quotient].ext1(modules[submodule])
        ext_classes += prime ** ext.dimension
        if not ext.dimension:
            continue
        inclusion = ext.syzygy_inclusion
        ambient = qpa.MatrixModule.direct_sum([inclusion.range, modules[submodule]])
        into_projective, into_submodule = ambient.direct_sum_inclusions()
        for coefficients in product(range(prime), repeat=ext.dimension):
            if not any(coefficients):
                continue
            representative = ext.basis[0].zero()
            for coefficient, basis_map in zip(coefficients, ext.basis):
                representative = representative.add(basis_map.scale(algebra.field.element(coefficient)))
            pushout_map = inclusion.compose(into_projective).add(
                representative.negate().compose(into_submodule))
            assert pushout_map.is_injective
            middle = vector(pushout_map.cokernel())
            assert sum(m * modules[i].dimension for i, m in enumerate(middle)) == (
                modules[quotient].dimension + modules[submodule].dimension)
            extensions.append({"quotient": quotient, "submodule": submodule,
                               "coordinates": coefficients, "middle": middle})

    certificates = []
    for mask in range(1 << n):
        kept = frozenset(i for i in range(n) if mask >> i & 1)
        certificate = graph.extension_closure_test(kept)
        witnesses = [index for index, ext in enumerate(extensions)
                     if ext["quotient"] in kept and ext["submodule"] in kept
                     and any(m and i not in kept for i, m in enumerate(ext["middle"]))]
        assert certificate.closed == (not witnesses), (record["name"], mask, certificate)
        certificates.append({"support_mask": mask, "closed": certificate.closed,
                             "weights": None if certificate.weights is None else
                             [str(v) for v in certificate.weights],
                             "mesh_coefficients": None if certificate.mesh_coefficients is None else
                             [str(v) for v in certificate.mesh_coefficients],
                             "extension_witness": witnesses[0] if witnesses else None})
    closed = sum(c["closed"] for c in certificates)
    print(f'{record["name"]}: {closed}/{1 << n} closed; {ext_classes} extension classes', flush=True)
    return {"name": record["name"], "field": f"GF({prime})", "indecomposables": n,
            "theta_right": graph.theta_right, "tau_right": graph.tau_right,
            "dimension_vectors": record["dimension_vectors"], "all_supports": True,
            "extension_classes_including_split": ext_classes, "closed_supports": closed,
            "extensions": extensions, "certificates": certificates}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graphs", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    prior = json.loads(args.graphs.read_text())
    assert prior["complete"]
    payload = {"date": datetime.now().astimezone().isoformat(),
               "engine": "qpa-rust Python bindings", "version": importlib.metadata.version("qpa-rust"),
               "linear_solver": "z3-solver " + importlib.metadata.version("z3-solver"),
               "command": "uv run python " + " ".join(sys.argv),
               "conventions": "right modules; traversal-order paths and composition; split residue fields",
               "complete": False, "cases": []}
    field = qpa.Field.prime(5)
    local = qpa.Quiver(["v"], [("v", "v", "x")])
    a3 = qpa.Quiver(["1", "2", "3"], [("1", "2", "a"), ("3", "2", "b")])
    cycle = qpa.Quiver(["1", "2"], [("1", "2", "a"), ("2", "1", "b")])
    d4 = qpa.Quiver(["1", "2", "3", "4"],
                    [("1", "2", "a"), ("3", "2", "b"), ("4", "2", "c")])
    cases = [(qpa.QuotientAlgebra.truncated(field, local, 4), 5),
             (qpa.PathAlgebra(field, a3), 5),
             (qpa.QuotientAlgebra.truncated(field, cycle, 3), 5),
             (qpa.PathAlgebra(qpa.Field.prime(2), d4), 2)]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    try:
        for (algebra, prime), record in zip(cases, prior["cases"], strict=True):
            payload["cases"].append(check(algebra, prime, record))
            args.out.write_text(json.dumps(payload, indent=2) + "\n")
        payload["complete"] = True
    except Exception as error:
        payload["failure"] = repr(error)
        raise
    finally:
        args.out.write_text(json.dumps(payload, indent=2) + "\n")


if __name__ == "__main__":
    main()
