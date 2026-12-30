#!/usr/bin/env python3
"""P-70: certificate (C9), the finite test of claim 58 made computable.

Claim 58(4): with `id(_AA) = n < ∞`, `A` is Gorenstein iff `Ω^n S` is
Gorenstein-projective for every simple LEFT module `S`. Each `Ω^n S` is
semi-Gorenstein-projective for free — `Ext^i(Ω^n S, A) = Ext^{i+n}(S,A)`
vanishes for `i ≥ 1` because `id(_AA) = n` — so if `A` were Gorenstein
every `Ω^n S` would be Gorenstein-projective, hence REFLEXIVE.

Certificate (C9). If `id(_AA) = n < ∞` and the biduality map
`φ_G : G → G**` fails to be bijective for `G = Ω^j S`, some simple left
`S` and some `j ≥ n`, then `A` refutes GSC.

The test is exact finite linear algebra: `n` syzygy steps and one double
dual per simple. This script runs it over the closed `GF(2)` strata of
P-56/P-66 and, optionally, over the rad-cube-zero orbit stratum of P-68.

Side convention. The engine works with RIGHT modules and
`dual_regular_module(A)` is `D(A)_A` with `pd = id(_AA)`. Simple LEFT
`A`-modules are therefore the simple modules of `A.opposite()`, and the
syzygies and duals in the test are taken there.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import platform
import time
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
import sys  # noqa: E402

sys.path.insert(0, str(ROOT))
from lib.gorenstein_symmetry_qpa import (  # noqa: E402
    bounded_pd_by_syzygy_termination,
    dual_regular_module,
)


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


WALK = load("p68_walk", "p68-cosyzygy-repeat-certificate.py")
STRATUM = load("p68_stratum", "p68-radical-cube-zero-subspace-stratum.py")

FIELD = qpa.Field.prime(2)


def biduality_report(module, extra):
    """Test `φ_G` for `G = module, ΩG, …, Ω^extra G`.

    Returns (rows, verdict) where verdict is "reflexive" when every map is
    bijective, "not_torsionless" when some `φ` is not injective, and
    "not_reflexive" when every `φ` is injective but some is not onto.
    """

    rows = []
    verdict = "reflexive"
    current = module
    for offset in range(extra + 1):
        if current.is_zero:
            rows.append({"offset": offset, "zero": True})
            break
        phi = current.identity_to_double_star()
        injective = bool(phi.is_injective)
        bijective = bool(phi.is_isomorphism)
        rows.append(
            {
                "offset": offset,
                "dimension": int(sum(current.dimension_vector)),
                "projective": bool(current.is_projective),
                "torsionless": injective,
                "reflexive": bijective,
            }
        )
        if not injective:
            verdict = "not_torsionless"
            break
        if not bijective and verdict == "reflexive":
            verdict = "not_reflexive"
        current = current.first_syzygy()
    return rows, verdict


def test_algebra(algebra, bound, dimension_cap, extra):
    """Run (C9) on one algebra. Returns a record, or None if `id` is not known."""

    left = bounded_pd_by_syzygy_termination(
        dual_regular_module(algebra), bound, dimension_cap=dimension_cap
    )
    if left.value is None:
        return {"id_left": None, "status": "id_left_unresolved"}
    n = left.value
    opposite = algebra.opposite()
    simples = []
    status = "passed"
    for index, simple in enumerate(opposite.simple_modules()):
        module = simple
        for _ in range(n):
            module = module.first_syzygy()
        rows, verdict = biduality_report(module, extra)
        simples.append({"simple": index, "verdict": verdict, "modules": rows})
        if verdict != "reflexive":
            status = "REFUTES_GSC"
    return {"id_left": n, "status": status, "simples": simples}


def enumerate_p56(loewy):
    for name, (vertices, arrows) in WALK.QUIVERS.items():
        quiver = qpa.Quiver.indexed(vertices, arrows)
        parent = qpa.PathAlgebra(FIELD, quiver)
        generators = {label: parent.generator(label) for _s, _t, label in arrows}
        degree2 = WALK.paths_of_degree(arrows, 2)
        top = WALK.paths_of_degree(arrows, loewy)
        for mask in range(2 ** len(degree2)):
            chosen = [degree2[i] for i in range(len(degree2)) if mask >> i & 1]
            relations = [WALK.product_element(generators, p) for p in chosen]
            relations += [WALK.product_element(generators, p) for p in top]
            if not relations:
                continue
            yield {"stratum": f"p56-loewy{loewy}", "quiver": name, "mask": mask}, (
                parent.quotient(relations)
            )


def enumerate_rad3(quivers):
    arithmetic = STRATUM.FiniteField(FIELD, 1)
    for name in quivers:
        vertices, arrows = STRATUM.QUIVERS[name]
        quiver = qpa.Quiver.indexed(vertices, arrows)
        parent = qpa.PathAlgebra(FIELD, quiver)
        generators = {label: parent.generator(label) for _s, _t, label in arrows}
        block_paths = STRATUM.blocks_of_degree_two(arrows)
        top_paths = STRATUM.paths_of_degree(arrows, 3)
        lattices = [STRATUM.subspaces(len(p), arithmetic) for p in block_paths]
        group = STRATUM.substitution_group(
            arrows, STRATUM.PARALLEL_CLASSES[name], arithmetic
        )
        for order, choice in enumerate(
            STRATUM.orbit_representatives(block_paths, lattices, group, arithmetic)
        ):
            algebra = STRATUM.build(
                parent, generators, block_paths, choice, arithmetic, top_paths
            )
            yield {"stratum": "p68-rad3", "quiver": name, "orbit": order}, algebra


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stratum", choices=["p56", "rad3"], default="p56")
    parser.add_argument("--loewy", type=int, default=3)
    parser.add_argument("--quivers", default="C2L,K2R,L2A")
    parser.add_argument("--bound", type=int, default=8)
    parser.add_argument("--dimension-cap", type=int, default=400)
    parser.add_argument(
        "--extra-syzygies",
        type=int,
        default=2,
        help="also test Ω^{n+1} S … Ω^{n+extra} S, all semi-Gorenstein-projective",
    )
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()

    if arguments.stratum == "p56":
        cases = enumerate_p56(arguments.loewy)
    else:
        cases = enumerate_rad3([q for q in arguments.quivers.split(",") if q])

    started = time.time()
    counts = Counter()
    rows = []
    refutations = []
    for label, algebra in cases:
        record = test_algebra(
            algebra, arguments.bound, arguments.dimension_cap, arguments.extra_syzygies
        )
        counts["presentations"] += 1
        counts[record["status"]] += 1
        if record["status"] == "REFUTES_GSC":
            refutations.append({**label, **record})
        if record["id_left"] is not None:
            counts["id_left_finite"] += 1
        rows.append({**label, **record})
    elapsed = time.time() - started

    payload = {
        "schema_version": 1,
        "engine": {
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "scope": {
            "field": "GF(2)",
            "stratum": arguments.stratum,
            "loewy_length": arguments.loewy if arguments.stratum == "p56" else 3,
            "test": "claim 58(4) finite test, certificate (C9): biduality of Ω^n S",
            "bound": arguments.bound,
            "dimension_cap": arguments.dimension_cap,
            "extra_syzygies": arguments.extra_syzygies,
        },
        "counts": dict(counts),
        "refutations": refutations,
        "rows": rows,
        "elapsed_seconds": round(elapsed, 2),
    }
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(dict(counts), indent=2))
    print(f"refutations: {len(refutations)}")
    print(f"elapsed {elapsed:.1f}s -> {arguments.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
