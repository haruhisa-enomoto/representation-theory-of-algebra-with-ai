#!/usr/bin/env python3
"""P-76: the Loewy-4 stratum with a FREE degree-three part of the ideal.

Every stratum this thread has run used `I = V + rad^L` with `V` in the
degree-two span. That fixes the degree-three part of the ideal at the
minimum it must contain, namely `Q_1·V + V·Q_1`. The general GRADED
ideal of Loewy length 4 is

    I  =  V  +  W  +  rad^4,      V ⊆ (kQ)_2,  W ⊆ (kQ)_3,
                                  W ⊇ Q_1·V + V·Q_1,

and `W` strictly larger than the forced part has never been searched.

Scope. Only the quivers that survive every pruning row of the
certificate sheet: strongly connected (claim 82), with parallel paths
(claim 82(b)), at least two vertices (claim 73(b)). On two vertices
those are `C2L` and `K2R`.

Symmetry. A GRADED change of generators replaces each arrow by an
invertible linear combination of the arrows parallel to it, so the group
is the product of the `GL` of each parallel class — over `GF(2)`,
trivial for `C2L` and `GL_2(F_2)` of order 6 for `K2R`. Degree-raising
substitutions are NOT graded and would leave this stratum, so they are
not used; the count is therefore an upper bound for the number of
distinct graded algebras, which is the safe direction.

`--count-only` reports the stratum size with no homological computation,
so the cost can be estimated before the run.
"""

from __future__ import annotations

import argparse
import importlib.util
import itertools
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
from lib.graded_euler import graded_euler_obstruction  # noqa: E402


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


STRATUM = load("p68_stratum", "p68-radical-cube-zero-subspace-stratum.py")
PRUNE = load("p75_prune", "p75-simple-injective-dimension-prune.py")
CHI = load("p38_chi", "chi-integrality-certificates-census.py")

FIELD = qpa.Field.prime(2)

# only the quivers that survive the pruning rows
QUIVERS = {
    "C2L": (2, [(1, 2, "a"), (2, 1, "b"), (1, 1, "x")]),
    "K2R": (2, [(1, 2, "a"), (1, 2, "c"), (2, 1, "b")]),
}
PARALLEL_CLASSES = {"C2L": [["a"], ["b"], ["x"]], "K2R": [["a", "c"], ["b"]]}


def paths_by_block(arrows, degree):
    """Paths of the given degree, grouped by (source, target)."""

    words = STRATUM.paths_of_degree(arrows, degree)
    grouped = {}
    for source, target, labels in words:
        grouped.setdefault((source, target), []).append(labels)
    return [(key, grouped[key]) for key in sorted(grouped)]


def bitmask_subspaces(size):
    """Every `GF(2)`-subspace of `GF(2)^size`, as a frozenset of vectors."""

    vectors = list(itertools.product((0, 1), repeat=size))
    seen = {}
    for count in range(size + 1):
        for basis in itertools.combinations([v for v in vectors if any(v)], count):
            span = {tuple([0] * size)}
            for vector in basis:
                span |= {
                    tuple((a + b) % 2 for a, b in zip(vector, element))
                    for element in span
                }
            seen.setdefault(frozenset(span), list(basis))
    return [(frozenset(span), basis) for span, basis in seen.items()]


def forced_degree_three(arrows, blocks_two, blocks_three, choice):
    """`Q_1·V + V·Q_1`, as a set of degree-three vectors per block."""

    index = {}
    for position, (key, words) in enumerate(blocks_three):
        for offset, labels in enumerate(words):
            index[labels] = (position, offset)
    sizes = [len(words) for _key, words in blocks_three]
    generated = [set() for _ in blocks_three]
    ends = {label: (source, target) for source, target, label in arrows}
    for (key, words), (_span, basis) in zip(blocks_two, choice):
        for vector in basis:
            chosen = [labels for labels, bit in zip(words, vector) if bit]
            for label in ends:
                source, target = ends[label]
                # left multiplication by the arrow
                if target == key[0]:
                    hits = [index[(label,) + labels] for labels in chosen]
                    generated[hits[0][0]].add(
                        tuple(
                            1 if (hits[0][0], offset) in hits else 0
                            for offset in range(sizes[hits[0][0]])
                        )
                    )
                # right multiplication by the arrow
                if source == key[1]:
                    hits = [index[labels + (label,)] for labels in chosen]
                    generated[hits[0][0]].add(
                        tuple(
                            1 if (hits[0][0], offset) in hits else 0
                            for offset in range(sizes[hits[0][0]])
                        )
                    )
    spans = []
    for size, vectors in zip(sizes, generated):
        span = {tuple([0] * size)}
        for vector in vectors:
            span |= {
                tuple((a + b) % 2 for a, b in zip(vector, element)) for element in span
            }
        spans.append(span)
    return spans


def is_monomial_choice(choice):
    """A block subspace is monomial when it is spanned by coordinate vectors."""

    for _span, basis in choice:
        for vector in basis:
            if sum(vector) > 1:
                return False
    return True


def build_algebra(parent, generators, blocks_two, choice_two, blocks_three, choice_three, arrows):
    def element(labels):
        value = generators[labels[0]]
        for label in labels[1:]:
            value = value * generators[label]
        return value

    ideal = []
    for (key, words), (_span, basis) in zip(blocks_two, choice_two):
        for vector in basis:
            chosen = [labels for labels, bit in zip(words, vector) if bit]
            value = element(chosen[0])
            for labels in chosen[1:]:
                value = value + element(labels)
            ideal.append(value)
    for (key, words), (_span, basis) in zip(blocks_three, choice_three):
        for vector in basis:
            chosen = [labels for labels, bit in zip(words, vector) if bit]
            value = element(chosen[0])
            for labels in chosen[1:]:
                value = value + element(labels)
            ideal.append(value)
    for _source, _target, labels in STRATUM.paths_of_degree(arrows, 4):
        ideal.append(element(labels))
    return parent.quotient(ideal)


def cartan_from_choices(vertices, arrows, blocks_two, choice_two, blocks_three, choice_three):
    """Cartan matrix from the two surviving graded path layers.

    Rows and columns follow the convention of the P-38 Cartan--Euler
    certificate: a path from ``source`` to ``target`` contributes to
    ``C[source-1][target-1]``. Since the ideal is homogeneous and contains
    every path of degree four, each block contributes its path-space
    dimension minus the dimension of the chosen relation subspace.
    """

    cartan = [[int(i == j) for j in range(vertices)] for i in range(vertices)]
    for source, target, _label in arrows:
        cartan[source - 1][target - 1] += 1
    for blocks, choice in ((blocks_two, choice_two), (blocks_three, choice_three)):
        for ((source, target), words), (span, _basis) in zip(blocks, choice):
            rank = len(span).bit_length() - 1
            assert 1 << rank == len(span)
            cartan[source - 1][target - 1] += len(words) - rank
    return cartan


def _json_solution(solution):
    if solution is None:
        return None
    return [int(value) if value.denominator == 1 else str(value) for value in solution]


def cartan_integrality_report(cartan):
    """Apply claims 42 and 44's integral and sign obstructions on both sides."""

    size = len(cartan)
    transpose = [[cartan[j][i] for j in range(size)] for i in range(size)]
    row_sums = [sum(row) for row in cartan]
    column_sums = [sum(cartan[j][i] for j in range(size)) for i in range(size)]
    left_integral = CHI._solvable_check(transpose, row_sums)
    right_integral = CHI._solvable_check(cartan, column_sums)
    left_solution = CHI.rational_solution(transpose, row_sums)
    right_solution = CHI.rational_solution(cartan, column_sums)
    left_sign_obstructed = (
        left_integral
        and left_solution is not None
        and all(value <= 0 for value in left_solution)
    )
    right_sign_obstructed = (
        right_integral
        and right_solution is not None
        and all(value <= 0 for value in right_solution)
    )
    left_possible = left_integral and not left_sign_obstructed
    right_possible = right_integral and not right_sign_obstructed
    return {
        "cartan": cartan,
        "left_integer_system_solvable": left_integral,
        "right_integer_system_solvable": right_integral,
        "left_euler_solution": _json_solution(left_solution),
        "right_euler_solution": _json_solution(right_solution),
        "left_sign_obstructed": left_sign_obstructed,
        "right_sign_obstructed": right_sign_obstructed,
        "left_finite_not_obstructed": left_possible,
        "right_finite_not_obstructed": right_possible,
    }


def relation_basis(blocks, choice):
    """JSON-readable homogeneous relations, block by block."""

    answer = []
    for ((source, target), words), (_span, basis) in zip(blocks, choice):
        answer.append(
            {
                "source": source,
                "target": target,
                "basis": [
                    [list(labels) for labels, bit in zip(words, vector) if bit]
                    for vector in basis
                ],
            }
        )
    return answer


def graded_layers_from_qpa(algebra, vertices):
    """Count degrees and endpoints in QPA's normal path basis."""
    layers = [[[0] * vertices for _ in range(vertices)] for _ in range(4)]
    names = {f"v{i+1}": i for i in range(vertices)}
    basis = algebra.canonical_basis()
    for element in basis:
        path = element.tip_monomial
        assert 0 <= path.length < 4
        layers[path.length][names[path.source]][names[path.target]] += 1
    assert len(basis) == int(algebra.dimension())
    return tuple(tuple(tuple(row) for row in layer) for layer in layers)


def graded_group(name, arrows):
    """Graded changes of generators: `GL` of each parallel class."""

    classes = PARALLEL_CLASSES[name]
    per_class = []
    for members in classes:
        size = len(members)
        matrices = []
        for entries in itertools.product((0, 1), repeat=size * size):
            rows = [entries[i * size : (i + 1) * size] for i in range(size)]
            # invertibility over GF(2) by brute-force rank
            span = {tuple([0] * size)}
            for row in rows:
                span |= {
                    tuple((a + b) % 2 for a, b in zip(row, element))
                    for element in span
                }
            if len(span) == 2**size:
                matrices.append(rows)
        per_class.append((members, matrices))
    group = []
    for combination in itertools.product(*[matrices for _m, matrices in per_class]):
        substitution = {}
        for (members, _matrices), rows in zip(per_class, combination):
            for position, label in enumerate(members):
                substitution[label] = [
                    other for other, bit in zip(members, rows[position]) if bit
                ]
        group.append(substitution)
    return group


def act_on_block(substitution, words, vector):
    """Image of one block vector under a graded substitution, as a set of words."""

    result = Counter()
    for labels, bit in zip(words, vector):
        if not bit:
            continue
        expansions = [[]]
        for label in labels:
            expansions = [
                previous + [replacement]
                for previous in expansions
                for replacement in substitution[label]
            ]
        for expansion in expansions:
            result[tuple(expansion)] += 1
    return {labels for labels, count in result.items() if count % 2}


def act_on_choice(substitution, blocks, choice):
    images = []
    for (key, words), (_span, basis) in zip(blocks, choice):
        size = len(words)
        position = {labels: offset for offset, labels in enumerate(words)}
        vectors = set()
        for vector in basis:
            image = act_on_block(substitution, words, vector)
            vectors.add(tuple(1 if labels in image else 0 for labels in words))
        span = {tuple([0] * size)}
        for vector in vectors:
            span |= {
                tuple((a + b) % 2 for a, b in zip(vector, element)) for element in span
            }
        images.append(frozenset(span))
    return tuple(images)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quivers", default="C2L,K2R")
    parser.add_argument("--bound", type=int, default=6)
    parser.add_argument("--dimension-cap", type=int, default=120)
    parser.add_argument("--count-only", action="store_true")
    parser.add_argument("--graded-euler-only", action="store_true", help="classify exact Laurent Euler obstructions from QPA normal path bases; no syzygy walks")
    parser.add_argument(
        "--cartan-filter",
        choices=("all", "one-sided", "unobstructed"),
        default="all",
        help="restrict QPA tests after the complete Cartan classification",
    )
    parser.add_argument(
        "--candidate-only",
        action="store_true",
        help="on one-sided Cartan targets, compute only the unobstructed dual regular module",
    )
    parser.add_argument("--limit", type=int, default=0, help="pilot: stop after N cases")
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()
    if arguments.graded_euler_only and (arguments.count_only or arguments.candidate_only):
        parser.error("--graded-euler-only is separate from --count-only and --candidate-only")

    started = time.time()
    counts = Counter()
    rows = []
    for name in [q for q in arguments.quivers.split(",") if q]:
        vertices, arrows = QUIVERS[name]
        quiver = qpa.Quiver.indexed(vertices, arrows)
        parent = qpa.PathAlgebra(FIELD, quiver)
        generators = {label: parent.generator(label) for _s, _t, label in arrows}
        blocks_two = paths_by_block(arrows, 2)
        blocks_three = paths_by_block(arrows, 3)
        lattice_two = [bitmask_subspaces(len(words)) for _key, words in blocks_two]
        lattice_three = [bitmask_subspaces(len(words)) for _key, words in blocks_three]
        group = graded_group(name, arrows)
        seen = set()
        for choice_two in itertools.product(*lattice_two):
            forced = forced_degree_three(arrows, blocks_two, blocks_three, choice_two)
            for choice_three in itertools.product(*lattice_three):
                counts[f"{name}:raw"] += 1
                if any(
                    not forced_span <= span
                    for forced_span, (span, _basis) in zip(forced, choice_three)
                ):
                    counts[f"{name}:not_an_ideal"] += 1
                    continue
                if all(
                    len(span) == 2 ** len(words)
                    for (span, _basis), (_key, words) in zip(choice_three, blocks_three)
                ):
                    counts[f"{name}:radical_cube_zero"] += 1
                    continue
                if is_monomial_choice(choice_two) and is_monomial_choice(choice_three):
                    counts[f"{name}:monomial"] += 1
                    continue
                key = None
                duplicate = False
                for substitution in group:
                    image = (
                        act_on_choice(substitution, blocks_two, choice_two),
                        act_on_choice(substitution, blocks_three, choice_three),
                    )
                    if image in seen:
                        duplicate = True
                        break
                    if key is None:
                        key = image
                if duplicate:
                    counts[f"{name}:symmetry_duplicate"] += 1
                    continue
                for substitution in group:
                    seen.add(
                        (
                            act_on_choice(substitution, blocks_two, choice_two),
                            act_on_choice(substitution, blocks_three, choice_three),
                        )
                    )
                counts[f"{name}:orbits"] += 1
                counts["cases"] += 1
                cartan_report = cartan_integrality_report(
                    cartan_from_choices(
                        vertices,
                        arrows,
                        blocks_two,
                        choice_two,
                        blocks_three,
                        choice_three,
                    )
                )
                left_possible = cartan_report["left_finite_not_obstructed"]
                right_possible = cartan_report["right_finite_not_obstructed"]
                if not left_possible and not right_possible:
                    cartan_profile = "both-infinite"
                    counts["cartan_certifies_both_infinite"] += 1
                elif not left_possible:
                    cartan_profile = "left-infinite-only"
                    counts["cartan_certifies_left_infinite_only"] += 1
                elif not right_possible:
                    cartan_profile = "right-infinite-only"
                    counts["cartan_certifies_right_infinite_only"] += 1
                else:
                    cartan_profile = "unobstructed"
                    counts["cartan_no_infinite_side_certificate"] += 1
                if arguments.count_only:
                    continue
                selected = (
                    arguments.cartan_filter == "all"
                    or (
                        arguments.cartan_filter == "one-sided"
                        and cartan_profile in ("left-infinite-only", "right-infinite-only")
                    )
                    or (
                        arguments.cartan_filter == "unobstructed"
                        and cartan_profile == "unobstructed"
                    )
                )
                if not selected:
                    counts["filtered_before_qpa"] += 1
                    continue
                if arguments.limit and counts["tested"] >= arguments.limit:
                    continue
                algebra = build_algebra(
                    parent,
                    generators,
                    blocks_two,
                    choice_two,
                    blocks_three,
                    choice_three,
                    arrows,
                )
                counts["tested"] += 1
                row = {
                    "quiver": name,
                    "dimension": int(algebra.dimension()),
                    "cartan_profile": cartan_profile,
                    "relations_degree_two": relation_basis(blocks_two, choice_two),
                    "relations_degree_three": relation_basis(blocks_three, choice_three),
                    **cartan_report,
                }
                if arguments.graded_euler_only:
                    layers = graded_layers_from_qpa(algebra, vertices)
                    assert [[sum(layer[i][j] for layer in layers) for j in range(vertices)] for i in range(vertices)] == cartan_report["cartan"]
                    graded = graded_euler_obstruction(layers)
                    row["graded_cartan_layers"] = layers
                    row["graded_euler"] = graded
                    sides = (graded["left_finite_not_obstructed"], graded["right_finite_not_obstructed"])
                    profile = { (False, False): "both-infinite", (False, True): "left-infinite-only", (True, False): "right-infinite-only", (True, True): "unobstructed" }[sides]
                    row["graded_euler_profile"] = profile
                    counts[f"graded_euler:{profile}"] += 1
                    if profile == "both-infinite" and cartan_profile != "both-infinite":
                        counts["graded_euler:new_both_infinite_beyond_ordinary_cartan"] += 1
                elif arguments.candidate_only:
                    if cartan_profile not in ("left-infinite-only", "right-infinite-only"):
                        raise ValueError("--candidate-only requires a one-sided Cartan target")
                    if left_possible:
                        left = bounded_pd_by_syzygy_termination(
                            dual_regular_module(algebra),
                            arguments.bound,
                            dimension_cap=arguments.dimension_cap,
                        )
                        row["id_left"] = left.value
                        row["left_run"] = left.to_dict()
                        row["id_right"] = None
                        row["right_run"] = {"stop_reason": "Cartan certificate: infinite"}
                        finite_unobstructed = left.value
                    else:
                        right = bounded_pd_by_syzygy_termination(
                            dual_regular_module(algebra.opposite()),
                            arguments.bound,
                            dimension_cap=arguments.dimension_cap,
                        )
                        row["id_left"] = None
                        row["left_run"] = {"stop_reason": "Cartan certificate: infinite"}
                        row["id_right"] = right.value
                        row["right_run"] = right.to_dict()
                        finite_unobstructed = right.value
                    if finite_unobstructed is not None:
                        counts["COUNTEREXAMPLE_SHAPE"] += 1
                        row["counterexample_shape"] = True
                else:
                    report = PRUNE.test_algebra(
                        algebra, arguments.bound, arguments.dimension_cap
                    )
                    row.update(report)
                    counts["gsc_proved_both_directions"] += int(report["gsc_proved"])
                    counts["excludes_algebra"] += int(report["excludes_algebra"])
                    counts["excludes_opposite"] += int(report["excludes_opposite"])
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
                    assert left.value is None or left_possible
                    assert right.value is None or right_possible
                    if (left.value is None) != (right.value is None):
                        counts["COUNTEREXAMPLE_SHAPE"] += 1
                        row["counterexample_shape"] = True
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
            "stratum": "Loewy 4, graded ideal V + W + rad^4 with W free "
            "above the forced degree-three part, non-monomial, rad^3 != 0",
            "quivers": arguments.quivers,
            "bound": None if arguments.graded_euler_only else arguments.bound,
            "dimension_cap": None if arguments.graded_euler_only else arguments.dimension_cap,
            "count_only": arguments.count_only,
            "graded_euler_only": arguments.graded_euler_only,
            "cartan_filter": arguments.cartan_filter,
            "candidate_only": arguments.candidate_only,
            "limit": arguments.limit,
        },
        "counts": dict(counts),
        "rows": rows,
        "invocation": ["uv", "run", "python", *sys.argv],
        "elapsed_seconds": round(elapsed, 2),
    }
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(dict(counts), indent=2))
    print(f"elapsed {elapsed:.1f}s -> {arguments.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
