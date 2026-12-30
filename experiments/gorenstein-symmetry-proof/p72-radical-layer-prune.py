#!/usr/bin/env python3
"""P-72: certificate (C10), the radical-layer prune.

Huard--Lanzilotta--Mendoza, *Finitistic dimension through infinite
projective dimension*, Bull. LMS 41 (2009) 367--376: an artin algebra
with AT MOST THREE radical layers of infinite projective dimension has
finite finitistic dimension. With claim 63(d) — `findim(A^op) < ∞`
forces GSC for `A` — this is a proof-producing prune:

    if the radical layers `rad^i M / rad^{i+1} M` of the regular module
    include enough layers of FINITE projective dimension that at most
    three remain, then `findim < ∞` on that side, and GSC holds.

The layers are semisimple, so a bounded syzygy test decides a layer
whenever its projective dimension is finite; "finite" is what the prune
needs, and a bounded test can prove it. An algebra of Loewy length `L`
has `L` layers, so at Loewy length 4 the prune fires as soon as ONE
layer has finite projective dimension.

Run over the open region of P-71: Loewy length 4, non-monomial ideal.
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


def radical_layers(algebra):
    """The layers `rad^i A / rad^{i+1} A` of the regular module."""

    current = qpa.MatrixModule.direct_sum(algebra.indecomposable_projectives())
    layers = []
    while not current.is_zero:
        layers.append(current.top())
        current = current.radical()
    return layers


def layer_report(algebra, bound, dimension_cap):
    """How many radical layers are PROVED to have finite projective dimension."""

    layers = radical_layers(algebra)
    values = []
    for layer in layers:
        run = bounded_pd_by_syzygy_termination(
            layer, bound, dimension_cap=dimension_cap
        )
        values.append(run.value)
    finite = sum(1 for value in values if value is not None)
    return {
        "layers": len(layers),
        "pd": values,
        "finite_layers": finite,
        "at_most_three_infinite": len(layers) - finite <= 3,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quivers", default="C2L,K2R,L2A")
    parser.add_argument("--loewy", type=int, default=4)
    parser.add_argument("--bound", type=int, default=10)
    parser.add_argument("--dimension-cap", type=int, default=400)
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
            if STRATUM.is_monomial(block_paths, choice, arithmetic):
                counts["skipped_monomial"] += 1
                continue
            shorter = STRATUM.build(
                parent, generators, block_paths, choice, arithmetic, lower
            )
            algebra = STRATUM.build(
                parent, generators, block_paths, choice, arithmetic, top_paths
            )
            if int(algebra.dimension()) == int(shorter.dimension()):
                counts["skipped_shorter_loewy"] += 1
                continue
            counts["cases"] += 1
            left = layer_report(algebra, arguments.bound, arguments.dimension_cap)
            right = layer_report(
                algebra.opposite(), arguments.bound, arguments.dimension_cap
            )
            pruned = left["at_most_three_infinite"] and right["at_most_three_infinite"]
            one_side = (
                left["at_most_three_infinite"] or right["at_most_three_infinite"]
            )
            counts["pruned_both_sides"] += int(pruned)
            counts["pruned_one_side_only"] += int(one_side and not pruned)
            counts["not_pruned"] += int(not one_side)
            rows.append(
                {
                    "quiver": name,
                    "orbit": order,
                    "dimension": int(algebra.dimension()),
                    "left": left,
                    "right": right,
                    "pruned": pruned,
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
            "stratum": f"Loewy {arguments.loewy}, non-monomial, P-71 open region",
            "test": "Huard-Lanzilotta-Mendoza radical-layer prune, certificate (C10)",
            "bound": arguments.bound,
            "dimension_cap": arguments.dimension_cap,
        },
        "counts": dict(counts),
        "rows": rows,
        "elapsed_seconds": round(elapsed, 2),
    }
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(dict(counts), indent=2))
    print(f"elapsed {elapsed:.1f}s -> {arguments.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
