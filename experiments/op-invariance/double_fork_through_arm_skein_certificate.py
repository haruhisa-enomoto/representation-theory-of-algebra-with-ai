"""Exact ORT certificate for the one-through-arm double-fork skein.

The family is the gentle tree

    (serial tail)--2 --b--> v --e--> w --g--> 5,
                         |          ^
                       c |          | f
                         v          |
                         3          4

with relations bc=fg=0.  The serial tail attached at 2 has arbitrary
orientation.  The script checks the finite open-square cap identities, their
transpose under total reversal, exhaustive short tail orientations, and an
independent GF(2) Horn computation for the first non-self-opposite member.

Run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/double_fork_through_arm_skein_certificate.py
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from functools import cache
from itertools import permutations, product
from pathlib import Path

sys.path.insert(0, "lib/python")

from subcat.nonsb_op_test import op_cfg, profiles
from subcat.ort_linear_a import ort_slots, sink_first_order, sorting_positions


ROOT = Path(__file__).resolve().parents[2]
EXPECTED = ROOT / "data/op-invariance/double_fork_through_arm_skein_certificate.json"
TWO_TAIL_EXPECTED = ROOT / "data/op-invariance/two_tail_double_fork_certificate.json"

CONVENTIONS = (
    "Finite-dimensional right modules; quotient closure means Fac(add C), "
    "including quotients of arbitrary finite direct sums; grading is "
    "q^{|C|}. ORT/string calculations are over an algebraically closed "
    "field. The independent Horn control is over GF(2)."
)
TWO_TAIL_CONVENTIONS = (
    "Finite-dimensional right modules; quotient closure means Fac(add C), "
    "including quotients of arbitrary finite direct sums; grading is "
    "q^{|C|}. The ORT/string calculations are over an algebraically closed "
    "field."
)

MINIMAL_ROWS = (
    (("2", "v", "w"), "RR", ("2", "v")),
    (("3", "v", "w"), "LR", ("3", "v")),
)
MINIMAL_COLUMNS = (
    (("v", "w", "5"), "RR", ("w", "5")),
    (("v", "w", "4"), "RL", ("w", "4")),
)


def trim(poly: tuple[int, ...]) -> tuple[int, ...]:
    end = len(poly)
    while end and poly[end - 1] == 0:
        end -= 1
    return poly[:end]


def poly_add(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    size = max(len(left), len(right))
    return trim(
        tuple(
            (left[index] if index < len(left) else 0)
            + (right[index] if index < len(right) else 0)
            for index in range(size)
        )
    )


def poly_neg(poly: tuple[int, ...]) -> tuple[int, ...]:
    return trim(tuple(-coefficient for coefficient in poly))


def poly_sub(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return poly_add(left, poly_neg(right))


def poly_mul(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    if not left or not right:
        return ()
    answer = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            answer[i + j] += a * b
    return trim(tuple(answer))


def poly_pow(poly: tuple[int, ...], exponent: int) -> tuple[int, ...]:
    answer = (1,)
    for _ in range(exponent):
        answer = poly_mul(answer, poly)
    return answer


def poly_shift(poly: tuple[int, ...], amount: int) -> tuple[int, ...]:
    return () if not poly else (0,) * amount + poly


def q_integer(size: int) -> tuple[int, ...]:
    return (1,) * size


def q_factorial(size: int) -> tuple[int, ...]:
    answer = (1,)
    for width in range(1, size + 1):
        answer = poly_mul(answer, q_integer(width))
    return answer


def divide_by_q(poly: tuple[int, ...]) -> tuple[int, ...]:
    if not poly or poly[0] != 0:
        raise AssertionError("the carrier difference is not divisible by q")
    return trim(poly[1:])


def canon_path(vertices: tuple[str, ...] | list[str]) -> tuple[str, ...]:
    path = tuple(vertices)
    reverse = tuple(reversed(path))
    return min(path, reverse)


@cache
def interval_keys(vertices: tuple[str, ...]) -> frozenset[tuple[str, ...]]:
    return frozenset(
        canon_path(vertices[left:right])
        for left in range(len(vertices))
        for right in range(left + 1, len(vertices) + 1)
    )


@cache
def closed_codes(
    size: int, orientation: str
) -> tuple[frozenset[tuple[int, int]], ...]:
    c_order = sink_first_order(size, orientation)
    slots = ort_slots(size, c_order)
    answer = []
    for permutation in permutations(range(1, size + 2)):
        fired = sorting_positions(permutation, c_order)
        answer.append(
            frozenset(root for position, root in slots.items() if position not in fired)
        )
    if len(answer) != len(set(answer)):
        raise AssertionError("ORT labels did not give distinct closed systems")
    return tuple(answer)


@cache
def line_family(
    vertices: tuple[str, ...], orientation: str
) -> tuple[frozenset[tuple[str, ...]], ...]:
    answer = tuple(
        frozenset(canon_path(vertices[left - 1 : right]) for left, right in code)
        for code in closed_codes(len(vertices), orientation)
    )
    if len(answer) != len(set(answer)):
        raise AssertionError("path labels collided inside a clean type-A line")
    return answer


def restrict_state(
    state: frozenset[tuple[str, ...]], vertices: tuple[str, ...]
) -> frozenset[tuple[str, ...]]:
    return state & interval_keys(vertices)


def complement(word: str) -> str:
    return "".join("L" if letter == "R" else "R" for letter in word)


def opposite_boundaries(boundaries):
    return tuple(
        (vertices, complement(word), exposed)
        for vertices, word, exposed in boundaries
    )


def overlap_kernel(
    full_vertices: tuple[str, ...],
    orientation: str,
    left_vertices: tuple[str, ...],
    right_vertices: tuple[str, ...],
) -> dict[tuple[frozenset, frozenset], tuple[int, ...]]:
    answer: defaultdict[tuple[frozenset, frozenset], tuple[int, ...]] = defaultdict(tuple)
    for state in line_family(full_vertices, orientation):
        left = restrict_state(state, left_vertices)
        right = restrict_state(state, right_vertices)
        boundary = left | right
        key = (left, right)
        answer[key] = poly_add(
            answer[key], poly_shift((1,), len(state - boundary))
        )
    return dict(answer)


def joint_square(rows, columns):
    common = ("v", "w")
    row_groups = []
    column_groups = []
    for vertices, orientation, _ in rows:
        grouped = defaultdict(list)
        for state in line_family(vertices, orientation):
            grouped[restrict_state(state, common)].append(state)
        row_groups.append(grouped)
    for vertices, orientation, _ in columns:
        grouped = defaultdict(list)
        for state in line_family(vertices, orientation):
            grouped[restrict_state(state, common)].append(state)
        column_groups.append(grouped)

    kernels = {}
    for row, (row_vertices, row_word, _) in enumerate(rows):
        for column, (column_vertices, column_word, _) in enumerate(columns):
            full_vertices = row_vertices + column_vertices[2:]
            full_word = row_word + column_word[1:]
            kernels[row, column] = overlap_kernel(
                full_vertices, full_word, row_vertices, column_vertices
            )

    tensor: defaultdict[tuple[frozenset, ...], tuple[int, ...]] = defaultdict(tuple)
    boundary_tuples = 0
    for common_state in row_groups[0]:
        for row0, row1, column0, column1 in product(
            row_groups[0][common_state],
            row_groups[1][common_state],
            column_groups[0][common_state],
            column_groups[1][common_state],
        ):
            factors = (
                kernels[0, 0].get((row0, column0), ()),
                kernels[0, 1].get((row0, column1), ()),
                kernels[1, 0].get((row1, column0), ()),
                kernels[1, 1].get((row1, column1), ()),
            )
            if any(not factor for factor in factors):
                continue
            weight = (1,)
            for factor in factors:
                weight = poly_mul(weight, factor)
            exposed = (
                restrict_state(row0, rows[0][2]),
                restrict_state(row1, rows[1][2]),
                restrict_state(column0, columns[0][2]),
                restrict_state(column1, columns[1][2]),
            )
            boundary_union = row0 | row1 | column0 | column1
            exposed_union = frozenset().union(*exposed)
            weight = poly_shift(weight, len(boundary_union - exposed_union))
            tensor[exposed] = poly_add(tensor[exposed], weight)
            boundary_tuples += 1
    return dict(tensor), boundary_tuples


def compatible_global_states(rows, columns):
    """Enumerate the literal compatible unions behind a four-line square."""

    common = ("v", "w")
    row_groups = []
    column_groups = []
    for vertices, word, _ in rows:
        grouped = defaultdict(list)
        for state in line_family(vertices, word):
            grouped[restrict_state(state, common)].append(state)
        row_groups.append(grouped)
    for vertices, word, _ in columns:
        grouped = defaultdict(list)
        for state in line_family(vertices, word):
            grouped[restrict_state(state, common)].append(state)
        column_groups.append(grouped)

    full_groups = {}
    for row, (row_vertices, row_word, _) in enumerate(rows):
        for column, (column_vertices, column_word, _) in enumerate(columns):
            full_vertices = row_vertices + column_vertices[2:]
            full_word = row_word + column_word[1:]
            grouped = defaultdict(list)
            for state in line_family(full_vertices, full_word):
                key = (
                    restrict_state(state, row_vertices),
                    restrict_state(state, column_vertices),
                )
                grouped[key].append(state)
            full_groups[row, column] = grouped

    answer = []
    seen = set()
    for common_state in row_groups[0]:
        for row0, row1, column0, column1 in product(
            row_groups[0][common_state],
            row_groups[1][common_state],
            column_groups[0][common_state],
            column_groups[1][common_state],
        ):
            families = (
                full_groups[0, 0].get((row0, column0), ()),
                full_groups[0, 1].get((row0, column1), ()),
                full_groups[1, 0].get((row1, column0), ()),
                full_groups[1, 1].get((row1, column1), ()),
            )
            if any(not family for family in families):
                continue
            for states in product(*families):
                union = frozenset().union(*states)
                if union in seen:
                    raise AssertionError("compatible four-line union was duplicated")
                seen.add(union)
                answer.append(union)
    return tuple(answer)


def bipoly_add(left, right):
    answer = defaultdict(int)
    for monomial, coefficient in left.items():
        answer[monomial] += coefficient
    for monomial, coefficient in right.items():
        answer[monomial] += coefficient
    return {monomial: coefficient for monomial, coefficient in answer.items() if coefficient}


def bipoly_mul(left, right):
    answer = defaultdict(int)
    for (left_q, left_u), left_coefficient in left.items():
        for (right_q, right_u), right_coefficient in right.items():
            answer[left_q + right_q, left_u + right_u] += (
                left_coefficient * right_coefficient
            )
    return {monomial: coefficient for monomial, coefficient in answer.items() if coefficient}


def bipoly_pow(poly, exponent):
    answer = {(0, 0): 1}
    for _ in range(exponent):
        answer = bipoly_mul(answer, poly)
    return answer


def bipoly_from_q(poly):
    return {(degree, 0): coefficient for degree, coefficient in enumerate(poly) if coefficient}


def bipoly_eval_marker(poly, marker):
    answer = ()
    powers = {0: (1,)}
    for (q_degree, u_degree), coefficient in poly.items():
        if u_degree not in powers:
            powers[u_degree] = poly_pow(marker, u_degree)
        term = tuple(coefficient * value for value in powers[u_degree])
        answer = poly_add(answer, poly_shift(term, q_degree))
    return answer


def bipoly_substitute_phi(poly):
    phi = {(0, 0): 1, (1, 1): 1}
    answer = {}
    powers = {0: {(0, 0): 1}}
    for (q_degree, u_degree), coefficient in poly.items():
        if u_degree not in powers:
            powers[u_degree] = bipoly_pow(phi, u_degree)
        term = {
            (degree_q + q_degree, degree_u): coefficient * value
            for (degree_q, degree_u), value in powers[u_degree].items()
        }
        answer = bipoly_add(answer, term)
    return answer


def bipoly_coefficient_rows(poly):
    maximum_u = max(u_degree for _, u_degree in poly)
    rows = []
    for u_degree in range(maximum_u + 1):
        coefficients = defaultdict(int)
        for (q_degree, current_u), coefficient in poly.items():
            if current_u == u_degree:
                coefficients[q_degree] += coefficient
        maximum_q = max(coefficients, default=-1)
        rows.append([coefficients[degree] for degree in range(maximum_q + 1)])
    return rows


def cap_tensor(lines, common, exposed):
    groups = []
    for vertices, word in lines:
        grouped = defaultdict(list)
        for state in line_family(vertices, word):
            grouped[restrict_state(state, common)].append(state)
        groups.append(grouped)
    answer: defaultdict[tuple[frozenset, frozenset], tuple[int, ...]] = defaultdict(tuple)
    for common_state in groups[0]:
        for first, second in product(groups[0][common_state], groups[1][common_state]):
            external0 = restrict_state(first, exposed[0])
            external1 = restrict_state(second, exposed[1])
            external_union = external0 | external1
            answer[external0, external1] = poly_add(
                answer[external0, external1],
                poly_shift((1,), len((first | second) - external_union)),
            )
    return dict(answer)


def contract_square(tensor) -> tuple[int, ...]:
    answer: tuple[int, ...] = ()
    for exposed, weight in tensor.items():
        exposed_union = frozenset().union(*exposed)
        answer = poly_add(answer, poly_shift(weight, len(exposed_union)))
    return answer


def column_type(column: tuple[frozenset, frozenset]) -> str:
    _, f_state = column
    if ("4",) not in f_state:
        return "X"
    if canon_path(("w", "4")) in f_state:
        return "Y"
    return "Z"


def tensor_rows_columns(tensor):
    rows = sorted({(key[0], key[1]) for key in tensor}, key=str)
    columns = sorted({(key[2], key[3]) for key in tensor}, key=str)
    return rows, columns


def tensor_entry(tensor, row, column) -> tuple[int, ...]:
    return tensor.get(row + column, ())


def normalized_a2_label(
    vertices: tuple[str, str], orientation: str, state: frozenset[tuple[str, ...]]
) -> str:
    left, right = vertices
    bits = (
        int((left,) in state),
        int((right,) in state),
        int(canon_path(vertices) in state),
    )
    if orientation == "L":
        bits = (bits[1], bits[0], bits[2])
    return {
        (0, 0, 0): "0",
        (0, 1, 0): "H",
        (1, 0, 0): "T",
        (1, 0, 1): "TM",
        (1, 1, 0): "TH",
        (1, 1, 1): "THM",
    }[bits]


def boundary_labels(opposite: bool, rows, columns):
    row_config = opposite_boundaries(MINIMAL_ROWS) if opposite else MINIMAL_ROWS
    column_config = (
        opposite_boundaries(MINIMAL_COLUMNS) if opposite else MINIMAL_COLUMNS
    )
    row_labels = [
        normalized_a2_label(("2", "v"), row_config[0][1][0], first)
        + ","
        + normalized_a2_label(("3", "v"), row_config[1][1][0], second)
        for first, second in rows
    ]
    column_labels = [
        normalized_a2_label(("w", "5"), column_config[0][1][1], first)
        + ","
        + normalized_a2_label(("w", "4"), column_config[1][1][1], second)
        for first, second in columns
    ]
    if len(set(row_labels)) != 18 or len(set(column_labels)) != 18:
        raise AssertionError("normalized minimal boundary labels collided")
    return row_labels, column_labels


def carrier_caps(rows):
    exposed = (rows[0][2], rows[1][2])
    t3_lines = tuple(
        (vertices + ("5",), word + "R") for vertices, word, _ in rows
    )
    t4_lines = tuple(
        (vertices + ("5", "u"), word + "RR")
        for vertices, word, _ in rows
    )
    t3 = cap_tensor(t3_lines, ("v", "w", "5"), exposed)
    t4 = cap_tensor(t4_lines, ("v", "w", "5", "u"), exposed)
    return t3, t4


def verify_open_skein(rows, tensor, include_carriers: bool = True) -> dict[str, int]:
    row_keys, columns = tensor_rows_columns(tensor)
    types = [column_type(column) for column in columns]
    representatives = {kind: columns[types.index(kind)] for kind in "XYZ"}
    if {kind: types.count(kind) for kind in "XYZ"} != {"X": 6, "Y": 6, "Z": 6}:
        raise AssertionError("the short column cap did not split into 6+6+6 states")

    duplicate_checks = 0
    null_checks = 0
    for row in row_keys:
        values = {
            kind: tensor_entry(tensor, row, representatives[kind]) for kind in "XYZ"
        }
        relation = poly_add(
            poly_add(poly_shift(values["Z"], 2), poly_mul(q_integer(2), values["X"])),
            poly_neg(poly_mul(q_integer(3), values["Y"])),
        )
        if relation:
            raise AssertionError("q^2 Z+[2]X-[3]Y did not vanish")
        null_checks += 1
        for column, kind in zip(columns, types):
            if tensor_entry(tensor, row, column) != values[kind]:
                raise AssertionError("a short-cap column type was not duplicated")
            duplicate_checks += 1

    column_weights = {kind: () for kind in "XYZ"}
    for column, kind in zip(columns, types):
        column_weights[kind] = poly_add(
            column_weights[kind], poly_shift((1,), len(column[0] | column[1]))
        )
    expected_column_weights = {
        "X": poly_mul(q_integer(2), q_integer(3)),
        "Y": poly_shift(poly_mul(q_integer(2), q_integer(3)), 2),
        "Z": poly_shift(poly_mul(q_integer(2), q_integer(3)), 1),
    }
    if column_weights != expected_column_weights:
        raise AssertionError("unexpected X/Y/Z boundary weight sums")

    report = {
        "exposed_row_states": len(row_keys),
        "column_duplicate_entry_checks": duplicate_checks,
        "column_null_relation_checks": null_checks,
        "carrier_checks_performed": include_carriers,
    }
    if not include_carriers:
        return report

    t3, t4 = carrier_caps(rows)
    x_column = representatives["X"]
    y_column = representatives["Y"]
    for row in row_keys:
        if t3.get(row, ()) != poly_mul(
            q_factorial(3), tensor_entry(tensor, row, x_column)
        ):
            raise AssertionError("[3]! J_X=T3 failed on an exposed row state")
        if t4.get(row, ()) != poly_mul(
            q_factorial(4), tensor_entry(tensor, row, y_column)
        ):
            raise AssertionError("[4]! J_Y=T4 failed on an exposed row state")

    # Stronger carrier audit.  Refine T4 by the terminal A3 state J.  After
    # removing the weight of J, all 24 fibers must coincide for each exposed
    # row, and the empty-J fiber must be the literal Y slice.
    lines = tuple(
        (vertices + ("5", "u"), word + "RR")
        for vertices, word, _ in rows
    )
    common = ("v", "w", "5", "u")
    terminal = ("w", "5", "u")
    groups = []
    for vertices, word in lines:
        grouped = defaultdict(list)
        for state in line_family(vertices, word):
            grouped[restrict_state(state, common)].append(state)
        groups.append(grouped)
    fibers: defaultdict[tuple[tuple[frozenset, frozenset], frozenset], tuple[int, ...]] = (
        defaultdict(tuple)
    )
    for common_state in groups[0]:
        terminal_state = restrict_state(common_state, terminal)
        for first, second in product(
            groups[0][common_state], groups[1][common_state]
        ):
            row = (
                restrict_state(first, rows[0][2]),
                restrict_state(second, rows[1][2]),
            )
            boundary = row[0] | row[1] | terminal_state
            fibers[row, terminal_state] = poly_add(
                fibers[row, terminal_state],
                poly_shift((1,), len((first | second) - boundary)),
            )
    terminal_states = sorted({state for _, state in fibers}, key=str)
    if len(terminal_states) != 24:
        raise AssertionError("the terminal A3 did not have 24 ORT states")
    empty = frozenset()
    uniform_checks = 0
    empty_fiber_checks = 0
    for row in row_keys:
        values = [fibers.get((row, state), ()) for state in terminal_states]
        if len(set(values)) != 1:
            raise AssertionError("normalized terminal A3 fibers were not uniform")
        uniform_checks += len(values)
        if fibers.get((row, empty), ()) != tensor_entry(tensor, row, y_column):
            raise AssertionError("the Y slice was not the empty terminal fiber")
        empty_fiber_checks += 1
    report.update(
        {
            "T3_cap_transfer_checks": len(row_keys),
            "T4_cap_transfer_checks": len(row_keys),
            "normalized_terminal_A3_uniformity_checks": uniform_checks,
            "Y_equals_empty_terminal_fiber_checks": empty_fiber_checks,
        }
    )
    return report


def through_rows(length: int, word: str):
    if len(word) != length:
        raise ValueError("tail orientation word has the wrong length")
    tail = tuple(f"x{index}" for index in range(length, 0, -1)) + ("2",)
    first = (tail + ("v", "w"), word + "RR", tail + ("v",))
    return (first, MINIMAL_ROWS[1])


def formula_profile(length: int) -> tuple[int, ...]:
    t4_profile = poly_mul(q_integer(6), q_factorial(length + 6))
    t3_profile = poly_mul(q_integer(5), q_factorial(length + 5))
    answer = divide_by_q(poly_sub(t4_profile, t3_profile))
    positive = poly_mul(
        q_factorial(length + 5),
        poly_add(
            poly_mul(q_integer(5), q_integer(length + 6)),
            poly_shift(q_integer(length + 1), 4),
        ),
    )
    if answer != positive:
        raise AssertionError("the carrier difference and positive formula disagree")
    return answer


def two_tail_columns(length: int):
    """Right-hand lines for an equioriented tail leaving vertex 5."""

    outgoing = ("5",) + tuple(f"y{index}" for index in range(1, length + 1))
    first = (
        ("v", "w") + outgoing,
        "R" * (length + 2),
        ("w",) + outgoing,
    )
    return (first, MINIMAL_COLUMNS[1])


def two_tail_joint_square(incoming: int, outgoing: int):
    """Build the four-line ORT square for A_(incoming,outgoing)."""

    rows = through_rows(incoming, "R" * incoming)
    columns = two_tail_columns(outgoing)
    return joint_square(rows, columns)


def two_tail_formula_profile(incoming: int, outgoing: int) -> tuple[int, ...]:
    total = incoming + outgoing
    return poly_mul(
        q_factorial(total + 5),
        poly_add(
            poly_mul(q_integer(5), q_integer(total + 6)),
            poly_shift(
                poly_mul(q_integer(incoming + 1), q_integer(outgoing + 1)),
                4,
            ),
        ),
    )


def all_words(length: int):
    return ("".join(letters) for letters in product("LR", repeat=length))


def verify_reflected_terminal_dynamics():
    rows = opposite_boundaries(MINIMAL_ROWS)
    columns = opposite_boundaries(MINIMAL_COLUMNS)
    states = compatible_global_states(rows, columns)
    terminal_chain = frozenset(
        {
            canon_path(("2",)),
            canon_path(("v", "2")),
            canon_path(("w", "v", "2")),
            canon_path(("5", "w", "v", "2")),
        }
    )
    exceptional = canon_path(("4", "w", "v", "2"))
    actual = [defaultdict(int), defaultdict(int)]
    for state in states:
        epsilon = int(exceptional in state)
        actual[epsilon][len(state), len(state & terminal_chain)] += 1
    actual = [dict(poly) for poly in actual]

    one_plus_qu = {(0, 0): 1, (1, 1): 1}
    one_plus_q_plus_q2u = {(0, 0): 1, (1, 0): 1, (2, 1): 1}
    one_plus_q2_plus_q3u = {(0, 0): 1, (2, 0): 1, (3, 1): 1}
    last_factor = bipoly_add(
        bipoly_from_q(poly_mul(q_integer(5), q_integer(5))),
        {
            (degree + 4, 1): coefficient
            for degree, coefficient in enumerate(q_integer(6))
        },
    )
    expected_a = bipoly_from_q(poly_mul(q_integer(2), q_integer(3)))
    for factor in (
        one_plus_qu,
        one_plus_q_plus_q2u,
        one_plus_q2_plus_q3u,
        last_factor,
    ):
        expected_a = bipoly_mul(expected_a, factor)
    expected_b = {(6, 1): 1}
    for factor in (
        bipoly_from_q(q_integer(2)),
        one_plus_qu,
        one_plus_q_plus_q2u,
        last_factor,
    ):
        expected_b = bipoly_mul(expected_b, factor)
    if actual != [expected_a, expected_b]:
        raise AssertionError("the reflected marked minimal seed did not factor")
    seed_profile = poly_add(
        bipoly_eval_marker(actual[0], (1,)),
        bipoly_eval_marker(actual[1], (1,)),
    )
    if seed_profile != formula_profile(0):
        raise AssertionError("the reflected marked seed lost the minimal profile")

    dynamics_checks = []
    current_a, current_b = actual
    phi = {(0, 0): 1, (1, 1): 1}
    for length in range(5):
        dynamic_profile = poly_add(
            bipoly_eval_marker(current_a, (1,)),
            bipoly_eval_marker(current_b, (1,)),
        )
        marker = q_integer(length + 1)
        closed_a = poly_mul(
            q_factorial(length + 1),
            bipoly_eval_marker(actual[0], marker),
        )
        b_coefficient = (1,)
        for width in range(3, length + 3):
            b_coefficient = poly_mul(b_coefficient, q_integer(width))
        closed_b = poly_mul(
            b_coefficient,
            bipoly_eval_marker(actual[1], marker),
        )
        closed_profile = poly_add(closed_a, closed_b)
        expected_profile = formula_profile(length)
        if dynamic_profile != closed_profile or closed_profile != expected_profile:
            raise AssertionError("reflected marker dynamics did not telescope")
        dynamics_checks.append(
            {
                "tail_length": length,
                "indecomposables": len(expected_profile) - 1,
                "closed_sets": sum(expected_profile),
                "dynamics_equals_closed_solution_equals_formula": True,
            }
        )
        if length < 4:
            substituted_a = bipoly_substitute_phi(current_a)
            substituted_b = bipoly_substitute_phi(current_b)
            current_a = bipoly_mul(
                phi, bipoly_add(substituted_a, substituted_b)
            )
            current_b = bipoly_mul({(2, 1): 1}, substituted_b)

    return {
        "literal_opposite_seed_compatible_unions": len(states),
        "terminal_chain": ["S_2", "v-2", "w-v-2", "5-w-v-2"],
        "exceptional_carrier": "4-w-v-2",
        "seed_omits_exceptional_closed_sets": sum(actual[0].values()),
        "seed_contains_exceptional_closed_sets": sum(actual[1].values()),
        "seed_A_coefficients_by_u_degree": bipoly_coefficient_rows(actual[0]),
        "seed_B_coefficients_by_u_degree": bipoly_coefficient_rows(actual[1]),
        "seed_factor_A": (
            "[2][3](1+qu)(1+q+q^2u)(1+q^2+q^3u)"
            "([5]^2+q^4[6]u)"
        ),
        "seed_factor_B": (
            "q^6u[2](1+qu)(1+q+q^2u)([5]^2+q^4[6]u)"
        ),
        "dynamics": (
            "phi(u)=1+qu; A_s(u)=phi(u)(A_{s-1}(phi(u))+"
            "B_{s-1}(phi(u))); B_s(u)=q^2u B_{s-1}(phi(u))"
        ),
        "closed_solution": (
            "R_Q(A_s^op)=[s+1]!A_0([s+1])"
            "+([s+2]!/[2])B_0([s+1])"
        ),
        "symbolic_dynamics_checks": dynamics_checks,
    }


def verify_minimal_square():
    tensor, boundary_tuples = joint_square(MINIMAL_ROWS, MINIMAL_COLUMNS)
    opposite_tensor, opposite_boundary_tuples = joint_square(
        opposite_boundaries(MINIMAL_ROWS), opposite_boundaries(MINIMAL_COLUMNS)
    )
    rows, columns = tensor_rows_columns(tensor)
    opposite_rows, opposite_columns = tensor_rows_columns(opposite_tensor)
    row_labels, column_labels = boundary_labels(False, rows, columns)
    opposite_row_labels, opposite_column_labels = boundary_labels(
        True, opposite_rows, opposite_columns
    )
    transpose_checks = 0
    for row, row_label in zip(rows, row_labels):
        opposite_column = opposite_columns[opposite_column_labels.index(row_label)]
        for column, column_label in zip(columns, column_labels):
            opposite_row = opposite_rows[opposite_row_labels.index(column_label)]
            if tensor_entry(tensor, row, column) != tensor_entry(
                opposite_tensor, opposite_row, opposite_column
            ):
                raise AssertionError("the normalized square did not transpose")
            transpose_checks += 1

    profile = contract_square(tensor)
    opposite_profile = contract_square(opposite_tensor)
    nerve = poly_mul(q_factorial(3), q_integer(5))
    nerve = poly_mul(nerve, q_integer(5))
    nerve = poly_mul(nerve, q_integer(5))
    nerve = poly_mul(nerve, q_integer(5))
    defect = poly_sub(profile, nerve)
    expected_defect = poly_shift(
        poly_neg(poly_mul(poly_mul(q_integer(2), q_integer(3)), q_integer(5))),
        8,
    )
    if profile != opposite_profile or defect != expected_defect:
        raise AssertionError("minimal profile/opposite/nerve defect control failed")

    return {
        "compatible_boundary_tuples_Q": boundary_tuples,
        "compatible_boundary_tuples_Q_op": opposite_boundary_tuples,
        "profile": list(profile),
        "closed_sets": sum(profile),
        "nerve_profile": list(nerve),
        "nerve_closed_sets": sum(nerve),
        "defect": list(defect),
        "defect_expression": "-q^8 [2]_q [3]_q [5]_q",
        "normalized_transpose_entry_checks": transpose_checks,
        "open_skein": verify_open_skein(MINIMAL_ROWS, tensor),
    }


def verify_sweep():
    cases = []
    profiles_by_length = {}
    selected = [(length, word) for length in range(3) for word in all_words(length)]
    selected.append((3, "RRR"))
    for length, word in selected:
        rows = through_rows(length, word)
        tensor, boundary_tuples = joint_square(rows, MINIMAL_COLUMNS)
        opposite_tensor, opposite_boundary_tuples = joint_square(
            opposite_boundaries(rows), opposite_boundaries(MINIMAL_COLUMNS)
        )
        profile = contract_square(tensor)
        opposite_profile = contract_square(opposite_tensor)
        expected = formula_profile(length)
        if profile != expected or opposite_profile != expected:
            raise AssertionError(
                f"formula or OP failed for tail length {length}, word {word!r}"
            )
        # T4 has two more vertices than the exposed row.  Its full ORT family
        # is intentionally checked through r=2; the r=3 case is retained as
        # a broader Q/Qop profile control without constructing a 9! cap.
        include_carriers = length <= 1 or (length == 2 and word == "RR")
        cap_checks = verify_open_skein(
            rows, tensor, include_carriers=include_carriers
        )
        indecomposables = (length * length + 11 * length + 38) // 2
        if len(profile) - 1 != indecomposables:
            raise AssertionError("unexpected indecomposable count")
        profiles_by_length[str(length)] = list(profile)
        cases.append(
            {
                "tail_length": length,
                "tail_orientation": word or "empty",
                "indecomposables": indecomposables,
                "closed_sets": sum(profile),
                "compatible_boundary_tuples_Q": boundary_tuples,
                "compatible_boundary_tuples_Q_op": opposite_boundary_tuples,
                "Q_equals_formula": True,
                "Q_op_equals_formula": True,
                **cap_checks,
            }
        )
    return {
        "scope": (
            "Every one of the 1+2+4 tail orientations for lengths 0,1,2, "
            "plus the equioriented word at length 3; both Q and "
            "the literal opposite are contracted exactly."
        ),
        "formula": (
            "q R_Q(A_{r,omega};q)=[6]_q[r+6]!_q-[5]_q[r+5]!_q; "
            "equivalently R_Q=[r+5]!_q([5]_q[r+6]_q+q^4[r+1]_q)"
        ),
        "profiles_by_tail_length": profiles_by_length,
        "cases": cases,
    }


def verify_two_tail_sweep():
    selected = [
        (incoming, outgoing)
        for incoming in range(3)
        for outgoing in range(3)
        if incoming + outgoing <= 3
    ]
    computed = {}
    boundary_tuples = {}
    for incoming, outgoing in selected:
        tensor, tuple_count = two_tail_joint_square(incoming, outgoing)
        profile = contract_square(tensor)
        expected = two_tail_formula_profile(incoming, outgoing)
        if profile != expected:
            raise AssertionError(
                "two-tail formula failed for "
                f"(r,s)=({incoming},{outgoing})"
            )
        computed[incoming, outgoing] = profile
        boundary_tuples[incoming, outgoing] = tuple_count

        # The largest checked main line has seven vertices and 40,320 ORT
        # states.  Retain only the contracted profile between cases.
        del tensor
        line_family.cache_clear()
        interval_keys.cache_clear()
        closed_codes.cache_clear()

    symmetry_checks = 0
    for incoming, outgoing in selected:
        if computed[incoming, outgoing] != computed[outgoing, incoming]:
            raise AssertionError(
                "two-tail reflection symmetry failed for "
                f"(r,s)=({incoming},{outgoing})"
            )
        symmetry_checks += 1

    profiles_by_unordered_pair = {}
    for incoming, outgoing in selected:
        key = f"{min(incoming, outgoing)},{max(incoming, outgoing)}"
        profiles_by_unordered_pair.setdefault(
            key, list(computed[incoming, outgoing])
        )

    cases = []
    for incoming, outgoing in selected:
        profile = computed[incoming, outgoing]
        total = incoming + outgoing
        indecomposables = (total * total + 11 * total + 38) // 2
        if len(profile) - 1 != indecomposables:
            raise AssertionError("unexpected two-tail indecomposable count")
        cases.append(
            {
                "incoming_tail_length_r": incoming,
                "outgoing_tail_length_s": outgoing,
                "indecomposables": indecomposables,
                "closed_sets": sum(profile),
                "compatible_boundary_tuples_Q": boundary_tuples[
                    incoming, outgoing
                ],
                "Q_equals_formula": True,
                "Q_equals_swapped_profile": True,
            }
        )

    return {
        "scope": (
            "Every equioriented pair 0<=r,s<=2 with r+s<=3; each quotient "
            "profile is contracted from its own four-line ORT square, and "
            "the profiles for (r,s) and (s,r) are compared coefficientwise."
        ),
        "formula": (
            "R_Q(A_(r,s);q)=[r+s+5]!_q"
            "([5]_q[r+s+6]_q+q^4[r+1]_q[s+1]_q)"
        ),
        "opposite_relabeling": "A_(r,s)^op is isomorphic to A_(s,r)",
        "ordered_reflection_checks": symmetry_checks,
        "profiles_by_unordered_pair": profiles_by_unordered_pair,
        "cases": cases,
    }


def verify_qpa_control():
    config = {
        "vertices": ["x", "2", "v", "3", "w", "4", "5"],
        "arrows": [
            ("a", "x", "2"),
            ("b", "2", "v"),
            ("c", "v", "3"),
            ("e", "v", "w"),
            ("f", "4", "w"),
            ("g", "w", "5"),
        ],
        "mono": [["b", "c"], ["f", "g"]],
        "bi": [],
    }
    quotient, submodule, error = profiles(config)
    if error:
        raise RuntimeError(error)
    opposite, _, opposite_error = profiles(op_cfg(config), want_sub=False)
    if opposite_error:
        raise RuntimeError(opposite_error)
    expected = list(formula_profile(1))
    if quotient != submodule or quotient != opposite or quotient != expected:
        raise AssertionError("independent GF(2) Q/S/Qop control failed")
    return {
        "scope": (
            "Tail length 1 with arrow x->2: exact QPA over GF(2), quotient "
            "trace Horn closure, submodule joint-kernel Horn closure, and the "
            "literal opposite presentation."
        ),
        "indecomposables": len(quotient) - 1,
        "profile_Q": quotient,
        "profile_S": submodule,
        "profile_Q_op": opposite,
        "closed_sets": sum(quotient),
        "Q_equals_S_equals_Q_op": True,
    }


def report():
    return {
        "schema": "op_invariance_double_fork_through_arm_skein_v2",
        "date": "2026-07-13",
        "command": (
            "bash tools/uv-run python experiments/op-invariance/"
            "double_fork_through_arm_skein_certificate.py"
        ),
        "conventions": CONVENTIONS,
        "minimal_K22_packet": verify_minimal_square(),
        "reflected_terminal_carrier": verify_reflected_terminal_dynamics(),
        "through_arm_ORT_sweep": verify_sweep(),
        "independent_QPA_control": verify_qpa_control(),
    }


def two_tail_report():
    return {
        "schema": "op_invariance_two_tail_double_fork_v1",
        "date": "2026-07-13",
        "command": (
            "bash tools/uv-run python experiments/op-invariance/"
            "double_fork_through_arm_skein_certificate.py --two-tail"
        ),
        "conventions": TWO_TAIL_CONVENTIONS,
        "two_tail_ORT_sweep": verify_two_tail_sweep(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Verify the one-tail or two-tail double-fork certificate."
    )
    parser.add_argument(
        "--two-tail",
        action="store_true",
        help="run the separate finite two-tail ORT sweep",
    )
    args = parser.parse_args()

    if args.two_tail:
        actual = two_tail_report()
        expected_path = TWO_TAIL_EXPECTED
    else:
        actual = report()
        expected_path = EXPECTED
    if not expected_path.exists():
        print(json.dumps(actual, indent=2))
        raise SystemExit(f"missing checked certificate: {expected_path}")
    expected = json.loads(expected_path.read_text(encoding="utf-8"))
    if actual != expected:
        raise AssertionError("recomputed report differs from checked certificate")
    print(f"conventions: {actual['conventions']}")
    print(f"verified schema: {actual['schema']}")
    if args.two_tail:
        sweep = actual["two_tail_ORT_sweep"]
        print(sweep["formula"])
        print(
            "two-tail ORT cases: "
            + str(len(sweep["cases"]))
            + "; ordered reflection checks: "
            + str(sweep["ordered_reflection_checks"])
        )
        print(f"matched {expected_path}")
        return
    print(
        "minimal defect: "
        + actual["minimal_K22_packet"]["defect_expression"]
    )
    print(actual["through_arm_ORT_sweep"]["formula"])
    print(
        "ORT cases: "
        + str(len(actual["through_arm_ORT_sweep"]["cases"]))
        + "; independent QPA closed sets: "
        + str(actual["independent_QPA_control"]["closed_sets"])
    )
    print(f"matched {expected_path}")


if __name__ == "__main__":
    main()
