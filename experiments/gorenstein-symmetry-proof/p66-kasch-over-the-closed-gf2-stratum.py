#!/usr/bin/env python3
"""P-66: Kasch status over the closed GF(2) stratum of P-56.

Theorem P65-4, in the engine's own side convention (QPA modules are RIGHT
modules): if every simple right module embeds in `A_A` — `A` is right
Kasch — then every LEFT module of finite projective dimension is
projective, so `id(A_A) < inf` forces `D(A_A)` projective on the left,
i.e. `A_A` injective.

The script therefore computes, for every presentation in the closed
stratum of P-56:

- the socle support of the right regular module, hence the Kasch flag;
- `id(A_A)` up to a bound;
- whether `A_A` is injective;

and checks the implication `Kasch and id < inf  =>  A_A injective`.
It also measures how often the Kasch pruning row fires.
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
from lib.gorenstein_symmetry_qpa import (  # noqa: E402
    bounded_pd_by_syzygy_termination,
    dual_regular_module,
)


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
    """All composable arrow words of the given length, source-to-target."""

    words = [((source, target, name),) for source, target, name in arrows]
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


def analyse(algebra, bound, dimension_cap):
    regular = qpa.MatrixModule.direct_sum(algebra.indecomposable_projectives())
    socle = regular.socle()
    support = [i for i, value in enumerate(socle.dimension_vector) if value > 0]
    kasch = len(support) == len(regular.dimension_vector)
    # id(A_A) through the thread's standard test, as in P-56 and P-59
    run = bounded_pd_by_syzygy_termination(
        dual_regular_module(algebra.opposite()), bound, dimension_cap=dimension_cap
    )
    return {
        "socle_support": support,
        "kasch": kasch,
        "id_regular": run.value,
        "id_stop_reason": run.stop_reason,
        "self_injective": bool(regular.is_injective),
    }


def run(loewy, bound, dimension_cap, quivers, verbose=False):
    started = time.time()
    counts = Counter()
    rows = []
    scope = {}
    for name in quivers:
        vertices, arrows = QUIVERS[name]
        quiver = qpa.Quiver.indexed(vertices, arrows)
        parent = qpa.PathAlgebra(FIELD, quiver)
        generators = {label: parent.generator(label) for _s, _t, label in arrows}
        degree2 = paths_of_degree(arrows, 2)
        top_degree = paths_of_degree(arrows, loewy)
        scope[name] = {"degree2_paths": len(degree2), "masks": 2 ** len(degree2)}
        for mask in range(2 ** len(degree2)):
            chosen = [degree2[i] for i in range(len(degree2)) if mask >> i & 1]
            relations = [product_element(generators, path) for path in chosen]
            relations += [product_element(generators, path) for path in top_degree]
            if not relations:
                continue
            algebra = parent.quotient(relations)
            record = analyse(algebra, bound, dimension_cap)
            record.update({"quiver": name, "loewy": loewy, "mask": mask,
                           "relations": [list(path) for path in chosen]})
            finite_id = record["id_regular"] is not None
            counts["presentations"] += 1
            counts["kasch"] += int(record["kasch"])
            counts["finite_id"] += int(finite_id)
            counts["self_injective"] += int(record["self_injective"])
            if record["kasch"] and finite_id:
                counts["kasch_and_finite_id"] += 1
                if record["self_injective"]:
                    counts["theorem_confirmed"] += 1
                else:
                    counts["THEOREM_FAILURE"] += 1
                    rows.append(record)
            if verbose:
                print(
                    f"[{name} L{loewy} mask={mask}] kasch={record['kasch']} "
                    f"id={record['id_regular']} selfinj={record['self_injective']} "
                    f"{time.time() - started:.1f}s",
                    flush=True,
                )
    return counts, rows, scope, time.time() - started


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--loewy", type=int, default=3)
    parser.add_argument("--bound", type=int, default=8)
    parser.add_argument("--dimension-cap", type=int, default=4096)
    parser.add_argument("--quivers", default=",".join(QUIVERS))
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()

    quivers = [name for name in arguments.quivers.split(",") if name]
    counts, failures, scope, elapsed = run(
        arguments.loewy, arguments.bound, arguments.dimension_cap, quivers,
        arguments.verbose,
    )
    payload = {
        "schema_version": 1,
        "engine": {"package": "qpa-rust", "version": version("qpa-rust"),
                   "python": platform.python_version()},
        "scope": {
            "field": "GF(2)",
            "loewy_length": arguments.loewy,
            "quivers": scope,
            "ideal": "every subset of the degree-two paths plus all degree-L paths",
            "side": "QPA right modules; id_regular is id(A_A)",
            "injective_dimension_bound": arguments.bound,
            "dimension_cap": arguments.dimension_cap,
        },
        "counts": dict(counts),
        "theorem_failures": failures,
        "elapsed_seconds": round(elapsed, 2),
    }
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(dict(counts), indent=2))
    print(f"elapsed {elapsed:.1f}s -> {arguments.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
