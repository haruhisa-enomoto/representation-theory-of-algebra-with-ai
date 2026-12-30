#!/usr/bin/env python3
"""Search quantum three-loop local algebras for a self-orthogonal pair.

The algebra is the quantum exterior algebra on three generators with its
one-dimensional socle killed:

    L(q1,q2,q3) = k<x,y,z> / (x^2, y^2, z^2,
                              yx - q1*xy, zx - q2*xz, zy - q3*yz,
                              xyz)

It is 7-dimensional, local (one simple), radical-cube-zero with layer
dimensions (1,3,3), and not self-injective.  Since |A| = 1, any basic
self-orthogonal module with two non-isomorphic indecomposable summands
refutes the boundedness conjecture; even one non-projective self-orthogonal
indecomposable would be a striking first.

The torus (x,y,z) -> (ax,by,cz) preserves the relations, so cyclic modules
L/wL for w in a fixed support class form one isomorphism class; candidates
are taken from the discrete support classes and closed under syzygies.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

import qpa

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    SyzygyClosureCheck,
    isomorphism_type_index,
    mutually_orthogonal,
    self_orthogonal_closure,
)


def build_algebra(q1: Fraction, q2: Fraction, q3: Fraction, prime: int):
    field = qpa.Field.rational() if prime == 0 else qpa.Field.prime(prime)
    quiver = qpa.Quiver(["v"], [("v", "v", "x"), ("v", "v", "y"), ("v", "v", "z")])
    parent = qpa.PathAlgebra(field, quiver)
    x, y, z = (parent.generator(n) for n in "xyz")

    def scal(f: Fraction):
        return field.element(f.numerator, f.denominator)

    relations = [
        x * x, y * y, z * z,
        (y * x) - (x * y).scale_left(scal(q1)),
        (z * x) - (x * z).scale_left(scal(q2)),
        (z * y) - (y * z).scale_left(scal(q3)),
        x * y * z,
    ]
    quotient = parent.quotient(relations)
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    return field, quotient, algebra


def gather_candidates(field, quotient, algebra, syzygy_steps: int):
    zoo: list[tuple[str, qpa.MatrixModule]] = []
    projectives = quotient.indecomposable_projectives()
    P = projectives[0]
    zoo.append(("S", quotient.simple_modules()[0]))
    zoo.append(("P", P))
    for inj in quotient.indecomposable_injectives():
        zoo.append(("I", inj))

    assignments = dict(algebra.generator_variable_assignments())
    gx, gy, gz = assignments["x"], assignments["y"], assignments["z"]

    combos = [
        ("x", [(1, gx)]), ("y", [(1, gy)]), ("z", [(1, gz)]),
        ("x+y", [(1, gx), (1, gy)]), ("x+z", [(1, gx), (1, gz)]),
        ("y+z", [(1, gy), (1, gz)]),
        ("x+y+z", [(1, gx), (1, gy), (1, gz)]),
        ("xy", [(1, gx * gy)]), ("xz", [(1, gx * gz)]), ("yz", [(1, gy * gz)]),
        ("xy+xz", [(1, gx * gy), (1, gx * gz)]),
        ("xy+yz", [(1, gx * gy), (1, gy * gz)]),
        ("xz+yz", [(1, gx * gz), (1, gy * gz)]),
        ("xy+xz+yz", [(1, gx * gy), (1, gx * gz), (1, gy * gz)]),
        ("xy-xz", [(1, gx * gy), (-1, gx * gz)]),
        ("xy-yz", [(1, gx * gy), (-1, gy * gz)]),
    ]
    for label, combo in combos:
        image = None
        for numerator, path in combo:
            term = algebra.element_as_indec_projective(path)
            if numerator != 1:
                term = term.scale_left(field.element(numerator, 1))
            image = term if image is None else image.add(term)
        if image is None or image.is_zero:
            continue
        inclusion = P.subrepresentation_inclusion([image])
        sub = inclusion.source
        target = inclusion.cokernel()
        if target is not None and not target.is_zero:
            zoo.append((f"P/{label}", target))
        if sub is not None and not sub.is_zero:
            zoo.append((f"({label})", sub))

    frontier = list(zoo)
    for _ in range(syzygy_steps):
        new_frontier = []
        for label, module in frontier:
            syz = module.first_syzygy()
            if syz.is_zero:
                continue
            for j, part in enumerate(syz.decompose()):
                new_frontier.append((f"O({label})#{j}", part))
        zoo.extend(new_frontier)
        frontier = new_frontier

    unique: list[tuple[str, qpa.MatrixModule]] = []
    kept: list[qpa.MatrixModule] = []
    for label, module in zoo:
        if module.is_zero:
            continue
        if isomorphism_type_index(kept, module) is None:
            kept.append(module)
            unique.append((label, module))
    return unique


def run_algebra(qs, prime, type_bound, syzygy_steps, dimension_bound) -> dict:
    q1, q2, q3 = qs
    field, quotient, algebra = build_algebra(q1, q2, q3, prime)
    started = time.perf_counter()
    dim = int(quotient.dimension())
    selfinj = algebra.is_selfinjective_algebra()
    candidates = gather_candidates(field, quotient, algebra, syzygy_steps)

    closures: dict[int, SyzygyClosureCheck] = {}
    unresolved = []
    detail = []
    for index, (label, module) in enumerate(candidates):
        print(
            f"  [{index+1}/{len(candidates)}] {label} {tuple(module.dimension_vector)}",
            file=sys.stderr,
            flush=True,
        )
        closure = self_orthogonal_closure(module, type_bound, dimension_bound)
        entry = {
            "index": index,
            "label": label,
            "dimension": module.dimension,
            "status": closure.status,
        }
        if closure.status == "certified":
            closures[index] = closure
        elif closure.status == "unresolved":
            unresolved.append(entry)
        detail.append(entry)

    certified = sorted(closures)
    pairs = set()
    for a, b in itertools.combinations(certified, 2):
        if mutually_orthogonal(
            candidates[a][1], closures[a], candidates[b][1], closures[b]
        ):
            pairs.add((a, b))
    return {
        "family": f"L({q1},{q2},{q3})",
        "field": "QQ" if prime == 0 else f"GF({prime})",
        "algebra_dimension": dim,
        "selfinjective": selfinj,
        "candidates": len(candidates),
        "self_orthogonal": len(certified),
        "self_orthogonal_labels": [
            [i, candidates[i][0], candidates[i][1].dimension] for i in certified
        ],
        "unresolved": unresolved,
        "compatible_pairs": sorted(pairs),
        "pair_labels": [[candidates[a][0], candidates[b][0]] for a, b in sorted(pairs)],
        "candidate_detail": detail,
        "seconds": round(time.perf_counter() - started, 3),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--parameters",
        type=str,
        default="1,1,1;2,3,5;2,2,2",
        help="semicolon-separated q1,q2,q3 triples (fractions allowed)",
    )
    parser.add_argument("--prime", type=int, default=101, help="0 means QQ")
    parser.add_argument("--syzygy-type-bound", type=int, default=40)
    parser.add_argument("--syzygy-steps", type=int, default=2)
    parser.add_argument("--syzygy-dimension-bound", type=int, default=80)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    results = []
    for chunk in args.parameters.split(";"):
        qs = tuple(Fraction(part) for part in chunk.split(","))
        result = run_algebra(
            qs, args.prime, args.syzygy_type_bound, args.syzygy_steps,
            args.syzygy_dimension_bound,
        )
        results.append(result)
        print(
            f"{result['family']} dim={result['algebra_dimension']}"
            f" selfinj={result['selfinjective']}"
            f" candidates={result['candidates']}"
            f" self-orth={result['self_orthogonal']}"
            f" PAIRS={len(result['compatible_pairs'])}"
            f" unresolved={len(result['unresolved'])}"
            f" [{result['seconds']}s]",
            flush=True,
        )
    payload = {"engine": "qpa-rust Python binding", "side": "right", "results": results}
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
