# Rank-one filtration matrices

Date: 2026-08-02T09:46:41+09:00
Agent: codex

## Scope and status

This note strengthens the numerical constraints on the local rank-one base
case. It records positive integral change-of-filtration equations forced by a
triangle stable equivalence, and a Cartan inverse formula in the symmetric
Morita-type case. These are necessary conditions, not a proof of locality.

Throughout, `k` is algebraically closed. Let `A` and `B` be basic,
nonsemisimple, selfinjective finite-dimensional `k`-algebras without
semisimple direct summands. Assume that `A` is local and that

`F: stmod A -> stmod B`

is a triangle equivalence. Let `S` be the unique simple `A`-module, put
`d=dim_k A`, and choose an indecomposable nonprojective representative `T` of
`F(S)`. Write `L_1,...,L_n` for the simple `B`-modules and choose
indecomposable nonprojective `A`-modules `X_i` representing
`F^{-1}(L_i)`. Define column vectors

`t=([T:L_1],...,[T:L_n])^tr`

and

`m=(length_A X_1,...,length_A X_n)^tr`.

Because `A` is basic and local over `k`, module length over `A` equals vector
space dimension.

## Proposition

There exist a matrix `P` in `M_n(N_0)` and an integer `q>=0` such that

`I_n + C_B P = t m^tr`                                      `(1)`

and

`m^tr t = 1+dq`.                                             `(2)`

If `n>1`, then every entry of `t` and `m` is at least two, `q>0`, `P`
is nonsingular, and

`|det P|=q`.                                                  `(3)`

In the symmetric Morita-type case, take normalized exact biadjoint functors
representing the equivalence, so that they send simples to the chosen
nonprojective representatives without added projective summands. Then

`C_B m = d t`                                                 `(4)`

and consequently

`C_B^(-1) = (m m^tr)/d - P`.                                 `(5)`

Thus the fractional Cartan pairing is the rank-one form
`(m m^tr)/d` modulo integral matrices.

## Proof of the positive filtration equations

Take a composition series of `X_j`. It has exactly `m_j` factors, all
isomorphic to `S`. Applying `F` gives a triangulated filtration of `L_j`
whose factors are `m_j` copies of `T`. Such a stable filtration can be
realized as an ordinary module filtration after adjoining a projective
module: this is property `(ii')` in the simple-generator construction of
Rickard--Rouquier at
`references/items/arxiv/1008.1976v1/source/arxiv-source.tex:626-652`.
Therefore, for some nonnegative integers `p_ij`, the module

`L_j direct-sum (direct-sum_i P_i^(p_ij))`

has a filtration with `m_j` factors isomorphic to `T`, where `P_i` is the
projective cover of `L_i`. Passing to ordinary composition vectors gives

`e_j + C_B p_j = m_j t`.

Putting the columns `p_j` together gives equation `(1)`.

Conversely, take a composition series of `T`; it has `t_i` factors
isomorphic to `L_i`. Applying `F^{-1}` and realizing the resulting stable
filtration after adjoining a projective gives an ordinary filtration of
`S direct-sum A^q` with `t_i` factors isomorphic to `X_i`. Its length is
both `1+dq` and `sum_i t_i m_i`, proving `(2)`.

These equations retain positivity information which is absent from the
stable Grothendieck group. Modulo the Cartan image, they say that the maps

`Z/d -> coker(C_B),  1 |-> [t]`,

and

`coker(C_B) -> Z/d,  [e_i] |-> m_i`,

are mutually inverse.

## Sincerity and the determinant identity

The singleton `{T}` is a simple-minded system. A `w=1` simple-minded system
is both a left and a right Riedtmann configuration by Coelho
Simoes--Pauksztello, Proposition 2.13, at
`references/items/arxiv/1808.02519v1/source/arxiv-source.tex:559-572`.
Hence, for every nonzero simple `L_i`, both

`Hom_st(T,L_i)` and `Hom_st(L_i,T)`

are nonzero. Thus every `L_i` occurs in both the top and the socle of `T`.
If `n>1`, then `T` is not simple, so `t_i>=2` for every `i`.

If some `X_i` were the unique simple `S`, then `T` would be stably
isomorphic to `L_i`. The singleton simple-minded system `{T}` would then be
a subset of the canonical simple-minded system `{L_1,...,L_n}`. A
simple-minded system has no proper subset or proper superset which is again a
simple-minded system; see Koenig--Liu's elementary-facts proposition at
`references/items/arxiv/1009.1427v1/source/arxiv-source.tex:480-534`.
It would follow that `n=1`. Therefore, when `n>1`, each `X_i` is nonsimple
and `m_i>=2`.

Equation `(2)` now gives `q>0`. Equation `(1)` can be rewritten as

`C_B P=t m^tr-I_n`.

The rank-one matrix `t m^tr` has eigenvalues `m^tr t` and zero with
multiplicity `n-1`. Consequently

`det(C_B) det(P)=(-1)^(n-1)(m^tr t-1)=(-1)^(n-1)dq`.

Claim 2 gives `coker(C_B) ~= Z/d`, so `|det C_B|=d`. Hence `P` is
nonsingular and `|det P|=q`, proving `(3)`.

## Symmetric Morita-type refinement

Suppose now that `A` and `B` are symmetric and that the equivalence is of
Morita type. Choose the standard biadjoint exact tensor functors with their
projective bimodule summands removed. Their images of simple modules are
indecomposable; this normalization and Linckelmann's result are recalled by
Rickard--Rouquier at
`references/items/arxiv/1008.1976v1/source/arxiv-source.tex:673-686`.

Write the projective `B`-module `F(A)` as `direct-sum_i P_i^(y_i)`. If `G`
is the biadjoint inverse functor, adjunction gives

`y_i = dim_k Hom_B(F(A),L_i)`

`    = dim_k Hom_A(A,G(L_i))`

`    = dim_k X_i=m_i`.

On the other hand, applying the exact functor `F` to a composition series of
`A` shows that the composition vector of `F(A)` is `d t`. The same vector is
`C_B m` from its projective decomposition. This proves `(4)`.

The Cartan matrix of a symmetric algebra is symmetric. From `(4)`,

`C_B^(-1)t=m/d`.

Multiplying equation `(1)` on the left by `C_B^(-1)` therefore gives

`C_B^(-1)+P=(m m^tr)/d`,

which is `(5)`.

## Consequences and obstruction

The two-simple Nakayama matrix `[[2,1],[1,2]]`, previously used to show the
failure of stable `G_0`, satisfies some crude positive rank-one equations.
It does not satisfy the normalized symmetric equation `(5)` for an inverse
image multiplicity vector obeying `(2)`. Thus the new constraints eliminate
that misleading numerical model.

They do not yet force `n=1`. For example, the purely numerical data

`C=[[2,5],[5,3]], d=19, t=(2,2)^tr, m=(4,6)^tr,`

`P=[[1,1],[1,2]], q=1`

satisfy `(1)`--`(5)`. This is not a claim that `C` is realized by a target
algebra with the required equivalence; it proves only that the recorded
matrix identities do not themselves yield a contradiction. The remaining
proof must use module or Auslander--Reiten structure beyond composition
multiplicities, for example the stable-brick condition `End_st(T)=k`
together with the sincere top and socle of `T`.

## Canonical implications

- Rank one is now constrained by mutually inverse *positive* filtrations,
  not only by an abstract cyclic stable Grothendieck group.
- In the symmetric Morita-type case, the Cartan discriminant form must be the
  cyclic local form presented by the vector `m`.
- The next local attack should exploit stable endomorphisms of the sincere
  brick `T`; Cartan and filtration arithmetic alone still admit false
  numerical candidates.
