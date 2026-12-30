# Owner-coupled bar Schur-complement no-go

Date: `2026-07-15T13:39:31+09:00`

Command: `uv run python experiments/op-invariance/owner_coupled_bar_schur_no_go.py`

Scope: the smallest crossing `(8,7)` bordered block, complete A4/crossing
owner support matrices, and the mandatory equioriented-A3 control.

## Complete graded data and the smallest valid local border

For hereditary A4, contraction to bar homology leaves the complete graded
minimal owner model

```text
[['1 + t^2', '0', '0'], ['1', 't^2', '0'], ['0', '1', '1 + t^2']].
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
A=[[1, 1], [0, 1]],
B=[[1, 0, 0], [1, 0, 0]],
C=[[0, 0], [0, 0], [1, 1]],
H=[[1, 1, 0], [0, 1, 1], [0, 0, 0]].
```

Over `GF(2)`, the unit-incidence border gives

```text
H_eff=[[1, 1, 0], [0, 1, 1], [1, 0, 0]],       det T=1.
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

All locked checks passed: `{'source_bar_checks_pass': True, 'A4_complete_graded_minimal_model_matches_source': True, 'crossing_complete_graded_primary_model_matches_source': True, 'crossing_complete_owner_9_chain_profiles_are_acyclic': True, 'crossing_long_rows_make_all_ones_non_chain_maps': True, 'crossing_primary_owner_matrix_has_zero_last_row': True, 'unit_incidence_schur_repairs_crossing': True, 'unit_incidence_bordered_determinant_is_one': True, 'occurrence_border_repairs_crossing': True, 'transported_basis_change_preserves_repair': True, 'transported_basis_change_preserves_bordered_determinant': True, 'recomputed_unit_incidence_loses_repair_after_basis_change': True, 'recomputed_basis_bordered_determinant_becomes_zero': True, 'zero_border_unit_stabilization_preserves_repair': True, 'unit_incidence_stabilization_cancels_repair': True, 'x_rescaling_changes_raw_bordered_determinant': True, 'y_rescaling_changes_relative_and_raw_determinants_differently': True, 'no_nontrivial_monomial_internal_torsion_normalization': True, 'A4_support_q1_determinant_is_one': True, 'crossing_repaired_support_q1_determinant_is_one': True, 'A4_dimension_q1_determinant_is_four': True, 'crossing_dimension_q1_determinant_is_two': True, 'equioriented_A3_support_is_matchable_but_singular': True}`.
