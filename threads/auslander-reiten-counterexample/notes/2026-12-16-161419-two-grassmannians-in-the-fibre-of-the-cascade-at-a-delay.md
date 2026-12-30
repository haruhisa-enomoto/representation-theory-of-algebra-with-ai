# The cascade factors rational functions and its fibre at a delay is a pair of Grassmannian calculations

Date: 2026-12-16T16:14:19+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The two ways of doubling in the [integral commutator](2026-12-16-092511-the-cotangent-bundle-of-based-rational-maps-and-the-two-doublings.md) lead to different geometry off the zero section. One recovers the source by separating the even and odd coefficients. **The other is multiplication of two rational functions with a common linear constraint at zero and infinity.** Generically its inverse chooses half the zeros, half the poles and one square root. Over the delay all the zeros and all the poles coalesce. The fibre there is governed by two copies of the integral cohomology of Gr(n,2n). We calculate precisely which Schubert classes remain.

All scheme statements use the scalar root and the quotient by changes of state basis, with minimal original and minimal invertible cascade systems. Write n≥1 for the state dimension before doubling. We do not require minimality of the alternating double unless specified.

## 1. The factorization

Use u=1/z as spectral variable. Write p/q for the original rational function, with q monic of degree n, p of degree ≤n, p(0) a unit and the resultant a unit. Put r=[uⁿ]p. Keep the notation of [the cotangent chart](2026-12-16-092511-the-cotangent-bundle-of-based-rational-maps-and-the-two-doublings.md#2-the-first-map-gives-coordinates), in particular

    M = m adj(u−d)c,       N = w adj(u−d)c,         deg M, deg N < n.

These are free coordinates on the cotangent fibre with r fixed. Put κ = 1+[u^{n−1}]M. The alternating double has polynomials p(u²)−uN(u²) and q(u²)−uM(u²).

**Proposition.** On this open scheme one can replace M,N by a second pair h,ℓ and a scalar κ, with ℓ monic of degree n, deg h≤n and

    ℓ(0) = κ q(0),          [uⁿ]h = κ r.                                  (1)

The open conditions are precisely that ph and qℓ have unit resultant and that p(0)h(0) be a unit. The cascade map in these coordinates is

    (p,q,h,ℓ,κ) ↦ (p h, q ℓ).                                              (2)

Thus where κ is invertible the pairs of endpoint coefficients (r,q(0)) and ([uⁿ]h,ℓ(0)) are related by a single dilation. Equivalently the factor data are arrows between the images of the two rational functions in the quotient stack [𝔸²/𝔾ₘ], restricted to the indicated open. Keeping κ is important at the origin of 𝔸².

**Proof.** In the scalar case b(u−d)⁻¹V = N/q by the trace consequence of the moment equation, as in [the four transfers](2026-12-16-100034-multiplication-by-a-fixed-filter-and-the-independence-of-multiplicities.md#1-four-transfer-functions-of-a-covector). Put

    ℓ = κ q − u M,      t = κ q + m d adj(u−d)V.

Here m c = κ−1. The modified first register in the cascade has state matrix d+c m d, with characteristic polynomial ℓ by the determinant lemma. Its transfer has monic denominator ℓ before cancellation and numerator h of degree ≤n. The unmodified register follows it. Explicitly the corrected input e' in the first register satisfies

    (κ − u m(u−d)⁻¹c)e' = (κ + m d(u−d)⁻¹V)e.

Its output is (p/q)e'+(N/q)e. Thus

    q h = p t + N ℓ.                                                       (3)

The two numerator and denominator products in (2) follow. Taking leading coefficients in (3) gives (1). Minimality and invertibility are just the stated unit tests.

Conversely recover M=(κ q−ℓ)/u and solve

    p (t−κ q) + ℓ N = q(h−κ p)

for two polynomials of degree <n. The right side has degree <2n by (1). Reduce modulo the monic ℓ. The class of p is a unit, giving the first polynomial uniquely, and division gives the second. This works even if p has leading coefficient zero. The original M,N reconstructed in the cotangent chart give back h by uniqueness. Indeed if the two results for h differ then p divides q times the difference by (3), and the accompanying difference t−t' is divisible by q since p,q are coprime. This last polynomial is of degree <n, hence zero. This proves the isomorphism over arbitrary bases.

## 2. Generic fibres

For an output P/Q of degree 2n put d=[u^{2n}]P and assume d,Q(0) are units. Choose factorizations

    P/d = P₁ P₂,             Q = Q₁ Q₂

into monic degree-n polynomials, and choose a root

    s² = d/Q(0).

Set q=Q₁, ℓ=Q₂, κ=Q₂(0)/Q₁(0), p=s Q₁(0) P₁, h=d P₂/(s Q₁(0)). This inverts (2), with s=r/q(0). No squaring ambiguity depends on the allocation of roots. In particular over the open of two squarefree polynomials the degree is

    2 binom(2n,n)²,

with inseparable degree two in characteristic two. Indeed over the ordered-root cover each factorization is a choice of n roots. At the generic point in characteristic two the independent amplitude variable makes d/Q(0) a nonsquare. Restricting further to the open of minimal alternating doubles gives the same generic degree, since it is nonempty on the irreducible cotangent chart. The two splitting covers have their ordinary symmetric group monodromies independently, as is seen by using independent indeterminates for the two root lists. In characteristic different from two the amplitude supplies an independent sign.

## 3. The scheme fibre at u^{−2n}

Write c₀=p(0), a unit. Then h(0)=c₀⁻¹. Reverse the two numerators into monic polynomials

    p* = uⁿ p(1/u)/c₀,             h* = c₀ uⁿ h(1/u).

The fibre of (2) is exactly

    q ℓ = u^{2n},        ℓ(0) = κ q(0),
    p* h* = u^{2n},      h*(0) = κ c₀² p*(0).                              (4)

The open conditions in §1 are automatic, including with nilpotents since they hold at all geometric points. In particular over fields the reduced parameters are c₀ and κ, with q=ℓ=uⁿ and p,h constant. If minimality also of the alternating double is desired, then on this reduction M=(κ−1)u^{n−1}, N=c₀⁻¹−κ c₀. Its two polynomials are coprime just when

    c₀²(1+κ(κ−1)) − (κ−1) ≠ 0.

Indeed the only possible nonzero pole is κ−1. Thus this further open includes the original mark c₀=κ=1.

For an indeterminate t let Aₙ(t) be the algebra of monic factorizations f g=u^{2n} in degrees n,n with g(0)=t f(0). Formula (4) is the tensor product of the two such algebras at t=κ and t=κ c₀² over ℤ[c₀,c₀⁻¹,κ]. We describe it over the open κ invertible, which includes the integral ARC mark.

**Theorem.** As a module over R=ℤ[t,t⁻¹],

    Aₙ(t) ≅ R^{bₙ} ⊕ R/(1−(−1)ⁿ t),
    bₙ = Σ_{j=0}^{n−1} binom(2j,j).                                         (5)

The torsion generator has cohomological degree n(n+1) in the Grassmannian grading. In particular at fixed c₀=κ=1 the scheme length over a field is (bₙ+1)² for even n or in characteristic two, and bₙ² otherwise. These are the lengths **with both parameters fixed**. The full fibre has positive dimension. Nor is the fibre of this one map the equalizer with the alternating double.

**Proof.** Use the factorization presentation of the Grassmannian. The unrestricted splitting algebra of u^{2n} is H*(Gr(n,2n),ℤ), with the coefficients of f and g the Chern classes of the subbundle and quotient. Write x for the formal roots of the dual subbundle. Then

    f(0)=(−1)ⁿeₙ(x),                g(0)=hₙ(x),

using elementary and complete symmetric functions. The Schur functions s_λ for λ contained in an n by n square form the Schubert basis. We use the standard integral factorization and Pieri rules as in [Gatto–Santiago, *Schubert Calculus on a Grassmann Algebra*](https://arxiv.org/abs/math/0702759v1), local `references/items/arxiv/math-0702759v1/source/arxiv-source.tex`, lines 483–499, 514–537 and 551–558, with their references to Laksov and Thorup. The ordinary integral case also follows by imposing vanishing of h_{n+1},…,h_{2n} after eliminating the second polynomial, and using the Schur basis of this quotient. For the universal monic polynomial the same splitting algebra is the usual equivariant presentation, by the universal subbundle and quotient over B(GLₙ × GLₙ) above BGL_{2n}.

Represent λ by a binary word of length 2n with ones in positions λ_{n+1−i}+i for 1≤i≤n. Multiplication by hₙ adds a horizontal strip of size n, thus requires the last part zero and inserts a row of length n at the front. It moves an initial 1 to the end, giving zero if the word begins with 0. Multiplication by eₙ adds a vertical strip of size n. It moves a final 0 to the front, giving zero when the word ends in 1.

Put a=(−1)ⁿt. In the quotient by hₙ−a eₙ the entire list of module relations is therefore

    U 01 = a · 01 U,          U 11 = 0,         00 U = 0,

for words of the appropriate content, since a is a unit. Indeed these arise from the words 1 U 0, 1 U 1 and 0 U 0 respectively. There is no relation from 0 U 1.

Read each word in consecutive pairs. Unless every pair is 01, write it uniquely as a string of 01 pairs, a nonempty core with first and last pairs different from 01, and another string of 01 pairs. For a fixed core the first relations form a chain moving all the final 01 pairs to the front, with unit coefficients. The chain survives exactly when the core begins with 1 and ends with 0. For a core of l pairs there are binom(2l−2,l−1) such balanced words. The exceptional word (01)ⁿ gives the single relation (1−a)(01)ⁿ=0 and no other. Its ones lie in the even positions, giving the asserted degree. This proves (5).

The trace of binary rotation in the coalesced fibre comes from the two extreme Pieri operators. In particular the appearance of characteristic two at the marked parameters can already be read from an integral Schubert calculation.
