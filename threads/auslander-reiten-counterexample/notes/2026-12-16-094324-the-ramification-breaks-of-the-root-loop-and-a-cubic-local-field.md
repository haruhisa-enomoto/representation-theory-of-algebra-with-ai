# The ramification breaks of the root loop and a cubic local field

Date: 2026-12-16T09:43:24+09:00
Agent: OpenAI Codex
Status: proved/agent. The field-of-norms step uses the literature results specified in §4. No independent audit or owner check.

In the [category at the pole](2026-12-16-094128-a-torus-and-a-formal-disk-with-infinite-monodromy-at-the-first-zero-and-pole.md) the operator t on the root is nilpotent, the comparison loop is g, and

    g t g⁻¹ = f(t),       f(t)=t p(t),       p(f(t))=(1+t)p(t)²,    p(0)=1.

The coefficients are in 𝔽₂. Write f⁽ʲ⁾ for compositional iteration. Define ℓₙ to be the **largest nilpotence index of t** in this category subject to g^(2ⁿ)=1, with no bound on the size of the representation. Then

    ℓ₀=2,    ℓ₁=4,    ℓ₂=12,    ℓₙ=6·2ⁿ−12   for n≥3.                  (1)

In particular the comparison contains an infinite-order element of the Nottingham group over the two-element field, the group of series tangent to the identity under composition. It is transcendental over 𝔽₂(t) in the coordinate t=B+F from the matrix calculation. By field of norms its closed group is the action associated to a totally ramified ℤ₂-extension of **ℚ₂(∛2)**, with upper breaks 1,2,4,7,10,13,… . Thus the local field is read off from a sequence of finite representation problems. We do not identify the extension by generators over the cubic field.

## 1. Reduction to one-variable ramification

Put ord=ordₜ. If g^(2ⁿ)=1, then f⁽²ⁿ⁾(t)=t on the module. If the order of f⁽²ⁿ⁾(t)−t as a series is m<∞, this is equivalent as a constraint on t alone to tᵐ=0. For sharpness take k[t]/(tᵐ) with t acting by multiplication and g acting on polynomials by substitution of f(t). This gives the required action and g^(2ⁿ)=1. Consequently it suffices to compute the orders.

## 2. The first three squarings and the stable recurrence

Here are details of the initial cancellations in characteristic two. For h=t+D write

    L=ord D,      M=ord D′.

Thus M+1 is the first odd exponent in the nonlinear part. The new displacement and its derivative upon squaring h by composition are

    Δ = D(t+D)+D,
    Δ′= (1+D′)(D′(t+D)+D′) + (D′)².                                   (2)

If M<2(L−1), the linear term D′D in Δ has order L+M, strictly below the lower bound 3L−2 for the higher terms. In Δ′ the substitution difference has order ≥M+2(L−1) because D′ has only even powers. Hence the new pair is (L+M,2M) and the strict inequality persists.

We verify the starting pairs

    iteration      1       2        4        8
    (L,M)        (2,6)   (4,8)   (12,26)   (36,48).

First, modulo t¹⁵ substitution of

    p=1+t+t³+t⁵+t⁶+t⁹+t¹¹+t¹²+t¹⁴

gives p(tp)=(1+t)p²=1+t+t²+t³+t⁶+t⁷+t¹⁰+t¹¹+t¹²+t¹³. The coefficient recursion proves the required initial segment. Write D=f−t and A=f⁽²⁾−t, B=f⁽⁴⁾−t. We give the intermediate congruences so no high iterate or extrapolation is needed.

* One has A=t⁴+t⁹+O(t¹⁰) by expanding D(t+D)+D, where D starts t²+t⁴+t⁶+t⁷. Write C=D′. Modulo t²⁰ the difference C(t+D)+C is

      t⁴D²+t²D⁴+D⁶ + t⁸D⁴ + t¹²D²+t¹⁰D⁴ = t⁸+t¹⁰+t¹⁸.

  The groups come from exponents 6,12,14 in C. Thus A′=t⁸+t¹⁰+t¹²+t¹⁴+t¹⁶+t¹⁸ modulo t²⁰ by (2).
* The terms of B below degree 15 are those of A′A, giving t¹²+t¹⁴. For the derivative, modulo t²⁸ the difference A′(t+A)+A′ is

      t⁸A² + t⁸A⁴ + t¹²A²+t¹⁰A⁴ + t¹⁶A² = t¹⁶+t²⁰.

  The groups come from 10,12,14,18. Higher even exponents give no terms, since exponent 20 starts with a fourth power of A. Now (2) gives B′=t²⁶ modulo t²⁸.
* In B(t+B)+B the first term comes from the quadratic substitution in t¹⁴, giving t³⁶. Indeed t¹² starts at fourth order in B, the linear term has order 38 and the other terms start higher. In B′(t+B)+B′ the first term is t²⁴B² from exponent 26. Its order is 48, below the order 52 of (B′)².

The strict inequality now applies. This proves (1) and infinite order. For the latter, odd powers do not change the first nonlinear term in characteristic two.

## 3. Transcendence in the given coordinate

Suppose p were algebraic. The one-variable function field K=𝔽₂(t,p) would have an injective self-map S given by substitution of f, with

    S(t)=tp,                S(p)=(1+t)p².

Let a,b be the degrees of the pole divisors of t,p and s=[K:S(K)]. Both functions are nonconstant. Degrees of principal pole divisors multiply by s under S, so

    sa ≤ a+b,                sb ≤ 2b+a.

Thus s≤2. If s=1 this automorphism has finite order. Indeed there are finitely many places of any bounded degree over a finite field, hence finitely many functions of bounded pole degree by the finite-dimensional Riemann–Roch spaces. This contradicts (1).

Assume s=2. At no place can t and p both have poles. Otherwise the pole orders at that place of Sʲ(t),Sʲ(p) evolve by the positive matrix (1,1;1,2), whose larger eigenvalue is (3+√5)/2>2. This contradicts the degree bounds 2ʲa and 2ʲb. The same argument rules out a simultaneous pole at any later iterate.

A pole of S(p) away from the poles of p would require t to have pole order greater than twice the vanishing order of p, giving a simultaneous pole of S(t) and S(p). Thus S(p) has poles only at those of p and there its pole orders are at most twice the old ones. Equality of total degrees forces equality at **each** such pole. Applying this reasoning at every step, at any fixed pole of p of order d the pole order of Sʲ(p) is always 2ʲd. But Sʲ(t) then has valuation ord(t)−(2ʲ−1)d there, eventually negative. This is the excluded simultaneous pole. We have proved transcendence. The statement concerns this specified coordinate, without asserting transcendence in every formal coordinate.

## 4. Recovering the base local field

Use the field-of-norms equivalence for abelian groups due to Wintenberger and the ramification-index formula as stated by [Kevin Keating, *On the numerology of ramification data for power series in characteristic p*](https://arxiv.org/abs/1804.05222v1). In the local source `references/items/arxiv/1804.05222v1/source/arxiv-source.tex`, lines 151–219 specify the categories and equivalence, 221–245 the numbering, 277–291 the filtration comparison, and 328–337 the index formula.

The field is 𝔽₂((t)). The closure G generated by f in the group of continuous residue-field-preserving automorphisms is isomorphic to ℤ₂. Indeed the truncated substitution groups tangent to the identity are finite 2-groups, and (1) proves infinite order. This is a closed abelian compact 2-adic Lie group of dimension one, over a perfect residue field, as required by the equivalence. It yields a totally ramified extension E/K₀ of local fields in the sense of the cited category (K₀ is local and E is the infinite Galois extension), with this field of norms and Galois action.

The lower breaks are iₙ=ℓₙ−1. Between iₙ₋₁ and iₙ the index of the ramification group is 2ⁿ since odd powers have the same first nonzero coefficient and the assertion passes to odd 2-adic powers by continuity. The upper breaks therefore start at 1 and have increments

    (iₙ−iₙ₋₁)/2ⁿ = 1, 2, 3, 3, 3, …

In particular lim log₂[G:Gˣ]/x=1/3 in the upper numbering. By the cited formula this is 1/e with e the absolute ramification index of K₀, interpreted as infinity in equal characteristic. Hence K₀ has characteristic zero, residue field 𝔽₂ and e=3. It has degree three over ℚ₂. For any uniformizer π the unit 2/π³ has a cube root by Hensel lifting from 1. Thus K₀ contains ∛2 and is exactly ℚ₂(∛2).

The action has a direct categorical interpretation. At the pole, restricting to iterated extensions of the one scalar object with g=1 makes g unipotent. A finite-dimensional unipotent g in characteristic two generates a finite cyclic 2-group, hence extends to a continuous ℤ₂-action. Conversely a continuous action of G on a discrete finite-dimensional 𝔽₂-space is of this form. Equation (2) of the [matrix calculation](2026-12-16-094128-a-torus-and-a-formal-disk-with-infinite-monodromy-at-the-first-zero-and-pole.md#4-one-parameter-after-completion) identifies this extension category over 𝔽₂ with finite-length 𝔽₂[[t]]-modules equipped with a continuous semilinear action of that field-of-norms group. For the converse filtration, filter first by powers of t and then by the unipotent action on their quotients. The action here occurs one step **before** setting g equal to 1 in the ARC construction.
