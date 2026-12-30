# No left dimension vectors pass the unit determinant and the ordinary evaluations on the projective-kernel quartic row

Date: 2026-11-18T15:25:03+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Over the rational five-vertex Γ take the added coefficient B=G₀/ξG₄ for any nonzero quartic ξ and an intermediate row C of right projective class 3[G₀]−2[G₄]. Suppose (g,q) is jointly onto at zero, the first source M contains P₀, and the pointed receiver has a quotient U/α(P₀)→L≠0 with B⊗L≠0. If the graded Cartan determinant is identically one, the ordinary right regular injective dimension is infinite for every choice of modules and products with these properties. If also Hom(L,M)≠0, the ordinary left regular dimension is infinite. In particular the freedom to choose left vectors outside the [three-dimensional Jordan subspace](2026-11-18-152328-one-quartic-makes-both-positive-field-comparisons-exact-in-the-required-directions.md#designing-the-two-left-vectors) does not remove the obstruction.

## The ordinary evaluations bound three source dimensions

Write m_i=dim e_iM and u_i=dim e_iU. Set n=m₀, A=u₀, T=m₄ and z=m₃. Since M contains P₀ one has n>0, and B is generated at zero, so B⊗L≠0 requires A>0. Assume towards contradiction that the right regular dimension is finite. The [positive-vertex evaluations](2026-11-18-152046-a-projective-row-kernel-passes-the-extension-comparisons-and-a-terminal-evaluation-retains-a-quotient.md#the-first-product-in-an-original-regular-evaluation) give

    T≤1,         m₂≤u₂,         z≤u₃.

Indeed the first product must be injective at every positive vertex, and at vertices two and three the original target I=Je₀ has zero space. At four the terminal ordinary evaluation enforces the rank bound.

At zero the field of D(e₀K) has the same two-term form [(I₀⊕U₀)*→M₀*] as at the other vertices. Every independent kernel direction of f₀ splits off T_p[−1] in this input, where T_p denotes the intermediate simple. Its signed tensor contributes iM and hence a direct summand iP₀ to the evaluated source. The space of maps iP₀→D(e₀Λ) has dimension one, by evaluation at e₀. If two independent copies occur, a change of basis separates a zero map on one of them. Its shift in the regular cone has nonzero arbitrarily high powers because Q(iP₀) contains V_α and that receiver has the persistent quotient. Thus dim ker f₀≤1. As dim I₀=2, this gives n≤A+3.

## The determinant in all five coordinates

For j=0,…,4 let h_j have generating polynomial (1+X)^{4−j} as a vector in the usual vertex coordinates. Thus h₀=v, h₁=q₁, h₂=q₂ and h₄ is the first standard basis vector. The row formula for D₀=J_cG⁻¹ gives D₀h₀=0 and D₀h_j=2h_{j−1} for j>0. To a vector x in the usual coordinates associate the polynomial

    X_x(t)=Σ_{j=0}⁴ x_j t^{4−j}(1−t)^j.

In the h_j basis its coefficients are precisely the coordinates of x. In particular X_x(0)=x₄ and X_x(1)=x₀. Set t=−2y and F(y)=(1+yD₀)⁻¹. The Jordan shift gives

    e₄ᵀF(y)x=X_x(t),     (e₀ᵀ−e₄ᵀ)F(y)x=[x₀−X_x(t)]/(1−t).

For the present B,C the two covectors in the [full rank-one determinant](2026-11-18-152328-one-quartic-makes-both-positive-field-comparisons-exact-in-the-required-directions.md#designing-the-two-left-vectors) are a=e₀ᵀ−e₄ᵀ and r=3e₀ᵀ−2e₄ᵀ. Write M(t)=X_m(t) and U(t)=X_u(t). Substitution in that determinant, using r=3a+e₄ᵀ, shows that it equals one exactly when

    (1+nt²/4) U(t) = A−3nt/2 + [t+(A+2)t²/4] M(t).

At t=0 this says u₄=A. The next two coefficients yield

    u₃=4A+T−3n/2,
    u₂=z+AT/4−An/4+6A−T/2−9n/2.

In particular n is even. Put D=(A+2)²+4n and d=n/4. The residue of M(t) modulo 1+dt² is p+v′t with

    p=n[A(A+2)+6n]/D,           v′=−n²(A+6)/(2D).

Indeed reducing the determinant identity modulo this quadratic gives [ (A+2)/n−t ] M(t)=A−3nt/2 there. Write M=p+v′t+(1+dt²)H with deg H≤2. Evaluation at one gives H(1)=2n(A+2)/D. Its constant and linear coefficients are T−p and z−4T−v′. The quadratic coefficient of M is m₂−3z+6T by its definition in vertex coordinates. Substituting the remaining coefficient of H gives

    m₂ = 2z + (d−3)T + n(1−d) − n³/(2D).

In particular D divides n³, because n is even and the other terms on the right belong to one-half times the integers.

## Only four bottom pairs survive divisibility

The preceding equations imply

    m₂−2u₂ =
        A(n−24−T)/2 + T(n/4−2) + 10n−n²/4 − n³/(2D).

This difference must be nonpositive since 0≤m₂≤u₂. If n≥26, then A≥n−3, T≤1 and D≥(n+1)². The right side is strictly greater than (n−3)(n−25)/2 + 19n/2 − n²/4, which is n²/4−9n/2+75/2>0. Consequently n belongs to the twelve even integers from two to twenty-four.

For completeness all square-divisor possibilities are below. In each row factor n³ as indicated, take its positive divisors D, and retain D−4n=ℓ² with integer ℓ≥max(3,n−1). The lower bound is exactly A=ℓ−2≥max(1,n−3). This checks unrestricted left vectors by a fixed integer identity.

| n | n³ | retained (D,ℓ) |
| --- | --- | --- |
| 2 | 2³ | ∅ |
| 4 | 2⁶ | (32,4) |
| 6 | 2³·3³ | ∅ |
| 8 | 2⁹ | ∅ |
| 10 | 2³·5³ | ∅ |
| 12 | 2⁶·3³ | (192,12) |
| 14 | 2³·7³ | ∅ |
| 16 | 2¹² | ∅ |
| 18 | 2³·3⁶ | (648,24), (972,30) |
| 20 | 2⁶·5³ | ∅ |
| 22 | 2³·11³ | ∅ |
| 24 | 2⁹·3³ | ∅ |

For the four remaining pairs the necessary difference m₂−2u₂ is independent of z. Direct substitution gives

| n | A | T=0 | T=1 |
| --- | --- | --- | --- |
| 4 | 2 | 15 | 13 |
| 12 | 10 | 39/2 | 31/2 |
| 18 | 22 | 57/2 | 20 |
| 18 | 28 | 12 | 1/2 |

All eight values are positive. This contradicts the ordinary evaluation at vertex two and proves the assertion for the right regular dimension. With Hom(L,M)≠0, the [opposite auxiliary evaluation](2026-11-18-150933-an-indecomposable-quartic-receiver-and-a-quotient-persisting-under-all-signed-powers.md#an-ordinary-quotient-test-for-the-two-regular-dimensions) gives the asserted infinite left dimension. The determinant hypothesis is explicit because regular finiteness in general supplies a reciprocal polynomial condition.
