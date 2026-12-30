"""Exact uniform certificates for the residual blocks of ``K_n-e``.

This checks the three D-shaped block forms and the two three-cycle block
types.  The formulas are uniform once three ordinary labels and one fresh
ordinary label exist; rank seven realizes every equality pattern used here.

Run from repository root:

    sage -python \
      experiments/op-invariance/cyclic_one_edge_defect_residual_blocks.py
"""

from __future__ import annotations

from itertools import combinations
from pathlib import Path
import sys

from sage.all import PolynomialRing, QQ, block_matrix, matrix, vector


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat import cyclic_exterior_transport as TRANSPORT  # noqa: E402
from subcat import op_one_edge_automaton as SYMBOLIC  # noqa: E402


RANK = 7
REGULAR = list(range(2, RANK))
R = PolynomialRing(QQ, "q")
FIELD = R.fraction_field()
Q = FIELD.gen()


def automaton_data():
    edges = tuple(
        edge
        for edge in combinations(range(RANK), 2)
        if edge != (0, 1)
    )
    states, table = TRANSPORT.canonical_automaton(RANK, edges)
    roots = SYMBOLIC.roots_from_vectors(RANK)
    ordered_roots = [roots[coordinates] for coordinates in sorted(roots)]
    named = SYMBOLIC.named_states(RANK)
    indices = {}
    for index, state in enumerate(states):
        decoded = frozenset(ordered_roots[root] for root in state)
        if decoded in named:
            indices[named[decoded]] = index
    return table, indices


TABLE, INDICES = automaton_data()


def state(name, *parameters):
    if name == "F4":
        a, b, c = parameters
        parameters = (*sorted((a, b)), c)
    elif name in ("F5", "F6"):
        parameters = tuple(sorted(parameters))
    elif name == "F8":
        p, a, b = parameters
        parameters = (p, *sorted((a, b)))
    return INDICES[(name, tuple(parameters))]


def fibers():
    result = {}
    for c in REGULAR:
        result[("A", c)] = (
            state("F7", c),
            state("F12", 0, c),
            state("F12", 1, c),
            state("F0", c),
        )
        result[("B", c)] = (
            state("F2", c),
            state("F10", 0, c),
            state("F10", 1, c),
            state("F1", c),
        )
        for p in (0, 1):
            result[("C", p, c)] = (
                state("F14", p, c),
                state("F15", p, c),
                state("F11", p, c),
                state("F13", p, c),
            )
        for a in REGULAR:
            if a != c:
                result[("D", a, c)] = (
                    state("F17", a, c),
                    state("F18", 0, a, c),
                    state("F18", 1, a, c),
                    state("F9", a, c),
                )
    return result


FIBERS = fibers()


def exterior_block(patterns):
    degree = len(patterns[0])
    basis = {
        (label, copy): tuple(sorted(fiber[index] for index in pattern))
        for label, fiber in FIBERS.items()
        for copy, pattern in enumerate(patterns)
    }
    labels = list(basis)
    label_index = {label: index for index, label in enumerate(labels)}
    label_by_members = {members: label for label, members in basis.items()}
    action = []
    for letter in range(RANK):
        entries = []
        for label in labels:
            members = basis[label]
            images = [TABLE[source][letter] for source in members]
            if any(target is None for target in images):
                entries.append((0, None, 0))
            elif len(set(images)) < degree:
                entries.append((1, None, 0))
            else:
                target_label = label_by_members.get(tuple(sorted(images)))
                inversions = sum(
                    images[left] > images[right]
                    for left in range(degree)
                    for right in range(left + 1, degree)
                )
                entries.append(
                    (
                        1,
                        (
                            None
                            if target_label is None
                            else label_index[target_label]
                        ),
                        (
                            0
                            if target_label is None
                            else (-1 if inversions % 2 else 1)
                        ),
                    )
                )
        action.append(entries)
    return labels, action


def family(labels, action):
    return TRANSPORT.block_family(
        list(range(len(labels))), action, RANK, FIELD, Q
    )


def check_intertwining(form, matrices):
    for generator in matrices:
        if form * generator != generator.transpose() * form:
            raise AssertionError("Laurent form does not intertwine")


def d4_form(labels):
    def value(left, right):
        if left > right:
            left, right = right, left
        lk, rk = left[0][0], right[0][0]
        lp, rp = left[0][1:], right[0][1:]
        if lk == rk == "A" and lp == rp:
            return Q**-2
        if lk == "A" and rk == "B" and lp == rp:
            return -Q**-3
        if lk == "A" and rk == "C" and lp[0] == rp[1]:
            return -Q**-1
        if lk == "A" and rk == "D" and lp[0] == rp[1]:
            return FIELD.one()
        if lk == rk == "B":
            return Q**-4 if lp == rp else -FIELD.one()
        if lk == "B" and rk == "C" and lp[0] == rp[1]:
            return Q**-2
        if lk == "B" and rk == "D" and lp[0] == rp[1]:
            return -Q**-1
        if (
            lk == rk == "C"
            and lp[1] == rp[1]
            and {lp[0], rp[0]} == {0, 1}
        ):
            return FIELD.one()
        return FIELD.zero()

    return matrix(
        FIELD,
        len(labels),
        len(labels),
        lambda row, column: value(labels[row], labels[column]),
        sparse=True,
    )


def d2_right_form(labels):
    def value(left, right):
        if left > right:
            left, right = right, left
        lk, rk = left[0][0], right[0][0]
        lp, rp = left[0][1:], right[0][1:]
        if lk == rk == "A" and lp == rp:
            return FIELD.one()
        if lk == "A" and rk == "B" and lp == rp:
            return -Q**-1
        if lk == "A" and rk == "C" and lp[0] == rp[1]:
            return -Q
        if lk == "A" and rk == "D" and lp[0] == rp[1]:
            return Q**2
        if lk == rk == "B":
            return Q**-2 if lp == rp else Q**2
        if lk == "B" and rk == "C" and lp[0] == rp[1]:
            return FIELD.one()
        if lk == "B" and rk == "D" and lp[0] == rp[1]:
            return -Q
        if (
            lk == rk == "C"
            and lp[1] == rp[1]
            and {lp[0], rp[0]} == {0, 1}
        ):
            return Q**2
        return FIELD.zero()

    return matrix(
        FIELD,
        len(labels),
        len(labels),
        lambda row, column: value(labels[row], labels[column]),
        sparse=True,
    )


def d3_middle_form(labels):
    s = matrix(FIELD, [[2, 4], [4, 2]])
    t = matrix(FIELD, [[4, 2], [2, 4]])
    zero = matrix(FIELD, 2, 2)
    blocks = {
        ("A", "A"): s,
        ("A", "B"): -Q**-1 * s,
        ("A", "C0"): -Q * t,
        ("A", "C1"): -Q * s,
        ("A", "D"): Q**2 * t,
        ("B", "B"): Q**-2 * s,
        ("B", "C0"): t,
        ("B", "C1"): s,
        ("B", "D"): -Q * t,
        ("C0", "C1"): Q**2 * t,
    }

    def kind(label):
        base, _ = label
        return f"C{base[1]}" if base[0] == "C" else base[0]

    def terminal(label):
        base, _ = label
        if base[0] in ("A", "B"):
            return base[1]
        if base[0] == "C":
            return base[2]
        return base[2]

    def value(left, right):
        left_kind, right_kind = kind(left), kind(right)
        same_terminal = terminal(left) == terminal(right)
        block = blocks.get((left_kind, right_kind))
        if block is None:
            transposed = blocks.get((right_kind, left_kind))
            block = None if transposed is None else transposed.transpose()
        if (
            left_kind == right_kind == "B"
            and not same_terminal
        ):
            block = Q**2 * t
        elif not same_terminal:
            block = zero
        return (
            FIELD.zero()
            if block is None
            else block[left[1], right[1]]
        )

    return matrix(
        FIELD,
        len(labels),
        len(labels),
        lambda row, column: value(labels[row], labels[column]),
        sparse=True,
    )


def explicit_radical(labels):
    index = {label: position for position, label in enumerate(labels)}
    copies = sorted({copy for _, copy in labels})
    vectors = []
    for copy in copies:
        for c in REGULAR:
            ordinary = [a for a in REGULAR if a != c]
            reference = ordinary[-1]
            for a in ordinary[:-1]:
                result = vector(FIELD, len(labels), sparse=True)
                result[index[(("D", a, c), copy)]] = 1
                result[index[(("D", reference, c), copy)]] = -1
                vectors.append(result)
    return matrix(FIELD, vectors)


def check_d_modules():
    modules = {
        "d2_left": (((1, 2),), d4_form),
        "d2_right": (((0, 3),), d2_right_form),
        "d3_left": (((0, 1, 2),), d4_form),
        "d3_right": (((1, 2, 3),), d4_form),
        "d3_middle": (((0, 1, 3), (0, 2, 3)), d3_middle_form),
        "d4": (((0, 1, 2, 3),), d4_form),
    }
    actions = {}
    summaries = {}
    r = RANK - 2
    for name, (patterns, form_builder) in modules.items():
        labels, action = exterior_block(patterns)
        actions[name] = action
        form = form_builder(labels)
        matrices = family(labels, action)
        check_intertwining(form, matrices)
        radical = explicit_radical(labels)
        copies = len(patterns)
        expected_radical = copies * r * (r - 2)
        if radical.rank() != expected_radical or radical * form:
            raise AssertionError((name, "explicit radical failure"))
        expected_rank = copies * 5 * r
        if form.rank() != expected_rank:
            raise AssertionError((name, form.rank(), expected_rank))
        summaries[name] = {
            "dimension": len(labels),
            "form_rank": form.rank(),
            "radical": radical.nrows(),
        }

    if actions["d2_left"] != actions["d4"]:
        raise AssertionError("degree-two left D is not literally D")
    if actions["d3_left"] != actions["d4"]:
        raise AssertionError("degree-three left D is not literally D")
    if actions["d3_right"] != actions["d4"]:
        raise AssertionError("degree-three right D is not literally D")

    parameter_ring = PolynomialRing(FIELD, "r")
    r_parameter = parameter_ring.gen()
    d4_local = matrix(
        FIELD,
        [
            [Q**-2, -Q**-3, -Q**-1, -Q**-1, 1],
            [-Q**-3, Q**-4, Q**-2, Q**-2, -Q**-1],
            [-Q**-1, Q**-2, 0, 1, 0],
            [-Q**-1, Q**-2, 1, 0, 0],
            [1, -Q**-1, 0, 0, 0],
        ],
    )
    d4_cross = matrix(FIELD, 5, 5, {(1, 1): -1})
    d4_standard = (d4_local - d4_cross).det().factor()
    d4_trivial = (
        d4_local.change_ring(parameter_ring)
        + (r_parameter - 1) * d4_cross.change_ring(parameter_ring)
    ).det().factor()
    d2_local = matrix(
        FIELD,
        [
            [1, -Q**-1, -Q, -Q, Q**2],
            [-Q**-1, Q**-2, 1, 1, -Q],
            [-Q, 1, 0, Q**2, 0],
            [-Q, 1, Q**2, 0, 0],
            [Q**2, -Q, 0, 0, 0],
        ],
    )
    d2_cross = matrix(FIELD, 5, 5, {(1, 1): Q**2})
    d2_standard = (d2_local - d2_cross).det().factor()
    d2_trivial = (
        d2_local.change_ring(parameter_ring)
        + (r_parameter - 1) * d2_cross.change_ring(parameter_ring)
    ).det().factor()
    s = matrix(FIELD, [[2, 4], [4, 2]])
    t = matrix(FIELD, [[4, 2], [2, 4]])
    zero = matrix(FIELD, 2, 2)

    middle_local = block_matrix(
        [
            [s, -Q**-1 * s, -Q * t, -Q * s, Q**2 * t],
            [-Q**-1 * s, Q**-2 * s, t, s, -Q * t],
            [-Q * t, t, zero, Q**2 * t, zero],
            [-Q * s, s, Q**2 * t, zero, zero],
            [Q**2 * t, -Q * t, zero, zero, zero],
        ]
    )
    middle_cross = matrix(FIELD, 10, 10, sparse=True)
    middle_cross.set_block(2, 2, Q**2 * t)
    middle_standard = (
        middle_local - middle_cross
    ).det().factor()
    middle_trivial = (
        middle_local.change_ring(parameter_ring)
        + (r_parameter - 1)
        * middle_cross.change_ring(parameter_ring)
    ).det().factor()
    expected_determinants = (
        FIELD.one(),
        -(r_parameter - 1),
        -Q**10,
        (r_parameter - 1) * Q**10,
        2**10 * 3**5 * Q**20,
        2**10 * 3**5 * Q**20 * (r_parameter - 1) ** 2,
    )
    observed_determinants = (
        d4_standard,
        d4_trivial,
        d2_standard,
        d2_trivial,
        middle_standard,
        middle_trivial,
    )
    if not all(
        parameter_ring(observed - expected) == 0
        for observed, expected in zip(
            observed_determinants, expected_determinants
        )
    ):
        raise AssertionError(
            ("quotient determinants", observed_determinants)
        )
    return summaries, {
        "D_standard": str(d4_standard),
        "D_trivial": str(d4_trivial),
        "D2_right_standard": str(d2_standard),
        "D2_right_trivial": str(d2_trivial),
        "D3_middle_standard": str(middle_standard),
        "D3_middle_trivial": str(middle_trivial),
    }


def subset_action(block):
    degree = len(block[0])
    basis = [tuple(sorted(face)) for face in block]
    position = {face: index for index, face in enumerate(basis)}
    action = []
    for letter in range(RANK):
        entries = []
        for face in basis:
            images = [TABLE[source][letter] for source in face]
            if any(target is None for target in images):
                entries.append((0, None, 0))
            elif len(set(images)) < degree:
                entries.append((1, None, 0))
            else:
                target = tuple(sorted(images))
                inversions = sum(
                    images[left] > images[right]
                    for left in range(degree)
                    for right in range(left + 1, degree)
                )
                entries.append(
                    (
                        1,
                        position.get(target),
                        -1 if inversions % 2 else 1,
                    )
                )
        action.append(entries)
    return action


def check_triangle_pair(left, right):
    left_action = subset_action(left)
    right_action = subset_action(right)
    left_family = TRANSPORT.block_family(
        list(range(3)), left_action, RANK, FIELD, Q
    )
    right_family = TRANSPORT.block_family(
        list(range(3)), right_action, RANK, FIELD, Q
    )
    transport = matrix(
        FIELD,
        [[Q, 1, Q**2], [Q**2, Q, 1], [1, Q**2, Q]],
    )
    for left_generator, right_generator in zip(
        left_family, right_family
    ):
        if (
            transport * left_generator
            != right_generator.transpose() * transport
        ):
            raise AssertionError("triangle transport failure")
    determinant = (Q - 1) ** 2 * (Q**2 + Q + 1) ** 2
    if transport.det() != determinant:
        raise AssertionError("triangle determinant mismatch")
    return str(determinant)


def check_triangles():
    p, a, b, c = 0, 2, 3, 4
    special_degree_two = (
        (
            (state("F18", p, a, b), state("F15", p, b)),
            (state("F18", p, b, a), state("F5", a, b)),
            (state("F15", p, a), state("F8", p, a, b)),
        ),
        (
            (state("F18", p, a, b), state("F5", a, b)),
            (state("F15", p, a), state("F18", p, b, a)),
            (state("F15", p, b), state("F8", p, a, b)),
        ),
    )
    special_degree_three = (
        (
            (
                state("F18", p, a, b),
                state("F16", p, b),
                state("F15", p, b),
            ),
            (
                state("F18", p, b, a),
                state("F5", a, b),
                state("F17", b, a),
            ),
            (
                state("F15", p, a),
                state("F14", p, a),
                state("F8", p, a, b),
            ),
        ),
        (
            (
                state("F18", p, a, b),
                state("F17", a, b),
                state("F5", a, b),
            ),
            (
                state("F16", p, a),
                state("F15", p, a),
                state("F18", p, b, a),
            ),
            (
                state("F15", p, b),
                state("F8", p, a, b),
                state("F14", p, b),
            ),
        ),
    )
    ordinary_degree_two = (
        (
            (state("F4", a, b, c), state("F5", a, c)),
            (state("F4", a, c, b), state("F5", b, c)),
            (state("F5", a, b), state("F4", b, c, a)),
        ),
        (
            (state("F4", a, b, c), state("F5", b, c)),
            (state("F5", a, b), state("F4", a, c, b)),
            (state("F5", a, c), state("F4", b, c, a)),
        ),
    )
    ordinary_degree_three = (
        (
            (
                state("F4", a, b, c),
                state("F17", a, c),
                state("F5", a, c),
            ),
            (
                state("F4", a, c, b),
                state("F5", b, c),
                state("F17", c, b),
            ),
            (
                state("F5", a, b),
                state("F17", b, a),
                state("F4", b, c, a),
            ),
        ),
        (
            (
                state("F4", a, b, c),
                state("F17", b, c),
                state("F5", b, c),
            ),
            (
                state("F17", a, b),
                state("F5", a, b),
                state("F4", a, c, b),
            ),
            (
                state("F5", a, c),
                state("F4", b, c, a),
                state("F17", c, a),
            ),
        ),
    )
    determinants = {
        name: check_triangle_pair(*blocks)
        for name, blocks in {
            "special_degree_two": special_degree_two,
            "special_degree_three": special_degree_three,
            "ordinary_degree_two": ordinary_degree_two,
            "ordinary_degree_three": ordinary_degree_three,
        }.items()
    }
    return determinants


def main():
    summaries, quotient_determinants = check_d_modules()
    triangle_determinants = check_triangles()
    print(
        {
            "rank": RANK,
            "D_modules": summaries,
            "D_quotient_determinants": quotient_determinants,
            "triangle_determinants": triangle_determinants,
            "verified": True,
        },
        flush=True,
    )


if __name__ == "__main__":
    main()
