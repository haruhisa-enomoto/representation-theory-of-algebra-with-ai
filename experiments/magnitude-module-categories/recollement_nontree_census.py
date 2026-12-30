"""Non-tree stratum for recollement superadditivity and local monotonicity.

Two families of representation-finite algebras with commutativity relations
or oriented cycles:

* incidence algebras of all posets with at most ``--poset-size`` points whose
  incidence algebra is representation-finite (certified by uncapped-style
  knitting with a generous cap; posets whose knitting hits the cap are
  skipped and counted);
* trivial extensions ``T(kQ)`` of Dynkin path algebras (self-injective,
  non-directed), built by QPA.

For every idempotent ``e`` the script tests

    (RS)  sigma(A) >= sigma(eAe) + sigma(A/AeA),
    (LM)  Delta_x(A) >= Delta_x(fAf)  for x in f, |f| >= 2,

with ``sigma = 2(N - n) - a`` from uncapped QPA knitting.  ``eAe`` and
``A/AeA`` come from QPA's ``QuiverAlgebraOfeAe`` and ``QuiverAlgebraOfAmodAeA``.
"""

from __future__ import annotations

import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
import time

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.ar_knitting_qpa import (  # noqa: E402
    isomorphism_class_index,
    knit_indecomposables,
)
from lib.incidence_posets import unlabeled_posets  # noqa: E402


def engine(algebra):
    if isinstance(algebra, qpa.QuiverAlgebra):
        return algebra.path_algebra or algebra.quotient_algebra
    return algebra


def wrap(algebra):
    if isinstance(algebra, qpa.QuiverAlgebra):
        return algebra
    if isinstance(algebra, qpa.PathAlgebra):
        return qpa.QuiverAlgebra.from_path_algebra(algebra)
    return qpa.QuiverAlgebra.from_quotient_algebra(algebra)


def starting_maps(module):
    try:
        return module.irreducible_morphisms_starting_in()
    except qpa.InvalidInputError as error:
        if "decompose a zero map source" in str(error):
            return []
        raise


def surplus(algebra, cap=None):
    """Return (sigma, rank, N) or None when the cap is hit."""

    eng = engine(algebra)
    result = knit_indecomposables(eng, cap=cap)
    if not result.exhausted:
        return None
    modules = list(result.modules)
    arrow_count = 0
    for module in modules:
        for mapping in starting_maps(module):
            if isomorphism_class_index(modules, mapping.range) is None:
                raise RuntimeError("irreducible target absent from knitted component")
            arrow_count += 1
    rank = len(eng.simple_modules())
    return 2 * (len(modules) - rank) - arrow_count, rank, len(modules)


def obviously_infinite(up):
    """Induced crown (2+2 with all four relations) or a four-antichain with a
    common upper or lower bound: their incidence algebras are hereditary of
    Euclidean type A~_3 or D~_4, and eAe of a representation-finite algebra is
    representation-finite."""

    n = len(up)

    def leq(i, j):
        return bool(up[i] >> j & 1)

    def comparable(i, j):
        return leq(i, j) or leq(j, i)

    for quad in combinations(range(n), 4):
        for lows in combinations(quad, 2):
            highs = tuple(v for v in quad if v not in lows)
            if (
                not comparable(*lows)
                and not comparable(*highs)
                and all(leq(a, b) for a in lows for b in highs)
            ):
                return True
        if all(not comparable(a, b) for a, b in combinations(quad, 2)):
            for v in range(n):
                if v in quad:
                    continue
                if all(leq(a, v) for a in quad) or all(leq(v, a) for a in quad):
                    return True
    return False


def incidence_algebra(field, up):
    n = len(up)

    def leq(i, j):
        return bool(up[i] >> j & 1)

    covers = [
        (i, j)
        for i in range(n)
        for j in range(n)
        if i != j and leq(i, j) and not any(k not in (i, j) and leq(i, k) and leq(k, j) for k in range(n))
    ]
    quiver = qpa.Quiver([f"v{i}" for i in range(n)], [(f"v{i}", f"v{j}", f"a{i}_{j}") for i, j in covers])
    parent = qpa.PathAlgebra(field, quiver)
    outgoing = {}
    for i, j in covers:
        outgoing.setdefault(i, []).append(j)
    paths = {}

    def extend(start, vertex, labels):
        for target in outgoing.get(vertex, []):
            extended = (*labels, f"a{vertex}_{target}")
            paths.setdefault((start, target), []).append(extended)
            extend(start, target, extended)

    for i in range(n):
        extend(i, i, ())

    def element(labels):
        value = parent.generator(labels[0])
        for label in labels[1:]:
            value = value * parent.generator(label)
        return value

    relations = []
    for key, plist in paths.items():
        for other in plist[1:]:
            relations.append(element(plist[0]) - element(other))
    return parent.quotient(relations) if relations else parent


def subalgebra(wrapper, subset):
    """eAe up to opposite, as End(bigoplus_{i in e} P_i) via QPA."""

    projectives = engine(wrapper).indecomposable_projectives()
    result = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        [projectives[position] for position in subset]
    )
    if result.relations_may_be_incomplete:
        raise RuntimeError("QPA endomorphism relations may be incomplete")
    return result.algebra


def quotient(wrapper, subset):
    return wrapper.quiver_algebra_of_a_mod_aea([position + 1 for position in subset])


def test_algebra(wrapper, label, totals, rs_dist, lm_dist, failures):
    base = surplus(wrapper)
    if base is None:
        raise RuntimeError(f"{label}: base algebra did not exhaust")
    sigma, rank, count = base
    totals["algebras"] += 1
    totals["indecomposables"] += count
    vertices = list(range(rank))
    sigma_sub = {}
    sigma_quo = {}
    for size in range(1, rank):
        for subset in combinations(vertices, size):
            sub = subalgebra(wrapper, subset)
            quo = quotient(wrapper, subset)
            s_sub = surplus(sub)
            s_quo = surplus(quo)
            if s_sub is None or s_quo is None:
                raise RuntimeError(f"{label}: eAe or A/AeA did not exhaust for {subset}")
            if s_sub[1] != size or s_quo[1] != rank - size:
                raise RuntimeError(f"{label}: rank mismatch for {subset}")
            sigma_sub[subset] = s_sub[0]
            sigma_quo[subset] = s_quo[0]
            defect = sigma - s_sub[0] - s_quo[0]
            totals["rs_tests"] += 1
            rs_dist[defect] += 1
            if defect < 0:
                failures.append((label, "RS", subset, sigma, s_sub[0], s_quo[0]))
    sigma_sub[tuple(vertices)] = sigma
    # local monotonicity
    for size in range(2, rank + 1):
        for subset in combinations(vertices, size):
            s_f = sigma_sub[subset]
            if size == rank:
                sub_wrapper = wrapper
            else:
                sub_wrapper = subalgebra(wrapper, subset)
            for position, x in enumerate(subset):
                rest = tuple(v for v in subset if v != x)
                delta_big = sigma - sigma_quo[(x,)]
                s_rest_in_quotient = surplus(quotient(sub_wrapper, (position,)))
                if s_rest_in_quotient is None:
                    raise RuntimeError(f"{label}: fAf/(x) did not exhaust")
                delta_small = s_f - s_rest_in_quotient[0]
                totals["lm_tests"] += 1
                lm_dist[delta_big - delta_small] += 1
                if delta_big < delta_small:
                    failures.append((label, "LM", subset, x, delta_big, delta_small))
    return sigma, rank, count


DYNKIN = {
    "A3": (["1", "2", "3"], [("1", "2", "a"), ("2", "3", "b")]),
    "A4": (["1", "2", "3", "4"], [("1", "2", "a"), ("2", "3", "b"), ("3", "4", "c")]),
    "D4": (["1", "2", "3", "4"], [("1", "3", "a"), ("2", "3", "b"), ("3", "4", "c")]),
    "D5": (["1", "2", "3", "4", "5"], [("1", "3", "a"), ("2", "3", "b"), ("3", "4", "c"), ("4", "5", "d")]),
    "E6": (["1", "2", "3", "4", "5", "6"], [("1", "2", "a"), ("2", "3", "b"), ("3", "4", "c"), ("4", "5", "d"), ("3", "6", "e")]),
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--poset-size", type=int, default=5)
    parser.add_argument("--cap", type=int, default=400)
    parser.add_argument("--field", choices=["gf2", "rational"], default="gf2")
    parser.add_argument("--trivial-extensions", nargs="*", default=["A3", "A4", "D4"])
    parser.add_argument("--min-size", type=int, default=1)
    parser.add_argument("--chunk", type=str, default=None, help="k/m: process posets with index = k mod m")
    args = parser.parse_args()
    field = qpa.Field.prime(2) if args.field == "gf2" else qpa.Field.rational()
    totals = Counter()
    rs_dist = Counter()
    lm_dist = Counter()
    failures = []
    started = time.time()
    poset_stats = Counter()
    chunk = None
    if args.chunk:
        k, m = (int(v) for v in args.chunk.split("/"))
        chunk = (k, m)
    for size in range(args.min_size, args.poset_size + 1):
        for index, up in enumerate(unlabeled_posets(size)):
            if chunk and index % chunk[1] != chunk[0]:
                continue
            if obviously_infinite(up):
                poset_stats[f"size{size}_prefiltered"] += 1
                continue
            algebra = incidence_algebra(field, up)
            probe = surplus(algebra, cap=args.cap)
            if probe is None:
                poset_stats[f"size{size}_uncertified"] += 1
                continue
            poset_stats[f"size{size}_finite"] += 1
            test_algebra(wrap(algebra), f"poset{size}:{up}", totals, rs_dist, lm_dist, failures)
        print(
            f"posets of size {size} done, elapsed {time.time() - started:.0f}s, {dict(poset_stats)}, "
            f"totals {dict(totals)}",
            flush=True,
        )
    for name in args.trivial_extensions:
        vertices, arrows = DYNKIN[name]
        path_algebra = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
        trivial = qpa.QuiverAlgebra.from_path_algebra(path_algebra).trivial_extension()
        if trivial is None:
            raise RuntimeError(f"trivial extension of {name} failed")
        sigma, rank, count = test_algebra(trivial, f"T(k{name})", totals, rs_dist, lm_dist, failures)
        print(f"T(k{name}): N={count} rank={rank} sigma={sigma}; totals {dict(totals)}", flush=True)
    print("poset_stats", dict(poset_stats))
    print("totals", dict(totals))
    print("rs_defect_distribution", sorted(rs_dist.items()))
    print("lm_distribution", sorted(lm_dist.items()))
    print("failures", failures[:20])
    print(f"elapsed {time.time() - started:.0f}s")


if __name__ == "__main__":
    main()
