Date: 2026-07-20T13:28:07+09:00
Agent: codex
Type: audit
Strand: representation-directed OP proof simplification
Campaign: proof-followability simplification campaign

# Audit of the streamlined claim-124 proof

## Scope and verdict

This audit checks the claims/notes-level proof in Sections A--B of
`2026-07-20-125546-streamlined-proof-incremental-toolkit-and-residual-program.md`.
At the owner's instruction it does not inspect or use the rewritten TeX or
PDF.  The audit follows the load-bearing dependencies through claims 121--123
and 126--127, the corrections to the ladder, event-output, and right-support
conventions, and the cited Coxeter and Iyama inputs.

**Verdict:** the streamlined proof of claim 124 is correct.  No new
mathematical correction is required, and claim 124 remains `proved/agent`.
The proof is a dependency-aware compression, not a self-contained replacement
for its imports: its only hard occurrence-sensitive input is still claim
123's first-cancellation identity, and its categorical converse is still the
restricted-Yoneda theorem in claim 126.  The simplification is nevertheless
real: row transport removes the positive-direction coefficient apparatus, and
the contradiction form of first cancellation removes the former separate
event-row sign argument.

## 1. Exact dependency structure

For a deleted position set `D`, let `M_D` have identity columns off `D` and
AR-mesh columns on `D`.  The streamlined proof establishes

```text
D sorted  <=>  M_D^(-1) >= 0  <=>  add X_(D^c) quotient-closed.
```

The direct load-bearing pieces are:

1. claim 129's row-transport identity and sorted positive direction;
2. claim 126's restricted-Yoneda converse and trace exact sequence;
3. claim 123's Strong Exchange criteria and corrected first-cancellation
   identity;
4. claim 127's reduced principal-factor positivity (with claim 122 giving an
   independent ungraded positivity route);
5. the standard Armstrong sorting and Bruhat subword results, followed by
   duality and word reversal.

Claim 128's trace and per-position lemmas are correct auxiliary results but
are not used in Sections B3--B4.  Claim 130 is a residual research program and
is not a dependency of claim 124.

## 2. Row transport and the positive direction

Write `M_D=I-A`, where `A e_x=e_x-Ke_x` on selected columns and is zero on
unselected columns.  Hom compatibility makes `A` strictly upper triangular,
so

```text
M_D^(-1)=I+A+A^2+... .
```

An entry is therefore a sum over increasing paths whose vertices after the
start are selected.  For an omitted start `a`, every such path lies in
`C_a={a} union D_(>a)` and never uses column `a`; it is consequently the same
path sum as the `a`-row of `K_(C_a,C_a)^(-1)`.  For a selected start `r`, the
paths lie in the trailing selected set `D_(>=r)`, giving the corresponding
row of its principal inverse.  An unselected column of `M_D` is an identity
column, hence so is that column of `M_D^(-1)`.  This proves all three parts of
Lemma RT with the stated matrix orientation.

If `D` is Armstrong-sorted, `D`, every selected suffix, and every `C_a` are
reduced.  Claim 127 realizes the relevant inverses as factor-Hom matrices, so
they are nonnegative; Lemma RT covers every entry of `M_D^(-1)`.  This proves
the sorted positive direction.  There is also a backup independent of the
actual-factor realization: claim 122's interval-alternating theorem directly
gives the same ungraded principal-inverse nonnegativity.  Thus the theorem
does not depend on an unnoticed uniqueness of the claim-127 realization.

The claim-127 interface was checked separately.  Iyama's factor theorem makes
the additive quotient a finite `tau`-category.  Its mesh is the principal
mesh except when both translation endpoints survive and every old middle is
killed.  In that exceptional case the two equal orbit letters have only
commuting selected letters between them, so the selected word is nonreduced.
Reducedness excludes the exception.  Split-word inversion-root heights give
a positive right additive function; Iyama's strictness theorem then makes the
factor mesh resolutions exact and gives `H(C_D)K_DD=I`.  All hypotheses used
here (finite Hom spaces, projective-category realization, and the right
boundary convention) match the cited sources.

## 3. The categorical equivalence

The implication `M_D^(-1)>=0 => quotient-closed` is genuinely claim 126, not
formal matrix algebra.  Restriction to the kept subcategory kills the deleted
simple functors, so mixed-basis effectivity gives nonnegative restricted
Euler classes.  Claim 118's induction makes every restricted representable
projective and representable.  The key induction step is sound: quotienting a
minimal right approximation by a kernel summand with a detected map forces a
nonzero `Ext^1`; AR duality then produces the forbidden directed cycle

```text
X -> Z -> tau X -> (an AR-middle summand) -> X.
```

The representing objects assemble by Yoneda into a right adjoint `r_E` with
counit `r_E(Y)->Y`.  Evaluation at the original projectives gives
`dim r_E(Y)<=dim Y`.  If an omitted indecomposable were a quotient of a kept
object, the quotient map would factor through the counit, making it epic;
the two dimension inequalities would make it an isomorphism, a contradiction.
This handles quotients of finite direct sums, not merely one-object quotients.

Conversely, if the kept category is quotient-closed, the trace `t_E(Y)` is
kept and

```text
0 -> Hom(-,t_E(Y)) -> Hom(-,Y) -> F_Y -> 0
```

is exact.  The quotient functor vanishes on kept indecomposables, so all its
composition factors are deleted simples.  This is exactly an effective mixed
expansion, proving `M_D^(-1)>=0`.  Evaluation at an indecomposable verifies
that a kept simple cannot occur, so no hidden finite-length assumption is
being used beyond representation-finiteness of the Auslander functor
category.

## 4. The negative direction

This is the only occurrence-sensitive part.  If `D` is nonreduced, Strong
Exchange supplies a selected start whose honest root walk first cancels at a
later selected position `x`.  If `D` is reduced but not sorted, Armstrong's
recognition criterion supplies an omitted start with the same property.

The audited version of claim 123 compares the honest Coxeter walk with the
pruned mixed-basis recurrence.  The product-difference telescope includes the
previously omitted output mask `-d_x`.  At first cancellation the honest root
immediately before `x` is the simple root of `x`; the one-side ladder theorem
therefore forces every missing-neighbor mask through `x`, including `d_x`, to
vanish.  The surviving identity is

```text
(M_D^(-1))_(start,x)
  = -1 - sum_e c_e (M_D^(-1))_(e,x),       c_e>0,
```

where `e` ranges over omitted reset events.  Under the assumption
`M_D^(-1)>=0`, the left side is nonnegative while the right side is at most
`-1`.  This contradiction treats both failure cases and needs no separate
event-row nonnegativity theorem.  The 2026-07-17 output-index correction and
the antiparallel-ladder correction are both incorporated.  No global
repetition-quiver embedding is used.

## 5. Assembly, handedness, and noncircularity

Taking `D=[N]`, the kept category is zero and hence quotient-closed.  The
closure-to-positivity and positivity-to-sorted implications show that the full
orbit word is sorted and therefore reduced.  This is noncircular: the
claim-127 positive direction is not used in that implication chain.

For the resulting reduced word `R`, the Bruhat Subword Property identifies
the elements represented by reduced subwords with `[e,w_A]`, and Armstrong
sorting selects one left-sorted support of size `ell(u)` for each element.
Complements therefore contribute degree `N-ell(u)`.

Vector-space duality sends `A` to `A^op`, reverses the Hom order and word, and
exchanges quotients with submodules.  The correct right support is

```text
right_R(u)=reverse(left_(R^rev)(u^(-1))),
```

that is, the colexicographically maximal support, not the ordinary
lexicographically maximal support.  Bruhat inversion gives the same interval
sum.  Incomparable vertices have nonadjacent orbit labels by claim 121, so a
change of Hom-compatible linear extension only swaps commuting generators.
Disconnected algebras reduce componentwise and the polynomials multiply.

## 6. Computation and evidence hygiene

The retained convention battery was rerun from the repository root with

```bash
bash tools/uv-run python experiments/op-invariance/incremental_architecture_battery.py
```

It completed successfully on 2026-07-20: all thirteen GF(2) controls passed,
including the fifteen-object `D5binom` control with 840 sorted states, and all
three GF(3) increment spot checks passed (488 nonprojective increments in
total).  The run rewrote the machine-readable file deterministically and left
no Git diff.  This is convention evidence only, not evidence of generality.

The retained script/data certify the checks they actually implement (T0,
T1, T2, T4, T5, T7--T9, and TW).  They do **not** implement or preserve the
fine probes for `(N1-res)`, `(SUP-E)`, `(COR)`, strict imbalance, `(EX-A')`,
or `(EX-B')`; those programs and counts remain only in the disposable campaign
scratch directory.  Accordingly those named finite counts are `unverified`
as durable computational evidence.  The residual statements themselves are
still true as `proved/agent` consequences of claim 123; their transport-free
proof status remains open.  This evidence correction has no effect on claim
124.

## 7. Followability assessment

The new proof is materially easier to navigate than the preceding operator
architecture: the positive direction is a transparent triangular path
identity, and the negative direction uses one displayed contradiction.  It is
not a short self-contained proof.  A reader must still accept or separately
read the substantial categorical lifting theorem, the reduced factor theorem,
the intrinsic ladder theorem, and especially the first-cancellation
transport.  Thus “streamlined complete proof” is accurate when “complete”
allows cited proved lemmas; it should not be advertised as eliminating the
hard occurrence calculation or as transport-free.

## Canonical implications

- Retain claim 124 at `proved/agent` and add this audit as evidence; no owner
  check or universal-scope extension is inferred.
- Remove claim 128 from claim 124's load-bearing dependency list.  Claim 128
  remains a valid auxiliary toolkit claim.
- Narrow claim 130's computational label: the named residual counts are
  scratch-only and therefore `unverified` as durable computation.  The
  overall retained battery remains verified in its implemented scope.
- Correct the battery summary's claim-number typo: the mesh-layer trace
  criterion belongs to claim 128, not claim 129.
