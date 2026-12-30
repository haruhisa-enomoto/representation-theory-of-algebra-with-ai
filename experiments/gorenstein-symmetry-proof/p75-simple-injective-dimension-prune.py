#!/usr/bin/env python3
"""P-75: certificate (C11), the simple-injective-dimension prune.

Solberg's corollary, as recorded in Green--Psaroudakis--Solberg,
*Reduction techniques for the finitistic dimension* (arXiv:1808.03564,
source held in `references/`): for an artin algebra `Λ` and an
idempotent `e`,

    findim Λ  ≤  findim eΛe + sup{ id_Λ S : S simple Λ/ΛeΛ-module }.

Take `e` = the sum of the vertices whose simple has INFINITE injective
dimension. The removed simples then all have finite injective
dimension, so the supremum is finite, and

    findim Λ < ∞   as soon as   findim eΛe < ∞.

If at most one vertex is left, `eΛe` is local or zero, and a local
algebra has `findim = 0` (claim 73(a)). So:

    AT MOST ONE SIMPLE OF INFINITE INJECTIVE DIMENSION  ⟹  findim < ∞.

Claim 63(d) is ONE-DIRECTIONAL. `findim(A^op) < ∞` gives
`id(_AA) < ∞ ⟹ id(A_A) < ∞`, which excludes `A` as a counterexample;
`findim(A) < ∞` gives the reverse implication, which excludes `A^op`.
Full GSC for `A` needs the test to fire on BOTH sides.

Computation. For a right module `M`, `id(M) = pd(DM)`, and `D` sends
the simple right module at `v` to the simple left module at `v`. So
`id_A(S_v)` over right modules equals `pd` of the simple at `v` over
`A^op`. The test is therefore just a bounded `pd` run on the simples of
each side, which is cheap. A bounded run PROVES finiteness; a run that
hits the bound is counted as "not proved finite", which makes the prune
conservative — it can fail to fire, never fire wrongly.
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
)


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


STRATUM = load("p68_stratum", "p68-radical-cube-zero-subspace-stratum.py")

FIELD = qpa.Field.prime(2)


def side_report(algebra, bound, dimension_cap):
    """`pd` of every simple on one side, and how many are PROVED finite."""

    values = []
    for simple in algebra.simple_modules():
        run = bounded_pd_by_syzygy_termination(
            simple, bound, dimension_cap=dimension_cap
        )
        values.append(run.value)
    finite = sum(1 for value in values if value is not None)
    unresolved = len(values) - finite
    return {
        "simples": len(values),
        "pd": values,
        "proved_finite": finite,
        "not_proved_finite": unresolved,
        "prune_fires": unresolved <= 1,
    }


def test_algebra(algebra, bound, dimension_cap):
    """Both sides, with the ONE-DIRECTIONAL reading spelled out.

    Solberg's inequality bounds `findim` of the modules whose simples are
    tested. Claim 63(d) is one-directional: `findim(A^op) < ∞` gives
    `id(_AA) < ∞ ⟹ id(A_A) < ∞`, which excludes `A` as a counterexample;
    `findim(A) < ∞` gives the reverse implication, which excludes `A^op`.
    Full GSC for `A` needs BOTH.

    `id` of a right simple equals `pd` of the corresponding simple over
    `A^op`, so `side_report(algebra.opposite())` is the side that bounds
    `findim(A^op)` and therefore excludes `A`.
    """

    left = side_report(algebra, bound, dimension_cap)
    right = side_report(algebra.opposite(), bound, dimension_cap)
    return {
        "left": left,
        "right": right,
        # findim(A^op) < infinity: A is not a counterexample
        "excludes_algebra": right["prune_fires"],
        # findim(A) < infinity: A^op is not a counterexample
        "excludes_opposite": left["prune_fires"],
        # both implications of GSC
        "gsc_proved": left["prune_fires"] and right["prune_fires"],
    }


def validate(bound, dimension_cap):
    """Two algebras where the answer is known."""

    rows = []
    # 1 -> 2 -> 3 with rad^2 = 0: global dimension 2, every simple has
    # finite pd, so the prune must fire.
    quiver = qpa.Quiver.indexed(3, [(1, 2, "a"), (2, 3, "b")])
    parent = qpa.PathAlgebra(FIELD, quiver)
    algebra = parent.quotient([parent.generator("a") * parent.generator("b")])
    rows.append({"name": "kQ/rad^2, A3 linear", **test_algebra(algebra, bound, dimension_cap)})
    # k[x]/(x^3): local, one simple of infinite pd, so the prune fires
    # with exactly one unresolved simple.
    quiver = qpa.Quiver.indexed(1, [(1, 1, "x")])
    parent = qpa.PathAlgebra(FIELD, quiver)
    x = parent.generator("x")
    algebra = parent.quotient([x * x * x])
    rows.append({"name": "k[x]/(x^3)", **test_algebra(algebra, bound, dimension_cap)})
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quivers", default="C2L,K2R,L2A")
    parser.add_argument("--loewy", type=int, default=3, help="3 = the P-68 stratum, 4 = the P-71 stratum")
    parser.add_argument("--bound", type=int, default=6)
    parser.add_argument("--dimension-cap", type=int, default=120)
    parser.add_argument("--skip-monomial", action="store_true")
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()

    arithmetic = STRATUM.FiniteField(FIELD, 1)
    started = time.time()
    counts = Counter()
    rows = []
    for name in [q for q in arguments.quivers.split(",") if q]:
        vertices, arrows = STRATUM.QUIVERS[name]
        quiver = qpa.Quiver.indexed(vertices, arrows)
        parent = qpa.PathAlgebra(FIELD, quiver)
        generators = {label: parent.generator(label) for _s, _t, label in arrows}
        block_paths = STRATUM.blocks_of_degree_two(arrows)
        lower = STRATUM.paths_of_degree(arrows, arguments.loewy - 1)
        top_paths = STRATUM.paths_of_degree(arrows, arguments.loewy)
        lattices = [STRATUM.subspaces(len(p), arithmetic) for p in block_paths]
        group = STRATUM.substitution_group(
            arrows, STRATUM.PARALLEL_CLASSES[name], arithmetic
        )
        for order, choice in enumerate(
            STRATUM.orbit_representatives(block_paths, lattices, group, arithmetic)
        ):
            counts["orbits"] += 1
            monomial = STRATUM.is_monomial(block_paths, choice, arithmetic)
            if monomial and arguments.skip_monomial:
                counts["skipped_monomial"] += 1
                continue
            algebra = STRATUM.build(
                parent, generators, block_paths, choice, arithmetic, top_paths
            )
            if arguments.loewy > 3:
                shorter = STRATUM.build(
                    parent, generators, block_paths, choice, arithmetic, lower
                )
                if int(algebra.dimension()) == int(shorter.dimension()):
                    counts["skipped_shorter_loewy"] += 1
                    continue
            counts["cases"] += 1
            report = test_algebra(algebra, arguments.bound, arguments.dimension_cap)
            counts["gsc_proved_both_directions"] += int(report["gsc_proved"])
            counts["excludes_algebra"] += int(report["excludes_algebra"])
            counts["excludes_opposite"] += int(report["excludes_opposite"])
            counts["neither_side"] += int(
                not report["excludes_algebra"] and not report["excludes_opposite"]
            )
            counts["monomial"] += int(monomial)
            if not monomial:
                counts["nonmonomial"] += 1
                counts["nonmonomial_excludes_algebra"] += int(
                    report["excludes_algebra"]
                )
                counts["nonmonomial_gsc_proved"] += int(report["gsc_proved"])
            rows.append(
                {
                    "quiver": name,
                    "orbit": order,
                    "monomial": monomial,
                    "dimension": int(algebra.dimension()),
                    **report,
                }
            )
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
            "loewy": arguments.loewy,
            "quivers": arguments.quivers,
            "test": "certificate (C11): at most one simple of infinite "
            "injective dimension forces findim < infinity",
            "bound": arguments.bound,
            "dimension_cap": arguments.dimension_cap,
        },
        "validation": validate(arguments.bound, arguments.dimension_cap),
        "counts": dict(counts),
        "rows": rows,
        "elapsed_seconds": round(elapsed, 2),
    }
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(dict(counts), indent=2))
    for row in payload["validation"]:
        print(row["name"], "->", row["left"]["pd"], row["right"]["pd"], row["gsc_proved"])
    print(f"elapsed {elapsed:.1f}s -> {arguments.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
