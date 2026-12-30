"""Uniform degree-one recurrent module A_n for K_n-e."""

from __future__ import annotations

from itertools import combinations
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
    edges = tuple(
        edge for edge in combinations(range(rank), 2) if edge != (0, 1)
    )
    states, table = BASE.canonical_automaton(rank, edges)
    roots = SYMBOLIC.roots_from_vectors(rank)
    ordered_roots = [roots[vector] for vector in sorted(roots)]
    named_roots = SYMBOLIC.named_states(rank)
    label_state = {}
    for index, automaton_state in enumerate(states):
        decoded = frozenset(
            ordered_roots[root] for root in automaton_state
        )
        if decoded in named_roots:
            label_state[named_roots[decoded]] = index
    state_label = {state: label for label, state in label_state.items()}
    labels = list(label_state)
    label_index = {label: index for index, label in enumerate(labels)}

    def action(label, letter):
        target = table[label_state[label]][letter]
        if target is None:
            return ("zero",)
        return ("advance", state_label[target])

    if "--characters" in sys.argv:
        from sage.all import PolynomialRing, QQ, identity_matrix, matrix

        polynomial_ring = PolynomialRing(QQ, "q")
        field = polynomial_ring.fraction_field()
        q = field.gen()
        families = []
        for letter in range(rank):
            entries = {}
            for label in labels:
                source = label_index[label]
                result = action(label, letter)
                if result[0] == "advance":
                    entries[(source, source)] = field.one()
                    entries[(label_index[result[1]], source)] = q
            families.append(
                matrix(
                    field,
                    len(labels),
                    len(labels),
                    entries,
                    sparse=True,
                )
            )
        identity = identity_matrix(field, len(labels), sparse=True)
        for zero_set in ((0,), (0, 1), (2,)):
            equations = matrix(field, 0, len(labels), sparse=True)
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
                print(
                    {
                        "vector": [
                            (labels[index], str(value))
                            for index, value in enumerate(row)
                            if value
                        ]
                    },
                    flush=True,
                )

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
        local_action = []
        for letter in range(rank):
            entries = []
            for label in labels:
                result = action(label, letter)
                entries.append(
                    (0, None, 0)
                    if result[0] == "zero"
                    else (1, label_index[result[1]], 1)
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
                    for parameter in label[1]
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
        regular = list(range(2, rank))

        def basis_vector(label, coefficient=1):
            result = vector(bull.FIELD, len(labels), sparse=True)
            result[label_index[label]] = coefficient
            return result

        def linear_combination(terms):
            result = vector(bull.FIELD, len(labels), sparse=True)
            for coefficient, label in terms:
                result[label_index[label]] += coefficient
            return result

        edges_regular = list(combinations(regular, 2))
        reference_edge = edges_regular[-1]
        kernel_vectors = []
        for edge in edges_regular[:-1]:
            weights = {edge: 1, reference_edge: -1}
            incidences = {
                vertex: sum(
                    coefficient
                    for pair, coefficient in weights.items()
                    if vertex in pair
                )
                for vertex in regular
            }
            base = linear_combination(
                [
                    (coefficient, ("F6", pair))
                    for pair, coefficient in weights.items()
                ]
                + [
                    (-coefficient, ("F7", (vertex,)))
                    for vertex, coefficient in incidences.items()
                    if coefficient
                ]
            )
            kernel_vectors.append(base)
            for p in (0, 1):
                corrected = bull.Q * base + linear_combination(
                    [
                        (coefficient, ("F8", (p, *pair)))
                        for pair, coefficient in weights.items()
                    ]
                    + [
                        (-coefficient, ("F14", (p, vertex)))
                        for vertex, coefficient in incidences.items()
                        if coefficient
                    ]
                )
                kernel_vectors.append(corrected)
        ordinary_candidates = []
        for c in regular:
            outside = [a for a in regular if a != c]
            for p in (0, 1):
                for a in outside:
                    ordinary_candidates.append(
                        linear_combination(
                            [
                                (1, ("F16", (p, c))),
                                (-1, ("F3", (c,))),
                                (-1, ("F18", (p, a, c))),
                                (1, ("F9", (a, c))),
                            ]
                        )
                    )
            for a in outside:
                for b in outside:
                    if a == b:
                        continue
                    ordinary_candidates.append(
                        linear_combination(
                            [
                                (1, ("F17", (a, c))),
                                (-1, ("F3", (c,))),
                                (-1, ("F4", (*sorted((a, b)), c))),
                                (1, ("F9", (b, c))),
                            ]
                        )
                    )
        ordinary_matrix = matrix(bull.FIELD, ordinary_candidates)
        ordinary_basis = ordinary_matrix.row_space().basis()
        kernel_vectors.extend(ordinary_basis)
        kernel_matrix = matrix(bull.FIELD, kernel_vectors)
        r = rank - 2
        expected_kernel = (r**3 + 6 * r**2 - 9 * r - 6) // 2
        if kernel_matrix.nrows() != expected_kernel:
            raise AssertionError(
                ("kernel count", kernel_matrix.nrows(), expected_kernel)
            )
        if kernel_matrix.rank() != expected_kernel:
            raise AssertionError("degree-one character radical is dependent")
        if kernel_matrix * full_form:
            raise AssertionError("degree-one character radical is not in kernel")
        print(
            {
                "explicit_character_radical": expected_kernel,
                "explicit_character_radical_verified": True,
            },
            flush=True,
        )

        first, second, third, fourth = regular[:4]

        def vertex_vector(kind, mode, paired=False, section=None):
            result = vector(bull.FIELD, len(labels), sparse=True)
            endpoints = (0, 1) if paired else (None,)
            for endpoint in endpoints:
                endpoint_sign = (
                    -1 if mode.startswith("odd") and endpoint == 1 else 1
                )
                for c in regular:
                    coefficient = endpoint_sign
                    if mode.endswith("standard"):
                        if c == first:
                            pass
                        elif c == second:
                            coefficient *= -1
                        else:
                            continue
                    if section == "h":
                        a = next(value for value in regular if value != c)
                        result[label_index[("F17", (a, c))]] += coefficient
                        result[label_index[("F9", (a, c))]] -= coefficient
                    else:
                        label = (
                            (kind, (c,))
                            if endpoint is None
                            else (kind, (endpoint, c))
                        )
                        result[label_index[label]] += coefficient
            return result

        def unordered_vector(kind, mode, paired=False):
            result = vector(bull.FIELD, len(labels), sparse=True)
            endpoints = (0, 1) if paired else (None,)
            for endpoint in endpoints:
                endpoint_sign = (
                    -1 if mode.startswith("odd") and endpoint == 1 else 1
                )
                if mode.endswith("trivial"):
                    selected = [(1, edge) for edge in edges_regular]
                elif mode.endswith("standard"):
                    selected = []
                    for edge in edges_regular:
                        coefficient = int(first in edge) - int(second in edge)
                        if coefficient:
                            selected.append((coefficient, edge))
                else:
                    selected = [
                        (1, tuple(sorted((first, second)))),
                        (1, tuple(sorted((third, fourth)))),
                        (-1, tuple(sorted((first, third)))),
                        (-1, tuple(sorted((second, fourth)))),
                    ]
                for coefficient, edge in selected:
                    label = (
                        (kind, edge)
                        if endpoint is None
                        else (kind, (endpoint, *edge))
                    )
                    result[label_index[label]] += endpoint_sign * coefficient
            return result

        def ordered_vector(mode):
            result = vector(bull.FIELD, len(labels), sparse=True)
            if mode == "trivial":
                selected = [
                    (1, a, c)
                    for a in regular
                    for c in regular
                    if a != c
                ]
            elif mode == "row":
                selected = []
                for c in regular:
                    if c != first:
                        selected.append((1, first, c))
                    if c != second:
                        selected.append((-1, second, c))
            elif mode == "column":
                selected = []
                for a in regular:
                    if a != first:
                        selected.append((1, a, first))
                    if a != second:
                        selected.append((-1, a, second))
            elif mode == "symmetric":
                selected = [
                    (1, first, second),
                    (1, second, first),
                    (1, third, fourth),
                    (1, fourth, third),
                    (-1, first, third),
                    (-1, third, first),
                    (-1, second, fourth),
                    (-1, fourth, second),
                ]
            else:
                selected = [
                    (1, first, second),
                    (-1, second, first),
                    (1, second, third),
                    (-1, third, second),
                    (1, third, first),
                    (-1, first, third),
                ]
            for coefficient, a, c in selected:
                result[label_index[("F9", (a, c))]] += coefficient
            return result

        even_vertex_unpaired = ["F0", "F1", "F2", "F3"]
        even_vertex_paired = ["F10", "F11", "F12", "F13", "F15", "F16"]
        odd_vertex_paired = even_vertex_paired

        even_trivial = [
            vertex_vector(kind, "even_trivial")
            for kind in even_vertex_unpaired
        ] + [
            vertex_vector(kind, "even_trivial", paired=True)
            for kind in even_vertex_paired
        ] + [vertex_vector("", "even_trivial", section="h")]
        even_standard = [
            vertex_vector(kind, "even_standard")
            for kind in even_vertex_unpaired
        ] + [
            vertex_vector(kind, "even_standard", paired=True)
            for kind in even_vertex_paired
        ] + [vertex_vector("", "even_standard", section="h")]
        odd_trivial = [
            vertex_vector(kind, "odd_trivial", paired=True)
            for kind in odd_vertex_paired
        ]
        odd_standard = [
            vertex_vector(kind, "odd_standard", paired=True)
            for kind in odd_vertex_paired
        ]

        even_trivial += [
            unordered_vector("F5", "even_trivial"),
            ordered_vector("trivial"),
            unordered_vector("F6", "even_trivial"),
            vertex_vector("F7", "even_trivial"),
            unordered_vector("F8", "even_trivial", paired=True),
            vertex_vector("F14", "even_trivial", paired=True),
        ]
        even_standard += [
            unordered_vector("F5", "even_standard"),
            ordered_vector("row"),
            ordered_vector("column"),
            vertex_vector("F7", "even_standard"),
            vertex_vector("F14", "even_standard", paired=True),
        ]
        odd_trivial += [
            unordered_vector("F8", "odd_trivial", paired=True),
            vertex_vector("F14", "odd_trivial", paired=True),
        ]
        odd_standard += [
            vertex_vector("F14", "odd_standard", paired=True)
        ]
        test_spaces = {
            "even_trivial": even_trivial,
            "even_standard": even_standard,
            "odd_trivial": odd_trivial,
            "odd_standard": odd_standard,
            "symmetric_pair": [
                unordered_vector("F5", "symmetric"),
                ordered_vector("symmetric"),
            ],
            "alternating_pair": [ordered_vector("alternating")],
        }
        expected_sizes = {
            "even_trivial": 17,
            "even_standard": 16,
            "odd_trivial": 8,
            "odd_standard": 7,
            "symmetric_pair": 2,
            "alternating_pair": 1,
        }
        for name, vectors in test_spaces.items():
            if len(vectors) != expected_sizes[name]:
                raise AssertionError((name, len(vectors), expected_sizes[name]))
            test = matrix(bull.FIELD, vectors)
            gram = test * full_form * test.transpose()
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

    print(
        {
            "rank": rank,
            "dimension": len(labels),
            "expected_dimension": (rank - 2)
            * (rank * rank + 5 * rank + 14)
            // 2,
        },
        flush=True,
    )


if __name__ == "__main__":
    main()
