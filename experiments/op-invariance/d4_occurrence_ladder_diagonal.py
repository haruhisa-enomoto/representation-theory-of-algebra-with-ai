#!/usr/bin/env python3
"""Certify the integral occurrence skeleton behind the D4 wall diagonal.

This is a fixed hereditary D4 control, not an indecomposable-count sweep.  It
computes Iyama's positive-part theta recurrence from the stored AR mesh,
retains the three labelled occurrences which create ``2*8``, and verifies the
anchored quotient and arm-equivariant diagonal over the integers.
"""

from __future__ import annotations

import json
from math import gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
MESH_PATH = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
CURRENT_PATH = ROOT / "data/op-invariance/source_hammock_bigraded_current.json"
DATA_PATH = ROOT / "data/op-invariance/d4_occurrence_ladder_diagonal.json"
RESULT_PATH = ROOT / "results/op-invariance/d4_occurrence_ladder_diagonal.md"


def matmul(left: list[list[int]], right: list[list[int]]) -> list[list[int]]:
    return [
        [sum(a * b for a, b in zip(row, column)) for column in zip(*right)]
        for row in left
    ]


def matvec(matrix: list[list[int]], vector: list[int]) -> list[int]:
    return [sum(a * b for a, b in zip(row, vector)) for row in matrix]


def support(vector: list[int]) -> dict[str, int]:
    return {str(index): value for index, value in enumerate(vector) if value}


def nonnegative_coefficients(polynomial: sp.Expr, x: sp.Symbol, z: sp.Symbol) -> bool:
    return all(coefficient >= 0 for coefficient in sp.Poly(polynomial, x, z).coeffs())


def signed_tail_entries(tail: dict[str, object]) -> dict[int, int]:
    entries = {
        entry["mask"]: entry["coefficient"]
        for entry in tail["arm_fixed_masks"]
    }
    for orbit in tail["moving_orbits"]:
        for mask in orbit["masks"]:
            entries[mask] = orbit["coefficient_per_mask"]
    return entries


def d4_arm_swap(mask: int) -> int:
    result = mask
    for left, right in ((2, 3), (6, 7), (10, 11)):
        if bool(mask >> left & 1) != bool(mask >> right & 1):
            result ^= (1 << left) ^ (1 << right)
    return result


def certificate() -> dict[str, object]:
    mesh = json.loads(MESH_PATH.read_text())["mesh_data"]["D4_star"]
    n = mesh["n"]

    theta = [[0 for _ in range(n)] for _ in range(n)]
    for target in range(n):
        middle = (
            mesh["radp"][str(target)]
            if mesh["proj"][str(target)]
            else mesh["mid"][str(target)]
        )
        for source in middle:
            theta[source][target] += 1

    tau = [[0 for _ in range(n)] for _ in range(n)]
    for target, source in mesh["tau"].items():
        tau[int(source)][int(target)] = 1

    theta_terms: list[list[int]] = [[0 for _ in range(n)]]
    theta_terms[0][4] = 1
    theta_terms.append(matvec(theta, theta_terms[0]))
    while any(theta_terms[-1]) or len(theta_terms) < 6:
        raw = [
            left - right
            for left, right in zip(
                matvec(theta, theta_terms[-1]),
                matvec(tau, theta_terms[-2]),
            )
        ]
        theta_terms.append([max(value, 0) for value in raw])
        if len(theta_terms) > 12:
            raise AssertionError("D4 theta recurrence did not terminate")

    expected_theta = [
        {"4": 1},
        {"5": 1, "6": 1, "7": 1},
        {"8": 2},
        {"9": 1, "10": 1, "11": 1},
        {"0": 1},
        {},
    ]
    assert [support(term) for term in theta_terms[:6]] == expected_theta
    domains = [support(matvec(tau, term)) for term in theta_terms[:5]]
    assert domains == [
        {"8": 1},
        {"9": 1, "10": 1, "11": 1},
        {"0": 2},
        {"1": 1, "2": 1, "3": 1},
        {},
    ]

    # The old full subcategory is B=k(0->1<-2).  Verify its label dictionary
    # directly from the Hom matrix reconstructed from the D4 mesh.
    mesh_matrix = sp.eye(n)
    tau_dictionary = {int(target): source for target, source in mesh["tau"].items()}
    for target in range(n):
        middle = (
            mesh["radp"][str(target)]
            if mesh["proj"][str(target)]
            else mesh["mid"][str(target)]
        )
        for source in middle:
            mesh_matrix[source, target] -= 1
        if target in tau_dictionary:
            mesh_matrix[tau_dictionary[target], target] += 1
    inward_hom = mesh_matrix.inv().T
    old_labels = [6, 4, 7, 2, 9, 3]
    expected_old_hom = sp.Matrix(
        [
            [1, 0, 0, 1, 1, 0],
            [1, 1, 1, 0, 1, 0],
            [0, 0, 1, 0, 1, 1],
            [0, 0, 0, 1, 0, 0],
            [0, 0, 0, 1, 1, 1],
            [0, 0, 0, 0, 0, 1],
        ]
    )
    assert inward_hom.extract(old_labels, old_labels) == expected_old_hom

    # theta(theta_1 4)=8_5+8_6+8_7 and tau(theta_0 4)=8.  The mesh copy is
    # diagonal in the occurrence basis.  Source deletion distinguishes arm 5,
    # so subtracting its coordinate identifies the quotient with the two old
    # arm channels, later ending at I0 and I2.
    diagonal_mesh = [[1], [1], [1]]
    anchored_quotient = [[-1, 1, 0], [-1, 0, 1]]
    assert matmul(anchored_quotient, diagonal_mesh) == [[0], [0]]
    assert sp.Matrix(anchored_quotient).rank() == 2
    minors = [
        int(sp.Matrix(anchored_quotient)[:, columns].det())
        for columns in ((0, 1), (0, 2), (1, 2))
    ]
    assert gcd(*(abs(value) for value in minors)) == 1
    assert sp.Matrix(anchored_quotient).nullspace() == [sp.Matrix([1, 1, 1])]

    arm_swap = [[1, 0, 0], [0, 0, 1], [0, 1, 0]]
    wall_swap = [[0, 1], [1, 0]]
    assert matmul(wall_swap, anchored_quotient) == matmul(
        anchored_quotient, arm_swap
    )

    wall_diagonal = [[1], [1]]
    wall_antidiagonal = [[1], [-1]]
    wall_cokernel = [[-1, 1]]
    assert matmul(wall_cokernel, wall_diagonal) == [[0]]
    assert matmul(wall_swap, wall_diagonal) == wall_diagonal
    assert matmul(wall_swap, wall_antidiagonal) == [
        [-row[0]] for row in wall_antidiagonal
    ]
    assert gcd(*(abs(row[0]) for row in wall_diagonal)) == 1
    assert gcd(*(abs(row[0]) for row in wall_antidiagonal)) == 1

    current = json.loads(CURRENT_PATH.read_text())
    d4 = next(
        control
        for control in current["controls"]
        if control["name"] == "inward_D4_source_deletion"
    )
    capacity = d4["canonical_layer_peeling"]["two_copy_capacity"]
    arm_action = d4["first_wave_arm_action"]
    debt_actions = {
        tuple(tail["current_bidegree"]): tail["debt_action"]
        for tail in arm_action["negative_tails"]
    }
    assert debt_actions == {
        (4, 4): "trivial",
        (5, 4): "trivial",
        (4, 5): "trivial",
        (5, 5): "sign",
    }
    reserved_square = arm_action["reserved_second_wave_wall_square"]
    assert {
        tuple(cell["current_bidegree"]): tuple(
            channel["mask"] for channel in cell["channels"]
        )
        for cell in reserved_square["cells"]
    } == {
        (4, 4): (3919, 3983),
        (4, 5): (3951, 4015),
        (5, 4): (3935, 3999),
        (5, 5): (3967, 4031),
    }

    tails_by_degree = {
        tuple(tail["current_bidegree"]): signed_tail_entries(tail)
        for tail in arm_action["negative_tails"]
    }
    assert all(
        mask & (1 << 4) and mask & (1 << 5)
        for entries in tails_by_degree.values()
        for mask in entries
    )
    lower_cancellations = {
        (4, 4): {
            "pairs": [(3647, 4082), (3199, 3574), (3263, 3578)],
            "residue": [4081],
        },
        (5, 4): {
            "pairs": [
                (3327, 3582),
                (1535, 4085),
                (2559, 4089),
                (3711, 4086),
                (3775, 4090),
            ],
            "residue": [4083],
        },
        (4, 5): {"pairs": [], "residue": [4083]},
    }
    for degree, cancellation in lower_cancellations.items():
        entries = tails_by_degree[degree]
        paired_sources = [source for source, _ in cancellation["pairs"]]
        paired_targets = [target for _, target in cancellation["pairs"]]
        assert all(entries[source] == 1 for source in paired_sources)
        assert all(entries[target] == -1 for target in paired_targets)
        assert all(entries[residue] == -1 for residue in cancellation["residue"])
        assert sorted(entries) == sorted(
            paired_sources + paired_targets + cancellation["residue"]
        )
        pair_set = set(cancellation["pairs"])
        assert {
            (d4_arm_swap(source), d4_arm_swap(target))
            for source, target in pair_set
        } == pair_set
        assert all(
            d4_arm_swap(residue) == residue
            for residue in cancellation["residue"]
        )

    source_bottom_to_middle = [[1], [1]]
    source_middle_to_top_pair = [[1, -1], [1, -1]]
    source_top_to_sign = [[1, -1]]
    boolean_middle_to_anchor = [[1, -1]]
    mesh_anchor_to_wall_pair = [[1], [1]]
    assert matmul(mesh_anchor_to_wall_pair, boolean_middle_to_anchor) == (
        source_middle_to_top_pair
    )
    assert matmul(source_middle_to_top_pair, source_bottom_to_middle) == [
        [0],
        [0],
    ]
    assert matmul(source_top_to_sign, source_middle_to_top_pair) == [[0, 0]]
    assert sp.Matrix(source_bottom_to_middle).rank() == 1
    assert sp.Matrix(source_middle_to_top_pair).nullspace() == [sp.Matrix([1, 1])]
    assert sp.Matrix(source_middle_to_top_pair).columnspace() == [
        sp.Matrix([1, 1])
    ]
    assert sp.Matrix(source_top_to_sign).nullspace() == [sp.Matrix([1, 1])]

    target_gate = arm_action["target_relative_gate_square"]
    assert len(target_gate["gate_rows"]) == 8
    assert len(target_gate["incidence_edges"]) == 8
    for row in target_gate["gate_rows"]:
        expected_failures = [11] if row["selected_arm"] == 6 else [10]
        if not row["hammock_toggle_anchor_5"]:
            expected_failures.insert(0, 9)
        assert row["C1_failures_in_wall_layer"] == expected_failures
        assert row["residual_Q"] and not row["residual_S"]
        assert row["base_after_wall_layer_Q_and_S"]

    target_bottom_to_middle = [
        [1, 0],
        [0, 1],
        [1, 0],
        [0, 1],
    ]
    target_middle_to_top = [
        [1, 0, -1, 0],
        [0, 1, 0, -1],
    ]
    lower_bottom_carrier = [[1], [1]]
    lower_middle_carrier = [
        [1, 0],
        [1, 0],
        [0, 1],
        [0, 1],
    ]
    top_occurrence_lift = [[1, 0], [0, 1]]
    top_antidiagonal_factorization = [[1, -1], [-1, 1]]
    assert matmul(target_middle_to_top, target_bottom_to_middle) == [
        [0, 0],
        [0, 0],
    ]
    assert matmul(target_bottom_to_middle, lower_bottom_carrier) == matmul(
        lower_middle_carrier, source_bottom_to_middle
    )
    assert matmul(target_middle_to_top, lower_middle_carrier) == matmul(
        top_occurrence_lift, source_middle_to_top_pair
    )
    assert matmul(top_antidiagonal_factorization, source_middle_to_top_pair) == [
        [0, 0],
        [0, 0],
    ]
    assert matmul(target_middle_to_top, lower_middle_carrier) != matmul(
        top_antidiagonal_factorization, source_middle_to_top_pair
    )
    a, b = sp.symbols("a b", integer=True)
    primitive_top_lifts = sp.solve(
        [a + b - 1, (a - b) ** 2 - 1],
        [a, b],
        dict=True,
    )
    assert primitive_top_lifts == [{a: 0, b: 1}, {a: 1, b: 0}]
    x, z = sp.symbols("x z")
    debt = sp.sympify(capacity["debt"])
    credit = sp.sympify(capacity["second_wave_credit"])
    remainder_after_two_slots = sp.expand(credit - 2 * debt)
    cokernel_after_diagonal = sp.expand(credit - debt)
    assert sp.expand(debt - x**4 * z**4 * (x + 1) * (z + 1)) == 0
    assert sp.expand(
        credit
        - x**3
        * z**3
        * (x + 1)
        * (z + 1)
        * (2 * x * z + x + z + 2)
    ) == 0
    assert nonnegative_coefficients(remainder_after_two_slots, x, z)
    assert nonnegative_coefficients(cokernel_after_diagonal, x, z)

    return {
        "conventions": {
            "control": "fixed inward hereditary D4 source deletion",
            "theta": "Iyama theta_n^+ recurrence with positive part in the split AR mesh",
            "occurrences": "the subscripts on repeated vertex 8 remember the predecessor arm before minimalization",
            "integrality": "all displayed occurrence and diagonal maps are over Z and hence base-change to every field",
        },
        "old_label_dictionary": {
            "2": "I0",
            "3": "I2",
            "4": "P1",
            "6": "P0",
            "7": "P2",
            "9": "I1",
        },
        "theta_ladder_for_X_4": {
            "theta_terms_n_0_through_5": expected_theta,
            "tau_theta_terms_n_0_through_4": domains,
            "display": [
                "theta_0=4=P1",
                "theta_1=5+6+7",
                "theta_2=2*8",
                "theta_3=9+10+11",
                "theta_4=0 (vertex label 0)",
                "theta_5=zero object",
            ],
        },
        "positive_part_before_minimalization": {
            "theta_theta_1": "8_5+8_6+8_7",
            "tau_theta_0": "8",
            "mesh_diagonal_Z_to_Z3": diagonal_mesh,
            "distinguished_hammock_anchor": 5,
            "anchored_quotient_rows_I0_I2_columns_5_6_7": anchored_quotient,
            "kernel_generator": [1, 1, 1],
            "maximal_minors": minors,
            "arm_chains": {
                "anchor": "5 ->tau 9=I1 ->tau 1=new simple injective",
                "I0_channel": "6=P0 ->tau 10 ->tau 2=I0",
                "I2_channel": "7=P2 ->tau 11 ->tau 3=I2",
            },
            "a2_occurrence_matrix_rows_I0_I2_columns_9_10_11": anchored_quotient,
            "arm_swap_equivariant": True,
            "mesh_path_normal_form": {
                "central_relation": "p5+p6+p7=0 for the three length-two paths 8->(5,6,7)->4",
                "arm_relations": "p5*r5=0, p6*r6=0, p7*r7=0, where r5,r6,r7 start at 9,10,11",
                "b2": "[p6,p7]: 8_I0+8_I2 -> 4",
                "a2": "[[-r5,r6,0],[-r5,0,r7]]: 9+10+11 -> 8_I0+8_I2",
                "complex_check": "b2*a2=[-(p6+p7)r5,p6r6,p7r7]=[p5r5,0,0]=0",
            },
        },
        "forced_wall_diagonal": {
            "map_Z_to_Z_I0_plus_Z_I2": wall_diagonal,
            "cokernel_map": wall_cokernel,
            "primitive": True,
            "arm_swap_fixed": True,
            "base_change_injective_over_every_field": True,
            "uniqueness": "for the trivial arm action on the rank-one source, the fixed sublattice is Z*(1,1), so a primitive equivariant injection is unique up to sign",
        },
        "graded_equivariant_wall_carrier": {
            "debt_actions_by_bidegree": {
                f"{old_degree},{hammock_degree}": action
                for (old_degree, hammock_degree), action in sorted(debt_actions.items())
            },
            "trivial_source_map": wall_diagonal,
            "sign_source_map": wall_antidiagonal,
            "rule": "use the diagonal in bidegrees (4,4),(5,4),(4,5) and the anti-diagonal in bidegree (5,5)",
            "integral_sign_certificate": "at (5,5), the virtual tail is T-P=-Sign because 0->T_diagonal->P->Sign->0 over Z",
            "base_change_injective_over_every_field": True,
            "reserved_second_wave_wall_square": reserved_square,
        },
        "nonminimal_source_koszul_resolution": {
            "lower_equivariant_cancellations": {
                f"{degree[0]},{degree[1]}": cancellation
                for degree, cancellation in lower_cancellations.items()
            },
            "residue_occurrences": {
                "bottom_4_4": "mask 4081 = Omega-{1,2,3}",
                "middle_5_4": "mask 4083 = Omega-{2,3}",
                "middle_4_5": "a second occurrence of mask 4083 = Omega-{2,3}",
                "top_fixed_factor": "mask 3583 = Omega-{9}",
                "top_permutation_pair": "masks 4087,4091 = Omega-{3},Omega-{2}",
            },
            "bottom_to_middle": source_bottom_to_middle,
            "boolean_middle_to_anchor": boolean_middle_to_anchor,
            "mesh_anchor_to_wall_pair": mesh_anchor_to_wall_pair,
            "source_factor_is_not_literal_vertex_toggle_square": {
                "all_tail_masks_contain_vertices_4_and_5": True,
                "interpretation": "the source (1+x)(1+z) factor is produced by signed tail/Stokes cancellation, whereas the target wall square literally toggles vertices 4 and 5",
            },
            "middle_to_top_permutation_pair": source_middle_to_top_pair,
            "top_pair_to_sign_quotient": source_top_to_sign,
            "factorization": "middle_to_top = diagonal(T->P) composed with difference(T^2->T); the intermediate T is the top fixed state Omega-{9}",
            "exact_sequence": "0 -> T -> T^2 -> P -> Sign -> 0",
            "base_change_exact_over_every_field": True,
            "warning": "minimalizing P/diagonal to Sign before assembling the lower occurrences kills every integral C2-equivariant map from the trivial middle lattices",
        },
        "target_gate_incidence_comparison": {
            "gate_certificate": target_gate,
            "target_bottom_to_middle": target_bottom_to_middle,
            "target_middle_to_top": target_middle_to_top,
            "source_to_target_bottom": lower_bottom_carrier,
            "source_to_target_middle": lower_middle_carrier,
            "source_to_target_top_occurrence_lift": top_occurrence_lift,
            "commuting_square": True,
            "top_effective_sign_transport": "the identity occurrence lift induces the identity from coker(diagonal T->P) to coker(diagonal T->P); it is not an anti-diagonal submodule inclusion",
            "primitive_equivariant_top_lifts": [
                [[0, 1], [1, 0]],
                [[1, 0], [0, 1]],
            ],
            "uniqueness": "an equivariant top lift [[a,b],[b,a]] must have a+b=1; requiring its induced sign-quotient map a-b to be invertible after every base change gives a-b=+/-1, hence identity or arm swap",
            "anti_diagonal_no_go": {
                "top_first_factorization": top_antidiagonal_factorization,
                "kills_source_mesh_diagonal": True,
                "fails_chain_equation": True,
                "interpretation": "the virtual anti-diagonal carrier of the minimalized top debt cannot be used as the chain-level lift into the ordinary target incidence square",
            },
        },
        "graded_current_carrier": {
            "debt_hilbert_series": str(sp.factor(debt)),
            "second_wave_credit_hilbert_series": str(sp.factor(credit)),
            "two_labelled_wall_slots": str(sp.factor(2 * debt)),
            "credit_complement_after_reserving_both_slots": str(
                sp.factor(remainder_after_two_slots)
            ),
            "cokernel_after_the_diagonal": str(sp.factor(cokernel_after_diagonal)),
            "interpretation": "formally reserve D tensor (Z*I0 plus Z*I2) inside the positive current and use id_D tensor (1,1); its cokernel remains coefficientwise nonnegative",
        },
        "limitation": "This certifies the occurrence-labelled integral carrier, the exact source resolution, the target C1-gate incidence square, and their nonminimal integral chain comparison at closure-state level. It does not yet realize that comparison functorially between the categorical Q/S gate or coordinate-resolution complexes, nor prove its occurrence-local analogue on an arbitrary directed AR ladder.",
    }


def main() -> None:
    result = certificate()
    DATA_PATH.write_text(json.dumps(result, indent=2) + "\n")

    ladder = result["theta_ladder_for_X_4"]
    quotient = result["positive_part_before_minimalization"]
    carrier = result["graded_current_carrier"]
    lines = [
        "# D4 occurrence-labelled Iyama ladder and wall diagonal",
        "",
        "Script: `experiments/op-invariance/d4_occurrence_ladder_diagonal.py`",
        "",
        "Command: `uv run python experiments/op-invariance/d4_occurrence_ladder_diagonal.py`",
        "",
        "This is one fixed hereditary D4 mechanism control, not an indecomposable-count sweep.",
        "",
        "## Complete occurrence ladder",
        "",
        "For `X=4=P1`, the exact positive-part recurrence gives:",
        "",
    ]
    lines.extend(f"- `{row}`" for row in ladder["display"])
    lines.extend(
        [
            "",
            "Before the positive part which creates `theta_2=2*8`, the three copies are labelled by their predecessor arms: `8_5+8_6+8_7`. The removed copy is the diagonal `1 |-> (1,1,1)`. Source deletion distinguishes the hammock arm `5`; subtracting that coordinate gives",
            "",
            "```text",
            "q = [-1  1  0]",
            "    [-1  0  1].",
            "```",
            "",
            f"Its kernel is `{quotient['kernel_generator']}`, its maximal minors are `{quotient['maximal_minors']}`, and it is equivariant for the swap of the two old arms. Its rows follow the translation chains `6=P0 -> 10 -> 2=I0` and `7=P2 -> 11 -> 3=I2`; the anchor follows `5 -> 9=I1 -> 1`.",
            "",
            "Thus the two occurrences of vertex `8` acquire an integral, arm-equivariant end-wall labelling before minimalization. In the standard mesh category, if `p_i` is the path `8 -> i -> 4` and `r_5,r_6,r_7` are the preceding arrows starting at `9,10,11`, then `p_5+p_6+p_7=0` and `p_5r_5=p_6r_6=p_7r_7=0`. Choosing `b_2=[p_6,p_7]`, the ladder differential is",
            "",
            "```text",
            "a_2 = [-r_5  r_6   0 ]",
            "      [-r_5   0   r_7],",
            "```",
            "",
            "and `b_2 a_2=0` follows directly from those mesh relations. Its occurrence coefficient matrix is `q`.",
            "",
            "## Forced diagonal carrier",
            "",
            "Retaining the first-wave virtual closure states determines the arm action of the debt. It is trivial in bidegrees `(4,4),(5,4),(4,5)` and the sign action in bidegree `(5,5)`. Therefore the primitive equivariant carrier is degree-dependent:",
            "",
            "```text",
            "trivial degree:  1 |-> (1, 1),",
            "sign degree:     1 |-> (1,-1).",
            "```",
            "",
            f"The top sign is integral: its virtual tail is `T-P=-Sign`, using `0 -> T_diagonal -> P -> Sign -> 0`. Both maps are injective after base change to every field. The target `2N` is an explicit eight-mask Boolean square: choose arm `6=P0` or `7=P2`, omit the opposite arm, and freely toggle `4=P1` and hammock anchor `5`. For the debt series `N={carrier['debt_hilbert_series']}`, the remaining positive complement is `{carrier['credit_complement_after_reserving_both_slots']}`. After applying the degree-dependent carrier, the cokernel has series `{carrier['cokernel_after_the_diagonal']}`, again coefficientwise nonnegative.",
            "",
            "## Nonminimal source Koszul resolution",
            "",
            "Equivariant cancellation of the three lower tails leaves `Omega-{1,2,3}` at `(4,4)` and two occurrence-labelled copies of `Omega-{2,3}` at the middle bidegrees. Together with the unminimalized top presentation `Omega-{9} -> (Omega-{3})+(Omega-{2})`, these splice to",
            "",
            "```text",
            "0 -> T --[1;1]--> T^2",
            "     --[[1,-1],[1,-1]]--> P",
            "     --[1,-1]--> Sign -> 0.",
            "```",
            "",
            "This sequence is exact integrally and after base change to every field. The middle map factors through the fixed top state: first take the difference of the two middle occurrences, then apply the diagonal into the top permutation pair. Minimalizing the top pair to `Sign` before assembly would make every equivariant map from a trivial middle lattice vanish.",
            "",
            "Every mask in these four signed source tails contains both vertices `4` and `5`. Consequently the source factor `(1+x)(1+z)` is not a literal toggle square: it is created by signed tail (Stokes/Koszul) cancellation. The target wall square, by contrast, literally toggles vertices `4` and `5`. The missing comparison must therefore transport a tail resolution to a selection square, not identify masks term by term.",
            "",
            "## Target gate incidence and the nonminimal comparison",
            "",
            "Resolving the eight target masks through the wall layer `[9,10,11]` shows that each is Q-admissible but S-inadmissible, while its base after deleting that layer is both Q- and S-admissible. Selecting arm `6` and omitting arm `7` forces the `C1` failure at wall `11`; selecting arm `7` forces the symmetric failure at wall `10`. Omitting anchor `5` adds the common wall-`9` failure, while toggling `4=P1` changes no `C1` gate. The inclusion edges are therefore the ordinary signed Boolean incidence square on toggles `4,5`, tensored with the two arm channels `P`.",
            "",
            "Let the target differentials be `[I;I]:P->P^2` and `[I,-I]:P^2->P`. The source-to-target maps are the diagonal `T->P` at the bottom, its block diagonal on the two middle occurrences, and the identity `P->P` on the unminimalized top occurrence pair. Both chain squares commute integrally. More generally an equivariant top lift `[[a,b],[b,a]]` must satisfy `a+b=1`; requiring a primitive sign-quotient map after every base change leaves only the identity and the arm swap. The occurrence labels select the identity.",
            "",
            "Thus the effective top `Sign` is transported as the quotient `P/diagonal(T)`, not by first embedding it as the anti-diagonal submodule of `P`. The anti-diagonal factorization kills the mesh diagonal and fails the target chain equation. This is the concrete target-side form of totalization before minimalization.",
            "",
            "## Exact boundary of the certificate",
            "",
            result["limitation"],
            "",
        ]
    )
    RESULT_PATH.write_text("\n".join(lines))


if __name__ == "__main__":
    main()
