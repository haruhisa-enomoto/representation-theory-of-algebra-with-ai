#!/usr/bin/env python3
"""P-69: run certificate (C8) on the rad-cube-zero stratum of P-68.

P-68 left 131 of its 135 orbit representatives undecided: neither
`id(_AA)` nor `id(A_A)` terminated within the search bound. Claim 75(c)
turns a cosyzygy REPEAT into a proof that `id(_AA) = ∞`, so running the
repeat test on those cases converts "unresolved" into "decided" wherever
it fires — and a decided `id(_AA) = ∞` removes the presentation from
the candidate list outright.

Reuses the stratum enumeration of the P-68 script and the walk of the
(C8) script, so the case list is identical by construction.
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


STRATUM = load("p68_stratum", "p68-radical-cube-zero-subspace-stratum.py")
WALK = load("p68_walk", "p68-cosyzygy-repeat-certificate.py")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quivers", default="C2L,K2R,L2A")
    parser.add_argument("--field-degree", type=int, default=1)
    parser.add_argument("--steps", type=int, default=10)
    parser.add_argument("--walk-cap", type=int, default=400)
    parser.add_argument("--bound", type=int, default=10)
    parser.add_argument("--dimension-cap", type=int, default=400)
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()

    degree = arguments.field_degree
    field = qpa.Field.prime(2) if degree == 1 else qpa.Field.extension(2, degree)
    arithmetic = STRATUM.FiniteField(field, degree)

    started = time.time()
    counts = Counter()
    rows = []
    for name in [n for n in arguments.quivers.split(",") if n]:
        vertices, arrows = STRATUM.QUIVERS[name]
        quiver = qpa.Quiver.indexed(vertices, arrows)
        parent = qpa.PathAlgebra(field, quiver)
        generators = {label: parent.generator(label) for _s, _t, label in arrows}
        block_paths = STRATUM.blocks_of_degree_two(arrows)
        top_paths = STRATUM.paths_of_degree(arrows, 3)
        lattices = [STRATUM.subspaces(len(p), arithmetic) for p in block_paths]
        group = STRATUM.substitution_group(
            arrows, STRATUM.PARALLEL_CLASSES[name], arithmetic
        )
        representatives = STRATUM.orbit_representatives(
            block_paths, lattices, group, arithmetic
        )
        for choice in representatives:
            algebra = STRATUM.build(
                parent, generators, block_paths, choice, arithmetic, top_paths
            )
            verdict, data = WALK.cosyzygy_walk(
                algebra, arguments.steps, arguments.walk_cap
            )
            left = bounded_pd_by_syzygy_termination(
                dual_regular_module(algebra),
                arguments.bound,
                dimension_cap=arguments.dimension_cap,
            )
            counts["cases"] += 1
            counts[f"walk_{verdict}"] += 1
            decided = verdict in ("terminated", "repeat")
            counts["decided_id_left"] += int(decided)
            if verdict == "repeat":
                counts["proved_infinite_by_C8"] += 1
                if left.value is not None:
                    counts["CONTRADICTION"] += 1
            if verdict == "terminated" and left.value is None:
                counts["walk_terminated_but_bounded_test_did_not"] += 1
            rows.append(
                {
                    "quiver": name,
                    "monomial_ideal": STRATUM.is_monomial(
                        block_paths, choice, arithmetic
                    ),
                    "dimension": int(algebra.dimension()),
                    "walk_verdict": verdict,
                    "walk_step": data.get("step"),
                    "walk_dimensions": data.get("dimensions"),
                    "id_left_bounded_test": left.value,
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
            "field": f"GF(2^{degree})",
            "stratum": "P-68 orbit representatives, rad^3 = 0",
            "test": "claim 75(c) cosyzygy repeat, plus the bounded id test",
            "steps": arguments.steps,
            "walk_cap": arguments.walk_cap,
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
