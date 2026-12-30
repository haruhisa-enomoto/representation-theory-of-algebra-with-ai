#!/usr/bin/env python3
"""Search quantum-necklace two-vertex algebras for a 3-summand witness.

The algebra ``A(mu,nu)`` has quiver ``a,b: v1 -> v2``, ``c: v2 -> v1`` and
relations

    acac,  bcbc,  acbc - mu*bcac,      caca,  cbcb,  cacb - nu*cbca.

Its corners ``e1 A e1`` and ``e2 A e2`` are quantum exterior algebras in the
loops ``{ac, bc}`` and ``{ca, cb}``.  The algebra has dimension 17, two
simples, and is not self-injective.  Over the rationals with generic
parameters, Ext dimensions take their minimal values, so orthogonality is
most likely here — territory invisible to GF(2) monomial searches.

Module candidates are built structurally (projectives, injectives, simples,
radical layers, cyclic quotients of projectives by principal submodules, and
syzygy closures of all of these), then tested for all-degree pairwise
orthogonality via finite syzygy closures.  A compatible triangle would refute
the boundedness conjecture (Enomoto, arXiv:2301.13498v2).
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


def build_algebra(mu: Fraction, nu: Fraction, prime: int):
    field = qpa.Field.rational() if prime == 0 else qpa.Field.prime(prime)
    quiver = qpa.Quiver(
        ["v1", "v2"],
        [("v1", "v2", "a"), ("v1", "v2", "b"), ("v2", "v1", "c")],
    )
    parent = qpa.PathAlgebra(field, quiver)
    a, b, c = (parent.generator(n) for n in "abc")
    mu_s = field.element(mu.numerator, mu.denominator)
    nu_s = field.element(nu.numerator, nu.denominator)
    relations = [
        a * c * a * c,
        b * c * b * c,
        (a * c * b * c) - (b * c * a * c).scale_left(mu_s),
        c * a * c * a,
        c * b * c * b,
        (c * a * c * b) - (c * b * c * a).scale_left(nu_s),
    ]
    quotient = parent.quotient(relations)
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    return field, quotient, algebra


def principal_submodule_pair(field, algebra, projective, label, combo):
    """The principal submodule and quotient for one generator combination."""
    image = None
    for numerator, path in combo:
        term = algebra.element_as_indec_projective(path)
        if numerator != 1:
            term = term.scale_left(field.element(numerator, 1))
        image = term if image is None else image.add(term)
    if image is None or image.is_zero:
        return []
    inclusion = projective.subrepresentation_inclusion([image])
    out = []
    sub = inclusion.source
    if sub is not None and not sub.is_zero:
        out.append((f"sub:{label}", sub))
    target = inclusion.cokernel()
    if target is not None and not target.is_zero:
        out.append((f"quot:{label}", target))
    return out


def spawn_relatives(label, module):
    """Structural relatives: radical, cosocle-truncation, syzygy parts, AR translates."""
    out = []
    try:
        rad = module.radical()
        if not rad.is_zero and not rad.isomorphic_to(module):
            out.append((f"rad({label})", rad))
    except Exception:
        pass
    try:
        soc_inc = module.socle_inclusion()
        cosoc = soc_inc.cokernel()
        if cosoc is not None and not cosoc.is_zero:
            out.append((f"cosoc({label})", cosoc))
    except Exception:
        pass
    try:
        syz = module.first_syzygy()
        if not syz.is_zero:
            for j, part in enumerate(syz.decompose()):
                out.append((f"O({label})#{j}", part))
    except Exception:
        pass
    try:
        tau = module.d_tr()
        if tau is not None and not tau.is_zero:
            for j, part in enumerate(tau.decompose()):
                out.append((f"tau({label})#{j}", part))
    except Exception:
        pass
    try:
        taum = module.tr_d()
        if taum is not None and not taum.is_zero:
            for j, part in enumerate(taum.decompose()):
                out.append((f"tau-({label})#{j}", part))
    except Exception:
        pass
    return out


def gather_candidates(field, quotient, algebra, syzygy_steps: int, zoo_cap: int = 220):
    zoo: list[tuple[str, qpa.MatrixModule]] = []

    simples = quotient.simple_modules()
    projectives = quotient.indecomposable_projectives()
    injectives = quotient.indecomposable_injectives()
    for i, m in enumerate(simples):
        zoo.append((f"S{i+1}", m))
    for i, m in enumerate(projectives):
        zoo.append((f"P{i+1}", m))
    for i, m in enumerate(injectives):
        zoo.append((f"I{i+1}", m))

    assignments = dict(algebra.generator_variable_assignments())
    ga, gb, gc = assignments["a"], assignments["b"], assignments["c"]

    P1, P2 = projectives[0], projectives[1]
    e1_elements = [
        ("a", [(1, ga)]), ("b", [(1, gb)]),
        ("a-b", [(1, ga), (-1, gb)]), ("a-2b", [(1, ga), (-2, gb)]),
        ("ac", [(1, ga * gc)]), ("bc", [(1, gb * gc)]),
        ("ac-bc", [(1, ga * gc), (-1, gb * gc)]),
        ("ac-2bc", [(1, ga * gc), (-2, gb * gc)]),
        ("aca", [(1, ga * gc * ga)]), ("acb", [(1, ga * gc * gb)]),
        ("bca", [(1, gb * gc * ga)]), ("bcb", [(1, gb * gc * gb)]),
        ("aca-bcb", [(1, ga * gc * ga), (-1, gb * gc * gb)]),
        ("acb-bca", [(1, ga * gc * gb), (-1, gb * gc * ga)]),
        ("acbc", [(1, ga * gc * gb * gc)]),
    ]
    e2_elements = [
        ("ca", [(1, gc * ga)]), ("cb", [(1, gc * gb)]),
        ("ca-cb", [(1, gc * ga), (-1, gc * gb)]),
        ("ca-2cb", [(1, gc * ga), (-2, gc * gb)]),
        ("cac", [(1, gc * ga * gc)]), ("cbc", [(1, gc * gb * gc)]),
        ("cac-cbc", [(1, gc * ga * gc), (-1, gc * gb * gc)]),
        ("cac-2cbc", [(1, gc * ga * gc), (-2, gc * gb * gc)]),
        ("cacb", [(1, gc * ga * gc * gb)]),
    ]
    for label, combo in e1_elements:
        zoo.extend(principal_submodule_pair(field, algebra, P1, f"P1/{label}", combo))
    for label, combo in e2_elements:
        zoo.extend(principal_submodule_pair(field, algebra, P2, f"P2/{label}", combo))

    frontier = list(zoo)
    for _ in range(syzygy_steps):
        new_frontier = []
        for label, module in frontier:
            if len(zoo) + len(new_frontier) > zoo_cap:
                break
            new_frontier.extend(spawn_relatives(label, module))
        zoo.extend(new_frontier)
        frontier = new_frontier

    unique: list[tuple[str, qpa.MatrixModule]] = []
    kept: list[qpa.MatrixModule] = []
    for label, module in zoo:
        if module.is_zero or module.dimension > 40:
            continue
        idx = isomorphism_type_index(kept, module)
        if idx is None:
            kept.append(module)
            unique.append((label, module))
    return unique


def low_degree_orthogonal(left, right, left_tower, right_tower) -> bool:
    """Ext^1..Ext^(k+1) vanish in both directions (necessary condition)."""
    if left.ext1(right).dimension != 0 or right.ext1(left).dimension != 0:
        return False
    for omega in left_tower:
        if not omega.is_zero and omega.ext1(right).dimension != 0:
            return False
    for omega in right_tower:
        if not omega.is_zero and omega.ext1(left).dimension != 0:
            return False
    return True


def run_algebra(mu: Fraction, nu: Fraction, prime: int, type_bound: int, syzygy_steps: int, dimension_bound: int) -> dict:
    field, quotient, algebra = build_algebra(mu, nu, prime)
    started = time.perf_counter()
    candidates = gather_candidates(field, quotient, algebra, syzygy_steps)

    # Phase 1: cheap rigidity filter (Ext^1 and Ext^2 self-vanishing).
    rigid: list[int] = []
    towers: dict[int, list[qpa.MatrixModule]] = {}
    detail = []
    screen_depth = 3
    for index, (label, module) in enumerate(candidates):
        if module.ext1(module).dimension != 0:
            detail.append({"index": index, "label": label,
                           "dimension_vector": list(module.dimension_vector),
                           "status": "not-rigid"})
            continue
        tower = []
        current = module
        ok = True
        for _ in range(screen_depth - 1):
            current = current.first_syzygy()
            if current.is_zero:
                break
            tower.append(current)
            if current.ext1(module).dimension != 0:
                ok = False
                break
        if not ok:
            detail.append({"index": index, "label": label,
                           "dimension_vector": list(module.dimension_vector),
                           "status": "not-screen-rigid"})
            continue
        towers[index] = tower
        rigid.append(index)
        detail.append({"index": index, "label": label,
                       "dimension_vector": list(module.dimension_vector),
                       "status": "screen-rigid"})

    # Phase 2: Ext^{1,2} pairwise compatibility graph on 2-rigid candidates.
    pairs = set()
    for x, y in itertools.combinations(rigid, 2):
        if low_degree_orthogonal(candidates[x][1], candidates[y][1],
                                 towers.get(x, []), towers.get(y, [])):
            pairs.add((x, y))
    triangles_low = [
        (x, y, z)
        for x, y, z in itertools.combinations(rigid, 3)
        if (x, y) in pairs and (x, z) in pairs and (y, z) in pairs
    ]

    # Phase 3: full syzygy-closure certification, only for triangle members.
    involved = sorted({i for t in triangles_low for i in t})
    closures: dict[int, SyzygyClosureCheck] = {}
    for index in involved:
        label, module = candidates[index]
        print(f"  certifying [{index}] {label}", file=sys.stderr, flush=True)
        closures[index] = self_orthogonal_closure(module, type_bound, dimension_bound)
    certified_triangles = []
    unresolved_triangles = []
    for t in triangles_low:
        status = [closures[i].status for i in t]
        if all(s == "certified" for s in status):
            if all(
                mutually_orthogonal(candidates[x][1], closures[x],
                                    candidates[y][1], closures[y])
                for x, y in itertools.combinations(t, 2)
            ):
                certified_triangles.append(t)
        elif "rejected" not in status:
            unresolved_triangles.append({
                "triangle": t,
                "labels": [candidates[i][0] for i in t],
                "status": status,
            })

    return {
        "family": f"A({mu},{nu})",
        "mu": str(mu),
        "nu": str(nu),
        "field": "QQ" if prime == 0 else f"GF({prime})",
        "algebra_dimension": int(quotient.dimension()),
        "candidates": len(candidates),
        "two_rigid": len(rigid),
        "two_rigid_labels": [
            [i, candidates[i][0], list(candidates[i][1].dimension_vector)]
            for i in rigid
        ],
        "low_degree_pairs": sorted(pairs),
        "pair_labels": [
            [candidates[x][0], candidates[y][0]] for x, y in sorted(pairs)
        ],
        "low_degree_triangles": triangles_low,
        "low_degree_triangle_labels": [
            [candidates[i][0] for i in t] for t in triangles_low
        ],
        "certified_triangles": certified_triangles,
        "unresolved_triangles": unresolved_triangles,
        "candidate_detail": detail,
        "seconds": round(time.perf_counter() - started, 3),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--parameters",
        type=str,
        default="1,1;2,3;2,1/2",
        help="semicolon-separated mu,nu pairs (fractions allowed)",
    )
    parser.add_argument("--prime", type=int, default=101, help="0 means QQ")
    parser.add_argument("--syzygy-dimension-bound", type=int, default=80)
    parser.add_argument("--syzygy-type-bound", type=int, default=96)
    parser.add_argument("--syzygy-steps", type=int, default=2)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    results = []
    for chunk in args.parameters.split(";"):
        mu_str, nu_str = chunk.split(",")
        mu, nu = Fraction(mu_str), Fraction(nu_str)
        result = run_algebra(mu, nu, args.prime, args.syzygy_type_bound, args.syzygy_steps, args.syzygy_dimension_bound)
        results.append(result)
        print(
            f"A({mu},{nu}) dim={result['algebra_dimension']}"
            f" candidates={result['candidates']}"
            f" 2-rigid={result['two_rigid']}"
            f" low-pairs={len(result['low_degree_pairs'])}"
            f" low-TRIANGLES={len(result['low_degree_triangles'])}"
            f" certified-TRIANGLES={len(result['certified_triangles'])}"
            f" unresolved-tri={len(result['unresolved_triangles'])}"
            f" [{result['seconds']}s]",
            flush=True,
        )
    payload = {"engine": "qpa-rust Python binding", "side": "right", "results": results}
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
