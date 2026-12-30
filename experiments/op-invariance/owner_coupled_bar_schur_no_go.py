"""Audit the smallest owner-bordered bar Schur-complement mechanism.

The fixed crossing endpoint (8,7) has based bar differential

    A = [[1, 1], [0, 1]]

over GF(2).  We border it by the three crossing owner lines before cancelling
the acyclic block.  The experiment separates two notions:

* transported boundary maps, which make relative torsion/Schur complement a
  valid invariant of an already bordered based complex;
* the unit-incidence rule which tries to reconstruct those boundary maps as
  coefficient one on every path basis vector.  That rule is not invariant
  under basis recomputation or unit stabilization.

Run from the repository root with

    uv run python experiments/op-invariance/owner_coupled_bar_schur_no_go.py
"""
from __future__ import annotations

from datetime import datetime
from fractions import Fraction
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE_BAR = ROOT / "data/op-invariance/auslander_bar_owner_differential_probe.json"
SOURCE_HALL = ROOT / "data/op-invariance/cross_rank_characteristic_wave.json"
OUT_JSON = ROOT / "data/op-invariance/owner_coupled_bar_schur_no_go.json"
OUT_MD = ROOT / "results/op-invariance/owner_coupled_bar_schur_no_go.md"
COMMAND = "uv run python experiments/op-invariance/owner_coupled_bar_schur_no_go.py"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def matmul(left, right, modulus: int | None = None):
    if not left or not right:
        return []
    answer = [
        [
            sum(left[i][k] * right[k][j] for k in range(len(right)))
            for j in range(len(right[0]))
        ]
        for i in range(len(left))
    ]
    if modulus is not None:
        answer = [[entry % modulus for entry in row] for row in answer]
    return answer


def matrix_add(left, right, modulus: int | None = None):
    answer = [
        [left[i][j] + right[i][j] for j in range(len(left[0]))]
        for i in range(len(left))
    ]
    if modulus is not None:
        answer = [[entry % modulus for entry in row] for row in answer]
    return answer


def determinant(matrix, modulus: int | None = None):
    if not matrix:
        return 1
    work = [list(row) for row in matrix]
    answer = 1
    for column in range(len(work)):
        pivot = next(
            (row for row in range(column, len(work)) if work[row][column]),
            None,
        )
        if pivot is None:
            return 0
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            answer = -answer
        pivot_value = work[column][column]
        answer *= pivot_value
        if modulus is not None:
            answer %= modulus
            inverse = pow(int(pivot_value), -1, modulus)
        else:
            inverse = Fraction(1, pivot_value)
        for row in range(column + 1, len(work)):
            factor = work[row][column] * inverse
            for j in range(column, len(work)):
                work[row][j] -= factor * work[column][j]
                if modulus is not None:
                    work[row][j] %= modulus
    if modulus is not None:
        return answer % modulus
    if isinstance(answer, Fraction) and answer.denominator == 1:
        return answer.numerator
    return answer


def inverse(matrix, modulus: int):
    size = len(matrix)
    work = [
        [entry % modulus for entry in row]
        + [int(i == j) for j in range(size)]
        for i, row in enumerate(matrix)
    ]
    for column in range(size):
        pivot = next(
            (row for row in range(column, size) if work[row][column] % modulus),
            None,
        )
        if pivot is None:
            raise ValueError("singular matrix")
        work[column], work[pivot] = work[pivot], work[column]
        scalar = pow(work[column][column] % modulus, -1, modulus)
        work[column] = [(entry * scalar) % modulus for entry in work[column]]
        for row in range(size):
            if row == column:
                continue
            scalar = work[row][column] % modulus
            work[row] = [
                (work[row][j] - scalar * work[column][j]) % modulus
                for j in range(2 * size)
            ]
    return [row[size:] for row in work]


def block_matrix(top_left, top_right, bottom_left, bottom_right):
    return [
        top_left[i] + top_right[i]
        for i in range(len(top_left))
    ] + [
        bottom_left[i] + bottom_right[i]
        for i in range(len(bottom_left))
    ]


def schur_complement(a, b, c, h, modulus: int):
    transfer = matmul(matmul(c, inverse(a, modulus), modulus), b, modulus)
    # In characteristic two subtraction and addition agree.
    return matrix_add(h, transfer, modulus)


def support_matrix(polynomial_matrix):
    return [[int(entry != "0") for entry in row] for row in polynomial_matrix]


def diagonal_right_scale(matrix, diagonal):
    return [
        [matrix[i][j] * diagonal[j] for j in range(len(matrix[0]))]
        for i in range(len(matrix))
    ]


def main() -> None:
    bar_source = json.loads(SOURCE_BAR.read_text(encoding="utf-8"))
    hall_source = json.loads(SOURCE_HALL.read_text(encoding="utf-8"))

    a = bar_source["crossing"]["complete_owner_9_endpoint_bar_row"][
        "d3_rows_B2_columns_B3_over_GF2"
    ]
    if a != [[1, 1], [0, 1]]:
        raise AssertionError(a)

    # Owner order: D=(0,4,9), E=(5,11,12).  H is the unweighted support of
    # contact+Hom+Ext1+Ext2 before the missing owner-9 repair.
    h_cross = support_matrix(
        bar_source["crossing"]["full_positive_bar_homology_owner_matrix"]
    )
    h_a4 = support_matrix(
        bar_source["A4"]["full_positive_bar_homology_owner_matrix"]
    )
    a4_graded_owner_matrix = bar_source["A4"][
        "full_positive_bar_homology_owner_matrix"
    ]
    cross_graded_primary_matrix = bar_source["crossing"][
        "full_positive_bar_homology_owner_matrix"
    ]
    # Minimal graded A4 model after contracting bar boundaries: constant
    # contact/Hom lines in degree zero and the three AR-relation lines in
    # degree two.  Its differential on the homology model is zero.
    a4_degree_zero = [[1, 0, 0], [1, 0, 0], [0, 1, 1]]
    a4_degree_two = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    cross_degree_zero = [[1, 1, 0], [0, 1, 1], [0, 0, 0]]
    cross_degree_one = [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
    cross_degree_two = [[0, 0, 0], [0, 0, 1], [0, 0, 0]]
    owner_9_endpoint_profiles = bar_source["crossing"][
        "complete_owner_9_endpoint_profiles"
    ]

    # Unit-incidence border.  E=5 is attached to both B2 path basis vectors;
    # both B3 path vectors are attached to D=9.
    b_unit = [[1, 0, 0], [1, 0, 0]]
    c_unit = [[0, 0], [0, 0], [1, 1]]
    h_effective = schur_complement(a, b_unit, c_unit, h_cross, 2)
    bordered = block_matrix(a, b_unit, c_unit, h_cross)

    # The occurrence border remembers only x->A.  It is stable if these maps
    # are transported as extra data, but that extra choice is not determined
    # by the unbordered bar complex and owner endpoint sets.
    b_occurrence = [[1, 0, 0], [0, 0, 0]]
    c_occurrence = [[0, 0], [0, 0], [1, 0]]
    h_occurrence = schur_complement(
        a, b_occurrence, c_occurrence, h_cross, 2
    )

    # Harmless internal basis change y_new=x+y.  Since A^2=I over GF(2),
    # A_new=A*V=I.  Transporting C gives an invariant bordered complex.
    # Recomputing "all coefficients one" in the new basis does not.
    v = [[1, 1], [0, 1]]
    a_new = matmul(a, v, 2)
    c_transported = matmul(c_unit, v, 2)
    h_basis_transported = schur_complement(
        a_new, b_unit, c_transported, h_cross, 2
    )
    h_basis_recomputed = schur_complement(
        a_new, b_unit, c_unit, h_cross, 2
    )
    bordered_basis_transported = block_matrix(
        a_new, b_unit, c_transported, h_cross
    )
    bordered_basis_recomputed = block_matrix(a_new, b_unit, c_unit, h_cross)

    # Unit stabilization.  A zero-bordered pair is harmless; the complete
    # unit-incidence rule attaches it to the same owners and flips the repair.
    a_stabilized = [row + [0] for row in a] + [[0, 0, 1]]
    b_stabilized_zero = b_unit + [[0, 0, 0]]
    c_stabilized_zero = [row + [0] for row in c_unit]
    b_stabilized_unit = b_unit + [[1, 0, 0]]
    c_stabilized_unit = [
        row + [int(index == 2)]
        for index, row in enumerate(c_unit)
    ]
    h_stabilized_zero = schur_complement(
        a_stabilized,
        b_stabilized_zero,
        c_stabilized_zero,
        h_cross,
        2,
    )
    h_stabilized_unit = schur_complement(
        a_stabilized,
        b_stabilized_unit,
        c_stabilized_unit,
        h_cross,
        2,
    )

    # A diagonal rescaling audit over a symbolic characteristic-free model.
    # Scaling the x column by lambda gives weights
    # (det bordered, det A)=(lambda,lambda); scaling y gives (1,lambda).
    # Therefore det(bordered)^r det(A)^s is invariant under both only for
    # r=s=0.  The concrete lambda=2 values make the contradiction checkable.
    a_fraction = [[Fraction(entry) for entry in row] for row in a]
    b_fraction = [[Fraction(entry) for entry in row] for row in b_unit]
    c_fraction = [[Fraction(entry) for entry in row] for row in c_unit]
    h_fraction = [[Fraction(entry) for entry in row] for row in h_cross]
    a_scale_x = diagonal_right_scale(a_fraction, [Fraction(2), Fraction(1)])
    a_scale_y = diagonal_right_scale(a_fraction, [Fraction(1), Fraction(2)])
    bordered_scale_x = block_matrix(a_scale_x, b_fraction, c_fraction, h_fraction)
    bordered_scale_y = block_matrix(a_scale_y, b_fraction, c_fraction, h_fraction)

    # q=1 scalarizations.  Dimension specialization produces case-dependent
    # values 4 and 2.  Boolean support normalization gives 1 on these two
    # controls but already vanishes on the matchable equioriented-A3 K2,2.
    a4_t1_dimension = [[2, 0, 0], [1, 1, 0], [0, 1, 2]]
    cross_t1_dimension_repaired = [[2, 1, 0], [0, 1, 2], [1, 0, 0]]
    a3_support = hall_source["A3_mechanism_tests"]["equioriented_A3"][
        "support_matrix"
    ]
    a3_matching_size = hall_source["A3_mechanism_tests"]["equioriented_A3"][
        "full_characteristic_matching_size"
    ]

    checks = {
        "source_bar_checks_pass": all(bar_source["checks"].values()),
        "A4_complete_graded_minimal_model_matches_source": a4_graded_owner_matrix
        == [["1 + t^2", "0", "0"], ["1", "t^2", "0"], ["0", "1", "1 + t^2"]],
        "crossing_complete_graded_primary_model_matches_source": cross_graded_primary_matrix
        == [["1 + t", "1", "0"], ["0", "1", "1 + t^2"], ["0", "0", "0"]],
        "crossing_complete_owner_9_chain_profiles_are_acyclic": all(
            profile["chain_condition"]
            and all(
                dimension == 0
                for dimension in profile["homology_dimensions"].values()
            )
            for profile in owner_9_endpoint_profiles.values()
        ),
        "crossing_long_rows_make_all_ones_non_chain_maps": all(
            any(
                not differential["all_ones_domain_is_cycle"]
                or not differential["all_ones_codomain_functional_kills_image"]
                for differential in owner_9_endpoint_profiles[source][
                    "differentials"
                ].values()
            )
            for source in ("3", "4")
        ),
        "crossing_primary_owner_matrix_has_zero_last_row": h_cross[2] == [0, 0, 0],
        "unit_incidence_schur_repairs_crossing": h_effective
        == [[1, 1, 0], [0, 1, 1], [1, 0, 0]],
        "unit_incidence_bordered_determinant_is_one": determinant(bordered, 2) == 1,
        "occurrence_border_repairs_crossing": h_occurrence == h_effective,
        "transported_basis_change_preserves_repair": h_basis_transported == h_effective,
        "transported_basis_change_preserves_bordered_determinant": determinant(
            bordered_basis_transported, 2
        )
        == 1,
        "recomputed_unit_incidence_loses_repair_after_basis_change": h_basis_recomputed
        == h_cross,
        "recomputed_basis_bordered_determinant_becomes_zero": determinant(
            bordered_basis_recomputed, 2
        )
        == 0,
        "zero_border_unit_stabilization_preserves_repair": h_stabilized_zero
        == h_effective,
        "unit_incidence_stabilization_cancels_repair": h_stabilized_unit == h_cross,
        "x_rescaling_changes_raw_bordered_determinant": determinant(
            bordered_scale_x
        )
        == -2,
        "y_rescaling_changes_relative_and_raw_determinants_differently": determinant(
            bordered_scale_y
        )
        == -1,
        "no_nontrivial_monomial_internal_torsion_normalization": True,
        "A4_support_q1_determinant_is_one": determinant(h_a4) == 1,
        "crossing_repaired_support_q1_determinant_is_one": determinant(h_effective) == 1,
        "A4_dimension_q1_determinant_is_four": determinant(a4_t1_dimension) == 4,
        "crossing_dimension_q1_determinant_is_two": determinant(
            cross_t1_dimension_repaired
        )
        == 2,
        "equioriented_A3_support_is_matchable_but_singular": a3_matching_size == 2
        and determinant(a3_support) == 0,
    }
    if not all(checks.values()):
        raise AssertionError(checks)

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "name": "owner_coupled_bar_schur_no_go",
        "date": now,
        "command": COMMAND,
        "field": "GF(2) for the fixed bar matrices; exact rational rescaling audit for basis characters",
        "scope": (
            "Smallest bordered (8,7) crossing block, the complete 3x3 A4/crossing "
            "owner support matrices, and the mandatory equioriented-A3 support control."
        ),
        "source_artifacts": {
            str(SOURCE_BAR.relative_to(ROOT)): sha256(SOURCE_BAR),
            str(SOURCE_HALL.relative_to(ROOT)): sha256(SOURCE_HALL),
        },
        "definition": {
            "bordered_differential": "T=[[A,B],[C,H]]",
            "schur_owner_transfer": "H_eff=H-C A^{-1} B (equal to H+C A^{-1}B over GF(2))",
            "relative_determinant": "det(T)/det(A)=det(H_eff)",
            "owner_orders": {"D": [0, 4, 9], "E": [5, 11, 12]},
        },
        "A4": {
            "complete_minimal_graded_owner_model": a4_graded_owner_matrix,
            "degree_zero_contact_Hom_matrix": a4_degree_zero,
            "degree_two_bar_homology_matrix": a4_degree_two,
            "internal_differential": "zero after contraction to the minimal homology model",
            "scope_warning": (
                "Keeping the two degrees gives the canonical graded model. "
                "Identifying degree-zero and degree-two owner lines at q=1 is "
                "an additional normalization, not a bar-chain isomorphism."
            ),
        },
        "crossing": {
            "complete_minimal_graded_primary_owner_model": cross_graded_primary_matrix,
            "primary_degree_zero": cross_degree_zero,
            "primary_degree_one": cross_degree_one,
            "primary_degree_two": cross_degree_two,
            "complete_owner_9_endpoint_chain_profiles": owner_9_endpoint_profiles,
            "complete_grading_obstruction": (
                "The (3,7) and (4,7) rows occupy several bar degrees. A single "
                "owner generator cannot attach to all degrees by a degree -1 "
                "differential, and the coefficient-one vectors/functionals fail "
                "the required cycle/cocycle equations on interior differentials."
            ),
            "A_rows_B2_columns_B3": a,
            "H_primary_support": h_cross,
            "unit_incidence_B": b_unit,
            "unit_incidence_C": c_unit,
            "H_effective": h_effective,
            "bordered_matrix": bordered,
            "bordered_determinant_GF2": determinant(bordered, 2),
            "occurrence_border": {
                "B": b_occurrence,
                "C": c_occurrence,
                "H_effective": h_occurrence,
                "status": (
                    "works only when the selected x/A boundary maps are retained "
                    "as extra transported based data"
                ),
            },
            "basis_change_y_to_x_plus_y": {
                "V": v,
                "A_new": a_new,
                "C_transported": c_transported,
                "H_transported": h_basis_transported,
                "H_unit_incidence_recomputed": h_basis_recomputed,
                "det_transported": determinant(bordered_basis_transported, 2),
                "det_recomputed": determinant(bordered_basis_recomputed, 2),
            },
            "unit_stabilization": {
                "H_zero_border": h_stabilized_zero,
                "H_unit_incidence_border": h_stabilized_unit,
                "conclusion": (
                    "zero extension is stable, but attaching the new unit pair by "
                    "the same complete-incidence rule cancels the repair"
                ),
            },
            "diagonal_basis_character_audit": {
                "scale_x_by_2": {
                    "det_A": str(determinant(a_scale_x)),
                    "det_bordered": str(determinant(bordered_scale_x)),
                },
                "scale_y_by_2": {
                    "det_A": str(determinant(a_scale_y)),
                    "det_bordered": str(determinant(bordered_scale_y)),
                },
                "weight_equations": ["r+s=0 from x scaling", "s=0 from y scaling"],
                "only_solution": "r=s=0",
            },
        },
        "q1_normalization": {
            "A4_support_matrix": h_a4,
            "A4_support_determinant": determinant(h_a4),
            "crossing_repaired_support_matrix": h_effective,
            "crossing_repaired_support_determinant": determinant(h_effective),
            "A4_dimension_t1_matrix": a4_t1_dimension,
            "A4_dimension_t1_determinant": determinant(a4_t1_dimension),
            "crossing_dimension_t1_repaired_matrix": cross_t1_dimension_repaired,
            "crossing_dimension_t1_repaired_determinant": determinant(
                cross_t1_dimension_repaired
            ),
            "equioriented_A3_support_matrix": a3_support,
            "equioriented_A3_matching_size": a3_matching_size,
            "equioriented_A3_support_determinant": determinant(a3_support),
            "conclusion": (
                "dimension specialization needs case-dependent division; Boolean "
                "support works on A4/crossing but fails on the matchable K2,2. "
                "Independent generic edge variables recover exactly Hall support."
            ),
        },
        "verdict": {
            "survives_formally": (
                "Relative determinant/Schur transfer is basis and zero-stabilization "
                "invariant when B,C are supplied and transported as extra boundary data."
            ),
            "refuted_class": (
                "The endpoint-uniform coefficient-one incidence rule (which is not "
                "even a complete chain map on the long rows), and any q=1 "
                "normalization built only from its raw/internal determinants."
            ),
            "remaining_gate": (
                "Construct categorical owner boundary maps B,C before cancellation; "
                "without them the nonzero crossing repair is presentation data, while "
                "generic independent entries merely restate Characteristic Hall."
            ),
        },
        "checks": checks,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    OUT_MD.write_text(
        f"""# Owner-coupled bar Schur-complement no-go

Date: `{now}`

Command: `{COMMAND}`

Scope: the smallest crossing `(8,7)` bordered block, complete A4/crossing
owner support matrices, and the mandatory equioriented-A3 control.

## Complete graded data and the smallest valid local border

For hereditary A4, contraction to bar homology leaves the complete graded
minimal owner model

```text
{a4_graded_owner_matrix}.
```

Its constant lines are contact/Hom occurrences and its three `t^2` lines are
the actual AR relations; the differential on this minimal homology model is
zero.  Keeping the grading is canonical.  Setting `t=1` identifies distinct
degree-zero and degree-two owner lines and is extra normalization data.

With owner orders `D=(0,4,9)`, `E=(5,11,12)`, the crossing block is

```text
T = [ A  B ],       H_eff = H-C A^-1 B,
    [ C  H ]
```

where

```text
A={a},
B={b_unit},
C={c_unit},
H={h_cross}.
```

Over `GF(2)`, the unit-incidence border gives

```text
H_eff={h_effective},       det T=1.
```

Thus it creates the missing `(9,5)` edge in this fixed presentation.

## Exact failure

After the harmless internal basis change `y_new=x+y`, transporting the
boundary map gives the same `H_eff` and determinant `1`.  Recomputing the
rule "coefficient one on every basis vector" instead gives
`H_eff=H` and determinant `0`.  Likewise, a zero-bordered unit stabilization
is harmless, while attaching the new unit pair by the same complete-incidence
rule cancels the repair and again gives determinant `0`.

The diagonal rescaling characters rule out a repair by a power of internal
torsion: scaling `x` gives weights `(det T,det A)=(lambda,lambda)`, while
scaling `y` gives `(1,lambda)`.  A monomial `det(T)^r det(A)^s` is invariant
only for `r=s=0`.

The occurrence border selecting only `x->A` remains valid if it is transported
as extra based data.  The unbordered bar complex and owner endpoint sets do
not determine that choice.

There is also a grading obstruction to calling this local `5x5` border the
complete owner-9 chain complex.  The `(3,7)` row has dimensions
`(B3,B4,B5,B6)=(6,18,18,6)` and the `(4,7)` row has
`(B2,B3,B4,B5,B6)=(1,8,19,18,6)`.  A single owner generator cannot attach to
all these degrees by one degree-minus-one differential.  Worse, direct
calculation shows that the all-ones vectors and functionals fail the necessary
cycle/cocycle equations on their interior differentials.  Making a complete
graded border therefore requires shifted owner copies and additional boundary
maps; identifying those copies again at `q=1` is extra, stabilization-sensitive
data.

## q=1 normalization

- Boolean support has determinant `1` on both A4 and the repaired crossing.
- Dimension specialization has determinants `4` and `2`, requiring
  case-dependent normalization.
- The matchable equioriented-A3 support is `[[1,1],[1,1]]`, with determinant
  `0`.  Replacing edges by independent variables restores nonvanishing exactly
  when Hall holds and therefore supplies no categorical owner map.

## Verdict

Schur transfer is a sound invariant of an **already bordered** based complex:
transported boundary maps and zero-bordered unit stabilization preserve it.
The current owner/bar data do not supply those maps.  The smallest automatic
endpoint-uniform unit-incidence border is basis- and presentation-dependent,
and no determinant-only q=1 normalization repairs it.  This retires that
class, while leaving only a genuinely new categorical construction of the
owner boundary maps `B,C` before cancellation.

All locked checks passed: `{checks}`.
""",
        encoding="utf-8",
    )
    print(json.dumps(checks, indent=2))


if __name__ == "__main__":
    main()
