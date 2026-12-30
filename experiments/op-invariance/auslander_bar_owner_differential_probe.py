"""Certify the first actual bar-differential owner discriminators.

This is deliberately a two-case probe, not a census.  It checks the fixed
equioriented hereditary A4 masks 15/113 and crossing masks 599/6246.  The
load-bearing calculation is composition in the actual QPA Hom category over
GF(2).  The mathematical interpretation is the normalized radical bar
differential

    d_3(f|g|h) = (gf)|h - f|(hg).

Run from the repository root with

    uv run python experiments/op-invariance/auslander_bar_owner_differential_probe.py
"""
from __future__ import annotations

from datetime import datetime
from itertools import permutations
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle
from subcat.qpa_pipeline_lib import run_gap_program


OUT_JSON = ROOT / "data/op-invariance/auslander_bar_owner_differential_probe.json"
OUT_MD = ROOT / "results/op-invariance/auslander_bar_owner_differential_probe.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/auslander_bar_owner_differential_probe.py"
)


CASES = {
    "equioriented_A4": {
        "oracle_case": "A4_linear",
        "masks": [15, 113],
        "tau": {4: 7, 5: 9, 6: 1, 7: 8, 8: 3, 9: 2},
        "left": [1, 2, 3],
        "right": [4, 5, 6],
        "plus_witnesses": {1: [4], 2: [7], 3: [8]},
        "minus_witnesses": {4: [7], 5: [8], 6: [3]},
    },
    "crossing": {
        "oracle_case": "crossing",
        "masks": [599, 6246],
        "tau": {5: 8, 6: 12, 7: 11, 8: 0, 9: 3, 10: 4, 11: 10, 12: 9},
        "left": [0, 4, 9],
        "right": [5, 11, 12],
        "plus_witnesses": {0: [11], 4: [10], 9: [7]},
        "minus_witnesses": {5: [8], 11: [3], 12: [4]},
    },
}


def hom_basis(oracle: dict, source: int, target: int) -> list[tuple[tuple[int, ...], ...]]:
    """Return the QPA Hom basis as total-coordinate GF(2) row matrices."""

    source_dimension = oracle["dimensions"][source]
    rows = oracle["images"].get((source, target), [])
    if len(rows) % source_dimension:
        raise AssertionError((source, target, len(rows), source_dimension))
    return [
        tuple(tuple(int(value) % 2 for value in row) for row in rows[start:start + source_dimension])
        for start in range(0, len(rows), source_dimension)
    ]


def compose(
    first: tuple[tuple[int, ...], ...],
    second: tuple[tuple[int, ...], ...],
) -> tuple[tuple[int, ...], ...]:
    """Compose source--first-->middle--second-->target over GF(2)."""

    if not first:
        return ()
    middle_dimension = len(first[0])
    if len(second) != middle_dimension:
        raise AssertionError((middle_dimension, len(second)))
    target_dimension = len(second[0]) if second else 0
    return tuple(
        tuple(
            sum(first_row[j] * second[j][k] for j in range(middle_dimension)) % 2
            for k in range(target_dimension)
        )
        for first_row in first
    )


def unique_hom(oracle: dict, source: int, target: int):
    basis = hom_basis(oracle, source, target)
    if len(basis) != 1:
        raise AssertionError((source, target, "expected Hom dimension one", len(basis)))
    return basis[0]


def zero_matrix(matrix) -> bool:
    return all(value == 0 for row in matrix for value in row)


def polynomial_add(left: dict[int, int], right: dict[int, int]) -> dict[int, int]:
    answer = dict(left)
    for degree, coefficient in right.items():
        answer[degree] = answer.get(degree, 0) + coefficient
        if not answer[degree]:
            del answer[degree]
    return answer


def polynomial_scale(polynomial: dict[int, int], scalar: int) -> dict[int, int]:
    return {
        degree: scalar * coefficient
        for degree, coefficient in polynomial.items()
        if scalar * coefficient
    }


def polynomial_multiply(left: dict[int, int], right: dict[int, int]) -> dict[int, int]:
    answer: dict[int, int] = {}
    for left_degree, left_coefficient in left.items():
        for right_degree, right_coefficient in right.items():
            degree = left_degree + right_degree
            answer[degree] = answer.get(degree, 0) + left_coefficient * right_coefficient
    return {degree: coefficient for degree, coefficient in answer.items() if coefficient}


def permutation_sign(permutation: tuple[int, ...]) -> int:
    inversions = sum(
        permutation[i] > permutation[j]
        for i in range(len(permutation))
        for j in range(i + 1, len(permutation))
    )
    return -1 if inversions % 2 else 1


def determinant(matrix: list[list[dict[int, int]]]) -> dict[int, int]:
    answer: dict[int, int] = {}
    for permutation in permutations(range(len(matrix))):
        term = {0: permutation_sign(permutation)}
        for row, column in enumerate(permutation):
            term = polynomial_multiply(term, matrix[row][column])
        answer = polynomial_add(answer, term)
    return dict(sorted(answer.items()))


def polynomial_text(polynomial: dict[int, int]) -> str:
    if not polynomial:
        return "0"
    terms = []
    for degree, coefficient in sorted(polynomial.items()):
        variable = "" if degree == 0 else ("t" if degree == 1 else f"t^{degree}")
        if not variable:
            term = str(abs(coefficient))
        elif abs(coefficient) == 1:
            term = variable
        else:
            term = f"{abs(coefficient)}*{variable}"
        if not terms:
            terms.append(term if coefficient > 0 else f"-{term}")
        else:
            terms.append((" + " if coefficient > 0 else " - ") + term)
    return "".join(terms)


def owner_homology_dimension_matrix(
    case: dict,
    oracle: dict,
    *,
    include_ext1: bool,
) -> list[list[dict[int, int]]]:
    """Dimension scalarization: contact/Hom in degree 0, positive Ext by degree.

    This is explicitly not claimed to be a scalar differential.  It records
    the dimensions of the only canonical endpoint spaces used by the prior
    support proposal.  With ``include_ext1``, it additionally records every
    positive simple-functor bar-homology line (Auslander simples have projective
    dimension at most two).  Direct contacts are adjoined as external
    one-dimensional lines.  For a nonprojective p, Ext^2(s_p,s_m) is
    one-dimensional exactly when m=tau(p).
    """

    answer = []
    for left in case["left"]:
        row = []
        for right in case["right"]:
            plus = case["plus_witnesses"][left]
            minus = case["minus_witnesses"][right]
            contact = int(right in plus or left in minus)
            hom_dimension = sum(
                len(hom_basis(oracle, minus_witness, plus_witness))
                for minus_witness in minus
                for plus_witness in plus
            )
            ext1_dimension = sum(
                arrow == (minus_witness, plus_witness)
                for minus_witness in minus
                for plus_witness in plus
                for arrow in oracle["ar_arrows"]
            )
            ext2_dimension = sum(
                case["tau"].get(plus_witness) == minus_witness
                for minus_witness in minus
                for plus_witness in plus
            )
            entry = {}
            if contact + hom_dimension:
                entry[0] = contact + hom_dimension
            if include_ext1 and ext1_dimension:
                entry[1] = ext1_dimension
            if ext2_dimension:
                entry[2] = ext2_dimension
            row.append(entry)
        answer.append(row)
    return answer


def clean_matrix(matrix: list[list[dict[int, int]]]) -> list[list[str]]:
    return [[polynomial_text(entry) for entry in row] for row in matrix]


def endpoint_bar_object_paths(
    oracle: dict,
    source: int,
    target: int,
) -> dict[int, list[tuple[int, ...]]]:
    """Enumerate object paths supporting the fixed split radical bar complex.

    The two controls are representation-directed and every indecomposable has
    endomorphism ring GF(2).  Hence radical factors are exactly nonzero Hom
    spaces between distinct objects.  We enumerate through ``n`` factors;
    acyclicity then makes this the complete endpoint path list.
    """

    object_count = len(oracle["dimensions"])
    if any(len(hom_basis(oracle, vertex, vertex)) != 1 for vertex in range(object_count)):
        raise AssertionError("the fixed endpoint audit expects brick indecomposables")
    if any(
        len(hom_basis(oracle, source_vertex, target_vertex)) > 1
        for source_vertex in range(object_count)
        for target_vertex in range(object_count)
        if source_vertex != target_vertex
    ):
        raise AssertionError("the fixed endpoint audit expects at most one-dimensional Hom lines")
    targets = {
        vertex: [
            other
            for other in range(object_count)
            if other != vertex and hom_basis(oracle, vertex, other)
        ]
        for vertex in range(object_count)
    }
    live_paths = [(source,)]
    answer: dict[int, list[tuple[int, ...]]] = {}
    for degree in range(1, object_count + 1):
        live_paths = [
            path + (other,)
            for path in live_paths
            for other in targets[path[-1]]
        ]
        answer[degree] = sorted(path for path in live_paths if path[-1] == target)
    return answer


def gf2_rank(matrix: list[list[int]]) -> int:
    if not matrix:
        return 0
    work = [row[:] for row in matrix]
    rank = 0
    for column in range(len(work[0])):
        pivot = next(
            (row for row in range(rank, len(work)) if work[row][column]),
            None,
        )
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                work[row] = [left ^ right for left, right in zip(work[row], work[rank])]
        rank += 1
    return rank


def gf2_matrix_multiply(left: list[list[int]], right: list[list[int]]):
    if not left or not right:
        return []
    return [
        [
            sum(left[i][k] * right[k][j] for k in range(len(right))) % 2
            for j in range(len(right[0]))
        ]
        for i in range(len(left))
    ]


def endpoint_bar_profile(oracle: dict, source: int, target: int) -> dict:
    """Return the full fixed endpoint bar dimensions and differential audit."""

    paths = endpoint_bar_object_paths(oracle, source, target)
    dimensions = {degree: len(basis) for degree, basis in paths.items() if basis}
    if not dimensions:
        return {
            "endpoint": [source, target],
            "chain_dimensions": {},
            "differentials": {},
            "homology_dimensions": {},
            "chain_condition": True,
        }
    max_degree = max(dimensions)
    matrices: dict[int, list[list[int]]] = {}
    summaries = {}
    ranks = {}
    for degree in range(1, max_degree + 1):
        rows = paths.get(degree - 1, [])
        columns = paths.get(degree, [])
        row_index = {path: index for index, path in enumerate(rows)}
        matrix = [[0 for _ in columns] for _ in rows]
        for column, path in enumerate(columns):
            for middle in range(1, len(path) - 1):
                first = unique_hom(oracle, path[middle - 1], path[middle])
                second = unique_hom(oracle, path[middle], path[middle + 1])
                if zero_matrix(compose(first, second)):
                    continue
                contracted = path[:middle] + path[middle + 1:]
                matrix[row_index[contracted]][column] ^= 1
        matrices[degree] = matrix
        ranks[degree] = gf2_rank(matrix)
        domain_ones_image = [sum(row) % 2 for row in matrix]
        codomain_ones_on_image = [
            sum(matrix[row][column] for row in range(len(matrix))) % 2
            for column in range(len(columns))
        ]
        summaries[str(degree)] = {
            "shape": [len(rows), len(columns)],
            "rank": ranks[degree],
            "all_ones_domain_is_cycle": not any(domain_ones_image),
            "all_ones_codomain_functional_kills_image": not any(
                codomain_ones_on_image
            ),
        }
    chain_condition = all(
        all(
            entry == 0
            for row in gf2_matrix_multiply(
                matrices[degree - 1], matrices[degree]
            )
            for entry in row
        )
        for degree in range(2, max_degree + 1)
    )
    homology = {
        str(degree): dimensions.get(degree, 0)
        - ranks.get(degree, 0)
        - ranks.get(degree + 1, 0)
        for degree in range(1, max_degree + 1)
        if dimensions.get(degree, 0)
    }
    return {
        "endpoint": [source, target],
        "chain_dimensions": {str(key): value for key, value in dimensions.items()},
        "differentials": summaries,
        "homology_dimensions": homology,
        "chain_condition": chain_condition,
        "matrices": {
            str(degree): matrix
            for degree, matrix in matrices.items()
            if matrix
        },
    }


def run_oracle(case: dict) -> dict:
    status, output = run_gap_program(
        oracle_program(FL1_CASES[case["oracle_case"]]), 300
    )
    if status != "ok":
        raise RuntimeError(f"QPA oracle failed for {case['oracle_case']}: {status}\n{output[-2000:]}")
    oracle = parse_oracle(output)
    if oracle["tau"] != case["tau"]:
        raise AssertionError((case["oracle_case"], oracle["tau"], case["tau"]))
    return oracle


def main() -> None:
    a4_case = CASES["equioriented_A4"]
    crossing_case = CASES["crossing"]
    a4 = run_oracle(a4_case)
    crossing = run_oracle(crossing_case)

    # A4: the unique two-arrow mesh is an actual zero composite.  The audited
    # AR formula tau(7)=8 identifies its normalized-bar H_2 class with the
    # one-dimensional Ext^2(s_7,s_8).
    a4_first = unique_hom(a4, 8, 9)
    a4_second = unique_hom(a4, 9, 7)
    a4_mesh_composite = compose(a4_first, a4_second)

    # Crossing: alpha beta is nonzero (and equals the alternative mesh arm),
    # beta gamma is zero.  Hence the actual normalized bar differential has
    # d_3(alpha|beta|gamma)=(beta alpha)|gamma with unit coefficient.
    alpha = unique_hom(crossing, 8, 11)
    beta = unique_hom(crossing, 11, 5)
    gamma = unique_hom(crossing, 5, 7)
    alpha_alt = unique_hom(crossing, 8, 12)
    beta_alt = unique_hom(crossing, 12, 5)
    prefix = compose(alpha, beta)
    prefix_alt = compose(alpha_alt, beta_alt)
    mesh_suffix = compose(beta, gamma)
    alternative_suffix = compose(beta_alt, gamma)
    long_composite = compose(prefix, gamma)

    # Complete crossing endpoint row.  In the ordered B_2 basis
    #
    #   A=[(beta alpha)|gamma], B=[alpha_alt|(gamma beta_alt)]
    #
    # and ordered B_3 basis
    #
    #   x=[alpha|beta|gamma], y=[alpha_alt|beta_alt|gamma],
    #
    # the characteristic-two bar differential is
    #
    #   d_3 x=A,  d_3 y=A+B.
    #
    # Thus its row-by-column matrix is [[1,1],[0,1]].
    crossing_endpoint_paths = endpoint_bar_object_paths(crossing, 8, 7)
    crossing_owner_9_other_paths = {
        source: endpoint_bar_object_paths(crossing, source, 7)
        for source in (3, 4)
    }
    crossing_owner_9_profiles = {
        source: endpoint_bar_profile(crossing, source, 7)
        for source in (8, 3, 4)
    }
    crossing_endpoint_d3 = [[1, 1], [0, 1]]
    crossing_endpoint_determinant = (
        crossing_endpoint_d3[0][0] * crossing_endpoint_d3[1][1]
        - crossing_endpoint_d3[0][1] * crossing_endpoint_d3[1][0]
    ) % 2

    a4_owner = owner_homology_dimension_matrix(
        a4_case, a4, include_ext1=False
    )
    crossing_owner = owner_homology_dimension_matrix(
        crossing_case, crossing, include_ext1=False
    )
    a4_full_bar_homology = owner_homology_dimension_matrix(
        a4_case, a4, include_ext1=True
    )
    crossing_full_bar_homology = owner_homology_dimension_matrix(
        crossing_case, crossing, include_ext1=True
    )
    a4_determinant = determinant(a4_owner)
    crossing_determinant = determinant(crossing_owner)
    a4_full_determinant = determinant(a4_full_bar_homology)
    crossing_full_determinant = determinant(crossing_full_bar_homology)

    checks = {
        "A4_mesh_composite_is_zero": zero_matrix(a4_mesh_composite),
        "A4_mesh_is_the_expected_Ext2_class": a4_case["tau"].get(7) == 8,
        "crossing_prefix_composite_is_nonzero": not zero_matrix(prefix),
        "crossing_two_mesh_arms_have_same_composite_over_GF2": prefix == prefix_alt,
        "crossing_mesh_suffix_is_zero": zero_matrix(mesh_suffix),
        "crossing_alternative_mesh_suffix_is_nonzero": not zero_matrix(alternative_suffix),
        "crossing_long_composite_is_zero": zero_matrix(long_composite),
        "crossing_bar_unit_pair": not zero_matrix(prefix) and zero_matrix(mesh_suffix),
        "crossing_endpoint_bar_paths_are_exactly_B2_and_B3": (
            crossing_endpoint_paths[2] == [(8, 5, 7), (8, 12, 7)]
            and crossing_endpoint_paths[3]
            == [(8, 11, 5, 7), (8, 12, 5, 7)]
            and all(
                not paths
                for degree, paths in crossing_endpoint_paths.items()
                if degree not in (2, 3)
            )
        ),
        "crossing_endpoint_bar_d3_matrix_is_unitriangular": (
            prefix == prefix_alt
            and zero_matrix(mesh_suffix)
            and not zero_matrix(alternative_suffix)
            and crossing_endpoint_d3 == [[1, 1], [0, 1]]
        ),
        "crossing_endpoint_bar_d3_determinant_and_based_torsion_are_one": (
            crossing_endpoint_determinant == 1
        ),
        "crossing_other_owner_9_endpoint_bar_rows_have_chain_data": all(
            any(paths for paths in endpoint_paths.values())
            for endpoint_paths in crossing_owner_9_other_paths.values()
        ),
        "crossing_all_owner_9_endpoint_bar_profiles_are_acyclic": all(
            profile["chain_condition"]
            and all(dimension == 0 for dimension in profile["homology_dimensions"].values())
            for profile in crossing_owner_9_profiles.values()
        ),
        "crossing_long_owner_9_rows_refute_naive_all_ones_chain_attachments": all(
            any(
                not differential["all_ones_domain_is_cycle"]
                or not differential["all_ones_codomain_functional_kills_image"]
                for differential in crossing_owner_9_profiles[source][
                    "differentials"
                ].values()
            )
            for source in (3, 4)
        ),
        "A4_canonical_homology_dimension_matrix_is_generically_full_rank": bool(a4_determinant),
        "crossing_canonical_homology_dimension_matrix_is_singular": not crossing_determinant,
        "crossing_owner_9_row_is_zero": all(not entry for entry in crossing_owner[2]),
        "A4_full_positive_bar_homology_adds_no_Ext1_terms": a4_full_bar_homology == a4_owner,
        "crossing_full_positive_bar_homology_owner_9_row_is_zero": all(
            not entry for entry in crossing_full_bar_homology[2]
        ),
        "crossing_full_positive_bar_homology_matrix_is_singular": not crossing_full_determinant,
    }
    if not all(checks.values()):
        raise AssertionError(checks)

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "name": "auslander_bar_owner_differential_probe",
        "date": now,
        "field": "GF(2), with the fixed hereditary/string modules and maps stable under extension to its algebraic closure",
        "command": COMMAND,
        "scope": "Only equioriented hereditary A4 masks 15/113 and crossing masks 599/6246.",
        "conventions": (
            "Right modules; QPA labels are zero-based. The normalized radical bar "
            "differential is d3(f|g|h)=(gf)|h-f|(hg). The displayed owner "
            "polynomial matrix is only the canonical dimension scalarization: "
            "external contact lines plus actual Hom in degree 0 and simple-functor "
            "Ext2 in degree 2. A separately labelled full matrix also includes "
            "Ext1. Neither is asserted to be a scalar differential."
        ),
        "A4": {
            "masks": a4_case["masks"],
            "mesh_path": [8, 9, 7],
            "mesh_composite_zero": zero_matrix(a4_mesh_composite),
            "Ext2_dimension": 1,
            "bar_status": "nonzero H2 class: Ext^2(s_7,s_8)=k",
            "owner_homology_dimension_matrix": clean_matrix(a4_owner),
            "owner_determinant": polynomial_text(a4_determinant),
            "owner_determinant_coefficients": a4_determinant,
            "full_positive_bar_homology_owner_matrix": clean_matrix(a4_full_bar_homology),
            "full_positive_bar_homology_owner_determinant": polynomial_text(a4_full_determinant),
        },
        "crossing": {
            "masks": crossing_case["masks"],
            "relay_path": [8, 11, 5, 7],
            "alternative_prefix_path": [8, 12, 5],
            "prefix_composite_nonzero": not zero_matrix(prefix),
            "two_prefix_paths_equal_over_GF2": prefix == prefix_alt,
            "mesh_suffix_composite_zero": zero_matrix(mesh_suffix),
            "long_composite_zero": zero_matrix(long_composite),
            "selected_bar_complex": "k[alpha|beta|gamma] --[1]--> k[(beta alpha)|gamma] --> 0",
            "bar_status": "unit contractible degree-3/degree-2 pair; no Ext or homology owner entry",
            "complete_owner_9_endpoint_bar_row": {
                "endpoint": [8, 7],
                "B2_ordered_basis": [
                    "A=[(beta alpha)|gamma] on 8->5->7",
                    "B=[alpha_alt|(gamma beta_alt)] on 8->12->7",
                ],
                "B3_ordered_basis": [
                    "x=[alpha|beta|gamma] on 8->11->5->7",
                    "y=[alpha_alt|beta_alt|gamma] on 8->12->5->7",
                ],
                "other_degrees": "zero",
                "d3_rows_B2_columns_B3_over_GF2": crossing_endpoint_d3,
                "d3_determinant": crossing_endpoint_determinant,
                "based_torsion_convention": (
                    "For the acyclic two-term based complex 0->B3->B2->0, "
                    "the two standard inversion conventions give det(d3) or "
                    "det(d3)^(-1); both equal 1 here."
                ),
                "unit_cancellation": "cancel x->A, leaving y->B, also with coefficient 1",
                "other_owner_9_minus_endpoints": {
                    str(source): {
                        str(degree): len(paths)
                        for degree, paths in endpoint_paths.items()
                        if paths
                    }
                    for source, endpoint_paths in crossing_owner_9_other_paths.items()
                },
                "owner_row_scope_warning": (
                    "This is the complete (8,7) endpoint complex, not the full "
                    "owner-9 chain aggregate: endpoints (3,7) and (4,7) have "
                    "nonzero acyclic bar-chain groups although their positive "
                    "homology vanishes. Their based differentials/torsions are "
                    "not computed here."
                ),
            },
            "complete_owner_9_endpoint_profiles": {
                str(source): profile
                for source, profile in crossing_owner_9_profiles.items()
            },
            "q1_determinant_status": (
                "Any chain-homotopy/stabilization-invariant zero-locus or "
                "Cauchy-Binet count deletes this unit pair. A full based "
                "bar-complex torsion mechanism is not refuted, but the pair "
                "can contribute only its unit normalization, not a new owner entry. "
                "Elimination may still change an owner-coupled complementary "
                "differential through its Schur complement."
            ),
            "owner_homology_dimension_matrix": clean_matrix(crossing_owner),
            "owner_determinant": polynomial_text(crossing_determinant),
            "owner_determinant_coefficients": crossing_determinant,
            "full_positive_bar_homology_owner_matrix": clean_matrix(crossing_full_bar_homology),
            "full_positive_bar_homology_owner_determinant": polynomial_text(crossing_full_determinant),
        },
        "checks": checks,
    }

    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    OUT_MD.write_text(
        "\n".join(
            [
                "# Actual Auslander bar owner differential probe",
                "",
                f"Date: `{now}`",
                "",
                f"Command: `{COMMAND}`",
                "",
                "Scope: only equioriented hereditary `A4` masks `15/113` and",
                "crossing masks `599/6246`, over `GF(2)` with scalar extension to",
                "its algebraic closure for the displayed fixed modules and maps.",
                "",
                "## A4",
                "",
                "The actual composite `8->9->7` is zero, while `tau(7)=8`.",
                "It therefore gives the genuine line `Ext^2(s_7,s_8)=k`, not a",
                "relation-support placeholder.  The canonical dimension matrix",
                "(contact/Hom in degree zero, simple-functor Ext2 in degree two) is",
                "",
                f"`{clean_matrix(a4_owner)}`",
                "",
                f"with determinant `{polynomial_text(a4_determinant)}`.",
                "",
                "## Crossing",
                "",
                "For `alpha:8->11`, `beta:11->5`, `gamma:5->7`, QPA composition",
                "gives `beta alpha != 0` and `gamma beta = 0`.  Hence the actual",
                "normalized radical bar differential contains",
                "",
                "`k[alpha|beta|gamma] --1--> k[(beta alpha)|gamma] -> 0`.",
                "",
                "This is a unit contractible pair.  The long relation occurrence",
                "does not survive as a bar-homology/Ext class.  Correspondingly the",
                "canonical dimension matrix is",
                "",
                f"`{clean_matrix(crossing_owner)}`",
                "",
                "whose owner-9 row is zero and whose determinant is zero.",
                "Adding the complete positive bar homology changes only the first",
                f"row, giving `{clean_matrix(crossing_full_bar_homology)}`; owner 9",
                "is still zero and the determinant is still zero.",
                "",
                "The complete selected endpoint row is stronger.  With ordered",
                "`B2` basis `A=[(beta alpha)|gamma]`,",
                "`B=[alpha_alt|(gamma beta_alt)]` and ordered `B3` basis",
                "`x=[alpha|beta|gamma]`, `y=[alpha_alt|beta_alt|gamma]`,",
                "all other degrees vanish and",
                "",
                f"`d3 (rows B2, columns B3) = {crossing_endpoint_d3}`.",
                "",
                "Its determinant is `1`.  Hence this full `(8,7)` endpoint complex",
                "is acyclic and has based torsion `1` under either standard",
                "torsion/inverse convention.  Equivalently, cancel `x->A`, then",
                "the reduced pair is `y->B`, again with coefficient `1`.",
                "",
                "This is the complete `(8,7)` endpoint complex, not the full",
                "owner-9 chain aggregate.  The other selected endpoints `(3,7)`",
                "and `(4,7)` have nonzero acyclic bar-chain groups even though",
                "their positive homology vanishes.  Their based differentials and",
                "torsions are not computed here; this is exactly where a genuinely",
                "chain-level owner restriction could retain information.",
                "",
                "The matrix is a canonical dimension scalarization, not an actual",
                "3x3 scalar differential: the bar differential preserves endpoint",
                "pairs and homological degree.  Turning a relation occurrence into",
                "one scalar owner entry requires additional noncanonical evaluation",
                "and, in crossing, fails chain-homotopy invariance.",
                "",
                "At `q=1` the same conclusion applies to any categorical",
                "determinant/Cauchy--Binet zero-locus count: unit-pair deletion",
                "must leave the zero locus unchanged.  A full based bar-complex",
                "torsion mechanism is not ruled out, but this pair then contributes",
                "only the invertible normalization `1`, not the missing owner entry.",
                "Eliminating it can still modify an owner-coupled complementary",
                "differential through the Schur complement; that route remains open.",
                "",
                "## Checks",
                "",
                f"All locked checks passed: `{checks}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    print(json.dumps(checks, indent=2))


if __name__ == "__main__":
    main()
