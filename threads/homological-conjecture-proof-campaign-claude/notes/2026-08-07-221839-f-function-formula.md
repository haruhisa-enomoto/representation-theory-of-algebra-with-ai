# The f-function formula: Tate cohomology of cyclic chains as ideal intersections

Date: 2026-08-07T22:18:39+09:00
Agent: claude

Setting: `Λ` self-injective local finite-dimensional, `u^{(0)} = u ∈ rad Λ`
with a two-sided cyclic chain `ann_r(u^{(i)}) = u^{(i+1)}Λ` for all
`i ∈ ℤ` (extended in both directions), `M = Λ/uΛ`, `m = dim uΛ`,
`f(i) := dim(Λu^{(i)} ∩ uΛ)`.

## Theorem (f-function formula; proved/agent)

By the QF double-annihilator theorem, `ann_l(u^{(i)}) = Λu^{(i-1)}`.
Substituting into the transporter criterion for each degree gives

```text
dim \widehat{Ext}^i_Λ(M, M) = f(i) + f(i-1) - m       for all i ∈ ℤ.
```

Proof.  `\widehat{Ext}^i(M,M) = \underline{Hom}(Ω^iM, M)` with
`Ω^iM = Λ/u^{(i)}Λ`; the transporter computation (round-16 note) gives
`dim \underline{Hom} = dim(Λu^{(i)} ∩ uΛ) + dim(ann_l(u^{(i)}) ∩ uΛ) - m`,
and `ann_l(u^{(i)}) ∩ uΛ = Λu^{(i-1)} ∩ uΛ` by double annihilation
(`ann_l(u^{(i)}) = ann_l(u^{(i)}Λ) = ann_l(ann_r(Λu^{(i-1)})) = Λu^{(i-1)}`
over a QF ring).  ∎

Verification (Liu--Schulz, `u = x+y`): `f(0) = dim(Λu ∩ uΛ) = 3`,
`f(1) = dim(Λu' ∩ uΛ) = 2`; `dim Ext^1 = 3 + 2 - 4 = 1`, matching the
QPA computation exactly, and `dim \underline{End}(M) = f(0) + f(-1) - 4`
with the computed one-dimensional stable endomorphism ring forcing
`f(-1) = 2`.

## Necessary profile of a full-window module (proved/agent)

If `M` is a `(W)`-counterexample (window `{-1, 0}`, each of dimension
`c = dim \underline{End}(M)`), the formula forces, for `i >= 0`:

```text
f(2j) = a,   f(2j+1) = m - a   (all j >= 0),
f(-1) = m - a + c,   f(-2) = a,   alternating backwards,
```

with `1 <= a <= m - 1` (the socle of `Λ` lies in every nonzero ideal, so
`f(i) >= 1` everywhere).  So a counterexample's ideal-intersection
profile is exactly two integers `(a, c)` — maximally rigid.

## Boundary of the method (calibration)

Over the merely weakly symmetric quantum plane
`k<x,y>/(x², y², yx - qxy)` (`q` of infinite order), Schulz's modules
realize `Ext^1 = 0` at chain steps, so the inequality
`f(i) + f(i-1) > m` genuinely fails at individual degrees there: any
proof that some degree survives must use symmetry (or the ν-twisted
second hypothesis of GBC) beyond the QF formalism — consistent with the
round-12 invisibility theorem, since the double-annihilator identity is
itself QF-formal.  The open kernel is now: exclude the two-parameter
alternating profile over genuinely symmetric (respectively ν-twisted
self-injective) local algebras.

## Canonical implications

- Ledger: the cyclic case of `(W)` is reduced to excluding a
  two-integer profile `(a, c)`; all Tate cohomology of cyclic chains is
  computable from ideal intersections.
