#!/usr/bin/env python3
"""Sweep small two-vertex GF(2)-algebras that carry a projective-injective.

By claim 8 (`boundedness-counterexample-claude:8`), over a 2-simple
non-self-injective algebra with an indecomposable projective-injective `Q`,
any self-orthogonal pair of non-projective modules (avoiding `Q`) is a
boundedness-conjecture witness.  No prior search filtered hosts by this
property.  This sweep enumerates monomial relation masks on quivers with
two vertices, arrows `a: v1 -> v2`, `b: v2 -> v1`, and optional loops
`x: v1 -> v1`, `y: v2 -> v2`, keeps exactly the algebras that have an
indecomposable projective-injective and are not self-injective, then
enumerates indecomposable modules to a dimension bound, certifies
all-degree self-orthogonality by syzygy closure, and searches compatible
pairs of non-projectives.

Masks: subsets of the length-two paths of the chosen quiver, plus a
radical-power cutoff to guarantee finite dimension.  Exact per-host counts
are reported and streamed.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from pathlib import Path

import qpa

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    mutually_orthogonal,
    self_orthogonal_closure,
)


def path_words(arrows, source, target, length):
    """All arrow-name words of the given length between two vertices."""
    out = []

    def walk(word, vertex):
        if len(word) == length:
            if vertex == target:
                out.append(tuple(word))
            return
        for name, (src, tgt) in arrows.items():
            if src == vertex:
                walk(word + [name], tgt)

    walk([], source)
    return out


def build_algebra(arrows, mask_words, cutoff, field):
    quiver = qpa.Quiver(
        ["v1", "v2"],
        [(src, tgt, name) for name, (src, tgt) in arrows.items()],
    )
    parent = qpa.PathAlgebra(field, quiver)
    gens = {name: parent.generator(name) for name in arrows}

    def element(word):
        el = None
        for name in word:
            el = gens[name] if el is None else el * gens[name]
        return el

    relations = [element(w) for w in mask_words]
    for v in ("v1", "v2"):
        for w in ("v1", "v2"):
            for word in path_words(arrows, v, w, cutoff):
                relations.append(element(word))
    quotient = parent.quotient(relations)
    return quotient


def host_filter(quotient):
    """Return (proj_inj_indices, projectives) if the algebra qualifies."""
    projectives = quotient.indecomposable_projectives()
    proj_inj = [i for i, p in enumerate(projectives) if p.is_injective]
    if not proj_inj or len(proj_inj) == len(projectives):
        return None  # no proj-inj, or self-injective
    return proj_inj, projectives


def run_host(arrows, mask_words, cutoff, max_dim, type_bound, field) -> dict | None:
    try:
        quotient = build_algebra(arrows, mask_words, cutoff, field)
    except Exception:
        return None
    dim = int(quotient.dimension())
    if dim <= 2 or dim > 40:
        return None
    filtered = host_filter(quotient)
    if filtered is None:
        return None
    proj_inj, projectives = filtered
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)

    started = time.perf_counter()
    modules = algebra.all_indec_modules_of_length_at_most(max_dim)
    certified = {}
    for index, module in enumerate(modules):
        closure = self_orthogonal_closure(module, type_bound)
        if closure.status == "certified":
            certified[index] = (module, closure)
    nonproj = [i for i in certified if not certified[i][0].is_projective]
    witness_pairs = []
    order = sorted(certified)
    for i, j in itertools.combinations(order, 2):
        mi, ci = certified[i]
        mj, cj = certified[j]
        if mi.is_projective or mj.is_projective:
            continue
        if mutually_orthogonal(mi, ci, mj, cj):
            witness_pairs.append(
                (list(mi.dimension_vector), list(mj.dimension_vector))
            )
    return {
        "mask": ["".join(w) for w in mask_words],
        "algebra_dimension": dim,
        "proj_inj": proj_inj,
        "indecomposables": len(modules),
        "certified": len(certified),
        "certified_nonprojective": len(nonproj),
        "witness_pairs": witness_pairs,
        "seconds": round(time.perf_counter() - started, 3),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quiver", type=str, default="ab+loop1",
                        choices=["ab+loop1", "ab+loops"])
    parser.add_argument("--cutoff", type=int, default=4)
    parser.add_argument("--max-module-dimension", type=int, default=6)
    parser.add_argument("--syzygy-type-bound", type=int, default=128)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    field = qpa.Field.prime(2)
    if args.quiver == "ab+loop1":
        arrows = {"a": ("v1", "v2"), "b": ("v2", "v1"), "x": ("v1", "v1")}
    else:
        arrows = {"a": ("v1", "v2"), "b": ("v2", "v1"),
                  "x": ("v1", "v1"), "y": ("v2", "v2")}

    quadratic = []
    for v in ("v1", "v2"):
        for w in ("v1", "v2"):
            quadratic.extend(path_words(arrows, v, w, 2))
    print(f"quiver {args.quiver}: {len(quadratic)} quadratic paths,"
          f" {2**len(quadratic)} masks", flush=True)

    results = []
    hosts = 0
    witnesses = 0
    for bits in range(2 ** len(quadratic)):
        mask_words = [w for k, w in enumerate(quadratic) if bits & (1 << k)]
        result = run_host(arrows, mask_words, args.cutoff,
                          args.max_module_dimension,
                          args.syzygy_type_bound, field)
        if result is None:
            continue
        hosts += 1
        results.append(result)
        flag = " *** WITNESS ***" if result["witness_pairs"] else ""
        print(f"mask {bits:04x} [{','.join(result['mask']) or '-'}]"
              f" dim={result['algebra_dimension']}"
              f" indec={result['indecomposables']}"
              f" cert={result['certified']}"
              f" nonproj={result['certified_nonprojective']}"
              f" pairs={len(result['witness_pairs'])}{flag}"
              f" [{result['seconds']}s]", flush=True)
        witnesses += len(result["witness_pairs"])
    print(f"TOTAL hosts with proj-inj: {hosts}; witness pairs: {witnesses}",
          flush=True)
    if args.output:
        args.output.write_text(json.dumps(
            {"engine": "qpa-rust Python binding", "field": "GF(2)",
             "side": "right", "quiver": args.quiver,
             "cutoff": args.cutoff, "results": results},
            indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
