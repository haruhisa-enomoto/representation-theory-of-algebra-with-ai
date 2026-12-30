# Morita-type defect rank in the local base case

Date: 2026-08-02T10:20:46+09:00
Agent: codex

## Scope and status

This note strengthens the rank-one constraints when the stable equivalence is
of Morita type.  It identifies the positive matrix from Claim 3 with the
decomposition matrix of the projective error bimodule, computes ordinary Hom
spaces between the distinguished modules, and bounds the error rank from
below by the number of target simples.  The result does not cover an arbitrary
stable equivalence and does not prove the full rank-one theorem.

Let `k` be algebraically closed.  Let `A` and `B` be basic indecomposable
nonsemisimple symmetric finite-dimensional `k`-algebras, and suppose that `A`
is local.  Write `d=dim_k A`, let `S` be its unique simple module, and let
`L_1,...,L_n` be the simple `B`-modules.

Choose normalized biadjoint tensor functors

`F=M tensor_A - : mod A -> mod B`,

`G=N tensor_B - : mod B -> mod A`

which induce inverse stable equivalences of Morita type.  Put

`T=F(S)` and `X_i=G(L_i)`.

The normalization means that these images have no projective summands.  This
is the standard setup recalled by Rickard--Rouquier at
`references/items/arxiv/1008.1976v1/source/arxiv-source.tex:673-686`.
Write `t` for the composition vector of `T` and
`m_i=length_A(X_i)`.

## Proposition

There is an integer `q>=0` and a matrix `P=(p_ij)` in `M_n(N_0)` such that the
Morita-type bimodule decompositions can be written

`N tensor_B M ~= A direct-sum (A tensor_k A)^q`                 `(1)`

and

`M tensor_A N ~= B direct-sum Q`,                              `(2)`

where

`Q ~= direct-sum_(i,j) (B e_i tensor_k e_j B)^(p_ij)`.         `(3)`

Here the bimodule structure on `A tensor_k A` is the usual outer one.  The
matrix `P` and integer `q` are the ones in Claim 3, and in addition

`dim_k End_B(T)=1+q`,                                         `(4)`

`dim_k Hom_A(X_i,X_j)=delta_ij+p_ij`.                         `(5)`

If `n>1`, let `a_i` and `b_i` be the multiplicities of `L_i` in
`top(T)` and `soc(T)`, respectively.  Then

`q >= sum_i a_i b_i >= n`.                                   `(6)`

If `alpha_i` and `beta_i` are the multiplicities of `S` in
`top(X_i)` and `soc(X_i)`, then

`p_ij >= alpha_i beta_j >= 1` for all `i,j`.                  `(7)`

In particular, every entry of `P` is positive.  The bimodule tensor-square
relations also give

`P t=q m` and `P+P C_B P=q m m^tr`.                           `(8)`

Finally, if `T_r=Omega_B^r(T)`, then for every integer `r` there is an integer
`q_r` associated with the normalized Morita-type equivalence sending `S` to
`T_r` such that

`dim_k End_B(T_r)=1+q_r`

and, when `n>1`,

`q_r >= sum_i [top(T_r):L_i][soc(T_r):L_i] >= n`.             `(9)`

Thus a multi-simple Morita-type counterexample requires not only the sincere
stable-brick orbit of Claim 4, but ordinary endomorphism dimension at least
`n+1` at every point of that orbit.

## Proof

Because `A` is basic local over an algebraically closed field,

`A/rad(A) ~= k`.

The quotient of `A^e=A tensor_k A^op` by

`rad(A) tensor A^op + A tensor rad(A^op)`

is therefore `k`, and the displayed ideal is nilpotent.  Hence `A^e` is
local.  Every finitely generated projective `A`-bimodule is consequently
free as an `A^e`-module.  The projective summand in `N tensor_B M` is thus
`(A tensor_k A)^q` for a unique `q`, proving `(1)`.

Since `B` is basic and split, its indecomposable projective bimodules are the
`B e_i tensor_k e_j B`.  This gives `(2)`--`(3)` for uniquely determined
nonnegative multiplicities `p_ij`.

Tensor `(1)` with `S`.  Since `S` is one-dimensional,

`G(T) ~= S direct-sum A^q`.                                  `(10)`

Adjunction and the fact that the left socle of the local symmetric algebra
`A` is one copy of `S` give

`End_B(T) ~= Hom_A(S,G(T))`

as vector spaces, and the right side has dimension `1+q`.  This proves `(4)`.

For `(5)`, use the other adjunction and `(2)`:

`Hom_A(X_i,X_j) ~= Hom_B(L_i,F(X_j))`,

`F(X_j) ~= L_j direct-sum Q tensor_B L_j`.

Equation `(3)` gives

`Q tensor_B L_j ~= direct-sum_r (B e_r)^(p_rj)`.

Because `B` is symmetric, the socle of `B e_r` is `L_r`.  It follows that
the last Hom-space has dimension `delta_ij+p_ij`, proving `(5)`.

Suppose `n>1`.  Claim 3 shows that `T` is nonsimple and that every `L_i`
occurs in both its top and its socle.  The compositions

`T -> top(T) -> L_i -> soc(T) -> T`

span a subspace of `End_B(T)` of dimension `sum_i a_i b_i`: it is naturally
the direct sum of the matrix spaces from the `L_i`-isotypic top to the
`L_i`-isotypic socle.  Every such endomorphism has image in the proper
submodule `soc(T)`, so this subspace lies in the radical of the local algebra
`End_B(T)` and is disjoint from the span of the identity.  Combining this
with `(4)` proves `(6)`.

Likewise, Claim 3 shows that every `X_i` is nonsimple.  For any pair `i,j`,
the maps from the `S`-isotypic top of `X_i` to the `S`-isotypic socle of
`X_j` form a subspace of `Hom_A(X_i,X_j)` of dimension
`alpha_i beta_j`.  When `i` and `j` differ, `(5)` gives
`p_ij>=alpha_i beta_j`.  When they agree, these maps lie in the radical of
`End_A(X_i)` and are independent of the identity, so `(5)` gives the same
inequality.  This proves `(7)`.

Applying the exact tensor functors to composition series identifies the
composition vectors in `(1)`--`(3)` and recovers

`I+C_B P=t m^tr`, `m^tr t=1+dq`, and `C_B m=d t`

from Claim 3.  Its inverse-Cartan identity gives `P t=q m`.  Multiplying
`I+C_B P=t m^tr` on the left by `P` then gives the second identity in `(8)`.
Equivalently, this is the decomposition identity obtained by comparing the
two ways to tensor the Morita context twice.

For each integer `r`, compose the given equivalence with the syzygy stable
autoequivalence and choose its normalized Morita-type bimodule.  For a
selfinjective algebra the syzygy autoequivalence is induced by the appropriate
syzygy or cosyzygy of `B` as a `B`-bimodule; these bimodules are projective on
both sides.  The composite sends `S` to the nonprojective representative
`T_r`.  Repeating `(1)`--`(6)` gives `(9)`.  Claim 4 supplies the required
sincerity of every `T_r`.

## Numerical obstruction and remaining gap

The false numerical model in Claim 3 had `n=2` and `q=1`; inequality `(6)`
rules it out.  The new inequalities still do not by themselves force `n=1`.
For example,

`C=[[3,5],[5,4]], d=13, t=(3,3)^tr, m=(3,6)^tr,`

`P=[[1,1],[1,3]], q=2`

satisfy the matrix identities in Claims 3 and 5, including `P t=q m`, and
meet the lower bound `q>=n`.  This is only arithmetic data, not a claimed
algebra or stable equivalence.  The next step must exploit multiplication in
the ordinary endomorphism rings or the mesh structure of the sincere orbit,
not only their dimensions.

## Canonical implications

- In the symmetric Morita-type rank-one case, the positive filtration matrix
  is the actual multiplicity matrix of the projective error bimodule.
- Every multi-simple counterexample has defect rank `q>=n`, and the inverse
  simple images force the entire matrix `P` to be strictly positive.
- Every syzygy of the singleton image must have ordinary endomorphism
  dimension at least `n+1`, sharpening the stable-brick condition along the
  whole Auslander--Reiten orbit.
