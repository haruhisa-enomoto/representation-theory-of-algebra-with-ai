Date: 2026-07-14T20:22:22+09:00
Agent: codex
Type: synthesis

# One-step projective factor induction needs an old-wall boundary state

## Question and distinction

Let `C=mod A`, let `P` be an indecomposable projective, and form the ideal
factor tau-category

```text
T=C/[add P].
```

There are two different factor constructions in the current OP package.
For a deleted set `D` with kept complement `K`, Theorem L studies `C/[add K]`:
its surviving vertices are `D`, and coverage from the original deleted
projective wall detects whether `K` is quotient-closed.  The proposed
one-step induction instead forms `C/[add P]`, whose surviving vertices are
all indecomposables except `P`.  These operations should not be identified.

The natural naive hope is that good deleted sets `D` of `C` containing `P`
correspond by

```text
D |-> D-{P}
```

to subsets accepted by the same projective-wall ladder oracle in `T`.  This
fails already for hereditary `A3`.

## Hereditary-A3 obstruction

Take the split hereditary algebra of the inward fork `1->2<-3`.  In the
committed QPA ordering of
`data/op-invariance/ladder_law_full_verification_v1.json`, the projectives are
`0,1,2`, and the AR mesh ending at vertex `4` is

```text
tau(4)=1  ->  2 + 0  ->  4.
```

Put `P=2` and `D={2,4}`.  Since there is an irreducible arrow `2->4`, the
corank-two theorem says that `ind A-D` is quotient-closed.  Thus `D` is a
good deleted set containing `P`.

In `T=C/[add 2]`, Iyama's factor-tau theorem restricts the middle and keeps
the translation because the restricted middle is nonzero:

```text
tau_T(4)=1  ->  0  ->  4.
```

Hence `4` remains nonprojective in `T`.  The singleton `D-{P}={4}` contains
no projective wall vertex, so it is rejected by the same one-point ladder
coverage test.  Therefore the proposed deletion-set bijection fails even in
split hereditary type `A3`.

Conceptually, the original ladder was allowed to terminate at `P`; killing
`P` erases exactly that acceptance certificate while leaving the other mesh
summand and the translate visible.

## What does descend categorically

Iyama's general rejective-subcategory Proposition 2.1(2) gives a different,
one-way statement.  If `B` is a right rejective subcategory of `C` and
`add P subset B`, then

```text
B/[add P]
```

is right rejective in `C/[add P]`.  This concerns right-rejective **kept**
subcategories containing `P`, equivalently deleted sets *avoiding* `P`.
It does not give the desired deleted-set-containing-`P` induction, and its
converse requires a lifting/boundary condition not supplied by the naked
factor category.

## Corrected induction state

The quotient tau-category alone forgets too much.  A viable induction must
retain the old boundary data, for example as either

```text
(factor tau-category, marked old projective wall, marked old injective wall)
```

or the equivalent principal-cone package

```text
(Phi, alpha, beta),
```

where `alpha,beta` are the original projective/injective defect vectors.
After eliminating `P`, its contribution must be transported to a cut/shell
boundary state rather than discarded.  The existing relative-boundary
criterion expresses quotient closure as strictness of the final factor plus
`S+` supported on the old projective wall; the dual uses `S-` and the old
injective wall.  This is precisely the marked version needed here.

The route has therefore been attacked in three nearby forms:

1. the factor-tau/old-wall criterion and principal-cone formulation;
2. Iyama toppling and rejective-chain induction, where one-sided choices are
   asynchronous and two-sided confluence does not imply OP;
3. the relative exact-category OP program, where graded equality is verified
   in small Dynkin/type-A and deformation-cube scopes but remains open in
   general.

The rejective-row and packet-fiber controls show why an unmarked scalar
recursion is insufficient: even a cosemisimple rejective step has
state-dependent fibers in hereditary `A2`, and packet Green heights alone do
not determine restoration fibers; the first AR shell did so only on the
fixed computed corpus.

Thus the promising version is not OP for naked finite tau-categories.  It is
a marked relative-OP theorem for realizable finite tau-categories with old
wall/cut data and a one-step law for transporting that data.  The first
nontrivial target is the two-middle-summand mesh above, followed by a
multiple-choice critical pair.  This is the same exact-once ownership issue
seen in the active-defect and suspended corank-five languages.

## Proposed ledger changes

- Record the hereditary-`A3` mesh above as the minimal obstruction to the
  naive bijection between good deleted sets containing a projective `P` and
  intrinsically ladder-covered subsets of `C/[add P]`.
- Clarify that the surviving induction target requires old-wall/cut
  decoration; the naked factor tau-category is not a sufficient recursive
  state.
- Cross-link this obstruction with row 32's multiple-choice coordinate
  mutation and row 36's old-projective factor-ladder criterion; do not claim
  a new OP coefficient equality or reactivate the suspended corank-five
  campaign.
