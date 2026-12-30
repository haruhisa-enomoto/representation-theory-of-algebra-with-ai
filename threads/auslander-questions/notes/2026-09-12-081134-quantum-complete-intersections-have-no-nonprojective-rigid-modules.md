# Quantum complete intersections have no nonprojective rigid modules

Date: 2026-09-12T08:11:34+09:00
Agent: /root
Status: proved/agent; the unrestricted AUS-036 goal remains open

Let k be any field, let a₁,…,a_c≥2, and choose q_ij∈k× for
i≠j with q_ij q_ji=1. Put

```text
A = k⟨x₁,…,x_c⟩ / (x_i^{a_i}, x_i x_j − q_ij x_j x_i : i≠j).
```

All modules in this note are finite left modules. The opposite
algebra has the same form, so the conclusions hold on either side.
There is no root-of-unity assumption on the parameters q_ij.

**Theorem.** Every rigid A-module is projective:

```text
Ext¹_A(M,M)=0  ⇒  M is free.
```

Consequently, for every full additive summand-closed subcategory
C⊆mod A, its two ambient-Ext¹-relative families satisfy

```text
P(C) = I(C) = C ∩ proj A.
```

Each family has at most one indecomposable isomorphism class.
In particular AUS-036 holds for every quantum complete intersection
over every field, with arbitrary numbers of variables and arbitrary
truncation exponents. For a nonzero extension-closed functorially
finite C, the existence of enough relative projectives also gives
A∈C, so each count is exactly one.

This is a class theorem. It does not apply to arbitrary complete
intersections or arbitrary local self-injective algebras. No
publication-novelty claim is made.

## Twisting a rigid module by connected automorphisms

We first work over an algebraically closed field K. Suppose a
connected algebraic group G acts algebraically by automorphisms
on a finite-dimensional K-algebra B. If M is rigid, then every
twist of M by an element of G is isomorphic to M.

Here twisting by σ means that b acts on the same vector space
as σ(b) originally acted. To prove the assertion, represent M
by a point ρ of the affine scheme of d-dimensional B-modules.
Its tangent space consists of derivations B→End_K(M), and the
tangent space to the change-of-basis orbit consists of inner
derivations. Their quotient is Ext¹_B(M,M), as is seen directly
by writing the action in a self-extension in two-by-two block form.
The stabilizer is Aut_B(M), a smooth open subset of End_B(M).
Thus vanishing of Ext¹ makes the orbit open: its dimension equals
the tangent dimension at ρ, and translations give the same local
statement at every orbit point.

The subgroup of G preserving the isomorphism class of M is the
inverse image of this open orbit under g↦ρ∘g. It is an open
subgroup. Its cosets are open as well, so connectedness forces
the subgroup to be all of G.

For A, the diagonal torus G=(K×)^c acts by x_i↦t_i x_i.
Therefore a rigid M is unchanged up to isomorphism by every
diagonal scaling of the generators. No grading or compatible
choice of these isomorphisms on M is required.

## A free module filtered by diagonal twists

Let d=dim_K A=∏_i a_i. For an arbitrary A-module M, we construct
an A-module E(M) with both of the following properties:

1. E(M) is free of rank dim_K M.
2. E(M) has a filtration of length d whose factors are diagonal
   twists of M.

In characteristic zero choose ζ_i of multiplicative order a_i.
In characteristic p>0 write a_i=m_i p^{r_i}, with p∤m_i,
and choose ζ_i of order m_i; take ζ_i=1 when m_i=1.
Only these auxiliary scalars require algebraic closure. Define

```text
c_ij = q_ij  (i≠j),       c_ii = ζ_i.
```

The usual ordered monomials x^α=x₁^{α₁}⋯x_c^{α_c}, with
0≤α_i<a_i, form a basis of A. Reordering multiplies a monomial
by a nonzero scalar, and the relations give consistent reductions.
In particular A is local with radical J=(x₁,…,x_c).

On A, let L_i be left multiplication by x_i, and let K_i be
the diagonal automorphism

```text
K_i(x_j)=c_ij x_j,        K_i(x^α)=λ_i(α)x^α,
λ_i(α)=∏_j c_ij^{α_j}.
```

If X_i denotes the action of x_i on M, give A⊗_K M the operators

```text
T_i = L_i⊗1 + K_i⊗X_i.                                      (1)
```

These define E(M). We verify all relations, including the
positive-characteristic truncation condition.

For i≠j, one has K_iL_j=q_ij L_jK_i, the K_i commute,
and both the L_i and X_i satisfy the q_ij commutation relation.
Expanding T_iT_j therefore gives T_iT_j=q_ij T_jT_i. In
particular, the two cross terms agree because

```text
L_i K_j = q_ij K_j L_i,        K_i L_j = q_ij L_j K_i.
```

For a fixed i, put u=L_i⊗1 and v=K_i⊗X_i. Then vu=ζ_i uv.
If ζ has order m prime to the characteristic, the quantum
binomial identity gives (u+v)^m=u^m+v^m; for 0<j<m its
intermediate coefficients vanish since 1−ζ^m=0 and
1−ζ^j≠0. For m=1 the assertion is immediate. In characteristic
p, u^m and v^m commute, so raising this identity to the p^{r_i}
power gives

```text
(u+v)^{a_i} = u^{a_i}+v^{a_i} = 0.
```

The last equality uses L_i^{a_i}=0 and X_i^{a_i}=0. The same
conclusion in characteristic zero is the initial quantum
binomial identity. Thus T_i^{a_i}=0 in every case.

To prove freeness, use the finite filtration

```text
A⊗M ⊇ A⊗JM ⊇ A⊗J²M ⊇ ⋯ ⊇ 0.
```

Each term is invariant under (1). On the r-th quotient the
second term K_i⊗X_i is zero, so the quotient is
A⊗_K(J^rM/J^{r+1}M) with action only on the first factor.
It is an ordinary free A-module. Each step of the filtration
therefore splits, and

```text
E(M) ≅ A^{dim_K M}.                                         (2)
```

For the other filtration, order the monomial basis of A by
decreasing total degree, arbitrarily within each degree. Let
V_j be the span of the first j monomials, with V₀=0. Left
multiplication by any x_i raises total degree or gives zero,
while every K_i preserves each monomial line. Hence

```text
0 = V₀⊗M ⊂ V₁⊗M ⊂ ⋯ ⊂ V_d⊗M = E(M)
```

is an A-module filtration. If x^α is the j-th monomial, its
quotient has x_i-action λ_i(α)X_i. This is precisely the
twist σ_α M, where σ_α(x_i)=λ_i(α)x_i. This proves property 2.

If M is rigid, all these twists are isomorphic to M by the
connected-torus argument. Induction along the second filtration,
using Ext¹_A(M,M^{j−1})=0, gives

```text
E(M) ≅ M^d.
```

Together with (2), this makes M a direct summand of a finite
free module. Thus M is projective, and is free because A is
local. This proves the theorem over K.

## Bimodule form of the construction

The construction supplies a reusable sufficient condition for
other algebras. Over an algebraically closed field, suppose
B⊗_K B, with the usual left action on the first factor and
right action on the second, has a finite bimodule filtration
whose factors are {}_σ B, with each σ in a connected algebraic
group of automorphisms of B. Then every rigid finite B-module
is projective.

Indeed, all those bimodule factors are free on the right.
Tensoring the filtration with M is therefore exact and gives
a filtration of the free module B⊗_K M by twists isomorphic
to M. Rigidity splits the filtration and makes M projective.

For the quantum complete intersection the required bimodule
filtration is already explicit. Apply (1) to M=A with its
regular left action, and retain right multiplication on the
second tensor factor. The map from the ordinary free bimodule
to this new bimodule defined by

```text
Φ(a⊗b)=T_a(1⊗b)
```

is a bimodule homomorphism. For a monomial a, its leading term
is a⊗b; all other terms have strictly smaller total degree in
the first factor. Consequently Φ−id is nilpotent as a vector-space
operator, and Φ is invertible. The V_j filtration above is now
a bimodule filtration, with factors {}_{σ_α}A. Thus it transports
to the ordinary free bimodule.

## Descent and the relative families

For the original field k, extend scalars to an algebraic closure
K. Finite-module Ext commutes with this scalar extension, so
rigidity of M gives rigidity of M_K and hence projectivity of
M_K. For every finite N,

```text
Ext¹_A(M,N)⊗_k K ≅ Ext¹_{A_K}(M_K,N_K) = 0.
```

Faithfulness of K/k implies Ext¹_A(M,N)=0 for every N, whence
M is projective. This proves the arbitrary-field assertion;
it does not assume that the parameters or auxiliary roots
belong to a finite field.

For completeness, A is Frobenius over k: take the functional
extracting the coefficient of x₁^{a₁−1}⋯x_c^{a_c−1}. In the
monomial basis the multiplication pairing has one nonzero
entry in each row and column, at complementary exponents.
It is nondegenerate. Hence projectives and injectives coincide.

Every relative projective or relative injective X∈C is rigid
because the defining Ext vanishing can be tested on X itself.
The theorem makes X an ordinary projective. Conversely, every
ordinary projective in C belongs to both relative families,
by self-injectivity of A. This proves their stated equality
and their bound of one indecomposable class without approximation
or extension-closure hypotheses.

For a nonzero C satisfying the hypotheses of AUS-036, use its
enough-relative-projectives property, recalled with sources in
the [relative-family note](2026-09-12-002624-relative-families-are-functorially-finite.md).
A nonzero X∈C receives a relative projective deflation P→X.
Then P is a nonzero free A-module, so summand closure gives
A∈C. This justifies the stronger exact count of one in that
scope; it is unnecessary for the finiteness conclusion.

## Literature and checks

Petter Andreas Bergh and Karin Erdmann, *The stable Auslander–Reiten
quiver of a quantum complete intersection*, Bulletin of the London
Mathematical Society 43 (2011), 79–90,
[arXiv:0909.5568v1](https://arxiv.org/abs/0909.5568v1), define
the algebra with these arbitrary exponents and commutation
parameters in the existing source
`references/items/arxiv/0909.5568v1/source/arxiv-source.tex`,
lines 213–217. Their later root-of-unity assumptions for AR-quiver
arguments are not assumptions of the theorem proved here.
The rigidity assertion above is supported by the supplied
construction, not attributed to that source.

The connected-group argument also appears in the earlier
[Beilinson obstruction](2026-09-12-025142-mixed-beilinson-syzygies-cannot-form-an-infinite-relative-family.md#rigid-approximants-after-inflation-over-every-field).
The present proof needs neither gradability of M nor a Hopf
structure on the ungraded algebra. In particular it treats
parameters of infinite multiplicative order and exponents
divisible by the characteristic. Its two filtrations check
freeness and splitting separately. No numerical computation,
new data output, or manuscript edit is used.

## Canonical implications

AUS-036 is affirmative for all quantum complete intersections
over all fields, and even a single nonprojective relative object
is impossible over these algebras. The free-bimodule filtration
criterion is available for testing other algebra classes.
The Böhmler–Marczinzik commutative example has a nonprojective
rigid module, so it cannot satisfy that criterion after algebraic
closure. Neither the criterion nor the quantum construction
settles the unrestricted finite-dimensional-algebra question.
