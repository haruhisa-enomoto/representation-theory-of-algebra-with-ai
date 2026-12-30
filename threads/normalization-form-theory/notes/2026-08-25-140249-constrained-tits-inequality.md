# Finite constrainedness gives a Tits slack inequality

Date: 2026-08-25T14:02:49+09:00
Agent: codex

## Purpose

The carrier argument does not need an explicit normal form for every orbit.
Finite constrainedness already imposes an exact dimension inequality on every
affine family of avoiding maps. The unavoidable scalar stabilizer contributes
the strict `+1`.

For a flag `0→L→M→Q→0`, comparison with the ordinary space problem on `Q`
shows that the new layer `L` must fit inside the excess stabilizer dimension of
the quotient problem. This **Tits slack** is the precise finite resource which
local translations consume. A terminal circuit can survive only if it creates
enough additional quotient endomorphisms to pay for all its graph parameters.

This replaces the demand for an explicit brick in the next realization step by
an integer inequality. It is therefore suitable for exact finite exhaustion
once the human argument bounds the local carrier shapes.

## Avoiding-map varieties

Let `𝒞` be a finite Hom-finite Krull–Schmidt `k`-category, with `k`
algebraically closed, and let

`0→L→M→^q Q→0`                                      `(66.1)`

be an exact sequence of finite-dimensional `𝒞`-modules. Assume that the
spaces on `M` avoiding `L` have a finite spectroid.

Fix an object `X∈𝒞` and an integer `v` satisfying

`1≤v≤dim Q(X)`.

Inside the affine space `Hom_k(k^v,M(X))`, consider

`U_{v,X}={f | qf is injective}`.

It is a nonempty Zariski-open subset and hence has dimension

`dim U_{v,X}=v dim M(X)`.                            `(66.2)`

The algebraic group

`G_{v,X}=GL_v(k)×Aut_𝒞(X)`

acts by

`(φ,a)·f=M(a)fφ⁻¹`.

Its orbits are exactly the isomorphism classes of avoiding spaces with fixed
domain dimension `v` and fixed object component `X`.

### Proposition 66 — Constrained Tits inequality

For every `X` and `v` as above,

`v²+dim End_𝒞(X)-v dim M(X)≥1`.                     `(66.3)`

More generally, choose a spectroid `X₁,…,X_t` of `𝒞`, put

`X_n=⊕ᵢ Xᵢ^{nᵢ}`

for `n=(n₁,…,n_t)∈ℕ^t`, and define

`q_{M,L}(v,n)=v²+∑ᵢⱼ nᵢnⱼ dim 𝒞(Xᵢ,Xⱼ)
                -v∑ᵢ nᵢ dim M(Xᵢ)`.                `(66.4)`

Then

`q_{M,L}(v,n)≥1`                                   `(66.5)`

whenever `1≤v≤∑ᵢnᵢ dim Q(Xᵢ)`.

#### Proof

The unit group of the finite-dimensional algebra `End_𝒞(X)` is open, so

`dim G_{v,X}=v²+dim End_𝒞(X)`.

The diagonal scalar subgroup

`{(λ1_v,λ1_X) | λ∈k×}`

fixes every `f`. Hence every orbit in `U_{v,X}` has dimension at most

`v²+dim End_𝒞(X)-1`.                                `(66.6)`

Finite spectroid plus Krull–Schmidt implies that, for fixed `v` and `X`,
there are only finitely many isomorphism classes: only finitely many
indecomposable types are available, and their multiplicities are bounded by
the fixed total dimension. Thus `U_{v,X}` is a finite union of `G_{v,X}`-
orbits. Its dimension is at most the largest orbit dimension. Combining
`(66.2)` and `(66.6)` proves `(66.3)`.

For `X=X_n`, additivity gives

`dim M(X_n)=∑ᵢnᵢdim M(Xᵢ)`

and

`dim End(X_n)=∑ᵢⱼnᵢnⱼdim 𝒞(Xᵢ,Xⱼ)`.

Substitution in `(66.3)` proves `(66.4)`–`(66.5)`. ∎

The proof uses only orbit dimensions. It does not require the objects in a
positive-dimensional family to be indecomposable: infinitely many objects of
one fixed total dimension already contradict a finite spectroid by
Krull–Schmidt.

## The exact graph-fiber inequality

Fix an injective `Q`-space

`Z=(V,u,X)`

and a lift `s:V→M(X)`. As in Proposition 61, its avoiding lifts form the
affine graph space

`H_Z=Hom_k(V,L(X))`.

Write `E_Z=End_Q(Z)`. The automorphism group `Aut_Q(Z)` is the unit group of
`E_Z`, so it is open and has dimension `dim E_Z`.

### Proposition 67 — Tits slack in one quotient fiber

Finite constrainedness implies

`dim H_Z≤dim End_Q(Z)-1`.                            `(67.1)`

Equivalently,

`(dim V)(dim L(X))≤dim End_Q(Z)-1`.                 `(67.2)`

#### Proof

The affine action is the one in Proposition 61, and its orbits are precisely
the isomorphism classes in the graph fiber. The diagonal scalar subgroup of
`Aut_Q(Z)` fixes every graph parameter. Consequently every orbit has dimension
at most `dim End_Q(Z)-1`. The graph fiber contains only finitely many
isomorphism classes by the same finite-spectroid and Krull–Schmidt argument as
above. Since it is an affine space of dimension `dim H_Z`, the finite union of
its orbits gives `(67.1)`. ∎

For a one-line quotient space, the right-hand side of `(67.2)` is the
dimension of its radical line stabilizer. Corollary 63 strengthens the resulting
dimension inequality to surjectivity of the actual translation map.

## Quotient slack pays for the flag

By Proposition 37, `Q` is an ordinary finitely spaced module. Apply
Proposition 66 with `L=0` to `Q` and write

`q_Q(v,n)=v²+∑ᵢⱼnᵢnⱼdim 𝒞(Xᵢ,Xⱼ)
              -v∑ᵢnᵢdim Q(Xᵢ)`.

Since `dim M(Xᵢ)=dim Q(Xᵢ)+dim L(Xᵢ)`, formula `(66.4)` becomes

`q_{M,L}(v,n)=q_Q(v,n)-v∑ᵢnᵢdim L(Xᵢ)`.            `(67.3)`

Therefore finite constrainedness forces the **slack inequality**

`v∑ᵢnᵢdim L(Xᵢ)≤q_Q(v,n)-1`.                       `(67.4)`

The left-hand side is the dimension of the new graph directions over an
object of multiplicity vector `n`. The right-hand side is the quotient
problem's excess stabilizer dimension beyond the unavoidable scalars.

There is also an actual, rather than expected, version: Proposition 67 says
that for every injective quotient space `Z`, its graph directions fit inside
the actual excess endomorphism dimension `dim End_Q(Z)-1`.

## Consequence for the carrier theorem

To contradict finite constrainedness it is now enough to construct an
injective quotient carrier `Z` satisfying

`(dim V)(dim L(X))≥dim End_Q(Z)`.                   `(67.5)`

No explicit orbit invariant and no proof that the individual graph lifts are
indecomposable is then needed.

Thus the remaining terminal structure theorem can be phrased as follows:

> Every support-minimal correction circuit either yields a quotient carrier
> violating `(67.2)`, is absorbed by additional quotient endomorphisms which
> reduce it to a shallower radical layer, or is the order-two loop-square
> fold.

The extra endomorphisms are no longer a nuisance hidden in an orbit
calculation. Their dimensions are exactly the available Tits slack and can be
enumerated as integer data. The ordinary finite-type-poset criterion suggests
the right proof shape: turn a proposed carrier into a unit form, show that a
free circuit gives a nonpositive integral vector, and reserve direct
classification only for the equality and folded cases.

## Canonical implications

- Finite constrainedness implies a weak-positivity inequality on every
  admissible object/domain dimension vector.
- The flag consumes quotient Tits slack according to the exact formula
  `(67.4)`.
- Every fixed injective quotient space satisfies the sharper actual
  endomorphism inequality `(67.2)`.
- A carrier violating the inequality contradicts finite constrainedness even
  without an explicit band or brick construction.
- The next classification may be organized by exact integer forms and
  stabilizer dimensions rather than by hand-computing all affine orbits.
