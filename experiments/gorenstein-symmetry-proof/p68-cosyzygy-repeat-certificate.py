#!/usr/bin/env python3
"""P-68: how often certificate (C8) fires on the closed GF(2) stratum.

Claim 75(c): over a finite field, if the cosyzygy sequence of the RIGHT
regular module repeats a nonzero module then `id(_AA) = ∞` and the
algebra is not a GSC candidate.  The cosyzygies of `A_A` are the
syzygies of `dual_regular_module(A^op)` up to duality, so the test is
one syzygy walk with an isomorphism check against the modules already
seen.

The script runs (C8) over the same closed stratum as P-56/P-66 — all
seven quivers, every subset of the degree-two paths plus all degree-`L`
paths — and reports how often the certificate fires, how often the
walk instead terminates (`id(_AA) < ∞`), and how often neither happens
within the step budget.
"""

from __future__ import annotations

import argparse
import json
import platform
import time
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
import sys  # noqa: E402

sys.path.insert(0, str(ROOT))
from lib.gorenstein_symmetry_qpa import dual_regular_module  # noqa: E402


FIELD = qpa.Field.prime(2)

QUIVERS = {
    "L1": (1, [(1, 1, "x")]),
    "L2": (1, [(1, 1, "x"), (1, 1, "y")]),
    "C2": (2, [(1, 2, "a"), (2, 1, "b")]),
    "LA": (2, [(1, 1, "x"), (1, 2, "a")]),
    "AL": (2, [(1, 2, "a"), (2, 2, "y")]),
    "C2L": (2, [(1, 2, "a"), (2, 1, "b"), (1, 1, "x")]),
    "C3": (3, [(1, 2, "a"), (2, 3, "b"), (3, 1, "c")]),
}


def paths_of_degree(arrows, degree):
    words = [((s, t, n),) for s, t, n in arrows]
    for _ in range(degree - 1):
        extended = []
        for word in words:
            for arrow in arrows:
                if word[-1][1] == arrow[0]:
                    extended.append(word + (arrow,))
        words = extended
    return [tuple(step[2] for step in word) for word in words]


def product_element(generators, path):
    element = generators[path[0]]
    for name in path[1:]:
        element = element * generators[name]
    return element


def cosyzygy_walk(algebra, steps, dimension_cap):
    """Walk the cosyzygies of `A_A` and look for a repeat.

    Returns (verdict, data) with verdict in
    {"terminated", "repeat", "cap", "budget"}.
    """

    current = dual_regular_module(algebra.opposite())
    seen = [current]
    dimensions = [int(sum(current.dimension_vector))]
    for step in range(1, steps + 1):
        if current.is_projective or current.is_zero:
            return "terminated", {"step": step - 1, "dimensions": dimensions}
        current = current.first_syzygy()
        total = int(sum(current.dimension_vector))
        dimensions.append(total)
        if current.is_zero:
            return "terminated", {"step": step, "dimensions": dimensions}
        if total > dimension_cap:
            return "cap", {"step": step, "dimensions": dimensions}
        for index, earlier in enumerate(seen):
            if int(sum(earlier.dimension_vector)) == total and current.isomorphic_to(
                earlier
            ):
                return "repeat", {
                    "step": step,
                    "matched": index,
                    "dimensions": dimensions,
                }
        seen.append(current)
    return "budget", {"step": steps, "dimensions": dimensions}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--loewy", type=int, default=3)
    parser.add_argument("--steps", type=int, default=10)
    parser.add_argument("--dimension-cap", type=int, default=400)
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()

    started = time.time()
    counts = Counter()
    rows = []
    for name, (vertices, arrows) in QUIVERS.items():
        quiver = qpa.Quiver.indexed(vertices, arrows)
        parent = qpa.PathAlgebra(FIELD, quiver)
        generators = {label: parent.generator(label) for _s, _t, label in arrows}
        degree2 = paths_of_degree(arrows, 2)
        top = paths_of_degree(arrows, arguments.loewy)
        for mask in range(2 ** len(degree2)):
            chosen = [degree2[i] for i in range(len(degree2)) if mask >> i & 1]
            relations = [product_element(generators, path) for path in chosen]
            relations += [product_element(generators, path) for path in top]
            if not relations:
                continue
            algebra = parent.quotient(relations)
            verdict, data = cosyzygy_walk(
                algebra, arguments.steps, arguments.dimension_cap
            )
            counts["presentations"] += 1
            counts[verdict] += 1
            rows.append(
                {
                    "quiver": name,
                    "mask": mask,
                    "verdict": verdict,
                    **data,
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
            "loewy_length": arguments.loewy,
            "quivers": list(QUIVERS),
            "ideal": "every subset of the degree-two paths plus all degree-L paths",
            "test": "claim 75(c), certificate (C8): a nonzero cosyzygy repeat",
            "steps": arguments.steps,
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
