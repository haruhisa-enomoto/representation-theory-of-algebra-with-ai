# The binary relation kernel is a two-sided triangular extension

Date: 2026-08-25T17:44:56+09:00
Agent: codex

## Purpose

Claim 16 gives a one-way filtration for the action-column cocycle under
post-whiskering. In the binary multiplication table of claim 5, both factors
are algebra basis elements. The filtration is therefore two-sided: zero
columns form a genuine bimodule, and radical multiplication on either side
strictly raises the depth of a collision output.

The minimal-socle functional has an additional rigidity. Every radical
whisker of a binary relation evaluates to zero because the socle ideal is
annihilated on both sides by the radical. Thus the complete extension
coordinate lives on the semisimple bimodule top of the relation kernel. This
identifies the finite core on which the remaining input-tie classification
must operate.

## Binary relation bimodule

Let `B` be a basic finite-dimensional category with a normed multiplicative
basis `𝔅`. Let `T₂` have as basis all formal composable columns

`[b|u]`,  `b,u∈𝔅` nonidentity,

and define

`m:T₂→B`,  `[b|u]↦bu`.

Endpoint idempotents act in the evident way. For radical basis morphisms `a`
and `c`, define outer whiskering by

`a·[b|u]=[ab|u]` if `ab≠0`, and `0` otherwise,

`[b|u]·c=[b|uc]` if `uc≠0`, and `0` otherwise.       `(98.1)`

Because `𝔅` is normed and multiplication is associative, `(98.1)` extends
linearly to a `B`–`B`-bimodule structure on `T₂`, and `m` is a bimodule map.

Put

`R₂=ker m`

and let `Z₂⊂R₂` be the span of the zero columns. For a nonzero basis element
`g∈𝔅`, let

`C_g={Σ_iλ_i[b_i|u_i]: b_iu_i=g, Σ_iλ_i=0}`.

Then

`R₂=Z₂⊕⨁_{0≠g∈𝔅}C_g`                              `(98.2)`

as a canonical vector-space decomposition.

## Proposition 98 — Two-sided triangularity

The subspace `Z₂` is a `B`–`B`-subbimodule of `R₂`. If `r∈C_g`, then outer
whiskering on either side has the alternatives

`a r∈C_{ag}` or `a r∈Z₂`,

`r c∈C_{gc}` or `r c∈Z₂`,                           `(98.3)`

according as the displayed output is nonzero or zero. Consequently

`0→Z₂→R₂→C₂:=R₂/Z₂→0`                              `(98.4)`

is a canonical exact sequence of bimodules.

The radical acts nilpotently on both sides of `C₂`. More precisely, if `g`
belongs to `rad^qB` and `a,c∈rad B`, then every nonzero output `ag` or `gc`
belongs to `rad^{q+1}B`. Hence no collision class can return to itself by a
nonempty sequence of outer radical whiskers.

**Status:** `proved/agent`.

### Proof

If `bu=0`, associativity gives `(ab)u=a(bu)=0` and
`b(uc)=(bu)c=0`, so every outer whisker of a zero column is again a zero
column or zero. Thus `Z₂` is a subbimodule.

For `r=Σ_iλ_i[b_i|u_i]∈C_g`, all nonzero left-whiskered columns have common
output `ag`, and all nonzero right-whiskered columns have common output
`gc`. If that output is nonzero, no column can have disappeared and the sum
of coefficients remains zero. If the output is zero, all surviving columns
belong to `Z₂`. This proves `(98.3)` and `(98.4)`.

Compatibility of `𝔅` with radical powers gives the last assertion directly:
`(rad B)(rad^qB)` and `(rad^qB)(rad B)` lie in `rad^{q+1}B`. Nilpotence of
`rad B` finishes the proof. ∎

## Proposition 99 — The socle functional is supported on the bimodule top

Let `A→B=A/S` be the minimal socle extension of claim 5, with
`S=kω⊂rad²A`, and let

`φ:R₂→k`

be the binary defect functional, restricted to the columns with the relevant
endpoint support. Then

`φ((rad B)R₂)=0=φ(R₂(rad B))`.                      `(99.1)`

Equivalently, `φ` factors canonically through

`top R₂=R₂/((rad B)R₂+R₂(rad B))`.                 `(99.2)`

This is the binary-table form of the fact that the minimal relation
functional annihilates relations whiskered by positive-length paths.

**Status:** `proved/agent`.

### Proof

Choose homogeneous lifts of the basis elements to `A`. For
`r=Σ_iλ_i[b_i|u_i]∈R₂`, evaluation of its lifted products is

`Σ_iλ_i b_iũ_i=φ(r)ω`.

Let `a` be radical. Evaluation of the left whisker is the left product of
this equality by a lift of `a`. Replacing a product lift of `ab_i` by the
chosen lift can change it only by a multiple of `ω`, which is then multiplied
by the radical lift `ũ_i` and vanishes. Therefore

`φ(a r)ω=a φ(r)ω=0`.

The same argument on the right gives

`φ(r c)ω=φ(r)ω c=0`

for radical `c`. This proves `(99.1)` and hence `(99.2)`. ∎

## Consequence for the remaining reduction

The binary defect has three nested pieces:

1. the invariant zero boundary `Z₂`;
2. the nilpotent collision quotient `C₂`; and
3. the semisimple bimodule top `top R₂`, on which the socle functional is
   actually supported.

Thus an exhaustive local classifier need not follow arbitrary long paths or
arbitrary mixed labels. Long radical arms only transport a collision toward
`Z₂` and are invisible to `φ` after one outer whisker. The remaining finite
core consists of primitive top relations together with the identifications of
their two input variables under admissible basis changes.

This does not yet prove that every primitive input tie is the square of a
loop. It gives the exact bounded-algebra object whose tied top must be
classified.

## Canonical implications

- The zero/collision filtration is a genuine bimodule filtration in the
  binary multiplication problem.
- The collision quotient is two-sided nilpotent by output radical depth.
- The minimal-socle functional is supported on the semisimple bimodule top of
  the relation kernel.
- The remaining structure theorem is a classification of tied primitive top
  relations, not of arbitrary cross-layer label histories.
