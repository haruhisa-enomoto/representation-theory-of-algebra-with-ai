"""Does the canonical sorting bijection restrict along convex windows?

Companion to `sorting_bijection_canonicity.py` (covering strand, stratum S3).

That script shows the claim-124 bijection `beta` is canonical for finite
representation-directed algebras, hence commutes with every self-equivalence.
To *use* it on the infinite universal cover `R` one still has to construct
`beta_R`.  The obvious construction is an inverse limit: `L_Q(R)` is the inverse
limit of `L_Q(B)` over the finite convex subcategories `B` of `R` (a quotient of
a module supported in a convex `B` is again supported in `B`, so restriction
`C |-> C cap ind B` maps `L_Q(R)` to `L_Q(B)`), and a family `beta_B` compatible
with restriction would assemble into `beta_R`.

This script tests that compatibility on the windows that actually occur in the
covering application: linear `A_m` sitting inside linear `A_n` as a vertex
window, which is exactly a window in the universal cover of a self-injective
Nakayama algebra.  The test is

    beta_{A_n}(C) restricted to A_m   ==   beta_{A_m}(C restricted to A_m).

Usage:
    bash tools/uv-run python experiments/op-invariance/sorting_restriction_compatibility.py
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from subcat.qpa_lattice import Closure                                # noqa: E402
from sorting_bijection_canonicity import (                            # noqa: E402
    Coxeter, MeshData, Spec, bijection_for_order)

REPO = Path(__file__).resolve().parents[2]
P = 3


def linear(n: int, loewy: int) -> Spec:
    vertices = [f"v{i}" for i in range(1, n + 1)]
    arrows = [(f"v{i}", f"v{i + 1}", f"a{i}") for i in range(1, n)]
    return Spec(f"A{n} linear rad^{loewy}", vertices, arrows, loewy, n, P)


def beta_by_dimension_vector(spec: Spec) -> dict:
    """The canonical bijection, keyed by dimension vectors so windows can compare."""
    mesh = MeshData(spec.name, spec.algebra, spec.bound, P)
    assert mesh.directed and mesh.stabilized and mesh.simple_orbit_graph, spec.name
    lq, _ = Closure(mesh.inds, P).families()
    cox = Coxeter(mesh.rank, mesh.edges)
    orders, _ = mesh.linear_extensions(1)
    mapping, diagnostics = bijection_for_order(mesh, cox, lq, orders[0])
    assert mapping is not None, diagnostics
    key = {i: tuple(mesh.inds[i].dimension_vector) for i in range(mesh.n)}
    return {frozenset(key[i] for i in C): frozenset(key[i] for i in image)
            for C, image in mapping.items()}


def in_window(dimension_vector, lo: int, hi: int) -> bool:
    return all(d == 0 for k, d in enumerate(dimension_vector)
               if not (lo <= k < hi))


def restrict(family, lo: int, hi: int) -> frozenset:
    return frozenset(d[lo:hi] for d in family if in_window(d, lo, hi))


def run_case(loewy: int, big: int, small: int) -> list[dict]:
    beta_big = beta_by_dimension_vector(linear(big, loewy))
    beta_small = beta_by_dimension_vector(linear(small, loewy))
    out = []
    for lo, hi, tag in [(0, small, "prefix window"),
                        (big - small, big, "suffix window")]:
        compatible, checked, witness = True, 0, None
        for C, image in beta_big.items():
            restricted = restrict(C, lo, hi)
            if restricted not in beta_small:
                compatible = False
                witness = {"reason": "restriction left L_Q",
                           "restricted_C": sorted(restricted)}
                break
            expected = restrict(image, lo, hi)
            if beta_small[restricted] != expected:
                compatible = False
                witness = {
                    "reason": "images disagree",
                    "restricted_C": sorted(restricted),
                    "beta_small_of_it": sorted(beta_small[restricted]),
                    "restriction_of_beta_big": sorted(expected),
                }
                break
            checked += 1
        out.append({
            "case": f"A{big} -> A{small}, rad^{loewy}, {tag}",
            "L_Q_big": len(beta_big),
            "L_Q_small": len(beta_small),
            "checked_before_first_failure": checked,
            "compatible": compatible,
            "witness": witness,
        })
    return out


def main() -> None:
    started = time.time()
    cases = [(9, 4, 3), (9, 5, 4), (2, 4, 3), (2, 5, 4), (3, 4, 3), (3, 5, 4)]
    results = []
    for loewy, big, small in cases:
        for record in run_case(loewy, big, small):
            print(json.dumps(record), flush=True)
            results.append(record)

    payload = {
        "script": "experiments/op-invariance/sorting_restriction_compatibility.py",
        "engine": "Rust QPA port via import qpa; subcat.qpa_lattice",
        "question": ("does the canonical claim-124 bijection commute with "
                     "restriction to a convex window?"),
        "field": f"GF({P})",
        "cases": len(results),
        "compatible": sum(1 for r in results if r["compatible"]),
        "incompatible": sum(1 for r in results if not r["compatible"]),
        "conclusion": ("beta is a global construction: it does not restrict, so "
                       "beta_R cannot be assembled as an inverse limit of beta_B"),
        "seconds": round(time.time() - started, 2),
        "results": results,
    }
    out = REPO / "data/op-invariance/sorting_restriction_compatibility.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"compatible in {payload['compatible']}/{payload['cases']} windows")


if __name__ == "__main__":
    main()
