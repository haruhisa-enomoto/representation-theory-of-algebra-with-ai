"""Uniform degree-two bulk module C_n and its transition-orbit table."""

from __future__ import annotations

from collections import defaultdict
from itertools import combinations, permutations
from pathlib import Path
import sys
from types import SimpleNamespace


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat import cyclic_exterior_transport as TRANSPORT  # noqa: E402
from subcat import op_one_edge_automaton as SYMBOLIC  # noqa: E402

BASE = TRANSPORT


def main():
    rank = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    regular = range(2, rank)
    edges = tuple(
        edge for edge in combinations(range(rank), 2) if edge != (0, 1)
    )
    states, table = BASE.canonical_automaton(rank, edges)
    roots = SYMBOLIC.roots_from_vectors(rank)
    ordered_roots = [roots[vector] for vector in sorted(roots)]
    named_roots = SYMBOLIC.named_states(rank)
    named_indices = {}
    for index, automaton_state in enumerate(states):
        decoded = frozenset(
            ordered_roots[root] for root in automaton_state
        )
        if decoded in named_roots:
            named_indices[named_roots[decoded]] = index

    def state(name, *parameters):
        if name in ("F4", "F5", "F6"):
            if name == "F4":
                a, b, c = parameters
                parameters = (*sorted((a, b)), c)
            else:
                parameters = tuple(sorted(parameters))
        elif name == "F8":
            p, a, b = parameters
            parameters = (p, *sorted((a, b)))
        return named_indices[(name, tuple(parameters))]

    basis = {}
    oriented_basis = {}

    def add(label, left, right):
        members = tuple(sorted((left, right)))
        if members in basis.values():
            raise AssertionError(("duplicate bulk basis", label))
        basis[label] = members
        oriented_basis[label] = (left, right)

    for c in regular:
        add(("X1", c), state("F3", c), state("F2", c))
        add(("X2", c), state("F0", c), state("F1", c))
        for p in (0, 1):
            add(("X3", p, c), state("F16", p, c), state("F3", c))
            add(
                ("X4", p, c),
                state("F16", p, c),
                state("F15", p, c),
            )
            add(
                ("X5", p, c),
                state("F14", p, c),
                state("F15", p, c),
            )
            add(
                ("X6", p, c),
                state("F14", p, c),
                state("F11", p, c),
            )
            add(
                ("X7", p, c),
                state("F15", p, c),
                state("F13", p, c),
            )
            add(
                ("X8", p, c),
                state("F11", p, c),
                state("F13", p, c),
            )
            add(
                ("X9", p, c),
                state("F11", p, c),
                state("F12", p, c),
            )
            add(("X10", p, c), state("F7", c), state("F12", p, c))
            add(
                ("X11", p, c),
                state("F13", p, c),
                state("F10", p, c),
            )
            add(("X12", p, c), state("F12", p, c), state("F0", c))
            add(("X13", p, c), state("F2", c), state("F10", p, c))
            add(("X14", p, c), state("F10", p, c), state("F1", c))
        for a in regular:
            if a == c:
                continue
            add(
                ("X15", a, c),
                state("F17", a, c),
                state("F5", a, c),
            )
            add(
                ("X16", a, c),
                state("F3", c),
                state("F9", a, c),
            )
            add(
                ("X17", a, c),
                state("F7", c),
                state("F6", a, c),
            )
            for p in (0, 1):
                add(
                    ("X18", p, a, c),
                    state("F16", p, c),
                    state("F18", p, a, c),
                )
                add(
                    ("X19", p, a, c),
                    state("F14", p, a),
                    state("F8", p, a, c),
                )
                add(
                    ("X20", p, a, c),
                    state("F17", a, c),
                    state("F18", p, a, c),
                )
                add(
                    ("X21", p, a, c),
                    state("F18", p, a, c),
                    state("F9", a, c),
                )
            for b in regular:
                if b in (a, c):
                    continue
                add(
                    ("X22", a, b, c),
                    state("F17", a, c),
                    state("F4", a, b, c),
                )

    label_by_members = {members: label for label, members in basis.items()}
    expected = (rank - 2) * (rank * rank + 4 * rank + 5)
    if len(basis) != expected or len(label_by_members) != expected:
        raise AssertionError(("bulk basis size mismatch", len(basis), expected))

    def action(members, letter):
        images = [table[state_index][letter] for state_index in members]
        if any(image is None for image in images):
            return ("zero",)
        if len(set(images)) < len(images):
            return ("identity",)
        inversions = int(images[0] > images[1])
        target = label_by_members[tuple(sorted(images))]
        return ("advance", -1 if inversions else 1, target)

    if "--incidence-hom" in sys.argv:
        from sage.all import GF, matrix

        prime = 2_147_483_647
        q_value = 987_654_321
        field = GF(prime)
        types = [f"X{index}" for index in range(1, 23)]
        variable_index = {
            (kind, side): index
            for index, (kind, side) in enumerate(
                (pair for kind in types for pair in ((kind, 0), (kind, 1)))
            )
        }
        recurrent_states = sorted(
            {state for members in basis.values() for state in members}
        )
        target_index = {
            state: index for index, state in enumerate(recurrent_states)
        }
        equations = []

        def add_coefficient(row, state_index, variable, coefficient):
            key = (state_index, variable)
            row[key] = (row.get(key, 0) + coefficient) % prime
            if not row[key]:
                del row[key]

        for label, members in basis.items():
            kind = label[0]
            for letter in range(rank):
                by_target = defaultdict(dict)
                result = action(members, letter)
                if result[0] in ("identity", "advance"):
                    for side, state_index in enumerate(oriented_basis[label]):
                        add_coefficient(
                            by_target[target_index[state_index]],
                            target_index[state_index],
                            variable_index[(kind, side)],
                            1,
                        )
                if result[0] == "advance":
                    target_label = result[2]
                    target_kind = target_label[0]
                    for side, state_index in enumerate(
                        oriented_basis[target_label]
                    ):
                        add_coefficient(
                            by_target[target_index[state_index]],
                            target_index[state_index],
                            variable_index[(target_kind, side)],
                            q_value * result[1],
                        )

                for side, state_index in enumerate(oriented_basis[label]):
                    variable = variable_index[(kind, side)]
                    target_state = table[state_index][letter]
                    if target_state is None:
                        continue
                    add_coefficient(
                        by_target[target_index[state_index]],
                        target_index[state_index],
                        variable,
                        -1,
                    )
                    add_coefficient(
                        by_target[target_index[target_state]],
                        target_index[target_state],
                        variable,
                        -q_value,
                    )
                equations.extend(
                    {
                        variable: coefficient
                        for (_, variable), coefficient in row.items()
                    }
                    for row in by_target.values()
                    if row
                )
        system = matrix(
            field,
            len(equations),
            len(variable_index),
            {
                (row, column): value
                for row, equation in enumerate(equations)
                for column, value in equation.items()
            },
            sparse=True,
        )
        kernel = system.right_kernel_matrix()
        print(
            {
                "incidence_hom_variables": len(variable_index),
                "incidence_hom_equations": len(equations),
                "incidence_hom_dimension": kernel.nrows(),
            },
            flush=True,
        )
        labels = list(basis)
        for vector in kernel.rows():
            hom = matrix(
                field,
                len(recurrent_states),
                len(labels),
                sparse=True,
            )
            for column, label in enumerate(labels):
                kind = label[0]
                for side, state_index in enumerate(oriented_basis[label]):
                    hom[target_index[state_index], column] += vector[
                        variable_index[(kind, side)]
                    ]
            print(
                {
                    "incidence_hom_rank": hom.rank(),
                    "coefficients": {
                        f"{kind}.{side}": int(
                            vector[variable_index[(kind, side)]]
                        )
                        for kind in types
                        for side in (0, 1)
                        if vector[variable_index[(kind, side)]]
                    },
                },
                flush=True,
            )

    if "--characters" in sys.argv:
        from sage.all import PolynomialRing, QQ, identity_matrix, matrix

        polynomial_ring = PolynomialRing(QQ, "q")
        field = polynomial_ring.fraction_field()
        q = field.gen()
        labels = list(basis)
        label_index = {label: index for index, label in enumerate(labels)}
        families = []
        for letter in range(rank):
            entries = {}
            for label, members in basis.items():
                source = label_index[label]
                result = action(members, letter)
                if result[0] in ("identity", "advance"):
                    entries[(source, source)] = field.one()
                if result[0] == "advance":
                    target = label_index[result[2]]
                    entries[(target, source)] = result[1] * q
            families.append(
                matrix(
                    field,
                    len(labels),
                    len(labels),
                    entries,
                    sparse=True,
                )
            )
        for zero_set in ((0,), (0, 1), (2,)):
            equations = matrix(field, 0, len(labels), sparse=True)
            identity = identity_matrix(field, len(labels), sparse=True)
            for letter, family in enumerate(families):
                value = 0 if letter in zero_set else 1
                equations = equations.stack(family - value * identity)
            kernel = equations.right_kernel_matrix()
            print(
                {
                    "character_zero_set": zero_set,
                    "dimension": kernel.nrows(),
                },
                flush=True,
            )
            for row in kernel.rows():
                support = [
                    (labels[index], str(value))
                    for index, value in enumerate(row)
                    if value
                ]
                print({"vector": support}, flush=True)

    if "--quotient-blocks" in sys.argv:
        from sage.all import PolynomialRing, QQ, matrix, vector

        polynomial_ring = PolynomialRing(QQ, "q")
        field = polynomial_ring.fraction_field()
        q = field.gen()
        bull = SimpleNamespace(
            FIELD=field,
            Q=q,
        )
        bull.formal_symmetric_top = lambda block, local_action: (
            TRANSPORT.formal_symmetric_top(
                block, local_action, rank, field, q
            )
        )
        labels = list(basis)
        label_index = {label: index for index, label in enumerate(labels)}
        local_action = []
        for letter in range(rank):
            entries = []
            for label in labels:
                result = action(basis[label], letter)
                if result[0] == "zero":
                    entries.append((0, None, 0))
                elif result[0] == "identity":
                    entries.append((1, None, 0))
                else:
                    entries.append(
                        (
                            1,
                            label_index[result[2]],
                            result[1],
                        )
                    )
            local_action.append(entries)
        full_form, components = bull.formal_symmetric_top(
            list(range(len(labels))), local_action
        )
        if components != 1:
            raise AssertionError(
                ("expected one canonical transport component", components)
            )
        if "--support-bound" in sys.argv:
            maximum_support = 0
            support_profile = {}
            for (row, column), value in full_form.dict().items():
                if not value:
                    continue
                support = {
                    parameter
                    for label in (labels[row], labels[column])
                    for parameter in label[1:]
                    if parameter >= 2
                }
                maximum_support = max(maximum_support, len(support))
                support_profile[len(support)] = (
                    support_profile.get(len(support), 0) + 1
                )
            print(
                {
                    "form_maximum_ordinary_support": maximum_support,
                    "form_support_profile": support_profile,
                },
                flush=True,
            )

        regular_list = list(regular)

        kernel_vectors = []

        def difference(left, right, left_coefficient=1, right_coefficient=-1):
            result = vector(bull.FIELD, len(labels), sparse=True)
            result[label_index[left]] += left_coefficient
            result[label_index[right]] += right_coefficient
            return result

        for a in regular:
            choices = [c for c in regular if c != a]
            reference = choices[-1]
            for c in choices[:-1]:
                base = difference(("X17", a, c), ("X17", a, reference))
                kernel_vectors.append(base)
                for p in (0, 1):
                    corrected = base + difference(
                        ("X19", p, c, a),
                        ("X19", p, reference, a),
                        bull.Q ** -1,
                        -(bull.Q ** -1),
                    )
                    kernel_vectors.append(corrected)
        for c in regular:
            for b in regular:
                if b == c:
                    continue
                group = [
                    ("X16", b, c),
                    ("X18", 0, b, c),
                    ("X18", 1, b, c),
                ]
                group += [
                    ("X22", a, b, c)
                    for a in regular
                    if a not in (b, c)
                ]
                reference = group[-1]
                kernel_vectors.extend(
                    difference(label, reference) for label in group[:-1]
                )
            for p in (0, 1):
                group = [("X3", p, c)] + [
                    ("X21", p, a, c) for a in regular if a != c
                ]
                reference = group[-1]
                kernel_vectors.extend(
                    difference(label, reference) for label in group[:-1]
                )
                group = [
                    ("X20", p, a, c) for a in regular if a != c
                ]
                reference = group[-1]
                kernel_vectors.extend(
                    difference(label, reference) for label in group[:-1]
                )
        kernel_matrix = matrix(bull.FIELD, kernel_vectors)
        expected_kernel = (rank - 2) * (
            (rank - 2) ** 2 + 6 * (rank - 2) - 12
        )
        if kernel_matrix.nrows() != expected_kernel:
            raise AssertionError(
                ("kernel count", kernel_matrix.nrows(), expected_kernel)
            )
        if kernel_matrix.rank() != expected_kernel:
            raise AssertionError("explicit character radicals are dependent")
        if kernel_matrix * full_form:
            raise AssertionError("explicit character radical is not isotropic")
        print(
            {
                "explicit_character_radical": expected_kernel,
                "explicit_character_radical_verified": True,
            },
            flush=True,
        )

        def auxiliary(*excluded):
            return next(value for value in regular_list if value not in excluded)

        quotient_section = {}
        for c in regular:
            quotient_section[("V1", c)] = ("X1", c)
            quotient_section[("V2", c)] = ("X2", c)
            for p in (0, 1):
                for index in range(4, 15):
                    quotient_section[(f"V{index}", p, c)] = (
                        f"X{index}",
                        p,
                        c,
                    )
                quotient_section[("R19", p, c)] = (
                    "X19",
                    p,
                    auxiliary(c),
                    c,
                )
                quotient_section[("H", p, c)] = ("X3", p, c)
                quotient_section[("L", p, c)] = (
                    "X20",
                    p,
                    auxiliary(c),
                    c,
                )
            quotient_section[("R17", c)] = (
                "X17",
                c,
                auxiliary(c),
            )
            for a in regular:
                if a == c:
                    continue
                quotient_section[("P15", a, c)] = ("X15", a, c)
                quotient_section[("G", a, c)] = ("X16", a, c)

        quotient_labels = list(quotient_section)
        quotient_form = matrix(
            bull.FIELD,
            len(quotient_labels),
            len(quotient_labels),
            lambda row, column: full_form[
                label_index[quotient_section[quotient_labels[row]]],
                label_index[quotient_section[quotient_labels[column]]],
            ],
            sparse=True,
        )
        quotient_index = {
            label: index for index, label in enumerate(quotient_labels)
        }

        even_vertex_types = ["V1", "V2", "R17"]
        even_vertex_types += [f"V{index}" for index in range(4, 15)]
        even_vertex_types += ["R19", "H", "L"]
        paired_types = {
            f"V{index}" for index in range(4, 15)
        } | {"R19", "H", "L"}
        odd_vertex_types = [
            kind for kind in even_vertex_types if kind in paired_types
        ]
        ordered_types = ["P15", "G"]

        def vertex_vector(kind, mode, first=None, second=None):
            result = vector(bull.FIELD, len(quotient_labels), sparse=True)
            endpoints = (0, 1) if kind in paired_types else (None,)
            for endpoint in endpoints:
                endpoint_sign = (
                    -1 if mode.startswith("odd") and endpoint == 1 else 1
                )
                for c in regular:
                    if mode.endswith("trivial"):
                        coefficient = endpoint_sign
                    elif c == first:
                        coefficient = endpoint_sign
                    elif c == second:
                        coefficient = -endpoint_sign
                    else:
                        continue
                    label = (
                        (kind, c)
                        if endpoint is None
                        else (kind, endpoint, c)
                    )
                    result[quotient_index[label]] += coefficient
            return result

        def ordered_vector(kind, mode, vertices=None):
            result = vector(bull.FIELD, len(quotient_labels), sparse=True)
            if mode == "trivial":
                for a in regular:
                    for c in regular:
                        if a != c:
                            result[quotient_index[(kind, a, c)]] += 1
            elif mode == "row":
                first, second = vertices
                for c in regular:
                    if c != first:
                        result[quotient_index[(kind, first, c)]] += 1
                    if c != second:
                        result[quotient_index[(kind, second, c)]] -= 1
            elif mode == "column":
                first, second = vertices
                for a in regular:
                    if a != first:
                        result[quotient_index[(kind, a, first)]] += 1
                    if a != second:
                        result[quotient_index[(kind, a, second)]] -= 1
            elif mode == "symmetric":
                a, b, c, d = vertices
                for left, right, coefficient in (
                    (a, b, 1),
                    (b, a, 1),
                    (c, d, 1),
                    (d, c, 1),
                    (a, c, -1),
                    (c, a, -1),
                    (b, d, -1),
                    (d, b, -1),
                ):
                    result[quotient_index[(kind, left, right)]] += coefficient
            elif mode == "alternating":
                a, b, c = vertices
                for left, right, coefficient in (
                    (a, b, 1),
                    (b, a, -1),
                    (b, c, 1),
                    (c, b, -1),
                    (c, a, 1),
                    (a, c, -1),
                ):
                    result[quotient_index[(kind, left, right)]] += coefficient
            return result

        first, second, third, fourth = regular_list[:4]
        test_spaces = {}
        test_spaces["even_trivial"] = [
            vertex_vector(kind, "even_trivial")
            for kind in even_vertex_types
        ] + [
            ordered_vector(kind, "trivial") for kind in ordered_types
        ]
        test_spaces["even_standard"] = [
            vertex_vector(kind, "even_standard", first, second)
            for kind in even_vertex_types
        ] + [
            ordered_vector(kind, mode, (first, second))
            for kind in ordered_types
            for mode in ("row", "column")
        ]
        test_spaces["odd_trivial"] = [
            vertex_vector(kind, "odd_trivial")
            for kind in odd_vertex_types
        ]
        test_spaces["odd_standard"] = [
            vertex_vector(kind, "odd_standard", first, second)
            for kind in odd_vertex_types
        ]
        test_spaces["symmetric_pair"] = [
            ordered_vector(
                kind,
                "symmetric",
                (first, second, third, fourth),
            )
            for kind in ordered_types
        ]
        test_spaces["alternating_pair"] = [
            ordered_vector(
                kind,
                "alternating",
                (first, second, third),
            )
            for kind in ordered_types
        ]
        print(
            {
                "quotient_dimension": len(quotient_labels),
                "expected_quotient_dimension": (rank - 2)
                * (2 * rank + 25),
            },
            flush=True,
        )
        for name, vectors in test_spaces.items():
            test = matrix(bull.FIELD, vectors)
            gram = test * quotient_form * test.transpose()
            print(
                {
                    "quotient_block": name,
                    "size": gram.nrows(),
                    "rank": gram.rank(),
                    "determinant": str(gram.det().factor()),
                    **(
                        {
                            "entries": [
                                [str(value) for value in row]
                                for row in gram.rows()
                            ]
                        }
                        if "--dump-blocks" in sys.argv
                        else {}
                    ),
                },
                flush=True,
            )

        if "--no-actions" in sys.argv:
            return

    automorphisms = []
    for regular_image in permutations(regular):
        for swap in (False, True):
            permutation = list(range(rank))
            permutation[0], permutation[1] = (
                (1, 0) if swap else (0, 1)
            )
            for source, target in zip(regular, regular_image):
                permutation[source] = target
            automorphisms.append(permutation)

    def transform_label(label, permutation):
        return (label[0], *(permutation[value] for value in label[1:]))

    def transform_action(result, permutation):
        if result[0] != "advance":
            return result
        return (
            "advance",
            result[1],
            transform_label(result[2], permutation),
        )

    orbits = defaultdict(list)
    for label, members in basis.items():
        for letter in range(rank):
            candidates = [
                (
                    (transform_label(label, permutation), permutation[letter]),
                    permutation,
                )
                for permutation in automorphisms
            ]
            key, minimizing = min(candidates, key=lambda item: item[0])
            result = transform_action(action(members, letter), minimizing)
            orbits[key].append((key[0], key[1], result))

    counts = defaultdict(int)
    for label in basis:
        counts[label[0]] += 1
    print(
        {
            "rank": rank,
            "dimension": len(basis),
            "type_counts": dict(sorted(counts.items())),
            "transition_orbits": len(orbits),
        },
        flush=True,
    )
    for key, cases in sorted(orbits.items()):
        results = {case[2] for case in cases}
        if len(results) != 1:
            raise AssertionError((key, results))
        print(
            {
                "source": key[0],
                "letter": key[1],
                "action": next(iter(results)),
                "orbit_size": len(cases),
            },
            flush=True,
        )


if __name__ == "__main__":
    main()
