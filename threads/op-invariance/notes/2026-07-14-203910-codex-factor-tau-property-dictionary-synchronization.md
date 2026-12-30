Date: 2026-07-14T20:39:10+09:00
Agent: codex
Type: synthesis

# Factor-tau property dictionary synchronization

## Coverage

This synchronization covers the owner-directed clarification recorded in
`2026-07-14-203755-codex-factor-tau-root-rejectivity-deflation-dictionary.md`.
It separates the positive-part factor-ladder rule from Iyama's essential
rejectivity ladders and identifies the exact-category setting in which the
former becomes deflation closure.  It does not start a new relative-program
run or resume the suspended corank-five campaign.

## Canonical dictionary

For a finite artinian tau-category `T`, an additive subcategory `R`, and
`U=T/[R]`, the literal old-projective factor-ladder condition is equivalent to

```text
for every X in ind U, U(Q,X) != 0 for some surviving Q in ind_1^+ T.
```

Thus it says that the surviving old plus-projectives weakly generate/detect
the factor.  This follows directly from the Radical Layers Theorem and is the
intrinsic meaning of the positive-part root rule outside a module category.

Intrinsic right rejectivity is different.  Its general one-sided criterion is
projective dimension at most one for the quotient representables.  If `T` is
strict and finite, this is equivalently strictness of `U` plus `S+(U)`
supported on the old `ind_1^+ T` wall, checked by the untruncated essential
left ladders.  The positive-part root recursion and the essential-ladder
recursion should not be conflated.

For `T=mod A`, the module generator identity
`(T/[R])(A,X)=X/t_R(X)` turns old-projective visibility into quotient closure,
and Iyama's trace proposition turns quotient closure into right rejectivity.
These are the two extra module inputs.

For a Hom-finite idempotent-complete exact category with finitely many
indecomposables, enough projectives, and a compatible tau-structure whose
plus wall is the exact-projective subcategory, old-projective visibility is
equivalent to deflation closure.  One direction is projective lifting through
a deflation; the other combines the finitely many factorizations through `R`
and uses the exact Morita criterion that surjectivity on all projective Homs
characterizes a deflation.  The dual gives inflation closure.

A naked one-point ideal factor `(mod A)/[P]` has a canonical tau-structure but
no canonical compatible exact structure with enough projectives.  Therefore
deflation closure is not an intrinsic default interpretation there.  The
split exact structure exists but makes every object projective and every
additive subcategory deflation-closed, so it does not recover the factor-tau
root test.

## Status impact

No OP coefficient status changes.  The clarification refines rows 36 and 55
and the marked one-step opportunity: the recursive state must specify whether
it is transporting projective visibility, intrinsic rejectivity, or an exact
deflation structure.  The relative exact-category OP program remains dormant.

## Proposed ledger changes

- Add a durable factor-tau property-dictionary row.
- Add the distinction to the current theory map and adversarial checklist.
- Synchronize through this note without changing owner direction or active
  mode.
