"""Exact joint-square transfer certificate for two adjacent gentle crossings.

The verifier uses the ORT type-A quotient-closed systems on the eight clean
maximal strings.  It contracts four overlapping line systems only after their
full row/column A3 (or A4) states have been identified.  Thus the repeated A2
boundary and quotient closure under direct sums are retained.

This is a fixed certificate: it recomputes the report and compares it with the
checked-in JSON rather than overwriting evidence.
"""

from __future__ import annotations

import json
from collections import defaultdict
from itertools import permutations, product
from pathlib import Path

import sympy as sp

from subcat.ort_linear_a import ort_slots, sink_first_order, sorting_positions


ROOT = Path(__file__).resolve().parents[2]
EXPECTED = ROOT / "data/op-invariance/adjacent_crossing_square_tensor.json"
Q = sp.symbols("q")
STATE_ORDER = ("0", "H", "T", "TM", "TH", "THM")


def poly_add(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    size = max(len(left), len(right))
    return tuple(
        (left[i] if i < len(left) else 0) + (right[i] if i < len(right) else 0)
        for i in range(size)
    )


def poly_mul(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    answer = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            answer[i + j] += a * b
    return tuple(answer)


def poly_shift(poly: tuple[int, ...], amount: int) -> tuple[int, ...]:
    return (0,) * amount + poly


def poly_expr(poly: tuple[int, ...]) -> sp.Expr:
    return sum(coefficient * Q**degree for degree, coefficient in enumerate(poly))


def canon_path(vertices: tuple[str, ...] | list[str]) -> tuple[str, ...]:
    path = tuple(vertices)
    reverse = tuple(reversed(path))
    return min(path, reverse)


def all_interval_keys(vertices: tuple[str, ...]) -> frozenset[tuple[str, ...]]:
    return frozenset(
        canon_path(vertices[left:right])
        for left in range(len(vertices))
        for right in range(left + 1, len(vertices) + 1)
    )


def closed_codes(size: int, orientation: str) -> tuple[frozenset[tuple[int, int]], ...]:
    c_order = sink_first_order(size, orientation)
    slots = ort_slots(size, c_order)
    answer = []
    for permutation in permutations(range(1, size + 2)):
        fired = sorting_positions(permutation, c_order)
        answer.append(
            frozenset(root for position, root in slots.items() if position not in fired)
        )
    if len(set(answer)) != len(answer):
        raise AssertionError("ORT did not produce distinct quotient-closed sets")
    return tuple(answer)


def line_family(
    vertices: tuple[str, ...], orientation: str
) -> tuple[frozenset[tuple[str, ...]], ...]:
    answer = []
    for code in closed_codes(len(vertices), orientation):
        answer.append(
            frozenset(canon_path(vertices[left - 1 : right]) for left, right in code)
        )
    if len(set(answer)) != len(answer):
        raise AssertionError("global path labels collided inside a clean line")
    return tuple(answer)


def restrict(
    state: frozenset[tuple[str, ...]], vertices: tuple[str, ...]
) -> frozenset[tuple[str, ...]]:
    return state & all_interval_keys(vertices)


def complement(word: str) -> str:
    return "".join("L" if letter == "R" else "R" for letter in word)


def normalized_state_label(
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


def overlap_kernel(
    full_vertices: tuple[str, ...],
    orientation: str,
    left_vertices: tuple[str, ...],
    right_vertices: tuple[str, ...],
) -> dict[
    tuple[frozenset[tuple[str, ...]], frozenset[tuple[str, ...]]], tuple[int, ...]
]:
    answer: defaultdict[
        tuple[frozenset[tuple[str, ...]], frozenset[tuple[str, ...]]],
        tuple[int, ...],
    ] = defaultdict(tuple)
    for state in line_family(full_vertices, orientation):
        left = restrict(state, left_vertices)
        right = restrict(state, right_vertices)
        boundary = left | right
        key = (left, right)
        answer[key] = poly_add(answer[key], poly_shift((1,), len(state - boundary)))
    return dict(answer)


def six_state_matrix(orientation: str) -> list[list[list[int]]]:
    vertices = ("L", "C", "R")
    kernel = overlap_kernel(vertices, orientation, vertices[:2], vertices[1:])
    left_states = {
        normalized_state_label(vertices[:2], orientation[0], state): state
        for state, _ in kernel
    }
    right_states = {
        normalized_state_label(vertices[1:], orientation[1], state): state
        for _, state in kernel
    }
    if set(left_states) != set(STATE_ORDER) or set(right_states) != set(STATE_ORDER):
        raise AssertionError("six A2 states were not recovered")
    return [
        [list(kernel.get((left_states[row], right_states[column]), ())) for column in STATE_ORDER]
        for row in STATE_ORDER
    ]


MINIMAL_ROWS = (
    (("2", "v", "w"), "RR", ("2", "v")),
    (("3", "v", "w"), "LR", ("3", "v")),
)
MINIMAL_COLS = (
    (("v", "w", "5"), "RR", ("w", "5")),
    (("v", "w", "4"), "RL", ("w", "4")),
)
ASYMMETRIC_ROWS = (
    MINIMAL_ROWS[0],
    (("7", "3", "v", "w"), "LLR", ("7", "3", "v")),
)


def opposite_boundaries(boundaries):
    return tuple((vertices, complement(word), exposed) for vertices, word, exposed in boundaries)


def joint_square(rows, columns):
    common = ("v", "w")
    row_groups = []
    column_groups = []
    for vertices, orientation, _ in rows:
        grouped = defaultdict(list)
        for state in line_family(vertices, orientation):
            grouped[restrict(state, common)].append(state)
        row_groups.append(grouped)
    for vertices, orientation, _ in columns:
        grouped = defaultdict(list)
        for state in line_family(vertices, orientation):
            grouped[restrict(state, common)].append(state)
        column_groups.append(grouped)

    kernels = {}
    for row, (row_vertices, row_word, _) in enumerate(rows):
        for column, (column_vertices, column_word, _) in enumerate(columns):
            full_vertices = row_vertices + column_vertices[2:]
            full_word = row_word + column_word[1:]
            kernels[row, column] = overlap_kernel(
                full_vertices, full_word, row_vertices, column_vertices
            )

    tensor = defaultdict(tuple)
    compatible_boundary_tuples = 0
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
                restrict(row0, rows[0][2]),
                restrict(row1, rows[1][2]),
                restrict(column0, columns[0][2]),
                restrict(column1, columns[1][2]),
            )
            boundary_union = row0 | row1 | column0 | column1
            exposed_union = frozenset().union(*exposed)
            weight = poly_shift(weight, len(boundary_union - exposed_union))
            tensor[exposed] = poly_add(tensor[exposed], weight)
            compatible_boundary_tuples += 1
    return dict(tensor), compatible_boundary_tuples


def square_matrix(tensor):
    rows = sorted({(key[0], key[1]) for key in tensor}, key=str)
    columns = sorted({(key[2], key[3]) for key in tensor}, key=str)
    matrix = sp.zeros(len(rows), len(columns))
    row_index = {state: position for position, state in enumerate(rows)}
    column_index = {state: position for position, state in enumerate(columns)}
    for (row0, row1, column0, column1), polynomial in tensor.items():
        matrix[row_index[row0, row1], column_index[column0, column1]] = poly_expr(polynomial)
    return rows, columns, matrix


def minimal_labels(opposite: bool, rows, columns):
    row_config = opposite_boundaries(MINIMAL_ROWS) if opposite else MINIMAL_ROWS
    column_config = opposite_boundaries(MINIMAL_COLS) if opposite else MINIMAL_COLS
    row_labels = [
        normalized_state_label(("2", "v"), row_config[0][1][0], first)
        + ","
        + normalized_state_label(("3", "v"), row_config[1][1][0], second)
        for first, second in rows
    ]
    column_labels = [
        normalized_state_label(("w", "5"), column_config[0][1][1], first)
        + ","
        + normalized_state_label(("w", "4"), column_config[1][1][1], second)
        for first, second in columns
    ]
    if len(set(row_labels)) != 18 or len(set(column_labels)) != 18:
        raise AssertionError("normalized minimal boundary labels collided")
    return row_labels, column_labels


def cap_tensor(lines, common, exposed, opposite=False, reverse_output=False):
    groups = []
    for vertices, word in lines:
        if opposite:
            word = complement(word)
        grouped = defaultdict(list)
        for state in line_family(vertices, word):
            grouped[restrict(state, common)].append(state)
        groups.append(grouped)
    answer = defaultdict(tuple)
    for common_state in groups[0]:
        for first, second in product(groups[0][common_state], groups[1][common_state]):
            external0 = restrict(first, exposed[0])
            external1 = restrict(second, exposed[1])
            key = (external1, external0) if reverse_output else (external0, external1)
            external_union = external0 | external1
            answer[key] = poly_add(
                answer[key], poly_shift((1,), len((first | second) - external_union))
            )
    return dict(answer)


def minimal_caps(opposite=False):
    left = cap_tensor(
        ((("2", "v", "1"), "RL"), (("1", "v", "3"), "RR")),
        common=("1", "v"),
        exposed=(("2", "v"), ("3", "v")),
        opposite=opposite,
    )
    right = cap_tensor(
        ((("4", "w", "6"), "RR"), (("5", "w", "6"), "LR")),
        common=("w", "6"),
        exposed=(("w", "4"), ("w", "5")),
        opposite=opposite,
        reverse_output=True,
    )
    return left, right


def asymmetric_caps(opposite=False):
    left = cap_tensor(
        ((("2", "v", "1"), "RL"), (("1", "v", "3", "7"), "RRR")),
        common=("1", "v"),
        exposed=(("2", "v"), ("v", "3", "7")),
        opposite=opposite,
    )
    _, right = minimal_caps(opposite)
    return left, right


def contract(tensor, left_cap, right_cap) -> tuple[int, ...]:
    answer: tuple[int, ...] = ()
    for (row0, row1, column0, column1), square_weight in tensor.items():
        left_weight = left_cap.get((row0, row1), ())
        right_weight = right_cap.get((column0, column1), ())
        if not left_weight or not right_weight:
            continue
        exposed_size = len(row0 | row1 | column0 | column1)
        term = poly_shift(
            poly_mul(poly_mul(square_weight, left_weight), right_weight), exposed_size
        )
        answer = poly_add(answer, term)
    return answer


def minimal_compression(tensor, rows, columns, matrix):
    left_module_b = canon_path(("2", "v"))
    left_module_c = canon_path(("3", "v"))
    central_v = ("v",)
    row_patterns = []
    row_type_map = {
        (0, 0, 0): 0,
        (0, 1, 0): 1,
        (1, 0, 0): 1,
        (1, 0, 1): 2,
        (1, 1, 0): 3,
        (1, 1, 1): 4,
    }
    for first, second in rows:
        pattern = (
            int(central_v in first or central_v in second),
            int(left_module_b in first),
            int(left_module_c in second),
        )
        row_patterns.append(row_type_map[pattern])

    outer_simple_f = ("4",)
    module_f = canon_path(("w", "4"))
    column_patterns = []
    for _, second in columns:
        if outer_simple_f not in second:
            column_patterns.append("X")
        elif module_f in second:
            column_patterns.append("Y")
        else:
            column_patterns.append("Z")

    a = 1 + Q
    b = 1 + Q + Q**2
    c = 1 + Q**2
    d = sum(Q**degree for degree in range(5))
    xy = (
        (sp.Integer(1), sp.Integer(1)),
        (b, a * c),
        (b * c, c * d),
        (b**2, a**2 * c**2),
        (b**2 * c, a * c**2 * d),
    )
    column_vector = {
        "X": (sp.Integer(1), sp.Integer(0)),
        "Y": (sp.Integer(0), sp.Integer(1)),
        "Z": (-a / Q**2, b / Q**2),
    }
    for row, row_type in enumerate(row_patterns):
        for column, column_type in enumerate(column_patterns):
            predicted = sum(
                xy[row_type][coordinate] * column_vector[column_type][coordinate]
                for coordinate in range(2)
            )
            if sp.cancel(matrix[row, column] - predicted) != 0:
                raise AssertionError("rank-two square factorization failed")
    row_counts = [row_patterns.count(kind) for kind in range(5)]
    column_counts = [column_patterns.count(kind) for kind in ("X", "Y", "Z")]
    if row_counts != [4, 6, 4, 2, 2] or column_counts != [6, 6, 6]:
        raise AssertionError("unexpected square compression multiplicities")
    return {
        "row_type_features": [
            "R0: (s,m_b,m_c)=(0,0,0)",
            "R1: (0,1,0) or (1,0,0)",
            "R2: (1,0,1)",
            "R3: (1,1,0)",
            "R4: (1,1,1)",
        ],
        "row_type_multiplicities": row_counts,
        "column_types": {
            "X": "S_4 absent",
            "Y": "M(f) present",
            "Z": "S_4 present and M(f) absent",
        },
        "column_type_multiplicities": column_counts,
        "entry_table_coefficients": [
            [[int(value) for value in sp.Poly(sp.cancel(sum(
                xy[row_type][coordinate] * column_vector[column_type][coordinate]
                for coordinate in range(2)
            )), Q).all_coeffs()[::-1]] for column_type in ("X", "Y", "Z")]
            for row_type in range(5)
        ],
        "column_null_relation": "q^2 Z + [2] X - [3] Y = 0",
        "rank_witness_minor": "det [[R0X,R0Y],[R1X,R1Y]] = q^3",
        "duplicate_row_relations": 13,
        "additional_row_relations": 3,
        "duplicate_column_relations": 15,
        "additional_column_relations": 1,
    }


def matrix_rank_report(matrix: sp.Matrix) -> dict[str, int]:
    return {
        "generic_rank": int(matrix.rank()),
        "rank_at_q_1": int(matrix.subs(Q, 1).rank()),
    }


def compact_six_matrix(matrix: list[list[list[int]]]) -> list[str]:
    token = {(): "0", (1,): "1", (0, 1): "q", (1, 1): "1+q"}
    return [" ".join(token[tuple(entry)] for entry in row) for row in matrix]


def report() -> dict[str, object]:
    six_matrices = {word: six_state_matrix(word) for word in ("RR", "RL", "LR", "LL")}
    six_ranks = {}
    for word, matrix_data in six_matrices.items():
        matrix = sp.Matrix([[poly_expr(tuple(entry)) for entry in row] for row in matrix_data])
        six_ranks[word] = matrix_rank_report(matrix)

    minimal_tensor, minimal_tuples = joint_square(MINIMAL_ROWS, MINIMAL_COLS)
    minimal_rows, minimal_columns, minimal_matrix = square_matrix(minimal_tensor)
    minimal_left, minimal_right = minimal_caps(False)
    minimal_profile = contract(minimal_tensor, minimal_left, minimal_right)

    minimal_op_tensor, minimal_op_tuples = joint_square(
        opposite_boundaries(MINIMAL_ROWS), opposite_boundaries(MINIMAL_COLS)
    )
    minimal_op_rows, minimal_op_columns, minimal_op_matrix = square_matrix(minimal_op_tensor)
    minimal_op_left, minimal_op_right = minimal_caps(True)
    minimal_op_profile = contract(minimal_op_tensor, minimal_op_left, minimal_op_right)

    row_labels, column_labels = minimal_labels(False, minimal_rows, minimal_columns)
    op_row_labels, op_column_labels = minimal_labels(True, minimal_op_rows, minimal_op_columns)
    transpose_checks = 0
    for row, row_label in enumerate(row_labels):
        for column, column_label in enumerate(column_labels):
            opposite_entry = minimal_op_matrix[
                op_row_labels.index(column_label), op_column_labels.index(row_label)
            ]
            if sp.cancel(minimal_matrix[row, column] - opposite_entry) != 0:
                raise AssertionError("joint square did not transpose under total reversal")
            transpose_checks += 1

    asymmetric_tensor, asymmetric_tuples = joint_square(ASYMMETRIC_ROWS, MINIMAL_COLS)
    asymmetric_rows, asymmetric_columns, asymmetric_matrix = square_matrix(asymmetric_tensor)
    asymmetric_left, asymmetric_right = asymmetric_caps(False)
    asymmetric_profile = contract(asymmetric_tensor, asymmetric_left, asymmetric_right)
    asymmetric_op_tensor, asymmetric_op_tuples = joint_square(
        opposite_boundaries(ASYMMETRIC_ROWS), opposite_boundaries(MINIMAL_COLS)
    )
    _, _, asymmetric_op_matrix = square_matrix(asymmetric_op_tensor)
    asymmetric_op_left, asymmetric_op_right = asymmetric_caps(True)
    asymmetric_op_profile = contract(
        asymmetric_op_tensor, asymmetric_op_left, asymmetric_op_right
    )

    minimal_keys = frozenset().union(
        *(all_interval_keys(vertices) for vertices, _, _ in MINIMAL_ROWS + MINIMAL_COLS),
        all_interval_keys(("2", "v", "1")),
        all_interval_keys(("1", "v", "3")),
        all_interval_keys(("4", "w", "6")),
        all_interval_keys(("5", "w", "6")),
    )
    # Add the four cell-spanning modules, not contained in row/column boundaries.
    minimal_keys |= frozenset(
        canon_path(row_vertices + column_vertices[2:])
        for row_vertices, _, _ in MINIMAL_ROWS
        for column_vertices, _, _ in MINIMAL_COLS
    )
    asymmetric_keys = frozenset().union(
        *(all_interval_keys(vertices) for vertices, _, _ in ASYMMETRIC_ROWS + MINIMAL_COLS),
        all_interval_keys(("2", "v", "1")),
        all_interval_keys(("1", "v", "3", "7")),
        all_interval_keys(("4", "w", "6")),
        all_interval_keys(("5", "w", "6")),
    )
    for row_vertices, row_word, _ in ASYMMETRIC_ROWS:
        for column_vertices, column_word, _ in MINIMAL_COLS:
            asymmetric_keys |= all_interval_keys(row_vertices + column_vertices[2:])

    if minimal_profile != minimal_op_profile or asymmetric_profile != asymmetric_op_profile:
        raise AssertionError("the exact total contractions do not agree")

    return {
        "schema": "op_invariance_adjacent_crossing_square_tensor_v1",
        "date": "2026-07-13T14:18:00+09:00",
        "field_scope": "algebraically closed field; clean no-band string systems",
        "module_convention": "right modules",
        "closure_convention": "Fac(add C), including quotients of direct sums",
        "command": "bash tools/uv-run python experiments/op-invariance/adjacent_crossing_square_tensor.py",
        "six_state_A3_kernels": {
            "state_order": list(STATE_ORDER),
            "entry_encoding": "six whitespace-separated entries per row; entries are 0,1,q,1+q",
            "matrices": {
                word: compact_six_matrix(matrix) for word, matrix in six_matrices.items()
            },
            "ranks": six_ranks,
        },
        "minimal_adjacent_square": {
            "maximal_string_count": 8,
            "indecomposable_count": len(minimal_keys),
            "compatible_full_boundary_tuples": minimal_tuples,
            "opposite_compatible_full_boundary_tuples": minimal_op_tuples,
            "external_matrix_shape": list(minimal_matrix.shape),
            **matrix_rank_report(minimal_matrix),
            "opposite_external_matrix_shape": list(minimal_op_matrix.shape),
            "opposite_ranks": matrix_rank_report(minimal_op_matrix),
            "compression": minimal_compression(
                minimal_tensor, minimal_rows, minimal_columns, minimal_matrix
            ),
            "normalized_transpose_entry_checks": transpose_checks,
            "exact_square_identity": "J_op(column_label,row_label)=J_Q(row_label,column_label)",
            "profile_Q": list(minimal_profile),
            "profile_Q_op": list(minimal_op_profile),
            "graded_match": minimal_profile == minimal_op_profile,
            "closed_sets_each_side": sum(minimal_profile),
        },
        "asymmetric_one_arm_extension": {
            "maximal_string_count": 8,
            "indecomposable_count": len(asymmetric_keys),
            "compatible_full_boundary_tuples_Q": asymmetric_tuples,
            "compatible_full_boundary_tuples_Q_op": asymmetric_op_tuples,
            "external_matrix_shape_Q": list(asymmetric_matrix.shape),
            "Q_ranks": matrix_rank_report(asymmetric_matrix),
            "external_matrix_shape_Q_op": list(asymmetric_op_matrix.shape),
            "Q_op_ranks": matrix_rank_report(asymmetric_op_matrix),
            "square_transpose_or_invertible_gauge_possible": False,
            "profile_Q": list(asymmetric_profile),
            "profile_Q_op": list(asymmetric_op_profile),
            "graded_match_after_full_cap_contraction": asymmetric_profile
            == asymmetric_op_profile,
            "closed_sets_each_side": sum(asymmetric_profile),
        },
    }


def main() -> None:
    actual = report()
    expected = json.loads(EXPECTED.read_text(encoding="utf-8"))
    if actual != expected:
        raise AssertionError(json.dumps({"actual": actual, "expected": expected}, indent=2))
    print(json.dumps(actual, indent=2))


if __name__ == "__main__":
    main()
