#!/usr/bin/env python3
"""Exact GF(2) sweep of connected forward monomial algebras on n vertices.

Every forward-arrow subset is considered.  For each quiver, every antichain
of paths of length at least two is used as the unique minimal generating set
of a monomial ideal.  Isomorphic presentations are deliberately not removed.
Only non-Auslander algebras can be counterexamples, so Auslander cases are
discarded before the expensive all-submodule purity test.
"""

from __future__ import annotations

import argparse
import importlib.util
import itertools
from pathlib import Path

import qpa

SCRIPT_DIR = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location(
    "acyclic_survivor_purity",
    SCRIPT_DIR / "acyclic-survivor-purity.py",
)
assert _spec is not None and _spec.loader is not None
gate = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gate)


def connected(n: int, arrows: tuple[tuple[int, int], ...]) -> bool:
    seen = {0}
    stack = [0]
    while stack:
        vertex = stack.pop()
        for source, target in arrows:
            if source == vertex and target not in seen:
                seen.add(target)
                stack.append(target)
            if target == vertex and source not in seen:
                seen.add(source)
                stack.append(source)
    return len(seen) == n


def paths(n: int, arrows: tuple[tuple[int, int], ...]) -> list[tuple[int, ...]]:
    latest = [(index,) for index in range(len(arrows))]
    answer = []
    for _length in range(2, n):
        new = []
        for word in latest:
            target = arrows[word[-1]][1]
            for index, (source, _new_target) in enumerate(arrows):
                if source == target:
                    new.append(word + (index,))
        answer.extend(new)
        latest = new
    return answer


def contains(word: tuple[int, ...], subword: tuple[int, ...]) -> bool:
    width = len(subword)
    return any(word[start : start + width] == subword for start in range(len(word) - width + 1))


def relation_antichains(all_paths: list[tuple[int, ...]]):
    for mask in range(1 << len(all_paths)):
        chosen = [all_paths[index] for index in range(len(all_paths)) if mask & (1 << index)]
        if any(
            contains(right, left)
            for index, left in enumerate(chosen)
            for right in chosen[index + 1 :]
        ) or any(
            contains(left, right)
            for index, left in enumerate(chosen)
            for right in chosen[index + 1 :]
        ):
            continue
        yield chosen


def build(n: int, arrows: tuple[tuple[int, int], ...], relations: list[tuple[int, ...]]):
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(
            [f"v{i}" for i in range(n)],
            [
                (f"v{source}", f"v{target}", f"a{index}")
                for index, (source, target) in enumerate(arrows)
            ],
        ),
    )

    def word(indices: tuple[int, ...]):
        value = parent.generator(f"a{indices[0]}")
        for index in indices[1:]:
            value = value * parent.generator(f"a{index}")
        return value

    if not relations:
        return parent
    return parent.quotient([word(relation) for relation in relations])


def expanded_summands(module):
    decomposition = module.decompose_with_multiplicities()
    if decomposition is None:
        return [module]
    return [
        summand
        for summand, multiplicity in zip(
            decomposition.basic_summands,
            decomposition.multiplicities,
            strict=True,
        )
        for _ in range(multiplicity)
    ]


def classify(algebra, dimension_cap: int) -> tuple[str, str]:
    simples = algebra.simple_modules()
    n = len(simples)
    pds = gate.simple_projective_dimensions(algebra, n - 1)
    gldim = max(pds)
    regular = qpa.MatrixModule.direct_sum(algebra.indecomposable_projectives())
    assert regular is not None

    # Purity forces simple perfection.  Here grade is measured independently.
    simple_grades = [gate.grade(simple, regular, gldim) for simple in simples]
    if simple_grades != pds:
        return "SIMPLE_FAIL", f"pd={pds} grade={simple_grades}"

    injectives = algebra.indecomposable_injectives()
    injective_pds = []
    for injective in injectives:
        value = injective.projective_dimension(n - 1)
        if value is None:
            raise RuntimeError("acyclic algebra exceeded the n-1 projective-dimension bound")
        injective_pds.append(value)
    if injective_pds == pds:
        return "AUSLANDER", f"pd={pds}"

    coresolution = regular.injective_resolution()
    terms = []
    for degree in range(gldim + 1):
        term = coresolution.object(-degree - 1)
        if term.is_zero:
            break
        terms.append(term)

    # Run dimension-free obstructions across the entire coresolution before
    # any submodule lattice can hit its cap.  In particular, a large early
    # term must not hide a wrong-grade later term.
    for degree, term in enumerate(terms):
        term_grade = gate.grade(term, regular, gldim)
        if term_grade != degree:
            return "TERM_FAIL", f"degree={degree} grade={term_grade} dim={term.dimension}"
        for summand in expanded_summands(term):
            actual = gate.grade(summand, regular, gldim)
            if actual != degree:
                return (
                    "SUMMAND_FAIL",
                    f"degree={degree} grade={actual} dv={list(summand.dimension_vector)}",
                )

    for degree, term in enumerate(terms):
        summands = expanded_summands(term)
        for summand in summands:
            if summand.dimension <= dimension_cap:
                inclusions = summand.all_submodules().flattened
                for inclusion in inclusions:
                    submodule = inclusion.source
                    if submodule.is_zero:
                        continue
                    actual = gate.grade(submodule, regular, gldim)
                    if actual != degree:
                        return (
                            "SUMMAND_SUBMODULE_FAIL",
                            f"degree={degree} grade={actual} "
                            f"dv={list(submodule.dimension_vector)} "
                            f"host_dim={summand.dimension} "
                            f"host_submodules={len(inclusions)}",
                        )

        # Purity can fail on a genuinely mixed submodule even when every
        # indecomposable summand is pure.  Test pairs before the usually much
        # larger full direct sum.
        for left, right in itertools.combinations(summands, 2):
            pair = qpa.MatrixModule.direct_sum([left, right])
            assert pair is not None
            if pair.dimension > dimension_cap:
                continue
            inclusions = pair.all_submodules().flattened
            for inclusion in inclusions:
                submodule = inclusion.source
                if submodule.is_zero:
                    continue
                actual = gate.grade(submodule, regular, gldim)
                if actual != degree:
                    return (
                        "PAIR_SUBMODULE_FAIL",
                        f"degree={degree} grade={actual} "
                        f"dv={list(submodule.dimension_vector)} "
                        f"pair_dims=({left.dimension},{right.dimension}) "
                        f"pair_submodules={len(inclusions)}",
                    )
        if term.dimension > dimension_cap:
            return "UNENUMERATED", f"degree={degree} dim={term.dimension} cap={dimension_cap}"
        inclusions = term.all_submodules().flattened
        for inclusion in inclusions:
            submodule = inclusion.source
            if submodule.is_zero:
                continue
            actual = gate.grade(submodule, regular, gldim)
            if actual != degree:
                return (
                    "SUBMODULE_FAIL",
                    f"degree={degree} grade={actual} dv={list(submodule.dimension_vector)}",
                )

    return (
        "COUNTEREXAMPLE",
        f"simple_pd={pds} injective_pd={injective_pds} terms={[x.dimension for x in terms]}",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vertices", type=int, default=4)
    parser.add_argument("--dimension-cap", type=int, default=18)
    parser.add_argument("--arrow-mask-start", type=int, default=0)
    parser.add_argument("--arrow-mask-end", type=int)
    parser.add_argument("--progress-every", type=int, default=0)
    args = parser.parse_args()
    n = args.vertices
    possible_arrows = tuple((source, target) for source in range(n) for target in range(source + 1, n))
    counts: dict[str, int] = {}
    tested = 0
    arrow_mask_end = args.arrow_mask_end
    if arrow_mask_end is None:
        arrow_mask_end = 1 << len(possible_arrows)
    for arrow_mask in range(args.arrow_mask_start, arrow_mask_end):
        arrows = tuple(
            arrow for index, arrow in enumerate(possible_arrows) if arrow_mask & (1 << index)
        )
        if not connected(n, arrows):
            continue
        all_paths = paths(n, arrows)
        for relations in relation_antichains(all_paths):
            tested += 1
            try:
                status, detail = classify(build(n, arrows, relations), args.dimension_cap)
            except Exception as error:
                status, detail = "ERROR", f"{type(error).__name__}: {error}"
            counts[status] = counts.get(status, 0) + 1
            if args.progress_every and tested % args.progress_every == 0:
                print(
                    f"PROGRESS tested={tested} arrow_mask={arrow_mask} counts={counts}",
                    flush=True,
                )
            if status in {"COUNTEREXAMPLE", "UNENUMERATED", "ERROR"}:
                print(
                    f"{status} arrows={arrows} relations={relations} {detail}",
                    flush=True,
                )
    print(f"TOTAL {tested} COUNTS {counts}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
