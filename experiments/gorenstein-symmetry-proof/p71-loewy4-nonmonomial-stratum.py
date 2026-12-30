#!/usr/bin/env python3
"""P-71: the Loewy-4 NON-MONOMIAL stratum, the first uncovered region.

Everything the thread has searched so far sits inside a region that is
already closed by a theorem:

- monomial ideals: `findim < ∞` (Green--Kirkman--Kuzmanovich), hence GSC
  by claim 63(d) — this covers the whole P-56/P-66/P-68-(C8) stratum,
  whose ideals are subsets of paths;
- `rad³ = 0`: `findim < ∞` (Igusa--Todorov, recorded in the sibling
  ledger), hence GSC — this covers all of P-68/P-69;
- local algebras: claim 73(b).

So the edge is: at least two vertices, Loewy length exactly 4, ideal NOT
monomial. This script searches exactly that region over `GF(2)`.

Presentations: `I = V + rad⁴` with `V` a subspace of the degree-two
span, the same subspace lattice and the same change-of-generators
reduction as P-68, keeping only the representatives whose ideal is
non-monomial and whose `rad³` is nonzero (otherwise the case is a P-68
case). Certificate chain per algebra, cheapest first:

1. left Kasch (claim 73(f)) — one socle computation, prunes outright;
2. (C8) cosyzygy repeat (claim 75(c)) — proves `id(_AA) = ∞`;
3. bounded `id` on both sides — the counterexample shape;
4. (C9) biduality of `Ω^n S` (claim 58(4)) when `id(_AA) = n < ∞`.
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
BIDUAL = load("p70_bidual", "p70-reflexivity-of-the-finite-test-modules.py")

FIELD = qpa.Field.prime(2)


def is_left_kasch(algebra):
    """Every simple LEFT module embeds in `_AA` (claim 73(f) prunes these)."""

    opposite = algebra.opposite()
    regular = qpa.MatrixModule.direct_sum(opposite.indecomposable_projectives())
    socle = regular.socle()
    return all(int(value) > 0 for value in socle.dimension_vector)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quivers", default="C2L,K2R,L2A")
    parser.add_argument("--bound", type=int, default=8)
    parser.add_argument("--dimension-cap", type=int, default=300)
    parser.add_argument("--walk-steps", type=int, default=8)
    parser.add_argument("--walk-cap", type=int, default=300)
    parser.add_argument("--escalate-bound", type=int, default=20)
    parser.add_argument("--escalate-cap", type=int, default=4000)
    parser.add_argument("--extra-syzygies", type=int, default=2)
    parser.add_argument("--limit", type=int, default=0, help="stop after N cases")
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()

    arithmetic = STRATUM.FiniteField(FIELD, 1)
    started = time.time()
    counts = Counter()
    rows = []
    candidates = []
    for name in [q for q in arguments.quivers.split(",") if q]:
        vertices, arrows = STRATUM.QUIVERS[name]
        quiver = qpa.Quiver.indexed(vertices, arrows)
        parent = qpa.PathAlgebra(FIELD, quiver)
        generators = {label: parent.generator(label) for _s, _t, label in arrows}
        block_paths = STRATUM.blocks_of_degree_two(arrows)
        degree3 = STRATUM.paths_of_degree(arrows, 3)
        degree4 = STRATUM.paths_of_degree(arrows, 4)
        lattices = [STRATUM.subspaces(len(p), arithmetic) for p in block_paths]
        group = STRATUM.substitution_group(
            arrows, STRATUM.PARALLEL_CLASSES[name], arithmetic
        )
        representatives = STRATUM.orbit_representatives(
            block_paths, lattices, group, arithmetic
        )
        for order, choice in enumerate(representatives):
            counts["orbits"] += 1
            if STRATUM.is_monomial(block_paths, choice, arithmetic):
                counts["skipped_monomial"] += 1
                continue
            loewy3 = STRATUM.build(
                parent, generators, block_paths, choice, arithmetic, degree3
            )
            algebra = STRATUM.build(
                parent, generators, block_paths, choice, arithmetic, degree4
            )
            if int(algebra.dimension()) == int(loewy3.dimension()):
                counts["skipped_radical_cube_zero"] += 1
                continue
            counts["cases"] += 1
            if arguments.limit and counts["cases"] > arguments.limit:
                counts["cases"] -= 1
                break
            row = {
                "quiver": name,
                "orbit": order,
                "dimension": int(algebra.dimension()),
            }
            if is_left_kasch(algebra):
                counts["pruned_left_kasch"] += 1
                row["verdict"] = "left_kasch"
                rows.append(row)
                continue
            verdict, data = WALK.cosyzygy_walk(
                algebra, arguments.walk_steps, arguments.walk_cap
            )
            row["walk"] = {"verdict": verdict, "step": data.get("step")}
            if verdict == "repeat":
                counts["proved_id_left_infinite_by_C8"] += 1
                row["verdict"] = "id_left_infinite"
                rows.append(row)
                continue
            left = bounded_pd_by_syzygy_termination(
                dual_regular_module(algebra),
                arguments.bound,
                dimension_cap=arguments.dimension_cap,
            )
            right = bounded_pd_by_syzygy_termination(
                dual_regular_module(algebra.opposite()),
                arguments.bound,
                dimension_cap=arguments.dimension_cap,
            )
            row["id_left"] = left.value
            row["id_right"] = right.value
            if left.value is not None and right.value is not None:
                counts["both_finite"] += 1
                row["verdict"] = "gorenstein"
            elif left.value is None and right.value is None:
                counts["neither_resolved"] += 1
                row["verdict"] = "undecided"
            else:
                counts["asymmetric_at_bound"] += 1
                row["verdict"] = "CANDIDATE"
                unresolved = algebra if right.value is None else algebra.opposite()
                rerun = bounded_pd_by_syzygy_termination(
                    dual_regular_module(unresolved),
                    arguments.escalate_bound,
                    dimension_cap=arguments.escalate_cap,
                )
                row["escalated"] = rerun.to_dict()
                if rerun.value is None:
                    candidates.append(row)
            if left.value is not None:
                report = BIDUAL.test_algebra(
                    algebra,
                    arguments.bound,
                    arguments.dimension_cap,
                    arguments.extra_syzygies,
                )
                row["c9"] = report["status"]
                counts[f"c9_{report['status']}"] += 1
                if report["status"] == "REFUTES_GSC":
                    row["c9_detail"] = report["simples"]
                    candidates.append(row)
            rows.append(row)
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
            "stratum": "Loewy length 4, non-monomial ideal V + rad^4, two vertices",
            "why": "monomial and rad^3 = 0 are both closed by findim theorems",
            "bound": arguments.bound,
            "dimension_cap": arguments.dimension_cap,
            "walk_steps": arguments.walk_steps,
            "walk_cap": arguments.walk_cap,
            "escalate_bound": arguments.escalate_bound,
            "escalate_cap": arguments.escalate_cap,
        },
        "counts": dict(counts),
        "candidates": candidates,
        "rows": rows,
        "elapsed_seconds": round(elapsed, 2),
    }
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(dict(counts), indent=2))
    print(f"candidates: {len(candidates)}")
    print(f"elapsed {elapsed:.1f}s -> {arguments.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
