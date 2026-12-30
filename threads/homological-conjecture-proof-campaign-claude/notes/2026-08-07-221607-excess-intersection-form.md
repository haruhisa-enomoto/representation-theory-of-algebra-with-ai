# The transporter inequality as an excess-intersection statement

Date: 2026-08-07T22:16:07+09:00
Agent: claude

Continuation of the transporter criterion note.  `Λ` symmetric local,
`ann_r(u) = u'Λ`, `ann_r(u') = u''Λ`, `m = dim uΛ`, `d = dim Λ`.

## Reformulation (proved/agent)

Using `ann_l(t) = (tΛ)^⊥` and `ann_r(t) = (Λt)^⊥` for the symmetrizing
form (`φ(ab) = φ(ba)`), the two terms of the criterion are two-sided
annihilator spaces:

```text
ann_l(u') ∩ uΛ = u·{t : tu' ∈ u'Λ}  with dimension
   dim(ann_r(u) ∩ ann_l(u)) computed through
Ext^1(M,M) != 0
  <=> dim(ann_r(u) ∩ ann_l(u)) + dim(ann_r(u') ∩ ann_l(u))
        > m - d + 2·dim ann_l(u),
```

equivalently an inequality on excess intersections of the four principal
ideals `uΛ, Λu, u'Λ, Λu'` (all reformulations trade the same six
intersection dimensions).  Generic-position bounds fall short by exactly
`m`: the criterion asserts genuinely excess intersection.

## Structural sources of excess (proved/agent, model-verified)

- `soc Λ` is one-dimensional and lies in every nonzero one-sided ideal,
  so every pairwise intersection is nonzero.
- On the Liu--Schulz model (`u = x+y`, `u' = x-2y`, `u'' = x+4y`, the
  `×(-2)`-orbit): `α = dim(u''Λ ∩ ann_l(u)) = 2`,
  `β = dim(u'Λ ∩ ann_l(u)) = 3`, and `α + β = 5 > 4` as required; the
  excess element is `zx - yz`, living in the second socle layer, which
  also contains `xy ∈ uΛ ∩ Λu ∩ u'Λ ∩ Λu'`.

So in the model the inequality is carried by the second-from-socle
Loewy layer, where all four ideals are forced to overlap.  Next-session
theorem candidate, now fully combinatorial: over a symmetric local
algebra, the chain relations `uu' = 0`, `u'u'' = 0` force enough overlap
of the four ideals in the low socle layers to always produce the excess
`> m - d + 2·dim ann_l(u)` — proving it excludes cyclic bounded
`ed = 0` modules over symmetric local algebras, a new theorem beyond
Schulz's periodic exclusion and the first unconditional bite at `(W')`.

## Canonical implications

- Ledger: the campaign's frontier is this single finite-dimensional
  inequality; all supporting structure is recorded and model-verified.
