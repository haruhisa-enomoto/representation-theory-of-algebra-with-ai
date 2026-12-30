# The transporter criterion for degree-1 rigidity of cyclic bounded modules

Date: 2026-08-07T22:13:38+09:00
Agent: claude

Setting: `Λ` a finite-dimensional symmetric local algebra with form
`φ` (`φ(ab) = φ(ba)`, `ker φ` containing no nonzero one-sided ideal),
`u ∈ rad Λ` with `ann_r(u) = u'Λ` principal, so that `M := Λ/uΛ` is
cyclic with cyclic syzygy `ΩM ≅ Λ/u'Λ` (the bounded-chain situation of
the Liu--Schulz boundary family; iterate with `ann_r(u') = u''Λ`).

## Theorem (transporter criterion; proved/agent)

Homomorphisms `Λ/u'Λ -> Λ/uΛ` are `1̄ ↦ w̄` for `w` in the transporter
`W := {w ∈ Λ : wu' ∈ uΛ}`, and the maps factoring through a projective
are exactly those with `w ∈ ann_l(u') + uΛ`.  Hence

```text
\underline{Hom}(ΩM, M) ≅ W / (ann_l(u') + uΛ),
```

and by rank--nullity (`dim ann_l(u') = dim Λ - dim Λu'`, `ker/im` of
`w ↦ wu' mod uΛ`):

```text
Ext^1(M, M) != 0
  <=>  dim(Λu' ∩ uΛ) + dim(ann_l(u') ∩ uΛ) > dim uΛ.
```

Proof.  Well-definedness of `1̄ ↦ w̄` is `wu' ∈ uΛ`; a factoring through
a projective reduces to free rank-one pieces `Λ/u'Λ -> Λ`, i.e. to
`t ∈ ann_l(u')`, contributing `t̄`.  `dim W = dim Λ - dim Λu' +
dim(Λu' ∩ uΛ)` from the kernel of `w ↦ wu' + uΛ`, and
`dim(ann_l(u') + uΛ) = (dim Λ - dim Λu') + dim uΛ - dim(ann_l(u') ∩ uΛ)`.
Comparing gives the displayed inequality.  ∎

## Structural observations (proved/agent)

- `u ∈ ann_l(u') ∩ uΛ` always (`uu' = 0` because `u'Λ = ann_r(u)`), so
  the second summand is at least 1.
- `uΛu' ⊆ Λu' ∩ uΛ` always, so the first summand is at least
  `dim uΛu'`.
- `uΛu' = 0` iff `Λu' ⊆ u'Λ` — a sharp dichotomy: either the two-sided
  product space feeds the criterion, or the left ideal of `u'` collapses
  into the right one.
- Orthogonals under `φ`: `(uΛ)^⊥ = ann_l(u)` and
  `(Λu')^⊥ = ann_r(u') = u''Λ`, so
  `dim(Λu' ∩ uΛ) = dim Λu - dim u''Λ + dim(u''Λ ∩ ann_l(u))` — for
  twist-chains (`u'' = σ(u)`, `σ` an automorphism) this becomes a
  σ-twisted self-intersection statement.

## Verification on Liu--Schulz (`q = 2`, `u = x + y`, `u' = x - 2y`)

`uΛ = span{u, xy, 2zx + yz, xyz}` (dim 4);
`Λu' ∩ uΛ = span{xy, xyz}` (dim 2);
`ann_l(u') ∩ uΛ ⊇ span{u, xy, xyz}` (dim ≥ 3);
`2 + 3 = 5 > 4`, so `Ext^1(M, M) != 0` — matching the QPA computation
(`ed = 1` with one stable map).

## Consequence

The cyclic-bounded case of the razor `(W')` is now a finite
linear-algebra inequality in `(Λ, φ, u, u')`.  An `ed = 0`
counterexample in this class must satisfy
`dim(Λu' ∩ uΛ) + dim(ann_l(u') ∩ uΛ) <= dim uΛ` at every step of its
syzygy chain — with `u` itself always contributing to the second term
and `uΛu'` to the first.  Next-session target: prove the inequality
always holds for twist-chains over symmetric local algebras (using the
σ-twisted orthogonal identity), which would exclude cyclic bounded
`ed = 0` modules — a new theorem strictly extending Schulz's periodic
exclusion.

## Canonical implications

- Ledger updated: the transporter criterion is the campaign's active
  lemma; next session attacks the twist-chain inequality.
