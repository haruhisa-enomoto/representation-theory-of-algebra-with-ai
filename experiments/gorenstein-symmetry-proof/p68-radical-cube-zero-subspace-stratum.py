#!/usr/bin/env python3
"""P-68: every `rad^3 = 0` algebra on a small non-local quiver.

Claim 59 closes the monomial algebras, and claim 73(b) closes the local
ones, so the frontier is NON-MONOMIAL and NON-LOCAL.  With `rad^3 = 0`
the admissible ideals on a fixed quiver `Q` are exactly

    I = V + rad^3 ,   V any subspace of the degree-two span,

and the degree-two span splits into `(source, target)` blocks, so the
stratum is the product of the subspace lattices of those blocks.  This
script enumerates that product in full — monomial and non-monomial
alike — and tests GSC on every member.

A member is CLOSED when both `id(_AA)` and `id(A_A)` are determined.
When one side is finite and the other only hit the search bound, the
member is re-run on the unresolved side with a much larger bound before
being reported, since that combination is the counterexample shape.
"""

from __future__ import annotations

import argparse
import itertools
import json
import platform
import time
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


QUIVERS = {
    # 2-cycle with a loop; parallel pair (ab, xx) at 1 -> 1
    "C2L": (2, [(1, 2, "a"), (2, 1, "b"), (1, 1, "x")]),
    # doubled arrow with a return; parallel pairs on both vertices
    "K2R": (2, [(1, 2, "a"), (1, 2, "c"), (2, 1, "b")]),
    # two loops at vertex 1 plus an exit arrow; four parallel paths at 1 -> 1
    "L2A": (2, [(1, 1, "x"), (1, 1, "y"), (1, 2, "a")]),
}

# Change of generators: an automorphism of the path algebra may replace
# each arrow by an invertible linear combination of the arrows PARALLEL
# to it, plus terms of degree >= 2.  Modulo `rad^3` the degree >= 2 part
# acts trivially on the degree-two span, so only the linear part matters
# and the symmetry group is the product of the `GL` of each parallel
# class.  Presentations in one orbit give isomorphic algebras, so the
# stratum is searched on orbit representatives.
PARALLEL_CLASSES = {
    "C2L": [["a"], ["b"], ["x"]],
    "K2R": [["a", "c"], ["b"]],
    "L2A": [["x", "y"], ["a"]],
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
    return [(word[0][0], word[-1][1], tuple(step[2] for step in word)) for word in words]


def blocks_of_degree_two(arrows):
    """Degree-two paths grouped by (source, target)."""

    grouped: dict[tuple[int, int], list[tuple[str, ...]]] = {}
    for source, target, word in paths_of_degree(arrows, 2):
        grouped.setdefault((source, target), []).append(word)
    return [grouped[key] for key in sorted(grouped)]


class FiniteField:
    """`GF(2^d)` on coefficient tuples, matching the engine's basis.

    Elements are polynomial-basis coefficient tuples over `GF(2)`,
    reduced modulo the engine's own Conway polynomial, so
    `to_scalar` agrees with `Field.element_from_coefficients`.
    """

    def __init__(self, field, degree):
        self.field = field
        self.degree = degree
        self.conway = list(field.conway_polynomial) if degree > 1 else [1, 1]
        self.elements = [
            tuple(c) for c in itertools.product(range(2), repeat=degree)
        ]

    def add(self, u, v):
        return tuple((a + b) % 2 for a, b in zip(u, v))

    def mul(self, u, v):
        product = [0] * (2 * self.degree - 1)
        for i, a in enumerate(u):
            if a:
                for j, b in enumerate(v):
                    product[i + j] = (product[i + j] + a * b) % 2
        for k in range(len(product) - 1, self.degree - 1, -1):
            if product[k]:
                shift = k - self.degree
                for i, c in enumerate(self.conway[: self.degree]):
                    product[shift + i] = (product[shift + i] + c) % 2
                product[k] = 0
        return tuple(product[: self.degree])

    def inverse(self, u):
        one = tuple([1] + [0] * (self.degree - 1))
        for candidate in self.elements:
            if self.mul(u, candidate) == one:
                return candidate
        raise ZeroDivisionError("no inverse")

    def to_scalar(self, coefficients):
        if self.degree == 1:
            return self.field.element(coefficients[0])
        return self.field.element_from_coefficients(list(coefficients))


def subspaces(dimension, arithmetic):
    """Every subspace of `k^dimension`, as a generating set of rows."""

    ambient = list(itertools.product(arithmetic.elements, repeat=dimension))

    def span(vectors):
        zero = tuple(tuple([0] * arithmetic.degree) for _ in range(dimension))
        current = {zero}
        changed = True
        while changed:
            changed = False
            for vector in vectors:
                for element in list(current):
                    for coefficient in arithmetic.elements:
                        scaled = tuple(
                            arithmetic.mul(coefficient, entry) for entry in vector
                        )
                        combined = tuple(
                            arithmetic.add(e, s) for e, s in zip(element, scaled)
                        )
                        if combined not in current:
                            current.add(combined)
                            changed = True
        return frozenset(current)

    seen: dict[frozenset, tuple] = {}
    for size in range(dimension + 1):
        for subset in itertools.combinations(ambient, size):
            key = span(subset)
            if key not in seen:
                seen[key] = subset
    return list(seen.values())


def invertible_matrices(size, arithmetic):
    """All invertible `size x size` matrices over the field."""

    rows = list(itertools.product(arithmetic.elements, repeat=size))
    result = []
    for matrix in itertools.product(rows, repeat=size):
        if is_invertible(matrix, arithmetic):
            result.append(matrix)
    return result


def is_invertible(matrix, arithmetic):
    """Gaussian elimination over the field."""

    size = len(matrix)
    rows = [list(row) for row in matrix]
    zero = tuple([0] * arithmetic.degree)
    for column in range(size):
        pivot = next((r for r in range(column, size) if rows[r][column] != zero), None)
        if pivot is None:
            return False
        rows[column], rows[pivot] = rows[pivot], rows[column]
        inverse = arithmetic.inverse(rows[column][column])
        rows[column] = [arithmetic.mul(inverse, value) for value in rows[column]]
        for r in range(size):
            if r != column and rows[r][column] != zero:
                factor = rows[r][column]
                rows[r] = [
                    arithmetic.add(value, arithmetic.mul(factor, base))
                    for value, base in zip(rows[r], rows[column])
                ]
    return True


def substitution_group(arrows, classes, arithmetic):
    """All arrow substitutions, as dicts name -> {name: coefficient}."""

    per_class = []
    for names in classes:
        options = []
        for matrix in invertible_matrices(len(names), arithmetic):
            options.append(
                {names[i]: dict(zip(names, matrix[i])) for i in range(len(names))}
            )
        per_class.append(options)
    group = []
    for choice in itertools.product(*per_class):
        substitution = {}
        for part in choice:
            substitution.update(part)
        group.append(substitution)
    return group


def act_on_block(paths, vector, substitution, arithmetic):
    """Image of a coefficient vector on a block under a substitution."""

    zero = tuple([0] * arithmetic.degree)
    image = {path: zero for path in paths}
    for coefficient, path in zip(vector, paths):
        if not any(coefficient):
            continue
        # expand the substituted product, path is a word of length two
        first, second = path
        for name_a, scalar_a in substitution[first].items():
            if not any(scalar_a):
                continue
            for name_b, scalar_b in substitution[second].items():
                if not any(scalar_b):
                    continue
                word = (name_a, name_b)
                if word not in image:
                    continue
                term = arithmetic.mul(coefficient, arithmetic.mul(scalar_a, scalar_b))
                image[word] = arithmetic.add(image[word], term)
    return tuple(image[path] for path in paths)


def orbit_representatives(block_paths, lattices, group, arithmetic):
    """One representative per orbit of the product of subspace lattices."""

    def span_key(choice):
        key = []
        for paths, rows in zip(block_paths, choice):
            key.append(frozenset(span_of(rows, arithmetic, len(paths))))
        return tuple(key)

    seen = set()
    representatives = []
    for choice in itertools.product(*lattices):
        key = span_key(choice)
        if key in seen:
            continue
        orbit = set()
        for substitution in group:
            moved = []
            for paths, rows in zip(block_paths, choice):
                moved.append(
                    frozenset(
                        act_on_block(paths, vector, substitution, arithmetic)
                        for vector in span_of(rows, arithmetic, len(paths))
                    )
                )
            orbit.add(tuple(moved))
        seen |= orbit
        representatives.append(choice)
    return representatives


def span_of(rows, arithmetic, dimension):
    zero = tuple(tuple([0] * arithmetic.degree) for _ in range(dimension))
    current = {zero}
    changed = True
    while changed:
        changed = False
        for vector in rows:
            for element in list(current):
                for coefficient in arithmetic.elements:
                    scaled = tuple(arithmetic.mul(coefficient, e) for e in vector)
                    combined = tuple(
                        arithmetic.add(a, b) for a, b in zip(element, scaled)
                    )
                    if combined not in current:
                        current.add(combined)
                        changed = True
    return current


def is_monomial(block_paths, choice, arithmetic):
    """True when every block's subspace is spanned by paths.

    A monomial ideal is exactly a coordinate subspace in each block, so
    such members are already covered by claim 59.
    """

    one = tuple([1] + [0] * (arithmetic.degree - 1))
    zero = tuple([0] * arithmetic.degree)
    for paths, rows in zip(block_paths, choice):
        span = span_of(rows, arithmetic, len(paths))
        basis = [
            tuple(one if i == j else zero for i in range(len(paths)))
            for j in range(len(paths))
        ]
        inside = [vector for vector in basis if vector in span]
        if len(span_of(inside, arithmetic, len(paths))) != len(span):
            return False
    return True


def build(parent, generators, block_paths, block_choices, arithmetic, top_paths):
    relations = []
    for paths, rows in zip(block_paths, block_choices):
        for row in rows:
            element = None
            for coefficient, path in zip(row, paths):
                if not any(coefficient):
                    continue
                scalar = arithmetic.to_scalar(coefficient)
                term = generators[path[0]]
                for name in path[1:]:
                    term = term * generators[name]
                term = term.scale_left(scalar)
                element = term if element is None else element + term
            if element is not None:
                relations.append(element)
    for _s, _t, path in top_paths:
        element = generators[path[0]]
        for name in path[1:]:
            element = element * generators[name]
        relations.append(element)
    return parent.quotient(relations)


def measure(algebra, bound, dimension_cap):
    left = bounded_pd_by_syzygy_termination(
        dual_regular_module(algebra), bound, dimension_cap=dimension_cap
    )
    right = bounded_pd_by_syzygy_termination(
        dual_regular_module(algebra.opposite()), bound, dimension_cap=dimension_cap
    )
    return left, right


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quivers", default=",".join(QUIVERS))
    parser.add_argument("--field-degree", type=int, default=1)
    parser.add_argument("--bound", type=int, default=10)
    parser.add_argument("--dimension-cap", type=int, default=400)
    parser.add_argument("--escalate-bound", type=int, default=20)
    parser.add_argument("--escalate-cap", type=int, default=4000)
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()

    degree = arguments.field_degree
    field = qpa.Field.prime(2) if degree == 1 else qpa.Field.extension(2, degree)
    arithmetic = FiniteField(field, degree)

    started = time.time()
    counts: dict[str, int] = {}
    scope = {}
    asymmetric = []
    escalated = []
    rows = []

    def bump(key):
        counts[key] = counts.get(key, 0) + 1

    for name in [n for n in arguments.quivers.split(",") if n]:
        vertices, arrows = QUIVERS[name]
        quiver = qpa.Quiver.indexed(vertices, arrows)
        parent = qpa.PathAlgebra(field, quiver)
        generators = {label: parent.generator(label) for _s, _t, label in arrows}
        block_paths = blocks_of_degree_two(arrows)
        top_paths = paths_of_degree(arrows, 3)
        lattices = [subspaces(len(paths), arithmetic) for paths in block_paths]
        group = substitution_group(arrows, PARALLEL_CLASSES[name], arithmetic)
        full = int(__import__("math").prod(len(members) for members in lattices))
        representatives = orbit_representatives(
            block_paths, lattices, group, arithmetic
        )
        scope[name] = {
            "blocks": [len(paths) for paths in block_paths],
            "subspaces_per_block": [len(members) for members in lattices],
            "presentations": full,
            "symmetry_group_order": len(group),
            "orbit_representatives": len(representatives),
        }
        print(f"{name}: {scope[name]}", flush=True)

        for choice in representatives:
            algebra = build(
                parent, generators, block_paths, choice, arithmetic, top_paths
            )
            left, right = measure(algebra, arguments.bound, arguments.dimension_cap)
            monomial = is_monomial(block_paths, choice, arithmetic)
            bump("presentations")
            bump("monomial_ideal" if monomial else "non_monomial_ideal")
            rows.append(
                {
                    "quiver": name,
                    "monomial_ideal": monomial,
                    "dimension": int(algebra.dimension()),
                    "id_left": left.value,
                    "id_left_stop": left.stop_reason,
                    "id_right": right.value,
                    "id_right_stop": right.stop_reason,
                }
            )
            finite_left = left.value is not None
            finite_right = right.value is not None
            if finite_left and finite_right:
                bump("both_finite")
                if left.value == right.value:
                    bump("both_finite_equal")
            elif not finite_left and not finite_right:
                bump("neither_resolved")
            else:
                # the counterexample shape: escalate the unresolved side
                bump("asymmetric_at_bound")
                if finite_left:
                    rerun = bounded_pd_by_syzygy_termination(
                        dual_regular_module(algebra.opposite()),
                        arguments.escalate_bound,
                        dimension_cap=arguments.escalate_cap,
                    )
                else:
                    rerun = bounded_pd_by_syzygy_termination(
                        dual_regular_module(algebra),
                        arguments.escalate_bound,
                        dimension_cap=arguments.escalate_cap,
                    )
                record = {
                    "quiver": name,
                    "dimension": int(algebra.dimension()),
                    "id_left": left.value,
                    "id_left_stop": left.stop_reason,
                    "id_right": right.value,
                    "id_right_stop": right.stop_reason,
                    "escalated_value": rerun.value,
                    "escalated_stop": rerun.stop_reason,
                    "escalated_steps": [sum(step) for step in rerun.steps],
                }
                if rerun.value is None:
                    bump("asymmetric_after_escalation")
                    asymmetric.append(record)
                else:
                    bump("resolved_by_escalation")
                escalated.append(record)
            if counts["presentations"] % 50 == 0:
                print(
                    f"  {counts['presentations']} done "
                    f"({time.time() - started:.1f}s) {counts}",
                    flush=True,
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
            "ideal": "every subspace of the degree-two span, plus rad^3",
            "quivers": scope,
            "bound": arguments.bound,
            "dimension_cap": arguments.dimension_cap,
            "escalate_bound": arguments.escalate_bound,
            "escalate_cap": arguments.escalate_cap,
        },
        "counts": counts,
        "rows": rows,
        "escalated": escalated,
        "asymmetric_after_escalation": asymmetric,
        "elapsed_seconds": round(elapsed, 2),
    }
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(counts, indent=2))
    print(f"elapsed {elapsed:.1f}s -> {arguments.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
