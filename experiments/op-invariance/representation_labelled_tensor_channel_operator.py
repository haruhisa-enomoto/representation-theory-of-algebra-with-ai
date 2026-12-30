"""Build and audit the first unreduced representation-labelled channel operator.

The operator retains the tensor domain before sandwich multiplication:

    (L_A J_x)(s,m) tensor (J_y R_B)(m,t).

Independent labels on ``(x,y,s,m,t)`` give a universal linear tensor-channel
matrix.  The script computes its exact generic rank by matching a formal
feature-rank upper bound with an explicit specialization modulo 1,000,003.
It also audits quadratic fork features obtained without selecting a control:
on Q, all unordered pairs of source blocks of one prefix channel and middle;
on S, all unordered pairs of target blocks of one suffix channel and middle.
The crossing-specific fork label is retained as a regression witness.

Run at repository root:

    uv run python experiments/op-invariance/representation_labelled_tensor_channel_operator.py
"""

from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime
from itertools import permutations
import json
from pathlib import Path
import sys

from sympy import Matrix

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle
from subcat.nonsb_op_test import iter_bits
from subcat.qpa_pipeline_lib import run_gap_program
from subcat.stable_ideal_channels import (
    StableIdeals,
    exact_shadow_fibers,
    vertex_mask,
)


OUT_JSON = ROOT / "data/op-invariance/representation_labelled_tensor_channel_operator.json"
OUT_MD = ROOT / "results/op-invariance/representation_labelled_tensor_channel_operator.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/representation_labelled_tensor_channel_operator.py"
)
CONVENTIONS = (
    "right modules over GF(2); zero-based QPA indecomposable indices; "
    "stable Hom blocks use the oracle source-to-target convention modulo "
    "maps through injectives; L_A=U J_A and R_B=J_B V; the external "
    "filtered operator is linearized over F_1000003 and graded by kept-set "
    "rank; modular full rank certifies nonzero determinant over Q"
)
PRIME = 1_000_003
MASK64 = (1 << 64) - 1
CASES = (
    (0, "crossing", 7961),
    (1, "loop_two_exits", 1991),
    (2, "D5_hereditary", 519186),
    (3, "comm_square", 1934),
)


def splitmix64(value):
    value &= MASK64
    value = ((value ^ (value >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
    value = ((value ^ (value >> 27)) * 0x94D049BB133111EB) & MASK64
    return value ^ (value >> 31)


def coefficient(case_tag, rank, middle_position, left, right, width, seed):
    index = (
        (((case_tag + 1) * 64 + rank) * 32 + middle_position) * width + left
    ) * width + right
    index += (seed + 1) * 0x9E3779B185EBCA87
    return splitmix64(index) % PRIME


def rank_det_inverse_mod_p(matrix):
    size = len(matrix)
    width = len(matrix[0]) if matrix else 0
    rows = [
        [value % PRIME for value in row]
        + [int(i == j) for j in range(size)]
        for i, row in enumerate(matrix)
    ]
    rank = 0
    determinant = 1
    sign = 1
    for column in range(width):
        pivot = next(
            (index for index in range(rank, size) if rows[index][column]),
            None,
        )
        if pivot is None:
            continue
        if pivot != rank:
            rows[rank], rows[pivot] = rows[pivot], rows[rank]
            sign *= -1
        pivot_value = rows[rank][column]
        determinant = determinant * pivot_value % PRIME
        inverse = pow(pivot_value, -1, PRIME)
        rows[rank] = [(value * inverse) % PRIME for value in rows[rank]]
        for index in range(size):
            if index == rank or not rows[index][column]:
                continue
            value = rows[index][column]
            rows[index] = [
                (entry - value * pivot_entry) % PRIME
                for entry, pivot_entry in zip(rows[index], rows[rank], strict=True)
            ]
        rank += 1
        if rank == size:
            break
    determinant = determinant * sign % PRIME if size == width and rank == size else 0
    inverse = None
    if size == width and rank == size:
        inverse = [row[width:] for row in rows]
    return rank, determinant, inverse


def multiply_mod_p(left, right):
    return [
        [
            sum(a * b for a, b in zip(row, column, strict=True)) % PRIME
            for column in zip(*right)
        ]
        for row in left
    ]


def identity(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def normalize_relation(vector):
    values = [int(value) for value in vector]
    first = next((value for value in values if value), 1)
    if first < 0:
        values = [-value for value in values]
    return values


def build_case(case_tag, name, core):
    status, output = run_gap_program(oracle_program(FL1_CASES[name]), 700)
    assert status == "ok", (name, status, output[-1000:])
    data = parse_oracle(output)
    q_fixed, s_fixed, q_by, s_by = exact_shadow_fibers(data)
    q_states = sorted(q_by[core])
    s_states = sorted(s_by[core])
    algebra = StableIdeals(data)
    left_boundary = vertex_mask(
        set(data["projectives"]) - set(data["injectives"])
    )
    right_boundary = vertex_mask(
        data["tau"][vertex]
        for vertex in set(data["injectives"]) - set(data["projectives"])
    )
    U = algebra.through(left_boundary)
    V = algebra.through(right_boundary)
    lefts = [
        algebra.multiply(U, algebra.through(state)) for state in q_states
    ]
    rights = [
        algebra.multiply(algebra.through(state), V) for state in s_states
    ]
    channel_vertices = list(iter_bits(core))
    coordinates = {
        vertex: algebra.through(1 << vertex) for vertex in channel_vertices
    }
    prefixes = {
        vertex: [algebra.multiply(left, coordinates[vertex]) for left in lefts]
        for vertex in channel_vertices
    }
    suffixes = {
        vertex: [algebra.multiply(coordinates[vertex], right) for right in rights]
        for vertex in channel_vertices
    }
    prefix_profiles = [
        tuple(algebra.signature(prefixes[vertex][index]) for vertex in channel_vertices)
        for index in range(len(q_states))
    ]
    suffix_profiles = [
        tuple(algebra.signature(suffixes[vertex][index]) for vertex in channel_vertices)
        for index in range(len(s_states))
    ]
    result = {
        "case": name,
        "core": core,
        "Q_states": q_states,
        "S_states": s_states,
        "rank_profile": {
            str(rank): count
            for rank, count in sorted(
                Counter(state.bit_count() for state in q_states).items()
            )
        },
        "prefix_profile_count": len(set(prefix_profiles)),
        "suffix_profile_count": len(set(suffix_profiles)),
    }
    return {
        "case_tag": case_tag,
        "name": name,
        "core": core,
        "data": data,
        "q_fixed": q_fixed,
        "s_fixed": s_fixed,
        "q_states": q_states,
        "s_states": s_states,
        "algebra": algebra,
        "lefts": lefts,
        "rights": rights,
        "channel_vertices": channel_vertices,
        "coordinates": coordinates,
        "prefixes": prefixes,
        "suffixes": suffixes,
        "result": result,
    }


def feature_blocks(case, rank):
    algebra = case["algebra"]
    q_states = case["q_states"]
    s_states = case["s_states"]
    core = case["core"]
    channel_vertices = case["channel_vertices"]
    algebra_vertices = list(algebra.vertices)
    q_indices = [
        index for index, state in enumerate(q_states) if state.bit_count() == rank
    ]
    s_indices = [
        index for index, state in enumerate(s_states) if state.bit_count() == rank
    ]
    top_q = q_states.index(core)
    top_s = s_states.index(core)
    left_by_middle = []
    right_by_middle = []
    for middle in algebra_vertices:
        left_by_middle.append([
            [
                len(case["prefixes"][x][index][source, middle])
                - len(case["prefixes"][x][top_q][source, middle])
                for x in channel_vertices
                for source in algebra_vertices
            ]
            for index in q_indices
        ])
        right_by_middle.append([
            [
                len(case["suffixes"][y][index][middle, target])
                - len(case["suffixes"][y][top_s][middle, target])
                for y in channel_vertices
                for target in algebra_vertices
            ]
            for index in s_indices
        ])
    return q_indices, s_indices, left_by_middle, right_by_middle


def concatenate(blocks):
    return [
        [value for block in blocks for value in block[row]]
        for row in range(len(blocks[0]))
    ]


def specialized_operator(case, rank, left_by_middle, right_by_middle, seed):
    row_count = len(left_by_middle[0])
    column_count = len(right_by_middle[0])
    width = len(left_by_middle[0][0])
    output = [[0] * column_count for _ in range(row_count)]
    for middle_position, (left, right) in enumerate(
        zip(left_by_middle, right_by_middle, strict=True)
    ):
        left_sparse = [
            [(index, value) for index, value in enumerate(row) if value]
            for row in left
        ]
        right_sparse = [
            [(index, value) for index, value in enumerate(row) if value]
            for row in right
        ]
        for i in range(row_count):
            for j in range(column_count):
                output[i][j] += sum(
                    left_value
                    * coefficient(
                        case["case_tag"],
                        rank,
                        middle_position,
                        left_index,
                        right_index,
                        width,
                        seed,
                    )
                    * right_value
                    for left_index, left_value in left_sparse[i]
                    for right_index, right_value in right_sparse[j]
                )
                output[i][j] %= PRIME
    return output


def quadratic_crossing_data(case, q_indices, s_indices):
    assert case["name"] == "crossing"
    q_blocks = ((3, 0), (4, 0))
    s_blocks = ((8, 11), (8, 12))
    q_channel = 0
    s_channel = 8
    top_q = case["q_states"].index(case["core"])
    top_s = case["s_states"].index(case["core"])
    q_top = (
        len(case["prefixes"][q_channel][top_q][q_blocks[0]])
        * len(case["prefixes"][q_channel][top_q][q_blocks[1]])
    )
    s_top = (
        len(case["suffixes"][s_channel][top_s][s_blocks[0]])
        * len(case["suffixes"][s_channel][top_s][s_blocks[1]])
    )
    q_vector = [
        len(case["prefixes"][q_channel][index][q_blocks[0]])
        * len(case["prefixes"][q_channel][index][q_blocks[1]])
        - q_top
        for index in q_indices
    ]
    s_vector = [
        len(case["suffixes"][s_channel][index][s_blocks[0]])
        * len(case["suffixes"][s_channel][index][s_blocks[1]])
        - s_top
        for index in s_indices
    ]
    return {
        "Q_channel": q_channel,
        "Q_blocks": [list(block) for block in q_blocks],
        "S_channel": s_channel,
        "S_blocks": [list(block) for block in s_blocks],
        "Q_vector": q_vector,
        "S_vector": s_vector,
    }


def canonical_fork_features(case, q_indices, s_indices):
    """All top-centered joint branch features, with no control-specific fork.

    A Q label is ``(x,m,{s1,s2})`` and evaluates the product of the two
    prefix-block dimensions ``(L_A J_x)(s_i,m)``.  The S labels are the
    handed analogues ``(y,m,{t1,t2})`` for ``(J_y R_B)(m,t_i)``.
    Zero columns are omitted.  Summing the remaining columns gives the
    coefficient-one, relabeling-invariant total fork vector on each shore.
    """
    algebra_vertices = list(case["algebra"].vertices)
    top_q = case["q_states"].index(case["core"])
    top_s = case["s_states"].index(case["core"])
    q_labels = []
    q_columns = []
    for channel in case["channel_vertices"]:
        for middle in algebra_vertices:
            for left_position, source_1 in enumerate(algebra_vertices):
                for source_2 in algebra_vertices[left_position + 1 :]:
                    top = (
                        len(case["prefixes"][channel][top_q][source_1, middle])
                        * len(case["prefixes"][channel][top_q][source_2, middle])
                    )
                    column = [
                        len(case["prefixes"][channel][index][source_1, middle])
                        * len(case["prefixes"][channel][index][source_2, middle])
                        - top
                        for index in q_indices
                    ]
                    if any(column):
                        q_labels.append([channel, middle, source_1, source_2])
                        q_columns.append(column)

    s_labels = []
    s_columns = []
    for channel in case["channel_vertices"]:
        for middle in algebra_vertices:
            for left_position, target_1 in enumerate(algebra_vertices):
                for target_2 in algebra_vertices[left_position + 1 :]:
                    top = (
                        len(case["suffixes"][channel][top_s][middle, target_1])
                        * len(case["suffixes"][channel][top_s][middle, target_2])
                    )
                    column = [
                        len(case["suffixes"][channel][index][middle, target_1])
                        * len(case["suffixes"][channel][index][middle, target_2])
                        - top
                        for index in s_indices
                    ]
                    if any(column):
                        s_labels.append([channel, middle, target_1, target_2])
                        s_columns.append(column)

    q_matrix = [list(row) for row in zip(*q_columns)] if q_columns else [
        [] for _ in q_indices
    ]
    s_matrix = [list(row) for row in zip(*s_columns)] if s_columns else [
        [] for _ in s_indices
    ]
    q_total = [sum(row) for row in q_matrix]
    s_total = [sum(row) for row in s_matrix]
    return {
        "Q_labels": q_labels,
        "S_labels": s_labels,
        "Q_matrix": q_matrix,
        "S_matrix": s_matrix,
        "Q_total_vector": q_total,
        "S_total_vector": s_total,
        "Q_feature_rank_over_Q": Matrix(q_matrix).rank() if q_columns else 0,
        "S_feature_rank_over_Q": Matrix(s_matrix).rank() if s_columns else 0,
    }


def coordinatewise_channel_inclusions(case):
    """Verify every fibre channel embeds in its common-top channel.

    These inclusions are the maps whose second exterior cross-effects realize
    the top-centered all-fork vectors as Euler characteristics of two-term
    complexes.
    """
    algebra_vertices = list(case["algebra"].vertices)
    top_q = case["q_states"].index(case["core"])
    top_s = case["s_states"].index(case["core"])
    q_ok = all(
        case["prefixes"][channel][index][source, middle]
        <= case["prefixes"][channel][top_q][source, middle]
        for channel in case["channel_vertices"]
        for index in range(len(case["q_states"]))
        for source in algebra_vertices
        for middle in algebra_vertices
    )
    s_ok = all(
        case["suffixes"][channel][index][middle, target]
        <= case["suffixes"][channel][top_s][middle, target]
        for channel in case["channel_vertices"]
        for index in range(len(case["s_states"]))
        for middle in algebra_vertices
        for target in algebra_vertices
    )
    return [q_ok, s_ok]


def component_map_nonzero(data, source, target, vertex):
    """Whether some Hom(source,target) map is nonzero at one quiver vertex."""
    source_dims = data["metadata"][source]["dimension_vector"]
    target_dims = data["metadata"][target]["dimension_vector"]
    source_total = sum(source_dims)
    rows = data["images"].get((source, target), [])
    source_offset = sum(source_dims[:vertex])
    target_offset = sum(target_dims[:vertex])
    for start in range(0, len(rows), source_total):
        block = rows[start : start + source_total]
        for row in block[
            source_offset : source_offset + source_dims[vertex]
        ]:
            if any(
                row[target_offset : target_offset + target_dims[vertex]]
            ):
                return True
    return False


def distinguished_wall_module(data, kind, vertex):
    vector_kind = "top_vector" if kind == "projectives" else "socle_vector"
    answer = [
        module
        for module in data[kind]
        if data["metadata"][module][vector_kind][vertex] == 1
    ]
    assert len(answer) == 1, (kind, vertex, answer)
    return answer[0]


def scheuer_hammock_gamma(case):
    """Reconstruct Scheuer's canonical source/sink hammock isomorphisms.

    For each original quiver vertex ``a``, S(A,a) consists of the non-source
    hammock projectives ``X`` with ``X_a != 0 = (tau X)_a``; the dual set uses
    ``tau^- X`` and omits the hammock sink.  Order is detected by a nonzero
    component map at ``a``.  Scheuer's isomorphism is the unique order
    isomorphism whose paired component-Hom is zero.
    """
    data = case["data"]
    metadata = data["metadata"]
    original_vertices = len(metadata[0]["dimension_vector"])
    matrix = [[0] * len(metadata) for _ in metadata]
    by_vertex = {}
    for vertex in range(original_vertices):
        projective = distinguished_wall_module(data, "projectives", vertex)
        injective = distinguished_wall_module(data, "injectives", vertex)
        left = []
        right = []
        for module in sorted(metadata):
            if not metadata[module]["dimension_vector"][vertex]:
                continue
            translate = data["tau"].get(module)
            if (
                module != projective
                and (
                    translate is None
                    or not metadata[translate]["dimension_vector"][vertex]
                )
            ):
                left.append(module)
            inverse_translate = data["tau_minus"].get(module)
            if (
                module != injective
                and (
                    inverse_translate is None
                    or not metadata[inverse_translate]["dimension_vector"][vertex]
                )
            ):
                right.append(module)
        assert len(left) == len(right), (case["name"], vertex, left, right)
        assert all(metadata[module]["dimension_vector"][vertex] == 1 for module in left)
        assert all(metadata[module]["dimension_vector"][vertex] == 1 for module in right)
        left_order = {
            (x, y): component_map_nonzero(data, x, y, vertex)
            for x in left
            for y in left
        }
        right_order = {
            (x, y): component_map_nonzero(data, x, y, vertex)
            for x in right
            for y in right
        }
        candidates = []
        for values in permutations(right):
            gamma = dict(zip(left, values, strict=True))
            if any(
                component_map_nonzero(data, x, gamma[x], vertex) for x in left
            ):
                continue
            if all(
                left_order[x, y] == right_order[gamma[x], gamma[y]]
                for x in left
                for y in left
            ):
                candidates.append(gamma)
        assert len(candidates) == 1, (
            case["name"],
            vertex,
            left,
            right,
            candidates,
        )
        gamma = candidates[0]
        by_vertex[str(vertex)] = [
            [source, target] for source, target in sorted(gamma.items())
        ]
        for source, target in gamma.items():
            matrix[source][target] += 1
    return matrix, by_vertex


def hammock_gamma_operator_rank(
    case,
    left_by_middle,
    right_by_middle,
    gamma,
    mode,
):
    """Rank of the direct Scheuer-gamma coefficient candidates."""
    channel_vertices = case["channel_vertices"]
    algebra_vertices = list(case["algebra"].vertices)
    output = [
        [0] * len(right_by_middle[0]) for _ in range(len(left_by_middle[0]))
    ]
    for middle_left, left in enumerate(left_by_middle):
        right_choices = (
            [(middle_left, right_by_middle[middle_left])]
            if mode == "fixed_middle_full_gamma"
            else list(enumerate(right_by_middle))
        )
        for middle_right, right in right_choices:
            middle_weight = gamma[middle_left][middle_right]
            if mode != "fixed_middle_full_gamma" and not middle_weight:
                continue
            for i, left_row in enumerate(left):
                for j, right_row in enumerate(right):
                    value = 0
                    for xi, x in enumerate(channel_vertices):
                        for si, source in enumerate(algebra_vertices):
                            left_value = left_row[xi * len(algebra_vertices) + si]
                            if not left_value:
                                continue
                            for yi, y in enumerate(channel_vertices):
                                for ti, target in enumerate(algebra_vertices):
                                    right_value = right_row[
                                        yi * len(algebra_vertices) + ti
                                    ]
                                    if not right_value:
                                        continue
                                    if mode == "transported_middle_only":
                                        coefficient_value = middle_weight
                                    else:
                                        coefficient_value = (
                                            middle_weight
                                            if mode == "transported_full_gamma"
                                            else 1
                                        ) * gamma[x][y] * gamma[source][target]
                                    value += (
                                        left_value
                                        * coefficient_value
                                        * right_value
                                    )
                    output[i][j] += value
    return rank_det_inverse_mod_p(output)[0]


def analyze_operator(case):
    result = case["result"]
    core_rank = case["core"].bit_count()
    blocks = []
    total_linear_rank = total_final_rank = total_canonical_fork_rank = 0
    total_relative = len(case["q_states"]) - 1
    hammock_gamma = None
    hammock_pairs = None
    hammock_rank_totals = defaultdict(int)
    if case["name"] != "loop_two_exits":
        hammock_gamma, hammock_pairs = scheuer_hammock_gamma(case)
    for rank in sorted(
        set(state.bit_count() for state in case["q_states"]) - {core_rank}
    ):
        q_indices, s_indices, left_by_middle, right_by_middle = feature_blocks(
            case, rank
        )
        left_features = concatenate(left_by_middle)
        right_features = concatenate(right_by_middle)
        left_rank = Matrix(left_features).rank()
        right_rank = Matrix(right_features).rank()
        upper_bound = min(len(q_indices), len(s_indices), left_rank, right_rank)
        seed = 0
        while True:
            operator = specialized_operator(
                case, rank, left_by_middle, right_by_middle, seed
            )
            linear_rank, determinant, inverse = rank_det_inverse_mod_p(operator)
            if linear_rank == upper_bound or seed == 63:
                break
            seed += 1
        assert linear_rank == upper_bound
        linear_relations = {}
        left_null = Matrix(left_features).T.nullspace()
        right_null = Matrix(right_features).T.nullspace()
        if left_null:
            linear_relations["Q"] = [
                normalize_relation(vector) for vector in left_null
            ]
        if right_null:
            linear_relations["S"] = [
                normalize_relation(vector) for vector in right_null
            ]
        final_operator = operator
        quadratic = None
        if case["name"] == "crossing" and rank == 5:
            quadratic = quadratic_crossing_data(case, q_indices, s_indices)
            final_operator = [
                [
                    (value + quadratic["Q_vector"][i] * quadratic["S_vector"][j])
                    % PRIME
                    for j, value in enumerate(row)
                ]
                for i, row in enumerate(operator)
            ]
        final_rank, final_determinant, final_inverse = rank_det_inverse_mod_p(
            final_operator
        )
        partial_inverse = False
        if final_inverse is not None:
            partial_inverse = (
                multiply_mod_p(final_operator, final_inverse)
                == identity(len(final_operator))
                and multiply_mod_p(final_inverse, final_operator)
                == identity(len(final_operator))
            )
        fork_features = canonical_fork_features(case, q_indices, s_indices)
        fork_relation_pairings = {"Q": [], "S": []}
        for side, matrix, labels in (
            ("Q", fork_features["Q_matrix"], fork_features["Q_labels"]),
            ("S", fork_features["S_matrix"], fork_features["S_labels"]),
        ):
            for relation_index, relation in enumerate(
                linear_relations.get(side, [])
            ):
                nonzero = []
                for label, column in zip(labels, zip(*matrix), strict=True):
                    pairing = sum(
                        coefficient_value * feature_value
                        for coefficient_value, feature_value in zip(
                            relation, column, strict=True
                        )
                    )
                    if pairing:
                        nonzero.append({"label": label, "pairing": pairing})
                fork_relation_pairings[side].append(
                    {
                        "relation_index": relation_index,
                        "nonzero_feature_pairings": nonzero,
                    }
                )
        canonical_fork_operator = [
            [
                (
                    value
                    + fork_features["Q_total_vector"][i]
                    * fork_features["S_total_vector"][j]
                )
                % PRIME
                for j, value in enumerate(row)
            ]
            for i, row in enumerate(operator)
        ]
        (
            canonical_fork_rank,
            canonical_fork_determinant,
            canonical_fork_inverse,
        ) = rank_det_inverse_mod_p(canonical_fork_operator)
        canonical_fork_partial_inverse = False
        if canonical_fork_inverse is not None:
            canonical_fork_partial_inverse = (
                multiply_mod_p(canonical_fork_operator, canonical_fork_inverse)
                == identity(len(canonical_fork_operator))
                and multiply_mod_p(canonical_fork_inverse, canonical_fork_operator)
                == identity(len(canonical_fork_operator))
            )
        hammock_ranks = None
        if hammock_gamma is not None:
            hammock_ranks = {
                mode: hammock_gamma_operator_rank(
                    case,
                    left_by_middle,
                    right_by_middle,
                    hammock_gamma,
                    mode,
                )
                for mode in (
                    "fixed_middle_full_gamma",
                    "transported_full_gamma",
                    "transported_middle_only",
                )
            }
            for mode, rank_value in hammock_ranks.items():
                hammock_rank_totals[mode] += rank_value
        block = {
            "rank": rank,
            "Q_states": [case["q_states"][index] for index in q_indices],
            "S_states": [case["s_states"][index] for index in s_indices],
            "sizes": [len(q_indices), len(s_indices)],
            "left_feature_rank_over_Q": left_rank,
            "right_feature_rank_over_Q": right_rank,
            "generic_linear_rank": linear_rank,
            "specialization_seed": seed,
            "linear_determinant_mod_prime": determinant,
            "linear_relations": linear_relations,
            "quadratic_fork_label": quadratic,
            "final_rank": final_rank,
            "final_determinant_mod_prime": final_determinant,
            "partial_inverse_equations_verified_mod_prime": partial_inverse,
            "canonical_fork_family": {
                "Q_feature_count": len(fork_features["Q_labels"]),
                "S_feature_count": len(fork_features["S_labels"]),
                "Q_feature_rank_over_Q": fork_features["Q_feature_rank_over_Q"],
                "S_feature_rank_over_Q": fork_features["S_feature_rank_over_Q"],
                "Q_total_vector": fork_features["Q_total_vector"],
                "S_total_vector": fork_features["S_total_vector"],
                "relation_pairings": fork_relation_pairings,
                "coefficient_one_total_rank": canonical_fork_rank,
                "coefficient_one_total_determinant_mod_prime": (
                    canonical_fork_determinant
                ),
                "coefficient_one_partial_inverse_equations_verified_mod_prime": (
                    canonical_fork_partial_inverse
                ),
            },
            "scheuer_hammock_gamma_candidate_ranks": hammock_ranks,
        }
        blocks.append(block)
        total_linear_rank += linear_rank
        total_final_rank += final_rank
        total_canonical_fork_rank += canonical_fork_rank
    result["operator_blocks"] = blocks
    result["relative_dimensions"] = [total_relative, len(case["s_states"]) - 1]
    result["total_generic_linear_rank"] = total_linear_rank
    result["total_final_rank"] = total_final_rank
    result["total_coefficient_one_canonical_fork_rank"] = (
        total_canonical_fork_rank
    )
    result["all_final_partial_inverse_equations_verified_mod_prime"] = all(
        block["partial_inverse_equations_verified_mod_prime"] for block in blocks
    )
    result["all_coefficient_one_canonical_fork_partial_inverses_verified"] = all(
        block["canonical_fork_family"][
            "coefficient_one_partial_inverse_equations_verified_mod_prime"
        ]
        for block in blocks
    )
    result["coordinatewise_channel_inclusions_into_top_verified"] = (
        coordinatewise_channel_inclusions(case)
    )
    result["scheuer_hammock_gamma_probe"] = (
        {
            "canonical_pairs_by_original_vertex": hammock_pairs,
            "rank_totals": dict(hammock_rank_totals),
        }
        if hammock_gamma is not None
        else {"not_applicable": "control is not representation-directed"}
    )


def crossing_word_semigroup(case):
    algebra = case["algebra"]
    generators = [
        (vertex, case["coordinates"][vertex])
        for vertex in case["channel_vertices"]
    ]
    ideals = {}
    words = {}
    frontier = []
    for vertex, ideal in generators:
        signature = algebra.signature(ideal)
        if signature not in ideals:
            ideals[signature] = ideal
            words[signature] = (vertex,)
            frontier.append(signature)
    while frontier:
        signature = frontier.pop()
        for vertex, generator in generators:
            product = algebra.multiply(ideals[signature], generator)
            product_signature = algebra.signature(product)
            if product_signature not in ideals:
                ideals[product_signature] = product
                words[product_signature] = words[signature] + (vertex,)
                frontier.append(product_signature)
    type_ids = {}
    left_profiles = [[] for _ in case["q_states"]]
    right_profiles = [[] for _ in case["s_states"]]
    identity_ideal = algebra.through(vertex_mask(algebra.vertices))
    word_ideals = [("empty-word", identity_ideal)] + list(ideals.items())
    for word_signature, middle in word_ideals:
        for i, left in enumerate(case["lefts"]):
            prefix = algebra.multiply(left, middle)
            for j, right in enumerate(case["rights"]):
                signature = algebra.signature(algebra.multiply(prefix, right))
                key = word_signature, signature
                if key not in type_ids:
                    type_ids[key] = len(type_ids)
                left_profiles[i].append(type_ids[key])
                right_profiles[j].append(type_ids[key])
    left_groups = defaultdict(list)
    right_groups = defaultdict(list)
    for state, profile in zip(case["q_states"], left_profiles, strict=True):
        left_groups[tuple(profile)].append(state)
    for state, profile in zip(case["s_states"], right_profiles, strict=True):
        right_groups[tuple(profile)].append(state)
    return {
        "coordinate_word_semigroup_size": len(ideals),
        "nonempty_coordinate_words_only": True,
        "identity_word_included_in_profile_audit": True,
        "minimal_word_length_distribution": {
            str(length): sum(len(word) == length for word in words.values())
            for length in sorted(set(map(len, words.values())))
        },
        "maximum_minimal_word_length": max(map(len, words.values())),
        "full_sandwich_profile_counts": [len(left_groups), len(right_groups)],
        "Q_profile_groups": sorted(left_groups.values()),
        "S_profile_groups": sorted(right_groups.values()),
    }


def render_summary(payload):
    lines = [
        "# Representation-labelled tensor-channel operator",
        "",
        f"Date: {payload['date']}",
        f"Command: `{payload['command']}`",
        f"Conventions: {payload['conventions']}",
        "Scope: the exact hard cores crossing `7961`, loop `1991`, mixed "
        "hereditary D5 `519186`, and the first `n=11` three-branch "
        "commutative-square core `1934`. This is a mechanism discriminator, "
        "not a census.",
        "",
        "## Exact filtered ranks",
        "",
        "| case/core | relative dimension | prefix/suffix profiles | linear tensor rank | all-fork rank | partial inverses |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for row in payload["cases"]:
        lines.append(
            f"| `{row['case']}`/{row['core']} | "
            f"{row['relative_dimensions'][0]} | "
            f"{row['prefix_profile_count']}/{row['suffix_profile_count']} | "
            f"{row['total_generic_linear_rank']} | "
            f"{row['total_coefficient_one_canonical_fork_rank']} | "
            f"{'yes' if row['all_coefficient_one_canonical_fork_partial_inverses_verified'] else 'no'} |"
        )
    crossing = next(row for row in payload["cases"] if row["case"] == "crossing")
    crossing_rank_five = next(
        block for block in crossing["operator_blocks"] if block["rank"] == 5
    )
    lines.extend([
        "",
        "For each kept rank, the linear operator is the generic weighted "
        "block-dimension matrix of the unreduced domains",
        "",
        "    (L_A J_x)(s,m) tensor (J_y R_B)(m,t).",
        "",
        "The displayed generic ranks are exact: the Q/S feature ranks give "
        "upper bounds over `Q`, and the recorded deterministic specialization "
        f"over `F_{PRIME}` attains them. Whenever the final block is square "
        "and full, the script constructs its modular inverse and checks both "
        "products are identity. In the relative projector bases these are "
        "exactly `XY=p` and `YX=q` on the named finite core.",
        "",
        "Loop, mixed D5, and the `n=11` three-branch commutative square are "
        "already full for the linear tensor domains. "
        "Crossing has exactly one missing dimension, at kept rank five. Its "
        f"Q relation is `{crossing_rank_five['linear_relations']['Q'][0]}` on "
        f"states `{crossing_rank_five['Q_states']}`; its S relation is "
        f"`{crossing_rank_five['linear_relations']['S'][0]}` on states "
        f"`{crossing_rank_five['S_states']}`.",
        "",
        "The quadratic correction can now be chosen without inspecting the "
        "crossing control. For every prefix channel `x` and middle vertex `m`, "
        "sum the products of the dimensions of all unordered pairs of source "
        "blocks `(s_1,m),(s_2,m)`; dually sum all unordered pairs of target "
        "blocks `(m,t_1),(m,t_2)` for every suffix channel. Subtract the value "
        "at the common top on each shore. This is the second elementary "
        "symmetric function of each block-dimension vector, summed with "
        "coefficient one over all labels.",
        "",
        "On the crossing rank-five block, the resulting total Q and S vectors "
        f"are `{crossing_rank_five['canonical_fork_family']['Q_total_vector']}` "
        "and "
        f"`{crossing_rank_five['canonical_fork_family']['S_total_vector']}`. "
        "Each pairs to `1` with its displayed rectangle relation. Their outer "
        "product raises the block rank from `5` to `6`; all ranks together are "
        "`19/19`, and the exact modular inverse passes both composition checks. "
        "The JSON records every individual fork label with nonzero pairing.",
        "",
        "For every named fibre, the script also verifies coordinatewise that "
        "each prefix/suffix block embeds in the corresponding common-top "
        "block. Hence each top-centered fork vector is the Euler "
        "characteristic of the induced two-term second-cross-effect complex.",
        "",
        "## Direct hammock-boundary pairing no-go",
        "",
        "On the representation-directed controls the script reconstructs, "
        "for every original quiver vertex, Scheuer's canonical isomorphism "
        "from the projective boundary of its hammock poset to the injective "
        "boundary. It uses the exact component-nonzero orders and the "
        "characterizing zero component-Hom condition; every reconstruction "
        "is unique. The resulting direct coefficient candidates have the "
        "following total filtered ranks.",
        "",
        "| case | relative dimension | fixed middle, all labels paired | transported middle, all labels paired | transported middle only |",
        "|---|---:|---:|---:|---:|",
    ])
    for row in payload["cases"]:
        probe = row["scheuer_hammock_gamma_probe"]
        if "rank_totals" not in probe:
            continue
        ranks = probe["rank_totals"]
        lines.append(
            f"| `{row['case']}` | {row['relative_dimensions'][0]} | "
            f"{ranks['fixed_middle_full_gamma']} | "
            f"{ranks['transported_full_gamma']} | "
            f"{ranks['transported_middle_only']} |"
        )
    lines.extend([
        "",
        "Thus the object-level hammock isomorphism is far too sparse to be "
        "the missing linear cross-shore operator. Pairing all three labels "
        "gives the zero operator; transporting only the intermediate label "
        "still has ranks `5/19`, `20/41`, and `7/13`. A successful hammock "
        "construction must retain the full vector-space functor and its "
        "adjunction maps, not decategorify first to Scheuer's boundary "
        "permutation.",
        "",
        "## Coordinate-word saturation no-go",
        "",
        f"On crossing the nonempty coordinate-word semigroup has exactly "
        f"`{crossing['coordinate_word_semigroup_size']}` stable ideals, and "
        f"every element has a representative of length at most "
        f"`{crossing['maximum_minimal_word_length']}`. Nevertheless all "
        f"full-sandwich profiles `L M R`, simultaneously over the entire "
        f"semigroup and the empty-word identity, have only "
        f"`{crossing['full_sandwich_profile_counts'][0]}` "
        "Q types and the same number of S types, in the recorded four-state "
        "groups. Therefore no deeper word in coordinate ideals can repair "
        "crossing after both sandwiches have been multiplied.",
        "",
        "## Status boundary",
        "",
        "This construction is exact finite-control interpolation, not a "
        "conservation theorem. The quadratic fork *feature and its coefficient "
        "one normalization* are now uniform and relabeling-invariant, and the "
        "verified inclusions realize it as a relative exterior-cross-effect "
        "complex. Thus the former crossing-specific fork-selection gap is "
        "removed on the tested controls. The independent coefficients of the "
        "linear tensor channel are still chosen by finite interpolation, and "
        "no theorem proves that the all-fork update has full rank on every "
        "common core. The exact next gate is to identify the relative "
        "cross-effect complex with the *vector-space-category* hammock "
        "adjunction maps and construct a universal cross-shore pairing "
        "satisfying the filtered partial-inverse equations. The canonical "
        "boundary-object permutation alone is now refuted for this purpose.",
    ])
    return "\n".join(lines) + "\n"


def main():
    built = [build_case(*case) for case in CASES]
    for case in built:
        analyze_operator(case)
    crossing = next(case for case in built if case["name"] == "crossing")
    crossing["result"].update(crossing_word_semigroup(crossing))
    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "coefficient_prime": PRIME,
        "cases": [case["result"] for case in built],
    }
    expected = {
        "crossing": (19, 18, 19, 20, 20),
        "loop_two_exits": (7, 7, 7, 8, 8),
        "D5_hereditary": (41, 41, 41, 42, 42),
        "comm_square": (13, 13, 13, 14, 14),
    }
    for row in payload["cases"]:
        dimension, linear_rank, final_rank, prefix_count, suffix_count = expected[
            row["case"]
        ]
        assert row["relative_dimensions"] == [dimension, dimension]
        assert row["total_generic_linear_rank"] == linear_rank
        assert row["total_final_rank"] == final_rank
        assert row["prefix_profile_count"] == prefix_count
        assert row["suffix_profile_count"] == suffix_count
        assert row["all_final_partial_inverse_equations_verified_mod_prime"]
        assert row["total_coefficient_one_canonical_fork_rank"] == dimension
        assert row[
            "all_coefficient_one_canonical_fork_partial_inverses_verified"
        ]
        assert row["coordinatewise_channel_inclusions_into_top_verified"] == [
            True,
            True,
        ]
    expected_hammock_ranks = {
        "crossing": {
            "fixed_middle_full_gamma": 0,
            "transported_full_gamma": 0,
            "transported_middle_only": 5,
        },
        "D5_hereditary": {
            "fixed_middle_full_gamma": 0,
            "transported_full_gamma": 0,
            "transported_middle_only": 20,
        },
        "comm_square": {
            "fixed_middle_full_gamma": 0,
            "transported_full_gamma": 0,
            "transported_middle_only": 7,
        },
    }
    for row in payload["cases"]:
        if row["case"] in expected_hammock_ranks:
            assert row["scheuer_hammock_gamma_probe"]["rank_totals"] == (
                expected_hammock_ranks[row["case"]]
            )
        else:
            assert "not_applicable" in row["scheuer_hammock_gamma_probe"]
    assert crossing["result"]["coordinate_word_semigroup_size"] == 22
    assert crossing["result"]["maximum_minimal_word_length"] == 2
    assert crossing["result"]["full_sandwich_profile_counts"] == [5, 5]
    crossing_rank_five = next(
        block
        for block in crossing["result"]["operator_blocks"]
        if block["rank"] == 5
    )
    assert sum(
        coefficient * value
        for coefficient, value in zip(
            crossing_rank_five["linear_relations"]["Q"][0],
            crossing_rank_five["canonical_fork_family"]["Q_total_vector"],
            strict=True,
        )
    ) == 1
    assert sum(
        coefficient * value
        for coefficient, value in zip(
            crossing_rank_five["linear_relations"]["S"][0],
            crossing_rank_five["canonical_fork_family"]["S_total_vector"],
            strict=True,
        )
    ) == 1
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    OUT_MD.write_text(render_summary(payload), encoding="utf-8")
    print(render_summary(payload), end="")


if __name__ == "__main__":
    main()
