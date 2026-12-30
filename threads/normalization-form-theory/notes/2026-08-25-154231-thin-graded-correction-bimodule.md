# The graded separated correction bimodule is thin

Date: 2026-08-25T15:42:31+09:00
Agent: codex

## Purpose

The remaining two-flag problem seems to require simultaneous choices of many
correction lines. Finite type makes those lines canonical after passing to
radical layers.

Filter the separated correction bimodule by the radicals of its source and
target aggregates. Every quotient bimodule problem still has finite type. A
radical-trivial endpoint component of dimension at least two would have a
projective space of nonisomorphic one-block objects, so every endpoint
component of every graded layer is at most one-dimensional.

Consequently the associated graded correction bimodule is automatically
scalar-monomial for any homogeneous bases of the source and target
aggregates. No vector-valued matroid remains. The last nonfolded task is to
lift this thin graded basis through the filtration and remove its scalar
holonomy; Claim 28 supplies the forest rigidity needed for that lift.

## Quotients preserve finite type

Let `𝒜` and `𝒴` be the marked source and target aggregates of Proposition
84, and let `C` be their separated correction bimodule. If `D⊂C` is a
subbimodule, write `C̄=C/D`.

### Proposition 86 — Bimodule quotient lemma

If `El(C)` has a finite spectroid, then `El(C̄)` has a finite spectroid.

#### Proof

Choose a linear lift in `C` of every object matrix over `C̄`. If an
indecomposable quotient object had a decomposable chosen lift, projecting the
decomposition would decompose the quotient object. No nonzero summand can
disappear under projection, because projection changes only the bimodule
entry and leaves its source and target object components unchanged.

Thus every indecomposable quotient object has an indecomposable lift.
Nonisomorphic quotient objects cannot have isomorphic chosen lifts, since an
isomorphism projects. Their isoclasses inject into the finite set of
indecomposable isoclasses of `El(C)`. ∎

## The two-sided radical filtration

Let

`R_𝒜=rad 𝒜`,  `R_𝒴=rad 𝒴`.

Define

`F⁰C=C`,

`F^{n+1}C=R_𝒴FⁿC+FⁿC R_𝒜`.                        `(87.1)`

Both radicals are nilpotent, so `F^dC=0` for some `d`. Put

`L_n=FⁿC/F^{n+1}C`.                                `(87.2)`

Then

`R_𝒴L_n=0=L_nR_𝒜`.                                 `(87.3)`

For indecomposable `X∈𝒜` and `Y∈𝒴`, write

`L_n(X,Y)`

for the corresponding endpoint component.

### Proposition 87 — Thin graded correction theorem

For all `n`, `X`, and `Y`,

`dim_k L_n(X,Y)≤1`.                                 `(87.4)`

Consequently `gr_F C=⊕_nL_n` has a scalar-multiplicative bimodule basis
compatible with arbitrary radical-homogeneous bases of `𝒜` and `𝒴`.

#### Proof

Apply Proposition 86 to `C/F^{n+1}C`; its element category has finite type.
Inside it, fix indecomposable endpoints `X,Y` and consider the objects whose
only bimodule entry is

`h∈L_n(X,Y)`.

By `(87.3)`, radical source and target endomorphisms kill `h`. An isomorphism
between the objects with entries `h` and `h′` therefore acts only through the
residue scalars `λ` at `X` and `μ` at `Y`, and its equation is

`μh=λh′`.                                           `(87.5)`

The isomorphism set of this family is

`{0}⊔ℙ(L_n(X,Y))`.

If `(87.4)` failed, this family would contain infinitely many fixed-size
isomorphism classes over the infinite field `k`, contradicting finite type.
This proves thinness.

Choose one nonzero basis vector `c_{n,X,Y}` in every nonzero component
`L_n(X,Y)`. Let `a:X′→X` and `b:Y→Y′` be homogeneous basis morphisms of
degrees `p` and `q` in the associated graded source and target categories.
The product

`b c_{n,X,Y} a`

lies in the single endpoint component

`L_{n+p+q}(X′,Y′)`,

which is zero or one-dimensional. Hence the product is zero or a scalar
multiple of its chosen basis vector. This is precisely a
scalar-multiplicative bimodule basis of `gr_F C`. ∎

## Lifting target

Choose arbitrary lifts in `C` of the thin graded basis. With respect to
homogeneous source and target morphism bases, every action product has the
form

`b c a = γ c′ + (terms of greater F-depth)`,         `(87.6)`

where `γ∈k` and `c′` is the unique basis vector allowed by endpoints and
degree. The leading term is therefore already monomial. At each successive
depth, the only possible defects are scalars in one-dimensional endpoint
lines:

- unequal scalar corrections on two products with the same leading output;
- scalar corrections on leading-zero products; and
- scalar holonomy among coupled choices.

There is no longer a vector-valued collision or matroid circuit. Claim 24
turns the coupled scalar equations into gain graphs, and Claim 28 says every
separated top support of such a graph is a forest. Tree elimination then has
no holonomy.

To turn this paragraph into a theorem one must verify one compatibility
point: the homogeneous source and target morphism bases used in `(87.6)` must
be chosen so that their actions on the quotient hammock and on every
successive correction layer have the rank-at-most-two support required by
Claim 24. Claim 3 provides such bases separately; the common selection is the
remaining bounded two-flag lemma.

## Canonical implications

- Every radical layer of the separated correction bimodule is thin at each
  source–target endpoint.
- The associated graded correction bimodule has a canonical
  scalar-multiplicative basis shape.
- All remaining separated lifting defects are scalar and filtered; no
  vector-valued matroid classification remains.
- The nonfolded theorem is reduced to a common rank-two basis selection for
  the quotient and correction flags, followed by forest elimination.
