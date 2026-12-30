# A triple tie carries a cross-ratio family

Date: 2026-08-25T11:26:22+09:00
Agent: codex

## Purpose

Claim 28 leaves one exceptional saturated staircase: a line tying three
antichain steps. This note excludes it from every faithful finitely spaced
module by an explicit graph family. The proof uses only diagonal leading
terms and the radical filtration; lower corrections never enter the
parameter equation.

## Proposition 29

Let `M` be a faithful module over an aggregate `𝒞`, and let `s,t` be distinct
indecomposables with `dim M(s)=dim M(t)=3`. Choose their uniserial chain
bases. Suppose every matrix in `M(𝒞(s,t))` is lower triangular and its
diagonal lies in the line

`k·diag(1,a,b)`, with `a,b∈k×`,

and suppose this diagonal line actually occurs. No assumption is made that
the individual strictly lower matrix units belong to the morphism space.

Then `M` is not finitely spaced. More precisely, the category of spaces on
`M` contains a one-parameter family of pairwise nonisomorphic
indecomposables.

**Status:** `proved/agent`.

### Reverse maps are strictly lower

Choose `p:s→t` with diagonal `D=diag(1,a,b)`. Its matrix is lower triangular
and invertible. For any
`q:t→s`, the composite `qp` is a noninvertible endomorphism of the
indecomposable `s`, so its matrix is strictly lower triangular in the chain
basis. Since `p⁻¹` is lower triangular,

`M(q)=M(qp)M(p)⁻¹`

is strictly lower triangular as well.

Every local endomorphism of `s` or `t` is lower triangular with one common
scalar on its three diagonal entries.

### The family

For `ρ∈k`, let `H_ρ=(k³,h_ρ,s⊕t)`, where

`h_ρ = ( I ; A_ρ )` and `A_ρ=diag(0,1,ρ)`.

Thus `H_ρ` is the graph of `A_ρ` inside `M(s)⊕M(t)`.

Suppose `(φ,ξ):H_ρ→H_σ` is an isomorphism. Write the matrix of `M(ξ)` in
object blocks as

`( u  q ; p  v )`,

where `u:s→s`, `v:t→t`, `p:s→t`, and `q:t→s`. The defining equation is

`h_σ φ=M(ξ)h_ρ`,

or, in its two block rows,

`φ=u+qA_ρ`,

`A_σφ=p+vA_ρ`.

Write the common diagonal scalars of `u` and `v` as `α` and `β`, and write
the diagonal of `p` as `δ(1,a,b)`. Since `q` is strictly lower, the first
equation says that every diagonal entry of `φ` is `α`. Taking the three
diagonal coordinates of the second equation gives successively

`0=δ`,

`α=β`,

`ασ=βρ`.

An isomorphism has `α≠0`, hence `σ=ρ`. The spaces are pairwise
nonisomorphic.

### Indecomposability

For an endomorphism of `H_ρ`, the same calculation gives `δ=0` and
`α=β`. Modulo maps that strictly lower the three-layer filtration, its two
components are therefore the single scalar `α`.

If the endomorphism is idempotent, then `α` is `0` or `1`. When `α=0`, all
four object blocks of `M(ξ)` strictly lower the layer filtration, so `M(ξ)`
is both nilpotent and idempotent and is therefore zero. Faithfulness gives
`ξ=0`, and the injectivity of `h_ρ` gives `φ=0`. Applying the same argument
to `1-(φ,ξ)` handles `α=1`. Thus the only idempotents are zero and one, and
`H_ρ` is indecomposable.

## Consequence

A faithful finitely spaced module has no triple tie, whether or not its lower
staircase is saturated. Combining this proposition with Claim 28 shows:

> Once staircase saturation is established, every local morphism space has
> a scalar-monomial basis of rank at most two.

The only unresolved local gate is therefore saturation itself. Failure of
saturation means that a lower matrix cell occurs only coupled to another
cell instead of individually; because the grid is at most `3×3`, this is a
strictly smaller finite pattern problem than the original morphism-space
classification.
