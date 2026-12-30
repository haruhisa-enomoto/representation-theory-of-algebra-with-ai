"""Test Scheuer middle transport before and after channel multiplication.

The existing common-core channel multiplies the three Q factors to
``U J_A J_x`` (and dually on S) before attempting to transport the middle
indecomposable through Scheuer's hammock boundary map.  This experiment keeps
the tensor domains

    U(s,p) tensor J_A(p,q) tensor J_x(q,m),
    J_y(n,r) tensor J_B(r,u) tensor V(u,t)

unmultiplied.  It then permits a cross block only when the reconstructed
Scheuer map sends ``m`` to ``n``.  Generic coefficients on deterministic
column-space bases are an interpolation discriminator, not a natural chain
map.  The all-fork exterior correction is the canonical one from the earlier
channel experiment.

The script also gives an exact span upper bound for the strongest tested
component-rank-only contraction

    sum z_(m,a,b) h_a(x,t) h_b(s,y),

where ``h_a(X,Y)`` is the dimension of the image of
``Hom_A(X,Y) -> Hom_k(X_a,Y_a)``.  Thus failure of that family is a proved
finite-control no-go, whereas success of the unreduced bar family is an exact
finite-control capacity result.

Run at repository root:

    bash tools/uv-run python \
      experiments/op-invariance/scheuer_unreduced_bar_channel.py
"""

from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import sys

from sympy import Matrix

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from representation_labelled_tensor_channel_operator import (  # noqa: E402
    CASES,
    PRIME,
    build_case,
    canonical_fork_features,
    identity,
    multiply_mod_p,
    rank_det_inverse_mod_p,
    scheuer_hammock_gamma,
    splitmix64,
)
from subcat.stable_ideal_channels import vertex_mask  # noqa: E402


OUT_JSON = ROOT / "data/op-invariance/scheuer_unreduced_bar_channel.json"
OUT_MD = ROOT / "results/op-invariance/scheuer_unreduced_bar_channel.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/scheuer_unreduced_bar_channel.py"
)
CONVENTIONS = (
    "right modules over GF(2); zero-based QPA indecomposable indices; "
    "stable Hom blocks are modulo maps through injectives; bar-domain and "
    "component-rank span bounds are computed exactly over Q; displayed "
    "interpolation operators are specialized over F_1000003; nonzero modular "
    "determinant certifies a nonzero integer determinant; kept-set grading"
)
DIRECTED_CASES = tuple(spec for spec in CASES if spec[1] != "loop_two_exits")


def gf2_rank(rows):
    basis = {}
    for row in rows:
        value = sum((entry & 1) << index for index, entry in enumerate(row))
        while value:
            pivot = value.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = value
                break
            value ^= basis[pivot]
    return len(basis)


def component_hom_rank(data, source, target, vertex):
    """Dimension of the component-Hom image at one ordinary vertex."""

    source_dims = data["metadata"][source]["dimension_vector"]
    target_dims = data["metadata"][target]["dimension_vector"]
    source_total = sum(source_dims)
    source_offset = sum(source_dims[:vertex])
    target_offset = sum(target_dims[:vertex])
    rows = data["images"].get((source, target), [])
    flattened = []
    for start in range(0, len(rows), source_total):
        matrix = rows[start : start + source_total]
        flattened.append([
            entry
            for row in matrix[source_offset : source_offset + source_dims[vertex]]
            for entry in row[target_offset : target_offset + target_dims[vertex]]
        ])
    return gf2_rank(flattened)


def component_matrices(case):
    data = case["data"]
    modules = sorted(data["metadata"])
    ordinary = range(len(data["metadata"][0]["dimension_vector"]))
    return [
        [
            [component_hom_rank(data, source, target, a) for target in modules]
            for source in modules
        ]
        for a in ordinary
    ]


def multiplied_feature_blocks(case, rank):
    algebra = case["algebra"]
    vertices = list(algebra.vertices)
    channels = case["channel_vertices"]
    q_indices = [
        index
        for index, state in enumerate(case["q_states"])
        if state.bit_count() == rank
    ]
    s_indices = [
        index
        for index, state in enumerate(case["s_states"])
        if state.bit_count() == rank
    ]
    top_q = case["q_states"].index(case["core"])
    top_s = case["s_states"].index(case["core"])
    left = []
    right = []
    for middle in vertices:
        left.append([
            [
                len(case["prefixes"][x][index][source, middle])
                - len(case["prefixes"][x][top_q][source, middle])
                for x in channels
                for source in vertices
            ]
            for index in q_indices
        ])
        right.append([
            [
                len(case["suffixes"][y][index][middle, target])
                - len(case["suffixes"][y][top_s][middle, target])
                for y in channels
                for target in vertices
            ]
            for index in s_indices
        ])
    return q_indices, s_indices, left, right


def component_cross_basis(case, rank, component):
    """Basis matrices for z_(m,a,b) h_a(x,t)h_b(s,y)."""

    q_indices, s_indices, left_blocks, right_blocks = multiplied_feature_blocks(
        case, rank
    )
    vertices = list(case["algebra"].vertices)
    channels = case["channel_vertices"]
    ordinary = range(len(component))
    width = len(vertices)
    matrices = []
    for left, right in zip(left_blocks, right_blocks, strict=True):
        for a in ordinary:
            for b in ordinary:
                matrix = [[0] * len(s_indices) for _ in q_indices]
                for i, left_row in enumerate(left):
                    for j, right_row in enumerate(right):
                        value = 0
                        for xi, x in enumerate(channels):
                            for si, source in enumerate(vertices):
                                left_value = left_row[xi * width + si]
                                if not left_value:
                                    continue
                                for yi, y in enumerate(channels):
                                    for ti, target in enumerate(vertices):
                                        right_value = right_row[yi * width + ti]
                                        if right_value:
                                            value += (
                                                left_value
                                                * right_value
                                                * component[a][x][target]
                                                * component[b][source][y]
                                            )
                        matrix[i][j] = value
                if any(any(row) for row in matrix):
                    matrices.append(matrix)
    return q_indices, s_indices, matrices


def span_bounds(matrices):
    """Exact column-space and row-space upper bounds for a matrix span."""

    rows = len(matrices[0])
    horizontal = [
        [value for matrix in matrices for value in matrix[index]]
        for index in range(rows)
    ]
    vertical = [row for matrix in matrices for row in matrix]
    return {
        "column_space_upper_bound": int(Matrix(horizontal).rank()),
        "row_space_upper_bound": int(Matrix(vertical).rank()),
        "basis_matrix_count": len(matrices),
    }


def bar_context(case):
    algebra = case["algebra"]
    data = case["data"]
    u = algebra.through(
        vertex_mask(set(data["projectives"]) - set(data["injectives"]))
    )
    v = algebra.through(
        vertex_mask(
            data["tau"][vertex]
            for vertex in set(data["injectives"]) - set(data["projectives"])
        )
    )
    return {
        "U": u,
        "V": v,
        "Q_ideals": [algebra.through(state) for state in case["q_states"]],
        "S_ideals": [algebra.through(state) for state in case["s_states"]],
    }


def unreduced_bar_feature_blocks(case, context, rank):
    """Top-centred state matrices of the unmultiplied three-factor bars."""

    algebra = case["algebra"]
    vertices = list(algebra.vertices)
    channels = case["channel_vertices"]
    coordinates = case["coordinates"]
    q_ideals = context["Q_ideals"]
    s_ideals = context["S_ideals"]
    u = context["U"]
    v = context["V"]
    top_q = case["q_states"].index(case["core"])
    top_s = case["s_states"].index(case["core"])
    q_indices = [
        index
        for index, state in enumerate(case["q_states"])
        if state.bit_count() == rank
    ]
    s_indices = [
        index
        for index, state in enumerate(case["s_states"])
        if state.bit_count() == rank
    ]
    q_blocks = []
    s_blocks = []
    for middle in vertices:
        q_rows = []
        for index in q_indices:
            row = []
            for x in channels:
                jx = coordinates[x]
                for source in vertices:
                    for first_middle in vertices:
                        u_dimension = len(u[source, first_middle])
                        if not u_dimension:
                            continue
                        for second_middle in vertices:
                            x_dimension = len(jx[second_middle, middle])
                            if x_dimension:
                                row.append(
                                    u_dimension
                                    * x_dimension
                                    * (
                                        len(
                                            q_ideals[index][
                                                first_middle, second_middle
                                            ]
                                        )
                                        - len(
                                            q_ideals[top_q][
                                                first_middle, second_middle
                                            ]
                                        )
                                    )
                                )
            q_rows.append(row)
        s_rows = []
        for index in s_indices:
            row = []
            for y in channels:
                jy = coordinates[y]
                for target in vertices:
                    for first_middle in vertices:
                        y_dimension = len(jy[middle, first_middle])
                        if not y_dimension:
                            continue
                        for second_middle in vertices:
                            v_dimension = len(v[second_middle, target])
                            if v_dimension:
                                row.append(
                                    y_dimension
                                    * v_dimension
                                    * (
                                        len(
                                            s_ideals[index][
                                                first_middle, second_middle
                                            ]
                                        )
                                        - len(
                                            s_ideals[top_s][
                                                first_middle, second_middle
                                            ]
                                        )
                                    )
                                )
            s_rows.append(row)
        q_blocks.append(q_rows)
        s_blocks.append(s_rows)
    return q_indices, s_indices, q_blocks, s_blocks


def column_basis(matrix):
    """A deterministic pivot-column basis, returned as a state-by-rank matrix."""

    if not matrix or not matrix[0]:
        return [[] for _ in matrix]
    columns = Matrix(matrix).columnspace()
    return [
        [int(column[row]) for column in columns]
        for row in range(len(matrix))
    ]


def lifted_bar_operator(case, context, gamma, rank, add_fork):
    q_indices, s_indices, q_blocks, s_blocks = unreduced_bar_feature_blocks(
        case, context, rank
    )
    q_bases = [column_basis(block) for block in q_blocks]
    s_bases = [column_basis(block) for block in s_blocks]
    matrix = [[0] * len(s_indices) for _ in q_indices]
    seed = 0
    for middle_q, left in enumerate(q_bases):
        left_width = len(left[0]) if left else 0
        if not left_width:
            continue
        for middle_s, right in enumerate(s_bases):
            right_width = len(right[0]) if right else 0
            if not right_width or not gamma[middle_q][middle_s]:
                continue
            for i in range(len(q_indices)):
                for j in range(len(s_indices)):
                    value = 0
                    for left_label in range(left_width):
                        if not left[i][left_label]:
                            continue
                        for right_label in range(right_width):
                            if not right[j][right_label]:
                                continue
                            key = (
                                (((seed + 1) * 31 + middle_q) * 31 + middle_s)
                                * 17
                                + left_label
                            ) * 17 + right_label
                            value += (
                                left[i][left_label]
                                * (splitmix64(key) % PRIME)
                                * right[j][right_label]
                            )
                    matrix[i][j] = (matrix[i][j] + value) % PRIME
    fork = canonical_fork_features(case, q_indices, s_indices)
    if add_fork:
        matrix = [
            [
                value
                + fork["Q_total_vector"][i] * fork["S_total_vector"][j]
                for j, value in enumerate(row)
            ]
            for i, row in enumerate(matrix)
        ]
    return q_indices, s_indices, q_bases, s_bases, matrix, fork


def analyze_case(case):
    context = bar_context(case)
    component = component_matrices(case)
    gamma, gamma_pairs = scheuer_hammock_gamma(case)
    blocks = []
    total_relative = 0
    total_component_upper = 0
    total_bar_linear = 0
    total_bar_fork = 0
    all_full_inverse_checks = True
    for rank in range(case["core"].bit_count()):
        q_indices = [
            index
            for index, state in enumerate(case["q_states"])
            if state.bit_count() == rank
        ]
        if not q_indices:
            continue
        _, s_indices, component_basis = component_cross_basis(case, rank, component)
        fork_data = canonical_fork_features(case, q_indices, s_indices)
        fork_matrix = [
            [left * right for right in fork_data["S_total_vector"]]
            for left in fork_data["Q_total_vector"]
        ]
        component_bounds = span_bounds(component_basis)
        component_fork_bounds = span_bounds(component_basis + [fork_matrix])
        component_upper = min(
            component_fork_bounds["column_space_upper_bound"],
            component_fork_bounds["row_space_upper_bound"],
        )

        (
            _,
            _,
            q_bases,
            s_bases,
            linear_matrix,
            _,
        ) = lifted_bar_operator(case, context, gamma, rank, False)
        linear_rank, linear_det, linear_inverse = rank_det_inverse_mod_p(
            linear_matrix
        )
        (
            _,
            _,
            _,
            _,
            fork_corrected_matrix,
            fork,
        ) = lifted_bar_operator(case, context, gamma, rank, True)
        fork_rank, fork_det, fork_inverse = rank_det_inverse_mod_p(
            fork_corrected_matrix
        )
        inverse_checks = []
        for matrix, inverse in (
            (linear_matrix, linear_inverse),
            (fork_corrected_matrix, fork_inverse),
        ):
            if inverse is None:
                inverse_checks.append(None)
            else:
                size = len(matrix)
                checked = (
                    multiply_mod_p(matrix, inverse) == identity(size)
                    and multiply_mod_p(inverse, matrix) == identity(size)
                )
                inverse_checks.append(checked)
                all_full_inverse_checks &= checked

        relative = len(q_indices)
        total_relative += relative
        total_component_upper += component_upper
        total_bar_linear += linear_rank
        total_bar_fork += fork_rank
        blocks.append({
            "rank": rank,
            "relative_dimension": relative,
            "Q_states": [case["q_states"][index] for index in q_indices],
            "S_states": [case["s_states"][index] for index in s_indices],
            "component_rank_crossed_family": {
                "linear_span_bounds": component_bounds,
                "with_all_fork_span_bounds": component_fork_bounds,
                "rank_upper_bound_with_all_fork": component_upper,
            },
            "unreduced_bar_Q_middle_column_ranks": [
                len(basis[0]) if basis else 0 for basis in q_bases
            ],
            "unreduced_bar_S_middle_column_ranks": [
                len(basis[0]) if basis else 0 for basis in s_bases
            ],
            "lifted_bar_linear_rank": linear_rank,
            "lifted_bar_linear_determinant_mod_prime": linear_det,
            "lifted_bar_linear_inverse_check": inverse_checks[0],
            "lifted_bar_all_fork_rank": fork_rank,
            "lifted_bar_all_fork_determinant_mod_prime": fork_det,
            "lifted_bar_all_fork_inverse_check": inverse_checks[1],
            "fork_Q_vector": fork["Q_total_vector"],
            "fork_S_vector": fork["S_total_vector"],
        })
    return {
        "case": case["name"],
        "core": case["core"],
        "relative_dimension": total_relative,
        "component_rank_crossed_family_with_fork_upper_total": (
            total_component_upper
        ),
        "lifted_bar_linear_rank_total": total_bar_linear,
        "lifted_bar_all_fork_rank_total": total_bar_fork,
        "all_available_two_sided_inverse_checks_pass": all_full_inverse_checks,
        "scheuer_pairs_by_ordinary_vertex": gamma_pairs,
        "blocks": blocks,
    }


def render_summary(payload):
    lines = [
        "# Scheuer transport on unreduced bar channels",
        "",
        f"Recorded: `{payload['recorded_at']}`",
        "",
        f"Command: `{payload['command']}`",
        "",
        f"Conventions: {payload['conventions']}.",
        "",
        "| case/core | relative dimension | component-rank + fork upper | lifted bar linear | lifted bar + fork | inverses |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for case in payload["cases"]:
        lines.append(
            f"| {case['case']} `{case['core']}` | {case['relative_dimension']} | "
            f"{case['component_rank_crossed_family_with_fork_upper_total']} | "
            f"{case['lifted_bar_linear_rank_total']} | "
            f"{case['lifted_bar_all_fork_rank_total']} | "
            f"{'yes' if case['all_available_two_sided_inverse_checks_pass'] else 'no'} |"
        )
    lines.extend([
        "",
        "## Construction",
        "",
        "For a Q state `A`, keep the tensor factors",
        "",
        "```text",
        "U(s,p) tensor J_A(p,q) tensor J_x(q,m)",
        "```",
        "",
        "instead of multiplying them to `(U J_A J_x)(s,m)`. Dually retain",
        "",
        "```text",
        "J_y(n,r) tensor J_B(r,u) tensor V(u,t).",
        "```",
        "",
        "A cross block from Q middle `m` to S middle `n` is allowed exactly",
        "when Scheuer's reconstructed hammock boundary map contains `m -> n`.",
        "The script chooses deterministic pivot-column bases of the resulting",
        "state feature spaces and deterministic generic coefficients modulo",
        f"`{PRIME}`. Nonzero determinants and explicit two-sided inverses certify",
        "the displayed interpolation ranks.",
        "",
        "## Exact discriminator",
        "",
        "Collapsing the full component-Hom vector-space categories to the",
        "numbers `h_a(X,Y)` is insufficient. Even allowing an independent",
        "coefficient for every middle and ordinary-vertex pair in the crossed",
        "contraction `h_a(x,t)h_b(s,y)`, the exact sum of column/row span upper",
        "bounds remains below the relative dimension in all three controls,",
        "even after adjoining the all-fork rank-one matrix.",
        "",
        "By contrast, Scheuer middle transport on the unmultiplied bar domains",
        "is full on hereditary D5. It is corank one on crossing and the",
        "commutative square, and the already canonical all-fork exterior term",
        "repairs exactly those two blocks. This is the first tested hammock",
        "lift with full filtered capacity on all three directed controls.",
        "",
        "## Status boundary",
        "",
        "This is not an OP proof and not yet a natural chain pairing. The",
        "pivot-column bases and generic coefficients are interpolation data.",
        "The result proves where the information must be retained: before the",
        "ideal products are multiplied, with Scheuer transport acting on the",
        "middle objects. The next gate is to replace the generic coefficient",
        "matrices by the actual unit/counit connecting maps and prove that the",
        "bar differential and relative exterior correction give filtered",
        "partial inverses under source insertion.",
        "",
    ])
    return "\n".join(lines)


def main():
    cases = [build_case(*spec) for spec in DIRECTED_CASES]
    rows = [analyze_case(case) for case in cases]
    expected = {
        "crossing": (19, 16, 18, 19),
        "D5_hereditary": (41, 40, 41, 41),
        "comm_square": (13, 12, 12, 13),
    }
    for row in rows:
        assert (
            row["relative_dimension"],
            row["component_rank_crossed_family_with_fork_upper_total"],
            row["lifted_bar_linear_rank_total"],
            row["lifted_bar_all_fork_rank_total"],
        ) == expected[row["case"]]
        assert row["all_available_two_sided_inverse_checks_pass"]
    payload = {
        "recorded_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "prime": PRIME,
        "cases": rows,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUT_MD.write_text(render_summary(payload))


if __name__ == "__main__":
    main()
