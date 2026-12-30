# Every coefficient-radical layer inherits constrained orbit tests

Date: 2026-08-25T14:27:36+09:00
Agent: codex

## Purpose

The original Ext flag is finitely constrained, but its coefficient functor
`L=Ext¹_B(s,-)` is not radical-trivial. This note supplies the correct
radical-depth induction.

Filter `L` by the radical of `mod B`. Every successive layer is
radical-trivial. Although the pair formed by one layer alone need not be
finitely constrained, all graph lifts over an already admissible quotient
space remain inside a finitely constrained quotient of the original flag.
This is enough to inherit the affine orbit formula, Tits inequality, and local
translation surjectivity at every layer.

Thus the entire terminal-circuit analysis can be carried out in the original
Ext flag, where finite constrainedness is actually known.

## Quotients of a constrained flag

Let `𝒞` be a finite Hom-finite Krull–Schmidt category over an algebraically
closed field, and let

`0→L→M→K→0`                                         `(73.1)`

be exact. Assume that the spaces on `M` avoiding `L` have a finite spectroid.

### Proposition 73 — Constraint-preserving quotient lemma

For every submodule `N⊂L`, the quotient pair

`(M/N,L/N)`

is finitely constrained.

#### Proof

Projection sends an avoiding `M`-space to an avoiding `(M/N)`-space because
both avoidance conditions say that the composite structure map into `K` is
injective.

Conversely, let `Z=(V,f,X)` be an indecomposable `(M/N)`-space avoiding
`L/N`. Choose a linear lift `f̃:V→M(X)`. Its composite into `K(X)` is the
same injective map as that of `f`, so `Z̃=(V,f̃,X)` avoids `L`.

If `Z̃` decomposed, its projection would decompose `Z`. No nonzero summand
can disappear: projection changes only the structure map and leaves both its
domain and object component unchanged. Thus `Z̃` is indecomposable.
Nonisomorphic quotient spaces cannot have isomorphic chosen lifts, since an
isomorphism projects. Hence the indecomposable isoclasses downstairs inject
into those upstairs, proving finiteness. ∎

## The coefficient-radical tower

Let `R=rad 𝒞`. Put

`L^r=R^rL`.

Since `𝒞` is finite, `R` is nilpotent, so for some `d`

`L=L^0⊃L^1⊃⋯⊃L^d=0`.                               `(74.1)`

Define

`M^[r]=M/L^r`,  `F^[r]=L/L^r`,

and

`T_r=L^r/L^{r+1}`.

Then

`M^[0]=K`,  `F^[0]=0`,  `M^[d]=M`,  `F^[d]=L`,

and for `0≤r<d` there is an exact sequence

`0→T_r→M^[r+1]→M^[r]→0`.                           `(74.2)`

Moreover,

`R·T_r=0`.                                          `(74.3)`

By Proposition 73, every pair `(M^[r],F^[r])` is finitely constrained.

### Proposition 74 — Relative graph-fiber theorem at every layer

Fix `r<d` and an injective `M^[r]`-space

`Z=(V,u,X)`

which avoids `F^[r]`; equivalently, its composite `V→K(X)` is injective.
Choose a lift `s:V→M^[r+1](X)`. All lifts of `Z` through `(74.2)` are the
graphs

`F_h=(V,s+h,X)`,  `h∈Hom_k(V,T_r(X))`.              `(74.4)`

They all avoid `F^[r+1]`. Their isomorphism classes are the affine orbits of
`Aut_{M^[r]}(Z)` given by Proposition 61. In particular,

`(dim V)(dim T_r(X))≤dim End_{M^[r]}(Z)-1`.         `(74.5)`

#### Proof

The graph description and affine action follow from Proposition 61 applied
to `(74.2)`. Every graph lift has the same composite into `K(X)` as `Z`, so
it avoids `F^[r+1]`.

The pair `(M^[r+1],F^[r+1])` is finitely constrained by Proposition 73.
Consequently the graph fiber has only finitely many isomorphism classes. The
diagonal scalar subgroup fixes every graph parameter, so the orbit-dimension
argument of Proposition 67 gives `(74.5)`. ∎

This is a relative assertion: the category of all spaces on
`M^[r+1]` avoiding only `T_r` need not be finite. Finiteness is required and
used solely for graph lifts whose quotient space already avoids `F^[r]`.

## Local translation surjectivity at every layer

Let `X` be indecomposable and choose `u∈M^[r](X)` whose image in `K(X)` is
nonzero. The one-line space `(k,u,X)` avoids `F^[r]`. Choose a lift
`s∈M^[r+1](X)` and put

`N_u={a∈rad End_𝒞(X) | M^[r](a)u=0}`,

`τ_u:N_u→T_r(X)`,  `a↦M^[r+1](a)s`.                `(75.1)`

It is well defined because radical endomorphisms kill `T_r(X)`.

### Proposition 75 — Relative local translation theorem

For every `r`, `X`, and `u` as above, the map `(75.1)` is surjective. More
precisely, the graph lifts over `(k,u,X)` are indecomposable and their
isomorphism classes form the affine quotient

`T_r(X)/im τ_u`.                                    `(75.2)`

#### Proof

The proof of Proposition 62 uses only that `X` is indecomposable and that the
kernel layer is killed by `R`. Those hypotheses hold by `(74.3)`, so it gives
the orbit quotient `(75.2)` and indecomposability of all graph lifts.

All these lifts avoid `F^[r+1]` by Proposition 74. Since that constrained
category has a finite spectroid, `(75.2)` must be finite. Over the infinite
field `k`, this forces `im τ_u=T_r(X)`. ∎

## Consequence for normalization

Starting with the finitely spaced quotient `K=M^[0]`, one may lift a chosen
action basis successively through

`M^[0]←M^[1]←⋯←M^[d]=M`.

At every step:

- the new kernel `T_r` is radical-trivial;
- the exact zero/collision criterion of Claim 11 applies;
- every admissible one-line correction is locally removable by Proposition
  75; and
- every admissible multi-line carrier satisfies the Tits-slack inequality
  `(74.5)`.

The remaining load-bearing theorem is now genuinely a relative terminal
circuit theorem: a support-minimal failure of Claim 11, among spaces whose
map to `K` is injective, must violate `(74.5)`, reduce to the next layer, or
form the order-two fold.

Unlike the former annihilator-layer formulation, every use of finite
constrainedness in this tower is now justified by Proposition 73.

## Canonical implications

- Quotienting a constrained flag by any submodule of its constraint preserves
  finite constrainedness.
- The radical filtration of `Ext¹_B(s,-)` gives a finite tower of
  radical-trivial relative extensions from `K_ξ` back to `Ext¹_A(s,-)`.
- Affine orbit, Tits-slack, and local-surjectivity arguments are valid at every
  layer of this tower for all already admissible quotient spaces.
- The direct route has a rigorous radical-depth induction independent of the
  annihilator syzygy flag.
