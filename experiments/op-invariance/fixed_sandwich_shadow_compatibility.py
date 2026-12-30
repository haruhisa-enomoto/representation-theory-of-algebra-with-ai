"""Test exact left/right shadow relations and product-defect indices.

For each requested exact common core, compute stable ideals over GF(2), form
the distinct left shadows UJ_R and right shadows J_RV, and compare raw-pair
incidence with the exact-product predicate (UJ_R)(J_SV)=UJ_KV.  It also
computes the full product-subspace table, canonical scalar/Mobius contractions,
and the first atomic middle channels UJ_R J_x J_SV.

Run at repository root:

    uv run python experiments/op-invariance/fixed_sandwich_shadow_compatibility.py
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from datetime import datetime
from itertools import combinations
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


OUT_JSON = ROOT / "data/op-invariance/fixed_sandwich_shadow_compatibility.json"
OUT_MD = ROOT / "results/op-invariance/fixed_sandwich_shadow_compatibility.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/fixed_sandwich_shadow_compatibility.py"
)
CONVENTIONS = (
    "right modules over GF(2); zero-based QPA indecomposable indices; "
    "H=End(G)/[injectives] in the oracle's source-to-target block convention; "
    "J_R is the stable ideal of maps factoring through coordinate vertices R; "
    "U=HaH for projective-noninjective a and "
    "V=HbH for b=tau(injective-nonprojectives); "
    "left shadow UJ_R and right shadow J_RV are multiplied as exact GF(2) "
    "subspaces modulo maps through injectives"
)


def extreme(state, fixed):
    return sum(bit for bit in (1 << v for v in iter_bits(state)) if state ^ bit in fixed)


def raw_edge(q, s, q_fixed, s_fixed):
    return (extreme(q, q_fixed) | extreme(s, s_fixed)) & ~(q & s) == 0


def maximum_matching(adjacency, right_size):
    match = [-1] * right_size
    def augment(left, seen):
        for right in adjacency[left]:
            if right in seen:
                continue
            seen.add(right)
            if match[right] == -1 or augment(match[right], seen):
                match[right] = left
                return True
        return False
    size = sum(augment(left, set()) for left in range(len(adjacency)))
    pairs = sorted((left, right) for right, left in enumerate(match) if left != -1)
    return size, pairs


def first_hall_witness(adjacency):
    """Return a smallest-cardinality left Hall witness on the fixed tests."""

    for size in range(1, len(adjacency) + 1):
        for lefts in combinations(range(len(adjacency)), size):
            neighbors = sorted({right for left in lefts for right in adjacency[left]})
            if len(neighbors) < len(lefts):
                return {
                    "left_indices": list(lefts),
                    "right_neighbor_indices": neighbors,
                    "defect": len(lefts) - len(neighbors),
                }
        # The selected deficient controls have witnesses of size at most three.
        # Do not launch a broad exponential search if a future fixed input changes.
        if size == 6:
            break
    return None


def graph_stats(adjacency, right_size):
    left_size = len(adjacency)
    reverse = [[] for _ in range(right_size)]
    for left, row in enumerate(adjacency):
        for right in row:
            reverse[right].append(left)
    seen_l, seen_r, components = set(), set(), []
    for side, index in [("L", i) for i in range(left_size)] + [("R", j) for j in range(right_size)]:
        if (side == "L" and index in seen_l) or (side == "R" and index in seen_r):
            continue
        queue = deque([(side, index)])
        ls, rs = set(), set()
        while queue:
            here_side, here = queue.popleft()
            if here_side == "L":
                if here in seen_l:
                    continue
                seen_l.add(here); ls.add(here)
                queue.extend(("R", right) for right in adjacency[here])
            else:
                if here in seen_r:
                    continue
                seen_r.add(here); rs.add(here)
                queue.extend(("L", left) for left in reverse[here])
        edges = sum(right in rs for left in ls for right in adjacency[left])
        components.append({"left": len(ls), "right": len(rs), "edges": edges,
                           "complete": edges == len(ls) * len(rs)})
    matching, pairs = maximum_matching(adjacency, right_size)
    left_degrees = Counter(map(len, adjacency))
    right_degrees = Counter(map(len, reverse))
    left_uniform = len(left_degrees) <= 1
    right_uniform = len(right_degrees) <= 1
    same_uniform_degree = (
        left_uniform
        and right_uniform
        and next(iter(left_degrees), None) == next(iter(right_degrees), None)
    )
    hall_witness = None
    if matching != len(adjacency):
        hall_witness = first_hall_witness(adjacency)
        assert hall_witness is not None, "fixed test expected a Hall witness of size <=6"
    return {
        "edges": sum(map(len, adjacency)),
        "maximum_matching": matching,
        "perfect_matching": matching == len(adjacency) == right_size,
        "matching_pairs": [list(pair) for pair in pairs],
        "first_left_Hall_witness": hall_witness,
        "left_degree_distribution": {
            str(degree): count for degree, count in sorted(left_degrees.items())
        },
        "right_degree_distribution": {
            str(degree): count for degree, count in sorted(right_degrees.items())
        },
        "left_uniform": left_uniform,
        "right_uniform": right_uniform,
        "same_uniform_degree": same_uniform_degree,
        "components": components,
        "component_count": len(components),
        "all_components_complete_bipartite": all(row["complete"] for row in components),
    }


CASES = {
    "crossing": 7961,
    "loop_two_exits": 1991,
    "D4_hereditary": 3855,
    "D5_hereditary": 519186,
}


def analyze_case(name, core):
    status, output = run_gap_program(oracle_program(FL1_CASES[name]), 700)
    assert status == "ok", (name, status, output[-1000:])
    data = parse_oracle(output)
    q_fixed, s_fixed, q_by, s_by = exact_shadow_fibers(data)
    qs, ss = sorted(q_by[core]), sorted(s_by[core])
    algebra = StableIdeals(data)
    boundary_a = vertex_mask(set(data["projectives"]) - set(data["injectives"]))
    boundary_b = vertex_mask(
        data["tau"][vertex]
        for vertex in set(data["injectives"]) - set(data["projectives"])
    )
    U = algebra.through(boundary_a)
    V = algebra.through(boundary_b)
    JK = algebra.through(core)

    # These checks catch both multiplication-orientation mistakes and failure
    # to quotient maps through injectives before comparing subspaces.
    assert algebra.signature(algebra.multiply(U, U)) == algebra.signature(U)
    assert algebra.signature(algebra.multiply(V, V)) == algebra.signature(V)
    assert algebra.signature(algebra.multiply(JK, JK)) == algebra.signature(JK)

    lefts = [algebra.multiply(U, algebra.through(state)) for state in qs]
    rights = [algebra.multiply(algebra.through(state), V) for state in ss]
    left_sigs = [algebra.signature(ideal) for ideal in lefts]
    right_sigs = [algebra.signature(ideal) for ideal in rights]
    assert len(set(left_sigs)) == len(qs), (name, "left-shadow collapse")
    assert len(set(right_sigs)) == len(ss), (name, "right-shadow collapse")

    W = algebra.multiply(algebra.multiply(U, JK), V)
    sandwich_signature = algebra.signature(W)
    realized = [
        [index for index, state in enumerate(ss)
         if raw_edge(q_state, state, q_fixed, s_fixed)]
        for q_state in qs
    ]
    compatible = []
    product_ideals = []
    product_dimensions = []
    for left in lefts:
        products = [algebra.multiply(left, right) for right in rights]
        product_ideals.append(products)
        product_dimensions.append([algebra.dimension(product) for product in products])
        compatible.append([
            index for index, product in enumerate(products)
            if algebra.signature(product) == sandwich_signature
        ])

    defect_dimensions = [
        [algebra.dimension(W) - dimension for dimension in row]
        for row in product_dimensions
    ]
    assert all(value >= 0 for row in defect_dimensions for value in row)
    product_dimension_rank = Matrix(product_dimensions).rank()
    defect_dimension_rank = Matrix(defect_dimensions).rank()
    defect_exponential_ranks = {
        str(base): Matrix([
            [base ** defect for defect in row]
            for row in defect_dimensions
        ]).rank()
        for base in (2, 3, 5)
    }
    sum_ideals = [
        [algebra.add_ideals(left, right) for right in rights]
        for left in lefts
    ]
    sum_dimensions = [
        [algebra.dimension(total) for total in row]
        for row in sum_ideals
    ]
    intersection_excess_dimensions = [
        [
            algebra.dimension(left) + algebra.dimension(right)
            - sum_dimensions[i][j] - algebra.dimension(W)
            for j, right in enumerate(rights)
        ]
        for i, left in enumerate(lefts)
    ]
    assert all(value >= 0 for row in intersection_excess_dimensions for value in row)
    cross_intersection_is_sandwich = all(
        value == 0 for row in intersection_excess_dimensions for value in row
    )

    product_type_by_signature = {}
    product_types = []
    product_type_ids = []
    for row in product_ideals:
        ids = []
        for product in row:
            signature = algebra.signature(product)
            if signature not in product_type_by_signature:
                product_type_by_signature[signature] = len(product_types)
                product_types.append(product)
            ids.append(product_type_by_signature[signature])
        product_type_ids.append(ids)
    product_type_dimensions = [algebra.dimension(product) for product in product_types]
    W_type = product_type_by_signature[sandwich_signature]
    order = sorted(range(len(product_types)), key=lambda index: product_type_dimensions[index], reverse=True)
    upper_mobius = {W_type: 1}
    for lower in order:
        if lower == W_type:
            continue
        strict_uppers = [
            upper for upper in upper_mobius
            if product_type_dimensions[upper] > product_type_dimensions[lower]
            and algebra.is_subset(product_types[lower], product_types[upper])
        ]
        upper_mobius[lower] = -sum(upper_mobius[upper] for upper in strict_uppers)
    assert len(upper_mobius) == len(product_types)
    product_poset_mobius_matrix = [
        [upper_mobius[type_id] for type_id in row]
        for row in product_type_ids
    ]
    product_poset_mobius_rank = Matrix(product_poset_mobius_matrix).rank()
    product_row_profiles = [tuple(row) for row in product_type_ids]
    product_column_profiles = [tuple(column) for column in zip(*product_type_ids)]

    def duplicate_groups(states, profiles):
        groups = defaultdict(list)
        for state, profile in zip(states, profiles):
            groups[profile].append(state)
        return sorted(group for group in groups.values() if len(group) > 1)

    product_left_duplicates = duplicate_groups(qs, product_row_profiles)
    product_right_duplicates = duplicate_groups(ss, product_column_profiles)
    top_left = qs.index(core)
    top_right = ss.index(core)
    assert compatible[top_left] == list(range(len(ss)))
    assert all(top_right in row for row in compatible)
    reduced_qs = [state for state in qs if state != core]
    reduced_ss = [state for state in ss if state != core]
    reduced_row_profiles = [
        tuple(type_id for right, type_id in enumerate(row) if right != top_right)
        for left, row in enumerate(product_type_ids) if left != top_left
    ]
    reduced_column_profiles = [
        tuple(type_id for left, type_id in enumerate(column) if left != top_left)
        for right, column in enumerate(zip(*product_type_ids)) if right != top_right
    ]
    reduced_left_duplicates = duplicate_groups(reduced_qs, reduced_row_profiles)
    reduced_right_duplicates = duplicate_groups(reduced_ss, reduced_column_profiles)

    middle_channel_vertices = list(iter_bits(core))
    middle_channel_dimension_matrices = []
    middle_channel_type_matrices = []
    middle_channel_type_by_signature = {}
    for vertex in middle_channel_vertices:
        middle = algebra.through(1 << vertex)
        left_middle = [algebra.multiply(left, middle) for left in lefts]
        products = [
            [algebra.multiply(filtered, right) for right in rights]
            for filtered in left_middle
        ]
        middle_channel_dimension_matrices.append([
            [algebra.dimension(product) for product in row]
            for row in products
        ])
        type_matrix = []
        for row in products:
            type_row = []
            for product in row:
                signature = algebra.signature(product)
                if signature not in middle_channel_type_by_signature:
                    middle_channel_type_by_signature[signature] = len(middle_channel_type_by_signature)
                type_row.append(middle_channel_type_by_signature[signature])
            type_matrix.append(type_row)
        middle_channel_type_matrices.append(type_matrix)
    middle_channel_dimension_ranks = [
        Matrix(matrix).rank() for matrix in middle_channel_dimension_matrices
    ]
    middle_channel_dimension_sum_rank = Matrix([
        [
            sum(matrix[left][right] for matrix in middle_channel_dimension_matrices)
            for right in range(len(rights))
        ]
        for left in range(len(lefts))
    ]).rank()
    middle_channel_distinct_left_profiles = len({
        tuple(
            matrix[left][right]
            for matrix in middle_channel_type_matrices
            for right in range(len(rights))
        )
        for left in range(len(lefts))
    })
    middle_channel_distinct_right_profiles = len({
        tuple(
            matrix[left][right]
            for matrix in middle_channel_type_matrices
            for left in range(len(lefts))
        )
        for right in range(len(rights))
    })

    # If one raw coordinate realizes both shadows, then J_R^2=J_R gives
    # (UJ_R)(J_RV)=UJ_RV=W_K.  The exact subspace calculation must reflect it.
    assert all(
        set(realized[index]) <= set(compatible[index])
        for index in range(len(qs))
    )

    realized_stats = graph_stats(realized, len(ss))
    compatible_stats = graph_stats(compatible, len(ss))
    for stats in (realized_stats, compatible_stats):
        witness = stats["first_left_Hall_witness"]
        if witness is not None:
            witness["left_states"] = [qs[index] for index in witness["left_indices"]]
            witness["right_neighbor_states"] = [
                ss[index] for index in witness["right_neighbor_indices"]
            ]

    return {
        "case": name,
        "core": core,
        "core_rank": core.bit_count(),
        "H_vertex_count": len(algebra.vertices),
        "boundary_a": boundary_a,
        "boundary_b": boundary_b,
        "Q_states": qs,
        "S_states": ss,
        "Q_extreme_masks": [extreme(state, q_fixed) for state in qs],
        "S_extreme_masks": [extreme(state, s_fixed) for state in ss],
        "left_shadow_dimensions": [algebra.dimension(ideal) for ideal in lefts],
        "right_shadow_dimensions": [algebra.dimension(ideal) for ideal in rights],
        "sandwich_dimension": algebra.dimension(W),
        "product_defect_dimension_values": sorted({
            value for row in defect_dimensions for value in row
        }),
        "product_dimension_rank_over_Q": product_dimension_rank,
        "product_defect_dimension_rank_over_Q": defect_dimension_rank,
        "product_defect_exponential_ranks_over_Q": defect_exponential_ranks,
        "all_cross_intersections_equal_sandwich": cross_intersection_is_sandwich,
        "distinct_product_subspace_count": len(product_types),
        "distinct_full_product_profiles": {
            "left": len(set(product_row_profiles)),
            "right": len(set(product_column_profiles)),
        },
        "full_product_profile_duplicate_state_groups": {
            "left": product_left_duplicates,
            "right": product_right_duplicates,
        },
        "cone_reduced_product_profile_duplicate_state_groups": {
            "left": reduced_left_duplicates,
            "right": reduced_right_duplicates,
        },
        "product_subspace_upper_mobius_value_distribution": {
            str(value): count
            for value, count in sorted(Counter(upper_mobius.values()).items())
        },
        "product_poset_mobius_matrix_rank_over_Q": product_poset_mobius_rank,
        "middle_channel_vertices": middle_channel_vertices,
        "middle_channel_dimension_matrix_ranks_over_Q": middle_channel_dimension_ranks,
        "middle_channel_dimension_sum_rank_over_Q": middle_channel_dimension_sum_rank,
        "middle_channel_distinct_product_subspace_profiles": {
            "left": middle_channel_distinct_left_profiles,
            "right": middle_channel_distinct_right_profiles,
        },
        "distinct_left_shadow_count": len(set(left_sigs)),
        "distinct_right_shadow_count": len(set(right_sigs)),
        "realized_pair_adjacency": realized,
        "product_compatibility_adjacency": compatible,
        "realized_is_subset_of_product_compatibility": True,
        "relations_equal": realized == compatible,
        "added_product_compatibility_edges": (
            compatible_stats["edges"] - realized_stats["edges"]
        ),
        "realized_pair_relation": realized_stats,
        "product_compatibility_relation": compatible_stats,
    }


def render_summary(payload):
    lines = [
        "# Fixed-sandwich shadow compatibility discriminator",
        "",
        f"Date: {payload['date']}",
        f"Command: {payload['command']}",
        f"Conventions: {payload['conventions']}",
        "Scope: four fixed GF(2) exact cores: maximal crossing, maximal loop, "
        "maximal hereditary D4, and mixed-sign hereditary D5. This is a "
        "mechanism discriminator, not a census.",
        "",
        "## Exact graph comparison",
        "",
        "| case/core | shores | relation | edges | max matching | Hall? | "
        "components | degree distributions (L / R) |",
        "|---|---:|---|---:|---:|---|---:|---|",
    ]
    for row in payload["cases"]:
        shores = f"{row['distinct_left_shadow_count']}/{row['distinct_right_shadow_count']}"
        for label, key in [
            ("realized", "realized_pair_relation"),
            ("product", "product_compatibility_relation"),
        ]:
            stats = row[key]
            left_degrees = ", ".join(
                f"{degree}:{count}"
                for degree, count in stats["left_degree_distribution"].items()
            )
            right_degrees = ", ".join(
                f"{degree}:{count}"
                for degree, count in stats["right_degree_distribution"].items()
            )
            lines.append(
                f"| `{row['case']}`/{row['core']} | {shores} | {label} | "
                f"{stats['edges']} | {stats['maximum_matching']} | "
                f"{'yes' if stats['perfect_matching'] else 'no'} | "
                f"{stats['component_count']} | {left_degrees} / {right_degrees} |"
            )
    lines.extend([
        "",
        "Every relation is connected but nonrectangular: its sole component "
        "is not complete bipartite. No product-compatibility relation is "
        "regular with the same degree on the two shores.",
        "",
        "## First obstruction",
        "",
        "Realized incidence is always contained in product compatibility. If "
        "a raw coordinate `R` realizes both shadows, then the coordinate ideal "
        "is idempotent and",
        "",
        "    (U J_R)(J_R V)=U J_R^2 V=U J_R V=W_K.",
        "",
        "The loop core `1991` shows that the extra algebraic condition does "
        "not repair Hall: the two relations are exactly equal. Q shadows "
        "`1984` and `1986` have the unique common compatible right shadow "
        "`1991`, so their two-element set has one neighbor. Both maximum "
        "matchings have size `5<8`.",
        "",
        "The same equality of relations and Hall failure occurs on maximal "
        "D4 (`10<16`). Mixed D5 product compatibility adds edges but still "
        "fails Hall (`30<42`). Crossing passes both matching tests, but its "
        "connected compatibility graph is irregular and nonrectangular. That "
        "explicit matching is a noncircular finite certificate for the fixed "
        "crossing core, but no uniform rule or structural theorem produces it; "
        "the other mandatory controls show that it cannot be the universal "
        "count mechanism. Merely observing that the sole connected component "
        "is balanced would instead reuse the already-equal shore sizes.",
        "",
        "## Signed product-defect audit",
        "",
        "| case/core | shores | distinct full-product profiles L/R | "
        "rank dim(LR) / dim-defect / 2^defect / product-poset Mobius | "
        "atomic-middle full profiles L/R / rank sum_x dim(LJ_xR) |",
        "|---|---:|---:|---:|---:|",
    ])
    for row in payload["cases"]:
        profiles = row["distinct_full_product_profiles"]
        channels = row["middle_channel_distinct_product_subspace_profiles"]
        lines.append(
            f"| `{row['case']}`/{row['core']} | "
            f"{row['distinct_left_shadow_count']}/{row['distinct_right_shadow_count']} | "
            f"{profiles['left']}/{profiles['right']} | "
            f"{row['product_dimension_rank_over_Q']} / "
            f"{row['product_defect_dimension_rank_over_Q']} / "
            f"{row['product_defect_exponential_ranks_over_Q']['2']} / "
            f"{row['product_poset_mobius_matrix_rank_over_Q']} | "
            f"{channels['left']}/{channels['right']} / "
            f"{row['middle_channel_dimension_sum_rank_over_Q']} |"
        )
    loop = next(row for row in payload["cases"] if row["case"] == "loop_two_exits")
    d5 = next(row for row in payload["cases"] if row["case"] == "D5_hereditary")
    lines.extend([
        "",
        "The top left and right shadows are universal product-compatible "
        "vertices. Hence both ordinary Dowker complexes are full simplices. "
        "Deleting those two cone points does not repair the labeled table. "
        f"On loop `1991`, the distinct left shadows "
        f"`{loop['cone_reduced_product_profile_duplicate_state_groups']['left'][0]}` "
        "still have identical exact product subspaces against every remaining "
        "right shadow. On mixed D5 the first surviving duplicate group is "
        f"`{d5['cone_reduced_product_profile_duplicate_state_groups']['left'][0]}`.",
        "",
        "Therefore no scalar pairing of the form `B(L,R)=phi(LR)` can be "
        "nondegenerate on the shadow quotients, even when `phi` retains the "
        "full product subspace before scalarization. Total product dimension, "
        "defect dimension, exponential defect weight, and the upper Mobius "
        "character of the realized product-subspace poset all have the strict "
        "ranks displayed above. In all four fixed controls every cross "
        "intersection is exactly `L intersect R=W`; the resulting elementary "
        "Mayer--Vietoris dimension character is consequently separable and "
        "does not restore rank.",
        "",
        "The first higher word `L J_x R` is genuinely richer: its complete "
        "subspace-valued profile separates both shores on loop, D4, and mixed "
        "D5, though not crossing. Its individual dimension matrices remain "
        "very low rank, as does their unweighted sum. Thus a surviving higher "
        "index must retain actual "
        "atomic channel subspaces and further crossing data; a scalar middle-"
        "channel contraction is not enough.",
        "",
        "## Conclusion",
        "",
        "Exact-product compatibility is a genuine algebraic enlargement of "
        "raw incidence in crossing and D5, but it cannot universally pair "
        "the shadow sets and supplies no regular or rectangular double-count. "
        "The stronger product-defect audit rules out every pairwise scalar "
        "character of `LR`, not only the binary predicate. A structural "
        "conservation law must use a higher, nonlocal channel complex or "
        "independent representation-theoretic labels.",
    ])
    return "\n".join(lines) + "\n"


def main():
    rows = [analyze_case(name, core) for name, core in CASES.items()]
    payload = {
        "name": "fixed_sandwich_shadow_compatibility",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": {
            "field": "GF(2)",
            "fixed_cases_and_cores": CASES,
            "broad_census": False,
        },
        "theorem_checks": {
            "boundary_and_coordinate_ideals_are_idempotent": True,
            "left_shadows_are_distinct_on_exact_Q_states": True,
            "right_shadows_are_distinct_on_exact_S_states": True,
            "realized_pair_incidence_is_contained_in_product_compatibility": True,
            "top_left_and_right_shadows_are_universal_product_cones": True,
        },
        "cases": rows,
        "conclusion": {
            "loop_product_relation_equals_realized_relation": rows[1]["relations_equal"],
            "loop_product_relation_has_perfect_matching": rows[1]["product_compatibility_relation"]["perfect_matching"],
            "all_product_relations_same_degree_regular": all(
                row["product_compatibility_relation"]["same_uniform_degree"]
                for row in rows
            ),
            "all_product_relations_rectangular_by_components": all(
                row["product_compatibility_relation"]["all_components_complete_bipartite"]
                for row in rows
            ),
            "pairwise_full_product_profiles_separate_loop_left_shadows": (
                rows[1]["distinct_full_product_profiles"]["left"]
                == rows[1]["distinct_left_shadow_count"]
            ),
            "pairwise_full_product_profiles_separate_D5_left_shadows": (
                rows[3]["distinct_full_product_profiles"]["left"]
                == rows[3]["distinct_left_shadow_count"]
            ),
            "atomic_middle_full_profiles_separate_loop_and_D5": all(
                rows[index]["middle_channel_distinct_product_subspace_profiles"][side]
                == rows[index][f"distinct_{side}_shadow_count"]
                for index in (1, 3) for side in ("left", "right")
            ),
        },
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    OUT_MD.write_text(render_summary(payload))
    print(json.dumps({
        "date": payload["date"],
        "cases": [
            {
                "case": row["case"],
                "core": row["core"],
                "realized_matching": row["realized_pair_relation"]["maximum_matching"],
                "product_matching": row["product_compatibility_relation"]["maximum_matching"],
                "shores": row["distinct_left_shadow_count"],
                "relations_equal": row["relations_equal"],
            }
            for row in rows
        ],
    }, indent=2))


if __name__ == "__main__":
    main()
