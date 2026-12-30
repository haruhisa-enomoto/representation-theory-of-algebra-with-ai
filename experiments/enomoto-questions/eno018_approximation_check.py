"""Compare the graph-only ENO-018 algorithm with QPA minimal approximations.

Run from the repository root with uv run. All module operations belong to QPA.
The three small catalogs use every support; D4 uses the explicit support
families recorded below. This is a finite sanity check, not the theorem proof.
"""

import argparse
import importlib.metadata
import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import qpa
from lib.ar_knitting_qpa import isomorphism_class_index, knit_indecomposables
from lib.finite_ar_reconstruction import FiniteARGraph


def check(algebra, name, prime, expected, all_supports):
    catalog = knit_indecomposables(algebra, expected_count=expected)
    assert catalog.complete
    modules = list(catalog.modules)
    n = len(modules)

    def vector(module):
        result = [0] * n
        if module is None or module.is_zero:
            return tuple(result)
        for summand in module.decompose():
            index = isomorphism_class_index(modules, summand)
            assert index is not None, "QPA summand missing from completed AR catalog"
            result[index] += 1
        return tuple(result)

    middles, translations = [], []
    for module in modules:
        if module.is_projective:
            middle, translate = module.radical(), None
        else:
            first, second = module.almost_split_sequence()
            middle, translate = second.source, first.source
        middles.append(vector(middle))
        translations.append(vector(translate))
    right = tuple(zip(*middles))
    tau = tuple(zip(*translations))
    # These four named examples are split: all residue division rings are k.
    graph = FiniteARGraph(right, tuple(zip(*right)), tau, tuple(zip(*tau)))
    full = (1 << n) - 1
    if all_supports:
        masks = list(range(full + 1))
    else:
        masks = sorted({0, full}
                       | {1 << i for i in range(n)}
                       | {full ^ (1 << i) for i in range(n)}
                       | {sum(1 << i for i, m in enumerate(modules) if m.is_projective),
                          sum(1 << i for i, m in enumerate(modules) if m.is_injective),
                          sum(1 << i for i, m in enumerate(modules) if m.dimension == 1)})
    records = []
    for mask in masks:
        kept = frozenset(i for i in range(n) if mask >> i & 1)
        predicted = graph.approximations(kept)
        generator = qpa.MatrixModule.direct_sum([modules[i] for i in sorted(kept)]) if kept else None
        for x in range(n):
            if generator is None:
                actual_source = actual_kernel = (0,) * n
            else:
                f = generator.minimal_right_add_approximation(modules[x])
                actual_source, actual_kernel = vector(f.source), vector(f.kernel())
            assert predicted[x].source == actual_source, (name, mask, x, "source", predicted[x], actual_source)
            assert predicted[x].kernel == actual_kernel, (name, mask, x, "kernel", predicted[x], actual_kernel)
            records.append({"support_mask": mask, "target": x,
                            "source": actual_source, "kernel": actual_kernel})
    print(f"{name}: {len(records)} approximations agree", flush=True)
    return {"name": name, "field": f"GF({prime})", "module_side": "right",
            "catalog_exhausted": catalog.complete, "indecomposables": n,
            "dimension_vectors": [m.dimension_vector for m in modules],
            "theta_right": right, "theta_left": graph.theta_left,
            "tau_right": tau, "tau_left": graph.tau_left,
            "all_supports": all_supports, "support_masks": masks,
            "checks": records}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    payload = {"date": datetime.now().astimezone().isoformat(),
               "engine": "qpa-rust Python bindings", "version": importlib.metadata.version("qpa-rust"),
               "command": "uv run python " + " ".join(sys.argv),
               "conventions": "right modules; paths and map composition in traversal order; split examples",
               "complete": False, "cases": []}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    try:
        field = qpa.Field.prime(5)
        quiver = qpa.Quiver(["v"], [("v", "v", "x")])
        payload["cases"].append(check(qpa.QuotientAlgebra.truncated(field, quiver, 4),
                                      "k[x]/(x^4)", 5, 4, True))
        quiver = qpa.Quiver(["1", "2", "3"], [("1", "2", "a"), ("3", "2", "b")])
        payload["cases"].append(check(qpa.PathAlgebra(field, quiver), "A3: 1->2<-3", 5, 6, True))
        quiver = qpa.Quiver(["1", "2"], [("1", "2", "a"), ("2", "1", "b")])
        payload["cases"].append(check(qpa.QuotientAlgebra.truncated(field, quiver, 3),
                                      "two-cycle modulo all length-three paths", 5, 6, True))
        field = qpa.Field.prime(2)
        quiver = qpa.Quiver(["1", "2", "3", "4"],
                           [("1", "2", "a"), ("3", "2", "b"), ("4", "2", "c")])
        payload["cases"].append(check(qpa.PathAlgebra(field, quiver), "D4: three arrows into 2", 2, 12, False))
        payload["complete"] = True
        payload["total_checks"] = sum(len(case["checks"]) for case in payload["cases"])
    except Exception as error:
        payload["failure"] = repr(error)
        raise
    finally:
        args.out.write_text(json.dumps(payload, indent=2) + "\n")


if __name__ == "__main__":
    main()
